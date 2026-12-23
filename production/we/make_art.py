#!/usr/bin/env python3
"""The illustrations of We: art/*.svg (1600x900) and the two covers (3000x3000). Scenes come from art_1.py ... art_8.py (one per translation block; people scenes by hand, no-people scenes in art_Nh.py);
this master collects them, writes scenes_plan.json, part_art.json and the SVGs. render.py makes the PNGs."""
import json, os, sys, importlib
import artlib
from artlib import *
import we_common as wc

SCENES, PART_ART, FIGURES = [], {}, []
for n in range(1, 9):
    m = importlib.import_module(f"art_{n}")
    SCENES += getattr(m, f"SCENES_{n}")
    PART_ART.update(getattr(m, f"PART_ART_{n}"))
    FIGURES += getattr(m, f"FIGURES_{n}")
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)


def cover(lang="en"):
    S_ = 3000
    b = vgrad(0, 0, S_, S_, "#0b2252", "#2f6fc0", "#9fd0ee", "#e9f4f8")
    b += g(wc.stars(seed=4, n=140, h=1500), 0, 0, 1.9)
    b += glow(1500, 1500, 1100, "#fff2c0", .5)
    # the glass city, far and near
    b += g(wc.glass_city(horizon=560, time="dusk"), 0, 1130, 1.875).replace("<g ", '<g opacity="0.95" ', 1) if False else ""
    b += path("M0 2250 L3000 2250 L3000 3000 L0 3000 Z", "#cfe3ee")
    for i in range(14):
        x = 120 + i * 205
        h = 260 + (i * 97) % 340
        b += rect(x, 2250 - h, 160, h, "#bcd8ec", e='opacity="0.7"') + rect(x + 14, 2250 - h + 18, 40, h - 36, "#e6f2fa", e='opacity="0.6"')
    b += g(wc.integral_ship(1500, 1500, 1.0), 450, 450, 2.35) if False else g(wc.integral_ship(0, 0, 1.0), 1500, 1800, 2.4)
    b += g(wc.i330(0, 0, 1.0, pose="stand", variant="yellow"), 1850, 2950, 4.0)
    b += g(wc.d503(0, 0, 1.0, pose="stand"), 1150, 2950, 4.0)
    if lang == "ru":
        a, t, sub = "ЕВГЕНИЙ ЗАМЯТИН", [("МЫ", 560)], ["РОМАН · 1920"]
    else:
        a, t, sub = "YEVGENY ZAMYATIN", [("WE", 560)], ["A NOVEL · 1920"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}" stroke="#08142c" stroke-width="3">{a}</text>'
    y = 770
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="#f4f8fb" stroke="#08142c" stroke-width="5">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y - 330}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y - 330 + 130 + k * 120}" font-size="78" letter-spacing="14" fill="#f4f8fb" stroke="#08142c" stroke-width="2">{w}</text>'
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
