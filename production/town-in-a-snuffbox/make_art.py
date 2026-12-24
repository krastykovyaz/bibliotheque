#!/usr/bin/env python3
"""The illustrations of The Little Town in the Snuffbox: art/*.svg (1600x900) and the two covers (3000x3000). A children's book: soft bright
colours and rounded, friendly shapes. Misha, the bell boys, the hammer uncles, Mr. Roller and Princess Spring.
Uses the drawing helpers of ../gooseberries/make_art.py. Run in this folder."""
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

PINK, PEACH, SKY, MINT, LILAC, SUN = "#f6b8b0", "#fbe0c0", "#bfe2f2", "#bfe3c8", "#d8c8ee", "#ffd45a"
BROWN, TEAL, CORAL = "#7a4e2c", "#4fa8a8", "#ee7a68"


def face(x, y, r, smile=1, eyes="open"):
    b = ""
    for d in (-1, 1):
        ex = x + d * r * .36
        if eyes == "open":
            b += circ(ex, y - r * .08, r * .11, INK) + circ(ex + r * .035, y - r * .12, r * .04, "#fff")
        elif eyes == "happy":
            b += path(f"M{ex-r*.14} {y-r*.04} q{r*.14} {-r*.18} {r*.28} 0", "none", INK, max(2, r * .09))
        else:
            b += path(f"M{ex-r*.14} {y-r*.1} q{r*.14} {r*.16} {r*.28} 0", "none", INK, max(2, r * .09))
        b += circ(x + d * r * .6, y + r * .28, r * .15, "#f08878", op(.55))
    if smile > 0:
        b += path(f"M{x-r*.28} {y+r*.34} q{r*.28} {r*.28} {r*.56} 0", "none", "#9a3a30", max(2, r * .09))
    elif smile < 0:
        b += path(f"M{x-r*.24} {y+r*.5} q{r*.24} {-r*.2} {r*.48} 0", "none", "#9a3a30", max(2, r * .09))
    else:
        b += ell(x, y + r * .48, r * .13, r * .16, "#9a3a30")
    return b


def limb(d, col, w=20): return path(d, "none", col, w)


def misha(x, y, s=1.0, arm="down", eyes="open", smile=1):
    """A small boy in a blue Russian blouse; (x, y) at his feet."""
    b = limb("M-20 -80 L-24 -14", "#4a5a8a", 30) + limb("M20 -80 L24 -14", "#4a5a8a", 30) + ell(-28, -10, 26, 13, BROWN) + ell(30, -10, 26, 13, BROWN)
    arms = {"down": ["M-34 -160 L-56 -100", "M34 -160 L56 -100"], "up": ["M-34 -160 L-70 -210", "M34 -160 L72 -212"],
            "point": ["M-34 -160 L-52 -102", "M34 -162 L96 -178"], "bow": ["M-34 -160 L-10 -112", "M34 -160 L10 -112"]}[arm]
    b += "".join(limb(a, "#5a92d8", 24) + circ(float(a.split()[-2][1:]), float(a.split()[-1]), 13, SKIN) for a in arms)
    b += path("M-42 -168 Q0 -196 42 -168 L52 -72 Q0 -58 -52 -72 Z", "#6aa4e6") + limb("M-47 -106 Q0 -96 47 -106", CORAL, 10) + limb("M14 -176 L14 -130", "#f8f0d8", 7)
    b += circ(0, -228, 54, SKIN)
    b += path("M-58 -224 C-70 -302 66 -310 60 -222 C40 -256 20 -262 4 -250 C-18 -272 -50 -256 -58 -224 Z", "#c88a3c")
    return g(b + face(0, -222, 50, smile, eyes), x, y, s)


