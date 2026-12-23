#!/usr/bin/env python3
"""The illustrations of Bezhin Meadow: art/*.svg (1600x900) and the two covers (3000x3000). Flat storybook drawing: summer night blues for the meadow,
warm fire-light on the boys' faces, a golden July day and a gold sunrise for the frame of the story. Run in this folder."""
import os, sys
sys.dont_write_bytecode = True
from art_lib import _ids, svg
from art_parts3 import PICTURES, cover

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["Bezhin", "Meadow"], 300, "IVAN TURGENEV", "A STORY · 1851")),
                  ("cover_ru", (["Бежин", "луг"], 300, "ИВАН ТУРГЕНЕВ", "РАССКАЗ · 1851"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
