#!/usr/bin/env python3
"""art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000: a dark lime avenue at dusk, a wild-rose bush, two figures walking away."""
import random, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *

S = 3000
GOLD_, CREAM_ = "#c79a4a", "#efe6d2"


def avenue():
    rnd = random.Random(7)
    b = vgrad(0, 0, S, 2000, "#12162a", "#3a3454", "#a86a4a", "#e8b070")
    b += glow(1500, 1500, 900, "#ffd9a0", .55) + circ(1500, 1420, 110, "#fbeccb")
    b += rect(0, 1500, S, 1500, "#1c1a22")
    # the path: a long trapezoid to the vanishing point
    b += path("M1440 1500 L1560 1500 L2300 3000 L700 3000 Z", "#6b5a48") + path("M1470 1500 L1530 1500 L1760 3000 L1240 3000 Z", "#8a7660", e=op(.5))
    # rows of lime trees: from far (small) to near (big)
    for side in (-1, 1):
        for k in range(14, -1, -1):
            t = k / 14.0                       # 0 near, 1 far
            sc = 0.22 + 2.4 * (1 - t) ** 2.0
            x = 1500 + side * (60 + 1040 * (1 - t) ** 1.6 * 1.0 + 30)
            base = 1500 + 1500 * (1 - t) ** 1.9
            h = 1300 * sc * .9 + 160
            tw = 40 * sc + 10
            b += rect(x - tw / 2, base - h * .55, tw, h * .56, "#16120f")
            for j in range(7):
                dx = rnd.uniform(-.6, .6) * h * .42; dy = rnd.uniform(-.1, .45) * h
                b += ell(x + dx, base - h * .62 - dy, h * rnd.uniform(.20, .30), h * rnd.uniform(.16, .24), rnd.choice(["#11201a", "#162a20", "#0f1a18", "#1b3024"]))
    b += glow(1500, 1500, 500, "#ffcf8a", .35)
    # a wild-rose bush in the foreground
    for i in range(220):
        x = rnd.uniform(60, 760); y = rnd.uniform(2200, 2900)
        b += circ(x, y, rnd.uniform(14, 34), rnd.choice(["#23351f", "#2c4126", "#1c2a1a"]))
    for i in range(60):
        x = rnd.uniform(90, 740); y = rnd.uniform(2250, 2850)
        b += circ(x, y, 15, rnd.choice(["#c4405a", "#d65a70", "#a8304a"])) + circ(x, y, 5, "#f0d070")
    # two small figures from behind
    b += g(man(0, 0, 1.0, 1, coat="#2a2c3a", style="back", hair="#1c1410"), 1380, 2330, .78) + g(woman(0, 0, 1.0, 1, dress="#8a4a52", style="back", hair="#4a2a1c"), 1560, 2330, .74)
    return b


def cover(lang):
    if lang == "ru":
        a, t, sub = "ИВАН БУНИН", [("Тёмные", 400), ("аллеи", 400)], ["СОРОК РАССКАЗОВ"]
    else:
        a, t, sub = "IVAN BUNIN", [("Dark", 400), ("Avenues", 400)], ["FORTY STORIES"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="34" fill="{GOLD_}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM_}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD_}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="80" letter-spacing="16" fill="{CREAM_}" opacity=".88">{w}</text>'
    return svg(avenue() + txt + "</g>", S, S, False)


for lang, f in (("en", "cover"), ("ru", "cover_ru")):
    artlib._ids[0] = 0
    out = cover(lang)
    import os
    if not (os.path.exists(f"art/{f}.svg") and open(f"art/{f}.svg").read() == out):
        open(f"art/{f}.svg", "w").write(out)
print("covers written")
