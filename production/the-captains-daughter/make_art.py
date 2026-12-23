#!/usr/bin/env python3
"""The illustrations of The Captain's Daughter: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures (artlib, cast), the same people look the same everywhere
(see cast.py). The picture plan is scenes_def.py (part, paragraph where each picture starts); the pictures are drawn by the functions of art_a.py ... art_f.py (PICS dicts).
Run in this folder:  make_art.py            writes all of art/*.svg, art/cover*.svg and scenes_plan.json (render.py makes the PNGs)
                     make_art.py NAME ...   writes only the named pictures (or 'covers')."""
import importlib, json, math, os, sys
import artlib
from artlib import *
from scenelib import *
from cast import *
from scenes_def import SCENES

NAMES = {}
for _m in ("art_a", "art_b", "art_c", "art_d", "art_e", "art_f"):
    if os.path.exists(_m + ".py"):
        NAMES.update(importlib.import_module(_m).PICS)


def cover(lang="en"):
    S_ = 3000
    b = vgrad(0, 0, S_, S_, "#0c1228", "#2a3458", "#c8806a", "#f0d09a")
    r = R(401)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 1300), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(90))
    b += circ(2350, 1050, 170, "#f6ecd2") + glow(2350, 1050, 760, "#f0d8b0", .22)
    # snowy steppe, fortress palisade with the gate on the right, a troika racing, a gallows far off
    b += path("M0 1900 C500 1850 1000 1900 1500 1860 C2000 1820 2500 1880 3000 1850 L3000 3000 L0 3000 Z", "#dfe6ee") + vgrad(0, 2150, S_, 850, "#cdd8e4", "#8a9ab4")
    b += "".join(path(f"M{x} {y} q160 -24 340 0", "none", "#ffffff", 8, op(".6")) for x, y in ((100, 2300), (900, 2520), (1700, 2380), (2300, 2640), (400, 2750), (1500, 2850)))
    b += g(log_wall(0, 700, 0, 300, "#5a3e26"), 0, 1990, 2.4) + g(gallows(0, 0, 1), 2660, 1900, 3.6)
    b += g(snowy_fir(0, 0, 400, 3), 2850, 1950, 2.4) + g(snowy_fir(0, 0, 400, 5), 380, 2050, 2.2)
    b += g(sledge(0, 0, 1.0, 1), 780, 2420, 3.0) + g(troika(0, 0, 1.0, -1), 2000, 2400, 3.0)
    b += g(pugachev(0, 0, 1, 1, arm=[(20, 50), (60, 50)]), 1290, 2400, 3.6) + g(hat("fur", 0, 0, 1.04, 1, "#2a2a2e"), 1290, 2400, 3.6)
    b += g(grinyov(0, 0, 1, 1), 1060, 2400, 3.6) + g(masha(0, 0, 1, 1), 880, 2400, 3.6)
    b += snowfall(77, 260, .9, 0, 3000)
    if lang == "ru":
        a, t, sub = "АЛЕКСАНДР ПУШКИН", [("Капитанская", 330), ("дочка", 330)], ["РОМАН · 1836"]
    else:
        a, t, sub = "ALEXANDER PUSHKIN", [("The Captain’s", 330), ("Daughter", 330)], ["A NOVEL · 1836"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="26" fill="{GOLD}">{a}</text>'
    y = 590
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y - 120}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 10 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    args = sys.argv[1:]
    if not args:
        json.dump([{"part": p, "paragraph": n, "art": name} for p, n, name, _ in SCENES], open("scenes_plan.json", "w"), indent=1)
        miss = [s[2] for s in SCENES if s[2] not in NAMES]
        if miss:
            print("NOT DRAWN YET:", len(miss), miss[:8], "...")
    for n, fn in NAMES.items():
        if args and n not in args:
            continue
        artlib._ids[0] = 0
        _new = svg(fn())
        if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:      # unchanged files keep their time, so render.py does not redo them
            open(f"art/{n}.svg", "w").write(_new)
    if not args or "covers" in args:
        for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            _new = cover(_l)
            if not os.path.exists(_f) or open(_f).read() != _new:
                open(_f, "w").write(_new)
    print(len(SCENES), "scenes,", len(NAMES), "pictures drawn + covers")
