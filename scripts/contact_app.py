#!/usr/bin/env python3
"""Rivers Rock contact endpoint (local, SQLite, no e-mail).

Deux écouteurs :
  127.0.0.1:8765 -> /contact   (formulaire public via Nginx)
  0.0.0.0:8766   -> /admin     (tailnet uniquement, filtrage par IP)

Admin : recherche/filtre, statuts new/done/spam, corbeille (suppression
réversible, purgée automatiquement après 30 jours), suppression définitive,
actions groupées (spam → corbeille, vider la corbeille), blocage par empreinte
d'IP, export CSV. Actions uniquement en POST avec jeton CSRF à usage unique.

Aucun secret ni contenu de message dans les journaux. Les variables
RR_CONTACT_DB / RR_CONTACT_FORM_PORT / RR_CONTACT_ADMIN_PORT permettent un test
local sans toucher à la base de production.
"""

import csv
import html
import io
import ipaddress
import logging
import os
import re
import secrets
import sqlite3
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

DB_PATH = os.environ.get("RR_CONTACT_DB", "/var/lib/riversrock-contact/messages.sqlite")
FORM_PORT = int(os.environ.get("RR_CONTACT_FORM_PORT", "8765"))
ADMIN_PORT = int(os.environ.get("RR_CONTACT_ADMIN_PORT", "8766"))
TAILNET = ipaddress.ip_network("100.64.0.0/10")
RATE_LIMIT = 5
RATE_WINDOW = 3600
TOKEN_TTL = 900
TRASH_TTL_DAYS = 30
PURGE_INTERVAL = 12 * 3600
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
URL_RE = re.compile(r"https?://|www\.", re.I)
SPAM_TERMS = (
    "backlink", "référencement", "referencement", "crypto", "bitcoin",
    "casino", "viagra", "escort", "google ads", "emailing", "newsletter",
    "seo)", "seo,", "seo ", "classement google",
)

TOKENS = {}
TOKEN_LOCK = threading.Lock()


def setup_logging():
    for directory in ("/var/log/headless-setup/riversrock-contact", "/tmp"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "riversrock-contact.log")
            handle = logging.FileHandler(path)
            break
        except OSError:
            continue
    else:
        handle = logging.StreamHandler()
    logging.basicConfig(
        level=logging.INFO,
        handlers=[handle],
        format="%(asctime)s %(levelname)s %(message)s",
    )
    return logging.getLogger("riversrock-contact")


LOG = setup_logging()


def ip_hash(ip):
    import hashlib

    return hashlib.sha256(("riversrock-contact|" + ip).encode()).hexdigest()[:16]


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def new_token():
    token = secrets.token_urlsafe(24)
    now = time.monotonic()
    with TOKEN_LOCK:
        for key, expiry in list(TOKENS.items()):
            if expiry < now:
                TOKENS.pop(key, None)
        TOKENS[token] = now + TOKEN_TTL
    return token


def consume_token(token):
    with TOKEN_LOCK:
        expiry = TOKENS.pop(token, None)
    return expiry is not None and expiry >= time.monotonic()


def db():
    con = sqlite3.connect(DB_PATH, timeout=10)
    con.execute(
        """CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'new',
            ip_hash TEXT NOT NULL
        )"""
    )
    cols = {row[1] for row in con.execute("PRAGMA table_info(messages)")}
    if "deleted_at" not in cols:
        con.execute("ALTER TABLE messages ADD COLUMN deleted_at TEXT")
    con.execute(
        "CREATE TABLE IF NOT EXISTS blocked_senders ("
        "ip_hash TEXT PRIMARY KEY, created_at TEXT NOT NULL)"
    )
    con.commit()
    return con


def looks_like_spam(name, email, message):
    text = ("%s %s %s" % (name, email, message)).lower()
    return len(URL_RE.findall(message)) >= 2 or sum(term in text for term in SPAM_TERMS) >= 2


def purge_expired_trash(days=TRASH_TTL_DAYS):
    """Supprime définitivement les messages en corbeille depuis plus de `days` jours."""
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat(
        timespec="seconds"
    )
    with db() as con:
        cur = con.execute(
            "DELETE FROM messages WHERE deleted_at IS NOT NULL AND deleted_at < ?",
            (cutoff,),
        )
        removed = cur.rowcount
    if removed:
        LOG.info("trash purge removed=%d older_than_days=%d", removed, days)
    return removed


def purge_loop():
    while True:
        try:
            purge_expired_trash()
        except Exception as exc:  # le service doit survivre à une purge ratée
            LOG.error("trash purge error: %s", exc)
        time.sleep(PURGE_INTERVAL)


