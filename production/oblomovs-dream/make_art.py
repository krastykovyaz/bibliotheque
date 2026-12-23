#!/usr/bin/env python3
"""Pictures of Oblomov's Dream: art/*.svg (1600x900) and the two covers (3000x3000). Warm flat shapes, a Russian country estate, sleepy light.
The scenes are in art_p1.py ... art_p4.py (registered in artreg.P); covers are drawn here. Usage: python3 make_art.py [prefix ...]"""
import math, os, sys
import artlib
from artreg import *
import art_p1, art_p2, art_p3, art_p4
from covers import cover

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    only = sys.argv[1:]
    for name, f in P.items():
        if only and not any(name.startswith(x) for x in only):
            continue
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(S(f()))
    if not only:
        open("art/cover.svg", "w", encoding="utf-8").write(cover(["Oblomov's", "Dream"], "IVAN GONCHAROV", ["A NOVEL CHAPTER · 1849"], 380))
        open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(["Сон", "Обломова"], "ИВАН ГОНЧАРОВ", ["ГЛАВА РОМАНА · 1849"], 380))
    print(len(P), "pictures" + ("" if only else " + 2 covers"))
