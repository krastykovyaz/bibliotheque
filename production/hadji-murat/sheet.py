#!/usr/bin/env python3
"""sheet.py OUTDIR PREFIX [PREFIX ...]: contact sheets (15 pictures a sheet, 3 x 5) of the art/png pictures whose names start with a prefix -> OUTDIR/sheet1.png ..."""
import glob, os, sys
from PIL import Image, ImageDraw
names = sorted({os.path.basename(f)[:-4] for p in sys.argv[2:] for f in glob.glob(f"art/png/{p}*.png")})
names = [n for n in names if not n.startswith("cover")]
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for k in range(0, len(names), 15):
    sheet = Image.new("RGB", (1620, 5 * 322), "white")
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names[k:k + 15]):
        x, y = (i % 3) * 540, (i // 3) * 322
        sheet.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((534, 300)), (x, y))
        d.text((x + 4, y + 303), n, fill="black")
    sheet.save(f"{out}/sheet{k // 15 + 1}.png")
print(len(names), "pictures,", (len(names) + 14) // 15, "sheets in", out)
