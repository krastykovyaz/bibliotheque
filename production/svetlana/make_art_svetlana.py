#!/usr/bin/env python3
"""Illustrations and covers for "Svetlana" as SVG: a winter night in blue and candle gold.  Writes art/*.svg (render.py draws the PNGs)."""
import os, random
OUT = "art"; os.makedirs(OUT, exist_ok=True)
INK, SNOW, SKIN, GOLD, WOOD = "#1b1a2e", "#eef2fb", "#f3cdac", "#f4bd55", "#5a3b2e"


def svg(body, top="#0c1433", bot="#3d5284", w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>'
            f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
            f'<radialGradient id="glow"><stop offset="0" stop-color="#ffd98a" stop-opacity=".8"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#bg)"/>{body}</svg>')


def rect(x, y, w, h, c, rx=0, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x, y, r, c, extra=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d, c="none", extra=""): return f'<path d="{d}" fill="{c}" {extra}/>'
def line(d, c, w): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def snowfall(seed, n=260, w=1600, h=900):
    r = random.Random(seed)
    return "".join(circ(r.randint(0, w), r.randint(0, h), round(r.uniform(1.5, 4.5) * w / 1600, 1), "#fff", f'opacity="{r.uniform(.35, .9):.2f}"') for _ in range(n))


def moon(x, y, r, ring=True):
    s = circ(x, y, r * 3, "url(#glow)", 'opacity=".5"')
    if ring: s += circ(x, y, r * 2.2, "none", 'stroke="#dfe6ff" stroke-width="5" opacity=".3"')
    return s + circ(x, y, r, "#f6f1d8")


def drifts(y, w=1600, h=900):
    return (path(f"M0 {y} Q{w*.2} {y-h*.09} {w*.45} {y} T{w} {y-h*.04} V{h} H0 Z", "#aebbe0")
            + path(f"M0 {y+h*.1} Q{w*.3} {y+h*.02} {w*.6} {y+h*.11} T{w} {y+h*.07} V{h} H0 Z", "#dfe6f7"))


def fir(x, y, h, c="#15284a"):
    s = rect(x - h * .03, y - h * .1, h * .06, h * .1, "#2a1f22")
    for k in range(4):
        top = y - h + k * h * .2; hw = h * (.12 + .06 * k)
        s += path(f"M{x} {top} L{x+hw} {top+h*.34} H{x-hw} Z", c)
    return s


def candle(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + circ(0, -130, 150, "url(#glow)")
            + rect(-22, -4, 44, 14, "#b98a3c", 6) + rect(-9, -92, 18, 90, "#f1e4c4", 4)
            + path("M0 -146 C18 -122 14 -100 0 -96 C-14 -100 -18 -122 0 -146 Z", "#ffcf5c") + circ(0, -110, 6, "#fff3c0") + "</g>")


def face(x, y, r, closed=False, smile=True):
    s = circ(x, y, r, SKIN)
    for dx in (-.36, .36):
        ex, ey = x + dx * r, y - r * .05
        s += line(f"M{ex-r*.14} {ey} Q{ex} {ey+r*.14} {ex+r*.14} {ey}", INK, r * .08) if closed else circ(ex, ey, r * .09, INK)
    s += line(f"M{x-r*.2} {y+r*.45} Q{x} {y+r*(.62 if smile else .34)} {x+r*.2} {y+r*.45}", "#a4483f", r * .08)
    return s


