#!/usr/bin/env python3
"""The illustrations of Master and Man: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures in winter light; the same people look the same
everywhere (Vasily Andreich stout, red-faced, long fur coat and fur hat; Nikita lean, grey beard, patched grey gown and worn cap; Mukhorty a dark bay with a pale muzzle).
Run in this folder: it writes art/*.svg (render.py makes the PNGs). Pass picture names to redraw only those."""
import os, sys
import artlib
from artlib import svg
import art_a
NAMES = {}
for mod in ("art_a", "art_b", "art_c"):
    try:
        m = __import__(mod)
    except ImportError:
        continue
    NAMES.update(m.NAMES)
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "covers" not in sys.argv:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        import art_c
        for nm, lang in (("cover", "en"), ("cover_ru", "ru")):
            artlib._ids[0] = 0
            open(f"art/{nm}.svg", "w").write(art_c.cover(lang))
    print(len(NAMES), "pictures")