def papa(x, y, s=1.0, flip=1, arm="out", eyes="happy"):
    b = limb("M-24 -130 L-28 -16", "#4a4660", 34) + limb("M24 -130 L28 -16", "#4a4660", 34) + ell(-34, -10, 30, 13, "#3a2a24") + ell(38, -10, 30, 13, "#3a2a24")
    b += path("M-60 -276 Q0 -312 60 -276 L68 -118 Q0 -100 -68 -118 Z", "#3e8a7a") + path("M-18 -290 L0 -220 L18 -290 Z", "#f8f2e2") + limb("M0 -282 L0 -250", CORAL, 12)
    a = {"out": ["M-48 -264 L-60 -176", "M48 -264 L76 -212 L128 -214"], "down": ["M-48 -264 L-62 -172", "M48 -264 L62 -172"]}[arm]
    for d in a:
        ex, ey = float(d.split()[-2].lstrip("L")), float(d.split()[-1])
        b += limb(d, "#35786a", 28) + circ(ex, ey, 15, SKIN)
    b += circ(0, -348, 50, SKIN) + path("M-52 -344 C-62 -424 60 -420 52 -344 C36 -382 -20 -392 -52 -344 Z", "#6a4428")
    b += face(0, -346, 46, 1, eyes) + path("M-24 -332 Q-8 -340 0 -332 Q8 -340 24 -332", "none", "#6a4428", 8)
    return g(b, x, y, s, flip)


def mamma(x, y, s=1.0, flip=1, eyes="happy", sit=False):
    b = path("M-42 -240 Q0 -262 42 -240 C58 -150 92 -80 96 -4 Q0 20 -96 -4 C-92 -80 -58 -150 -42 -240 Z", "#c86a8a") + limb("M-44 -160 Q0 -146 44 -160", "#f8e8d8", 12)
    for d in (-1, 1):
        b += limb(f"M{d*34} -228 Q{d*66} -176 {d*26} -150", "#b85a7a", 22) + circ(d * 24, -150, 13, SKIN)
    b += circ(0, -296, 46, SKIN) + circ(0, -352, 24, "#5a3420") + path("M-48 -288 C-58 -362 56 -362 48 -288 C28 -332 -6 -340 -10 -320 C-22 -332 -40 -316 -48 -288 Z", "#5a3420")
    return g(b + face(0, -292, 42, 1, eyes), x, y, s, flip)


def bell(x, y, s=1.0, arm="down", smile=1, eyes="open", tilt=0, size_col="#b9ccd8"):
    """A bell boy: a golden head, a skirt like a little silver bell, the clapper and two round shoes."""
    b = limb("M-16 -40 L-18 -10", "#d9a62e", 12) + limb("M16 -40 L18 -10", "#d9a62e", 12) + ell(-22, -7, 18, 10, "#7a8aa0") + ell(24, -7, 18, 10, "#7a8aa0")
    arms = {"down": ["M-34 -110 L-58 -76", "M34 -110 L58 -76"], "beck": ["M-34 -110 L-56 -74", "M34 -114 L70 -168"],
            "up": ["M-34 -114 L-68 -166", "M34 -114 L68 -166"]}[arm]
    for a in arms:
        b += limb(a, "#e6b83c", 12) + circ(float(a.split()[-2][1:]), float(a.split()[-1]), 10, "#f4cf5a")
    b += circ(0, -40, 13, "#d9a62e")
    b += path("M-28 -128 Q0 -146 28 -128 C34 -90 44 -70 66 -50 Q0 -26 -66 -50 C-44 -70 -34 -90 -28 -128 Z", size_col) + path("M-60 -52 Q0 -32 60 -52", "none", "#eef6fa", 8) + path("M-16 -122 Q-24 -90 -36 -68", "none", "#eef6fa", 7, op(.8))
    b += circ(0, -172, 44, "#ffd766") + path("M-44 -182 C-40 -232 40 -232 44 -182 Q0 -204 -44 -182 Z", "#e8a92e") + circ(0, -222, 11, "#e8a92e")
    return g(b + face(0, -168, 40, smile, eyes), x, y, s, 1, f'data-t="{tilt}"') if not tilt else f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})">{b + face(0, -168, 40, smile, eyes)}</g>'


