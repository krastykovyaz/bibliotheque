#!/usr/bin/env python3
"""The illustrations of The Frigate Pallada: art/*.svg (1600x900) and the two covers (3000x3000). Scenes come from art_1.py ... art_5.py (people scenes by hand, no-people scenes in art_Nh.py);
this master collects them, writes scenes_plan.json, part_art.json and the SVGs. render.py makes the PNGs."""
import json, os, sys, importlib
sys.dont_write_bytecode = True
import artlib
from artlib import *
from fp_common import *

SCENES, PART_ART, FIGURES = [], {}, []
for n in range(1, 15):
    try:
        m = importlib.import_module(f"art_{n}")
    except ModuleNotFoundError as _e:
        if _e.name != f"art_{n}": raise
        print("WARNING: art_%d.py is missing" % n); continue
    SCENES += getattr(m, f"SCENES_{n}")
    PART_ART.update(getattr(m, f"PART_ART_{n}"))
    FIGURES += getattr(m, f"FIGURES_{n}")
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)


def cover(lang="en"):
    S_ = 3000
    b = vgrad(0, 0, S_, 1900, "#1d3a66", "#e08a60", "#f8d890")
    b += sun(2550, 1500, 150) + cloud(500, 520, 2.6, "#f6d8c0", .8) + cloud(1500, 330, 2.2, "#f6d8c0", .7)
    b += vgrad(0, 1850, S_, S_ - 1850, "#2c5a8c", "#0e2748")
    _r = R(3)
    for _ in range(90):
        _x, _y = _r.uniform(0, S_), _r.uniform(1870, S_ - 20)
        _l = 60 + (_y - 1850) * .25
        b += path(f"M{_x:.0f} {_y:.0f} q{_l/2:.0f} -{_l*.28:.0f} {_l:.0f} 0", "none", "#f4e0c0", 6, op(f"{_r.uniform(.2, .55):.2f}"))
    b += frigate(1750, 2300, 2.9, 1)
    b += "".join(path(f"M{x} {y} q60 -90 120 0 q60 -90 120 0", "none", "#1a2030", 6) for x, y in ((300, 950), (800, 800), (2500, 700)))
    b += goncharov(480, 2950, 4.6, 1, kind="white") + sailor(900, 2950, 4.2, 1)
    if lang == "ru":
        a, t, sub = "ИВАН ГОНЧАРОВ", [("Фрегат", 300), ("«Паллада»", 300)], ["ОЧЕРКИ ПУТЕШЕСТВИЯ · 1858"]
    else:
        a, t, sub = "IVAN GONCHAROV", [("The Frigate", 270), ("Pallada", 330)], ["TRAVEL SKETCHES · 1858"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}" stroke="#10141c" stroke-width="3">{a}</text>'
    y = 470
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}" stroke="#10141c" stroke-width="4">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" stroke="#10141c" stroke-width="2">{w}</text>'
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
