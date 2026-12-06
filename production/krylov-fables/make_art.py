#!/usr/bin/env python3
"""Writes every illustration of "Krylov's Fables for Children" to art/*.svg (pictures in pics1.py, pics2.py, pics3.py; the kit is krylov_kit.py)."""
import krylov_kit as K, kpics1, kpics2, kpics3
FILES = {n: v[0] for n, v in K.REG.items()}
FILES.update({"cover": kpics3.cover, "cover_ru": lambda: kpics3.cover(True)})
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{K.OUT}/{n}.svg", "w", encoding="utf-8").write(fn())
    print(len(K.REG), "pictures + 2 covers written to", K.OUT)
