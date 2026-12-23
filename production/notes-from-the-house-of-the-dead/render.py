#!/usr/bin/env python3
"""art/*.svg -> art/png/*.png the same way as the pipeline's assets stage (covers 3000x3000, pictures 1600x900), with headless Chrome, four pictures at a time.
Chrome may exit with an error after writing a good file on a busy machine, so the file is checked and the shot repeated."""
import glob, os, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
os.makedirs("art/png", exist_ok=True)


def one(svg):
    name = os.path.splitext(os.path.basename(svg))[0]
    png = f"art/png/{name}.png"
    if os.path.exists(png) and os.path.getmtime(png) >= os.path.getmtime(svg):
        return
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    wrap = os.path.abspath(f"art/png/_wrap_{name}.html")
    prof = f"/private/tmp/claude-1275727263/s/253382981052/scratchpad/notes-from-the-house-of-the-dead/chrome_{name}"
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(svg)}">')
    for attempt in range(5):
        if os.path.exists(png):
            os.remove(png)
        try:
            subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", f"--user-data-dir={prof}",
                            "--virtual-time-budget=8000", f"--screenshot={os.path.abspath(png)}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True, timeout=240)
        except subprocess.TimeoutExpired:
            pass
        try:
            Image.open(png).load(); break
        except Exception:
            if attempt == 4:
                print("FAILED", name); 
    os.remove(wrap)
    subprocess.run(["rm", "-rf", prof])


with ThreadPoolExecutor(4) as ex:
    list(ex.map(one, sorted(glob.glob("art/*.svg"))))
print(len(glob.glob("art/png/*.png")), "png")
