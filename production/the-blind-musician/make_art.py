#!/usr/bin/env python3
"""Writes art/*.svg for The Blind Musician. Run in this folder: python3 make_art.py [name ...]
kit.py: helpers and the cast; art_a.py: chapters I-IV; art_b.py: chapters V-VIII and the covers."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import kit
from art_a import FILES_A
try:
    from art_b import FILES_B, COVERS
except ImportError:
    FILES_B, COVERS = {}, {}
os.makedirs("art", exist_ok=True)
only = sys.argv[1:]
for name, fn in {**FILES_A, **FILES_B}.items():
    if only and name not in only: continue
    kit._N[0] = 0
    open(f"art/{name}.svg", "w", encoding="utf-8").write(kit.svg(fn()))
for name, fn in COVERS.items():
    if only and name not in only: continue
    kit._N[0] = 0
    open(f"art/{name}.svg", "w", encoding="utf-8").write(kit.svg(fn(), 3000, 3000))
print(len(FILES_A) + len(FILES_B), "pictures,", len(COVERS), "covers")
