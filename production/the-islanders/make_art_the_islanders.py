#!/usr/bin/env python3
"""Illustrations and cover for "The Islanders" as SVG (flat style, same palette helpers as the other books): python3 make_art_the_islanders.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes1, scenes2
OUT = "art"; os.makedirs(OUT, exist_ok=True)
import inspect
FILES = {}
for mod in (scenes1, scenes2):
    for n, f in inspect.getmembers(mod, inspect.isfunction):
        if n[0] == "s" and n[1].isdigit() and f.__module__ == mod.__name__:
            FILES[n[1:]] = f
FILES["cover"] = scenes2.cover
FILES["cover_ru"] = lambda: scenes2.cover(True)
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn())
    print("wrote", len(FILES))
