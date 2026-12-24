#!/usr/bin/env python3
"""The illustrations of The Malefactor: art/*.svg (1600x900) and the two covers (3000x3000). The barefoot little peasant Denis with his mop of
hair, the magistrate at the green table, the railway line and the river. Uses the drawing helpers of ../gooseberries/make_art.py.
Run in this folder."""
import os, sys, math, importlib.util
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries", "make_art.py")
_s = importlib.util.spec_from_file_location("gb", _p); gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
for _k in dir(gb):
    if not _k.startswith("__"):
        globals()[_k] = getattr(gb, _k)


def shadow(x, y, rx=70, col="#3a2a18"): return ell(x, y + 2, rx, 14, col, op(.3))


def headpos(who, x, y, s, flip=1):
    """Where man() puts the head, in picture coordinates."""
    k = BUILD[who]
    return x + (8 if who == "burkin" else 5) * s * flip, y + (-(k["leg"] + k["torso"]) - HEAD[who] + 4) * s


def room(wall="#b9c2a4", floor="#8a6440", gy=640, dado="#8e9a7c"):
    b = rect(0, 0, W, gy, wall) + rect(0, gy - 190, W, 190, dado) + rect(0, gy - 196, W, 8, "#6d6a52")
    b += rect(0, gy, W, H - gy, floor)
    for k in range(-2, 20):
        b += line(k * 100, gy, k * 130 - 230, H, "#6e4e30", 3, op(.6))
    return b + rect(0, gy - 6, W, 10, "#5a4330")


def window(x, y, w=240, h=300, sky="#cfe0e4", frame="#f1ead6"):
    b = rect(x - 14, y - 14, w + 28, h + 28, frame, 4) + rect(x, y, w, h, sky)
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 9) + line(x, y + h * .4, x + w, y + h * .4, frame, 9)
    return b + rect(x - 24, y + h + 12, w + 48, 16, frame, 3)


def cover_frame(title, author, sub, size, art, bg, ground, light="#ffe2a0", title_fill=None):
    b = vgrad(0, 0, 3000, 3000, bg[0], bg[0], bg[1], ground, ground)
    b += glow(1500, 1900, 1100, light, .6) + rect(0, 2440, 3000, 560, ground) + ell(1500, 2660, 1000, 80, "#2a1c10", op(.22))
    b += art
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    lines = title.split("|")
    for i, l in enumerate(lines):
        t += f'<text x="1500" y="{680 + i * size * 1.02 - (90 if len(lines) > 1 else 0):.0f}" font-size="{size}" font-weight="700" fill="{title_fill or CREAM}">{l}</text>'
    yy = 800 + (len(lines) - 1) * size * 1.02 - (90 if len(lines) > 1 else 0)
    t += rect(1270, yy, 460, 7, GOLD) + rect(1370, yy + 32, 260, 3, GOLD) + f'<text x="1500" y="{yy + 170:.0f}" font-size="88" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


def write(pictures, covers):
    os.makedirs("art", exist_ok=True)
    for name, f in pictures.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, f in covers.items():
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(f())
    print(len(pictures), "pictures +", len(covers), "covers")

GREEN, HEMP, NUTC = "#3f6b50", "#c9ad7e", "#8d949c"
BUILD.update({"denis": dict(sh=26, hip=22, leg=106, torso=96, belly=0)})
HEAD.update({"denis": 26})


def nut(x, y, r=14):
    pts = [(x + r * math.cos(k * math.pi / 3), y + r * math.sin(k * math.pi / 3)) for k in range(6)]
    return poly(pts, NUTC) + circ(x, y, r * .42, "#3a3e44")


def mop(hx, hy, r=26, seed=3):
    """A whole cap of tangled hair and a straggly beard."""
    q = R(seed)
    b = "".join(circ(hx + q.uniform(-r, r * .55), hy - r * .55 + q.uniform(-r * .55, r * .4), q.uniform(9, 14), q.choice(("#6a4628", "#7a5632", "#5c3c22"))) for _ in range(26))
    b += "".join(circ(hx - r * .8 + q.uniform(-6, 6), hy + q.uniform(-6, 24), 9, "#6a4628") for _ in range(6))
    b += path(f"M{hx-6} {hy+12} C{hx} {hy+r+20} {hx+r} {hy+r+14} {hx+r*.95} {hy+10} C{hx+r*.6} {hy+18} {hx+10} {hy+18} {hx-6} {hy+12} Z", "#7a5632")
    b += path(f"M{hx+r*.25} {hy-9} l18 4", "none", "#3a2414", 6)
    return b


