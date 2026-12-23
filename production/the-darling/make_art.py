#!/usr/bin/env python3
"""The illustrations of The Darling: art/*.svg (1600x900) and the two covers (3000x3000). A provincial town of the 1890s: one yard, one porch,
one black cat, and a woman whose dress changes colour with the person she loves. Run in this folder."""
import math, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artkit import *
from artkit import _ids

INK, CREAM, GOLD = "#1c141a", "#f3e9d2", "#c79a4a"
SKIN, SKIN_Y, HAIR, BLUSH = "#f2c7a4", "#e4c47c", "#5a3424", "#e0766a"
ROSE, MOURN, SILK, GREY, LILAC = "#d76f7e", "#231f2a", "#37507e", "#7d7784", "#8d6a9c"
WOOD, WOOD_D, WOOD_L = "#8a5a36", "#573721", "#c08a52"


# ---------------------------------------------------------------- people (feet at 0,0; facing right)
def head(cx, cy, skin=SKIN, mood="calm", look=6, blush=True):
    b = circ(cx, cy, 34, skin)
    ex = cx + look
    if mood == "closed":
        b += path(f"M{ex-16} {cy-3} q6 6 12 0 M{ex+8} {cy-3} q6 6 12 0", "none", INK, 3)
    else:
        r = 5.2 if mood == "fear" else 3.8
        b += circ(ex - 10, cy - 3, r, INK) + circ(ex + 13, cy - 3, r, INK)
    if mood in ("sad", "fear", "despair"):
        b += path(f"M{ex-18} {cy-12} l14 -7 M{ex+21} {cy-12} l-14 -7", "none", HAIR, 3)
    if mood in ("smile", "closed"):
        b += path(f"M{ex-8} {cy+14} q11 10 22 0", "none", "#a8473c", 4)
    elif mood in ("sad", "despair"):
        b += path(f"M{ex-7} {cy+19} q10 -9 20 0", "none", "#8a3c36", 4)
    elif mood == "fear":
        b += ell(ex + 3, cy + 17, 6, 8, "#6a2a2a")
    else:
        b += path(f"M{ex-5} {cy+16} q8 3 16 0", "none", "#8a3c36", 3.5)
    if blush:
        b += ell(ex - 17, cy + 9, 8, 5, BLUSH, op(.5)) + ell(ex + 20, cy + 9, 8, 5, BLUSH, op(.5))
    return b


def arm(d, col, w=25, hand=SKIN):
    end = d.split()[-2:]
    hx, hy = float(end[0].lstrip("LQC")), float(end[1])
    return path(d, "none", col, w) + circ(hx, hy, w * .46, hand)


def olenka(x, y, s=1.0, flip=1, dress=ROSE, mood="smile", pose="stand", weepers=False, hair=HAIR, thin=False, apron=False, shawl=None):
    """pose: stand, sit (on a step or chair, seat 100 above the feet), clasp, hold (hands forward), cheeks, akimbo, reach."""
    k = .8 if thin else 1.0
    sit = pose == "sit"
    dy = 62 if sit else 0
    b = ""
    if sit:
        b += path(f"M{-52*k:.0f} -112 L{50*k:.0f} -112 Q96 -108 102 -80 L{98} 0 L20 0 L22 -66 L{-52*k:.0f} -66 Z", dress)
        b += ell(78, 0, 22, 8, INK)
    else:
        b += path(f"M{-34*k:.0f} -160 L{34*k:.0f} -160 C{52*k:.0f} -110 {70*k:.0f} -50 {80*k:.0f} 0 L{-80*k:.0f} 0 C{-68*k:.0f} -50 {-50*k:.0f} -110 {-34*k:.0f} -160 Z", dress)
        b += path(f"M{-74*k:.0f} -22 Q0 -10 {74*k:.0f} -22", "none", "#000", 3, op(.22))
    u = f'<g transform="translate(0 {dy})">'
    u += path(f"M{-40*k:.0f} -232 C{-14*k:.0f} -254 {18*k:.0f} -254 {42*k:.0f} -232 C{56*k:.0f} -206 {42*k:.0f} -184 {34*k:.0f} -156 L{-34*k:.0f} -156 C{-42*k:.0f} -184 {-54*k:.0f} -206 {-40*k:.0f} -232 Z", dress)
    u += rect(-35 * k, -166, 70 * k, 10, "#000", 3, op(.3))
    if apron:
        u += path("M-22 -156 L22 -156 L34 -70 L-34 -70 Z", CREAM, e=op(.9))
    u += rect(-11, -262, 22, 26, SKIN) + circ(7, -243, 2.4, INK)
    if shawl:
        u += path(f"M-46 -232 Q0 -196 48 -232 L52 -196 Q22 -176 6 -146 Q-18 -184 -52 -196 Z", shawl)
    else:
        u += path("M-18 -243 Q0 -226 18 -243", "none", CREAM, 7)
    u += circ(-30, -312, 22, hair) + circ(-3, -297, 39, hair)
    u += head(2, -284, mood=mood)
    u += path("M-35 -288 C-40 -332 26 -340 37 -297 C16 -310 6 -318 -6 -316 C-12 -300 -24 -290 -35 -288 Z", hair)
    if weepers:
        u += path("M-18 -243 Q0 -226 18 -243", "none", "#fff", 9)
    A = {"stand": ("M-36 -222 C-56 -190 -56 -160 -48 -128", "M36 -222 C56 -190 56 -160 48 -128"),
         "sit": ("M-36 -222 C-52 -184 -30 -160 14 -158", "M36 -222 C58 -190 54 -170 40 -156"),
         "clasp": ("M-36 -222 C-60 -180 -30 -158 4 -170", "M36 -222 C60 -180 34 -160 10 -170"),
         "hold": ("M-36 -222 C-40 -180 0 -166 54 -188", "M36 -222 C50 -186 56 -180 70 -194"),
         "cheeks": ("M-36 -222 C-80 -196 -66 -230 -36 -276", "M36 -222 C82 -196 70 -230 42 -276"),
         "akimbo": ("M-36 -222 L-72 -186 L-34 -160", "M36 -222 L72 -186 L34 -160"),
         "reach": ("M-36 -222 C-56 -190 -54 -168 -44 -140", "M36 -222 C70 -196 94 -184 124 -176")}[pose]
    cuffs = "".join(arm(a, dress) for a in A)
    u += cuffs
    if weepers:
        u += "".join(path(a, "none", "#fff", 28, 'stroke-dasharray="0 56 7 400"') for a in A)
    return g(b + u + "</g>", x, y, s, flip)


