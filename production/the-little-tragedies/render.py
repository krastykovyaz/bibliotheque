#!/usr/bin/env python3
"""art/*.svg -> art/png/*.png the same way as the pipeline's assets stage (covers 3000x3000, pictures 1600x900), with headless Chrome."""
import glob, os, subprocess, tempfile
os.makedirs("art/png", exist_ok=True)
for svg in sorted(glob.glob("art/*.svg")):
    name = os.path.splitext(os.path.basename(svg))[0]
    png = f"art/png/{name}.png"
    if os.path.exists(png) and os.path.getmtime(png) >= os.path.getmtime(svg):
        continue
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    wrap = os.path.abspath("art/png/_wrap.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(svg)}">')
    for attempt in range(5):             # headless Chrome now and then exits with an error when several run at once: try again
        try:
            r = subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", f"--user-data-dir={tempfile.mkdtemp()}", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--virtual-time-budget=8000", f"--screenshot={os.path.abspath(png)}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True, timeout=180)
        except subprocess.TimeoutExpired:
            continue
        if r.returncode == 0 and os.path.exists(png):
            break
    else:
        raise SystemExit(f"could not render {name}")
    os.remove(wrap)
print(len(glob.glob("art/png/*.png")), "png")
