#!/usr/bin/env python3
"""Cartes de set Rivers Rock — 4 cartes de 100 × 141 mm par feuille A4.

Recto : numéro, artiste, titre, BPM, transposition.
Verso : paroles de la chanson, abrégées pour les textes répétitifs.
Impression A4 recto-verso, 2 × 2 cartes, marges de 5 mm (zone imprimable du
Brother DCP-L3560CDW : 4,2 mm par bord). Les cartes ne touchent plus les bords
de la feuille : le retournement recto/verso ne décale plus l'impression.

Usage :
    python3 scripts/generate_cards.py                 # duplex bords longs
    python3 scripts/generate_cards.py --binding short # duplex bords courts
    python3 scripts/generate_cards.py --test          # feuille de contrôle

Le PDF produit est prêt pour une impression recto-verso sans mise à l'échelle.
"""

import argparse
import ast
import importlib.util
import math
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(__file__))

from reportlab.lib.colors import Color
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from logoutils import (
    ANTON_PATH,
    INTERTIGHT_PATH,
    JETBRAINS_PATH,
    draw_grain_pdf,
)
from palette import ROCK_BRUT as CFG
from setlist_data import LOWER, SETLIST_WEB

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(
    HERE, "..", "propositions", "02-rock-brut", "assets", "pdf", "cartes-set-4up.pdf"
)

# ── Identité visuelle ────────────────────────────────────────────────────────

NOIR = CFG.rl("noir")
ACCENT = CFG.rl("accent")
BLANC = CFG.rl("blanc")
GRIS = CFG.rl("gris_acier")

# ── Géométrie ────────────────────────────────────────────────────────────────

# 4 cartes 100 × 141 mm (≈ A6) par A4, avec 5 mm de marge de chaque côté :
# la zone non imprimable du Brother (4,2 mm) ne rogne plus les cartes et le
# retournement recto/verso reste aligné.
CARD_W, CARD_H = 100 * mm, 141 * mm
PAGE_W, PAGE_H = A4
COLS, ROWS = 2, 2
GAP_X, GAP_Y = 0, 0
MARGIN_X = (PAGE_W - (COLS * CARD_W + (COLS - 1) * GAP_X)) / 2
MARGIN_Y = (PAGE_H - (ROWS * CARD_H + (ROWS - 1) * GAP_Y)) / 2

FONT_TITLE = "Anton"
FONT_BODY = "InterTight"
FONT_DATA = "JetBrainsMono"


def register_fonts():
    for name, path in (
        (FONT_TITLE, ANTON_PATH),
        (FONT_BODY, INTERTIGHT_PATH),
        (FONT_DATA, JETBRAINS_PATH),
    ):
        if not path or not os.path.exists(path):
            raise RuntimeError(f"Police introuvable pour {name} : {path}")
        pdfmetrics.registerFont(TTFont(name, path))


# ── Données ──────────────────────────────────────────────────────────────────


def normalize(text):
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii").lower()
    text = re.sub(r"[^a-z0-9]+", "", text)
    if text.startswith("the"):
        text = text[3:]
    return text


def load_base_lyrics():
    """Lit SONGS dans generate_lyrics.py sans exécuter le script."""
    path = os.path.join(HERE, "generate_lyrics.py")
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            getattr(target, "id", None) == "SONGS" for target in node.targets
        ):
            return ast.literal_eval(node.value)
    return []