def man(x, y, s=1.0, flip=1, coat="#34303c", trousers="#26222c", skin=SKIN, hair=HAIR, mood="calm", pose="stand", build=1.0, beard=None,
        moustache=None, hat=None, vest=None, uniform=False, temples=False):
    """pose: stand, up (both hands thrown up), talk, sit, hold, hat."""
    k = build
    sit = pose.startswith("sit")
    dy = 62 if sit else 0
    b = ""
    if sit:
        b += path(f"M-20 -100 L72 -100 L72 -10", "none", trousers, 34) + ell(86, -4, 28, 9, INK)
    else:
        b += path("M-18 -120 L-24 -8", "none", trousers, 30 * min(k, 1.15)) + path("M18 -120 L26 -8", "none", trousers, 30 * min(k, 1.15))
        b += ell(-18, -4, 26, 9, INK) + ell(36, -4, 26, 9, INK)
    u = f'<g transform="translate(0 {dy})">'
    u += path(f"M{-38*k:.0f} -236 C{-16*k:.0f} -250 {18*k:.0f} -250 {40*k:.0f} -236 L{46*k:.0f} -104 L{-46*k:.0f} -104 Z", coat)
    if vest:
        u += path(f"M{-16*k:.0f} -240 L{18*k:.0f} -240 L{24*k:.0f} -128 L{2*k:.0f} -112 L{-22*k:.0f} -128 Z", vest)
        u += path(f"M{-18*k:.0f} -158 Q4 -132 {22*k:.0f} -160", "none", GOLD, 4) + "".join(circ(1, yy, 3, GOLD) for yy in (-206, -188, -170))
    if uniform:
        u += "".join(circ(2, yy, 4.5, GOLD) for yy in (-214, -190, -166, -142)) + rect(-48 * k, -240, 28, 12, GOLD, 4) + rect(22 * k, -240, 28, 12, GOLD, 4) + rect(-44 * k, -128, 88 * k, 10, "#1a1210")
    u += rect(-10, -262, 20, 24, skin)
    u += path("M-18 -246 L0 -228 L18 -246", "none", CREAM if not uniform else "#a8352a", 7)
    u += circ(-4, -292, 36, hair) + head(2, -284, skin, mood, blush=False)
    u += path("M-35 -288 C-40 -334 28 -336 36 -300 C14 -312 -16 -310 -24 -290 Z", hair)
    if temples:
        u += path("M-30 -296 q4 22 22 18", "none", hair, 8) + path("M37 -300 q4 20 -10 24", "none", hair, 8)
    if beard:
        u += path("M-24 -276 C-26 -226 0 -214 10 -214 C34 -222 42 -250 38 -276 C28 -258 18 -262 9 -266 C0 -262 -12 -256 -24 -276 Z", beard) + path("M-2 -266 q11 -6 22 0", "none", beard, 7)
    if moustache:
        u += path("M-10 -265 Q4 -278 11 -270 Q18 -278 32 -265", "none", moustache, 6)
    if hat == "straw":
        u += ell(2, -314, 60, 12, "#e3c47e") + path("M-28 -316 L-24 -350 Q2 -360 30 -350 L34 -316 Z", "#e8cc88") + rect(-27, -327, 60, 9, "#5a3424")
    elif hat == "cap":
        u += path("M-34 -306 C-30 -340 36 -344 40 -310 Z", coat) + rect(-34, -314, 74, 10, "#a8352a") + path("M20 -306 L58 -300 L34 -296 Z", INK)
    elif hat == "felt":
        u += ell(2, -314, 52, 10, "#4a4048") + path("M-28 -316 Q-30 -356 2 -352 Q34 -356 32 -316 Z", "#4a4048")
    A = {"stand": ("M-36 -226 C-52 -190 -54 -160 -48 -128", "M36 -226 C52 -190 54 -160 48 -128"),
         "up": ("M-36 -226 L-92 -262 L-82 -352", "M36 -226 L94 -262 L88 -354"),
         "talk": ("M-36 -226 L-60 -168 L-30 -150", "M36 -226 L86 -196 L118 -244"),
         "sit": ("M-36 -226 C-50 -180 -20 -160 40 -162", "M36 -226 C60 -190 70 -180 82 -176"),
         "sitpaper": ("M-36 -226 C-40 -170 10 -160 64 -178", "M36 -226 C60 -200 80 -196 104 -208"),
         "hold": ("M-36 -226 C-40 -180 0 -170 52 -184", "M36 -226 C50 -190 56 -184 70 -192"),
         "hat": ("M-36 -226 C-52 -190 -54 -160 -48 -128", "M36 -226 L70 -182 L28 -166")}[pose]
    u += "".join(arm(a, coat, 24 * min(max(k, .85), 1.15), skin) for a in A)
    return g(b + u + "</g>", x, y, s, flip)


def kukin(x, y, s=1.0, flip=1, pose="stand", mood="despair"):
    return man(x, y, s * .9, flip, coat="#5a3a2c", trousers="#6d6250", skin=SKIN_Y, hair="#2c1c14", mood=mood, pose=pose, build=.72, vest="#8a8a46", temples=True)


def pustovalov(x, y, s=1.0, flip=1, pose="stand", mood="calm", hat="straw"):
    return man(x, y, s * 1.06, flip, coat="#6a5440", trousers="#3c3230", hair="#241610", mood=mood, pose=pose, build=1.28, beard="#241610", hat=hat, vest="#efeadc")


def vet(x, y, s=1.0, flip=1, pose="stand", mood="calm", old=False, hat=None):
    if old:
        return man(x, y, s, flip, coat="#5c5e66", trousers="#3e4048", hair="#b9b6b2", mood=mood, pose=pose, moustache="#b9b6b2", hat=hat, vest="#7a746c")
    return man(x, y, s, flip, coat="#2f4a3a", trousers="#24342c", hair="#8a5a30", mood=mood, pose=pose, moustache="#7a4a24", uniform=True, hat=hat)


def sasha(x, y, s=1.0, flip=1, pose="stand", cap=True, satchel=False, mood="smile"):
    b = ""
    if pose == "run":
        b += path("M-8 -72 L-46 -34 L-70 -40", "none", "#2a3050", 22) + path("M8 -72 L40 -40 L40 -6", "none", "#2a3050", 22) + ell(50, -4, 20, 7, INK) + ell(-76, -42, 12, 18, INK)
    elif pose != "sit":
        b += path("M-14 -72 L-16 -6", "none", "#2a3050", 22) + path("M14 -72 L18 -6", "none", "#2a3050", 22) + ell(-10, -3, 20, 7, INK) + ell(26, -3, 20, 7, INK)
    if satchel:
        b += rect(-66, -148, 36, 62, "#7a4426", 8) + rect(-66, -130, 36, 6, "#4a2814")
    b += path("M-32 -148 C-12 -162 14 -162 34 -148 L38 -66 L-38 -66 Z", "#37508a")
    b += rect(-38, -90, 76, 9, "#141a30") + rect(-4, -91, 10, 11, GOLD) + "".join(circ(2, yy, 3.6, GOLD) for yy in (-138, -122, -106))
    b += circ(0, -192, 36, "#d9a85a") + head(3, -188, mood=mood) + path("M-32 -196 C-30 -232 30 -236 36 -204 C16 -214 0 -206 -32 -196 Z", "#d9a85a")
    ex = 9
    if mood != "closed":
        b += circ(ex - 10, -191, 4.4, "#2f6fb0") + circ(ex + 13, -191, 4.4, "#2f6fb0")
    if cap:
        b += path("M-48 -214 C-50 -258 50 -266 52 -218 Z", "#26345e") + rect(-38, -222, 78, 12, "#1a2442") + path("M22 -214 L66 -206 L34 -202 Z", INK) + circ(4, -226, 6, GOLD)
    A = {"stand": ("M-30 -138 C-44 -112 -44 -96 -40 -80", "M30 -138 C44 -112 44 -96 40 -80"),
         "run": ("M-30 -138 L-62 -120 L-72 -94", "M30 -138 L68 -128 L96 -142"),
         "sit": ("M-30 -138 C-40 -104 -10 -96 30 -100", "M30 -138 C52 -112 52 -104 46 -98"),
         "reach": ("M-30 -138 C-44 -112 -44 -96 -40 -80", "M30 -138 C48 -126 58 -118 72 -120")}[pose]
    b += "".join(arm(a, "#37508a", 19) for a in A)
    return g(b, x, y, s, flip)


def cat(x, y, s=1.0, flip=1, pose="sit", col="#17121a"):
    """pose: sit, walk (tail up), curl (asleep)."""
    if pose == "curl":
        b = ell(0, -30, 66, 32, col) + circ(46, -34, 25, col) + path("M30 -52 L34 -74 L48 -56 Z M54 -58 L70 -72 L70 -48 Z", col)
        b += path("M-58 -22 C-70 10 10 14 48 -4", "none", col, 15) + path("M38 -34 q7 6 14 0 M58 -34 q5 5 10 0", "none", "#d8c46a", 2.5)
        return g(b, x, y, s, flip)
    if pose == "walk":
        b = ell(-4, -40, 52, 22, col) + "".join(line(a, -34, c, 0, col, 12) for a, c in ((-38, -48), (-20, -14), (22, 18), (40, 52)))
        b += path("M-50 -48 C-84 -62 -80 -110 -60 -118", "none", col, 13)
        hx, hy = 50, -64
    else:
        b = path("M-30 0 C-40 -40 -14 -78 12 -76 C34 -74 36 -30 28 0 Z", col) + path("M-24 -6 C-70 2 -76 -34 -56 -46", "none", col, 13)
        hx, hy = 12, -88
    b += circ(hx, hy, 25, col) + path(f"M{hx-23} {hy-10} L{hx-20} {hy-38} L{hx-4} {hy-22} Z M{hx+23} {hy-10} L{hx+22} {hy-38} L{hx+5} {hy-22} Z", col)
    b += ell(hx - 9, hy - 3, 5, 6, "#e2c75a") + ell(hx + 10, hy - 3, 5, 6, "#e2c75a") + circ(hx - 9, hy - 3, 2.4, INK) + circ(hx + 10, hy - 3, 2.4, INK)
    b += path(f"M{hx-6} {hy+9} l-30 -3 M{hx-6} {hy+13} l-28 7 M{hx+8} {hy+9} l30 -3 M{hx+8} {hy+13} l28 7", "none", "#d9d0c4", 1.4)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- places and things
