"""Shared drawing helpers for the four short children's books (on top of the soft picture-book helpers of the Dead Princess)."""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dead-princess-and-seven-knights"))
from art_chars import *

REG = {}


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


def at(x, y, s, body):
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())


def cover_svg(body, author, title, c1, c2, ink="#fff8e6", sub="#ffe08a", size=210):
    """A square 3000x3000 cover: author and title at the top, the picture below."""
    b = body
    b += (f'<text x="1500" y="300" text-anchor="middle" font-family="Georgia, serif" font-size="108" letter-spacing="26" fill="{sub}">{author}</text>'
          f'<path d="M1180 380 H1820" stroke="{sub}" stroke-width="8"/>')
    for i, line in enumerate(title):
        b += f'<text x="1500" y="{630 + i * size * 1.12:.0f}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{size}" fill="{ink}">{line}</text>'
    return svg(b, c1, c2, 3000, 3000)


def render():
    """art/*.svg -> art/png/*.png with headless Chrome, as run_book.py does (covers 3000x3000, scenes 1600x900)."""
    import glob, subprocess
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    os.makedirs("art/png", exist_ok=True)
    for f in sorted(glob.glob("art/*.svg")):
        n = os.path.splitext(os.path.basename(f))[0]
        png = os.path.abspath(f"art/png/{n}.png")
        if os.path.exists(png) and os.path.getmtime(png) > os.path.getmtime(f): continue
        w, h = (3000, 3000) if n.startswith("cover") else (1600, 900)
        wrap = os.path.abspath("art/png/_wrap.html")
        open(wrap, "w").write(f'<style>html,body{{margin:0;background:#000}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(f)}">')
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=8000",
                        f"--screenshot={png}", f"--window-size={w},{h}", f"file://{wrap}"], check=True, capture_output=True)
        os.remove(wrap)
        if n.startswith("cover") and os.path.exists(f"art/png/{n}_print.png"): os.remove(f"art/png/{n}_print.png")
