#!/usr/bin/env python3
"""Contact sheets of art/png for checking, six pictures a sheet: raw/sheet1.png ..."""
import glob
from PIL import Image, ImageDraw
fs = [f for f in sorted(glob.glob("art/png/*.png")) if "print" not in f]
for n in range(0, len(fs), 6):
    S = Image.new("RGB", (1600, 1350), "white")
    for i, f in enumerate(fs[n:n + 6]):
        im = Image.open(f).convert("RGB"); im.thumbnail((800, 450))
        S.paste(im, (800 * (i % 2), 450 * (i // 2))); ImageDraw.Draw(S).text((800 * (i % 2) + 8, 450 * (i // 2) + 6), f, fill="white")
    S.save(f"raw/sheet{n // 6 + 1}.png")
