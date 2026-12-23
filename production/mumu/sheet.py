#!/usr/bin/env python3
"""Contact sheets of art/*.svg for looking at them: python3 sheet.py <out-prefix> name ... (12 per sheet, rendered with Chrome)."""
import os, subprocess, sys
out, names = sys.argv[1], sys.argv[2:]
here = os.path.dirname(os.path.abspath(__file__))
for k in range(0, len(names), 12):
    cells = "".join(f'<div><img src="file://{here}/art/{n}.svg"><span>{n}</span></div>' for n in names[k:k + 12])
    html = f"<style>body{{margin:0;width:1800px;display:grid;grid-template-columns:repeat(3,600px);background:#fff}}img{{width:596px;height:335px;display:block}}span{{font:16px sans-serif}}</style>{cells}"
    p = f"{out}_{k // 12 + 1}.html"; open(p, "w").write(html)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--virtual-time-budget=8000", f"--screenshot={p[:-5]}.png", "--window-size=1800,1416", f"file://{p}"], check=True, capture_output=True)
    os.remove(p); print(p[:-5] + ".png")
