#!/usr/bin/env python3
"""artprev.py NN OUTDIR [name ...]: draws the pictures of block art_NN.py (PICS dict name -> function) to OUTDIR/name.svg and OUTDIR/name.png (1600x900, headless Chrome, retried)
so that you can look at them (Read the png). Without names: all pictures of the block. Checks that the svg parses."""
import importlib, os, subprocess, sys, xml.dom.minidom
from PIL import Image
import artlib
nn, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
mod = importlib.import_module(f"art_{nn}")
names = sys.argv[3:] or list(mod.PICS)
for n in names:
    artlib._ids[0] = 0
    svg = artlib.svg(mod.PICS[n]())
    xml.dom.minidom.parseString(svg)
    f = f"{out}/{n}.svg"; open(f, "w").write(svg)
    png = f"{out}/{n}.png"
    wrap = f"{out}/_wrap.html"
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:1600px;height:900px}}</style><img src="file://{os.path.abspath(f)}">')
    for attempt in range(4):
        if os.path.exists(png): os.remove(png)
        try:
            subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--virtual-time-budget=8000", f"--screenshot={os.path.abspath(png)}", "--window-size=1600,900", f"file://{os.path.abspath(wrap)}"], capture_output=True, timeout=120)
        except subprocess.TimeoutExpired:
            pass
        try:
            Image.open(png).load(); break
        except Exception:
            if attempt == 3: print("NO PNG", n)
    print("ok", n)
