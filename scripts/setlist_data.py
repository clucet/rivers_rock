#!/usr/bin/env python3
"""Centralized setlist data for all Rivers Rock generators."""

SETLIST = [
    ("NIAGARA", "J'ai vu"),
    ("AC/DC", "You shook me all night long"),
    ("DOLLY", "Je n'veux pas rester sage"),
    ("THE PIXIES", "Where is my mind"),
    ("PJ HARVEY", "Good fortune"),
    ("BELLA CIAO", ""),
    ("SMASHING PUMPKINS", "Today"),
    ("RADIOHEAD", "Creep"),
    ("DESIRELESS", "Voyage, voyage"),
    ("QUEEN", "We will rock you"),
    ("ROLLING STONES", "Jumping jack flash"),
    ("WHITE STRIPES", "Seven nation army"),
    ("LENNY KRAVITZ", "Fly Away"),
    ("4 NON BLONDES", "What's Up"),
    ("THE KINKS", "You Really Got Me"),
    ("THE BEATLES", "Love Me Do"),
]

SETLIST_WEB = [
    ("01", "NIAGARA", "J'ai vu", 120),
    ("02", "AC/DC", "You shook me all night long", 132),
    ("03", "DOLLY", "Je n'veux pas rester sage", 115),
    ("04", "THE PIXIES", "Where is my mind", 80),
    ("05", "PJ HARVEY", "Good fortune", 110),
    ("06", "BELLA CIAO", "", 100),
    ("07", "SMASHING PUMPKINS", "Today", 135),
    ("08", "RADIOHEAD", "Creep", 90),
    ("09", "DESIRELESS", "Voyage, voyage", 125),
    ("10", "QUEEN", "We will rock you", 88),
    ("11", "ROLLING STONES", "Jumping jack flash", 140),
    ("12", "WHITE STRIPES", "Seven nation army", 124),
    ("13", "LENNY KRAVITZ", "Fly Away", 160),
    ("14", "4 NON BLONDES", "What's Up", 134),
    ("15", "THE KINKS", "You Really Got Me", 138),
    ("16", "THE BEATLES", "Love Me Do", 148),
]

# Durées approximatives (secondes) pour l'estimation du temps restant.
DURATIONS = {
    ("NIAGARA", "J'ai vu"): 210,
    ("AC/DC", "You shook me all night long"): 210,
    ("DOLLY", "Je n'veux pas rester sage"): 200,
    ("THE PIXIES", "Where is my mind"): 230,
    ("PJ HARVEY", "Good fortune"): 200,
    ("BELLA CIAO", ""): 180,
    ("SMASHING PUMPKINS", "Today"): 200,
    ("RADIOHEAD", "Creep"): 180,
    ("DESIRELESS", "Voyage, voyage"): 240,
    ("QUEEN", "We will rock you"): 120,
    ("ROLLING STONES", "Jumping jack flash"): 220,
    ("WHITE STRIPES", "Seven nation army"): 230,
    ("LENNY KRAVITZ", "Fly Away"): 220,
    ("4 NON BLONDES", "What's Up"): 290,
    ("THE KINKS", "You Really Got Me"): 140,
    ("THE BEATLES", "Love Me Do"): 140,
}


GREEN_INDICES = {0, 3, 6}
LOWER = {0, 3, 6}  # J'ai vu, Where is my mind, Today : un ton en dessous
