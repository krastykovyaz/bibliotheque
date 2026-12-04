#!/usr/bin/env python3
"""Writes every illustration of "The Stories of Ushinsky" (40 pictures + cover + cover_ru) to art/*.svg.
The drawing kit is ush_kit.py, the pictures are in pics1.py (part I-II), pics2.py (III) and pics3.py (IV and the covers); REG holds (function, alt text, camera focus points, fx)."""
import ush_kit, pics1, pics2, pics3
from ush_kit import REG, OUT
FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": pics3.cover, "cover_ru": lambda: pics3.cover(True)})
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn())
    print(len(REG), "pictures + 2 covers written to", OUT)