def cloud(x, y, s, col, o=1.0):
    return g(ell(0, 0, 190, 56, col) + ell(-100, 14, 110, 44, col) + ell(60, -34, 110, 62, col) + ell(130, 12, 120, 42, col) + ell(-40, -26, 90, 50, col), x, y, s, 1, op(o))


def rain(seed, n=240, o=.4, col="#cfdcf0", w=W, h=H):
    r = R(seed)
    return "".join(line(a := r.uniform(0, w + 100), c := r.uniform(-30, h), a - 14, c + r.uniform(34, 60), col, 2.2, op(o)) for _ in range(n))


def fence(y, h=150, col=WOOD_D, x0=0, x1=W):
    out = rect(x0, y - h * .7, x1 - x0, 12, col) + rect(x0, y - h * .25, x1 - x0, 12, col)
    for x in range(int(x0), int(x1), 44):
        out += poly([(x, y), (x, y - h + 14), (x + 15, y - h), (x + 30, y - h + 14), (x + 30, y)], col)
    return out


def window(x, y, w, h, glass="#ffd68a", frame=CREAM, inner="", shutters=None):
    i = f"c{x}{y}{w}".replace(".", "").replace("-", "m")
    b = rect(x - 10, y - 10, w + 20, h + 20, frame, 4) + f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
    b += f'<g clip-path="url(#{i})">' + rect(x, y, w, h, glass) + inner + "</g>"
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 7) + line(x, y + h * .34, x + w, y + h * .34, frame, 7) + rect(x - 22, y + h + 8, w + 44, 16, frame, 3)
    if shutters:
        for sx in (x - 16 - w * .36, x + w + 16):
            b += rect(sx, y - 8, w * .36, h + 16, shutters, 3) + "".join(line(sx + 8, yy, sx + w * .36 - 8, yy, "#000", 3, op(.25)) for yy in range(int(y) + 14, int(y + h), 24))
    return b


def curtains(x, y, w, h, col):
    return (path(f"M{x} {y} L{x+w*.34} {y} C{x+w*.26} {y+h*.4} {x+w*.06} {y+h*.5} {x+w*.14} {y+h} L{x} {y+h} Z", col)
            + path(f"M{x+w} {y} L{x+w*.66} {y} C{x+w*.74} {y+h*.4} {x+w*.94} {y+h*.5} {x+w*.86} {y+h} L{x+w} {y+h} Z", col))


def house(x, y, s=1.0, wall="#c9a36c", roof="#7c4034", lit=False, old=False, snow=False):
    """The one-storey wooden house with a porch; (x, y) is the left foot of the wall."""
    g_ = "#ffd68a" if lit else "#4c5a74"
    b = rect(0, -250, 520, 250, wall) + "".join(line(0, yy, 520, yy, "#000", 2.5, op(.18)) for yy in range(-228, 0, 26))
    b += poly([(-30, -246), (90, -370), (430, -370), (550, -246)], roof) + rect(120, -400, 34, 60, "#6a4a40")
    if old:
        r = R(7)
        b += "".join(ell(r.uniform(70, 460), r.uniform(-340, -270), r.uniform(10, 40), r.uniform(6, 16), "#8a4a24", op(.75)) for _ in range(26))
        b += "".join(line(a := r.uniform(20, 490), c := r.uniform(-210, -30), a + 6, c + r.uniform(20, 60), "#000", 3, op(.25)) for _ in range(18))
    if snow:
        b += path("M88 -372 L432 -372 L470 -332 Q380 -352 300 -336 Q200 -360 56 -334 Z", "#eef3fb")
    for wx in (50, 190):
        b += window(wx, -180, 86, 100, g_, "#e9dcc0" if not old else "#a99c88")
    b += rect(360, -190, 90, 190, "#5e3a24", 4) + circ(434, -92, 6, GOLD)
    b += poly([(330, -200), (405, -250), (480, -200)], roof) + line(340, -202, 340, -30, WOOD, 12) + line(470, -202, 470, -30, WOOD, 12)
    b += rect(320, -34, 170, 18, WOOD_L) + rect(305, -16, 200, 18, WOOD)
    return g(b, x, y, s)


def ground(y, c1="#a88a62", c2="#6c543c"):
    return vgrad(0, y, W, H - y, c1, c2)


def samovar(x, y, s=1.0):
    b = rect(-34, -10, 68, 10, "#8a6224", 3) + rect(-14, -28, 28, 20, "#a97a2e")
    b += path("M-40 -128 C-62 -96 -56 -44 -22 -28 L22 -28 C56 -44 62 -96 40 -128 Z", "#d3a044") + ell(-18, -92, 9, 30, "#f4d68a")
    b += rect(-44, -138, 88, 12, "#b8862f", 4) + path("M-26 -138 Q0 -168 26 -138 Z", "#d3a044") + circ(0, -166, 9, "#7a4a24") + rect(-18, -196, 36, 22, "#a97a2e", 3)
    b += path("M-50 -112 q-26 6 -14 30 M50 -112 q26 6 14 30", "none", "#b8862f", 8) + path("M40 -58 L76 -56 L76 -42", "none", "#b8862f", 9)
    b += path("M-4 -210 q-14 -18 2 -34 q14 -16 -2 -34", "none", "#fff", 5, op(.45))
    return g(b, x, y, s)


def cup(x, y, s=1.0, col=CREAM):
    return g(ell(0, 0, 30, 7, col) + path("M-18 -30 L18 -30 L12 -2 L-12 -2 Z", col) + path("M17 -24 q18 2 -2 16", "none", col, 5) + line(-14, -22, 14, -22, "#b0463c", 3), x, y, s)


def table(x, y, w, top="#e8dcc4", cloth=True):
    if cloth:
        return path(f"M{x} {y} L{x+w} {y} L{x+w+26} {y+130} L{x-26} {y+130} Z", top) + rect(x - 6, y - 8, w + 12, 16, "#f6eeda", 4) + line(x - 18, y + 104, x + w + 18, y + 104, "#a8352a", 9, op(.7))
    return rect(x, y, w, 24, WOOD_L, 4) + rect(x + 26, y + 22, 24, 170, WOOD_D) + rect(x + w - 50, y + 22, 24, 170, WOOD_D)


def chair(x, y, s=1.0, flip=1, col=WOOD_D):
    return g(rect(-56, -112, 18, 112, col) + rect(-56, -250, 16, 150, col, 6) + rect(-56, -244, 60, 18, col, 6) + rect(-56, -112, 112, 16, col, 4) + rect(38, -100, 16, 100, col), x, y, s, flip)


def lamp(x, y, s=1.0):
    b = ell(0, 0, 34, 9, "#8a6224") + rect(-6, -44, 12, 44, "#b8862f") + ell(0, -48, 28, 18, "#d3a044") + path("M-16 -66 C-24 -92 -10 -100 -9 -128 L9 -128 C10 -100 24 -92 16 -66 Z", "#fff2c0")
    return glow(x, y - 90 * s, 360 * s, "#ffcf7a", .55) + g(b + path("M-52 -100 L-26 -150 L26 -150 L52 -100 Z", "#4f7a5a"), x, y, s)


def candle(x, y, s=1.0):
    b = ell(0, 0, 28, 8, "#b8862f") + rect(-8, -76, 16, 76, CREAM) + path("M0 -112 C-14 -94 -8 -80 0 -80 C8 -80 14 -94 0 -112 Z", "#ffb23e") + circ(0, -90, 5, "#fff2c0")
    return glow(x, y - 90 * s, 240 * s, "#ffbe66", .5) + g(b, x, y, s)


