#!/usr/bin/env python3
"""shot.py in.svg out.png [width height]: renders an SVG with headless Chrome (retries; Chrome may exit with an error after writing a good file). Default 1600x900."""
import os, subprocess, sys
from PIL import Image
src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
w, h = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1600, 900)
wrap = out + ".html"
open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{src}">')
for attempt in range(5):
    if os.path.exists(out):
        os.remove(out)
    try:
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=8000", f"--screenshot={out}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True, timeout=180)
        Image.open(out).load(); break
    except Exception:
        if attempt == 4:
            raise
os.remove(wrap)
print(out)
