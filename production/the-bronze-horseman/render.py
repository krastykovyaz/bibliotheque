#!/usr/bin/env python3
"""art/*.svg -> art/png/*.png with headless Chrome (retries: on a busy machine Chrome may exit with an error after writing a good file),
and contact(out.png) for checking.   python render.py [names...]    |    python render.py --contact out.png"""
import glob, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def good(png, w, h):
    try:
        with Image.open(png) as im:
            im.load()
            return im.size == (w, h)
    except Exception:
        return False


def render(name):
    svg, png = os.path.abspath(f"art/{name}.svg"), os.path.abspath(f"art/png/{name}.png")
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    if good(png, w, h) and os.path.getmtime(png) > os.path.getmtime(svg):
        return
    with tempfile.TemporaryDirectory(prefix="bh_render_") as tmp:
        page = os.path.join(tmp, "w.html")
        open(page, "w").write(f'<style>html,body{{margin:0;background:#000}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{svg}">')
        for attempt in range(4):
            if os.path.exists(png):
                os.remove(png)
            try:
                subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=8000",
                                f"--screenshot={png}", f"--window-size={w},{h}", f"file://{page}"], capture_output=True, timeout=180)
            except subprocess.TimeoutExpired:
                pass
            if good(png, w, h):
                print("drew", name)
                return
    sys.exit(f"could not draw {name}")


def contact(out):
    files = sorted((f for f in glob.glob("art/png/*.png") if "cover" not in f), key=lambda f: int(os.path.basename(f).split("_")[0]))
    im = Image.new("RGB", (1800, 340 * ((len(files) + 2) // 3)), "white")
    d = ImageDraw.Draw(im)
    for i, f in enumerate(files):
        x, y = (i % 3) * 600, (i // 3) * 340
        im.paste(Image.open(f).convert("RGB").resize((592, 333)), (x, y))
        d.rectangle([x, y, x + 110, y + 18], fill="white")
        d.text((x + 4, y + 3), os.path.basename(f)[:-4], fill="black")
    im.save(out)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--contact"]:
        contact(sys.argv[2])
    else:
        os.makedirs("art/png", exist_ok=True)
        for n in sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob("art/*.svg")):
            render(n)
