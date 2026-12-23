import glob, sys
from PIL import Image, ImageDraw
fs = sorted(glob.glob("art/png/[0-9]*.png"))
sheet = Image.new("RGB", (1620, ((len(fs) + 2) // 3) * 322), "white"); d = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    x, y = (i % 3) * 540, (i // 3) * 322
    sheet.paste(Image.open(f).convert("RGB").resize((534, 300)), (x, y)); d.text((x + 4, y + 303), f[8:], fill="black")
sheet.save(sys.argv[1])