def load_extra_lyrics():
    path = os.path.join(HERE, "lyrics_extra.py")
    if not os.path.exists(path):
        return {}
    spec = importlib.util.spec_from_file_location("lyrics_extra", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    extra = dict(getattr(module, "LYRICS_EXTRA", {}))
    extra.update(getattr(module, "LYRICS_SHORT", {}))  # versions abrégées prioritaires
    return extra


def build_lyrics_map():
    mapping = {}
    for song in load_base_lyrics():
        key = normalize(song["title"])
        mapping[key] = song["lyrics"]
        if key == "jumpinjackflash":
            mapping["jumpingjackflash"] = song["lyrics"]
    return mapping


def lyrics_for(card, base_map, extra):
    if card["title"] in extra:
        raw = extra[card["title"]]
    elif normalize(card["title"]) in extra:
        raw = extra[normalize(card["title"])]
    else:
        raw = base_map.get(normalize(card["title"]))
        if raw is None and card["title_key"]:
            raw = base_map.get(normalize(card["title_key"]))
    if not raw:
        return None
    if isinstance(raw[0], str):
        return [("", raw)]
    return raw


def build_cards():
    cards = []
    for index, (_, artist, title, bpm) in enumerate(SETLIST_WEB):
        display_title = title or artist.title()
        display_artist = artist if title else "Traditionnel italien"
        cards.append(
            {
                "num": index + 1,
                "artist": display_artist,
                "title": display_title,
                "title_key": title,
                "bpm": bpm,
                "lowered": index in LOWER,
            }
        )
    return cards


def test_cards():
    return [
        {
            "num": i + 1,
            "artist": "FEUILLE DE TEST",
            "title": f"CARTE {letter}",
            "title_key": f"CARTE {letter}",
            "bpm": 0,
            "lowered": False,
            "lyrics": [
                ("", [f"DOS DE LA CARTE {letter}."]),
                ("", ["Si ce texte est bien au dos de la même carte, le duplex est correct."]),
                ("", ["Sinon, relancez avec --binding short (ou long)."]),
            ],
        }
        for i, letter in enumerate("ABCD")
    ]


# ── Helpers texte ────────────────────────────────────────────────────────────


def wrap_text(text, font, size, max_width):
    words = text.split()
    if not words:
        return [""]
    lines, current = [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if pdfmetrics.stringWidth(candidate, font, size) <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def fit_single_line(text, font, size, max_width, min_size=4.5):
    while size > min_size and pdfmetrics.stringWidth(text, font, size) > max_width:
        size -= 0.25
    return size


def fit_title(text, max_width, max_lines=3, max_size=25, min_size=10):
    text = text.upper()
    for size in [max_size - i * 0.5 for i in range(int((max_size - min_size) * 2) + 1)]:
        lines = wrap_text(text, FONT_TITLE, size, max_width)
        if len(lines) <= max_lines:
            return size, lines
    size = min_size
    lines = wrap_text(text, FONT_TITLE, size, max_width)
    return size, lines[:max_lines]


# ── Dessin ───────────────────────────────────────────────────────────────────


def draw_logo(cv, cx, cy, radius):
    """Hexagone Rock Brut + monogramme RR centré optiquement."""
    import math as _math

    points = [
        (
            cx + radius * _math.cos(_math.radians(60 * i - 30)),
            cy + radius * _math.sin(_math.radians(60 * i - 30)),
        )
        for i in range(6)
    ]

    cv.setStrokeColor(ACCENT)
    cv.setLineWidth(1.4)
    for i in range(6):
        if i == 4:  # ouverture en haut à gauche
            continue
        cv.line(
            points[i][0],
            points[i][1],
            points[(i + 1) % 6][0],
            points[(i + 1) % 6][1],
        )

    inner = [(cx + (px - cx) * 0.85, cy + (py - cy) * 0.85) for px, py in points]
    cv.setStrokeColor(BLANC)
    cv.setLineWidth(0.7)
    for i in range(6):
        cv.line(
            inner[i][0],
            inner[i][1],
            inner[(i + 1) % 6][0],
            inner[(i + 1) % 6][1],
        )

    font_size = radius * 0.95
    cv.setFillColor(BLANC)
    cv.setFont(FONT_TITLE, font_size)
    text_w = pdfmetrics.stringWidth("RR", FONT_TITLE, font_size)
    cv.drawString(cx - text_w / 2, cy - font_size * 0.36, "RR")


def draw_chevrons(cv, cx, cy, width):
    """Deux chevrons sous le monogramme, comme sur le site."""
    chevron_w = width * 0.42
    gap = width * 0.16
    for side, alpha in ((-1, 1.0), (1, 0.35)):
        center = cx + side * (chevron_w + gap) / 2
        x0 = center - chevron_w / 2
        cv.setStrokeColor(Color(ACCENT.red, ACCENT.green, ACCENT.blue, alpha=alpha))
        cv.setLineWidth(1.2)
        path = cv.beginPath()
        path.moveTo(x0, cy)
        path.lineTo(x0 + chevron_w / 2, cy + 2.6 * mm)
        path.lineTo(x0 + chevron_w, cy)
        cv.drawPath(path, stroke=1, fill=0)


def draw_frame(cv):
    cv.setStrokeColor(ACCENT)
    cv.setLineWidth(0.8)
    margin = 3 * mm
    cv.rect(margin, margin, CARD_W - 2 * margin, CARD_H - 2 * margin, stroke=1, fill=0)


def draw_grain(cv, seed):
    cv.saveState()
    clip = cv.beginPath()
    clip.rect(0, 0, CARD_W, CARD_H)
    cv.clipPath(clip, stroke=0, fill=0)
    draw_grain_pdf(cv, CARD_W, CARD_H, count=420, seed=seed, alpha_min=0.01, alpha_max=0.045)
    cv.restoreState()


def draw_front(cv, x, y, card, total):
    cv.saveState()
    cv.translate(x, y)

    cv.setFillColor(NOIR)
    cv.rect(0, 0, CARD_W, CARD_H, stroke=0, fill=1)
    draw_grain(cv, card["num"])
    draw_frame(cv)

    # Numéro et marque
    cv.setFillColor(ACCENT)
    cv.setFont(FONT_DATA, 10)
    cv.drawString(7 * mm, CARD_H - 11 * mm, f"{card['num']:02d}")

    cv.setFillColor(Color(1, 1, 1, alpha=0.45))
    cv.setFont(FONT_DATA, 4.5)
    cv.drawRightString(CARD_W - 7 * mm, CARD_H - 10.5 * mm, "SET")

    # Logo
    draw_logo(cv, CARD_W / 2, CARD_H - 23 * mm, 6.2 * mm)
    cv.setFillColor(BLANC)
    cv.setFont(FONT_TITLE, 7)
    cv.drawCentredString(CARD_W / 2, CARD_H - 33.5 * mm, "RIVERS ROCK")

    draw_chevrons(cv, CARD_W / 2, CARD_H - 41 * mm, 22 * mm)

    # Artiste
    artist = card["artist"].upper()
    artist_size = fit_single_line(artist, FONT_DATA, 7.5, CARD_W - 14 * mm)
    cv.setFillColor(ACCENT)
    cv.setFont(FONT_DATA, artist_size)
    cv.drawCentredString(CARD_W / 2, CARD_H - 51 * mm, artist)

    # Titre
    max_w = CARD_W - 14 * mm
    size, lines = fit_title(card["title"], max_w)
    leading = size * 1.02
    block_top = CARD_H - 60 * mm
    cv.setFillColor(BLANC)
    cv.setFont(FONT_TITLE, size)
    for i, line in enumerate(lines):
        cv.drawCentredString(CARD_W / 2, block_top - i * leading, line)

    # BPM
    cv.setFillColor(Color(1, 1, 1, alpha=0.8))
    cv.setFont(FONT_DATA, 8.5)
    cv.drawCentredString(CARD_W / 2, 16 * mm, f"{card['bpm']} BPM" if card["bpm"] else "—")

    # Transposition
    if card["lowered"]:
        bw, bh = 24 * mm, 6 * mm
        bx, by = (CARD_W - bw) / 2, 24 * mm
        cv.setFillColor(ACCENT)
        cv.rect(bx, by, bw, bh, stroke=0, fill=1)
        cv.setFillColor(NOIR)
        cv.setFont(FONT_DATA, 6)
        cv.drawCentredString(CARD_W / 2, by + 2.1 * mm, "1 TON EN DESSOUS")

    # Pied
    cv.setFillColor(Color(1, 1, 1, alpha=0.3))
    cv.setFont(FONT_DATA, 4.2)
    cv.drawCentredString(CARD_W / 2, 7 * mm, f"RIVERS ROCK · {card['num']:02d}/{total}")

    cv.restoreState()


def build_lyric_items(lyrics, size, max_width):
    items = []
    for section, lines in lyrics:
        if section:
            items.append(("section", section.upper()))
        for line in lines:
            if not line.strip():
                items.append(("gap", ""))
            else:
                for wrapped in wrap_text(line, FONT_BODY, size, max_width):
                    items.append(("line", wrapped))
        items.append(("gap", ""))
    return items


def lyrics_height(items, size):
    height = 0
    for kind, _ in items:
        if kind == "section":
            height += size + 2
        elif kind == "gap":
            height += size * 0.35
        else:
            height += size * 1.14
    return height


def draw_lyrics(cv, card, lyrics):
    x = 6 * mm
    top = CARD_H - 26 * mm
    bottom = 10 * mm
    max_w = CARD_W - 12 * mm
    avail = top - bottom

    if not lyrics:
        cv.setFillColor(ACCENT)
        cv.setFont(FONT_TITLE, 9.5)
        cv.drawCentredString(CARD_W / 2, top - 30 * mm, "PAROLES À COMPLÉTER")
        cv.setFillColor(Color(1, 1, 1, alpha=0.55))
        cv.setFont(FONT_BODY, 5.2)
        msg = "Ajoutez le texte dans scripts/lyrics_extra.py"
        for i, line in enumerate(wrap_text(msg, FONT_BODY, 5.2, max_w - 6 * mm)):
            cv.drawCentredString(CARD_W / 2, top - 40 * mm - i * 6.2, line)
        return

    size = 7.5
    items = build_lyric_items(lyrics, size, max_w)
    while size > 3.6 and lyrics_height(items, size) > avail:
        size -= 0.25
        items = build_lyric_items(lyrics, size, max_w)

    leading = size * 1.14
    y = top - size
    for kind, text in items:
        if kind == "section":
            y -= 2
            cv.setFillColor(ACCENT)
            cv.setFont(FONT_BODY, size * 0.9)
            cv.drawString(x, y, text)
            y -= size
        elif kind == "gap":
            y -= size * 0.35
        else:
            cv.setFillColor(Color(1, 1, 1, alpha=0.88))
            cv.setFont(FONT_BODY, size)
            cv.drawString(x, y, text)
            y -= leading


def draw_back(cv, x, y, card, total, lyrics, rotation=0):
    cv.saveState()
    cx, cy = x + CARD_W / 2, y + CARD_H / 2
    if rotation:
        cv.translate(cx, cy)
        cv.rotate(rotation)
        cv.translate(-cx, -cy)
    cv.translate(x, y)

    cv.setFillColor(NOIR)
    cv.rect(0, 0, CARD_W, CARD_H, stroke=0, fill=1)
    draw_grain(cv, card["num"] + 100)
    draw_frame(cv)

    # En-tête
    cv.setFillColor(ACCENT)
    cv.setFont(FONT_DATA, 6)
    cv.drawString(7 * mm, CARD_H - 8 * mm, f"{card['num']:02d}")

    title_size, title_lines = fit_title(
        card["title"], CARD_W - 22 * mm, max_lines=2, max_size=8.5, min_size=5.5
    )
    cv.setFillColor(ACCENT)
    cv.setFont(FONT_TITLE, title_size)
    for i, line in enumerate(title_lines):
        cv.drawString(7 * mm, CARD_H - 13 * mm - i * title_size * 1.05, line)

    artist_size = fit_single_line(card["artist"].upper(), FONT_DATA, 4.6, CARD_W - 14 * mm, 3.5)
    cv.setFillColor(Color(1, 1, 1, alpha=0.45))
    cv.setFont(FONT_DATA, artist_size)
    cv.drawString(7 * mm, CARD_H - 19.5 * mm, card["artist"].upper())

    cv.setStrokeColor(ACCENT)
    cv.setLineWidth(0.6)
    cv.line(7 * mm, CARD_H - 22.5 * mm, CARD_W - 7 * mm, CARD_H - 22.5 * mm)

    draw_lyrics(cv, card, lyrics)

    cv.setFillColor(Color(1, 1, 1, alpha=0.28))
    cv.setFont(FONT_DATA, 3.8)
    cv.drawCentredString(CARD_W / 2, 5.5 * mm, f"RIVERS ROCK · {card['num']:02d}/{total}")

    cv.restoreState()


def draw_cut_marks(cv, x, y):
    cv.saveState()
    cv.setStrokeColor(Color(0, 0, 0, alpha=0.35))
    cv.setLineWidth(0.4)
    off, length = 1.5 * mm, 3 * mm
    for cx, cy, sx, sy in (
        (x, y, -1, -1),
        (x + CARD_W, y, 1, -1),
        (x, y + CARD_H, -1, 1),
        (x + CARD_W, y + CARD_H, 1, 1),
    ):
        cv.line(cx + sx * off, cy, cx + sx * (off + length), cy)
        cv.line(cx, cy + sy * off, cx, cy + sy * (off + length))
    cv.restoreState()


def slot_origin(col, row):
    x = MARGIN_X + col * (CARD_W + GAP_X)
    y = PAGE_H - MARGIN_Y - (row + 1) * CARD_H - row * GAP_Y
    return x, y


def draw_sheet_label(cv, text):
    cv.setFillColor(Color(0, 0, 0, alpha=0.35))
    cv.setFont(FONT_DATA, 5.5)
    cv.drawCentredString(PAGE_W / 2, 7 * mm, text)


def generate(output, binding="long", test=False):
    register_fonts()
    cards = test_cards() if test else build_cards()
    base_map = {} if test else build_lyrics_map()
    extra = {} if test else load_extra_lyrics()
    for card in cards:
        if "lyrics" not in card:
            card["lyrics"] = lyrics_for(card, base_map, extra)

    cv = canvas.Canvas(output, pagesize=A4)
    cv.setTitle("Rivers Rock — Cartes de set")
    cv.setAuthor("Rivers Rock")
    cv.setSubject("Cartes 100 × 141 mm, 4 par A4, marges 5 mm — recto/verso — paroles abrégées")

    total = len(cards)
    sheets = math.ceil(total / 4)

    for sheet in range(sheets):
        indices = [sheet * 4 + k for k in range(4) if sheet * 4 + k < total]

        # Rectos
        cv.setFillColor(BLANC)
        cv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        for k, index in enumerate(indices):
            col, row = k % COLS, k // COLS
            x, y = slot_origin(col, row)
            draw_front(cv, x, y, cards[index], total)
            draw_cut_marks(cv, x, y)
        # A6 exact : aucune marge pour l'étiquette sans recouvrir une carte.
        if GAP_X or GAP_Y:
            draw_sheet_label(cv, f"Feuille {sheet + 1}/{sheets} — RECTOS — Rivers Rock · cartes de set")
        cv.showPage()

        # Versos
        cv.setFillColor(BLANC)
        cv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        for k, index in enumerate(indices):
            col, row = k % COLS, k // COLS
            if binding == "long":
                back_col, back_row, rotation = 1 - col, row, 0
            else:
                back_col, back_row, rotation = 1 - col, 1 - row, 180
            x, y = slot_origin(back_col, back_row)
            draw_back(cv, x, y, cards[index], total, cards[index]["lyrics"], rotation)
            draw_cut_marks(cv, x, y)
        if GAP_X or GAP_Y:
            draw_sheet_label(
                cv,
                f"Feuille {sheet + 1}/{sheets} — VERSOS ({'bords longs' if binding == 'long' else 'bords courts'}) — Rivers Rock",
            )
        cv.showPage()

    cv.save()
    print(f"Cartes générées : {output}")
    print(f"  {total} cartes — {sheets} feuilles A4 — reliure {binding}")


def main():
    parser = argparse.ArgumentParser(description="Génère les cartes de set Rivers Rock.")
    parser.add_argument(
        "--binding",
        choices=("long", "short"),
        default="long",
        help="Sens du recto-verso : bords longs (défaut) ou bords courts.",
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Génère une feuille de contrôle pour vérifier l'alignement recto/verso.",
    )
    parser.add_argument("--output", default=OUTPUT, help="Chemin du PDF de sortie.")
    args = parser.parse_args()
    generate(args.output, binding=args.binding, test=args.test)


if __name__ == "__main__":
    main()