def denis(x, y, s=1.0, flip=1, arm="down", holding=False):
    b = man(0, 0, 1, 1, "denis", coat=HEMP, legs="#6f6a58", boots="none", arm=arm, long=False, belt="#7a5a36")
    hy = -(106 + 96) - 26 + 4
    b += mop(5, hy)
    for k in range(5):      # stripes of the hemp shirt, patches on the trousers
        b += line(-18 + k * 9, -160, -20 + k * 10, -112, "#a5875c", 3, op(.7))
    b += rect(-18, -70, 18, 18, "#8c6a4a", 2) + rect(4, -46, 16, 18, "#59646a", 2)
    for d in (-1, 1):       # bare feet
        fx = d * (22 * .45 + 8)
        b += ell(fx + 8, -6, 19, 9, SKIN)
    if holding:
        b += nut(92, -134, 17)
    return g(b, x, y, s, flip)


def magistrate(x, y, s=1.0, flip=1, arm="down", writing=False, seat=True):
    if seat:
        b = seated(0, 0, 1, 1, "ivan", coat="#2c3550", legs="#232838", slippers="#1d1a1c", arm=arm)
        hx, hy = 6, -92 - 112 - 26 + 6
    else:
        b = man(0, 0, 1, 1, "nikolai", coat="#2c3550", legs="#232838", arm=arm)
        hx, hy = 5, -(108 + 104) - 26 + 4
    b += circ(hx + 13, hy - 5, 9, "none", f'stroke="{GOLD}" stroke-width="3"') + line(hx + 4, hy - 6, hx - 22, hy - 4, GOLD, 3)
    return g(b, x, y, s, flip)


def soldier(x, y, s=1.0, flip=1):
    b = man(0, 0, 1, 1, "alyokhin", coat="#4a5a44", legs="#2f3a30", arm="front", long=True, belt="#d8d2c0")
    hy = -(114 + 118) - 27 + 4
    b += rect(-24, hy - 48, 56, 26, "#2a3428", 6) + rect(-24, hy - 28, 56, 8, "#8a2f2a") + path(f"M28 {hy-22} l22 8 l-24 2 Z", INK) + circ(6, hy - 36, 5, GOLD)
    return g(b, x, y, s, flip)


def office():
    b = room("#b7b096", "#8a6440", dado="#7d765e")
    b += window(100, 100, 220, 320) + rect(700, 90, 190, 240, GOLD, 6) + rect(714, 104, 162, 212, "#3a3c48")
    b += circ(795, 180, 34, "#d0a685") + path("M740 316 C750 230 840 230 850 316 Z", "#2c4a44")
    b += rect(1290, 180, 230, 460, "#6a472a", 5)
    for row in range(5):
        b += rect(1304, 250 + row * 88, 202, 8, "#4a3018")
        for k in range(7):
            b += rect(1312 + k * 28, 190 + row * 88, 20, 60, ("#7a3a34", "#3f5a6a", "#c2a266", "#566044")[(k + row) % 4], 2)
    return b


def green_table(x, y, s=1.0, evidence=True):
    b = rect(-190, -156, 380, 22, GREEN, 5) + rect(-180, -136, 360, 92, GREEN) + line(-164, -46, -168, 0, "#4a3018", 18) + line(164, -46, 168, 0, "#4a3018", 18)
    b += rect(-30, -166, 90, 11, "#f4efe4") + rect(110, -184, 26, 28, "#2a2a3a", 5) + line(122, -184, 146, -234, "#f4efe4", 6)
    if evidence:
        b += nut(-110, -170, 17)
    return g(b, x, y, s)


def rails(y0=700, y1=900):
    b = ""
    for k in range(-1, 13):
        x = k * 150
        b += path(f"M{x+20} {y0+20} l80 0 l-60 {y1-y0-60} l-86 0 Z", "#6a4a30")
    for y, w in ((y0 + 36, 14), (y1 - 62, 24)):
        b += line(-20, y, W + 20, y, "#5a6068", w) + line(-20, y - w / 3, W + 20, y - w / 3, "#c4ccd4", w / 4)
    return b


def countryside(seed=2, gy=520):
    b = vgrad(0, 0, W, gy, "#98bcd4", "#e9e6d0") + clouds(seed, 10, 0, 180, cols=("#ffffff", "#e8ece8"), k=.7)
    b += hill(gy - 20, "#8fa86a", seed) + rect(0, gy + 20, W, H - gy - 20, "#9aab5e") + stubble(seed + 1, gy + 60, 680, 110, "#788c46")
    return b


def s_office():
    b = office() + shadow(1010, 840, 110) + magistrate(1080, 830, 1.55, -1, arm="up") + green_table(880, 840, 1.25)
    b += shadow(400, 830, 80) + denis(400, 830, 1.7)
    return b


