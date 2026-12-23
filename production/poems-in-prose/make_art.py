#!/usr/bin/env python3
"""The illustrations of Poems in Prose: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures in the style of the other books.
Pictures that serve several short poems are panels (two, three or four little scenes in one frame, see artx.panels).
  make_art.py            everything          make_art.py name1 name2     only these (and 'covers')"""
import os, sys
import artlib
from artx import *
import art_a
try:
    import art_b
except ImportError:
    art_b = None
try:
    import art_c
except ImportError:
    art_c = None
try:
    import art_d
except ImportError:
    art_d = None

NAMES = {}
for mod in (art_a, art_b, art_c, art_d):
    if mod is not None:
        NAMES.update(mod.PICTURES)

try:
    from covers import cover
except ImportError:
    cover = None

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if cover and (len(sys.argv) == 1 or "covers" in sys.argv):
        for lang, fn in (("en", "cover"), ("ru", "cover_ru")):
            artlib._ids[0] = 0
            open(f"art/{fn}.svg", "w").write(cover(lang))
    print(len(NAMES), "pictures", "+ covers" if cover else "")
