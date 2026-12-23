import json, sys, os
from PIL import Image, ImageDraw
# usage: sheet.py <outdir> [name ...]  (default: every picture of scenes.json); 3 columns x 5 rows per sheet
names = sys.argv[2:] or [s["art"] for s in json.load(open("scenes.json"))]
out = sys.argv[1]
for k in range(0, len(names), 12):
    sheet = Image.new("RGB", (1620, 4 * 322), "white")
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names[k:k + 12]):
        x, y = (i % 3) * 540, (i // 3) * 322
        sheet.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((534, 300)), (x, y))
        d.text((x + 4, y + 303), n, fill="black")
    sheet.save(f"{out}/sheet{k // 12 + 1}.png")
