#!/usr/bin/env python3
"""Render pictures of one art module to PNG for a visual check.  art_test.py art_p1 [name ...] --out DIR   (names default: all of the module; writes DIR/name.svg + DIR/name.png at 1600x900)"""
import importlib, os, subprocess, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]; out = args[args.index("--out") + 1]; args = [a for i, a in enumerate(args) if a != "--out" and (i == 0 or args[i - 1] != "--out")]
mod = importlib.import_module(args[0]); names = args[1:] or list(mod.PICS)
os.makedirs(out, exist_ok=True)
for n in names:
    svg = mod.PICS[n]()
    open(f"{out}/{n}.svg", "w").write(svg)
    wrap = f"{out}/_w_{n}.html"
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:1600px;height:900px}}</style><img src="file://{out}/{n}.svg">')
    for _ in range(4):
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=6000", f"--screenshot={out}/{n}.png", "--window-size=1600,900", f"file://{wrap}"], capture_output=True, timeout=180)
        if os.path.exists(f"{out}/{n}.png") and os.path.getsize(f"{out}/{n}.png") > 5000: break
    os.remove(wrap); print("ok", n)
