#!/usr/bin/env python3
"""Every scene name of tr/*.scenes.txt must be a picture (PIC of an art_*.py module) or an ALIAS of one.
Usage: check_art.py                    (all modules, all scenes)
       check_art.py art_03.py 6 7      (one module, scene names of chapters 6-7 only)"""
import glob, importlib, re, sys
a = sys.argv[1:]
lo = hi = None
if a and a[0].endswith(".py"):
    mods, lo, hi = [a[0][:-3]], int(a[1]), int(a[2])
else:
    mods = [m[:-3] for m in sorted(glob.glob("art_*.py"))]
PIC, ALIAS = {}, {}
for m in mods:
    mod = importlib.import_module(m)
    PIC.update(mod.PIC); ALIAS.update(mod.ALIAS)
names = [l.split(" | ")[0].strip() for f in sorted(glob.glob("tr/*.scenes.txt")) for l in open(f, encoding="utf-8").read().split("\n") if " | " in l]
names = [n for n in names if lo is None or lo <= int(n[:2]) <= hi]
bad = [n for n in names if n not in PIC and n not in ALIAS]
print(len(PIC), "pictures,", len(ALIAS), "aliases; scene names", len(names), "; missing:", bad)
wrong = [(x, y) for x, y in ALIAS.items() if y not in PIC]
print("aliases to a missing picture:", wrong)
sys.exit(1 if bad or wrong else 0)
