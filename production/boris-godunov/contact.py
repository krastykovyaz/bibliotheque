#!/usr/bin/env python3
"""Contact sheets of art/png for checking:  python contact.py <out folder>"""
import glob, os, sys
from PIL import Image, ImageDraw
files = sorted(f for f in glob.glob("art/png/*.png") if "cover" not in f)
for k in range(0, len(files), 12):
    im = Image.new("RGB", (1800, 4 * 356), "white")
    d = ImageDraw.Draw(im)
    for i, f in enumerate(files[k:k + 12]):
        x, y = (i % 3) * 600, (i // 3) * 356
        im.paste(Image.open(f).convert("RGB").resize((594, 334)), (x, y))
        d.text((x + 4, y + 340), os.path.basename(f)[:-4], fill="black")
    im.save(f"{sys.argv[1]}/sheet{k // 12 + 1}.png")
