"""Contact sheet of the pictures and covers, for checking by eye: python3 sheet.py out.png"""
import glob, sys
from PIL import Image
files = [f for f in sorted(glob.glob("art/png/*.png")) if not f.endswith("_print.png")]
s = Image.new("RGB", (2400, 450 * ((len(files) + 2) // 3)), "white")
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB"); im.thumbnail((790, 445)); s.paste(im, ((i % 3) * 800, (i // 3) * 450))
s.save(sys.argv[1])
