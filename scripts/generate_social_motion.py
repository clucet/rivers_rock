#!/usr/bin/env python3
"""Versions animées des templates Instagram — identité Rock Brut.

Post  : 1080 × 1080, 4 s, boucle (feed / Reels carré).
Story : 1080 × 1920, 6 s, lecture unique.

Même composition que `scripts/generate_social.py`, animée sans dégradé ni
ombre : tracé du logo, lettres qui tombent, bandeau orange qui balaie, grain
argentique. Sortie H.264 / yuv420p, sans audio, prête pour Instagram.

Usage :
    python3 scripts/generate_social_motion.py
    python3 scripts/generate_social_motion.py --only post
    python3 scripts/generate_social_motion.py --only reel
    python3 scripts/generate_social_motion.py --only story --crf 20
"""

import argparse
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
from logoutils import ANTON_PATH

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "templates")
os.makedirs(OUT_DIR, exist_ok=True)

NOIR = (10, 10, 10)
ORANGE = (255, 59, 0)
BLANC = (255, 255, 255)
GRIS = (140, 145, 150)

FPS = 30
HANDLE = "@riversrockrouen2026"
SITE = "RIVERSROCK.FR"


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def text_width(draw, txt, font, spacing=0):
    return sum(draw.textlength(c, font=font) for c in txt) + spacing * max(0, len(txt) - 1)


def hex_points(cx, cy, r):
    return [
        (cx + r * math.cos(math.radians(60 * i - 30)),
         cy + r * math.sin(math.radians(60 * i - 30)))
        for i in range(6)
    ]


def draw_poly_progress(draw, pts, progress, color, width, skip=()):
    """Trace un polygone segment par segment, sans dépasser `progress`."""
    segs = [(i, (i + 1) % len(pts)) for i in range(len(pts)) if i not in skip]
    lengths = [math.dist(pts[a], pts[b]) for a, b in segs]
    total = sum(lengths)
    target = total * clamp(progress)
    done = 0.0
    for (a, b), length in zip(segs, lengths):
        if done >= target:
            break
        frac = clamp((target - done) / length)
        x1, y1 = pts[a]
        x2, y2 = pts[b]
        draw.line(
            [(x1, y1), (x1 + (x2 - x1) * frac, y1 + (y2 - y1) * frac)],
            fill=color,
            width=width,
        )
        done += length


def draw_logo(base, t, cx, cy, r):
    """Hexagone orange + hexagone blanc + monogramme RR, tracés puis posés."""
    draw = ImageDraw.Draw(base)
    outer = hex_points(cx, cy, r)
    inner = hex_points(cx, cy, r * 0.85)

    p_outer = clamp((t - 0.10) / 0.55)
    p_inner = clamp((t - 0.42) / 0.42)
    draw_poly_progress(draw, outer, p_outer, ORANGE, max(4, int(3 * r / 15)), skip=(4,))
    draw_poly_progress(draw, inner, p_inner, BLANC, max(2, int(1.5 * r / 15)))

    if t >= 0.82:
        font = ImageFont.truetype(ANTON_PATH, max(8, int(r * 0.8)))
        draw.text((cx, cy), "RR", fill=BLANC, font=font, anchor="mm")


def draw_title(draw, txt, cx, y, font, t, t0, spacing):
    """Chaque lettre tombe du haut, sans fondu."""
    widths = [draw.textlength(c, font=font) for c in txt]
    total = sum(widths) + spacing * max(0, len(txt) - 1)
    x = cx - total / 2
    for i, (char, width) in enumerate(zip(txt, widths)):
        p = clamp((t - (t0 + i * 0.035)) / 0.20)
        if p > 0:
            draw.text((x, y - (1 - ease_out(p)) * 70), char, font=font, fill=BLANC)
        x += width + spacing


