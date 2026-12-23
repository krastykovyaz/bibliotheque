#!/usr/bin/env python3
"""The illustrations of The Gambler: art/*.svg (1600x900) from art_1.py ... art_5.py (drawn with gam_lib.py / artlib.py) and the two covers (3000x3000).
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import json, math, os, sys
import artlib
from gam_lib import *
import art_1, art_2, art_3, art_4, art_5

NAMES = PICS


def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, S, "#0e1a14", "#16301f", "#0a120e")
    r = R(77)
    b += glow(1500, 1500, 1500, "#2a8a4a", .35)
    for _ in range(60):
        b += circ(r.uniform(0, S), r.uniform(1750, S), r.uniform(8, 16), "#d8b040", op(f"{r.uniform(.15, .5):.2f}"))
    b += g(wheel(0, 0, 130, 1.0), 1500, 2030, 6.3) + glow(1500, 2030, 1100, "#ffd890", .18)
    b += g(chips(0, 0, 9, 1.0), 480, 2800, 5.5) + g(chips(0, 0, 7, 1.0), 2500, 2830, 5.5) + g(gold_coins(0, 0, 1.0, 3), 700, 2860, 6)
    b += g(alexei(0, 0, 1, 1, arm=[(30, 60), (60, 70)]), 640, 3000, 3.6) + g(polina(0, 0, 1, -1), 2380, 3000, 3.6)
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Игрок", 480)], ["РОМАН · 1866"]
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("The Gambler", 380)], ["A NOVEL · 1866"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="100" letter-spacing="26" fill="{GOLD}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


def put(f, text):
    """Writes the file only when it changed (keeps the PNG renders of unchanged pictures)."""
    if not os.path.exists(f) or open(f).read() != text:
        open(f, "w").write(text)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    plan = json.load(open("art_brief.json"))
    missing = [n for n in plan if n not in PICS]
    assert not missing, missing
    for n, fn in PICS.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        put(f"art/{n}.svg", svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        put("art/cover.svg", cover("en"))
        artlib._ids[0] = 0
        put("art/cover_ru.svg", cover("ru"))
    print(len(PICS), "pictures + covers")
