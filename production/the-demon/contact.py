#!/usr/bin/env python3
"""A contact sheet of art/png for checking:  python contact.py out.png"""
import glob, os, sys
from PIL import Image, ImageDraw
files = sorted((f for f in glob.glob("art/png/*.png") if "cover" not in f), key=lambda f: int(os.path.basename(f).split("_")[0]))
im = Image.new("RGB", (1800, 340 * ((len(files) + 2) // 3)), "white")
d = ImageDraw.Draw(im)
for i, f in enumerate(files):
    x, y = (i % 3) * 600, (i // 3) * 340
    im.paste(Image.open(f).convert("RGB").resize((592, 333)), (x, y))
    d.rectangle([x, y, x + 110, y + 18], fill="white")
    d.text((x + 4, y + 3), os.path.basename(f)[:-4], fill="black")
im.save(sys.argv[1])