def s_rails():
    b = countryside(7) + telegraph(160, 560, 1.4) + telegraph(520, 545, 1.0) + train(1120, 530, 1.1)
    b += rect(1330, 420, 110, 130, "#c9a86a") + poly([(1312, 424), (1385, 366), (1458, 424)], "#7a3f33") + rect(1368, 480, 34, 70, "#4a3526")
    b += path("M0 650 L1600 650 L1600 900 L0 900 Z", "#a89a80") + rails(680, 900)
    # Denis squats over the rail with a spanner
    b += "".join(rect(500 + (k % 2) * 14, 768 - k * 28, 130, 26, ("#6a4a30", "#5a3c26", "#765436")[k], 4) + circ(516 + (k % 2) * 14, 781 - k * 28, 7, "#8a6a48") for k in range(3))
    b += shadow(620, 790, 130) + seated(590, 800, 1.55, 1, "peasant", coat=HEMP, legs="#6f6a58", slippers=SKIN, arm="up")
    b += g(mop(6, -92 - 104 - 25 + 6, 25), 590, 800, 1.55) + line(722, 640, 800, 752, "#4a4e56", 14) + circ(808, 764, 24, "none", 'stroke="#4a4e56" stroke-width="12"') + nut(808, 764, 16)
    b += shadow(1200, 830, 100) + man(1200, 830, 1.5, -1, "nikolai", coat="#4a4a52", legs="#2d2b30", arm="front", hat="cap", walk=True)
    b += g(rect(-3, -96, 6, 96, "#5a3c22") + poly([(3, -96), (62, -80), (3, -62)], "#b4342c"), 1062, 700, 1.3, -1)
    return b


def s_fishing():
    b = countryside(11, 430) + willow(180, 600, 1.8, 4) + willow(1480, 520, 1.1, 8)
    b += path("M0 640 C400 560 900 600 1600 560 L1600 900 L0 900 Z", "#6f98ac") + "".join(path(f"M{x} {y} q30 -10 60 0", "none", "#cfe2e8", 5, op(.7)) for x, y in ((700, 700), (1000, 760), (1300, 660), (860, 840), (1180, 830), (560, 800)))
    b += path("M0 700 C200 640 420 690 540 900 L0 900 Z", "#8a9a50")
    b += shadow(330, 800, 90) + denis(330, 800, 1.6, arm="front")
    b += path("M464 626 Q760 470 1060 440", "none", "#6a4a28", 9) + path("M1060 440 L1090 800", "none", "#3a3e44", 3)
    b += nut(1086, 742, 20) + path("M1090 800 q14 16 -4 22", "none", "#3a3e44", 4) + ell(1110, 830, 40, 16, "#b9c4c8") + poly([(1146, 830), (1174, 814), (1174, 846)], "#b9c4c8") + circ(1088, 826, 4, INK)
    return b


def s_away():
    b = office() + rect(120, 200, 270, 440, "#4a3626") + rect(136, 216, 238, 424, "#d8cfb4")
    b += shadow(1180, 840, 110) + magistrate(1250, 830, 1.5, -1, arm="up") + green_table(1060, 840, 1.2)
    b += shadow(300, 830, 80) + soldier(270, 830, 1.5, -1) + shadow(520, 835, 70) + denis(520, 835, 1.6, 1, arm="up") + shadow(720, 830, 80) + soldier(740, 830, 1.5, -1)
    return b


PICTURES = {"1_office": s_office, "2_rails": s_rails, "3_fishing": s_fishing, "4_away": s_away}


def cover(title, author, sub, size):
    art = "".join(path(f"M{x} 2640 l150 0 l-80 210 l-170 0 Z", "#6a4a30") for x in range(250, 3100, 330)) + line(0, 2680, 3000, 2680, "#5a6068", 34) + line(0, 2668, 3000, 2668, "#c4ccd4", 10) + line(0, 2810, 3000, 2810, "#5a6068", 44) + line(0, 2794, 3000, 2794, "#c4ccd4", 12) + shadow(1430, 2660, 420) + denis(1360, 2650, 5.6, arm="front", holding=True)
    return cover_frame(title, author, sub, size, art, ("#3a4a36", "#cbb983"), "#9a8458")


if __name__ == "__main__":
    write(PICTURES, {"cover": lambda: cover("The Malefactor", "ANTON CHEKHOV", "A SKETCH · 1885", 290), "cover_ru": lambda: cover("Злоумышленник", "АНТОН ЧЕХОВ", "СЦЕНКА · 1885", 280)})
