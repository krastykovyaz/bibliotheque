#!/usr/bin/env python3
"""Preview helper: python3 render1.py name [name ...]  renders art/<name>.svg -> art/png/<name>.png (1600x900; covers 3000x3000) with headless Chrome,
using its own temp file so several people can run it at the same time. Then look at the PNG with the Read tool."""
import os, subprocess, sys, uuid
from PIL import Image
os.makedirs("art/png", exist_ok=True)
for name in sys.argv[1:]:
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    png = os.path.abspath(f"art/png/{name}.png")
    wrap = os.path.abspath(f"art/png/_wrap_{uuid.uuid4().hex[:8]}.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(f"art/{name}.svg")}">')
    for attempt in range(5):
        if os.path.exists(png): os.remove(png)
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=8000", f"--screenshot={png}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True, timeout=180)
        try:
            Image.open(png).load(); break
        except Exception:
            if attempt == 4: raise
    os.remove(wrap)
    print("ok", name)