def hammer(x, y, s=1.0, flip=1, lean=18):
    """An uncle hammer: thin legs, a wooden hammer for a head, a very long nose."""
    b = limb("M-10 -86 L-26 -8", "#3f4660", 9) + limb("M10 -86 L22 -8", "#3f4660", 9) + ell(-30, -6, 18, 8, "#3a2a24") + ell(30, -6, 18, 8, "#3a2a24")
    top = path("M-24 -170 Q0 -186 24 -170 L30 -84 Q0 -72 -30 -84 Z", "#8a6aa8") + "".join(circ(0, -148 + i * 22, 5, SUN) for i in range(3))
    top += limb("M16 -154 L62 -128", "#7a5a98", 12) + circ(64, -127, 9, SKIN) + rect(-10, -196, 20, 30, "#c9945a", 6)
    top += rect(-52, -266, 104, 74, "#d9a466", 22) + rect(-40, -266, 14, 74, "#a9784a") + rect(28, -266, 14, 74, "#a9784a")
    top += path("M20 -232 Q98 -236 118 -214 Q94 -204 20 -212 Z", "#e8b87e")
    top += circ(-6, -238, 6, INK) + circ(20, -238, 6, INK) + line(-18, -254, 0, -248, "#5a3a22", 6) + line(14, -248, 32, -254, "#5a3a22", 6) + path("M-8 -204 q14 8 28 0", "none", "#7a3a2a", 5)
    return g(b + f'<g transform="rotate({lean} 0 -86)">{top}</g>', x, y, s, flip)


def snuffbox(x, y, s=1.0, open_=False, door=False):
    """(x, y): the middle of its foot. 320 wide; the little golden town stands on the lid."""
    b = ""
    if open_:
        b += path("M-160 -104 L-138 -250 L138 -250 L160 -104 Z", "#8a4e2a") + path("M-140 -116 L-122 -232 L122 -232 L140 -116 Z", "#ffd98a")
        b += town(0, -132, .34)
    b += rect(-160, -110, 320, 110, "#9a5a30", 26) + "".join(ell(a, c, d, d * .6, "#5a2e1a", op(.55)) for a, c, d in ((-110, -70, 26), (-30, -30, 34), (60, -80, 22), (120, -34, 28), (-70, -92, 14), (20, -62, 16)))
    b += rect(-160, -116, 320, 18, GOLD, 9) + rect(-160, -12, 320, 12, GOLD, 6)
    if not open_:
        b += town(0, -116, .52)
    if door:
        b += path("M-26 -12 L-26 -60 C-26 -92 26 -92 26 -60 L26 -12 Z", "#ffe8a8") + path("M-26 -12 L-26 -60 C-26 -76 -20 -84 -12 -87 L-12 -16 Z", GOLD)
    return g(b, x, y, s)


def tree(x, y, s=1.0):
    b = rect(-7, -70, 14, 70, "#d9a62e", 4) + circ(0, -100, 44, "#e8bc46")
    r = R(int(abs(x)) + 3)
    return g(b + "".join(ell(r.uniform(-32, 32), -100 + r.uniform(-32, 30), 9, 5, "#eef4f6", f'transform="rotate(0)"') for _ in range(14)), x, y, s)


def goldhouse(x, y, s=1.0, col="#f0c450", roof="#e09a3a"):
    b = rect(-44, -90, 88, 90, col, 8) + path("M-56 -86 Q0 -166 56 -86 Z", roof) + circ(0, -130, 7, SUN)
    b += path("M-13 0 L-13 -34 C-13 -52 13 -52 13 -34 L13 0 Z", "#8a5a2a") + circ(-23, -66, 10, "#fff6d0") + circ(23, -66, 10, "#fff6d0")
    return g(b, x, y, s)


def tower(x, y, s=1.0, col="#f4ce5e"):
    b = rect(-24, -170, 48, 170, col, 6) + path("M-34 -166 Q-6 -200 0 -240 Q6 -200 34 -166 Z", "#e09a3a") + circ(0, -244, 7, SUN)
    b += "".join(path(f"M-9 {a} L-9 {a-18} C-9 {a-30} 9 {a-30} 9 {a-18} L9 {a} Z", "#fff6d0") for a in (-120, -60))
    return g(b, x, y, s)