def girl(x, y, s=1.0, dress="#b23b4e", hair="#6b3f24", closed=False, smile=True, arm=None, crown=True):
    """A girl in a sarafan, feet (or seat) at (x, y), about 420 units tall."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += path("M-72 -240 Q0 -285 72 -240 L135 0 Q0 26 -135 0 Z", dress) + line("M0 -250 V4", GOLD, 10)
    g += path("M-135 0 Q0 26 135 0 L130 -26 Q0 0 -130 -26 Z", GOLD)
    g += path("M-50 -262 Q0 -285 50 -262 L38 -210 Q0 -196 -38 -210 Z", "#f7f2ea")
    g += line("M-62 -232 Q-112 -170 -70 -120", "#f7f2ea", 36) + line(arm or "M62 -232 Q112 -170 70 -120", "#f7f2ea", 36)
    g += circ(-70, -118, 17, SKIN) + ("" if arm else circ(70, -118, 17, SKIN))
    g += path("M-66 -340 Q-70 -418 0 -418 Q70 -418 66 -340 L60 -285 H-60 Z", hair)
    g += line("M50 -300 Q92 -240 66 -170", hair, 28) + circ(66, -168, 14, "#d8404e")
    g += face(0, -332, 54, closed, smile)
    g += path("M-56 -344 Q-40 -396 0 -382 Q40 -396 56 -344 Q30 -372 0 -366 Q-30 -372 -56 -344 Z", hair)
    if crown: g += path("M-62 -374 Q0 -442 62 -374 Q0 -398 -62 -374 Z", GOLD)
    return g + "</g>"


def man(x, y, s=1.0, coat="#26456e", closed=False):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += rect(-44, -90, 34, 92, "#201b28", 14) + rect(10, -90, 34, 92, "#201b28", 14)
    g += path("M-72 -270 Q0 -305 72 -270 L98 -70 Q0 -48 -98 -70 Z", coat) + line("M0 -282 V-62", GOLD, 9)
    g += line("M-64 -262 Q-112 -200 -96 -130", coat, 36) + line("M64 -262 Q112 -200 96 -130", coat, 36) + circ(-96, -124, 17, SKIN) + circ(96, -124, 17, SKIN)
    g += face(0, -340, 54, closed) + path("M-62 -360 Q-60 -440 0 -434 Q60 -440 62 -360 Q0 -392 -62 -360 Z", "#4a2f22")
    return g + "</g>"


def window(x, y, w, h, sky="#1a2a55", extra=""):
    s = rect(x - 18, y - 18, w + 36, h + 36, "#8a5c3c", 10) + rect(x, y, w, h, sky) + extra
    return s + line(f"M{x+w/2} {y} V{y+h} M{x} {y+h*.42} H{x+w}", "#8a5c3c", 16) + rect(x - 34, y + h + 14, w + 68, 24, "#a97449", 6)


def room(c="#3a2630", floor="#231820"):
    s = rect(0, 0, 1600, 900, c) + "".join(line(f"M0 {y} H1600", "#2c1c24", 5) for y in range(70, 700, 90))
    return s + rect(0, 700, 1600, 200, floor)


def izba(x, y, s=1.0, lit=True):
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-150, -180, 300, 180, "#3b2a2a")
    g += "".join(line(f"M-150 {v} H150", "#2a1d20", 7) for v in range(-150, 0, 34))
    g += path("M-190 -170 L0 -310 L190 -170 Z", "#2a1d20") + path("M-204 -166 Q-100 -250 0 -326 Q100 -250 204 -166 L170 -174 L0 -292 L-170 -174 Z", SNOW)
    g += (circ(-55, -90, 120, "url(#glow)") if lit else "") + rect(-85, -122, 60, 62, GOLD if lit else "#111", 4) + line("M-55 -122 V-60 M-85 -92 H-25", WOOD, 6)
    g += rect(36, -130, 72, 130, "#22171a", 4)
    return g + "</g>"


def church(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-190, -230, 380, 230, "#c9cfe2") + rect(-70, -400, 140, 180, "#dbe0ee")
    g += path("M-200 -228 L0 -300 L200 -228 Z", "#34406a")
    g += path("M-78 -398 C-96 -470 -20 -480 0 -540 C20 -480 96 -470 78 -398 Z", "#31589a") + line("M0 -540 V-610 M-24 -586 H24", GOLD, 9)
    g += circ(0, -70, 230, "url(#glow)") + path("M-62 0 V-100 Q0 -180 62 -100 V0 Z", GOLD)
    for wx in (-140, 140):
        g += path(f"M{wx-24} -90 V-145 Q{wx} -185 {wx+24} -145 V-90 Z", GOLD)
    return g + "</g>"


def horse(x, y, s=1.0, c="#4a3040"):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += line("M-70 -90 L-130 -30 L-168 -34 M-40 -80 L-52 -10 L-92 6 M80 -90 L140 -44 L122 0 M60 -80 L84 -16 L130 -2", c, 22)
    g += f'<ellipse cx="10" cy="-112" rx="108" ry="58" fill="{c}"/>'
    g += path("M-62 -140 Q-100 -230 -160 -232 L-206 -190 Q-196 -168 -170 -178 L-132 -190 Q-100 -150 -76 -92 Z", c)
    g += path("M-152 -228 L-148 -264 L-126 -228 Z", c) + circ(-168, -210, 6, "#ffd98a")
    g += line("M-140 -230 Q-90 -230 -30 -166 M-130 -212 Q-90 -200 -52 -150", INK, 14) + line("M112 -130 Q190 -160 214 -96 M110 -122 Q170 -110 200 -60", INK, 16)
    g += line("M-186 -188 Q-60 -90 90 -110", GOLD, 6) + circ(-112, -138, 11, GOLD)
    return g + "</g>"


def sledge(x, y, s=1.0, riders=True):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if riders:
        g += man(-10, -20, .5) + girl(100, -20, .5, smile=False)
    g += path("M-90 -110 Q-60 -40 60 -44 H170 Q200 -90 190 -130 L220 -128 Q226 -30 150 -12 H-50 Q-100 -40 -90 -110 Z", "#8e2f3c")
    g += line("M-60 -12 L-80 16 M140 -12 L160 16 M-180 -16 Q-150 24 -90 18 H200 Q236 14 240 -12", "#c99a55", 12)
    return g + "</g>"


def dove(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">' + circ(0, 0, 170, "url(#glow)", 'opacity=".7"')
    g += path("M-20 -12 Q-60 -130 -150 -120 Q-100 -70 -110 -40 Q-70 -50 -40 6 Z", "#fff") + path("M10 -16 Q30 -140 130 -150 Q90 -90 112 -56 Q66 -54 40 4 Z", "#e4ebfb")
    g += path("M-70 14 Q-10 -30 56 -12 Q70 -48 100 -30 L122 -20 L98 -12 Q96 30 36 38 Q-20 44 -62 32 L-116 50 L-96 22 Z", "#fff")
    return g + circ(86, -24, 5, INK) + "</g>"


def a1():
    b = window(1120, 130, 300, 330, extra=moon(1350, 210, 34, False) + snowfall(3, 1) )
    b = room() + b + snowfall(11, 0)
    b += rect(330, 560, 780, 36, "#a97449", 8) + rect(380, 596, 40, 190, WOOD) + rect(1020, 596, 40, 190, WOOD)
    b += girl(430, 780, 1.05, "#3f6d52", "#2e1c14", arm="M62 -232 Q120 -210 150 -200") + girl(1010, 780, 1.05, "#35549a", "#c58a3c", arm="M62 -232 Q92 -180 50 -150")
    b += girl(720, 660, .9, closed=True, smile=False)
    b += path("M620 500 H820 Q800 566 720 566 Q640 566 620 500 Z", "#c9ced8") + f'<ellipse cx="720" cy="500" rx="100" ry="20" fill="#7fb0d8"/>' + circ(700, 500, 13, "none", f'stroke="{GOLD}" stroke-width="6"')
    b += candle(900, 560, 1.1) + candle(520, 560, .9)
    b += f'<g transform="translate(250 790)">' + f'<ellipse cx="0" cy="-60" rx="70" ry="52" fill="#d9a05a"/>' + circ(58, -116, 32, "#d9a05a") + path("M44 -148 q10 -26 22 -4 q14 -18 16 8 Z", "#c8393c") + path("M86 -118 l30 8 l-30 12 Z", GOLD) + circ(66, -122, 5, INK) + line("M-14 -10 V8 M22 -10 V8", GOLD, 8) + "</g>"
    b += "".join(circ(150 + k * 34, 796 + (k % 2) * 16, 7, GOLD) for k in range(7))
    return svg(b)


def a2():
    b = room("#241a2e", "#17111d")
    b += rect(540, 90, 520, 560, "#b98a3c", 250) + rect(575, 125, 450, 490, "#26365e", 215)
    b += f'<g opacity=".55">{man(890, 610, .95)}</g>'
    b += girl(700, 640, 1.05, "#6d4a8a", smile=False)
    b += rect(260, 640, 1080, 40, "#e9e4da", 8) + path("M290 680 H1310 L1340 830 H260 Z", "#d9d3c8")
    b += candle(420, 640, 1.5) + candle(1180, 640, 1.5)
    for px in (640, 960):
        b += f'<ellipse cx="{px}" cy="665" rx="90" ry="16" fill="#fff" stroke="#b9b0a0" stroke-width="5"/>'
    return svg(b)


def a3():
    b = moon(1300, 170, 60) + "".join(fir(x, y, h) for x, y, h in ((90, 640, 260), (200, 660, 180), (1500, 650, 240), (640, 610, 110)))
    b += drifts(640) + line("M40 820 Q420 770 700 790", "#8fa0cc", 8)
    b += horse(470, 760, 1.35, "#2e2234") + horse(610, 800, 1.45) + sledge(1010, 810, 1.45)
    b += line("M520 560 Q800 640 940 650", GOLD, 6) + "".join(circ(x, y, r, "#fff", 'opacity=".75"') for x, y, r in ((1350, 800, 40), (1400, 760, 28), (1440, 820, 50), (1310, 830, 30)))
    return svg(b + snowfall(5, 320))


def a4():
    b = moon(260, 150, 45) + "".join(fir(x, 660, h) for x, h in ((120, 220), (1480, 300), (1360, 200), (400, 130)))
    b += drifts(660) + church(1060, 700, 1.0) + horse(330, 800, .8) + horse(420, 830, .85, "#2e2234") + sledge(650, 835, .85)
    for x, y in ((800, 150), (900, 210), (1260, 120)):
        b += line(f"M{x-40} {y} Q{x-10} {y-30} {x} {y} Q{x+10} {y-30} {x+40} {y}", INK, 9)
    return svg(b + snowfall(7, 420), "#111534", "#465582")


def a5():
    b = room("#271c22", "#171013") + window(1180, 140, 250, 270, extra=snowfall(2, 0))
    b += rect(610, 110, 180, 220, "#b98a3c", 10) + rect(628, 128, 144, 184, "#7a2f2a", 6) + circ(700, 195, 62, "none", f'stroke="{GOLD}" stroke-width="8"') + face(700, 195, 36, False, False) + path("M640 312 Q700 228 760 312 Z", "#35549a")
    b += candle(860, 340, .9) + rect(810, 345, 100, 16, WOOD)
    b += rect(300, 640, 60, 130, WOOD) + rect(900, 640, 60, 130, WOOD) + path("M220 540 L400 500 H880 L1040 560 L990 650 H270 Z", "#e8e8f0") + line("M270 650 L400 590 H900 L990 650", "#b9bccb", 6) + line("M610 520 V580 M580 540 H640", GOLD, 10)
    b += girl(1340, 800, .95, dress="#8a3550", smile=False, arm="M62 -232 Q20 -190 -10 -190", crown=False) + line("M1330 560 V640 M1302 590 H1358", GOLD, 10)
    b += dove(1070, 420, .75)
    return svg(b)


def a6():
    b = rect(0, 0, 1600, 900, "#191c36") + moon(1330, 170, 55, False)
    b += girl(800, 960, 1.9, "#44507e", closed=True, smile=False) + dove(830, 520, 1.25) + candle(260, 800, 1.6)
    return svg(b + snowfall(9, 60), "#191c36", "#33406a")


def a7():
    out = moon(2000, 0, 1, False)
    scene = (rect(700, 140, 640, 440, "#f6c7b4") + circ(1180, 470, 70, "#ffe39a") + path("M700 470 Q900 420 1060 480 T1340 460 V580 H700 Z", "#eef2fb")
             + path("M960 580 Q1010 520 1000 475 L1030 475 Q1090 530 1150 580 Z", "#c5cfe8") + horse(1010, 545, .38) + sledge(1140, 555, .38, False) + man(1150, 535, .2))
    b = room("#6d4a45", "#4a302c") + window(700, 140, 640, 440, "#f6c7b4", scene)
    b += rect(280, 130, 150, 270, "#b98a3c", 70) + rect(298, 148, 114, 234, "#cfe0f4", 55)
    b += girl(450, 790, 1.25, "#b23b4e", smile=True, arm="M62 -232 Q130 -240 170 -290")
    b += candle(140, 700, 1.0) + rect(60, 705, 200, 30, "#a97449", 6) + rect(90, 735, 24, 100, WOOD) + rect(210, 735, 24, 100, WOOD)
    return svg(b)


def a8():
    b = circ(1330, 190, 90, "#ffe39a") + "".join(fir(x, 640, h, "#2f5a5c") for x, h in ((100, 250), (230, 170), (1480, 260)))
    b += drifts(660) + church(1190, 690, .8)
    b += man(590, 800, 1.2) + girl(780, 800, 1.15, "#f4f0ea", arm="M-20 -200") if False else man(590, 800, 1.2) + girl(780, 800, 1.15, "#c23f55")
    for x, c in ((270, "#3f6d52"), (400, "#35549a"), (990, "#8a5aa0")):
        b += girl(x, 810, .75, c, crown=False)
    b += line("M250 520 Q260 470 290 500 M970 480 Q1000 440 1020 480", GOLD, 10)
    return svg(b + snowfall(13, 120), "#6f9bd8", "#f4d9d0")


def cover(ru=False):
    W = 3000
    b = snowfall(21, 500, W, W) + moon(2380, 1300, 150) + "".join(fir(x, 2500, h) for x, h in ((180, 900), (480, 620), (2820, 960), (2520, 640)))
    b += drifts(2450, W, W) + f'<g transform="translate(560 2420)">{church(0, 0, .9)}</g>'
    b += rect(1010, 1330, 980, 1180, "#b98a3c", 490) + rect(1065, 1385, 870, 1080, "#2a3c6a", 435)
    b += girl(1500, 2480, 2.3, smile=False) + candle(760, 2660, 3.0) + candle(2240, 2660, 3.0) + dove(2100, 1500, 1.5)
    T = ("ВАСИЛИЙ ЖУКОВСКИЙ", "Светлана", "БАЛЛАДА") if ru else ("VASILY ZHUKOVSKY", "Svetlana", "A BALLAD")
    b += (f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="112" letter-spacing="24" fill="#f4d9a0">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="460" fill="#fdf6e4">{T[1]}</text>'
          f'<rect x="1220" y="910" width="560" height="10" rx="5" fill="{GOLD}"/>'
          f'<text x="1500" y="1080" text-anchor="middle" font-family="Georgia, serif" font-size="96" letter-spacing="30" fill="#f4d9a0">{T[2]}</text>')
    return svg(b, "#0b1230", "#3a4f86", W, W)


FILES = {"1_fortune": a1, "2_mirror": a2, "3_sledge": a3, "4_church": a4, "5_hut": a5, "6_dove": a6, "7_morning": a7, "8_wedding": a8,
         "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
