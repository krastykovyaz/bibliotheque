"""Contact sheets of the pictures: sheet.py <output folder>"""
import sys
sys.path.insert(0, "."); sys.dont_write_bytecode = True
from PIL import Image, ImageDraw
from make_art import ART
n = list(ART); W, H = 400, 225
for p in range(0, len(n), 16):
    s = Image.new("RGB", (W * 4, (H + 20) * 4), "white"); d = ImageDraw.Draw(s)
    for i, k in enumerate(n[p:p + 16]):
        x, y = i % 4 * W, i // 4 * (H + 20)
        s.paste(Image.open(f"art/png/{k}.png").convert("RGB").resize((W, H)), (x, y + 20)); d.text((x + 4, y + 4), k, fill="black")
    s.save(sys.argv[1] + f"/sheet{p//16}.png")