def town(x, y, s=1.0):
    b = circ(150, -170, 46, SUN) + "".join(line(150 + 54 * math.cos(a), -170 + 54 * math.sin(a), 150 + 120 * math.cos(a), -170 + 120 * math.sin(a), "#f49ab0", 9) for a in [math.pi * k / 8 for k in range(8, 17)])
    b += tree(-230, 0, .9) + tree(232, 0, .8) + tower(-150, 0, .9) + goldhouse(-70, 0, .9) + tree(-6, 0, .6) + goldhouse(50, 0, .66) + tower(120, 0, .7) + goldhouse(182, 0, .48)
    b += rect(-40, -60, 14, 60, "#e8bc46") + rect(8, -60, 14, 60, "#e8bc46") + path("M-44 -56 Q-9 -96 26 -56", "none", "#e8bc46", 14)
    return g(b, x, y, s)


def parlour(wall="#f7d9c4", floor="#c89064"):
    b = rect(0, 0, W, 660, wall) + "".join(rect(x, 0, 26, 500, "#fbe8d4", 0, op(.75)) for x in range(40, W, 130)) + rect(0, 500, W, 160, "#e8b89a") + rect(0, 494, W, 14, "#c8845e")
    b += rect(0, 656, W, H - 656, floor) + "".join(line(k * 110, 660, k * 140 - 220, H, "#b07a50", 3) for k in range(-1, 18))
    return b + ell(800, 830, 560, 80, "#e88a78", op(.75)) + ell(800, 830, 430, 56, "#f6c890", op(.8))


def wind(x, y, w=240, h=280):
    return window(x, y, w, h, SKY) + path(f"M{x-20} {y-24} Q{x+40} {y+h*.4} {x-6} {y+h} L{x-40} {y+h} L{x-40} {y-24} Z", CORAL) + path(f"M{x+w+20} {y-24} Q{x+w-40} {y+h*.4} {x+w+6} {y+h} L{x+w+40} {y+h} L{x+w+40} {y-24} Z", CORAL)


def rtable(x, y, s=1.0):
    return g(line(0, -150, 0, -10, "#8a5a34", 28) + ell(0, -8, 90, 14, "#8a5a34") + ell(0, -156, 210, 34, "#b47a48") + ell(0, -164, 210, 30, "#d29a62"), x, y, s)


def notes(seed, n, x0, x1, y0, y1):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, c = r.uniform(x0, x1), r.uniform(y0, y1), r.choice(("#8a5ab0", "#2f8a8a", "#d8604e"))
        out += ell(x, y, 13, 10, c) + line(x + 11, y, x + 11, y - 42, c, 5) + path(f"M{x+11} {y-42} q22 6 18 26", "none", c, 5)
    return out


def s_snuffbox():
    b = parlour() + wind(120, 110) + rect(1250, 130, 170, 210, GOLD, 10) + rect(1264, 144, 142, 182, MINT) + circ(1335, 210, 36, "#fbe0c0")
    b += shadow(560, 850, 120) + papa(520, 850, 1.45, arm="out") + glow(860, 560, 260, "#fff0b0", .9) + rtable(880, 850, 1.25) + snuffbox(870, 646, .8)
    b += shadow(1200, 850, 90) + misha(1200, 850, 1.45, arm="up", smile=0) + notes(5, 7, 760, 1040, 280, 420)
    return b


def s_lid():
    b = vgrad(0, 0, W, H, "#f8c8c0", "#fbe4c8", "#fff0d0") + glow(800, 380, 700, "#fff4c0", .9)
    b += ell(800, 830, 720, 90, "#c8845e", op(.5)) + snuffbox(800, 850, 2.7)
    r = R(8)
    b += "".join(circ(r.uniform(60, 1540), r.uniform(40, 380), r.uniform(4, 9), "#fffdf0") for _ in range(40))
    return b


def s_door():
    b = parlour() + rect(0, 610, W, 290, "#d29a62") + rect(0, 606, W, 14, "#a8703e")
    b += glow(1010, 640, 420, "#fff0b0", .8) + snuffbox(1000, 800, 2.5, open_=True, door=True)
    b += shadow(1010, 832, 90, "#5a2e1a") + bell(1010, 838, 1.05, arm="beck", eyes="happy")
    b += shadow(330, 846, 90) + misha(330, 846, 1.55, arm="point", smile=0) + notes(9, 6, 640, 1400, 90, 250)
    return b


def arch(cx, base, hw, hh, col):
    return path(f"M{cx-hw} {base} L{cx-hw} {base-hh*.5} C{cx-hw} {base-hh*1.17} {cx+hw} {base-hh*1.17} {cx+hw} {base-hh*.5} L{cx+hw} {base} Z", col)


