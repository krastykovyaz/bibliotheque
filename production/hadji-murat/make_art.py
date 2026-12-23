#!/usr/bin/env python3
"""The illustrations of Hadji Murat: art/*.svg (1600x900) and the two covers (3000x3000). Each block of chapters has its own module art_b<N>.py (N = 1..8, the same blocks as the
translation files tr/0N_*.txt), which defines
   SCENES   [(part, paragraph, name), ...]  where each picture starts (paragraph numbers of the Russian text, = the English; every chapter's paragraph 1 must start a scene)
   FUNCS    {name: function() -> svg body (1600x900, no <svg> wrapper)}
   ALT      {name: alt text}            FOCUS {name: [[x, y] x3]} (optional camera shots, fractions)        FX {name: "rain"|"snow"|"leaves"|"flicker"} (optional)
   PART_ART {chapter: name}  the key picture of each chapter (PDF)            FIGS [(name, caption_en, caption_ru)]  extra pictures for the PDF
Run in this folder:  make_art.py [b1 b2 ... | covers]  (no argument = everything). Writes art/*.svg and scenes_plan.json (the plan of the blocks that exist)."""
import importlib, json, os, sys
import artlib
from artlib import *
from hmlib import *

BLOCKS = [f"b{i}" for i in range(1, 9)]
mods = {}
for b in BLOCKS:
    if os.path.exists(f"art_{b}.py"):
        mods[b] = importlib.import_module(f"art_{b}")
NAMES = {n: fn for m in mods.values() for n, fn in m.FUNCS.items()}
SCENES = [s for m in mods.values() for s in m.SCENES]
ALT = {k: v for m in mods.values() for k, v in m.ALT.items()}
FOCUS = {k: v for m in mods.values() for k, v in getattr(m, "FOCUS", {}).items()}
FX = {k: v for m in mods.values() for k, v in getattr(m, "FX", {}).items()}
PART_ART = {k: v for m in mods.values() for k, v in m.PART_ART.items()}
FIGS = [f for m in mods.values() for f in getattr(m, "FIGS", [])]


def cover(lang="en"):
    try:
        import covers
        return covers.cover(lang)
    except ImportError:
        return svg(rect(0, 0, 3000, 3000, "#222"), 3000, 3000, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    want = [a for a in sys.argv[1:]]
    if not want or not any(a.startswith("b") for a in want):
        json.dump([{"part": p, "paragraph": n, "art": name} for p, n, name in SCENES], open("scenes_plan.json", "w"), indent=1)
    sel = None if not want else {n for a in want if a in mods for n in mods[a].FUNCS}
    if want and not sel and "covers" not in want:
        sys.exit(f"no such block: {want}")
    for n, fn in NAMES.items():
        if sel is not None and n not in sel:
            continue
        artlib._ids[0] = 0
        _new = svg(fn())
        if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:      # unchanged files keep their time, so render.py does not redo them
            open(f"art/{n}.svg", "w").write(_new)
    if not want or "covers" in want:
        for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            _new = cover(_l)
            if not os.path.exists(_f) or open(_f).read() != _new:
                open(_f, "w").write(_new)
    print(len(SCENES), "scenes,", len(NAMES), "pictures + covers (blocks:", ", ".join(mods), ")")
