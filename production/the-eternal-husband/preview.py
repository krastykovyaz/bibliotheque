#!/usr/bin/env python3
"""preview.py N [N ...]: draws the pictures of art_N.py into art/*.svg and makes contact sheets (9 a sheet, 540x304 each) in the folder given by env SHEETS
(default /tmp/eh_sheets): sheet_N_1.png ... Chrome may fail on a busy machine: the shot is repeated."""
import os, subprocess, sys, importlib, glob, time
sys.dont_write_bytecode = True
import artlib
from picreg import PICS, SCENES
mods = [int(a) for a in sys.argv[1:]]
for n in mods:
    importlib.import_module(f"art_{n}")
OUT = os.environ.get("SHEETS", "/tmp/eh_sheets"); os.makedirs(OUT, exist_ok=True); os.makedirs("art", exist_ok=True)
names = list(PICS)
for nm in names:
    artlib._ids[0] = 0
    body = PICS[nm]()
    s = artlib.svg(body)
    open(f"art/{nm}.svg", "w").write(s)
import xml.dom.minidom as m
for nm in names:
    m.parse(f"art/{nm}.svg")
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for k in range(0, len(names), 9):
    grid = names[k:k + 9]
    cells = "".join(f'<div style="float:left;width:540px;height:324px;font:13px sans-serif"><img src="file://{os.path.abspath("art/" + n + ".svg")}" width="534" height="300"><br>{n}</div>' for n in grid)
    html = os.path.join(OUT, f"_w{k}.html"); open(html, "w").write(f'<body style="margin:0">{cells}</body>')
    png = os.path.join(OUT, f"sheet_{'_'.join(map(str, mods))}_{k // 9 + 1}.png")
    for attempt in range(5):
        if os.path.exists(png): os.remove(png)
        try:
            subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=6000", f"--screenshot={png}", "--window-size=1620,980", f"file://{html}"], capture_output=True, timeout=150)
        except subprocess.TimeoutExpired:
            pass
        if os.path.exists(png) and os.path.getsize(png) > 5000: break
    print(png, os.path.exists(png))
print(len(names), "pictures drawn:", ", ".join(names))
