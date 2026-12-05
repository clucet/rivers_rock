#!/bin/bash
# Sauvegarde quotidienne de la base du formulaire Rivers Rock (SQLite, à chaud).
# Appelé par cron sous l'utilisateur riversrock. Aucun contenu de message journalisé.
set -euo pipefail
umask 077

DB=${RR_CONTACT_DB:-/var/lib/riversrock-contact/messages.sqlite}
DIR=${RR_BACKUP_DIR:-/opt/backups/riversrock-contact}
LOG=${RR_BACKUP_LOG:-/var/log/headless-setup/riversrock-contact/backup.log}
RETENTION_DAYS=${RR_BACKUP_RETENTION_DAYS:-30}

mkdir -p "$DIR" "$(dirname "$LOG")"
log() { echo "$(date '+%F %T') $*" >> "$LOG"; }
trap 'log "ERREUR ligne $LINENO"' ERR

[ -r "$DB" ] || { log "ERREUR base illisible: $DB"; exit 1; }

TS=$(date +%Y%m%d_%H%M%S)
TMP="$DIR/.messages_$TS.sqlite"
OUT="$DIR/messages_$TS.sqlite.gz"

ROWS=$(python3 - "$DB" "$TMP" <<'PY'
import sqlite3
import sys

source_uri = "file:%s?mode=ro" % sys.argv[1]
src = sqlite3.connect(source_uri, uri=True, timeout=30)
dst = sqlite3.connect(sys.argv[2])
try:
    src.backup(dst)
    dst.commit()
    check = dst.execute("PRAGMA integrity_check").fetchone()[0]
    if check != "ok":
        raise SystemExit("integrity_check: %s" % check)
    print(dst.execute("SELECT COUNT(*) FROM messages").fetchone()[0])
finally:
    dst.close()
    src.close()
PY
)

gzip -c "$TMP" > "$OUT.tmp"
mv "$OUT.tmp" "$OUT"
rm -f "$TMP"
chmod 600 "$OUT"

SIZE=$(stat -c %s "$OUT")
REMOVED=$(find "$DIR" -maxdepth 1 -name 'messages_*.sqlite.gz' \
    -mtime +"$RETENTION_DAYS" -print -delete | wc -l)
log "backup=$OUT size=$SIZE messages=$ROWS retention_deleted=$REMOVED"
