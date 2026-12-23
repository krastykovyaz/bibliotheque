import glob, os, sys
from PIL import Image, ImageDraw
names = sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob("art/png/*.png") if "cover" not in f)
out = sys.argv[1]
for k in range(0, len(names), 20):
    sheet = Image.new("RGB", (1620, 5 * 322 + 0), "white")
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names[k:k + 20]):
        x, y = (i % 4) * 405, (i // 4) * 322
        sheet.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((400, 225)), (x, y))
        d.text((x + 4, y + 228), n, fill="black")
    sheet.save(f"{out}/sheet{k // 20 + 1}.png")
