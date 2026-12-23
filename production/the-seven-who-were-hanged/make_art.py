#!/usr/bin/env python3
"""The illustrations of The Seven Who Were Hanged: art/*.svg (1600x900) and the two covers (3000x3000); run in this folder (render.py makes the PNGs).
The people look the same everywhere: Sergei Golovin fair, young, a short fair beard; Musya small and dark-haired; Werner neat, dark-haired and slight;
Vasily Kashirin dark and thin; Tanya Kovalchuk plump and rosy; Yanson small, fair, a red scarf and a fur cap; Tsiganok black-haired and black-bearded;
the condemned wear grey gowns. The hanging itself is never shown: only lanterns, shadows, a dawn and, far off, a bare silhouette."""
import os, sys
import artlib
from artlib import svg
from art_a import A
try:
    from art_b import B
except ImportError:
    B = {}
try:
    from art_c import C
except ImportError:
    C = {}
NAMES = {**A, **B, **C}
GOLD, CREAM = "#c8a850", "#f0e8d8"


def cover(lang="en"):
    from art_kit import star_field, bare_tree, snow_ground, shadow_fig, circ, glow, vgrad, rect, path, g, op, R
    S = 3000
    b = rect(0, 0, S, S, "#0c0a14") + vgrad(0, 0, S, 2000, "#0a0a1c", "#3a3558", "#d8a888") + star_field(5, 70, 1000).replace("<circle", "<circle")
    b += glow(1500, 1950, 1500, "#ffd8a0", .45) + circ(1500, 2000, 260, "#fff0c0")
    b += path("M0 1950 C600 1900 1200 1960 1800 1920 C2300 1890 2700 1940 3000 1920 L3000 3000 L0 3000 Z", "#c8c4d4") + vgrad(0, 2000, S, 1000, "#b4b0c8", "#2a2840")
    b += bare_tree(420, 2150, 1300, "#0a0810", 3) + bare_tree(2600, 2200, 1150, "#0a0810", 4) + bare_tree(2250, 2020, 700, "#0a0810", 6)
    for k in range(7):
        x = 780 + k * 240
        b += g(shadow_fig(0, 0, 1, 1, "#0a0810", 1) + glow(0, -420, 140, "#ffd890", .0), x, 2640 + (k % 2) * 30, 2.4)
    b += "".join(circ(780 + k * 240, 2190 + (k % 2) * 30, 14, "#ffd890") + glow(780 + k * 240, 2190 + (k % 2) * 30, 150, "#ffd890", .5) for k in range(7))
    if lang == "ru":
        a, t, sub = "ЛЕОНИД АНДРЕЕВ", [("Рассказ о семи", 270), ("повешенных", 300)], ["РАССКАЗ · 1908"]
    else:
        a, t, sub = "LEONID ANDREYEV", [("The Seven Who", 290), ("Were Hanged", 290)], ["A STORY · 1908"]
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
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "covers" not in sys.argv:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")
