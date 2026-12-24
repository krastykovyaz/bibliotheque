#!/usr/bin/env python3
"""Extra pictures for the video only (make_art.py draws the ones of the book). Run in this folder."""
import os, sys, importlib.util
_s = importlib.util.spec_from_file_location("base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_art.py")); base = importlib.util.module_from_spec(_s); _s.loader.exec_module(base)
globals().update({k: v for k, v in vars(base).items() if not k.startswith("__")})


def s_chase():
    b = square(91) + woodpile(150, 640, 1.35)
    b += onlooker(470, 670, .75, 1, "#7a4a40", "cook", None) + onlooker(1080, 675, .75, -1, "#5d6a5a", hat="cap") + onlooker(1500, 690, .85, -1, "#48566a", hat="hat")
    # the goldsmith flat on his front, both arms stretched after the dog
    b += shadow(640, 815, 210) + f'<g transform="translate(470 770) rotate(83) scale(1.3)">{hryukin(0, 0, 1, 1, finger=False)}</g>'
    b += line(760, 765, 905, 752, "#e6ddc8", 26) + circ(912, 751, 14, SKIN)
    b += shadow(1090, 815, 90) + g(puppy(0, 0, 1, 1, sit=False), 1090, 788, 1.45)
    b += path("M990 700 l-52 4 M1000 738 l-68 8 M995 776 l-48 10", "none", "#8a7048", 7)
    return b


def s_leaving():
    b = square(111) + woodpile(1450, 640, 1.0)
    b += shadow(1210, 790, 90) + chief(1210, 790, 1.2, 1)
    b += shadow(560, 815) + man(560, 815, 1.3, -1, "cook", coat="#e9e4d8", legs="#57504a", arm="front", long=False, belt="#a09880", walk=True)
    hx, hy = 560 - 8 * 1.3, 815 - 224 * 1.3
    b += path(f"M{hx-35} {hy-23} C{hx-68} {hy-87} {hx-10} {hy-108} {hx+6} {hy-83} C{hx+39} {hy-108} {hx+73} {hy-68} {hx+35} {hy-23} Z", "#f6f3ea")
    b += shadow(330, 825) + puppy(330, 825, 1.1, -1, sit=False) + path("M452 647 Q420 760 273 740", "none", "#6a4a2a", 4)
    b += shadow(860, 830, 100) + hryukin(860, 830, 1.3, 1, finger=False)
    for x, y, s, f, c, w, h in ((700, 700, .9, 1, "#5d6a5a", "peasant", "cap"), (990, 705, .95, -1, "#7a4a40", "cook", None), (100, 690, .9, 1, "#48566a", "peasant", "hat")):
        b += onlooker(x, y, s, f, c, w, h)
    return b


PICTURES = {"5_chase": s_chase, "6_leaving": s_leaving}

for name, f in PICTURES.items():
    gb._ids[0] = 0
    open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
print(len(PICTURES), "extra pictures")

