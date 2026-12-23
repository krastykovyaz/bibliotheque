#!/usr/bin/env python3
"""Draws art/*.svg into art/png with headless Chrome (covers 3000x3000, pictures 1600x900) and makes a contact sheet if a path is given."""
import glob, os, subprocess, sys
from PIL import Image, ImageDraw
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f"{BASE}/art/png", exist_ok=True)
for svg in sorted(glob.glob(f"{BASE}/art/*.svg")):
    name = os.path.basename(svg)[:-4]
    png = f"{BASE}/art/png/{name}.png"
    if os.path.exists(png) and os.path.getmtime(png) > os.path.getmtime(svg):
        continue
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    wrap = f"{BASE}/art/png/_wrap.html"
    open(wrap, "w").write(f'<style>html,body{{margin:0;background:#000}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{svg}">')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=8000",
                    f"--screenshot={png}", f"--window-size={w},{h}", f"file://{wrap}"], check=True, capture_output=True)
    os.remove(wrap)
if len(sys.argv) > 1:
    files = sorted((f for f in glob.glob(f"{BASE}/art/png/*.png") if "cover" not in f), key=lambda f: int(os.path.basename(f).split("_")[0]))
    im = Image.new("RGB", (1800, 340 * ((len(files) + 2) // 3)), "white")
    d = ImageDraw.Draw(im)
    for i, f in enumerate(files):
        x, y = (i % 3) * 600, (i // 3) * 340
        im.paste(Image.open(f).convert("RGB").resize((592, 333)), (x, y))
        d.rectangle([x, y, x + 110, y + 18], fill="white")
        d.text((x + 4, y + 3), os.path.basename(f)[:-4], fill="black")
    im.save(sys.argv[1])