def wallroom(c1="#7a4a42", c2="#4c2c2c", floor=700, stripe="#e8c08a"):
    return (vgrad(0, 0, W, floor, c1, c2) + "".join(rect(x, 0, 12, floor, stripe, 0, op(.09)) for x in range(30, W, 76))
            + vgrad(0, floor, W, H - floor, "#7a5030", "#3a2416") + "".join(line(0, yy, W, yy, "#000", 3, op(.25)) for yy in range(floor + 30, H, 54)) + rect(0, floor - 14, W, 18, "#3a2018"))


def icon(x, y, s=1.0):
    b = rect(-50, -70, 100, 130, "#b8862f", 6) + rect(-38, -58, 76, 106, "#5a2420") + circ(0, -20, 24, "#d3a044") + circ(0, -18, 13, "#e9c39a") + path("M-24 34 Q0 -14 24 34 Z", "#2c3a5a")
    b += line(0, 66, 0, 92, GOLD, 3) + ell(0, 102, 15, 11, "#a8352a") + circ(0, 88, 5, "#ffd36a")
    return glow(x, y + 80 * s, 120 * s, "#ff9a45", .35) + g(b, x, y, s)


def sign(x, y, w, text, size=46, bg="#7a2c34"):
    return rect(x - w / 2, y - size * 1.1, w, size * 1.6, bg, 8, f'stroke="{GOLD}" stroke-width="5"') + f'<text x="{x}" y="{y+4}" font-family="Lora, Georgia, serif" font-weight="700" font-size="{size}" letter-spacing="6" text-anchor="middle" fill="{CREAM}">{text}</text>'


def lanterns(x0, x1, y, sag=50, n=9):
    out = path(f"M{x0} {y} Q{(x0+x1)/2} {y+sag*2} {x1} {y}", "none", "#1c141a", 3)
    for i in range(n):
        t = (i + .5) / n
        x, yy = x0 + (x1 - x0) * t, y + 4 * sag * t * (1 - t)
        c = ("#ff8a4a", "#ffd25a", "#e85a6a")[i % 3]
        out += glow(x, yy + 22, 54, c, .55) + ell(x, yy + 22, 15, 21, c)
    return out


def rocket(x, y, r, col, seed):
    rr = R(seed)
    out = glow(x, y, r * 1.5, col, .4)
    for i in range(22):
        a = i * math.tau / 22 + rr.uniform(-.1, .1)
        k = rr.uniform(.65, 1.05)
        out += line(x + math.cos(a) * r * .3, y + math.sin(a) * r * .3, x + math.cos(a) * r * k, y + math.sin(a) * r * k, col, 4) + circ(x + math.cos(a) * r * (k + .1), y + math.sin(a) * r * (k + .1), 4, "#fff4d0")
    return out


def church(x, y, s=1.0, wall="#e8e0d0", dome="#3f7a68"):
    b = rect(-150, -190, 300, 190, wall) + rect(-60, -290, 120, 110, wall) + rect(170, -330, 90, 330, wall)
    for cx, cy, r in ((0, -300, 66), (215, -346, 46), (-110, -200, 36), (110, -200, 36)):
        b += path(f"M{cx-r} {cy} C{cx-r*1.35} {cy-r*.9} {cx-r*.2} {cy-r} {cx} {cy-r*1.7} C{cx+r*.2} {cy-r} {cx+r*1.35} {cy-r*.9} {cx+r} {cy} Z", dome)
        b += line(cx, cy - r * 1.7, cx, cy - r * 2.3, GOLD, 5) + line(cx - 12, cy - r * 2.1, cx + 12, cy - r * 2.1, GOLD, 4)
    for wx in (-100, -20, 60):
        b += path(f"M{wx} -60 L{wx} -120 Q{wx+20} -150 {wx+40} -120 L{wx+40} -60 Z", "#5a5870")
    b += path("M195 -250 Q215 -285 235 -250 L235 -230 L195 -230 Z", "#4a4660")
    return g(b, x, y, s)


def logs_stack(x, y, cols=6, rows=3, r=34):
    out = ""
    for j in range(rows):
        for i in range(cols - j):
            cx, cy = x + i * r * 2 + j * r, y - r - j * r * 1.72
            out += circ(cx, cy, r, WOOD_D) + circ(cx, cy, r - 6, WOOD_L) + circ(cx, cy, r * .5, "none", f'stroke="{WOOD}" stroke-width="3"') + circ(cx, cy, 4, WOOD_D)
    return out


def planks(x, y, w, n, seed=3):
    r = R(seed)
    return "".join(rect(x + r.uniform(-14, 14), y - (i + 1) * 19, w, 16, (WOOD_L, "#d3a468", WOOD)[i % 3], 2) for i in range(n))


# ---------------------------------------------------------------- the pictures
def storm_yard(dark=False):
    b = vgrad(0, 0, W, 640, *(("#232a44", "#4a4c66", "#8a7a74") if dark else ("#e9b878", "#f1cf98", "#f6e0b4")))
    if not dark:
        b += circ(190, 170, 62, "#fff0c0") + glow(190, 170, 260, "#ffd890", .6)
    b += cloud(1240, 150, 1.7, "#4c5270") + cloud(1500, 290, 1.4, "#3a405c") + cloud(900, 80, 1.0, "#6a6c88", .9)
    if dark:
        b += cloud(420, 110, 1.6, "#3a405c") + cloud(820, 190, 1.2, "#4c5270")
    b += tree(80, 600, 330, "#3a2c24", 4) + fence(610, 130)
    b += ground(600, "#b29066" if not dark else "#7a6450", "#6c503a")
    return b


def porch(x, y, s=1.0):
    b = rect(-170, -420, 340, 330, "#c9a36c") + "".join(line(-170, yy, 170, yy, "#000", 2.5, op(.18)) for yy in range(-396, -100, 28))
    b += rect(-70, -330, 140, 240, "#5e3a24", 4) + poly([(-230, -400), (0, -520), (230, -400)], "#7c4034")
    b += line(-196, -402, -196, -80, WOOD, 20) + line(196, -402, 196, -80, WOOD, 20)
    b += rect(-220, -100, 440, 34, WOOD_L, 3) + rect(-250, -66, 500, 34, WOOD, 3) + rect(-280, -32, 560, 34, WOOD_D, 3)
    return g(b, x, y, s)


def p01():
    b = storm_yard() + house(40, 690, .75, "#b89a78", "#6a5a50") + porch(1080, 820, 1.1)
    b += olenka(1060, 810, 1.28, -1, mood="calm", pose="sit")
    b += cat(790, 830, 1.1) + tufts(5, 700, 880, 26, "#5c6a34")
    r = R(8)
    for _ in range(9):
        x, y = r.uniform(840, 1220), r.uniform(330, 500)
        b += ell(x, y, 5, 3.5, INK) + path(f"M{x:.0f} {y:.0f} q{r.uniform(-40,40):.0f} {r.uniform(20,40):.0f} {r.uniform(-60,60):.0f} {r.uniform(0,30):.0f}", "none", INK, 1.2, 'stroke-dasharray="3 7" opacity=".55"')
    return b


def p02():
    b = storm_yard(True) + sign(240, 430, 300, "ТИВОЛИ", 48) + lanterns(80, 420, 450, 20, 5) + porch(1270, 780, .95)
    b += olenka(1260, 772, 1.1, -1, mood="sad", pose="sit")
    b += kukin(680, 860, 1.65, 1, "up")
    b += rain(9, 150, .45) + ell(420, 842, 150, 18, "#8c8ca4", op(.7)) + ell(1000, 868, 120, 14, "#8c8ca4", op(.7))
    return b


def p03():
    b = wallroom("#6a3c44", "#44242e", 760)
    b += window(640, 90, 320, 380, "#4a5478", CREAM, rain(11, 130, .6, "#dbe6f8") + cloud(800, 170, .8, "#2e3450")) + curtains(630, 80, 340, 400, "#8a2f3c")
    b += lamp(800, 700, 1.2) + table(660, 700, 280)
    b += chair(380, 880, 1.7) + olenka(430, 850, 1.75, 1, mood="sad", pose="sit")
    b += path("M468 441 q-6 11 0 15 q7 -4 0 -15 Z", "#bfe0ff")
    b += kukin(1180, 900, 1.9, -1, "talk")
    return b


