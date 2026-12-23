#!/usr/bin/env python3
"""The illustrations of Spring Torrents: art/*.svg (1600x900) and the two covers (3000x3000). The pictures of the story are drawn in art_1.py ... art_8.py (one module per
block of chapters, all on the people and props of make_art_base.py); each module has SCENES = [(part, paragraph, name, fn)] (the paragraph of the Russian/English text where
the scene starts), ALT = {name: alt text} and FX = {name: "flicker"|"rain"}. This file joins them, writes scenes_plan.json (for build_inputs.py), art_meta.json (ALT, FX for
make_book_json.py) and the covers.
  python make_art.py            all pictures + covers + scenes_plan.json
  python make_art.py 3          only the pictures of art_3.py (to look at them)
  python make_art.py covers     only the covers"""
import importlib, json, math, os, sys
import artlib
from artlib import *
from make_art_base import *

MODS = [m for m in (f"art_{i}" for i in range(1, 9)) if os.path.exists(m + ".py")]
sel = [a for a in sys.argv[1:]]
SCENES, ALTS, FXS = [], {}, {}
for m in MODS:
    mod = importlib.import_module(m)
    SCENES += mod.SCENES
    ALTS.update(mod.ALT)
    FXS.update(getattr(mod, "FX", {}))
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, (_fn, _p))


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S_ = 3000
    b = f'<rect width="{S_}" height="{S_}" fill="#10181c"/>' + vgrad(0, 0, S_, 2300, "#243a4a", "#6a8a98", "#e8d8b8")
    r = R(701)
    # snow-melt torrent in the foreground, a cherry tree in blossom, the two lovers on a bridge of rocks
    b += path("M0 1500 C400 1380 900 1560 1500 1440 C2100 1320 2600 1480 3000 1400 L3000 3000 L0 3000 Z", "#3a5a48") + path("M0 1700 C500 1600 1000 1760 1500 1680 C2100 1580 2600 1740 3000 1660 L3000 3000 L0 3000 Z", "#2a4a3a")
    for k in range(14):
        y = 2000 + k * 70
        b += path(f"M{-100 + (k * 230) % 600} {y} C{700 + k * 40} {y - 90} {1400 - k * 30} {y + 90} {2000 + (k * 60) % 400} {y - 30} S2800 {y + 30} 3000 {y}", "none", "#cfe6ee" if k % 2 else "#9ac4d4", 26, op(f"{.35 + (k % 3) * .12:.2f}"))
    b += rect(0, 2750, S_, 250, "#0e1a20", e=op(.5))
    def blossom(x, y, rad, seed):
        rr = R(seed)
        return "".join(circ(x + rr.uniform(-rad, rad), y + rr.uniform(-rad * .6, rad * .6), rr.uniform(18, 46), rr.choice(["#f6d8de", "#f0c4cf", "#fff0f2", "#e8aebd"]), op(f"{rr.uniform(.6, 1):.2f}")) for _ in range(150))
    b += path("M2250 2500 C2230 2100 2300 1900 2400 1500 L2460 1500 C2380 1700 2360 2100 2400 2500 Z", "#2a1c18") + blossom(2480, 1450, 440, 3) + blossom(2150, 1700, 250, 4) + blossom(2780, 1680, 220, 5)
    b += "".join(circ(r.uniform(300, 2900), r.uniform(1200, 2600), r.uniform(5, 11), "#fbeaf0", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(60))
    b += g(gemma(0, 0, 1, 1, dress="#e6dcc4", arm=[(20, 60), (60, 70)]), 1180, 2900, 3.5) + g(sanin(0, 0, 1, -1, arm=[(-20, 60), (-60, 70)]), 1760, 2900, 3.5) + glow(1500, 1300, 1100, "#ffd8a0", .18)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Вешние", 330), ("воды", 330)], ["РОМАН · 1872"]
    else:
        a, t, sub = "IVAN TURGENEV", [("Spring", 330), ("Torrents", 330)], ["A NOVEL · 1872"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    if not sel:
        json.dump([{"part": p, "paragraph": n, "art": name} for p, n, name, _ in SCENES], open("scenes_plan.json", "w"), indent=1)
        json.dump({"alt": ALTS, "fx": FXS}, open("art_meta.json", "w"), indent=1, ensure_ascii=False)
    want = None
    if sel and "covers" not in sel:
        want = {name for m in MODS for (_, _, name, _) in importlib.import_module(m).SCENES if m.split("_")[1] in sel}
    if not (sel and "covers" in sel and len(sel) == 1):
        for n, (fn, _) in NAMES.items():
            if want is not None and n not in want:
                continue
            artlib._ids[0] = 0
            _new = svg(fn())
            if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:      # unchanged files keep their time, so render.py does not redo them
                open(f"art/{n}.svg", "w").write(_new)
    if not sel or "covers" in sel:
        for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            _new = cover(_l)
            if not os.path.exists(_f) or open(_f).read() != _new:
                open(_f, "w").write(_new)
    print(len(SCENES), "scenes,", len(NAMES), "pictures + covers")
