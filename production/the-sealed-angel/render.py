#!/usr/bin/env python3
"""art/*.svg -> art/png/*.png the same way as the pipeline's assets stage (covers 3000x3000, pictures 1600x900), with headless Chrome.
Chrome may exit with an error after writing a good file on a busy machine, so the file is checked and the shot repeated."""
import glob, os, subprocess
from PIL import Image
os.makedirs("art/png", exist_ok=True)
import sys
only = set(sys.argv[1:])
for svg in sorted(glob.glob("art/*.svg")):
    if only and os.path.splitext(os.path.basename(svg))[0] not in only:
        continue
    name = os.path.splitext(os.path.basename(svg))[0]
    png = f"art/png/{name}.png"
    if os.path.exists(png) and os.path.getmtime(png) >= os.path.getmtime(svg):
        continue
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    wrap = os.path.abspath(f"art/png/_wrap{os.getpid()}.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(svg)}">')
    for attempt in range(4):
        if os.path.exists(png):
            os.remove(png)
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=8000", f"--user-data-dir=/private/tmp/claude-1275727263/s/364015477468/scratchpad/sealed/chrome{os.getpid()}", f"--screenshot={os.path.abspath(png)}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True, timeout=180)
        try:
            Image.open(png).load(); break
        except Exception:
            if attempt == 3:
                raise
    os.remove(wrap)
    if name.startswith("cover") and os.path.exists(f"art/png/{name}_print.png"):
        os.remove(f"art/png/{name}_print.png")
print(len(glob.glob("art/png/*.png")), "png")