def p04():
    b = vgrad(0, 0, W, 900, "#0c1236", "#22285a", "#50386a") + stars(41, 90, 320)
    b += rocket(180, 170, 120, "#ff7a6a", 1) + rocket(420, 290, 78, "#7adcc8", 2) + rocket(330, 80, 60, "#ffd25a", 3)
    b += hill(620, "#171a34", 42, 20) + sign(300, 585, 280, "ТИВОЛИ", 42) + lanterns(60, 560, 610, 26, 8)
    b += fence(720, 100, "#141126", 0, 640) + ground(710, "#2c2438", "#100c18")
    b += rect(720, 0, 880, 900, "#5a4436") + "".join(line(720, yy, 1600, yy, "#000", 4, op(.3)) for yy in range(40, 900, 62))
    inner = olenka(1160, 905, 1.65, -1, dress="#e8d8c0", mood="smile") + curtains(930, 170, 460, 560, "#a8455a")
    b += glow(1160, 450, 480, "#ffbe66", .45) + window(930, 170, 460, 520, "#ffcf84", CREAM, inner, "#3c6a5a")
    b += kukin(560, 880, 1.15, 1, "talk", "smile") + tufts(43, 800, 895, 24, "#0a0810")
    return b


def p05():
    b = vgrad(0, 0, W, 745, "#1a1c48", "#4a2c64", "#b0546a") + stars(51, 60, 240) + rocket(1380, 190, 100, "#ffd25a", 4) + rocket(150, 240, 70, "#7adcc8", 5)
    b += tree(80, 760, 480, "#16101e", 52) + tree(1530, 760, 430, "#16101e", 53) + ground(740, "#6c4a52", "#2a1c28")
    b += rect(470, 230, 520, 540, "#8a3c40") + "".join(rect(x, 230, 34, 540, "#a8524a") for x in range(490, 980, 74))
    b += poly([(420, 240), (730, 80), (1040, 240)], "#3f6a5c") + "".join(path(f"M{x} 238 q26 40 52 0 Z", GOLD) for x in range(430, 1030, 52))
    b += sign(730, 318, 300, "КАССА", 52, "#2c3a5a")
    b += window(590, 380, 280, 270, "#ffd68a", CREAM) + f'<clipPath id="booth"><rect x="590" y="380" width="280" height="270"/></clipPath><g clip-path="url(#booth)">' + olenka(730, 836, 1.45, 1, mood="smile", pose="hold") + "</g>"
    b += rect(560, 648, 340, 30, WOOD_L, 4) + "".join(ell(600 + i * 15, 642 - i % 3 * 5, 12, 5, GOLD) for i in range(6)) + rect(790, 622, 70, 24, CREAM, 3)
    b += lanterns(40, 470, 190, 40, 7) + lanterns(990, 1560, 190, 44, 8)
    b += pustovalov(1130, 870, .92, -1, "stand", hat="felt") + man(1290, 890, 1.0, -1, coat="#33405a", hat="felt", moustache="#3a2414") + kukin(250, 880, 1.2, 1, "talk", "calm")
    return b


def hen(x, y, s=1.0, flip=1, col="#d8c3a0"):
    b = path("M-44 -40 C-60 -70 -46 -86 -34 -62 C-10 -58 6 -60 14 -86 C20 -108 48 -104 46 -82 L62 -76 L46 -68 C46 -30 26 -8 0 -8 C-28 -8 -42 -22 -44 -40 Z", col)
    b += circ(34, -86, 4, INK) + path("M24 -100 q6 -12 12 0 q6 -10 10 2", "none", "#b8352a", 6) + line(-8, -10, -10, 6, "#c8862f", 5) + line(10, -10, 12, 6, "#c8862f", 5)
    return g(b, x, y, s, flip)


def p06():
    b = vgrad(0, 0, W, 900, "#081030", "#1c2a5c", "#3a4a74") + stars(61, 230, 560) + circ(520, 140, 46, "#eef1fa") + glow(520, 140, 220, "#aebbe0", .45)
    b += ground(720, "#2c3448", "#10141e") + fence(740, 110, "#141a2c", 560, 1000)
    b += rect(0, 90, 560, 720, "#5c4a46") + "".join(line(0, yy, 560, yy, "#000", 4, op(.3)) for yy in range(130, 810, 60))
    inner = olenka(300, 800, 1.55, 1, dress="#e8e0d4", mood="sad", pose="clasp", shawl="#8a5a7a") + curtains(120, 210, 360, 460, "#6a3a54")
    b += window(120, 210, 360, 430, "#c89a68", "#d9cdb2", inner)
    b += rect(1000, 400, 480, 380, "#6a4a34") + poly([(960, 410), (1240, 270), (1520, 410)], "#4a2c28") + rect(1060, 450, 360, 270, "#1c1218")
    b += glow(1240, 560, 230, "#ffbe66", .22) + line(1060, 620, 1420, 620, WOOD_L, 18)
    b += hen(1130, 604, 1.15) + hen(1245, 604, 1.1, -1, "#a86a42") + hen(1365, 604, 1.15, -1, "#ece0cc") + line(1060, 520, 1420, 520, WOOD, 12)
    b += tufts(62, 800, 895, 30, "#0a0e18")
    return b


def p07():
    b = vgrad(0, 0, W, 900, "#0a0c1e", "#1a1c34", "#242030") + ground(740, "#2a2832", "#0e0c12")
    b += fence(760, 300, "#1c1622", 900, 1600) + rect(1180, 380, 190, 380, "#0c0a14") + man(1285, 770, 1.1, -1, coat="#26324a", trousers="#1a2032", hat="cap", moustache="#2c1c14", pose="stand")
    b += rect(0, 0, 760, 900, "#4a342c") + rect(150, 150, 420, 620, "#c88a4a") + glow(360, 440, 560, "#ffbe66", .45)
    b += rect(140, 140, 440, 18, CREAM) + rect(140, 140, 18, 630, CREAM) + rect(562, 140, 18, 630, CREAM)
    b += olenka(360, 800, 1.75, 1, dress="#e8e0d4", mood="fear", pose="hold", shawl="#7a3a4a")
    b += g(rect(-60, -44, 120, 88, "#f7f0dc", 3) + "".join(line(-44, yy, 44 - (yy % 3) * 8, yy, "#4a4450", 4) for yy in (-24, -8, 8, 24)), 496, 468, 1.1, 1)
    b += candle(660, 720, 1.1) + rect(610, 718, 110, 22, WOOD)
    b += rain(71, 210, .35) + ell(950, 830, 190, 22, "#4a5474", op(.7))
    return b


def p08():
    b = vgrad(0, 0, W, 660, "#9fc0d8", "#cfdde2", "#eee6cc") + cloud(260, 120, .8, "#fff", .85) + cloud(1320, 190, 1.0, "#fff", .8)
    b += church(380, 640, 1.2) + tree(40, 700, 420, "#4a382c", 82) + house(1050, 650, .8, "#b8aa86", "#566a58")
    b += "".join(ell(x, y, 80, 62, "#7d9a54", op(.92)) for x, y in ((70, 430), (130, 390), (20, 370), (960, 560), (1010, 530), (1530, 550)))
    b += ground(640, "#c9b48a", "#8a7252") + path("M300 640 C500 700 700 760 420 900 L1250 900 C1100 760 800 700 460 640 Z", "#ddcaa2") + fence(690, 80, WOOD, 880, 1600)
    b += olenka(720, 850, 1.55, 1, dress=MOURN, mood="sad", pose="clasp", weepers=True)
    b += pustovalov(990, 855, 1.5, -1, "hat", "calm")
    return b


def office_window(x, y, w, h):
    inner = vgrad(x, y, w, h, "#a9c8dc", "#e8e2c8") + logs_stack(x + 40, y + h, 7, 3, 36) + planks(x + w - 220, y + h, 190, 11)
    return window(x, y, w, h, "#a9c8dc", CREAM, inner)


