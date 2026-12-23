#!/usr/bin/env python3
"""rone.py OUTDIR name1 name2 ...: renders art/<name>.svg to OUTDIR/<name>.png at 800x450 (covers 800x800) with headless Chrome (a quick look for the artists; retries)."""
import os, subprocess, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for name in sys.argv[2:]:
    h = 800 if name.startswith("cover") else 450
    svg = os.path.abspath(f"art/{name}.svg"); png = os.path.abspath(f"{out}/{name}.png")
    wrap = os.path.abspath(f"{out}/_{name}.html")
    open(wrap, "w").write("<style>html,body{margin:0}img{display:block;width:800px;height:%dpx}</style><img src=\"file://%s\">" % (h, svg))
    for attempt in range(4):
        if os.path.exists(png): os.remove(png)
        try:
            subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--virtual-time-budget=5000", f"--screenshot={png}", f"--window-size=800,{h}", f"file://{wrap}"], capture_output=True, timeout=120)
        except subprocess.TimeoutExpired:
            pass
        if os.path.exists(png) and os.path.getsize(png) > 2000: break
    os.remove(wrap)
    print(name, "ok" if os.path.exists(png) else "FAILED")