def draw_wipe_text(base, txt, cx, y, font, t, t0, duration, color):
    """Révélation gauche → droite par masque, pas de fondu."""
    p = clamp((t - t0) / duration)
    if p <= 0:
        return
    probe = ImageDraw.Draw(base)
    width = int(math.ceil(text_width(probe, txt, font))) + 6
    height = int(font.size * 1.6) + 8
    layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    layer_draw = ImageDraw.Draw(layer)
    layer_draw.text((2, 2), txt, font=font, fill=color)
    visible = max(1, int(width * ease_out(p)))
    crop = layer.crop((0, 0, visible, height))
    base.paste(crop, (int(cx - width / 2), int(y)), crop)


def draw_bars(draw, t, w, positions):
    """Fines barres orange qui traversent l'arrière-plan en continu."""
    for y, speed, phase, length in positions:
        span = w + length
        x = (t * speed + phase) % span - length
        draw.rectangle([x, y, x + length, y + 5], fill=ORANGE)


def add_grain(img, rng, amount=8):
    arr = np.asarray(img).astype(np.int16)
    noise = rng.integers(-amount, amount + 1, size=arr.shape[:2], dtype=np.int16)
    arr = np.clip(arr + noise[..., None], 0, 255).astype(np.uint8)
    return Image.fromarray(arr)


def post_frame(t, rng):
    w = h = 1080
    img = Image.new("RGB", (w, h), NOIR)
    draw = ImageDraw.Draw(img)

    draw_bars(draw, t, w, [
        (150, 260, 0, 460),
        (925, 190, 300, 320),
    ])

    draw_logo(img, t, w / 2, 250, 62)

    f_title = ImageFont.truetype(ANTON_PATH, 72)
    f_sub = ImageFont.truetype(ANTON_PATH, 32)
    f_small = ImageFont.truetype(ANTON_PATH, 22)
    f_tag = ImageFont.truetype(ANTON_PATH, 22)

    draw_title(draw, "RIVERS ROCK", w / 2, 372, f_title, t, 0.55, 4)
    draw_wipe_text(img, "REPRISES ROCK — ROUEN", w / 2, 472, f_sub, t, 1.00, 0.42, ORANGE)

    # Filet qui se déploie sous le sous-titre.
    rule_p = clamp((t - 1.35) / 0.35)
    if rule_p > 0:
        half = 210 * ease_out(rule_p)
        draw.rectangle([w / 2 - half, 548, w / 2 + half, 551], fill=GRIS)

    draw_wipe_text(img, "5 MUSICIENS  ·  16 TITRES", w / 2, 590, f_small, t, 1.45, 0.35, GRIS)

    if t >= 1.75:
        draw_wipe_text(img, SITE, w / 2, 952, f_small, t, 1.75, 0.25, ORANGE)
        draw.text((w / 2, 1000), HANDLE, font=f_tag, fill=GRIS, anchor="mm")

    return add_grain(img, rng)


def reel_frame(t, rng):
    """Post 1:1 décliné en 9:16, contenu au-dessus de l'interface Reels."""
    w, h = 1080, 1920
    img = Image.new("RGB", (w, h), NOIR)
    draw = ImageDraw.Draw(img)

    draw_bars(draw, t, w, [
        (300, 230, 0, 520),
        (1380, 170, 260, 380),
    ])

    draw_logo(img, t, w / 2, 520, 90)

    f_title = ImageFont.truetype(ANTON_PATH, 110)
    f_sub = ImageFont.truetype(ANTON_PATH, 44)
    f_small = ImageFont.truetype(ANTON_PATH, 28)
    f_tag = ImageFont.truetype(ANTON_PATH, 26)

    draw_title(draw, "RIVERS ROCK", w / 2, 740, f_title, t, 0.55, 5)
    draw_wipe_text(img, "REPRISES ROCK — ROUEN", w / 2, 892, f_sub, t, 1.00, 0.42, ORANGE)

    rule_p = clamp((t - 1.35) / 0.35)
    if rule_p > 0:
        half = 230 * ease_out(rule_p)
        draw.rectangle([w / 2 - half, 972, w / 2 + half, 975], fill=GRIS)

    draw_wipe_text(img, "5 MUSICIENS  ·  16 TITRES", w / 2, 1030, f_small, t, 1.45, 0.35, GRIS)

    if t >= 1.75:
        draw.text((w / 2, 1190), SITE, font=f_small, fill=ORANGE, anchor="mm")
        draw.text((w / 2, 1250), HANDLE, font=f_tag, fill=GRIS, anchor="mm")

    return add_grain(img, rng)