def p09():
    b = wallroom("#a8825a", "#7c5c3e", 720, "#3a2416") + office_window(120, 110, 620, 370)
    b += rect(1060, 110, 330, 200, "#f1e8d0", 4) + "".join(line(1090, yy, 1360, yy, "#6a5a48", 4) for yy in range(160, 300, 34)) + sign(1225, 106, 260, "ЛѢСЪ", 38, "#3c5a46")
    b += chair(840, 880, 1.5) + olenka(880, 850, 1.55, 1, dress=SILK, mood="fear", pose="cheeks")
    b += table(180, 640, 560, cloth=False) + samovar(300, 640, 1.2) + cup(430, 636) + ell(520, 632, 52, 14, "#c8883a", 'stroke="#8a5a24" stroke-width="4"')
    b += g(rect(-90, -66, 180, 70, WOOD_D, 6) + "".join(line(-80, yy, 80, yy, GOLD, 3) + "".join(circ(-66 + i * 17 + (40 if i > 3 + k else 0), yy, 8, "#f0e0c0" if k % 2 else "#5a2a20") for i in range(6)) for k, yy in enumerate((-48, -30, -12))), 640, 636, 1.0)
    b += planks(1420, 890, 170, 6, 9) + man(1260, 880, 1.5, -1, coat="#5a4a5c", hat="felt", beard="#7a5a3a", pose="talk")
    return b


def log_soldier(x, y, h, w, lean, mood=0):
    b = rect(-w / 2, -h, w, h - 40, WOOD, 6) + "".join(line(-w / 2 + k, -h + 20, -w / 2 + k + 4, -60, WOOD_D, 3) for k in (w * .22, w * .5, w * .76))
    b += ell(0, -h, w / 2, w * .2, WOOD_L) + ell(0, -h, w * .26, w * .1, "none", f'stroke="{WOOD}" stroke-width="3"')
    b += circ(-w * .17, -h + w * .75, 6, INK) + circ(w * .17, -h + w * .75, 6, INK) + line(-w * .3, -h + w * .55, -w * .06, -h + w * .64, INK, 4) + line(w * .3, -h + w * .55, w * .06, -h + w * .64, INK, 4)
    b += line(-w * .2, -42, -w * .55, -4, WOOD_D, w * .24) + line(w * .2, -42, w * .35, 0, WOOD_D, w * .24)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({lean})">{b}</g>'


def p10():
    b = vgrad(0, 0, W, 900, "#171244", "#3a2c6a", "#7a4a74") + stars(101, 150, 480) + circ(1380, 150, 60, "#f6edc8") + glow(1380, 150, 250, "#f6e6b0", .4)
    b += rect(90, 430, 330, 280, "#2c2048") + poly([(60, 440), (255, 330), (450, 440)], "#1c1434") + rect(190, 540, 80, 90, "#ffd68a") + sign(255, 500, 190, "ЛѢСЪ", 38, "#3c5a46")
    b += ground(690, "#4a3460", "#1a1030")
    for k, (x, y, h, ln) in enumerate([(640, 700, 330, -9), (780, 712, 350, -4), (930, 698, 330, -12), (1080, 716, 360, -6), (1230, 700, 320, -10), (1380, 712, 350, -3), (1520, 698, 330, -8)]):
        b += log_soldier(x, y, h * .86, 80, ln)
    for x, y, h, ln in [(600, 850, 440, -11), (860, 870, 470, -5), (1140, 855, 440, -14), (1420, 875, 470, -7)]:
        b += log_soldier(x, y, h, 112, ln)
    b += "".join(f'<g transform="rotate({a} {x} {y})">' + rect(x, y, 230, 26, WOOD_L, 3) + "</g>" for x, y, a in ((300, 240, -24), (880, 170, 17), (1130, 290, -38), (560, 130, 40)))
    b += cloud(250, 880, 1.2, "#c8b8e0", .55) + cloud(80, 800, .8, "#c8b8e0", .5)
    return b


def p11():
    b = wallroom("#8a4a40", "#62302c", 720) + icon(140, 130, 1.1) + window(640, 110, 320, 300, "#a9c8dc", CREAM, church(800, 420, .55)) + curtains(630, 100, 340, 320, "#d8b878")
    b += chair(300, 880, 1.6) + pustovalov(340, 850, 1.5, 1, "sit", "calm", hat=None)
    b += chair(1290, 880, 1.6, -1) + olenka(1250, 850, 1.65, -1, dress=SILK, mood="smile", pose="sit")
    b += table(500, 640, 590) + samovar(800, 640, 1.35) + cup(580, 636, 1.2) + cup(1010, 636, 1.2)
    for x, c in ((670, "#a82c40"), (922, "#e0902a")):
        b += path(f"M{x-34} 590 Q{x-42} 640 {x} 640 Q{x+42} 640 {x+34} 590 Z", "#e8eef4", e=op(.9)) + ell(x, 592, 32, 8, c)
    b += path("M620 706 Q690 640 760 706 Z", "#d3903a") + ell(690, 708, 90, 14, CREAM) + path("M640 692 L670 668 M680 700 L714 668", "none", "#8a5a24", 6)
    b += "".join(circ(890 + i * 46, 700 - (i % 2) * 12, 22, "none", 'stroke="#d3a050" stroke-width="15"') for i in range(4))
    b += cat(1500, 882, 1.0, -1)
    return b


def playing(x, y, a, red=False):
    c = "#b0303a" if red else INK
    return f'<g transform="translate({x} {y}) rotate({a})">' + rect(-24, -36, 48, 72, "#fbf5e6", 5, 'stroke="#8a7a68" stroke-width="2"') + path("M0 -14 L11 0 L0 14 L-11 0 Z", c) + "</g>"


def p12():
    b = wallroom("#2c3452", "#1c2036", 720) + window(670, 100, 260, 300, "#121a3a", "#bcae92", stars(121, 30, 400) + circ(860, 170, 26, "#eef1fa"))
    b += chair(330, 880, 1.6) + olenka(370, 850, 1.65, 1, dress=SILK, mood="calm", pose="sit", shawl="#c89a5a")
    b += chair(1270, 880, 1.6, -1) + vet(1230, 850, 1.55, -1, "sit", "sad")
    b += table(520, 650, 560, "#3f6a52") + candle(800, 650, 1.5)
    b += "".join(playing(x, y, a, r) for x, y, a, r in ((640, 640, 76, False), (682, 646, 96, True), (920, 644, -80, True), (968, 640, -102, False), (740, 700, 12, True), (868, 700, -18, False)))
    b += "".join(playing(528 + i * 17, 560 + abs(i - 1) * 6, -20 + i * 20, i == 1) for i in range(3))
    return b


def p13():
    b = vgrad(0, 0, W, 660, "#a8cce0", "#d8e6d8", "#f2e8c4") + circ(1420, 140, 56, "#fff2c0") + glow(1420, 140, 240, "#ffe090", .5) + house(30, 640, .78)
    b += fence(660, 110, WOOD, 430, 1600) + ground(650, "#90a85c", "#4c6034") + tree(1330, 760, 560, "#4a3424", 131, 24)
    r = R(132)
    b += "".join(ell(r.uniform(1080, 1590), r.uniform(190, 400), r.uniform(50, 90), r.uniform(36, 60), r.choice(["#6a8a42", "#7d9e4c", "#587a36"]), op(.9)) for _ in range(26))
    b += "".join(circ(r.uniform(0, 1600), r.uniform(790, 890), 9, r.choice(["#e86a7a", "#fff0d0", "#e8c040"])) for _ in range(60))
    b += chair(520, 880, 1.5) + vet(560, 850, 1.5, 1, "sitpaper", "calm")
    b += g(rect(-96, -90, 192, 150, "#f4ecd6", 3) + rect(-78, -76, 156, 20, "#4a4450") + "".join(line(-78, yy, -8, yy, "#8a8290", 5) + line(8, yy, 78, yy, "#8a8290", 5) for yy in range(-38, 50, 18)) + line(0, -48, 0, 56, "#c8bea8", 3), 722, 546, 1.1)
    b += circ(626, 548, 12, SKIN) + circ(820, 540, 12, SKIN)
    b += chair(1160, 880, 1.5, -1) + olenka(1120, 850, 1.6, -1, dress=LILAC, mood="smile", pose="sit")
    b += table(780, 690, 200) + samovar(850, 690, .9) + cup(938, 686)
    return b


