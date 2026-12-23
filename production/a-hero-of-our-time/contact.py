#!/usr/bin/env python3
"""contact.py out.png name [name ...]  -> a contact sheet (3 per row) of art/png/<name>.png, with the names, to look at many pictures at once."""
import sys
from PIL import Image, ImageDraw
out, names = sys.argv[1], sys.argv[2:]
rows = (len(names) + 2) // 3
sheet = Image.new("RGB", (1620, rows * 322), "white")
d = ImageDraw.Draw(sheet)
for i, n in enumerate(names):
    x, y = (i % 3) * 540, (i // 3) * 322
    sheet.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((534, 300)), (x, y))
    d.text((x + 4, y + 303), n, fill="black")
sheet.save(out)
