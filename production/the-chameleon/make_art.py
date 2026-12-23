#!/usr/bin/env python3
"""The illustrations of A Chameleon: art/*.svg (1600x900) and the two covers (3000x3000). A hot, empty market square, the police superintendent
in his new overcoat, and the white borzoi puppy. Uses the drawing helpers of ../gooseberries/make_art.py. Run in this folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries"))
import importlib.util
_s = importlib.util.spec_from_file_location("gb", os.path.join(sys.path[0], "make_art.py")); gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
for _k in dir(gb):
    if not _k.startswith("__"):
        globals()[_k] = getattr(gb, _k)

COAT, POLICE = "#6d7480", "#33405a"
HEAD.update({"cook": 28, "youth": 26})
BUILD.update({"cook": dict(sh=40, hip=36, leg=100, torso=100, belly=26), "youth": dict(sh=36, hip=30, leg=116, torso=112, belly=0)})


def police_cap(x, y, r=26):
    return path(f"M{x-r-4} {y-r*.45} C{x-r-6} {y-r-24} {x+r+8} {y-r-28} {x+r+4} {y-r*.55} Z", "#26304a") + rect(x - r - 3, y - r * .7, 2 * r + 7, 10, "#8a2f2a") + path(f"M{x+r-4} {y-r*.45} l24 8 l-26 1 Z", INK) + circ(x + 6, y - r - 4, 4, GOLD)


def chief(x, y, s=1.0, flip=1, arm="down", coat=True, parcel=False):
    """Otchumyelov: stout, moustached; in the new grey overcoat or in his tunic."""
    b = man(0, 0, 1, 1, "fat", coat=COAT if coat else POLICE, legs="#232a3c", arm=arm, long=coat, belt=None if coat else "#1d1a1c")
    hy = -(82 + 110) - 34 + 4
    b += police_cap(5, hy, 34) + path(f"M{24} {hy+14} q14 -8 26 4", "none", "#6b4a32", 8)
    if coat:
        b += "".join(circ(22, -170 + i * 28, 4.5, GOLD) for i in range(5))
    if parcel:
        b += rect(-52, -138, 44, 36, "#b08a58", 5) + line(-30, -138, -30, -102, "#6a4a28", 3) + line(-52, -120, -8, -120, "#6a4a28", 3)
    return g(b, x, y, s, flip)


def constable(x, y, s=1.0, flip=1, carry="sieve"):
    b = man(0, 0, 1, 1, "youth", coat=POLICE, legs="#232a3c", arm="out" if carry else "down", long=True, belt="#1d1a1c")
    hy = -(116 + 112) - 26 + 4
    b += path(f"M{-24} {hy+4} C-30 {hy-30} 30 {hy-34} 28 {hy-10} C8 {hy-20} -6 {hy-8} -24 {hy+4} Z", "#b4532a") + police_cap(5, hy - 4, 24) + path(f"M26 {hy+14} q10 -3 18 2", "none", "#b4532a", 5)
    if carry == "sieve":
        r = R(7)
        b += ell(112, -150, 58, 18, "#8a6a3a") + "".join(circ(112 + r.uniform(-46, 46), -160 + r.uniform(-12, 4), 9, r.choice(("#a9bd52", "#8fa63e", "#bcc662"))) for _ in range(46)) + path("M54 -152 C70 -120 154 -120 170 -152", "none", "#a9854a", 10)
    if carry == "coat":
        b += path("M70 -200 C130 -216 150 -170 136 -90 L100 -96 L112 -160 L66 -170 Z", COAT) + circ(128, -130, 4, GOLD)
    return g(b, x, y, s, flip)


def puppy(x, y, s=1.0, flip=1, sit=True):
    """A white borzoi puppy with a sharp muzzle and a yellow patch on the back."""
    W_, Y_ = "#f4efe4", "#d9a53c"
    if sit:
        b = path("M-52 0 C-60 -40 -34 -82 6 -96 L34 -84 L40 0 L22 0 L18 -44 C6 -24 -6 -14 -14 0 Z", W_) + line(28, -60, 46, 0, W_, 13) + line(8, -40, 16, 0, W_, 13)
        b += ell(-20, -60, 20, 12, Y_, 'transform="rotate(-38 -20 -60)"') + path("M8 -90 L30 -130 L52 -116 L44 -80 Z", W_)
        b += path("M28 -136 C50 -146 66 -128 104 -112 L98 -104 C70 -106 52 -102 34 -108 Z", W_) + circ(104, -109, 5, INK) + circ(52, -125, 4, INK) + circ(53, -126, 1.3, "#fff")
        b += path("M32 -134 C18 -138 10 -118 14 -102 C28 -108 34 -118 32 -134 Z", "#e5d6b4") + path("M-50 -8 C-78 -6 -84 -26 -76 -38", "none", W_, 9)
        b += path("M44 -68 q8 4 4 12 M-62 -46 l-10 -3 M-60 -62 l-9 -7", "none", "#8a9aa4", 3)
    else:
        b = "".join(line(a, -46, a + c, 0, W_, 11) for a, c in ((-34, -8), (-16, 6), (28, -4), (42, 10))) + ell(2, -54, 46, 18, W_) + ell(-10, -62, 20, 9, Y_)
        b += path("M34 -62 L52 -96", "none", W_, 18) + path("M44 -108 C64 -112 80 -98 108 -88 L100 -82 C78 -82 62 -80 48 -86 Z", W_) + circ(108, -86, 4, INK) + circ(64, -99, 3, INK)
        b += path("M48 -106 C36 -108 30 -94 34 -82 C44 -86 50 -94 48 -106 Z", "#e5d6b4") + path("M-42 -58 C-62 -50 -66 -30 -58 -20", "none", W_, 9)
    return g(b, x, y, s, flip)


def hryukin(x, y, s=1.0, flip=1, finger=True):
    b = man(0, 0, 1, 1, "peasant", coat="#e6ddc8", legs="#3a3430", arm="up" if finger else "down", long=False, belt="#8a5a3a")
    b += path("M-34 -180 L-6 -196 L-2 -104 L-30 -104 Z M38 -180 L14 -196 L12 -104 L36 -104 Z", "#4c4038")
    if finger:
        b += line(78, -222, 80, -258, SKIN, 9) + circ(80, -262, 7, "#b4342c") + path("M92 -268 l14 -6 M88 -282 l8 -14 M70 -278 l-6 -14", "none", "#b4342c", 4)
    return g(b, x, y, s, flip)


def onlooker(x, y, s, flip, coat, who="peasant", hat="cap"):
    return man(x, y, s, flip, who, coat=coat, legs="#35302c", hat=hat)


def square(seed=11, clouds_=True, gy=600):
    b = vgrad(0, 0, W, gy, "#8fb0c4", "#cfdcd8", "#eee3c6")
    if clouds_:
        b += clouds(seed, 10, 0, 180, cols=("#f4efe2", "#dfe3e0", "#cfd6d8"), k=.8)
    for i, (x, col, roof) in enumerate(((150, "#cdb489", "#8d4a3a"), (500, "#b9a68a", "#5d6a5a"), (1110, "#d2bd92", "#7a3f33"), (1460, "#bfa57e", "#54606a"))):
        b += house(x, gy, 1.9, col, roof, win=3, wdt=180)
        b += rect(x - 46, gy - 62, 92, 62, "#2b211c") + path(f"M{x-46} {gy-62} q46 -26 92 0 Z", "#2b211c") + rect(x - 70, gy - 188, 140, 30, "#4a3526", 4) + line(x - 44, gy - 173, x + 44, gy - 173, GOLD, 5, op(.7))
    b += rect(0, gy - 4, W, H - gy + 4, "#c2a876")
    r = R(seed + 1)
    for _ in range(420):
        x, y = r.uniform(0, W), r.uniform(gy + 6, H)
        k = .4 + (y - gy) / (H - gy)
        b += ell(x, y, 14 * k, 6 * k, r.choice(("#b0965f", "#cdb688", "#a88c5a")), op(.8))
    return b


def woodpile(x, y, s=1.0):
    r = R(23)
    b = rect(-200, -230, 400, 230, "#5a4330")
    for row in range(6):
        for k in range(9):
            cx, cy = -178 + k * 44 + (row % 2) * 16, -200 + row * 37
            b += circ(cx, cy, 20, r.choice(("#a8804e", "#946c40", "#b89160"))) + circ(cx, cy, 8, "none", 'stroke="#6a4a2a" stroke-width="2"')
    return g(b, x, y, s)


def shadow(x, y, rx=70): return ell(x, y + 2, rx, 14, "#6a5030", op(.35))


def s_square():
    b = square(11)
    b += shadow(640, 800, 100) + chief(640, 800, 1.45, parcel=True) + shadow(300, 810) + constable(300, 810, 1.35)
    b += puppy(1340, 660, .55, -1, sit=False) + onlooker(1430, 668, .55, -1, "#e6ddc8", hat=None)
    return b


def s_finger():
    b = square(31, False) + woodpile(1350, 640, 1.2)
    for x, y, s, f, c, w, h in ((100, 700, .95, 1, "#5d6a5a", "peasant", "cap"), (210, 690, .9, 1, "#7a4a40", "cook", None), (1170, 690, .95, -1, "#48566a", "peasant", "hat"), (1300, 700, .9, -1, "#6a5a48", "nikolai", "cap"), (1440, 715, 1.0, -1, "#8a7a5a", "peasant", None)):
        b += onlooker(x, y, s, f, c, w, h)
    b += shadow(420, 810, 100) + chief(420, 810, 1.4, arm="front") + shadow(990, 800) + hryukin(990, 800, 1.35, -1)
    b += shadow(720, 825, 80) + puppy(690, 825, 1.35)
    return b


def s_coat():
    b = square(51)
    for x, c, h in ((1180, "#5d6a5a", "cap"), (1300, "#7a4a40", None), (1420, "#48566a", "hat")):
        b += onlooker(x, 690, .9, -1, c, hat=h)
    b += shadow(760, 815, 110) + chief(760, 815, 1.55, arm="up", coat=False) + shadow(440, 815) + constable(440, 815, 1.4, carry="coat")
    b += shadow(1060, 830, 80) + puppy(1080, 830, 1.2, -1)
    b += glow(1350, 120, 260, "#fff0bc", .8) + circ(1350, 120, 54, "#fbe9a4")
    return b


def s_cook():
    b = square(71)
    b += woodpile(130, 640, 1.0)
    b += shadow(950, 800) + man(950, 800, 1.35, 1, "cook", coat="#e9e4d8", legs="#57504a", arm="front", long=False, belt="#a09880")
    hx, hy = 950 + 8 * 1.35, 800 - 224 * 1.35
    b += path(f"M{hx-36} {hy-24} C{hx-70} {hy-90} {hx-10} {hy-112} {hx+6} {hy-86} C{hx+40} {hy-112} {hx+76} {hy-70} {hx+36} {hy-24} Z", "#f6f3ea")
    b += shadow(1190, 815) + puppy(1190, 815, 1.15, sit=False) + path("M1061 627 Q1110 760 1242 738", "none", "#6a4a2a", 4)
    b += shadow(560, 810, 100) + chief(560, 810, 1.4, arm="up") + shadow(280, 800) + hryukin(280, 800, 1.2, 1, finger=False)
    for x, c, h in ((1370, "#48566a", "cap"), (1480, "#7a4a40", None)):
        b += onlooker(x, 700, .9, -1, c, hat=h)
    return b


PICTURES = {"1_square": s_square, "2_finger": s_finger, "3_coat": s_coat, "4_cook": s_cook}


def cover(title, author, sub, size):
    b = vgrad(0, 0, 3000, 3000, "#2c4a68", "#2c4a68", "#d8b878", "#c2a876", "#4a3826")
    b += glow(1500, 1900, 1100, "#ffe2a0", .6)
    b += rect(0, 2350, 3000, 650, "#b99c66") + ell(1500, 2560, 900, 80, "#6a5030", op(.3))
    b += chief(900, 2620, 4.6) + puppy(2150, 2660, 5.6, -1)
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    t += f'<text x="1500" y="680" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    t += rect(1270, 800, 460, 7, GOLD) + rect(1370, 832, 260, 3, GOLD) + f'<text x="1500" y="970" font-size="88" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("A Chameleon", "ANTON CHEKHOV", "A SKETCH · 1884", 330)), ("cover_ru", ("Хамелеон", "АНТОН ЧЕХОВ", "СЦЕНКА · 1884", 390))):
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
