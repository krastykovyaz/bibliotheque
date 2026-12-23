#!/usr/bin/env python3
"""The illustrations of Notes from the House of the Dead: art/*.svg (1600x900) and the two covers (3000x3000). Scenes come from art_1.py ... art_17.py (one per translation block; people scenes drawn by
hand, no-people scenes in art_Nh.py); this master collects them, writes scenes_plan.json, part_art.json and the SVGs. render.py makes the PNGs.
Only one scene can start in one paragraph (a scene is tied to the first voice row of its paragraph): when a block planned several scenes in one very long paragraph, only the first stays in the video plan;
the others are still drawn if a print figure uses them (see EXTRA)."""
import json, os, sys, importlib
import artlib
from artlib import *
import dead_common as dc

SCENES, PART_ART, FIGURES, DROPPED = [], {}, [], []
seen = set()
for n in range(1, 18):
    m = importlib.import_module(f"art_{n}")
    for sc in getattr(m, f"SCENES_{n}"):
        if (sc[0], sc[1]) in seen:
            DROPPED.append(sc); continue
        seen.add((sc[0], sc[1])); SCENES.append(sc)
    PART_ART.update(getattr(m, f"PART_ART_{n}"))
    FIGURES += getattr(m, f"FIGURES_{n}")
NAMES = {}
for _p, _q, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)
_fig = {f["art"] for f in FIGURES} | set(PART_ART.values())
for _p, _q, _name, _fn in DROPPED:       # a dropped scene is still drawn when the PDF uses its picture
    if _name in _fig:
        NAMES.setdefault(_name, _fn)


def cover(lang="en"):
    S_ = 3000
    b = vgrad(0, 0, S_, 2300, "#1f2a44", "#8a7a9a", "#f0c89a")
    r = R(5)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 900), r.uniform(2, 4.5), "#f4e8d8", op(f"{r.uniform(.25, .8):.2f}")) for _ in range(60))
    b += glow(1500, 1850, 1300, "#ffd89a", .55)
    b += path("M0 2000 Q800 1880 1500 1960 Q2300 1880 3000 1990 L3000 3000 L0 3000 Z", "#5a6478")
    b += dc.palisade(0, S_, 2250, 760, "#3a2c22", seed=4)
    b += dc.gate(1500, 2250, 2.6)
    b += rect(0, 2250, S_, 750, "#dfe6ee") + ell(1500, 2400, 1500, 160, "#c4cedc", op(.6))
    b += dc.goryanchikov(1100, 2900, 4.3, 1) + dc.akim(1700, 2930, 4.0, -1) + dc.petrov(2150, 2950, 4.2, -1)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 2900), r.uniform(2, 5), "#ffffff", op(f"{r.uniform(.3, .85):.2f}")) for _ in range(140))
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Записки из", 290), ("Мёртвого дома", 290)], ["1860–1862"]
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("Notes from the", 270), ("House of the Dead", 270)], ["1860–1862"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="240" font-size="100" letter-spacing="30" fill="{GOLD}" stroke="#10141c" stroke-width="3">{a}</text>'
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
    print(len(SCENES), "scenes,", len(NAMES), "pictures + covers,", len(FIGURES), "figures;", len(DROPPED), "scenes dropped (same paragraph):", [d[2] for d in DROPPED])
