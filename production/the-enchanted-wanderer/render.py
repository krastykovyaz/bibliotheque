#!/usr/bin/env python3
"""render.py [prefix ...]  art/*.svg -> art/png/*.png the way the pipeline's assets stage does (covers 3000x3000, pictures 1600x900), with headless Chrome.
With prefixes (e.g. 'a_' or '07_') only the matching files. Chrome may exit with an error after writing a good file on a busy machine: the file is checked and the shot repeated.
Safe to run in several processes at once (each has its own temporary wrapper)."""
import glob, os, subprocess, sys
from PIL import Image
os.makedirs("art/png", exist_ok=True)
pref = sys.argv[1:]
for svg in sorted(glob.glob("art/*.svg")):
    name = os.path.splitext(os.path.basename(svg))[0]
    if pref and not any(name.startswith(p) for p in pref):
        continue
    png = f"art/png/{name}.png"
    if os.path.exists(png) and os.path.getmtime(png) >= os.path.getmtime(svg):
        continue
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    wrap = os.path.abspath(f"art/png/_wrap_{os.getpid()}.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(svg)}">')
    for attempt in range(5):
        if os.path.exists(png):
            os.remove(png)
        try:
            subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            f"--user-data-dir=/tmp/chrome_ew_{os.getpid()}", "--virtual-time-budget=8000", f"--screenshot={os.path.abspath(png)}", f"--window-size={w},{h}", f"file://{wrap}"],
                           capture_output=True, timeout=180)
        except subprocess.TimeoutExpired:
            pass
        try:
            Image.open(png).load(); break
        except Exception:
            if attempt == 4:
                raise
    os.remove(wrap)
    if name.startswith("cover") and os.path.exists(f"art/png/{name}_print.png"):
        os.remove(f"art/png/{name}_print.png")
print(len(glob.glob("art/png/*.png")), "png")