def story_frame(t, rng):
    w, h = 1080, 1920
    img = Image.new("RGB", (w, h), NOIR)
    draw = ImageDraw.Draw(img)

    draw_bars(draw, t, w, [
        (300, 230, 0, 520),
        (1585, 170, 260, 380),
    ])

    draw_logo(img, t, w / 2, 540, 84)

    f_title = ImageFont.truetype(ANTON_PATH, 96)
    f_sub = ImageFont.truetype(ANTON_PATH, 40)
    f_mid = ImageFont.truetype(ANTON_PATH, 26)
    f_tag = ImageFont.truetype(ANTON_PATH, 22)

    draw_title(draw, "RIVERS ROCK", w / 2, 720, f_title, t, 0.55, 5)
    draw_wipe_text(img, "REPRISES ROCK — ROUEN", w / 2, 850, f_sub, t, 1.00, 0.42, ORANGE)

    rule_p = clamp((t - 1.35) / 0.35)
    if rule_p > 0:
        half = 230 * ease_out(rule_p)
        draw.rectangle([w / 2 - half, 930, w / 2 + half, 933], fill=GRIS)

    draw_wipe_text(img, "5 MUSICIENS  ·  16 TITRES", w / 2, 985, f_mid, t, 1.45, 0.35, GRIS)

    # Bandeau CTA : aplat orange, angles droits.
    cta_p = clamp((t - 1.85) / 0.30)
    if cta_p > 0:
        box_w = int(560 * ease_out(cta_p))
        box_h = 74
        x0 = w / 2 - box_w / 2
        y0 = 1130
        draw.rectangle([x0, y0, x0 + box_w, y0 + box_h], fill=ORANGE)
        if cta_p >= 1:
            draw.text((w / 2, y0 + box_h / 2), SITE, font=f_mid, fill=NOIR, anchor="mm")

    if t >= 2.15:
        draw.text((w / 2, 1300), "PLUS D’INFOS EN BIO", font=f_tag, fill=GRIS, anchor="mm")
        draw.text((w / 2, 1630), HANDLE, font=f_tag, fill=GRIS, anchor="mm")

    return add_grain(img, rng)


def render(frames, size, output, crf):
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{size[0]}x{size[1]}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", output,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for frame in frames:
            proc.stdin.write(frame.tobytes())
    finally:
        proc.stdin.close()
        code = proc.wait()
    if code != 0:
        raise RuntimeError(f"ffmpeg a échoué ({code}) pour {output}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", choices=["post", "story", "reel", "all"], default="all")
    parser.add_argument("--crf", type=int, default=23)
    args = parser.parse_args()

    jobs = []
    if args.only in ("post", "all"):
        jobs.append(("post", 4, (1080, 1080), post_frame))
    if args.only in ("reel", "all"):
        jobs.append(("reel", 4, (1080, 1920), reel_frame))
    if args.only in ("story", "all"):
        jobs.append(("story", 6, (1080, 1920), story_frame))

    for name, seconds, size, frame_fn in jobs:
        rng = np.random.default_rng(20261130)
        count = seconds * FPS
        output = os.path.join(OUT_DIR, f"instagram-{name}-anime.mp4")
        render((frame_fn(i / FPS, rng) for i in range(count)), size, output, args.crf)
        print(f"Vidéo générée : {output} ({seconds} s, {size[0]}×{size[1]}, {FPS} i/s)")


if __name__ == "__main__":
    main()
