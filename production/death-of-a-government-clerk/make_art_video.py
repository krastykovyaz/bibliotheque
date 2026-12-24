#!/usr/bin/env python3
"""Extra pictures for the video only (make_art.py draws the ones of the book). Run in this folder."""
import os, sys, importlib.util
_s = importlib.util.spec_from_file_location("base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_art.py")); base = importlib.util.module_from_spec(_s); _s.loader.exec_module(base)
globals().update({k: v for k, v in vars(base).items() if not k.startswith("__")})


def s_interval():
    """The foyer in the interval: the clerk hovers beside the general."""
    b = room("#6a2c38", "#45202a")
    for x in (180, 800, 1420):
        b += glow(x, 190, 210, "#ffc06a", .55) + rect(x - 8, 186, 16, 44, "#a9812f") + circ(x, 178, 18, "#ffe9b0")
    b += rect(340, 90, 300, 550, "#8a2430", 8) + path("M350 90 C420 260 390 470 350 630 Z M630 90 C560 260 590 470 630 630 Z", "#6a1a26") + rect(330, 76, 320, 26, GOLD)
    b += shadow(130, 770) + woman(130, 770, 1.15, 1, dress="#3e4a6a", apron=None, arm="down") + shadow(270, 775) + man(270, 775, 1.15, -1, "peasant", coat="#35303c", legs="#22222a")
    b += shadow(1420, 770) + man(1420, 770, 1.2, -1, "nikolai", coat="#3a3440", legs="#22222a", shirt="#f2ecdc")
    b += shadow(1020, 830, 100) + man(1020, 830, 1.65, 1, "general", coat=UNIFORM, legs="#23262e", arm="down", belt="#c79a4a")
    b += shadow(700, 830) + g('<g transform="rotate(10)">' + man(0, 0, 1, 1, "clerk", coat=TAIL, legs="#23262e", arm="front", shirt="#f2ecdc", walk=True) + "</g>", 700, 830, 1.45)
    return b


def s_home():
    """At home the same evening: he tells his wife."""
    b = room("#7a7458", "#57503c")
    b += window(1190, 110, 250, 300, vgrad(1190, 110, 250, 300, "#1c2440", "#47506e") + circ(1370, 180, 26, "#e9e4c8"), curtain="#6a3a34")
    b += portrait(300, 90, 160, 200, "lady", seed=2) + glow(800, 420, 520, "#ffc06a", .4)
    b += table(810, 820, 1.35, w=260) + samovar(810, 682, .85) + glass(720, 682) + glass(905, 682)
    b += shadow(430, 820, 110) + chair(430, 820) + seated(430, 820, 1.5, 1, "clerk", coat=TAIL, legs="#23262e", arm="up", slippers="#141214")
    b += shadow(1100, 830, 90) + woman(1100, 830, 1.55, -1, dress="#5a3f58", apron="#e8e2d2", arm="down")
    return b


def s_street():
    """Walking home, composing a letter he will not write."""
    b = vgrad(0, 0, W, 660, "#2c3658", "#7a6478", "#d8a070")
    for x, c, r_ in ((150, "#8a7a68", "#4a3034"), (520, "#6e6a72", "#34343e"), (1090, "#948068", "#5a3834"), (1450, "#77706a", "#3a3a42")):
        b += house(x, 660, 2.3, c, r_, win=3, wdt=170)
    b += rect(0, 660, W, 240, "#55505a") + "".join(line(0, y, W, y, "#464250", 4) for y in (700, 750, 815))
    for x in (330, 1270):
        b += glow(x, 350, 170, "#ffd27a", .8) + line(x, 790, x, 370, "#1d1a1c", 14) + rect(x - 24, 326, 48, 52, "#ffe2a0", 8, 'stroke="#1d1a1c" stroke-width="7"')
    b += shadow(800, 830, 90) + g('<g transform="rotate(9)">' + man(0, 0, 1, 1, "clerk", coat=TAIL, legs="#23262e", arm="down", shirt="#f2ecdc", walk=True) + "</g>", 800, 830, 1.65)
    b += rect(960, 190, 200, 150, "#efe9da", 8, op(.9)) + path("M960 198 L1060 276 L1160 198", "none", "#8a7a5a", 6) + circ(940, 368, 19, "#efe9da", op(.85)) + circ(912, 411, 11, "#efe9da", op(.8))
    return b


PICTURES = {"5_interval": s_interval, "6_home": s_home, "7_street": s_street}

for name, f in PICTURES.items():
    gb._ids[0] = 0
    open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
print(len(PICTURES), "extra pictures")

