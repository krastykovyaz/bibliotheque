#!/usr/bin/env python3
"""art/*.svg -> art/png/*.png with headless Chrome, at the sizes run_book.py uses; also a contact sheet if asked."""
import glob, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
os.makedirs(os.path.join(HERE, "art/png"), exist_ok=True)
for svg in sorted(glob.glob(os.path.join(HERE, "art/*.svg"))):
    name = os.path.splitext(os.path.basename(svg))[0]
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    png = os.path.join(HERE, f"art/png/{name}.png")
    page = os.path.join(HERE, "art/png/_page.html")
    open(page, "w").write(f'<html><body style="margin:0"><img src="file://{svg}" style="width:{w}px;height:{h}px;display:block"></body></html>')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                    f"--screenshot={png}", "file://" + page], check=True, capture_output=True)
    pr = os.path.join(HERE, f"art/png/{name}_print.png")
    if os.path.exists(pr):
        os.remove(pr)      # build_pdf.py makes it again from the new cover
    print(name)
os.remove(os.path.join(HERE, "art/png/_page.html"))
