#!/usr/bin/env python3
"""Taras Bulba: art/*.svg (1600x900) and the two covers (3000x3000), from the art_*.py modules (PICS: name -> function, INFO: name -> (alt, focus, fx)).
Run in this folder: writes art/*.svg (render.py makes the PNGs).  make_art.py [name ...] draws only those; "covers" draws the covers."""
import glob, importlib, os, sys
import artlib
from artlib import svg

NAMES, INFO = {}, {}
for mod in sorted(glob.glob("art_*.py")):
    try:
        m = importlib.import_module(mod[:-3])
    except Exception as e:      # another module being written must not stop this one
        print("SKIPPED", mod, repr(e)[:200]); continue
    NAMES.update(m.PICS); INFO.update(m.INFO)
NAMES = dict(sorted(NAMES.items()))

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    want = [a for a in sys.argv[1:] if a != "covers"]
    for n, fn in NAMES.items():
        if want and n not in want:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if not want:
        import covers
        for lang, fn in (("en", "cover.svg"), ("ru", "cover_ru.svg")):
            artlib._ids[0] = 0
            open(f"art/{fn}", "w").write(covers.cover(lang))
    print(len(NAMES), "pictures")
