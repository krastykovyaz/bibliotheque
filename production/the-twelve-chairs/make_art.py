#!/usr/bin/env python3
"""Draws art/*.svg for The Twelve Chairs (12 scenes and the two covers). Run, then render with render_art.py."""
import base64, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "art")
FONTS = os.path.join(HERE, "..", "pipeline", "fonts")
os.makedirs(ART, exist_ok=True)
R = random.Random(12)
W, H = 1600, 900
INK = "#1d1714"


def grad(i, *stops, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rect(x, y, w, h, c, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def circle(x, y, r, c, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def ellipse(x, y, rx, ry, c, extra=""):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=""):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" {extra}/>'


def path(d, c="none", extra=""):
    return f'<path d="{d}" fill="{c}" {extra}/>'


def stroke(d, c, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def line(x1, y1, x2, y2, c, w, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def text(x, y, t, size, c, extra="", fam="L"):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{c}" text-anchor="middle" {extra}>{t}</text>'


def fontface():
    def b64(n):
        return base64.b64encode(open(os.path.join(FONTS, n), "rb").read()).decode()
    latin = b64("lora-latin-700-normal.woff2")
    cyr = b64("lora-cyrillic-wght-normal.woff2")
    return (f'<style>@font-face{{font-family:L;font-weight:700;src:url(data:font/woff2;base64,{latin}) format("woff2")}}'
            f'@font-face{{font-family:C;font-weight:400 700;src:url(data:font/woff2;base64,{cyr}) format("woff2")}}</style>')


def save(name, body, defs="", w=W, h=H):
    open(os.path.join(ART, name + ".svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>')


def g(x, y, s, body, flip=False, rot=0):
    f = f"scale({-s},{s})" if flip else f"scale({s})"
    return f'<g transform="translate({x},{y}) rotate({rot}) {f}">{body}</g>'


def chair(x, y, s, wood="#4a2416", seat="#e9dcc0", flowers=True, ripped=False, rot=0, flip=False):
    """A Gambs chair seen three-quarter; (x, y) is the floor under the middle of the seat; height about 260*s."""
    b = ""
    b += stroke("M-58,-108 C-66,-170 -70,-220 -52,-252", wood, 13) + stroke("M58,-108 C66,-170 70,-220 52,-252", wood, 13)
    b += stroke("M-58,-248 C-30,-272 30,-272 58,-248", wood, 17)
    b += path("M-42,-240 C-18,-254 18,-254 42,-240 C52,-206 50,-172 40,-148 C16,-140 -16,-140 -40,-148 C-50,-172 -52,-206 -42,-240 Z", seat)
    b += stroke("M-42,-240 C-18,-254 18,-254 42,-240 C52,-206 50,-172 40,-148 C16,-140 -16,-140 -40,-148 C-50,-172 -52,-206 -42,-240 Z", wood, 6)
    b += stroke("M-52,-100 C-66,-60 -48,-34 -66,0", wood, 14) + stroke("M52,-100 C66,-60 48,-34 66,0", wood, 14)
    b += stroke("M-40,-100 C-46,-70 -40,-40 -46,-20", wood, 9) + stroke("M40,-100 C46,-70 40,-40 46,-20", wood, 9)
    b += path("M-70,-108 C-50,-132 50,-132 70,-108 L66,-96 L-66,-96 Z", seat)
    b += path("M-70,-100 L70,-100 L64,-84 C30,-76 -30,-76 -64,-84 Z", wood)
    if flowers:
        for fx, fy in [(-18, -214), (16, -190), (-12, -166), (22, -228), (-30, -112), (6, -114), (40, -108)]:
            for k in range(5):
                a = k * 2 * math.pi / 5
                b += circle(fx + 5.5 * math.cos(a), fy + 5.5 * math.sin(a), 3.6, "#a8413a")
            b += circle(fx, fy, 3, "#e3b04b") + ellipse(fx + 11, fy + 7, 6, 2.6, "#5f7f4a")
    if ripped:
        b += path("M-34,-116 L-16,-132 L-6,-116 L8,-136 L20,-116 L38,-126 L30,-106 L-26,-106 Z", "#6b5136")
        for sx, lean, n in [(-22, -20, 5), (3, 3, 7), (25, 24, 4)]:
            for k in range(n):
                cx, cy = sx + lean * k / n, -122 - k * 8.5
                b += ellipse(cx, cy, 11, 4.5, "none", f'stroke="#d8dde0" stroke-width="2.6" transform="rotate({lean * .6:.0f} {cx:.1f} {cy:.1f})"')
            b += stroke(f"M{sx + lean + 10},{-122 - n * 8.5 + 6} q6,-9 -4,-13", "#d8dde0", 2.6)
        b += path("M-34,-114 C-62,-118 -76,-96 -84,-74 L-72,-80 L-70,-66 C-62,-90 -48,-102 -30,-104 Z", "#e9dcc0")
    return g(x, y, s, b, flip, rot)


def bender(x, y, s, flip=False, arm="side", c="#1f2a3d", walk=False):
    """Ostap: white-topped cap, scarf, suit; (x, y) at the feet; height about 200*s."""
    b = ""
    if walk:
        b += line(-8, -86, -34, -4, c, 19) + line(10, -86, 30, -8, c, 19)
    else:
        b += line(-10, -86, -18, -4, c, 19) + line(10, -86, 18, -4, c, 19)
    b += path("M-34,0 q4,-14 24,-10 l0,10 Z", "#8a4a22") + path("M12,0 l0,-12 q22,-2 26,12 Z", "#8a4a22")
    b += path("M-28,-84 C-36,-126 -34,-148 -12,-154 L14,-154 C36,-148 36,-126 28,-84 Z", c)
    b += path("M-8,-154 L0,-122 L9,-154 Z", "#efe6d2")
    b += stroke("M-10,-152 C4,-146 14,-150 12,-154", "#c9542f", 9) + stroke("M6,-148 q16,16 30,10", "#c9542f", 8)
    b += circle(0, -171, 17, "#c98d68")
    b += path("M-18,-178 q18,-14 36,0 l8,3 l-44,2 Z", INK) + path("M-19,-183 q19,-24 38,0 Z", "#f4efe2")
    if arm == "up":
        b += line(22, -142, 48, -176, c, 14) + circle(52, -181, 8, "#c98d68") + line(-22, -142, -34, -92, c, 14)
    elif arm == "out":
        b += line(20, -140, 62, -122, c, 14) + circle(68, -120, 8, "#c98d68") + line(-22, -142, -34, -92, c, 14)
    else:
        b += line(-22, -142, -34, -92, c, 14) + line(22, -142, 34, -92, c, 14)
    return g(x, y, s, b, flip)


def kisa(x, y, s, flip=False, c="#4a3b33", walk=False, arm="side"):
    """Ippolit Matveyevich: tall, thin, grey hair, moustache, pince-nez."""
    b = ""
    if walk:
        b += line(-6, -96, -30, -4, "#2e2622", 14) + line(8, -96, 26, -6, "#2e2622", 14)
    else:
        b += line(-8, -96, -13, -4, "#2e2622", 14) + line(8, -96, 13, -4, "#2e2622", 14)
    b += ellipse(-18, -2, 14, 6, INK) + ellipse(19, -2, 14, 6, INK)
    b += path("M-22,-92 C-26,-140 -24,-170 -9,-176 L11,-176 C26,-170 26,-140 22,-92 Z", c)
    b += path("M-6,-176 L0,-146 L7,-176 Z", "#efe6d2")
    b += circle(0, -195, 16, "#dcae8c")
    b += path("M-17,-196 C-18,-220 18,-220 17,-196 C10,-208 -10,-208 -17,-196 Z", "#cfc8bd")
    b += stroke("M-17,-186 q8,8 17,0 q9,8 18,0", "#cfc8bd", 5)
    b += circle(-6, -198, 5.5, "none", 'stroke="#d9a93c" stroke-width="2"') + circle(8, -198, 5.5, "none", 'stroke="#d9a93c" stroke-width="2"') + line(-1, -198, 3, -198, "#d9a93c", 2)
    if arm == "hold":
        b += line(16, -164, 46, -130, c, 11) + line(-14, -164, 30, -122, c, 11)
    else:
        b += line(-17, -164, -28, -108, c, 11) + line(17, -164, 28, -108, c, 11)
    return g(x, y, s, b, flip)


def person(x, y, s, c="#2b211d", head=None, skirt=False, hat=None, arm=None, flip=False):
    """A plain silhouette, feet at (x, y), height about 190*s."""
    b = ""
    if skirt:
        b += path("M-16,-110 L-38,-6 L38,-6 L16,-110 Z", c)
    else:
        b += line(-9, -80, -13, -4, c, 17) + line(9, -80, 13, -4, c, 17)
    b += path("M-24,-76 C-30,-126 -28,-144 -10,-148 L10,-148 C28,-144 30,-126 24,-76 Z", c)
    b += circle(0, -166, 17, head or c)
    if hat == "bowler":
        b += path("M-16,-176 q16,-24 32,0 l8,3 l-48,0 Z", INK)
    elif hat == "cap":
        b += path("M-17,-176 q17,-18 34,0 l8,4 l-42,0 Z", INK)
    elif hat == "bun":
        b += circle(0, -186, 9, INK)
    if arm == "up":
        b += line(18, -136, 42, -186, c, 12) + line(-18, -136, -30, -88, c, 12)
    elif arm == "out":
        b += line(18, -136, 56, -118, c, 12) + line(-18, -136, -30, -88, c, 12)
    else:
        b += line(-18, -136, -30, -88, c, 12) + line(18, -136, 30, -88, c, 12)
    return g(x, y, s, b, flip)


def gem(x, y, r, c="#dff3f4"):
    return (poly([(x - r, y), (x - r * .55, y - r * .55), (x + r * .55, y - r * .55), (x + r, y), (x, y + r)], c)
            + poly([(x - r, y), (x + r, y), (x, y + r)], "#8fc4cc") + poly([(x - r * .3, y - r * .55), (x + r * .3, y - r * .55), (x, y)], "#ffffff"))


def spark(x, y, r, c="#fff6d8"):
    return path(f"M{x},{y - r} Q{x},{y} {x + r},{y} Q{x},{y} {x},{y + r} Q{x},{y} {x - r},{y} Q{x},{y} {x},{y - r} Z", c)


def house(x, y, w, h, wall, roof, lit="#f2c76b", rows=2, cols=3, sign=None, fam="L"):
    s = rect(x, y - h, w, h, wall) + poly([(x - 14, y - h), (x + w / 2, y - h - w * .22), (x + w + 14, y - h)], roof)
    ww, hh = w / (cols * 2 + 1), h / (rows * 2 + 1.4)
    for i in range(cols):
        for j in range(rows):
            wx, wy = x + ww * (2 * i + 1), y - h + hh * (2 * j + .8)
            s += rect(wx, wy, ww, hh * 1.2, lit if (i + j) % 3 == 0 else "#3d3a44") + line(wx + ww / 2, wy, wx + ww / 2, wy + hh * 1.2, wall, 3)
    if sign:
        s += rect(x + w * .08, y - h * .36, w * .84, h * .13, "#1f2a3d") + text(x + w / 2, y - h * .265, sign, h * .085, "#f3e6c4", fam=fam)
    return s


def cobbles(y0, c="#6d5a4c"):
    s = ""
    for j in range(7):
        y = y0 + j * (H - y0) / 7
        for i in range(30):
            s += ellipse(i * 58 + (j % 2) * 29 + R.uniform(-6, 6), y + 14, 22, 8 + j, c, 'opacity=".5"')
    return s


def sky(i, *stops):
    return grad(i, *stops), rect(0, 0, W, H, f"url(#{i})")


LANGS = (("en", "L", ""), ("ru", "C", "_ru"))

# 1 - a district street of undertakers and barbers, Bezenchuk beside a coffin
for LG, FAM, SUF in LANGS:
    d, b = sky("s", (0, "#8fb5c4"), (.7, "#f0d9ad"), (1, "#e9c48e"))
    b += house(60, 690, 360, 330, "#b9674a", "#5d3a32", sign="NYMPH" if LG == "en" else "НИМФА", fam=FAM)
    b += house(470, 690, 300, 270, "#d8b36a", "#6c4a38", cols=2)
    b += house(820, 690, 420, 350, "#7f9a86", "#3f4f49", sign="PIERRE &amp; CONSTANTINE" if LG == "en" else "ПЬЕР И КОНСТАНТИН", cols=4, fam=FAM)
    b += house(1280, 690, 280, 300, "#c98a62", "#5d3a32", cols=2)
    b += rect(0, 690, W, 210, "#a98d6d") + cobbles(700)
    coffin = path("M0,-260 L62,-200 L46,0 L-46,0 L-62,-200 Z", "#7a4a2a") + stroke("M0,-240 L46,-196 L34,-18 L-34,-18 L-46,-196 Z", "#d9b36a", 6) + stroke("M0,-190 L0,-80 M-24,-160 L24,-160", "#d9b36a", 7)
    b += g(505, 790, .9, coffin, rot=-7) + person(610, 795, 1.55, "#33302f", head="#c98d68", hat="cap", arm="out")
    b += kisa(1275, 830, 1.5, walk=True, flip=True)
    for bx in (800, 850):
        b += ellipse(bx, 790, 20, 11, "#3a302a") + circle(bx + 20, 778, 8, "#3a302a")
    save("01_street" + SUF, b, fontface() + d)

# 2 - Ostap walks into Stargorod with an astrolabe
d, b = sky("s", (0, "#f4b26b"), (.6, "#f8dca0"), (1, "#f8e6bd"))
b += circle(1240, 330, 110, "#fdf0c2")
for x, w_, h_ in [(40, 180, 190), (250, 150, 150), (1270, 200, 210), (1430, 170, 160)]:
    b += house(x, 560, w_, h_, "#a5604a", "#5d3a32", cols=2)
b += rect(690, 260, 90, 300, "#e9e1d0") + path("M680,262 q55,-110 110,0 Z", "#3f6a6a") + line(735, 180, 735, 140, "#d9a93c", 7)
b += rect(820, 390, 180, 170, "#e9e1d0") + path("M820,392 q90,-90 180,0 Z", "#3f6a6a")
b += path("M0,560 L1600,540 L1600,900 L0,900 Z", "#c19a68") + path("M700,560 L900,560 L1240,900 L260,900 Z", "#d9bd8c")
ast = (line(0, -96, -48, 0, "#5a3a22", 9) + line(0, -96, 44, 0, "#5a3a22", 9) + line(0, -96, 2, 8, "#5a3a22", 9)
       + circle(0, -132, 44, "none", 'stroke="#c9972f" stroke-width="11"') + line(-44, -132, 44, -132, "#c9972f", 6) + line(-30, -160, 30, -104, "#8d6a1f", 6) + circle(0, -132, 8, "#c9972f"))
b += bender(640, 840, 2.0, walk=True, arm="out") + g(860, 810, 1.25, ast)
b += person(370, 820, 1.05, "#54433a", head="#c98d68", arm="up")
save("02_arrival", b, d)

# 3 - Ellipsis of the past: the drawing room suite of twelve chairs
d, b = sky("s", (0, "#5b2f3a"), (1, "#8a4a44"))
for x in range(60, 1600, 120):
    b += line(x, 0, x, 620, "#7a3f46", 26)
for x in (250, 800, 1350):
    b += rect(x - 120, 80, 240, 400, "#d9a93c") + rect(x - 105, 95, 210, 370, "#f4e2bd") + path(f"M{x - 105},95 q105,40 60,370 l-60,0 Z", "#a8413a") + path(f"M{x + 105},95 q-105,40 -60,370 l60,0 Z", "#a8413a")
b += rect(0, 620, W, 280, "#5a3a26")
for i in range(-6, 22):
    b += line(i * 110 + 200, 620, i * 190 - 280, 900, "#4a2e1d", 5)
for i in range(6):
    b += chair(200 + i * 240, 690, .92)
for i in range(6):
    b += chair(130 + i * 268, 870, 1.18, flip=i % 2 == 1)
save("03_suite", b, d)

# 4 - the secret meeting of the Sword and Ploughshare
d, b = sky("s", (0, "#14101a"), (1, "#2c1d22"))
d += '<radialGradient id="lamp"><stop offset="0" stop-color="#ffd987" stop-opacity=".9"/><stop offset=".45" stop-color="#e0903d" stop-opacity=".35"/><stop offset="1" stop-color="#e0903d" stop-opacity="0"/></radialGradient>'
b += ellipse(800, 420, 650, 470, "url(#lamp)")
b += line(800, 0, 800, 200, INK, 6) + path("M710,290 q90,-130 180,0 Z", "#3f6a4f") + ellipse(800, 292, 90, 14, "#ffe6a6")
for x, hat in [(360, "bowler"), (520, None), (1090, "cap"), (1270, None), (660, None), (950, "bowler")]:
    b += person(x, 790 - (60 if x in (660, 950) else 0), 1.7, "#231a19", head="#9a6a50", hat=hat)
b += bender(800, 660, 1.7, arm="up", c="#2a3550")
b += ellipse(800, 650, 520, 80, "#6b4128") + rect(280, 650, 1040, 60, "#4f2f1d") + rect(330, 710, 40, 160, "#3a2216") + rect(1230, 710, 40, 160, "#3a2216")
for x in (520, 700, 920, 1100):
    b += rect(x, 596, 26, 44, "#e8dcc0") + ellipse(x + 13, 640, 34, 8, "#d8c9a6")
b += kisa(1440, 860, 1.75, flip=True)
save("04_union", b, d)

# 5 - the museum of furniture and the chairs under the hammer
d, b = sky("s", (0, "#d8c6a0"), (1, "#c7ac7e"))
for x in (130, 560, 990, 1420):
    b += rect(x - 45, 40, 90, 640, "#e9ddc0") + rect(x - 60, 40, 120, 40, "#b89a66") + rect(x - 60, 650, 120, 36, "#b89a66")
b += rect(0, 686, W, 214, "#7d5a3c")
b += rect(660, 420, 280, 270, "#4f2f1d") + rect(640, 396, 320, 36, "#6b4128")
b += person(800, 404, 1.45, "#2b2a33", head="#c98d68", arm="up") + g(868, 148, 1.0, rect(-30, -18, 60, 34, "#8a5a2a") + line(0, 16, -14, 70, "#5a3a22", 9), rot=24)
for i, x in enumerate([200, 350, 500, 1100, 1250, 1400]):
    b += chair(x, 700 + (i % 2) * 34, .9, flip=x > 800)
for x in range(90, 1600, 135):
    b += person(x + R.uniform(-20, 20), 1000 + R.uniform(-20, 20), 1.5, "#3a2a25", head="#3a2a25", hat=R.choice(["cap", "bowler", None, "bun"]), arm="up" if x in (360, 1170) else None)
save("05_auction", b, d)

# 6 - a hostel room in Moscow: a chair, gutted
d, b = sky("s", (0, "#27405a"), (1, "#3d5873"))
b += rect(1110, 70, 380, 400, "#d9c9a8") + rect(1130, 90, 340, 360, "#101a33") + line(1300, 90, 1300, 450, "#d9c9a8", 14) + line(1130, 260, 1470, 260, "#d9c9a8", 14)
b += circle(1400, 170, 40, "#f6edc9")
for x in range(1140, 1470, 70):
    b += rect(x, 380 - R.uniform(0, 70), 52, 70 + 40, "#0a1122")
    b += rect(x + 14, 400, 10, 14, "#f2c76b")
b += rect(0, 660, W, 240, "#5c4433")
for i in range(0, 1700, 130):
    b += line(i, 660, i - 90, 900, "#4a3527", 5)
b += chair(760, 800, 2.0, ripped=True)
for _ in range(70):
    b += stroke(f"M{R.uniform(520, 1040):.0f},{R.uniform(790, 870):.0f} q{R.uniform(-30, 30):.0f},{R.uniform(-22, 8):.0f} {R.uniform(-50, 50):.0f},{R.uniform(-8, 8):.0f}", "#c9ad74", 4)
b += bender(440, 850, 2.0, arm="out") + kisa(1170, 850, 2.0, flip=True, arm="hold")
save("06_ripped", b, d)

# 7 - the Columbus Theatre: Marriage on the slack wire
for LG, FAM, SUF in LANGS:
    d, b = sky("s", (0, "#1b1426"), (1, "#2d2038"))
    b += poly([(420, 0), (520, 0), (760, 700), (240, 700)], "#f7e2a0", 'opacity=".14"') + poly([(1080, 0), (1180, 0), (1360, 700), (840, 700)], "#f7e2a0", 'opacity=".14"')
    b += rect(0, 690, W, 210, "#6b4128")
    b += line(180, 470, 1420, 440, "#d8d0c0", 5) + line(180, 470, 180, 700, "#8a8078", 14) + line(1420, 440, 1420, 700, "#8a8078", 14)
    b += person(760, 456, 1.35, "#c9486a", head="#dcae8c", skirt=True, hat="bun", arm="up")
    b += line(817, 205, 817, 120, "#2a1d16", 7) + path("M597,165 C640,10 994,10 1037,165 q-55,-30 -110,0 q-55,-30 -110,0 q-55,-30 -110,0 q-55,-30 -110,0 Z", "#e3b04b")
    b += text(817, 112, "I WANT PODKOLYOSIN" if LG == "en" else "Я ХОЧУ ПОДКОЛЕСИНА", 29, INK, fam=FAM)
    b += person(380, 720, 1.5, "#2f6a62", head="#dcae8c", arm="up") + person(1190, 720, 1.5, "#b9672f", head="#dcae8c", arm="out", flip=True)
    b += chair(620, 760, .95) + chair(980, 760, .95, flip=True)
    for x in (0, 1430):
        b += rect(x, 0, 170, 720, "#8e2732")
        for k in range(3):
            b += line(x + 40 + k * 45, 0, x + 40 + k * 45, 720, "#6f1b27", 14)
    for x in range(60, 1600, 110):
        b += circle(x, 885 + R.uniform(-8, 8), 46, "#120d14")
    save("07_theatre" + SUF, b, fontface() + d)

# 8 - the lottery steamer on the Volga at night
for LG, FAM, SUF in LANGS:
    d, b = sky("s", (0, "#101a3a"), (.62, "#3b4a78"), (1, "#7a5a6a"))
    b += "".join(circle(R.uniform(0, W), R.uniform(0, 330), R.uniform(.8, 2.4), "#f4ead0") for _ in range(110)) + circle(1330, 150, 62, "#f6edc9")
    b += path("M0,520 Q220,380 470,470 Q700,350 940,460 Q1250,340 1600,470 L1600,620 L0,620 Z", "#1b2440")
    b += rect(0, 600, W, 300, "#182c4c")
    b += path("M300,620 L1260,620 L1190,705 L390,705 Z", "#20161a") + rect(390, 540, 780, 80, "#e9e1d0") + rect(470, 470, 600, 70, "#d9cfba")
    for x in range(410, 1150, 62):
        b += rect(x, 556, 34, 46, "#f2c76b")
    for x in range(495, 1050, 62):
        b += rect(x, 486, 30, 38, "#f2c76b")
    b += rect(640, 350, 74, 120, "#a8413a") + rect(640, 350, 74, 26, INK) + rect(830, 370, 66, 100, "#a8413a") + rect(830, 370, 66, 22, INK)
    for k in range(14):
        b += circle(700 + k * 46 + R.uniform(-10, 10), 320 - k * 9, 24 + k * 4, "#8b8a9a", f'opacity="{max(.08, .55 - k * .035):.2f}"')
    b += circle(520, 640, 74, "#2a1f22", 'stroke="#a8413a" stroke-width="10"') + "".join(line(520, 640, 520 + 68 * math.cos(a), 640 + 68 * math.sin(a), "#a8413a", 7) for a in [i * math.pi / 6 for i in range(12)])
    b += rect(560, 552, 430, 52, "#a8413a") + text(775, 589, "ALL TO THE DRAWING!" if LG == "en" else "ВСЕ — НА ТИРАЖ!", 33, "#f7ecd0", fam=FAM)
    for i in range(90):
        y = R.uniform(715, 890)
        x = R.uniform(0, W)
        b += line(x, y, x + R.uniform(20, 80), y, "#f2c76b" if 380 < x < 1180 else "#6e86b0", 4, f'opacity="{R.uniform(.25, .7):.2f}"')
    save("08_steamer" + SUF, b, fontface() + d)

# 9 - Vasyuki dreams of New Moscow: the chess display
d, b = sky("s", (0, "#6fa7c7"), (1, "#f3dcae"))
for x, h_ in [(1050, 420), (1140, 520), (1250, 370), (1360, 470), (1470, 330)]:
    b += rect(x, 600 - h_, 74, h_, "#b9d3da", 'opacity=".75"') + "".join(line(x + 8, y, x + 66, y, "#7fa7b8", 4) for y in range(620 - h_, 590, 34))
b += ellipse(330, 180, 190, 56, "#e8812f") + rect(290, 232, 80, 34, "#5a3a22") + line(280, 225, 295, 236, INK, 4) + line(380, 225, 365, 236, INK, 4)
b += rect(0, 590, W, 310, "#8a6a4a")
for j in range(5):
    y0, y1 = 590 + j * 62, 590 + (j + 1) * 62
    for i in range(-2, 18):
        if (i + j) % 2 == 0:
            b += poly([(i * 110 - j * 26, y0), ((i + 1) * 110 - j * 26, y0), ((i + 1) * 110 - (j + 1) * 26, y1), (i * 110 - (j + 1) * 26, y1)], "#d9c090")


def knight(x, y, s, c):
    return g(x, y, s, path("M-40,0 L40,0 L32,-18 L-32,-18 Z M-26,-18 C-22,-58 -2,-62 -8,-82 L-38,-68 L-50,-86 L-12,-122 L-8,-142 L8,-126 C40,-118 46,-70 28,-18 Z", c))


b += knight(190, 760, 1.6, "#2a2023") + knight(1420, 800, 1.7, "#f0e6d0")
b += bender(800, 850, 2.1, arm="up") + person(470, 860, 1.5, "#4f5a3a", head="#c98d68", arm="out")
b += line(455, 608, 463, 608, INK, 6) + rect(1000, 700, 300, 26, "#5a3a22") + rect(1030, 726, 20, 140, "#4a2e1d") + rect(1250, 726, 20, 140, "#4a2e1d")
b += rect(1070, 682, 150, 18, "#e9dcc0") + knight(1110, 682, .42, "#2a2023") + knight(1180, 682, .42, "#f7f0dc")
save("09_chess", b, d)

# 10 - the Daryal Gorge: Father Fyodor on the cliff
d, b = sky("s", (0, "#7fb0d0"), (1, "#e6d9c4"))
b += poly([(380, 620), (700, 130), (860, 330), (1000, 170), (1300, 620)], "#8b93ab") + poly([(628, 240), (700, 130), (768, 215), (720, 205), (695, 250), (668, 215)], "#f4f4f6") + poly([(940, 248), (1000, 170), (1064, 268), (1010, 236)], "#f4f4f6")
b += poly([(0, 0), (330, 0), (420, 190), (360, 330), (500, 560), (470, 700), (620, 900), (0, 900)], "#4d4046")
b += poly([(1600, 0), (1290, 0), (1230, 160), (1060, 270), (1070, 320), (1210, 330), (1140, 520), (1170, 700), (1040, 900), (1600, 900)], "#5c4a4a")
b += rect(1030, 268, 210, 22, "#3e3238")
b += path("M620,900 Q720,760 640,700 Q900,640 820,590 L900,590 Q1060,680 820,740 Q960,800 1040,900 Z", "#4c93a8")
for i in range(40):
    y = R.uniform(610, 890)
    x = 820 + R.uniform(-120, 160)
    b += stroke(f"M{x:.0f},{y:.0f} q14,-9 30,0", "#e9f4f5", 4)
b += person(1130, 268, .95, "#22202a", head="#c98d68", arm="up") + path("M1108,110 q22,-18 44,0 l-6,34 q-16,14 -32,0 Z", "#2a211c", 'opacity=".9"')
for ex, ey, s in [(820, 230, 1.0), (950, 90, .7), (640, 90, .55)]:
    b += g(ex, ey, s, path("M-90,-6 Q-40,-44 0,0 Q40,-44 90,-6 Q40,-20 4,16 L-4,16 Q-40,-20 -90,-6 Z", "#3a2a22"))
b += bender(330, 800, 1.45, arm="up") + kisa(440, 850, 1.45)
save("10_gorge", b, d)

# 11 - the Crimean earthquake
d, b = sky("s", (0, "#2a1f3d"), (.6, "#8e4a4a"), (1, "#d98a4a"))
b += circle(1360, 230, 74, "#b8452f")
for x, w_, h_, rot in [(40, 320, 420, -5), (420, 260, 320, 4), (1000, 280, 380, -3), (1320, 260, 300, 7)]:
    b += f'<g transform="rotate({rot} {x + w_ / 2} 690)">' + house(x, 690, w_, h_, "#4a3a48", "#2b2030") + "</g>"
    b += stroke(f"M{x + w_ * .5},{690 - h_} l-18,70 l26,46 l-22,60 l14,70", "#14101a", 7)
b += rect(0, 690, W, 210, "#5a463c") + path("M620,900 L720,790 L690,760 L800,690 L860,690 L780,765 L830,790 L760,900 Z", "#160f12")
for _ in range(60):
    x, y, s = R.uniform(0, W), R.uniform(120, 880), R.uniform(10, 34)
    b += g(x, y, 1, rect(-s / 2, -s / 3, s, s * .6, R.choice(["#a5503a", "#7a3a30", "#c4754a"])), rot=R.uniform(-60, 60))
b += chair(560, 640, 1.15, rot=-24) + kisa(330, 840, 1.6, walk=True) + bender(1120, 850, 1.7, walk=True, arm="up", flip=True)
for x in (240, 700, 930, 1450):
    b += ellipse(x, 700, 150, 56, "#c8a48a", 'opacity=".35"')
save("11_quake", b, d)

# 12 - the railwaymen's new club on an autumn morning: where the treasure went
for LG, FAM, SUF in LANGS:
    d, b = sky("s", (0, "#9fb4c8"), (.7, "#f3d3a8"), (1, "#f6e2bb"))
    b += rect(330, 200, 940, 500, "#c9bba6") + rect(300, 170, 1000, 40, "#6b5a52") + rect(620, 90, 360, 90, "#c9bba6") + rect(600, 74, 400, 24, "#6b5a52")
    b += text(800, 156, "RAILWAYMEN’S CLUB" if LG == "en" else "КЛУБ ЖЕЛЕЗНОДОРОЖНИКОВ", 33 if LG == "en" else 22, "#8e2732", fam=FAM)
    for x in range(365, 1220, 122):
        for y in (240, 400):
            b += rect(x, y, 92, 130, "#f2c76b") + line(x + 46, y, x + 46, y + 130, "#6b5a52", 6) + line(x, y + 48, x + 92, y + 48, "#6b5a52", 6)
    b += rect(720, 550, 160, 150, "#5a3a2a") + line(800, 550, 800, 700, "#c9972f", 6)
    for x in range(365, 1220, 122):
        if not 640 < x < 880:
            b += rect(x, 560, 92, 110, "#f2c76b") + line(x + 46, 560, x + 46, 670, "#6b5a52", 6)
    b += rect(0, 700, W, 200, "#8d8077") + cobbles(705, "#6a5f58")


    def tree(x, y, s):
        out = line(x, y, x, y - 190 * s, "#4a3226", 20 * s) + line(x, y - 110 * s, x - 60 * s, y - 190 * s, "#4a3226", 9 * s) + line(x, y - 130 * s, x + 56 * s, y - 210 * s, "#4a3226", 9 * s)
        for _ in range(60):
            out += circle(x + R.gauss(0, 46 * s), y - 225 * s + R.gauss(0, 30 * s), R.uniform(10, 22) * s, R.choice(["#d9822b", "#c4571f", "#e3b04b"]))
        return out


    b += tree(160, 760, 1.5) + tree(1450, 750, 1.4)
    for _ in range(70):
        b += ellipse(R.uniform(0, W), R.uniform(720, 890), 11, 5, R.choice(["#d9822b", "#c4571f", "#e3b04b"]))
    b += kisa(560, 860, 1.75)
    for x, y in [(400, 250), (1180, 420), (800, 390), (610, 260), (1000, 610)]:
        b += spark(x, y, 24)
    save("12_club" + SUF, b, fontface() + d)


def cover(name, author, title_lines, sub, fam):
    r = random.Random(3)
    c = 1500
    d = fontface() + grad("bg", (0, "#122f36"), (.55, "#1f5159"), (1, "#3a1a19")) + '<radialGradient id="halo"><stop offset="0" stop-color="#ffe09a" stop-opacity=".95"/><stop offset=".5" stop-color="#e59a45" stop-opacity=".45"/><stop offset="1" stop-color="#e59a45" stop-opacity="0"/></radialGradient>'
    b = rect(0, 0, 3000, 3000, "url(#bg)")
    for i in range(36):
        a0, a1 = i * math.pi / 18, i * math.pi / 18 + math.pi / 40
        b += poly([(c, 1900), (c + 1500 * math.cos(a0), 1900 + 1500 * math.sin(a0)), (c + 1500 * math.cos(a1), 1900 + 1500 * math.sin(a1))], "#f2c76b", 'opacity=".09"')
    b += circle(c, 1900, 900, "url(#halo)")
    b += rect(0, 2460, 3000, 540, "#3a1a19") + rect(0, 2460, 3000, 26, "#c99a4a")
    b += ellipse(c, 2470, 520, 46, "#1b0c0c", 'opacity=".55"')
    b += chair(c, 2470, 4.5, wood="#4a1f12", ripped=True)
    for _ in range(34):
        x, y = c + r.gauss(0, 420), r.uniform(2150, 2640)
        if abs(x - c) < 330 and y < 2440:
            continue
        b += gem(x, y, r.uniform(22, 52))
    for x, y, s in [(760, 1620, 70), (2230, 1500, 90), (2110, 2130, 55), (900, 2200, 50), (1860, 1330, 40)]:
        b += spark(x, y, s)
    b += text(c, 330, author, 112 if fam == "L" else 118, "#e8bf6a", 'font-weight="700" letter-spacing="14"', fam)
    for i, (t, size) in enumerate(title_lines):
        b += text(c, 640 + i * 310, t, size, "#f7ecd0", 'font-weight="700" letter-spacing="8"', fam)
    b += text(c, 2830, sub, 96, "#d9bd86", 'font-weight="700" letter-spacing="22"', fam)
    save(name, b, d, 3000, 3000)


cover("cover", "ILYA ILF · YEVGENY PETROV", [("THE TWELVE", 285), ("CHAIRS", 330)], "A NOVEL", "L")
cover("cover_ru", "ИЛЬЯ ИЛЬФ · ЕВГЕНИЙ ПЕТРОВ", [("ДВЕНАДЦАТЬ", 285), ("СТУЛЬЕВ", 330)], "РОМАН", "C")
print("ok")
