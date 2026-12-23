#!/usr/bin/env python3
"""Draws the illustrations and the covers for "After the Ball" as SVG: warm candle gold and rose for the ball, cold grey-blue for
the morning. Flat silhouettes of our own; the punishment is shown only from afar, without the wounds."""
import math, os, random

CREAM, GOLD, ROSE, INK = "#f4e8c8", "#c99a4a", "#c76f7a", "#1d2340"


def svg(body, w=1600, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'


def rect(x, y, w, h, c, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def ell(x, y, rx, ry, c, extra=""):
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{c}" {extra}/>'


def path(d, c="none", stroke=None, w=0, extra=""):
    s = f' stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{c}"{s} {extra}/>'


def g(body, x, y, s=1, flip=False, extra=""):
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" {extra}>{body}</g>'


def vgrad(i, a, b, w=1600, h=900):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>' + rect(0, 0, w, h, f"url(#{i})")


def glow(i, x, y, r, c, o):
    return (f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            + ell(x, y, r, r, f"url(#{i})"))


# figures stand with their feet at (0, 0), about 340 tall
def lady(dress="#f7efe4", sash=ROSE, hair="#5a3626"):
    b = path("M-20 -215 C-40 -150 -95 -70 -110 -10 C-50 12 60 12 112 -8 C88 -80 42 -150 20 -215 Z", dress)
    b += path("M-20 -215 L-24 -282 C-10 -296 10 -296 24 -282 L20 -215 Z", dress) + rect(-23, -224, 46, 15, sash) + path("M14 -212 C34 -180 30 -140 48 -110", "none", sash, 9)
    b += ell(0, -318, 22, 26, "#e8bfa0") + path("M-24 -320 C-28 -356 24 -360 26 -322 C14 -338 -8 -340 -24 -320 Z", hair) + ell(20, -338, 15, 15, hair)
    b += path("M-22 -276 C-50 -250 -62 -225 -74 -205", "none", "#e8bfa0", 11) + path("M-62 -222 L-76 -203", "none", "#ffffff", 13)
    b += path("M22 -276 C52 -262 72 -268 92 -292", "none", "#e8bfa0", 11) + ell(94, -294, 9, 9, "#ffffff")
    return b


def man(coat="#22304f", officer=False, hair="#3a2a1e", arm=True):
    b = path("M-22 -150 L-30 -8 L-10 -8 L0 -130 L14 -8 L36 -8 L24 -150 Z", "#171a2a") + path("M-36 -4 h30 v-14 h-22 Z M10 -4 h34 v-10 l-14 -6 h-18 Z", "#0e0e14")
    b += path("M-34 -265 C-10 -285 16 -285 36 -265 L26 -148 L-24 -148 Z", coat)
    if officer:
        b += rect(-46, -272, 30, 13, "#d8dde6", 'rx="5"') + rect(18, -272, 30, 13, "#d8dde6", 'rx="5"')
        b += "".join(ell(0, y, 4, 4, GOLD) for y in (-245, -215, -185)) + rect(-24, -160, 50, 11, "#b89a58")
    else:
        b += "".join(ell(3, y, 3.5, 3.5, GOLD) for y in (-240, -212, -184)) + path("M-12 -272 L0 -248 L12 -272 Z", CREAM)
    b += ell(0, -312, 24, 28, "#d9a688") + path("M-26 -318 C-24 -350 26 -352 26 -316 C10 -334 -10 -332 -26 -318 Z", "#cfd2d8" if officer else hair)
    if officer:
        b += path("M-22 -300 q10 16 18 4 q10 10 26 -6", "none", "#eef0f2", 7)
    if arm:
        b += path("M-30 -258 C-58 -230 -72 -212 -92 -205", "none", coat, 17) + path("M30 -258 C48 -220 40 -200 8 -196", "none", coat, 17) + ell(-95, -204, 9, 9, "#f4f1ea")
    return b


def chandelier(x, y, s):
    b = path("M0 -200 L0 0", "none", GOLD, 5) + path("M-150 30 Q0 100 150 30 M-90 0 Q0 60 90 0", "none", GOLD, 9)
    for dx, dy in ((-150, 30), (-90, 0), (-45, 62), (45, 62), (90, 0), (150, 30), (0, -30)):
        b += rect(dx - 5, dy - 34, 10, 34, CREAM) + path(f"M{dx} {dy-38} q-11 -13 0 -31 q11 18 0 31", "#ffd27a") + path(f"M{dx} {dy+6} l-7 16 7 14 7 -14 Z", "#dfeaf0", extra='opacity=".8"')
    return g(b, x, y, s)


def hall():
    b = vgrad("wall", "#5a2e3c", "#a7694f") + rect(0, 650, 1600, 250, "#7a4a2a")
    b += "".join(path(f"M{800+(x-800)*.45:.0f} 650 L{800+(x-800)*1.7:.0f} 900", "none", "#5c351e", 4) for x in range(0, 1700, 110))
    for x in (90, 390, 1070, 1370):
        b += path(f"M{x} 600 V250 Q{x+70} 150 {x+140} 250 V600 Z", "#2c2440") + path(f"M{x} 250 Q{x+70} 150 {x+140} 250 M{x+70} 190 V600 M{x} 380 h140", "none", GOLD, 6)
    b += "".join(rect(x, 120, 34, 530, "#e8d6b0", 'opacity=".55"') for x in (300, 600, 960, 1270))
    b += rect(0, 100, 1600, 24, "#d9b976") + "".join(rect(x, 34, 8, 66, "#d9b976") for x in range(20, 1600, 48)) + rect(0, 28, 1600, 10, "#d9b976")
    b += "".join(g(ell(0, -30, 16, 18, "#2c1d28") + path("M-28 30 Q0 -30 28 30 Z", "#2c1d28"), x, 70) for x in (650, 740, 860, 950))
    return b + glow("lamp", 800, 230, 520, "#ffd58a", .55) + chandelier(800, 200, 1.15)


def ball():
    b = hall()
    for x, y, s in ((250, 700, .85), (1340, 705, .86)):
        b += g(man("#3a3148"), x, y, s) + g(lady("#c9a0a8", "#6a4560", "#2c1c14"), x + 120, y, s)
    b += ell(800, 830, 270, 36, "#000000", 'opacity=".25"') + g(man(), 720, 825, 1.28, True) + g(lady(), 880, 825, 1.28)
    return b


def company():
    b = vgrad("room", "#3c2a2a", "#6b4634") + rect(120, 90, 340, 420, "#232c4c") + path("M290 90 V510 M120 300 H460", "none", "#8a6a44", 14) + rect(120, 90, 340, 420, "none", 'stroke="#8a6a44" stroke-width="20"')
    b += "".join(ell(x, y, 3, 3, CREAM) for x, y in ((180, 150), (240, 230), (350, 140), (420, 260), (330, 210)))
    b += glow("lamp", 830, 430, 560, "#ffc870", .5) + rect(0, 760, 1600, 140, "#3a241a")
    def sitter(coat, hair, skin="#d9a688"):
        return path("M-80 0 C-90 -150 -60 -220 0 -225 C60 -220 90 -150 80 0 Z", coat) + ell(0, -268, 40, 46, skin) + path("M-42 -275 C-40 -332 44 -334 42 -270 C20 -300 -20 -300 -42 -275 Z", hair)
    b += g(sitter("#4a3a5a", "#2a1a12"), 420, 700) + g(sitter("#5c6b4a", "#7a5a34"), 650, 660, .92) + g(sitter("#8a3f4a", "#3a2218"), 1010, 660, .92)
    b += g(sitter("#2b3158", "#d8d8dc") + path("M-22 -250 q22 26 44 0 l-6 40 -16 14 -16 -14 Z", "#d8d8dc") + path("M50 -140 C110 -150 150 -200 160 -250", "none", "#2b3158", 30) + ell(163, -258, 17, 17, "#d9a688"), 1250, 710, 1.12, True)
    b += ell(820, 690, 520, 80, "#e8dcc4") + path("M300 690 C330 800 1310 800 1340 690 L1300 900 L340 900 Z", "#d5c4a4")
    b += path("M780 660 C740 640 730 560 770 530 L860 530 C900 560 890 640 850 660 Z", GOLD) + rect(790, 505, 50, 28, GOLD) + rect(800, 660, 30, 22, GOLD) + path("M880 580 q40 0 46 24 M750 580 q-40 0 -40 30", "none", GOLD, 10)
    b += path("M812 490 q-20 -30 0 -60 q20 -30 0 -62", "none", "#ffffff", 6, 'opacity=".35"')
    b += "".join(rect(x - 18, 662, 36, 36, "#f4efe4", 'rx="8"') + rect(x - 24, 696, 48, 7, "#c9b890") for x in (520, 660, 990, 1110))
    return b


def feather(x, y, s, a, col="#fbf7ee"):
    b = path("M0 0 C60 -50 190 -80 330 -40 C380 -25 400 0 390 4 C330 40 180 60 60 30 C30 22 10 10 0 0 Z", col)
    b += path("M-60 8 C60 -6 220 -20 386 2", "none", "#c9bfa8", 6)
    b += "".join(path(f"M{t} {-t*0.035:.0f} q30 {-22} 62 {-32} M{t} {-t*0.035+4:.0f} q30 20 62 30", "none", "#d8cfba", 3) for t in range(30, 310, 26))
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{b}</g>'


def glove(x, y, s, a, col="#f6f0e2"):
    b = path("M-70 160 L-76 20 C-112 -10 -140 -60 -120 -74 C-100 -86 -82 -44 -62 -34 L-64 -170 C-64 -198 -32 -198 -30 -170 L-24 -62 L-18 -200 C-16 -228 18 -228 18 -200 L20 -62 L30 -184 C34 -212 66 -208 64 -180 L56 -52 L74 -134 C82 -160 110 -150 102 -124 L78 20 C76 70 64 110 62 160 Z", col)
    b += path("M-30 -40 L-24 40 M4 -44 L2 40 M36 -38 L30 40", "none", "#c4b69a", 4) + rect(-74, 150, 140, 22, "#d8c9a8")
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{b}</g>'


def fan():
    b = hall().replace('url(#wall)', 'url(#wall)') + rect(0, 0, 1600, 900, "#2a1420", 'opacity=".45"')
    for i in range(11):
        a = -160 + i * 14
        b += f'<g transform="translate(800 820) rotate({a})">' + path("M0 0 L520 -62 C560 -20 560 20 520 62 Z", "#f4eee2" if i % 2 else "#e6ddcc") + path("M0 0 L530 0", "none", "#a98d5c", 5) + "</g>"
    b += ell(800, 820, 26, 26, GOLD) + glow("f", 1150, 330, 280, "#fff2cc", .6) + feather(1000, 380, 1.0, -28)
    return b


def mazurka():
    b = hall() + ell(800, 845, 330, 40, "#000000", 'opacity=".25"')
    b += g(man("#26422f", True, arm=False) + path("M-32 -258 C-62 -250 -84 -262 -112 -290 M30 -258 C58 -250 74 -225 66 -198", "none", "#26422f", 17) + ell(-114, -293, 10, 10, "#c9a870"), 940, 830, 1.3)
    b += g(lady(), 670, 830, 1.22)
    for x in (140, 260, 1340, 1460):
        b += g(man("#2c2438", arm=False) if x % 40 else lady("#8a6478", "#4a3450", "#2c1c14"), x, 780, .9)
    return b


def night():
    b = vgrad("n", "#141830", "#35304c") + rect(1100, 90, 330, 400, "#8ea2b8") + path("M1265 90 V490 M1100 270 H1430", "none", "#2a2438", 16) + rect(1100, 90, 330, 400, "none", 'stroke="#2a2438" stroke-width="22"')
    b += glow("c", 420, 380, 520, "#ffc870", .6) + rect(0, 640, 1600, 260, "#4a2f22") + rect(0, 640, 1600, 16, "#6e4a30")
    b += rect(390, 460, 60, 190, "#efe4c8") + ell(420, 660, 100, 24, GOLD) + path("M420 455 q-32 -40 0 -100 q32 60 0 100", "#ffd27a") + path("M420 450 q-14 -20 0 -48 q14 28 0 48", "#fff4d0")
    b += glove(800, 740, 1.05, 72) + feather(960, 700, 1.0, -8)
    return b


def house(x, y, s, c):
    b = rect(0, -220, 190, 220, c) + path("M-20 -220 L95 -300 L210 -220 Z", "#5a6272") + "".join(rect(px, py, 36, 50, "#c9b98a", 'opacity=".55"') for px in (30, 124) for py in (-180, -90))
    return g(b, x, y, s)


def mist(y, o, n=7, seed=3):
    r = random.Random(seed)
    return "".join(ell(r.uniform(0, 1600), y + r.uniform(-40, 40), r.uniform(220, 420), r.uniform(30, 60), "#dfe5ea", f'opacity="{o}"') for _ in range(n))


def street():
    b = vgrad("m", "#8b9aab", "#c3ccd3") + "".join(house(x, 560, s, c) for x, s, c in ((0, 1.35, "#6f7788"), (290, 1.0, "#7d8494"), (500, .7, "#929aa8"), (1120, .75, "#929aa8"), (1310, 1.3, "#6f7788")))
    b += mist(520, .35) + rect(0, 560, 1600, 340, "#d6dbde") + path("M760 560 L250 900 L1300 900 L860 560 Z", "#9c9a92")
    b += path("M700 610 L420 900 M900 610 L1080 900", "none", "#6e6a64", 12) + "".join(ell(x, y, rx, 9, "#8fa2b4") for x, y, rx in ((620, 840, 90), (980, 760, 60), (760, 680, 40), (300, 720, 70)))
    horse = ell(0, -90, 92, 46, "#5a3a2a") + path("M60 -100 L120 -190 L156 -176 L150 -150 L104 -76 Z", "#5a3a2a") + "".join(rect(px, -70, 15, 72, "#4a2e20") for px in (-70, -36, 34, 62)) + path("M-88 -100 q-36 20 -30 74", "none", "#2e1c12", 16)
    bow = path("M78 -96 C50 -250 170 -250 140 -100", "none", "#a8402c", 14)
    load = rect(-330, -70, 190, 26, "#6a4a30") + "".join(ell(x, y, 20, 20, "#a07a50", 'stroke="#5a3a20" stroke-width="5"') for x, y in ((-305, -88), (-262, -88), (-219, -88), (-176, -88), (-284, -124), (-241, -124), (-198, -124))) + path("M-350 -20 H-120 q30 0 40 -40 M-300 -44 V-20 M-170 -44 V-20 M-140 -55 L60 -90", "none", "#4a3424", 11)
    b += g(load + horse + bow, 560, 780, 1.05) + g(man("#6a5238", arm=False) + path("M-46 -270 C0 -300 40 -280 48 -200 L20 -215 L-40 -210 Z", "#b59a62"), 900, 800, .8)
    b += g(man("#1f2a44", arm=False), 1190, 830, 1.0)
    b += "".join(path(f"M{x} 252 v{h}", "none", "#eef3f6", 5) for x, h in ((60, 34), (150, 20), (240, 40), (1360, 30), (1460, 44), (1540, 22)))
    return b + mist(800, .22, 6, 9)


def soldier(flip=False, rod=False):
    b = path("M-16 -120 L-24 0 L-6 0 L2 -100 L12 0 L30 0 L18 -120 Z", "#1b1e26") + path("M-26 -228 C-6 -244 14 -244 28 -228 L22 -112 L-22 -112 Z", "#22252f")
    b += path("M-22 -222 L20 -120 M22 -222 L-18 -120", "none", "#dcdfe2", 7) + ell(1, -258, 18, 21, "#c89c84") + rect(-20, -308, 42, 40, "#14161d") + rect(-22, -274, 46, 7, "#3a3f4c")
    if rod:
        b += path("M14 -214 L58 -250", "none", "#22252f", 14) + path("M58 -250 L120 -330", "none", "#6e5236", 7)
    else:
        b += path("M34 -290 V-4", "none", "#3a2a1c", 8) + path("M14 -212 L32 -150", "none", "#22252f", 14)
    return g(b, 0, 0, 1, flip)


def ranks():
    b = vgrad("m", "#7d8b9c", "#c6ced4") + rect(0, 470, 1600, 430, "#d3d9dd") + mist(470, .5)
    for i in range(12):  # the far line
        b += g(soldier(), 250 + i * 98, 560 - i * 3, .62, extra='opacity=".62"')
    b += mist(580, .3, 6, 11)
    b += g(man("#3c4352", True, arm=False) + rect(-28, -350, 56, 18, "#2c313e"), 1010, 690, .9, extra='opacity=".92"')
    b += g(path("M-20 0 L-6 -100 L-30 -170 C-10 -205 30 -205 40 -175 L20 -100 L30 0 L12 0 L4 -70 L0 0 Z", "#4a4e5a") + ell(-30, -195, 18, 20, "#4a4e5a"), 800, 700, .92, extra='opacity=".85"')
    for i in range(8):  # the near line, seen from behind
        b += g(soldier(i % 2 == 0, i in (2, 5)), 140 + i * 185, 900, 1.08)
    b += g(soldier() + ell(62, -120, 34, 40, "#d8cbb0", 'stroke="#7a2c24" stroke-width="9"') + path("M40 -175 L80 -140", "none", "#6e5236", 7), 1500, 640, .8)
    return b + mist(850, .18, 5, 5)


def morning_glove():
    b = vgrad("s", "#8b9aab", "#d9dfe3") + rect(0, 300, 1600, 600, "#dde3e6") + mist(300, .5)
    r = random.Random(8)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(380, 900), r.uniform(20, 90), r.uniform(5, 16), "#b9c6d1") for _ in range(45))
    for x in range(500, 1500, 130):
        y = 340 + (x % 260) * .2
        b += ell(x, y, 26, 9, "#8d99a6") + ell(x + 55, y + 34, 26, 9, "#8d99a6")
    b += glove(560, 650, 1.15, -62, "#c9ad84") + feather(830, 700, 1.0, 14)
    b += "".join(path(f"M{x} {y} L{x+dx} {y-dy}", "none", "#6e5236", 16) for x, y, dx, dy in ((1150, 560, 330, 130), (1240, 640, 260, 30)))
    return b


