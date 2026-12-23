#!/usr/bin/env python3
"""The illustrations of On the Eve: art/*.svg (1600x900) and the two covers (3000x3000). The scenes come from art_1.py ... art_7.py (one per translation block, built on eve_common.py);
this master collects them, writes scenes_plan.json (where every picture starts: part, paragraph of the English translation), part_art.json, figures.json and the SVGs.
Run in this folder (render.py makes the PNGs)."""
import json, os, sys, importlib
import artlib
from artlib import *
import eve_common as ec

SCENES, PART_ART, FIGURES = [], {}, []
for n in range(1, 8):
    m = importlib.import_module(f"art_{n}")
    SCENES += getattr(m, f"SCENES_{n}")
    PART_ART.update(getattr(m, f"PART_ART_{n}"))
    FIGURES += getattr(m, f"FIGURES_{n}")
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)


def branch(x, y, ang, L, seed):
    r = R(seed)
    b = ""
    px, py = 0, 0
    for k in range(9):
        a = math.radians(ang + r.uniform(-12, 12))
        nx, ny = px + L / 9 * math.cos(a), py + L / 9 * math.sin(a)
        b += line(px, py, nx, ny, "#0a0710", 14 - k)
        px, py = nx, ny
    return f'<g transform="translate({x} {y})">{b}</g>'


import math


def cover(lang="en"):
    S_ = 3000
    b = f'<rect width="{S_}" height="{S_}" fill="#10141c"/>' + vgrad(0, 0, S_, 2200, "#141a28", "#3a3a5a", "#c88a6a")
    r = R(77)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 1200), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(70))
    b += glow(1500, 1800, 1200, "#f0b070", .35)
    # the lagoon of Venice at dusk: water, campanile and domes in silhouette, a gondola with two figures
    b += vgrad(0, 2000, S_, 1000, "#2a3050", "#0c1020")
    b += "".join(path(f"M{x} {y} q120 -24 260 0", "none", "#d8a070", 6, op(".35")) for x, y in ((200, 2250), (900, 2350), (1700, 2200), (2300, 2400), (500, 2600), (1500, 2550), (2500, 2700)))
    sil = "#0a0c18"
    b += rect(2150, 1050, 120, 950, sil) + path("M2130 1050 L2210 800 L2290 1050 Z", sil)
    b += path("M300 2000 L300 1750 Q500 1500 700 1750 L700 2000 Z", sil) + path("M900 2000 L900 1800 Q1100 1560 1300 1800 L1300 2000 Z", sil) + rect(0, 1980, S_, 40, sil)
    b += g(ec.insarov(-60, 30, 1, 1, coat="#101018", trousers="#0c0c14", shirt="#2a2a34") + ec.elena(60, 30, 1, 1, dress="#2c3248", hair="#1a1010"), 1200, 2400, 3.2)
    b += g(path("M-260 0 Q-240 70 -150 80 L150 80 Q240 70 280 -30 Q200 20 -260 0 Z", "#0a0a10"), 1200, 2450, 4.2)
    b += glow(1200, 2400, 500, "#ffb060", .3)
    b += branch(0, 500, 18, 900, 1) + branch(3000, 420, 162, 900, 2)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Накануне", 420)], ["РОМАН · 1860"]
    else:
        a, t, sub = "IVAN TURGENEV", [("On the Eve", 400)], ["A NOVEL · 1860"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    json.dump([{"part": p, "paragraph": n, "art": name} for p, n, name, _ in SCENES], open("scenes_plan.json", "w"), indent=1)
    json.dump({"part_art": PART_ART, "figures": FIGURES}, open("part_art.json", "w"), ensure_ascii=False, indent=1)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        _new = svg(fn())
        if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:
            open(f"art/{n}.svg", "w").write(_new)
    if len(sys.argv) == 1 or "covers" in sys.argv:
        for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            _new = cover(_l)
            if not os.path.exists(_f) or open(_f).read() != _new:
                open(_f, "w").write(_new)
    print(len(SCENES), "scenes,", len(NAMES), "pictures + covers,", len(FIGURES), "figures")
