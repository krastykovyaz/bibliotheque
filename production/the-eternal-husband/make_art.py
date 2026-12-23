#!/usr/bin/env python3
"""The illustrations of The Eternal Husband: art/*.svg (1600x900) and the covers (3000x3000). The people and generic things are in characters.py, the pictures in
art_1.py ... art_7.py (registered with picreg), covers in covers.py. Writes art/*.svg and scenes_plan.json (the starts of the scenes: part, paragraph, art) for build_inputs.py.
Run in this folder: python make_art.py [name ...]  (render.py makes the PNGs)."""
import glob, importlib, json, os, re, sys
sys.dont_write_bytecode = True
import artlib
from artlib import svg
import picreg
from picreg import PICS, SCENES, ALT, FX, FOCUS
for f in sorted(glob.glob("art_[0-9]*.py"), key=lambda f: int(re.findall(r"\d+", f)[0])):
    importlib.import_module(f[:-3])
KEYS = [x["part"] for x in json.load(open("source_clean.json", encoding="utf-8"))]
SCENES.sort(key=lambda s: (KEYS.index(s[0]), s[1]))
NAMES = dict.fromkeys(n for _, _, n in SCENES)
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    only = sys.argv[1:]
    json.dump([{"part": p, "paragraph": n, "art": nm} for p, n, nm in SCENES], open("scenes_plan.json", "w"), indent=1)
    for nm in PICS:
        if only and nm not in only: continue
        artlib._ids[0] = 0
        new = svg(PICS[nm]())
        if not os.path.exists(f"art/{nm}.svg") or open(f"art/{nm}.svg").read() != new:       # unchanged files keep their time, so render.py does not redo them
            open(f"art/{nm}.svg", "w").write(new)
    if not only or "covers" in only:
        import covers
        for f, l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            new = covers.cover(l)
            if not os.path.exists(f) or open(f).read() != new:
                open(f, "w").write(new)
    print(len(SCENES), "scenes,", len(PICS), "pictures + covers")
