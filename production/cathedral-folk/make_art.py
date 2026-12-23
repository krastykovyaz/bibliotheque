#!/usr/bin/env python3
"""The illustrations of Cathedral Folk: art/*.svg (1600x900) and the two covers (3000x3000). Scenes come from art_1.py ... art_13.py (one per translation block,
people scenes by hand, no-people scenes in art_Nh.py); this master collects them, writes scenes_plan.json, part_art.json and the SVGs. render.py makes the PNGs."""
import json, os, sys, importlib, math
import artlib
from artlib import *
import leskov_common as lc
import art_1

SCENES, PART_ART, FIGURES = [], {}, []
for n in range(1, 14):
    m = importlib.import_module(f"art_{n}")
    SCENES += getattr(m, f"SCENES_{n}")
    PART_ART.update(getattr(m, f"PART_ART_{n}"))
    FIGURES += getattr(m, f"FIGURES_{n}")
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)


def cover(lang="en"):
    S_ = 3000
    b = vgrad(0, 0, S_, 2200, "#2a3a5a", "#d88a6a", "#f6d49a")
    r = R(11)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 700), r.uniform(2, 4), "#f4e8d8", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(40))
    b += glow(2000, 1500, 1100, "#ffe0a0", .55)
    b += path("M0 1900 Q700 1700 1500 1800 Q2300 1700 3000 1850 L3000 3000 L0 3000 Z", "#6a7a58")
    b += art_1.b1_cathedral(2150, 2080, 2.5)
    b += rect(0, 2060, S_, 940, "#5a7040") + path("M900 2100 L1500 2100 L2300 3000 L100 3000 Z", "#d2bf92", e=op(.9))
    b += lc.tuberozov(1150, 2900, 4.0, 1) + lc.zakhary(1600, 2900, 4.0, -1) + lc.akhilla(720, 2900, 3.7, 1)
    b += "".join(path(f"M{x} {y} q60 -90 120 0", "none", "#2a2a3a", 6) for x, y in ((300, 700), (700, 560), (1200, 800), (2500, 600)))
    if lang == "ru":
        a, t, sub = "НИКОЛАЙ ЛЕСКОВ", [("Соборяне", 330)], ["ХРОНИКА · 1872"]
    else:
        a, t, sub = "NIKOLAI LESKOV", [("Cathedral", 300), ("Folk", 300)], ["A CHRONICLE · 1872"]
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