def p14():
    b = vgrad(0, 0, W, 660, "#4a4a6c", "#8a7488", "#d8a088") + rocket(150, 170, 66, "#f0a088", 141) + rocket(280, 300, 40, "#a8c0c8", 142) + lanterns(40, 420, 470, 16, 6)
    b += fence(660, 170, "#4a3a3c") + ground(650, "#9a8270", "#52423c")
    b += porch(1150, 800, 1.05) + olenka(1140, 792, 1.2, -1, dress=GREY, mood="sad", pose="sit", thin=True, shawl="#55505c")
    b += g(rect(-60, -90, 120, 40, "#6a4048", 14) + rect(-52, -190, 34, 110, "#6a4048", 14) + rect(-60, -52, 120, 18, WOOD_D) + line(-50, -36, -56, 14, WOOD_D, 14) + line(0, -36, 4, 14, WOOD_D, 14), 1480, 830, 1.0, 1, 'opacity=".9"')
    b += "".join(line(x, y, x + 60, y + 4, "#3c3030", 4, op(.5)) for x, y in ((220, 760), (520, 830), (760, 730), (420, 700)))
    b += ell(440, 802, 46, 10, "#3c3030", op(.6))
    return b


def p15():
    b = vgrad(0, 0, W, 900, "#59658a", "#8e9abc", "#cdd4e4") + church(1360, 660, .55, "#aab2cc", "#6a7a9a")
    b += hill(680, "#dfe6f2", 151, 20) + house(150, 790, 1.55, "#8a7c6c", "#6a4638", old=True, snow=True)
    inner = olenka(386, 836, 1.0, 1, dress=GREY, mood="sad", pose="clasp", thin=True, shawl="#55505c", hair="#7a6258") + cat(450, 664, .72, -1)
    b += window(310, 500, 160, 170, "#e8c488", "#b9ac94", inner)
    b += ground(780, "#eef3fb", "#bcc8de") + fence(840, 130, "#4a3c40", 1060, 1600)
    r = R(152)
    b += "".join(path(f"M{x:.0f} {y:.0f} l{r.uniform(-14,14):.0f} {-r.uniform(40,110):.0f} m0 30 l{r.uniform(-26,26):.0f} -22", "none", "#5a4a3c", 4) for x, y in ((r.uniform(0, 1500), r.uniform(800, 895)) for _ in range(46)))
    b += tree(1180, 800, 400, "#3a3038", 153, 18)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 900), r.uniform(2, 6), "#fff", op(f"{r.uniform(.35, .95):.2f}")) for _ in range(260))
    return b


def cow(x, y, s=1.0, col="#8a5a38"):
    b = "".join(line(a, -80, a + 4, 0, col, 18) for a in (-70, -40, 40, 70))
    b += ell(0, -110, 104, 56, col) + ell(-20, -118, 40, 30, "#e8d8c0", op(.7)) + path("M-100 -130 q-30 10 -22 80", "none", col, 8)
    b += ell(112, -140, 40, 30, col) + ell(140, -128, 20, 15, "#c8a088") + circ(120, -150, 5, INK) + path("M92 -164 q-8 -28 10 -34 M126 -166 q18 -14 12 -34", "none", "#e8dcc0", 7)
    return g(b, x, y, s)


def p16():
    b = vgrad(0, 0, W, 660, "#e0a860", "#f0c880", "#f8e4ac") + circ(210, 190, 70, "#fff0c0") + glow(210, 190, 320, "#ffc860", .6)
    b += house(40, 610, .6, "#c8a878", "#8a5a44") + cow(250, 640, .85) + cow(430, 628, .68, "#5a4438") + cow(560, 648, .75, "#b88050")
    r = R(161)
    b += "".join(ell(r.uniform(0, 700), r.uniform(470, 650), r.uniform(50, 130), r.uniform(26, 60), "#e8c890", op(.34)) for _ in range(30))
    b += ground(650, "#c8a470", "#8a6a46") + fence(790, 280, WOOD, 700, 910) + fence(790, 280, WOOD, 1300, 1600)
    b += rect(905, 420, 34, 380, WOOD_D) + rect(1290, 420, 34, 380, WOOD_D) + poly([(1296, 450), (1470, 480), (1470, 800), (1296, 790)], WOOD) + "".join(line(x, 462 + (x - 1296) * .17, x, 792, WOOD_D, 5) for x in (1340, 1384, 1428))
    b += olenka(1175, 848, 1.5, -1, dress=GREY, mood="fear", pose="clasp", thin=True)
    b += vet(850, 862, 1.55, 1, "hat", "smile", old=True, hat="felt")
    return b


def p17():
    b = vgrad(0, 0, W, 660, "#98c8e8", "#d0e8ec", "#f4ecc8") + cloud(240, 130, .8, "#fff", .85) + circ(1450, 130, 54, "#fff2c0")
    b += house(60, 660, 1.2, "#f2ead8", "#3f8a68") + fence(670, 110, WOOD, 700, 1600) + ground(660, "#c2a874", "#80683e")
    b += line(620, 800, 520, 240, WOOD_D, 12) + line(700, 800, 600, 240, WOOD_D, 12) + "".join(line(534 + i * 14.5, 318 + i * 80, 614 + i * 14.5, 318 + i * 80, WOOD_D, 10) for i in range(6))
    b += man(590, 480, .8, -1, coat="#e0d4bc", trousers="#8a8a90", moustache="#5a3424", hat="felt", pose="talk") + line(500, 285, 470, 262, "#3f8a68", 18)
    b += olenka(870, 850, 1.45, 1, dress=LILAC, mood="smile", pose="akimbo", apron=True)
    b += sasha(1200, 850, 1.5, 1, "run", cap=False) + cat(1450, 836, 1.15, 1, "walk")
    b += path("M760 856 L800 780 L840 856 Z", "none", WOOD_D, 6) + tufts(171, 750, 890, 20, "#6a7a3a")
    return b


def p18():
    b = wallroom("#6a5a3c", "#3c3022", 720) + window(130, 110, 250, 290, "#1c2650", CREAM, stars(181, 24, 400))
    b += g(rect(-170, -120, 340, 240, "#e8dcb8", 6, 'stroke="#573721" stroke-width="14"') + rect(-148, -98, 296, 196, "#6a9ab0") + path("M-60 -30 C-20 -80 60 -50 74 -6 C96 30 30 62 -14 42 C-70 52 -96 6 -60 -30 Z", "#b8b060") + path("M-20 -20 L-12 -52 L-4 -20 Z", "#3f6a3c"), 1180, 240, 1.0)
    b += chair(690, 880, 1.5) + g(sasha(0, 0, 1.0, 1, "sit", cap=False, mood="calm"), 720, 770, 1.7)
    b += chair(1230, 880, 1.6, -1) + olenka(1190, 850, 1.65, -1, dress=LILAC, mood="smile", pose="sit", shawl="#c89a5a")
    b += table(520, 660, 480) + lamp(930, 660, 1.35)
    b += g(path("M-90 0 Q-45 -22 0 -4 Q45 -22 90 0 L90 14 Q45 -6 0 12 Q-45 -6 -90 14 Z", "#fbf5e6", e='stroke="#8a5a30" stroke-width="4"') + "".join(line(x, -6, x + 52, -8, "#6a5a68", 3) for x in (-72, 18)), 760, 650, 1.1)
    b += cup(590, 656, 1.1)
    return b


def bed(x, y, w, cover="#7a96b8"):
    return (rect(x, y - 230, 36, 290, WOOD_D, 12) + rect(x + w - 36, y - 130, 36, 190, WOOD_D, 12) + rect(x + 20, y - 30, w - 40, 60, WOOD, 6)
            + rect(x + 30, y - 66, w - 60, 44, "#f4efe2", 18) + ell(x + 140, y - 88, 108, 38, "#fffaf0")), (path(f"M{x+190} {y-70} C{x+260} {y-130} {x+400} {y-100} {x+w-30} {y-78} L{x+w-30} {y+6} L{x+190} {y+6} Z", cover) + line(x + 200, y - 54, x + 224, y + 4, "#fff", 16, op(.8)))


def sleeper(x, y, s=1.0):
    b = circ(0, 0, 44, "#d9a85a") + circ(8, 8, 36, SKIN) + path("M-36 -8 C-30 -48 34 -50 40 -6 C20 -24 -10 -20 -36 -8 Z", "#d9a85a")
    b += path("M-8 8 q8 7 16 0 M22 8 q7 6 14 0", "none", INK, 3.5) + path("M10 28 q8 5 15 -1", "none", "#a8473c", 3.5) + ell(-8, 22, 9, 5, BLUSH, op(.6)) + ell(30, 38, 18, 12, SKIN)
    return g(b, x, y, s)


