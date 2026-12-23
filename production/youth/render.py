#!/usr/bin/env python3
"""art/*.svg -> art/png/*.png with headless Chrome (1600x900; covers 3000x3000). Run from the book folder; names as arguments limit it."""
import glob, os, subprocess, sys, tempfile
B = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
os.makedirs(f"{B}/art/png", exist_ok=True)
for svg in sorted(glob.glob(f"{B}/art/*.svg")):
    n = os.path.basename(svg)[:-4]; png = f"{B}/art/png/{n}.png"
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    if os.path.exists(png) and os.path.getmtime(png) >= os.path.getmtime(svg): continue
    w, h = (3000, 3000) if n.startswith("cover") else (1600, 900)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(f'<style>html,body{{margin:0;background:#000}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{svg}">')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=4000",
                    f"--screenshot={png}", f"--window-size={w},{h}", f"file://{f.name}"], check=True, capture_output=True)
    os.unlink(f.name); print(n)
