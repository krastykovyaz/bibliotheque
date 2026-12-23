#!/usr/bin/env python3
"""The illustrations of A Nest of Gentlefolk: art/*.svg (1600x900) and the two covers (3000x3000). The pictures are drawn by the block modules art_01.py ... art_09.py
(each defines PICS = {name: function}; the people and common places are in artbase.py, the helpers in artlib.py); the list of scenes is tr/scenes_*.txt -> scenes_plan.json
(build_inputs.py). Run in this folder: it writes art/*.svg (render.py makes the PNGs).  make_art.py [names | covers]"""
import glob, importlib, json, math, os, sys
import artlib
from artlib import *
from artbase import *

NAMES = {}
for f in sorted(glob.glob("art_[0-9][0-9].py")):
    m = importlib.import_module(f[:-3])
    for n, fn in m.PICS.items():
        assert n not in NAMES, ("picture drawn twice", n)
        NAMES[n] = fn


def linden_alley(x, y, s=1.0):
    return ""


def cover(lang="en"):
    S_ = 3000
    b = rect(0, 0, S_, S_, "#141a24") + vgrad(0, 0, S_, 2300, "#2a3556", "#8a6a7a", "#f0b878")
    r = R(77)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 900), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(60))
    b += glow(1500, 1900, 1400, "#ffd890", .35)
    # far hills and the lawn
    b += path("M0 2050 C500 1960 1000 2040 1500 1990 C2000 1940 2500 2030 3000 1980 L3000 3000 L0 3000 Z", "#2a3a34") + vgrad(0, 2150, S_, 850, "#34483a", "#121a16")
    # the old manor with a lit window, between two great lime trees
    b += g(manor(0, 0, 1.0, lit=True, wall_="#d8c8a4"), 1500, 2170, 3.2)
    for x, h, sd in ((330, 1900, 5), (760, 1400, 6), (2250, 1500, 7), (2680, 2000, 8)):
        b += tree(x, 2400 + (h % 3) * 40, h, trunk="#241810", leaf=("#2a4a30", "#34583a", "#223e28"), seed=sd)
    b = b.replace("<g", "<g", 1)
    # the path and two small figures
    b += path("M1360 2200 L1640 2200 L2300 3000 L700 3000 Z", "#8a7a5a", e=op(.8))
    b += g(lavretsky(0, 0, 1, 1, arm=[(26, 56), (48, 70)]), 1380, 2780, 2.6) + g(liza(0, 0, 1, -1, arm=[(10, 60), (-14, 90)]), 1620, 2800, 2.5)
    b += glow(1500, 2200, 700, "#ffc873", .25)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Дворянское", 330), ("гнездо", 330)], ["РОМАН · 1859"]
    else:
        a, t, sub = "IVAN TURGENEV", [("A Nest of", 300), ("Gentlefolk", 380)], ["A NOVEL · 1859"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y - 40}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 70 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    want = {s["art"] for s in json.load(open("scenes_plan.json", encoding="utf-8"))}
    assert want <= set(NAMES), ("pictures not drawn", sorted(want - set(NAMES)))
    for n, fn in NAMES.items():
        if n not in want:
            continue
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
    print(len(want), "pictures + covers; unused drawn pictures:", sorted(set(NAMES) - want))
