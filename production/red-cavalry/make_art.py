#!/usr/bin/env python3
"""Draws the pictures of Red Cavalry as SVG (art/*.svg). Flat shapes, silhouettes, no violence. Run from the book folder, then render.py."""
import base64, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "pipeline", "fonts")
os.makedirs(os.path.join(HERE, "art"), exist_ok=True)


def save(name, body, w=1600, h=900, defs=""):
    open(os.path.join(HERE, "art", name + ".svg"), "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>')


def grad(i, stops):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>"


def glow(i, c):
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="0.75"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'


def rect(x, y, w, h, c, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def circ(x, y, r, c, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'


def path(d, c="none", extra=""):
    return f'<path d="{d}" fill="{c}" {extra}/>'


def line(d, c, w):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def stars(n, w, h, seed):
    r = random.Random(seed)
    return "".join(circ(round(r.random() * w), round(r.random() * h), round(r.uniform(1, 2.6), 1), "#f4e8c8", f'opacity="{r.uniform(.3, .85):.2f}"') for _ in range(n))


def grass(n, x0, x1, y0, y1, colors, seed, L=34, sw=3):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, l = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(L * .4, L)
        out.append(line(f"M{x:.0f} {y:.0f}l{r.uniform(-8, 8):.0f} {-l:.0f}", r.choice(colors), sw))
    return "".join(out)


def horse(x, y, s=1.0, c="#14101c", flip=False, rider=True, lance=False, graze=False):
    """A walking horse facing right; (x, y) is the ground under its middle; about 260 units long at s=1."""
    g = []
    # legs
    for d in ("M-62 -92 L-72 -50 L-90 -6", "M-42 -88 L-34 -48 L-40 -2", "M54 -92 L60 -48 L58 -2", "M70 -96 L96 -66 L92 -34"):
        g.append(line(d, c, 13))
    # tail
    g.append(path("M-82 -134 C-124 -132 -128 -92 -138 -46 C-112 -66 -104 -100 -76 -112 Z", c))
    # body
    g.append(path("M-88 -122 C-86 -152 -48 -154 -18 -142 C12 -134 40 -142 58 -150 C88 -146 100 -116 86 -96 C70 -76 36 -82 8 -78 C-22 -72 -54 -74 -74 -86 C-88 -96 -90 -108 -88 -122 Z", c))
    if graze:
        g.append(path("M48 -148 C86 -140 108 -104 128 -56 C136 -36 156 -26 150 -14 C142 -4 126 -12 120 -26 C104 -48 82 -88 62 -94 Z", c))
    else:
        g.append(path("M44 -144 C68 -166 84 -196 110 -212 L114 -230 L123 -212 C136 -204 150 -182 164 -168 C170 -158 162 -148 150 -152 C138 -158 128 -168 120 -170 C108 -154 104 -124 88 -106 Z", c))
        g.append(line("M110 -212 C88 -200 78 -170 56 -154", c, 11))
    if rider:
        g.append(path("M-30 -146 C-30 -176 -22 -206 -4 -218 L20 -214 C26 -192 24 -168 16 -146 Z", c))
        g.append(circ(10, -234, 18, c))
        g.append(path("M-10 -244 Q8 -272 30 -246 L34 -240 L-12 -238 Z", c))
        g.append(line("M6 -148 L34 -114 L30 -82", c, 14))
        g.append(line("M10 -202 L40 -176 L74 -172", c, 10))
    if lance:
        g.append(line("M-14 -170 L6 -350", c, 5))
        g.append(path("M6 -348 C-24 -356 -50 -334 -86 -344 L-74 -318 L-88 -296 C-56 -288 -30 -312 1 -302 Z", "#a8322a"))
    f = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({f} {s})">{"".join(g)}</g>'


def font_css():
    faces = []
    for f, fam, wt, rng in (("lora-latin-700-normal", "LL", 700, ""), ("lora-latin-600-normal", "LL", 600, ""),
                            ("lora-cyrillic-wght-normal", "LC", "400 700", "")):
        b = base64.b64encode(open(os.path.join(FONTS, f + ".woff2"), "rb").read()).decode()
        faces.append(f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{b}) format('woff2');font-weight:{wt};}}")
    return "<style>" + "".join(faces) + "</style>"


def text(x, y, s, size, c, fam, weight=700, ls=0):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{fam}, Georgia, serif" font-weight="{weight}" font-size="{size}" letter-spacing="{ls}" fill="{c}">{s}</text>'


def cover(name, author, title, fam, size):
    defs = font_css() + grad("sky", [(0, "#171a33"), (.45, "#3b2b46"), (.72, "#a8453a"), (.84, "#d98a52")]) + glow("g", "#f6c27a")
    b = rect(0, 0, 3000, 3000, "url(#sky)") + stars(140, 3000, 1300, 3)
    b += circ(1500, 2330, 720, "url(#g)") + circ(1500, 2330, 250, "#f2c27c")
    b += path("M0 2360 C500 2300 900 2370 1500 2340 C2100 2310 2500 2350 3000 2310 L3000 3000 L0 3000Z", "#5c2a2c")
    for i, (x, s) in enumerate([(360, 1.05), (720, 1.2), (1190, 1.55), (1790, 1.35), (2250, 1.2), (2640, 1.0)]):
        b += horse(x, 2470 + (30 if i % 2 else 0), s, "#1b1018", lance=i in (2, 4))
    b += path("M0 2480 C600 2440 1100 2530 1700 2490 C2200 2460 2600 2500 3000 2470 L3000 3000 L0 3000Z", "#2a161c")
    b += grass(900, 0, 3000, 2540, 3000, ["#5c2a2c", "#7a3a30", "#3d1f24"], 5, 80, 6)
    b += rect(0, 2900, 3000, 100, "#2a161c")
    b += text(1500, 420, author, 92, "#e2bd74", fam, 600, 30)
    for i, t in enumerate(title):
        b += text(1500, 750 + i * (size + 40), t, size, "#f5e8c8", fam)
    yy = 750 + (len(title) - 1) * (size + 40) + 130
    b += rect(1200, yy, 600, 9, "#e2bd74") + rect(1330, yy + 30, 340, 5, "#e2bd74")
    save(name, b, 3000, 3000, defs)


cover("cover", "ISAAC BABEL", ["Red Cavalry"], "LL", 300)
cover("cover_ru", "ИСААК БАБЕЛЬ", ["Конармия"], "LC", 310)

# 1. The crossing of the Zbruch: moon on the water, broken bridge, carts and riders fording
d = grad("sky", [(0, "#151a34"), (.7, "#4a3a58"), (1, "#8a5660")]) + grad("w", [(0, "#4c4066"), (1, "#141830")]) + glow("g", "#f4e2b0")
b = rect(0, 0, 1600, 520, "url(#sky)") + stars(70, 1600, 330, 11) + circ(1160, 190, 190, "url(#g)") + circ(1160, 190, 62, "#f6e7bc")
b += path("M0 440 C260 390 420 450 700 420 C1000 390 1300 450 1600 400 L1600 540 L0 540Z", "#221f38")
b += rect(0, 520, 1600, 380, "url(#w)")
r = random.Random(2)
for i in range(46):
    y = 540 + i * 8; wdt = r.uniform(30, 150) * (1 - i / 80)
    b += line(f"M{1160 - wdt / 2 + r.uniform(-30, 30):.0f} {y}h{wdt:.0f}", "#f1dfae", 3)
# broken bridge
b += path("M0 470 L250 470 L292 486 L268 500 L0 500Z", "#0f0d1a") + "".join(rect(x, 498, 18, 110, "#0f0d1a") for x in (40, 130, 215))
b += line("M300 560 L356 604", "#0f0d1a", 16) + line("M318 530 L322 600", "#0f0d1a", 14)
# riders and carts in the water
def ford(body, x, y, wl, half, i):
    """Cuts a figure off at the waterline and draws two ripples there (no patch over the water)."""
    return (f'<clipPath id="c{i}"><rect x="0" y="0" width="1600" height="{wl}"/></clipPath><g clip-path="url(#c{i})">{body}</g>'
            + line(f"M{x - half:.0f} {wl}h{half * 2:.0f}", "#9d8fb8", 4) + line(f"M{x - half * .6:.0f} {wl + 16}h{half * 1.1:.0f}", "#6d618c", 4))


for i, (x, y, s) in enumerate(((560, 700, .9), (820, 660, .72), (1370, 640, .6))):
    b += ford(horse(x, y, s, "#100d1b"), x, y, round(y - 36 * s), 135 * s, i)
cart = path("M940 700 L1130 700 L1112 750 L962 750Z", "#100d1b") + circ(975, 750, 42, "none", 'stroke="#100d1b" stroke-width="12"') + circ(1100, 750, 42, "none", 'stroke="#100d1b" stroke-width="12"')
cart += path("M990 700 C990 660 1010 650 1030 652 L1040 700Z", "#100d1b") + circ(1022, 638, 20, "#100d1b") + horse(1210, 752, .6, "#100d1b", rider=False) + line("M1128 712 L1170 690", "#100d1b", 7)
b += ford(cart, 1100, 752, 752, 190, 9)
save("1_crossing", b, defs=d)

# 2. Pan Apolek's table in the kitchen: lamp, little panels, paints and brushes
d = grad("wall", [(0, "#2b2030"), (1, "#4a3038")]) + glow("g", "#ffc878")
b = rect(0, 0, 1600, 900, "url(#wall)")
# night window with the white church
b += rect(1090, 90, 360, 420, "#1a2244") + stars(16, 1, 1, 1)
b += "".join(circ(x, y, 2.5, "#f4e8c8") for x, y in ((1130, 130), (1200, 190), (1400, 150), (1330, 240), (1150, 260)))
b += rect(1200, 340, 130, 170, "#cfc6c0") + path("M1190 345 L1265 270 L1340 345Z", "#cfc6c0") + line("M1265 270v-60M1245 232h40", "#cfc6c0", 8) + rect(1245, 420, 40, 90, "#1a2244")
b += rect(1090, 90, 360, 420, "none", 'stroke="#7a5238" stroke-width="22"') + line("M1270 90V205M1090 300H1180M1360 300H1450", "#7a5238", 10)
b += circ(620, 390, 430, "url(#g)")
b += path("M0 620 L1600 620 L1600 900 L0 900Z", "#6b4330") + rect(0, 620, 1600, 24, "#8a5a3e")
# lamp
b += path("M560 620 C560 560 600 550 600 500 L660 500 C660 550 700 560 700 620Z", "#7a5a34") + path("M588 500 C570 420 600 380 630 340 C660 380 690 420 672 500Z", "#ffd58a", 'opacity="0.85"') + path("M610 470 C608 440 625 425 632 405 C642 425 655 440 650 470Z", "#fff3cc")
# painted panels: angels' haloes and faces left plain
for x, y, w, h, c in ((150, 350, 190, 250, "#7c2f46"), (370, 420, 140, 180, "#2f5a50"), (800, 390, 170, 215, "#31456e")):
    b += rect(x, y, w, h, "#b8864e") + rect(x + 14, y + 14, w - 28, h - 28, c)
    cx = x + w / 2
    b += circ(cx, y + h * .34, w * .24, "#e8bd5e") + circ(cx, y + h * .36, w * .13, "#e9c6a6") + path(f"M{x + 28} {y + h - 14} C{x + 34} {y + h * .5} {x + w - 34} {y + h * .5} {x + w - 28} {y + h - 14}Z", "#d9d0c0")
# paint pots and brushes
for x, c in ((960, "#a8322a"), (1030, "#d2a23c"), (1100, "#2f5a86"), (1170, "#3f7a52")):
    b += rect(x, 570, 52, 52, "#cdb9a0") + f'<ellipse cx="{x + 26}" cy="570" rx="26" ry="9" fill="{c}"/>'
b += rect(1270, 540, 70, 82, "#7d8a92") + "".join(line(f"M{1305 + dx} 545L{1305 + dx * 3} 430", "#c9a06a", 8) + circ(1305 + dx * 3, 426, 9, c) for dx, c in ((-16, "#a8322a"), (0, "#2a211c"), (18, "#d2a23c")))
# two white mice
for x in (760, 900):
    b += f'<ellipse cx="{x}" cy="668" rx="34" ry="18" fill="#efe9e0"/>' + circ(x + 30, 662, 13, "#efe9e0") + circ(x + 28, 650, 7, "#e0b8b0") + line(f"M{x - 32} 672c-30 6-40 24-70 16", "#e0b8b0", 4)
save("2_apolek", b, defs=d)

# 3. Gedali's shop on Sabbath eve
d = grad("sky", [(0, "#30385e"), (1, "#d48f86")]) + glow("g", "#ffd9a0")
b = rect(0, 0, 1600, 900, "url(#sky)") + circ(1430, 110, 70, "url(#g)") + circ(1430, 110, 9, "#fff6da")
b += rect(150, 170, 1150, 640, "#5a4048") + path("M110 190 L725 60 L1340 190Z", "#3a2a34") + rect(0, 800, 1600, 100, "#2e242c")
b += rect(240, 280, 620, 440, "#f0c88a") + "".join(line(f"M250 {y}H850", "#7a5238", 12) for y in (430, 575))
# globe, ship rope, old compass, stuffed eagle, slippers, pan, flowers
b += circ(320, 365, 46, "#6b7f8a") + line("M320 305a60 60 0 0 1 0 120M320 425v4", "#4a3038", 7)
b += "".join(circ(470, 385, r, "none", 'stroke="#8a6a44" stroke-width="9"') for r in (38, 24, 10))
b += circ(600, 385, 40, "#4a3038") + circ(600, 385, 29, "#e8dcc0") + path("M600 362L608 385L600 408L592 385Z", "#a8322a")
b += path("M750 330 C720 320 690 345 682 380 C700 366 718 364 732 368 L736 420 L766 420 L768 368 C782 364 800 366 818 380 C810 345 780 320 750 330Z", "#4a3038") + circ(750, 325, 17, "#4a3038") + path("M762 322l20 6-18 8z", "#d2a23c")
b += path("M290 560 q10-36 46-26 q10 26 62 26 l0 14 l-108 0z", "#c9962c") + path("M420 560 q10-36 46-26 q10 26 62 26 l0 14 l-108 0z", "#c9962c")
b += path("M600 515h100l-10 58h-80z", "#3a4450") + line("M700 525h62", "#3a4450", 10)
for x in (300, 420, 560, 700, 800):
    b += line(f"M{x} 715V650", "#6a5638", 6) + "".join(circ(x + 18 * math.cos(a), 650 + 18 * math.sin(a), 11, "#9c6a68") for a in (0, 1.3, 2.5, 3.8, 5)) + circ(x, 650, 8, "#d2a23c")
b += rect(240, 280, 620, 440, "none", 'stroke="#2e1e24" stroke-width="20"')
b += rect(960, 310, 240, 490, "#33242c") + circ(995, 570, 10, "#d2a23c")
# Gedali: top hat, long green coat, grey beard, feather broom
b += path("M1010 800 C1012 690 1030 590 1070 560 L1120 560 C1160 590 1172 690 1176 800Z", "#38584a")
b += circ(1095, 525, 40, "#d9b294") + path("M1062 530 C1066 590 1086 615 1096 640 C1108 612 1128 588 1130 530 C1112 552 1080 552 1062 530Z", "#c9c6c0")
b += rect(1062, 405, 66, 86, "#17121a") + rect(1040, 486, 112, 12, "#17121a") + circ(1080, 522, 11, "none", 'stroke="#2a211c" stroke-width="5"') + circ(1110, 522, 11, "none", 'stroke="#2a211c" stroke-width="5"')
b += line("M1140 620 L1230 660", "#38584a", 22) + circ(1232, 662, 14, "#d9b294") + line("M1232 662L1290 600", "#7a5238", 9)
b += "".join(line(f"M1290 600q{dx} {dy} {dx * 2} {dy + 20}", c, 9) for dx, dy, c in ((-6, -50, "#a8322a"), (10, -46, "#d2a23c"), (26, -30, "#31456e"), (34, -8, "#8a5a3e")))
# padlocked stalls
for x in (1360, 1490):
    b += rect(x, 650, 100, 150, "#40303a") + circ(x + 50, 720, 12, "none", 'stroke="#c9c6c0" stroke-width="6"') + rect(x + 36, 726, 28, 24, "#c9c6c0")
save("3_gedali", b, defs=d)

# 4. The yard: hayloft, cauldron, goose, the moon "like a cheap earring"
d = grad("sky", [(0, "#1d2244"), (1, "#8a5a62")]) + glow("g", "#f8dc9c") + glow("f", "#ff9a4a")
b = rect(0, 0, 1600, 900, "url(#sky)") + stars(50, 1600, 340, 21) + circ(980, 170, 110, "url(#g)") + circ(980, 170, 40, "#f0c660") + circ(996, 158, 32, "#3a3356") + line("M980 130v-26", "#f0c660", 4)
b += rect(0, 640, 1600, 260, "#4a3630")
b += rect(90, 390, 470, 300, "#6b4a3a") + path("M40 410 L325 220 L610 410Z", "#a8843e") + grass(160, 110, 540, 330, 410, ["#c9a45a", "#8a6a2e"], 8, 40, 4)
b += rect(190, 480, 110, 110, "#f4c56e") + line("M245 480v110M190 535h110", "#5a3a2a", 8) + rect(390, 470, 110, 220, "#33231f")
b += circ(850, 700, 170, "url(#f)")
b += line("M760 760L850 520L940 760", "#1c1418", 12) + line("M850 520v80", "#1c1418", 5) + path("M790 600h120c0 70-30 100-60 100s-60-30-60-100z", "#1c1418") + path("M810 750q10-50 30-30q10-44 32-8q20-18 22 38z", "#f29a3c")
b += "".join(line(f"M{x} 590q-24-34 0-62t0-60", "#c9bcc4", 6) for x in (828, 872))
# seated cossacks as quiet shapes
for x, s in ((1180, 1), (1300, .92), (1430, 1.04)):
    b += f'<g transform="translate({x} 750) scale({s})">' + path("M-60 0 C-56-80-36-130 0-132 C36-130 56-80 62 0Z", "#22171c") + circ(0, -160, 30, "#22171c") + rect(-30, -212, 60, 40, "#22171c", 'rx="14"') + "</g>"
# goose
b += f'<ellipse cx="560" cy="760" rx="92" ry="54" fill="#eee8dc"/>' + line("M626 742C672 726 640 662 668 646", "#eee8dc", 30) + circ(676, 642, 23, "#eee8dc") + path("M694 636l44 12-42 12z", "#d98a32") + circ(680, 636, 4, "#22171c") + path("M478 744l-42-18 26 44z", "#eee8dc") + line("M545 810v34h22M592 808v36h22", "#d98a32", 9)
b += path("M490 752q60 46 122 4q-48-14-122-4z", "#cfc8bc")
save("4_yard", b, defs=d)

# 5. The tachanka in the poppy fields of Volhynia
d = grad("sky", [(0, "#6f86a8"), (1, "#f0d4a8")])
b = rect(0, 0, 1600, 900, "url(#sky)") + circ(300, 250, 70, "#f2a45c")
b += path("M0 500 C300 420 600 500 900 450 C1200 400 1400 470 1600 440 L1600 900 L0 900Z", "#b8a45a")
b += rect(1180, 330, 70, 120, "#e8ddd0") + path("M1170 335l45-62 45 62z", "#8a4a3a") + line("M1215 273v-34M1202 252h26", "#5a3a2a", 6)
b += path("M0 560 C400 500 800 580 1600 520 L1600 900 L0 900Z", "#c99a48") + path("M0 700 C500 650 1000 720 1600 660 L1600 900 L0 900Z", "#d9c49a")
r = random.Random(9)
for _ in range(520):
    x, y = r.uniform(0, 1600), r.uniform(545, 900)
    if 705 - 40 < y < 830:
        continue
    b += line(f"M{x:.0f} {y:.0f}v18", "#5f7a3c", 3) + circ(round(x), round(y), round(3 + (y - 540) / 45, 1), r.choice(["#b23a30", "#c4483a", "#8a2e50"]))
ink = "#241a20"
b += horse(930, 800, 1.05, "#3a2a2a", rider=False) + horse(1010, 782, 1.0, ink, rider=False)
b += path("M380 640 C400 610 420 620 440 650 L660 650 C690 640 700 610 720 600 L730 720 L400 720Z", ink) + line("M720 690 L900 680", ink, 10)
for x, rr in ((440, 72), (660, 82)):
    y = 800 - rr
    b += circ(x, y, rr, "none", f'stroke="{ink}" stroke-width="13"') + "".join(line(f"M{x} {y}l{rr * math.cos(k * math.pi / 5):.0f} {rr * math.sin(k * math.pi / 5):.0f}", ink, 5) for k in range(10)) + circ(x, y, 13, ink)
b += path("M640 650 C640 590 652 560 675 555 C700 560 706 600 704 650Z", ink) + circ(678, 530, 26, ink) + rect(652, 494, 52, 24, ink, 'rx="8"') + line("M690 590L760 600L900 612", ink, 8)
b += path("M470 650 C470 600 484 572 506 570 C530 574 540 610 540 650Z", ink) + circ(508, 546, 25, ink) + circ(518, 546, 9, "none", 'stroke="#f0d4a8" stroke-width="3"')
save("5_tachanka", b, defs=d)

# 6. The song: an accordion on a bench by the window, the star of the fields
d = grad("sky", [(0, "#10163a"), (1, "#3c4a72")]) + glow("g", "#f8ecc0")
b = rect(0, 0, 1600, 900, "url(#sky)") + stars(110, 1600, 500, 31) + circ(1180, 170, 130, "url(#g)")
b += path("M1180 120L1192 158L1230 170L1192 182L1180 220L1168 182L1130 170L1168 158Z", "#fdf5d0")
b += path("M0 560 C400 520 900 590 1600 530 L1600 900 L0 900Z", "#1c2440") + grass(260, 700, 1600, 580, 720, ["#39466a", "#2c3658"], 4, 46, 4)
b += rect(120, 330, 560, 460, "#3a2a30") + path("M70 350L400 160L730 350Z", "#241a22") + "".join(line(f"M125 {y}H675", "#2c2026", 6) for y in range(390, 780, 56))
b += rect(300, 440, 200, 180, "#f2bd66") + line("M400 440v180M300 530h200", "#4a3028", 12) + rect(286, 426, 228, 208, "none", 'stroke="#7a5a48" stroke-width="16"')
b += rect(0, 790, 1600, 110, "#151526")
b += rect(640, 710, 520, 28, "#7a5238") + rect(680, 738, 24, 80, "#5a3a2a") + rect(1100, 738, 24, 80, "#5a3a2a")
# accordion
b += rect(760, 540, 92, 170, "#8a2e30", 'rx="12"') + rect(966, 540, 92, 170, "#8a2e30", 'rx="12"')
b += "".join(path(f"M{852 + i * 19} 550l10 -10l9 10v150l-9 10l-10-10z", "#c9b08a" if i % 2 else "#6b4a3a") for i in range(6))
b += "".join(circ(785, 565 + i * 26, 8, "#efe6d2") + circ(822, 578 + i * 26, 8, "#efe6d2") for i in range(5))
b += "".join(rect(985, 558 + i * 20, 56, 14, "#efe6d2", 'rx="3"') for i in range(7))
save("6_song", b, defs=d)

# 7. Sabbath candles and prayer books at the rabbi's
d = grad("wall", [(0, "#141222"), (1, "#3a2430")]) + glow("g", "#ffd088")
b = rect(0, 0, 1600, 900, "url(#wall)")
b += rect(120, 80, 320, 400, "#232c52") + circ(330, 180, 34, "#f0e2b4") + circ(346, 170, 30, "#232c52") + rect(120, 80, 320, 400, "none", 'stroke="#5a3a30" stroke-width="18"') + line("M280 80v400M120 250h320", "#5a3a30", 9)
# curtain of the ark
b += rect(1110, 90, 330, 520, "#5a2440") + "".join(line(f"M{x} 140q14 220 0 460", "#44182f", 16) for x in range(1150, 1430, 60)) + rect(1090, 80, 370, 62, "#7a3450") + line("M1100 144H1450", "#c9962c", 8)
b += circ(720, 370, 330, "url(#g)") + circ(880, 370, 330, "url(#g)")
b += rect(0, 640, 1600, 260, "#e6dccb") + rect(0, 640, 1600, 20, "#c9bca4")
for x in (720, 880):
    b += path(f"M{x - 60} 690h120l-24-26h-72z", "#a8966a") + rect(x - 14, 560, 28, 104, "#a8966a") + f'<ellipse cx="{x}" cy="560" rx="36" ry="10" fill="#c9b680"/>'
    b += rect(x - 12, 390, 24, 170, "#f4ecd8") + path(f"M{x} 300C{x + 34} 345 {x + 26} 384 {x} 386C{x - 26} 384 {x - 34} 345 {x} 300Z", "#ffc45e") + path(f"M{x} 332C{x + 14} 352 {x + 12} 376 {x} 376C{x - 12} 376 {x - 14} 352 {x} 332Z", "#fff1c4")
# braided bread and an open book
b += f'<ellipse cx="1150" cy="700" rx="150" ry="52" fill="#b87a38"/>' + "".join(line(f"M{x} 660q50 30 12 80", "#8a5424", 12) for x in range(1040, 1250, 46))
b += path("M230 690C300 660 370 665 420 695C470 665 540 660 610 690L610 790C540 765 470 772 420 800C370 772 300 765 230 790Z", "#f6efdc", 'stroke="#6b4a3a" stroke-width="8"') + line("M420 695v105", "#6b4a3a", 6)
b += "".join(line(f"M{x} {y}q60 -14 130 6", "#8a7762", 5) for x in (260, 450) for y in (708, 730, 752))
save("7_candles", b, defs=d)
print("ok")