def s_arches():
    b = rect(0, 0, W, H, "#f8d8b8")
    cols = ("#f4a0a8", "#ffd880", "#a8dcc0", "#c8b0ea", "#98d0ec", "#ffc090", "#fff2cc")
    for k, col in enumerate(cols):
        f = .78 ** k
        b += arch(800 + (1 - f) * 260, 660 + 240 * f, 900 * f, 1000 * f, GOLD) + arch(800 + (1 - f) * 260, 660 + 240 * f, 868 * f, 958 * f, col)
        r = R(k)
        b += "".join(circ(800 + (1 - f) * 260 + d * 830 * f, 660 + 240 * f - r.uniform(60, 420) * f, 12 * f, "#fff8e0") for d in (-1, 1, -.94, .94))
    b += shadow(560, 862, 90) + bell(820, 848, 1.5, arm="beck", eyes="happy") + misha(470, 866, 1.5, arm="down")
    return b


def s_piano():
    """Misha's lesson in distance: Mamma and the piano near by, Papa far off by the fireplace and therefore small."""
    b = parlour("#d4e8d8") + wind(90, 90, 230, 270)
    b += rect(1190, 330, 210, 180, "#b4826a", 8) + rect(1170, 306, 250, 30, "#8a5a44", 6) + rect(1228, 390, 134, 120, "#4a2e22", 30) + path("M1260 505 Q1250 440 1295 420 Q1340 450 1328 505 Z", "#ffa83a")
    b += armchair(1150, 560, .5, 1, "#8a6ab0") + papa(1150, 566, .48, arm="out") + rect(1178, 448, 44, 32, "#c8503e", 4)
    b += rect(470, 500, 330, 190, "#7a4428", 20) + rect(440, 660, 390, 40, "#f8f2e2", 6) + "".join(rect(456 + i * 26, 660, 11, 24, INK) for i in range(14))
    b += line(470, 690, 470, 850, "#5a2e1a", 26) + line(800, 690, 800, 850, "#5a2e1a", 26) + rect(590, 440, 100, 70, "#fbf6ea", 6)
    b += shadow(330, 870, 110) + mamma(330, 860, 1.4)
    b += shadow(990, 866, 90) + misha(990, 866, 1.35, arm="point", smile=0)
    return b


def pearl_town(gy=600):
    b = rect(0, 0, W, gy, "#e8a860")
    r = R(31)
    b += "".join(ell(r.uniform(0, W), r.uniform(0, gy - 60), r.uniform(40, 130), r.uniform(24, 64), r.choice(("#f4c47c", "#d48a4a", "#f8d494", "#c87a42")), op(.6)) for _ in range(90))
    for i, x in enumerate((150, 420, 1180, 1450)):
        col = ("#c4d8e4", "#b4cadc", "#cfe0ea", "#bcd0e0")[i]
        b += rect(x - 105, gy - 200, 210, 200, col, 20) + line(x - 76, gy - 180, x - 76, gy - 20, "#eef6fa", 14)
        shell = ("#f49ab0", "#8cc8e0", "#c0a8ea", "#98d4b0")[i]
        b += path(f"M{x-125} {gy-192} C{x-120} {gy-350} {x+120} {gy-350} {x+125} {gy-192} Q{x} {gy-222} {x-125} {gy-192} Z", shell)
        b += "".join(path(f"M{x} {gy-310} Q{x+d*44} {gy-270} {x+d*96} {gy-206}", "none", "#fff4f0", 6, op(.8)) for d in (-1, -.45, .45, 1))
        b += path(f"M{x-34} {gy} L{x-34} {gy-80} C{x-34} {gy-134} {x+34} {gy-134} {x+34} {gy-80} L{x+34} {gy} Z", "#7a5a6a")
    b += rect(0, gy - 4, W, H - gy + 4, "#f2ecf4")
    for row in range(8):
        y = gy + 20 + row * 40
        for k in range(-1, 16):
            b += ell(k * 120 + (row % 2) * 60, y, 54, 15, ("#dceaf4", "#f6dcea", "#e6f2e4", "#fdf4dc")[(k + row) % 4])
    return b