PICTURES = {"01_company": company, "02_ball": ball, "03_fan": fan, "04_mazurka": mazurka, "05_night": night,
            "06_street": street, "07_ranks": ranks, "08_glove": morning_glove}


def cover(title, author, sub, size):
    """3000x3000: a white feather falling between the light of the ball and the grey rods of the morning."""
    b = f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a1826"/><stop offset=".55" stop-color="#6b3040"/><stop offset="1" stop-color="#56667a"/></linearGradient>'
    b += rect(0, 0, 3000, 3000, "url(#bg)") + glow("h", 1500, 1600, 1100, "#ffd58a", .55)
    r = random.Random(21)
    for i in range(30):
        x = 40 + i * 101 + r.uniform(-20, 20)
        top = 2300 + r.uniform(-90, 90) + abs(x - 1500) * -.12
        b += path(f"M{x:.0f} 3000 L{x + r.uniform(-60, 60):.0f} {top:.0f}", "none", "#1c222e", r.uniform(16, 26))
    b += feather(820, 1970, 3.6, -32)
    b += '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    b += f'<text x="1500" y="340" font-size="110" letter-spacing="30" fill="#e3c27a">{author}</text>'
    b += f'<text x="1500" y="730" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    b += rect(1270, 860, 460, 7, GOLD) + rect(1370, 892, 260, 3, GOLD) + f'<text x="1500" y="2860" font-size="92" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b, 3000, 3000)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("After the Ball", "LEO TOLSTOY", "A STORY · 1903", 320)), ("cover_ru", ("После бала", "ЛЕВ ТОЛСТОЙ", "РАССКАЗ · 1903", 360))):
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
