#!/usr/bin/env python3
"""A Hero of Our Time: gathers the pictures of make_art_a..d.py (one module per painter) into art/*.svg (1600x900) and draws the two covers (3000x3000).
NAMES = all picture names, META = alt text, camera focus points and fx of every picture (read by make_book_json.py).
Run in this folder: it writes art/*.svg (render.py makes the PNGs). The violence of the book (Bela's death, the duel, the Cossack's murder) is never drawn."""
import importlib, os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from scenery import *
from heroes import *

MODS = [importlib.import_module(f"make_art_{k}") for k in "abcd"]
NAMES, META = {}, {}
for m in MODS:
    for n, fn in m.PICTURES.items():
        assert n not in NAMES, n
        NAMES[n] = fn
    META.update(m.META)


def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, 2300, "#171a3a", "#4a3a6a", "#e0925a") + stars(311, 90, 1300).replace("1600", "3000")
    r = R(301)
    b = vgrad(0, 0, S, 2300, "#12163a", "#4a3a6a", "#e8a066")
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1100), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(80))
    b += glow(1750, 1500, 900, "#ffd890", .5)
    # far ranges with snow, drawn in a 1600-wide frame and scaled
    b += g(mountains(660, ("#7a6f9a", "#52507e", "#35355a"), 11, amp=420, layers=3), 0, 540, 1.875)
    b += g(mist(760, 120, "#f0d8c8", .35, 5), 0, 560, 1.875)
    b += path("M0 2250 C400 2150 900 2260 1500 2200 C2100 2140 2600 2250 3000 2180 L3000 3000 L0 3000 Z", "#1a1220") + vgrad(0, 2330, S, 700, "#241830", "#0c0810")
    b += g(horse(0, 0, 1.0, 1, col="#241a1c"), 1500, 2620, 3.3)
    b += g(pechorin(0, 0, 1.0, 1, cloak="#1c1618", hat="papakha", sit=False), 1500, 2000, 3.4) if False else ""
    b += g(pechorin(0, 0, 1, 1, cloak="#16121a", hat="papakha"), 2360, 3000, 3.4) + g(maxim(0, 0, 1, -1, cloak="#3a3026"), 640, 3000, 3.1)
    b += g(conifer(0, 0, 420, seed=3), 120, 2900, 3.2) + g(conifer(0, 0, 420, seed=4), 2900, 2950, 3.0)
    if lang == "ru":
        a, t, sub = "МИХАИЛ ЛЕРМОНТОВ", [("Герой нашего", 300), ("времени", 300)], ["РОМАН · 1840"]
    else:
        a, t, sub = "MIKHAIL LERMONTOV", [("A Hero of", 330), ("Our Time", 330)], ["A NOVEL · 1840"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and "covers" not in sys.argv and n not in sys.argv[1:]:
            continue
        if len(sys.argv) > 1 and sys.argv[1] == "covers":
            break
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(fn())
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")