def sunface(x, y, r):
    return glow(x, y, r * 2.8, "#fff0a0", .9) + "".join(line(x + r * 1.2 * math.cos(a), y + r * 1.2 * math.sin(a), x + r * 1.55 * math.cos(a), y + r * 1.55 * math.sin(a), SUN, 12) for a in [k * math.pi / 6 for k in range(12)]) + circ(x, y, r, SUN) + face(x, y, r, 1, "happy")


def s_town():
    b = pearl_town() + sunface(800, 170, 70)
    b += bell(150, 600, .55, eyes="happy") + bell(420, 600, .5) + bell(1180, 600, .5, arm="up") + bell(1450, 600, .55)
    b += shadow(620, 840, 100) + misha(620, 840, 1.5, arm="up", eyes="happy")
    for x, y, s, a, c in ((900, 830, 1.35, "beck", "#b9ccd8"), (1120, 800, 1.0, "up", "#e4c0cc"), (1290, 850, .85, "down", "#c0dcc8"), (1420, 800, .65, "up", "#d4c8ec"), (300, 830, .9, "up", "#f0d8a0")):
        b += shadow(x, y, 60 * s) + bell(x, y, s, arm=a, eyes="happy", size_col=c)
    return b


def taps(x, y):
    return path(f"M{x-34} {y-20} l-26 -20 M{x} {y-34} l0 -30 M{x+34} {y-20} l26 -20", "none", "#d8604e", 9)


def s_hammers():
    b = pearl_town(560)
    b += shadow(330, 830, 70) + hammer(280, 830, 1.5, 1, 20) + bell(500, 830, 1.0, smile=-1, eyes="shut", size_col="#c0dcc8") + taps(505, 580)
    b += shadow(760, 800, 60) + hammer(720, 800, 1.15, 1, 16) + bell(880, 805, .72, smile=-1, eyes="shut", size_col="#e4c0cc") + taps(882, 620)
    b += shadow(1420, 840, 90) + misha(1420, 840, 1.45, arm="point", smile=-1) + shadow(1110, 840, 60) + hammer(1110, 840, 1.3, 1, -4)
    return b


def roller(x, y, s=1.0):
    """Mr. Roller: a golden cylinder full of little pins and hooks, lying on his sofa in a dressing gown, face upwards."""
    b = rect(-270, -130, 540, 130, "#d8b04a", 62)
    r = R(17)
    b += "".join(line(a := r.uniform(-240, 240), c := r.uniform(-118, -30), a + 4, c - 24, "#8a6a2a", 6) + circ(a + 4, c - 26, 6, "#fff0b0") for _ in range(44))
    b += path("M-130 -130 L170 -130 Q236 -66 170 0 L-130 0 Q-100 -66 -130 -130 Z", "#7a8ad0") + path("M-60 -130 L-10 -40 L40 -130 Z", "#f8f0e0")
    b += limb("M-20 -40 Q60 -10 150 -34", "#f0c450", 18) + limb("M80 -130 L80 0", "#6272b8", 8)
    b += circ(-300, -108, 74, "#ffdc80") + face(-300, -100, 66, 1, "shut") + path("M-372 -130 C-362 -212 -260 -214 -232 -146 Q-300 -176 -372 -130 Z", "#d8604e") + circ(-236, -196, 16, "#fff4e0") + path("M-290 -182 Q-262 -204 -238 -196", "none", "#d8604e", 16)
    return g(b, x, y, s)


def s_roller():
    b = parlour("#c8d8f0", "#c8a0b8")
    b += rect(400, 360, 920, 260, "#5aa890", 60) + "".join(circ(x, 440, 9, "#3f8a74") for x in range(520, 1240, 120)) + rect(360, 560, 1000, 160, "#6ab8a0", 40)
    b += line(420, 716, 400, 790, "#8a5a34", 30) + line(1300, 716, 1320, 790, "#8a5a34", 30)
    b += roller(940, 575, 1.15)
    b += shadow(200, 860, 90) + misha(200, 860, 1.4, arm="point") + text(470, 230, "Z z z", 80, "#6a5aa0", 'font-weight="700"')
    return b