class FormHandler(BaseHTTPRequestHandler):
    server_version = "RiversRockContact/1.1"

    def log_message(self, fmt, *args):
        LOG.info("http %s", fmt % args)

    def do_GET(self):
        if urlparse(self.path).path == "/healthz":
            self.send_json(200, {"status": "ok"})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):
        if urlparse(self.path).path != "/contact":
            self.send_json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > 65536:
            self.send_json(413, {"error": "invalid body size"})
            return
        raw = self.rfile.read(length).decode("utf-8", "replace")
        data = parse_qs(raw, keep_blank_values=True)
        get = lambda k: (data.get(k, [""])[0] or "").strip()

        client = self.headers.get("X-Real-IP") or self.client_address[0]
        hashed = ip_hash(client)

        # Honeypot et liste de blocage : réponse identique, rien n'est enregistré.
        if get("_website"):
            LOG.info("contact honeypot rejected ip_hash=%s", hashed)
            self.redirect()
            return
        with db() as con:
            if con.execute("SELECT 1 FROM blocked_senders WHERE ip_hash=?", (hashed,)).fetchone():
                LOG.info("contact blocked ip_hash=%s", hashed)
                self.redirect()
                return

        name, email, message = get("nom"), get("email"), get("message")
        if not (1 <= len(name) <= 100) or not EMAIL_RE.match(email) or len(email) > 254:
            self.send_json(400, {"error": "champs invalides"})
            LOG.info("contact invalid ip_hash=%s", hashed)
            return
        if not (1 <= len(message) <= 5000):
            self.send_json(400, {"error": "message invalide"})
            LOG.info("contact invalid ip_hash=%s", hashed)
            return

        try:
            with db() as con:
                since = (datetime.now(timezone.utc) - timedelta(seconds=RATE_WINDOW)).isoformat(
                    timespec="seconds"
                )
                count = con.execute(
                    "SELECT COUNT(*) FROM messages WHERE ip_hash=? AND created_at>=?",
                    (hashed, since),
                ).fetchone()[0]
                if count >= RATE_LIMIT:
                    LOG.info("contact rate-limited ip_hash=%s", hashed)
                    self.send_json(429, {"error": "trop d'envois"})
                    return
                status = "spam" if looks_like_spam(name, email, message) else "new"
                con.execute(
                    "INSERT INTO messages(created_at,name,email,message,status,ip_hash,deleted_at) "
                    "VALUES(?,?,?,?,?,?,NULL)",
                    (utc_now(), name, email, message, status, hashed),
                )
            LOG.info("contact stored ip_hash=%s status=%s", hashed, status)
            self.redirect()
        except sqlite3.Error as exc:
            LOG.error("contact db error: %s", exc)
            self.send_json(500, {"error": "erreur interne"})

    def redirect(self):
        self.send_response(303)
        self.send_header("Location", "/?sent=1#contact")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def send_json(self, code, payload):
        import json

        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class AdminHandler(BaseHTTPRequestHandler):
    server_version = "RiversRockContactAdmin/2.0"

    def log_message(self, fmt, *args):
        LOG.info("admin %s", fmt % args)

    def allowed(self):
        ip = ipaddress.ip_address(self.client_address[0])
        return ip.is_loopback or ip in TAILNET

    def denied(self):
        LOG.info("admin denied ip=%s", self.client_address[0])
        self.send_response(403)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        if not self.allowed():
            self.denied()
            return
        parts = urlparse(self.path)
        q = parse_qs(parts.query)
        if parts.path == "/healthz":
            self.respond(200, b"ok", "text/plain")
            return
        if parts.path != "/admin":
            self.respond(404, b"not found", "text/plain")
            return
        if "export" in q:
            self.export_csv(q.get("view", [""])[0] == "trash")
            return

        view = "trash" if q.get("view", [""])[0] == "trash" else "inbox"
        status = q.get("status", [""])[0]
        search = q.get("q", [""])[0][:100]
        clauses = ["deleted_at IS NOT NULL"] if view == "trash" else ["deleted_at IS NULL"]
        params = []
        if view == "inbox" and status in ("new", "done", "spam"):
            clauses.append("status=?")
            params.append(status)
        if search:
            clauses.append("(name LIKE ? OR email LIKE ? OR message LIKE ?)")
            params.extend(["%" + search + "%"] * 3)
        where = " WHERE " + " AND ".join(clauses)
        with db() as con:
            rows = con.execute(
                "SELECT id,created_at,name,email,message,status,ip_hash FROM messages"
                + where + " ORDER BY id DESC LIMIT 200",
                params,
            ).fetchall()
            counts = dict(
                con.execute(
                    "SELECT status, COUNT(*) FROM messages WHERE deleted_at IS NULL GROUP BY status"
                ).fetchall()
            )
            trash_count = con.execute(
                "SELECT COUNT(*) FROM messages WHERE deleted_at IS NOT NULL"
            ).fetchone()[0]

        self.respond(200, self.render(rows, counts, trash_count, view, status, search), "text/html; charset=utf-8")

    def do_POST(self):
        if not self.allowed():
            self.denied()
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > 8192:
            self.respond(400, b"invalid body", "text/plain")
            return
        data = parse_qs(self.rfile.read(length).decode("utf-8", "replace"))
        get = lambda k: (data.get(k, [""])[0] or "")
        token, action = get("token"), get("action")
        if not consume_token(token):
            LOG.info("admin action rejected token invalid ip_hash=%s", ip_hash(self.client_address[0]))
            self.respond(403, b"invalid token", "text/plain")
            return
        bulk = action in ("trash_all_spam", "purge_trash")
        rid = None
        if not bulk:
            try:
                rid = int(get("id"))
            except ValueError:
                self.respond(400, b"invalid id", "text/plain")
                return

        with db() as con:
            if action == "trash_all_spam":
                con.execute(
                    "UPDATE messages SET deleted_at=? WHERE status='spam' AND deleted_at IS NULL",
                    (utc_now(),),
                )
            elif action == "purge_trash":
                con.execute("DELETE FROM messages WHERE deleted_at IS NOT NULL")
            elif action == "mark_done":
                con.execute("UPDATE messages SET status='done' WHERE id=? AND deleted_at IS NULL", (rid,))
            elif action == "mark_spam":
                con.execute("UPDATE messages SET status='spam' WHERE id=? AND deleted_at IS NULL", (rid,))
            elif action == "delete":
                con.execute(
                    "UPDATE messages SET deleted_at=? WHERE id=? AND deleted_at IS NULL",
                    (utc_now(), rid),
                )
            elif action == "restore":
                con.execute("UPDATE messages SET deleted_at=NULL WHERE id=? AND deleted_at IS NOT NULL", (rid,))
            elif action == "purge":
                con.execute("DELETE FROM messages WHERE id=? AND deleted_at IS NOT NULL", (rid,))
            elif action == "block":
                row = con.execute("SELECT ip_hash FROM messages WHERE id=?", (rid,)).fetchone()
                if row:
                    con.execute(
                        "INSERT OR IGNORE INTO blocked_senders(ip_hash,created_at) VALUES(?,?)",
                        (row[0], utc_now()),
                    )
            else:
                self.respond(400, b"invalid action", "text/plain")
                return
        LOG.info("admin action=%s id=%s ip_hash=%s", action, rid if rid is not None else "-", ip_hash(self.client_address[0]))
        target = "/admin?view=trash" if action in ("delete", "purge", "trash_all_spam", "purge_trash") else "/admin"
        self.send_response(303)
        self.send_header("Location", target)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def action_form(self, token, action, label, rid=None, confirm=None):
        esc = lambda s: html.escape(str(s), quote=True)
        confirm_attr = ""
        if confirm:
            confirm_attr = " onsubmit=\"return confirm('%s')\"" % esc(confirm)
        id_field = "" if rid is None else (
            "<input type='hidden' name='id' value='%s'>" % esc(rid)
        )
        return (
            "<form method='post' action='/admin' style='display:inline'%s>"
            "<input type='hidden' name='token' value='%s'>%s"
            "<input type='hidden' name='action' value='%s'>"
            "<button type='submit'>%s</button></form>"
        ) % (confirm_attr, esc(token), id_field, esc(action), esc(label))

    def form(self, token, rid, action, label):
        return self.action_form(token, action, label, rid=rid)

    def render(self, rows, counts, trash_count, view, status, search):
        esc = lambda s: html.escape(str(s), quote=True)
        token = new_token()
        if view == "trash":
            bulk = self.action_form(
                token, "purge_trash",
                "Vider la corbeille (%d)" % trash_count,
                confirm="Supprimer definitivement le contenu de la corbeille ?",
            ) if trash_count else ""
            hint = "<p class='hint'>La corbeille est vidée automatiquement après 30 jours.</p>"
        else:
            bulk = self.action_form(
                token, "trash_all_spam",
                "Tout le spam vers la corbeille (%d)" % counts.get("spam", 0),
                confirm="Deplacer tous les messages spam vers la corbeille ?",
            ) if counts.get("spam") else ""
            hint = ""
        parts = [
            "<!doctype html><html lang='fr'><meta charset='utf-8'>",
            "<meta name='viewport' content='width=device-width,initial-scale=1'>",
            "<title>Rivers Rock — messages</title>",
            "<style>body{font:14px sans-serif;background:#111;color:#eee;padding:20px}"
            "table{border-collapse:collapse;width:100%}td,th{border:1px solid #444;padding:8px;vertical-align:top}"
            "a{color:#FF6B33}button{background:#222;color:#eee;border:1px solid #555;padding:3px 6px;cursor:pointer}"
            ".new{color:#FF6B33}.done{color:#8a8a8a}.spam{color:#caa}.hint{color:#8a8a8a;font-size:12px}\n"
            "form{display:inline}</style>",
            "<h1>Rivers Rock — messages reçus</h1>",
            "<p>Nouveaux : %d · traités : %d · spam : %d · corbeille : %d</p>"
            % (counts.get("new", 0), counts.get("done", 0), counts.get("spam", 0), trash_count),
            "<p><a href='/admin'>Boîte de réception</a> · "
            "<a href='/admin?status=new'>Nouveaux</a> · "
            "<a href='/admin?status=done'>Traités</a> · "
            "<a href='/admin?status=spam'>Spam</a> · "
            "<a href='/admin?view=trash'>Corbeille (%d)</a></p>" % trash_count,
            "<form method='get' action='/admin'><input name='q' value='%s' placeholder='Rechercher'>"
            "<button type='submit'>Chercher</button></form>" % esc(search),
            bulk,
            hint,
            "<p><a href='/admin?export=csv%s'>Exporter CSV</a> — %d affiché(s)</p>"
            % ("&view=trash" if view == "trash" else "", len(rows)),
            "<table><tr><th>#</th><th>Date (UTC)</th><th>Nom</th><th>E-mail</th>"
            "<th>Message</th><th>Statut</th><th>Actions</th></tr>",
        ]
        for rid, created, name, email, msg, msg_status, _hash in rows:
            actions = []
            if view == "trash":
                actions = [self.form(token, rid, "restore", "Restaurer"),
                           self.form(token, rid, "purge", "Supprimer définitivement")]
            else:
                if msg_status != "done":
                    actions.append(self.form(token, rid, "mark_done", "Traité"))
                if msg_status != "spam":
                    actions.append(self.form(token, rid, "mark_spam", "Spam"))
                actions.append(self.form(token, rid, "block", "Bloquer"))
                actions.append(self.form(token, rid, "delete", "Supprimer"))
            parts.append(
                "<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>"
                "<td class='%s'>%s</td><td>%s</td></tr>"
                % (
                    esc(rid), esc(created), esc(name), esc(email), esc(msg),
                    esc(msg_status), esc(msg_status), " ".join(actions),
                )
            )
        parts.append("</table></html>")
        return "".join(parts).encode()

    def export_csv(self, trash):
        where = "deleted_at IS NOT NULL" if trash else "deleted_at IS NULL"
        with db() as con:
            rows = con.execute(
                "SELECT id,created_at,name,email,message,status FROM messages WHERE "
                + where + " ORDER BY id",
            ).fetchall()
        out = io.StringIO(newline="")
        writer = csv.writer(out)
        writer.writerow(["id", "created_at", "name", "email", "message", "status"])
        writer.writerows(rows)
        body = out.getvalue().encode("utf-8-sig")
        self.send_response(200)
        self.send_header("Content-Type", "text/csv; charset=utf-8")
        self.send_header("Content-Disposition", 'attachment; filename="riversrock-messages.csv"')
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def respond(self, code, body, content_type):
        if isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def serve(port, handler):
    httpd = ThreadingHTTPServer(("0.0.0.0" if port == ADMIN_PORT else "127.0.0.1", port), handler)
    httpd.daemon_threads = True
    LOG.info("listening on port %d", port)
    httpd.serve_forever()


if __name__ == "__main__":
    db()
    if "--purge-trash" in sys.argv[1:]:
        print(purge_expired_trash())
        raise SystemExit(0)
    threads = [
        threading.Thread(target=serve, args=(FORM_PORT, FormHandler), daemon=True),
        threading.Thread(target=serve, args=(ADMIN_PORT, AdminHandler), daemon=True),
        threading.Thread(target=purge_loop, daemon=True),
    ]
    for thread in threads:
        thread.start()
    LOG.info("service ready")
    for thread in threads:
        thread.join()
