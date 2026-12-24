#!/usr/bin/env python3
"""A contact sheet of art/png for checking. Usage: sheet.py out.png"""
import glob, sys
from PIL import Image, ImageDraw
fs = [f for f in sorted(glob.glob("art/png/*.png")) if "print" not in f]
S = Image.new("RGB", (1600, 450 * ((len(fs) + 1) // 2)), "white")
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB"); im.thumbnail((800, 450))
    S.paste(im, (800 * (i % 2), 450 * (i // 2))); ImageDraw.Draw(S).text((800 * (i % 2) + 8, 450 * (i // 2) + 6), f, fill="white")
S.save(sys.argv[1])
