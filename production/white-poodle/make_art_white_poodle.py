#!/usr/bin/env python3
"""Illustrations and covers for "White Poodle" (Kuprin) as SVG, in the soft, bright, rounded picture-book style of the other children's books:
a sunny Crimean coast, round friendly faces, a fluffy white poodle; the night in the garden and the yard-keeper are drawn gently.
Building blocks are in wp_kit.py, the pictures in wp_pics1.py and wp_pics2.py (REG: name -> alt text, camera focus points, fx, used by make_book_json.py).
Run it in the book folder: it writes art/*.svg."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp_pics1
import wp_pics2
from wp_kit import REG, OUT
FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": wp_pics2.cover, "cover_ru": lambda: wp_pics2.cover(True)})
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
