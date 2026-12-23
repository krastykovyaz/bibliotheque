#!/usr/bin/env python3
"""Preview for the illustrators: preview_art.py <module> <outdir> [name ...]   (run in the book folder; module = art_a etc., with a dict PIC {name: function returning the SVG body}).
Writes <outdir>/<name>.svg and a 800x450 PNG of each (headless Chrome, retried) and a contact sheet <outdir>/sheet_<module>.png. Never writes into art/."""
import importlib, os, subprocess, sys
sys.dont_write_bytecode = True
from PIL import Image
import artlib
mod = importlib.import_module(sys.argv[1]); out = sys.argv[2]; only = sys.argv[3:]
os.makedirs(out, exist_ok=True)
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
done = []
for n, fn in mod.PIC.items():
    if only and n not in only:
        continue
    artlib._ids[0] = 0
    svg = os.path.abspath(f"{out}/{n}.svg"); png = os.path.abspath(f"{out}/{n}.png")
    open(svg, "w").write(artlib.svg(fn()))
    wrap = os.path.abspath(f"{out}/_w_{n}.html")
    open(wrap, "w").write('<style>html,body{margin:0}img{display:block;width:800px;height:450px}</style><img src="file://%s">' % svg)
    for attempt in range(4):
        if os.path.exists(png): os.remove(png)
        try:
            subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=5000",
                            f"--screenshot={png}", "--window-size=800,450", f"file://{wrap}"], capture_output=True, timeout=120)
            Image.open(png).load(); break
        except Exception:
            if attempt == 3: print("FAILED", n)
    os.remove(wrap)
    done.append(n)
if done:
    cols = 3
    rows = (len(done) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 800, rows * 470), "white")
    from PIL import ImageDraw
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(done):
        try: sheet.paste(Image.open(f"{out}/{n}.png").convert("RGB"), ((i % cols) * 800, (i // cols) * 470))
        except Exception: pass
        d.text(((i % cols) * 800 + 4, (i // cols) * 470 + 452), n, fill="black")
    sheet.save(f"{out}/sheet_{sys.argv[1]}.png")
print("done", len(done), "->", out)