def p19():
    b = wallroom("#d8c49a", "#b89c70", 700, "#8a6a40")
    b += window(1040, 90, 310, 340, "#bfe0f0", CREAM, circ(1110, 330, 54, "#fff0b0") + tree(1260, 440, 240, "#6a5a44", 191)) + curtains(1030, 80, 330, 360, "#e0a060")
    b += poly([(1050, 430), (1340, 430), (900, 900), (480, 900)], "#fff2c0", op(.2))
    back, front = bed(150, 760, 800)
    b += back + sleeper(300, 646, 1.35) + front
    b += olenka(1150, 880, 1.7, -1, dress=LILAC, mood="sad", pose="reach", shawl="#c89a5a")
    b += chair(1440, 880, 1.3, -1) + g(rect(-48, -26, 96, 26, "#37508a", 6) + path("M-34 -40 C-30 -80 30 -80 36 -42 Z", "#26345e") + rect(-30, -46, 62, 10, "#1a2442"), 1440, 740, 1.15) + rect(560, 810, 110, 20, "#2a1c14", 8)
    return b


def gymnasium(x, y):
    b = rect(0, -420, 620, 420, "#e2b65c") + rect(-18, -446, 656, 34, "#f4ecd6") + poly([(150, -444), (310, -540), (470, -444)], "#f4ecd6")
    for row in (-370, -240):
        for i in range(6):
            wx = 30 + i * 100
            if row == -240 and i in (2, 3):
                continue
            b += rect(wx - 6, row - 8, 62, 96, "#f4ecd6", 3) + rect(wx, row, 50, 82, "#52688a")
    b += "".join(rect(cx, -250, 22, 250, "#f4ecd6") for cx in (208, 262, 356, 410)) + path("M278 0 L278 -140 Q320 -196 362 -140 L362 0 Z", "#573721") + rect(180, -280, 280, 34, "#f4ecd6")
    b += sign(320, -296, 270, "ГИМНАЗІЯ", 30, "#37506a")
    return g(b, x, y)


def p20():
    b = vgrad(0, 0, W, 660, "#a8c4e0", "#dce0dc", "#f4dcb4") + cloud(380, 140, .9, "#fff", .8) + gymnasium(940, 640)
    b += house(30, 630, .7, "#b89a78", "#6a5a50") + fence(660, 120, WOOD, 380, 920) + tree(560, 660, 330, "#4a3828", 201)
    b += ground(650, "#bca884", "#7a6a50") + "".join(ell(x, y, 44, 14, "#8a7a62", op(.55)) for x, y in ((200, 720), (520, 700), (900, 740), (1250, 702), (700, 860), (1100, 830), (330, 850), (1450, 810)))
    b += sasha(1060, 850, 1.45, 1, "stand", satchel=True, mood="calm")
    b += olenka(480, 862, 1.65, 1, dress=LILAC, mood="smile", pose="reach", shawl="#7a4a5a")
    b += circ(692, 574, 11, "#a85a24")
    b += cat(160, 866, .95, 1, "walk")
    return b


def p21():
    b = vgrad(0, 0, W, 900, "#141a38", "#232a4c", "#161830")
    inner = stars(211, 40, 400) + circ(1250, 190, 40, "#eef1fa") + fence(540, 150, "#0a0c18", 1080, 1500) + path("M1180 540 L1180 330 L1320 330 L1320 540", "none", "#060810", 20)
    b += window(1100, 120, 360, 420, "#2c3a6a", "#8a8aa4", inner)
    b += "".join(path(f"M{1010-k*34} {360-k*40} q-{30+k*8} {60+k*14} 0 {120+k*28}", "none", "#f0e0b0", 9 - k * 2, op(.8 - k * .2)) for k in range(3))
    b += ground(720, "#2a2234", "#0e0c16") + poly([(1110, 560), (1450, 560), (1220, 900), (700, 900)], "#aebbe0", op(.14))
    back, front = bed(130, 790, 840, "#4a5478")
    b += back + olenka(430, 790, 1.55, 1, dress="#d8d4e4", mood="fear", pose="clasp", shawl="#8a86a8") + front
    b += cat(800, 702, 1.15, -1) + glow(500, 330, 300, "#8ea0cc", .25)
    return b


def p22():
    b = vgrad(0, 0, W, 900, "#2a2038", "#3c2a44", "#1c1424")
    b += rect(940, 0, 660, 720, "#26304e") + window(1380, 110, 150, 220, "#1c2650", "#6a6a8a", stars(221, 16, 300) + circ(1460, 170, 24, "#eef1fa"))
    b += rect(910, 0, 44, 900, "#5a3a30") + ground(720, "#4a342c", "#1c120e") + rect(910, 0, 44, 900, "#5a3a30")
    b += candle(790, 660, 1.2) + rect(740, 656, 110, 18, WOOD) + line(795, 672, 795, 840, WOOD_D, 18)
    back, front = bed(60, 760, 700, LILAC)
    b += icon(120, 140, .9) + back
    b += g(circ(0, 0, 44, HAIR) + circ(-34, -10, 24, HAIR) + circ(8, 6, 36, SKIN) + path("M-34 -8 C-28 -48 34 -48 42 -6 C20 -24 -8 -22 -34 -8 Z", HAIR) + path("M-6 6 q8 7 16 0 M24 6 q7 6 14 0", "none", INK, 3.5) + path("M6 24 q11 9 22 -1", "none", "#a8473c", 4) + ell(-6, 20, 9, 5, BLUSH, op(.6)), 214, 648, 1.3)
    b += front + cat(610, 678, 1.1, -1, "curl")
    back2, front2 = bed(1000, 770, 540, "#37508a")
    b += back2 + sleeper(1130, 662, 1.1) + front2 + path("M1196 646 q30 -30 46 -4", "none", SKIN, 22) + circ(1240, 642, 14, SKIN)
    return b


PICTURES = {"01_porch": p01, "02_kukin_sky": p02, "03_listening": p03, "04_window": p04, "05_cash_window": p05, "06_hens": p06, "07_telegram": p07,
            "08_walk_from_church": p08, "09_timber_office": p09, "10_timber_dream": p10, "11_tea_table": p11, "12_cards": p12, "13_newspaper": p13,
            "14_empty_yard": p14, "15_cat_window": p15, "16_gate_return": p16, "17_sasha_cat": p17, "18_lesson": p18, "19_morning": p19,
            "20_to_school": p20, "21_night_knock": p21, "22_asleep": p22}


def cover(title, author, sub, size):
    """3000x3000: the lit window at evening, Olenka in it with the black cat, rockets over the Tivoli garden."""
    b = vgrad(0, 0, 3000, 3000, "#151a44", "#3a2a62", "#8a4668", "#241426")
    b += stars(301, 220, 1300, 3000, 1.7) + rocket(440, 1290, 230, "#ff8a72", 31) + rocket(2600, 1230, 190, "#7adcc8", 32) + rocket(2520, 1700, 120, "#ffd25a", 33) + rocket(380, 1760, 110, "#ffd25a", 34)
    b += lanterns(60, 880, 2120, 80, 8) + lanterns(2120, 2940, 2120, 80, 8)
    b += glow(1500, 1950, 1100, "#ffbe66", .5)
    inner = olenka(1440, 2960, 4.0, 1, dress=ROSE, mood="smile", pose="clasp") + curtains(900, 1250, 1200, 1400, "#8a2f48")
    b += window(900, 1250, 1200, 1300, "#ffcf84", CREAM, inner, "#3f6a5c")
    b += rect(780, 2556, 1440, 70, "#e9dcc0", 12) + cat(1950, 2562, 2.7, -1)
    b += "".join(ell(x, 2545, 66, 52, "#5c7a40") + "".join(circ(x + dx, 2520 + dy, 22, "#e8566a") for dx, dy in ((-34, 6), (4, -22), (36, 10))) + path(f"M{x-52} 2560 L{x+52} 2560 L{x+36} 2640 L{x-36} 2640 Z", "#a8603c") for x in (1010,))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    txt += f'<text x="1500" y="690" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1010" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("The Darling", "ANTON CHEKHOV", "A STORY · 1899", 330)), ("cover_ru", ("Душечка", "АНТОН ЧЕХОВ", "РАССКАЗ · 1899", 360))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
