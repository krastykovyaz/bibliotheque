#!/usr/bin/env python3
"""Writes art/*.svg (all pictures and both covers) and renders art/png with headless Chrome (cover 3000x3000, the rest 1600x900).
Only pictures whose svg changed are rendered again. Give names to render just those: make_art.py 01_lullaby cover"""
import glob, os, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import aly_kit
for m in sorted(glob.glob(os.path.join(HERE, "pics_*.py"))):
    __import__(os.path.basename(m)[:-3])
os.chdir(HERE)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
os.makedirs("art/png", exist_ok=True)
FILES = {n: v[0] for n, v in aly_kit.REG.items()}
if os.path.exists("cover_art.py"):
    from cover_art import cover
    FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
for name, fn in sorted(FILES.items()):
    if sys.argv[1:] and name not in sys.argv[1:]:
        continue
    svg, png = os.path.join(HERE, "art", f"{name}.svg"), os.path.join(HERE, "art/png", f"{name}.png")
    data = fn()
    if os.path.exists(png) and os.path.exists(svg) and open(svg, encoding="utf-8").read() == data:
        continue
    open(svg, "w", encoding="utf-8").write(data)
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    wrap = os.path.join(HERE, "art/png/_wrap.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0;background:#000}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{svg}">')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=8000",
                    f"--screenshot={png}", f"--window-size={w},{h}", f"file://{wrap}"], check=True, capture_output=True)
    os.remove(wrap)
    print("drew", name)
