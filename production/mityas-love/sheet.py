import json, sys, os
from PIL import Image, ImageDraw
names = list(dict.fromkeys(s["art"] for s in json.load(open("scenes.json"))))
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for k in range(0, len(names), 12):
    sheet = Image.new("RGB", (1620, 4 * 322), "white")
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names[k:k + 12]):
        x, y = (i % 3) * 540, (i // 3) * 322
        sheet.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((534, 300)), (x, y))
        d.text((x + 4, y + 303), n, fill="black")
    sheet.save(f"{out}/sheet{k // 12 + 1}.png")
print(len(names), "pictures on", (len(names) + 11) // 12, "sheets")
