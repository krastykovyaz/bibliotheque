#!/usr/bin/env python3
"""The illustrations of Fat and Thin: art/*.svg (1600x900) and the two covers (3000x3000). A station of the Nikolaevsky railway: the fat privy councillor,
the thin collegiate assessor, his wife, his son and their luggage. Uses the drawing helpers of ../gooseberries/make_art.py. Run in this folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries"))
import importlib.util
_s = importlib.util.spec_from_file_location("gb", os.path.join(sys.path[0], "make_art.py")); gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
for _k in dir(gb):
    if not _k.startswith("__"):
        globals()[_k] = getattr(gb, _k)

BLUE, GREEN = "#2f3d5c", "#6a5a3c"
HEAD.update({"thin": 24, "lad": 23})
BUILD.update({"thin": dict(sh=26, hip=21, leg=136, torso=112, belly=0), "lad": dict(sh=24, hip=20, leg=112, torso=88, belly=0)})


def thin(x, y, s=1.0, flip=1, arm="down", bow=0, eyes="open"):
    """Porfiry: tall and narrow, a moustache and thin fair hair; bow = degrees of bending forward."""
    k = BUILD["thin"]
    hy = -(k["leg"] + k["torso"]) - HEAD["thin"] + 4
    off = dict(legs="none", boots="none") if bow else dict(legs="#3a342c")
    b = man(0, 0, 1, 1, "thin", coat=GREEN, arm=arm, long=True, eyes=eyes, **off)
    b += path(f"M{-19} {hy+2} C-24 {hy-30} 22 {hy-34} 26 {hy-12} C10 {hy-22} -6 {hy-18} -19 {hy+2} Z", "#b98a48") + path(f"M14 {hy+13} q12 -3 22 6", "none", "#8a6030", 4)
    if bow:
        stand = "".join(line(d * 9, -140, d * 12, -10, "#3a342c", 15) + path(f"M{d*12-14} -22 L{d*12+12} -22 L{d*12+30} -4 L{d*12+30} 2 L{d*12-16} 2 Z", "#1d1a1c") for d in (-1, 1))
        b = stand + f'<g transform="translate(0 -136) rotate({bow}) translate(0 136)">{b}</g>'
    return g(b, x, y, s, flip)


def fat(x, y, s=1.0, flip=1, arm="down"):
    b = man(0, 0, 1, 1, "fat", coat=BLUE, legs="#22242c", arm=arm, shirt="#f2ecdc", long=True)
    for cx, cy in ((24, -148), (6, -126)):     # two stars
        b += "".join(line(cx, cy, cx + 13 * math.cos(a * .785), cy + 13 * math.sin(a * .785), GOLD, 4) for a in range(8)) + circ(cx, cy, 6, "#f4dc94")
    return g(b, x, y, s, flip)


def wife(x, y, s=1.0, flip=1):
    b = woman(0, 0, 1, 1, dress="#6d4a63", apron=None, hair="#8a6a3a", arm="down", old=True)
    b += path("M4 -240 C20 -228 30 -232 28 -246 Z", SKIN) + path("M-22 -278 C-10 -300 20 -298 28 -280 L-22 -274 Z", "#3a4a5a") + circ(-14, -294, 8, "#a8485a")
    return g(b, x, y, s, flip)


def boy(x, y, s=1.0, flip=1, cap=True):
    b = man(0, 0, 1, 1, "lad", coat="#33486a", legs="#2a2f3e", arm="down", long=True, belt="#1d1a1c")
    hy = -(112 + 88) - 23 + 4
    b += path(f"M-22 {hy} C-24 {hy-28} 24 {hy-30} 26 {hy-10} C8 {hy-20} -6 {hy-10} -22 {hy} Z", "#8a5a30")
    if cap:
        b += path(f"M-26 {hy-12} C-24 {hy-36} 28 {hy-38} 28 {hy-14} L46 {hy-8} L-26 {hy-12} Z", "#22304e") + circ(10, hy - 24, 4, GOLD)
    b += "".join(circ(12, -176 + i * 22, 4, GOLD) for i in range(4))
    return g(b, x, y, s, flip)


def case_(x, y, w, h, col="#8a5530"):
    return (path(f"M{x-18} {y-h} q18 -28 36 0", "none", "#3a2414", 8) + rect(x - w / 2, y - h, w, h, col, 12) + rect(x - w / 2 + 16, y - h, 10, h, "#4a2c18") + rect(x + w / 2 - 26, y - h, 10, h, "#4a2c18"))


def hatbox(x, y, r=46, col="#d9b98a"):
    return rect(x - r, y - r * 1.1, 2 * r, r * 1.1, col, 10) + ell(x, y - r * 1.1, r, r * .24, "#efdcb4") + line(x - r, y - r * .6, x + r, y - r * .6, "#a8504a", 9)


def bundle(x, y, r=42, col="#9a4a40"):
    return ell(x, y - r * .7, r * 1.15, r * .72, col) + path(f"M{x} {y-r*1.35} l-18 -22 M{x} {y-r*1.35} l20 -20", "none", col, 12) + path(f"M{x-r} {y-r*.7} q{r} 20 {2*r} 0", "none", "#c8786a", 4)


def luggage(x, y, s=1.0):
    return g(case_(0, 0, 150, 92) + case_(-8, -96, 112, 58, "#6a4a30") + hatbox(128, 0) + bundle(-126, 0), x, y, s)


def station(seed=3):
    b = rect(0, 0, W, 640, "#d8c6a2")
    for x in range(40, W, 400):
        b += rect(x + 60, 150, 230, 390, "#6d5a44", 115) + rect(x + 76, 168, 198, 360, "#a9c2c8", 99) + line(x + 175, 170, x + 175, 528, "#6d5a44", 9) + line(x + 76, 340, x + 274, 340, "#6d5a44", 9)
    b += rect(0, 0, W, 92, "#5a4434") + "".join(rect(x, 92, 22, 560, "#4a3628") + path(f"M{x+22} 190 Q{x+70} 110 {x+140} 92 L{x+22} 92 Z", "#4a3628") for x in range(20, W, 400))
    b += circ(800, 190, 68, "#3a2a1e") + circ(800, 190, 56, "#f4ecd6") + line(800, 190, 800, 148, INK, 6) + line(800, 190, 830, 206, INK, 8)
    b += rect(0, 540, W, 100, "#c4ae88") + rect(0, 640, W, 260, "#8a7258")
    for i, y in enumerate((670, 710, 760, 822, 895)):
        b += line(0, y, W, y, "#6e5844", 3)
    r = R(seed)
    b += "".join(line(x, 640, (x - 800) * 1.7 + 800, 900, "#6e5844", 3) for x in range(-200, W + 300, 170))
    return b


def shadow(x, y, rx=70): return ell(x, y + 2, rx, 14, "#2e2016", op(.32))


def s_meeting():
    b = station()
    b += shadow(540, 820, 110) + fat(540, 820, 1.55, arm="out")
    b += shadow(850, 820) + thin(850, 820, 1.55, -1, arm="out")
    b += shadow(1100, 800) + wife(1100, 800, 1.4, -1) + shadow(1250, 810) + boy(1250, 810, 1.35, -1)
    b += shadow(1430, 850, 180) + luggage(1420, 850, 1.05)
    return b


def s_family():
    b = station(5)
    b += shadow(380, 820, 110) + fat(380, 820, 1.55, arm="front")
    b += shadow(740, 820) + thin(740, 820, 1.55, -1, arm="front")
    b += shadow(1050, 800) + boy(1050, 800, 1.4, -1, cap=False) + shadow(1190, 800) + wife(1190, 800, 1.45, -1)
    b += path("M968 640 q24 -30 48 0 z", "#22304e")
    b += shadow(1420, 850, 180) + luggage(1420, 850, 1.05)
    return b


def s_bow():
    b = station(7)
    b += shadow(420, 820, 110) + fat(420, 820, 1.6, arm="front")
    b += shadow(790, 820) + thin(790, 820, 1.55, -1, bow=42, eyes="shut")
    b += shadow(1100, 800) + wife(1100, 800, 1.45, -1) + shadow(1260, 800) + boy(1260, 800, 1.45, -1, cap=False)
    b += ell(1185, 806, 34, 14, "#22304e") + ell(1185, 799, 22, 10, "#2c3c60")
    b += shadow(1450, 850, 180) + g(luggage(0, 0), 1450, 850, .72)
    return b


PICTURES = {"1_meeting": s_meeting, "2_family": s_family, "3_bow": s_bow}


def cover(title, author, sub, size):
    b = vgrad(0, 0, 3000, 3000, "#3a2a22", "#3a2a22", "#8a5a3c", "#d8b878", "#8a7258")
    b += glow(1500, 1950, 1100, "#ffe2a0", .55) + rect(0, 2480, 3000, 520, "#7a6248")
    b += shadow(900, 2680, 380) + fat(900, 2680, 4.6) + shadow(2130, 2680, 250) + thin(2130, 2680, 4.6, -1, bow=30, eyes="shut")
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
    for fn, a in (("cover", ("Fat and Thin", "ANTON CHEKHOV", "A STORY · 1883", 330)), ("cover_ru", ("Толстый и тонкий", "АНТОН ЧЕХОВ", "РАССКАЗ · 1883", 270))):
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
