#!/usr/bin/env python3
"""Word differences between raw/ilibrary.txt and raw/wikisource.txt. Run with -I."""
import difflib, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def words(f): return open(f, encoding="utf-8").read().replace("...", "…").split()
a, b = words("raw/ilibrary.txt"), words("raw/wikisource.txt")
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op != "equal":
        print(f"{' '.join(a[max(0,i1-3):i1])} [[{' '.join(a[i1:i2])}]] -> [[{' '.join(b[j1:j2])}]]")
