import glob, os, sys
from PIL import Image, ImageDraw
out = sys.argv[1]; pat = sys.argv[2] if len(sys.argv) > 2 else ""
names = [os.path.basename(f)[:-4] for f in sorted(glob.glob("art/png/*.png")) if pat in f and "cover" not in f]
for k in range(0, len(names), 12):
    sheet = Image.new("RGB", (1620, 4 * 322), "white")
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names[k:k + 12]):
        x, y = (i % 3) * 540, (i // 3) * 322
        sheet.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((534, 300)), (x, y))
        d.text((x + 4, y + 303), n, fill="black")
    sheet.save(f"{out}/sheet{k // 12 + 1}.png")
print(len(names))
