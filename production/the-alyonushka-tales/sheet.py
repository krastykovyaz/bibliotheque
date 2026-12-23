#!/usr/bin/env python3
"""Contact sheet of art/png for looking over: sheet.py out.png 01 02 ... (name prefixes)"""
import glob, os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
files = [f for f in sorted(glob.glob(f"{HERE}/art/png/*.png")) if os.path.basename(f).split("_")[0] in sys.argv[2:]]
W, H = 533, 300
out = Image.new("RGB", (W * 3, (H + 4) * ((len(files) + 2) // 3)), "black")
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB").resize((W, H))
    ImageDraw.Draw(im).text((6, 4), os.path.basename(f), fill="black")
    out.paste(im, ((i % 3) * W, (i // 3) * (H + 4)))
out.save(sys.argv[1])
