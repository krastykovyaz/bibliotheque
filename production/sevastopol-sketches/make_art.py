#!/usr/bin/env python3
"""The illustrations of Sevastopol Sketches: art/*.svg (1600x900) and the two covers (3000x3000), drawn by code from sevlib.py (backgrounds, people, props) and the scene
functions of scenes_a.py (December, May 1-9), scenes_b.py (May 10-16, August). Flat colour, calm: war only as smoke, flashes, silhouettes and bandages, never gore.
Run in this folder: writes art/*.svg (render.py makes the PNGs).  make_art.py [name ...]"""
import inspect, os, re, sys
import artlib
from artlib import *
import scenes_a
try:
    import scenes_b
except ImportError:
    scenes_b = None

NAMES = {}
for mod in (scenes_a, scenes_b):
    if mod:
        for n, fn in inspect.getmembers(mod, inspect.isfunction):
            if re.match(r"^[dma]\d\d", n) and fn.__module__ == mod.__name__:
                NAMES[n] = fn
NAMES = dict(sorted(NAMES.items()))

try:
    from covers import cover
except ImportError:
    cover = None

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    only = [a for a in sys.argv[1:] if a != "covers"]
    for n, fn in NAMES.items():
        if only and n not in only:
            continue
        artlib._ids[0] = 0
        new = svg(fn())
        if not (os.path.exists(f"art/{n}.svg") and open(f"art/{n}.svg").read() == new):      # unchanged pictures keep their file (and their PNG)
            open(f"art/{n}.svg", "w").write(new)
    if cover and (not sys.argv[1:] or "covers" in sys.argv):
        for lang, f in (("en", "cover"), ("ru", "cover_ru")):
            artlib._ids[0] = 0
            new = cover(lang)
            if not (os.path.exists(f"art/{f}.svg") and open(f"art/{f}.svg").read() == new):
                open(f"art/{f}.svg", "w").write(new)
    print(len(NAMES), "pictures", "+ covers" if cover else "")