def spring(x, y, s=1.0):
    """Princess Spring: a silver coil with a little head and a crown."""
    d = "M0 0 " + " ".join(f"C{150-i*9} {-14-i*44} {-150+i*9} {-14-i*44-10} 0 {-44-i*44}" for i in range(6))
    b = path(d, "none", "#7a9ab0", 30) + path(d, "none", "#d8e8f0", 14)
    hy = -328
    b += path(f"M-66 {hy+6} C-80 {hy-70} 80 {hy-70} 66 {hy+6} L84 {hy+70} L-84 {hy+70} Z", "#e89a3c") + circ(0, hy, 56, SKIN)
    b += path(f"M-56 {hy-8} C-50 {hy-66} 50 {hy-66} 56 {hy-8} Q10 {hy-44} -56 {hy-8} Z", "#e89a3c") + face(0, hy + 4, 50, 1, "happy")
    b += path(f"M-38 {hy-46} L-44 {hy-100} L-18 {hy-72} L0 {hy-112} L18 {hy-72} L44 {hy-100} L38 {hy-46} Z", SUN) + circ(0, hy - 70, 8, CORAL)
    return g(b, x, y, s)


def s_spring():
    b = rect(0, 0, W, 700, "#d8c8ee") + glow(1000, 420, 560, "#fff4d0", .9) + rect(0, 700, W, 200, "#f2ecf4")
    b += "".join(ell(k * 140 + (row % 2) * 70, 730 + row * 50, 60, 17, ("#dceaf4", "#f6dcea", "#fdf4dc")[(k + row) % 3]) for row in range(4) for k in range(13))
    b += line(660, 800, 660, 200, GOLD, 22) + line(1340, 800, 1340, 200, GOLD, 22)
    b += path("M580 220 Q1000 -90 1420 220 Z", "#f4c24e") + "".join(path(f"M{580+i*105} 218 q52 70 105 0 Z", ("#ee7a68", "#f4c24e")[i % 2]) for i in range(8)) + "".join(circ(632 + i * 105, 262, 13, "#fffaf0") for i in range(8))
    b += line(1000, 66, 1000, 16, "#8a6a2a", 8) + poly([(1004, 16), (1076, 34), (1004, 52)], CORAL)
    b += ell(1000, 800, 250, 40, "#e8a0b0") + spring(1000, 790, 1.15)
    b += shadow(300, 850, 90) + misha(300, 850, 1.45, arm="point", smile=0) + notes(12, 8, 1420, 1560, 300, 640) + notes(13, 4, 430, 600, 300, 520)
    return b


def s_wake():
    b = parlour("#fbe4b8") + wind(670, 80, 250, 270)
    b += shadow(330, 850, 110) + mamma(330, 850, 1.35) + shadow(1290, 850, 110) + papa(1290, 850, 1.35, -1, arm="down")
    b += armchair(720, 850, 1.45, 1, "#8a6ab0") + misha(740, 838, 1.35, arm="up", smile=0) + rtable(1000, 860, .9) + snuffbox(1000, 710, .62)
    return b


PICTURES = {"1_snuffbox": s_snuffbox, "2_lid": s_lid, "3_door": s_door, "4_arches": s_arches, "5_piano": s_piano,
            "6_town": s_town, "7_hammers": s_hammers, "8_roller": s_roller, "9_spring": s_spring, "10_wake": s_wake}


def cover(lines, author, sub, size):
    art = glow(1500, 2150, 800, "#fff0b0", .9) + snuffbox(1500, 2620, 4.2) + misha(440, 2760, 3.3, arm="point", eyes="happy") + bell(2560, 2740, 3.3, arm="up", eyes="happy")
    return cover_frame(lines, author, sub, size, art, ("#35638a", "#f4b8a8"), "#d99a6a", light="#fff0c0")


if __name__ == "__main__":
    write(PICTURES, {"cover": lambda: cover("The Little Town|in the Snuffbox", "VLADIMIR ODOEVSKY", "A TALE · 1834", 270),
                     "cover_ru": lambda: cover("Городок|в табакерке", "ВЛАДИМИР ОДОЕВСКИЙ", "СКАЗКА · 1834", 310)})
