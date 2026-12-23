#!/usr/bin/env python3
"""render_one.py art/NAME.svg OUT.png [width height]: one picture to a PNG with headless Chrome (retries; for checking pictures while painting)."""
import os, subprocess, sys
from PIL import Image
svg, png = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
w, h = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1600, 900)
wrap = png + ".html"
open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{svg}">')
for attempt in range(5):
    if os.path.exists(png): os.remove(png)
    try:
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=8000", f"--screenshot={png}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True, timeout=120)
    except subprocess.TimeoutExpired:
        pass
    try:
        Image.open(png).load(); break
    except Exception:
        pass
os.remove(wrap)
print(png)
