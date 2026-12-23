#!/usr/bin/env python3
"""The illustrations of Lefty: art/*.svg (1600x900) and the two covers (3000x3000). Bright, folk-print pictures with the same few
characters all through: Platov (blue coat, tall fur hat, huge moustache), Lefty (red shirt, leather apron, birthmark, a squint),
the two tsars, the Englishmen and the steel flea. Run in this folder, then render.py."""
from artlib import *
import artlib

STEEL, STEEL2, SKIN, WOOD, GREEN, BLUE = "#7f98b8", "#34486a", "#e9b98f", "#6a432a", "#2f5a45", "#27437a"
P = {}
def pic(name):
    def deco(f):
        P[name] = f
        return f
    return deco


# ------------------------------------------------------------------ characters ((x, y) = feet; a grown man is about 330 tall at s=1)
def head(hair, beard=None, mous=None, squint=False, mark=False, mouth="calm", temples=False):
    b = circ(-33, -272, 9, SKIN) + circ(33, -272, 9, SKIN) + ell(0, -275, 34, 40, SKIN)
    b += path("M-35 -278 Q-40 -326 0 -320 Q40 -326 35 -278 Q24 -303 0 -301 Q-24 -303 -35 -278 Z", hair)
    if temples:
        b += circ(-27, -293, 8, SKIN) + circ(27, -293, 8, SKIN)
    if squint:
        b += circ(-12, -278, 6, CREAM) + circ(13, -278, 6, CREAM) + circ(-9, -278, 3, INK) + circ(10, -278, 3, INK)
    else:
        b += circ(-12, -278, 3.6, INK) + circ(12, -278, 3.6, INK)
    b += path("M-20 -289 L-6 -288 M6 -288 L20 -289", "none", hair, 3) + path("M0 -276 q6 12 -3 15", "none", "#b9805c", 3)
    if mark:
        b += circ(22, -259, 5, "#8a4a38")
    if beard:
        b += path("M-33 -266 Q-36 -214 0 -208 Q36 -214 33 -266 Q18 -244 0 -250 Q-18 -244 -33 -266 Z", beard)
    b += {"calm": path("M-9 -250 q9 5 18 0", "none", "#7a3b30", 3.5), "open": ell(0, -248, 9, 8, "#5a2420"),
          "smile": path("M-14 -254 q14 16 28 0", "none", "#7a3b30", 4), "sad": path("M-11 -245 q11 -8 22 0", "none", "#7a3b30", 3.5)}[mouth]
    if mous:
        b += path("M0 -261 C-16 -270 -34 -258 -52 -268 C-44 -244 -18 -246 0 -254 C18 -246 44 -244 52 -268 C34 -258 16 -270 0 -261 Z", mous)
    return b


def arm(side, to, col, w=26, hand=True):
    """side -1 left, 1 right; to = (x, y) of the hand."""
    sx = 34 * side
    mx, my = (sx + to[0]) / 2 + 22 * side, (-218 + to[1]) / 2 + 14
    return path(f"M{sx} -218 Q{mx:.0f} {my:.0f} {to[0]} {to[1]}", "none", col, w) + (circ(to[0], to[1], 14, SKIN) if hand else "")


def body(coat, legs, boots=INK, belt=None, long=False, sit=False):
    b = ""
    if sit:
        b += path("M-30 -118 L-70 -100 L-70 -12 M30 -118 L70 -100 L70 -12", "none", legs, 34) + rect(-94, -22, 48, 22, boots, 8) + rect(48, -22, 48, 22, boots, 8)
    else:
        b += rect(-34, -122, 28, 112, legs) + rect(6, -122, 28, 112, legs) + rect(-40, -54, 36, 54, boots, 8) + rect(4, -54, 36, 54, boots, 8)
    low = -66 if long else -108
    b += path(f"M-46 {low} L-36 -222 Q-26 -240 0 -242 Q26 -240 36 -222 L46 {low} Z", coat) + rect(-10, -246, 20, 14, SKIN)
    if belt:
        b += rect(-41, -146, 82, 13, belt)
    return b


def lefty(x, y, s=1.0, flip=1, l=(-62, -128), r=(62, -128), mouth="calm", sit=False, apron=True, coat="#b0453a", extra=""):
    b = body(coat, "#3d3a4a", "#2a1d17", "#3a2418", sit=sit)
    if apron:
        b += path("M-30 -190 L30 -190 L40 -80 L-40 -80 Z", "#9a6a3c") + line(-30, -190, -18, -232, "#6a432a", 6) + line(30, -190, 18, -232, "#6a432a", 6)
    b += arm(-1, l, coat) + arm(1, r, coat) + head("#6a4526", squint=True, mark=True, mouth=mouth, temples=True)
    b += path("M-24 -312 q10 -18 22 -4 q12 -16 24 4", "#6a4526")
    return g(b + extra, x, y, s, flip)


def platov(x, y, s=1.0, flip=1, l=(-62, -128), r=(62, -128), mouth="calm", sit=False, burka=False, old=False, medals=True, extra=""):
    hair = "#c9c4bd" if old else "#4a3a30"
    b = path("M-46 -232 Q-120 -120 -112 -8 L112 -8 Q120 -120 46 -232 Z", "#191519") if burka else ""
    b += body(BLUE, "#1f2f55", "#120d0c", "#c79a4a", long=True, sit=sit)
    if not sit:
        b += rect(-24, -66, 9, 54, "#b8332c") + rect(15, -66, 9, 54, "#b8332c")
    b += ell(-40, -222, 22, 10, GOLD) + ell(40, -222, 22, 10, GOLD)
    if medals:
        b += circ(-20, -196, 8, GOLD) + circ(0, -190, 8, "#e8e2d6") + circ(-10, -174, 8, GOLD) + circ(22, -194, 11, "#e8e2d6")
    b += arm(-1, l, BLUE) + arm(1, r, BLUE) + head(hair, mous=hair, mouth=mouth)
    b += path("M-36 -303 L-40 -372 Q0 -388 40 -372 L36 -303 Q0 -314 -36 -303 Z", "#1c1713") + rect(-30, -370, 60, 14, "#b8332c", 5)
    return g(b + extra, x, y, s, flip)


def tsar(x, y, s=1.0, flip=1, l=(-62, -128), r=(62, -128), mouth="calm", who="alex", sit=False, extra=""):
    coat, hair = (GREEN, "#c9a56a") if who == "alex" else ("#232f4a", "#7a5232")
    b = body(coat, "#e6e0d2", "#16100e", "#e6e0d2", sit=sit) + path("M-34 -222 L30 -150 L18 -142 L-42 -206 Z", "#b8332c" if who != "alex" else "#3d6ab0")
    b += ell(-40, -222, 22, 10, GOLD) + ell(40, -222, 22, 10, GOLD) + circ(18, -192, 11, "#e8e2d6") + "".join(circ(0, -212 + 20 * i, 4, GOLD) for i in range(4))
    b += rect(-18, -244, 36, 14, "#b8332c") + arm(-1, l, coat) + arm(1, r, coat) + head(hair, mous=hair if who != "alex" else None, mouth=mouth)
    b += path("M-33 -285 L-30 -240 L-22 -262 Z M33 -285 L30 -240 L22 -262 Z", hair)
    return g(b + extra, x, y, s, flip)


def gent(x, y, s=1.0, flip=1, l=(-62, -128), r=(62, -128), mouth="calm", coat="#4a3b5c", hat=True, hair="#a8602e", sit=False, extra=""):
    """An Englishman: tail coat, waistcoat, white neckcloth, top hat."""
    b = body(coat, "#7a7266", "#16100e", sit=sit) + path("M-18 -236 L18 -236 L22 -128 L-22 -128 Z", "#c9a45e") + path("M-13 -240 L13 -240 L5 -208 L-5 -208 Z", "#f2ede2")
    b += arm(-1, l, coat) + arm(1, r, coat) + head(hair, mouth=mouth) + path("M-33 -280 q-6 34 10 36 l0 -30 Z M33 -280 q6 34 -10 36 l0 -30 Z", hair)
    if hat:
        b += rect(-27, -378, 54, 66, "#19151c", 5) + rect(-46, -316, 92, 11, "#19151c", 5) + rect(-27, -330, 54, 12, "#6a432a")
    return g(b + extra, x, y, s, flip)


def worker(x, y, s=1.0, flip=1, l=(-62, -128), r=(62, -128), mouth="calm", shirt="#d9d2c2", apron="#5a4a3a", hair="#8a5a30", sit=False):
    b = body(shirt, "#4a4450", "#2a1d17", sit=sit) + path("M-28 -192 L28 -192 L42 -60 L-42 -60 Z", apron) + arm(-1, l, shirt) + arm(1, r, shirt)
    return g(b + head(hair, mouth=mouth), x, y, s, flip)


def master(x, y, s=1.0, flip=1, l=(-62, -128), r=(62, -128), shirt="#3f6a62", beard="#5a3a24", mouth="calm", sit=False):
    """A Tula gunsmith: long shirt, apron, beard, leather band round the hair."""
    b = body(shirt, "#3d3a4a", "#2a1d17", "#2a1a12", sit=sit) + path("M-30 -150 L30 -150 L38 -70 L-38 -70 Z", "#7a5232") + arm(-1, l, shirt) + arm(1, r, shirt)
    b += head(beard, beard=beard, mouth=mouth) + rect(-36, -302, 72, 9, "#2a1a12")
    return g(b, x, y, s, flip)


def cossack(x, y, s=1.0, flip=1, l=(-62, -128), r=(62, -128), mouth="open", sit=False):
    b = body("#2d4f8a", "#1f2f55", "#120d0c", "#b8332c", long=not sit, sit=sit) + arm(-1, l, "#2d4f8a") + arm(1, r, "#2d4f8a")
    b += head("#2a1a12", mous="#2a1a12", mouth=mouth) + path("M-34 -302 L-32 -352 L32 -352 L34 -302 Z", "#1c1713") + path("M24 -350 q44 4 40 48 l-26 -30 Z", "#b8332c")
    return g(b, x, y, s, flip)


def lady(x, y, s=1.0, flip=1, dress="#7a2e56", hair="#6a3f22", l=(-50, -140), r=(50, -140), bonnet=None, veil=None, kerchief=None, mouth="calm"):
    b = path("M-120 0 Q-90 -90 -30 -165 L-34 -222 Q0 -246 34 -222 L30 -165 Q90 -90 120 0 Z", dress) + rect(-31, -176, 62, 12, GOLD) + rect(-10, -246, 20, 14, SKIN)
    b += "".join(path(f"M{-80 - i*14} {-70 + i*28} Q0 {-46 + i*28} {80 + i*14} {-70 + i*28}", "none", CREAM, 3, op(.4)) for i in range(2))
    b += arm(-1, l, dress, 20) + arm(1, r, dress, 20) + head(hair, mouth=mouth)
    b += circ(-34, -296, 16, hair) + circ(34, -296, 16, hair) + circ(0, -318, 18, hair)
    if bonnet:
        b += path("M-46 -274 Q-56 -346 0 -348 Q56 -346 46 -274 Q34 -318 0 -318 Q-34 -318 -46 -274 Z", bonnet) + path("M-40 -270 q10 36 40 38 q30 -2 40 -38", "none", bonnet, 4)
    if veil:
        b += path("M-34 -312 Q0 -346 34 -312 L72 -130 L34 -224 L30 -296 Q0 -318 -30 -296 L-34 -224 L-72 -130 Z", veil, e=op(.88))
    if kerchief:
        b += path("M-38 -268 Q-42 -328 0 -326 Q42 -328 38 -268 Q22 -310 0 -308 Q-22 -310 -38 -268 Z", kerchief) + poly([(-30, -262), (-52, -222), (-12, -244)], kerchief)
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ things
def flea(x, y, s=1.0, shoes=False, key=False, glowing=True):
    """The steel flea, in profile, about 300 wide at s=1, standing on (x, y)."""
    leg = "#3a4c6c"
    b = glow(0, -110, 230, "#bcd6ff", .35) if glowing else ""
    legs = ((-40, -80, -130, -120, -150, 0), (-5, -66, -45, -100, -62, 0), (30, -66, 75, -108, 52, 0), (55, -80, 150, -150, 118, 0))
    for i, (ax, ay, kx, ky, fx, fy) in enumerate(legs):
        for dx, col, w in ((26, "#25324a", 8), (0, leg, 11)):
            b += path(f"M{ax+dx} {ay} L{kx+dx} {ky} L{fx+dx} {fy - 8 if shoes else fy}", "none", col, w) + circ(kx + dx, ky, 7, STEEL)
            if shoes:
                b += path(f"M{fx+dx-12} {fy} q0 -19 12 -19 q12 0 12 19", "none", "#ffd36a", 6) + circ(fx + dx - 9, fy - 7, 2, INK) + circ(fx + dx + 9, fy - 7, 2, INK)
    d, u = grad([(0, "#d5e6fb", 1), (.45, STEEL, 1), (1, STEEL2, 1)])
    b += d + path("M-60 -95 C-60 -185 60 -205 122 -150 C165 -110 140 -62 80 -55 C20 -45 -55 -55 -60 -95 Z", u)
    b += "".join(path(f"M{i} {-180 + abs(i-30)*.28:.0f} Q{i+34} -120 {i+4} -57", "none", STEEL2, 4, op(.8)) for i in (-8, 28, 64, 98))
    b += circ(-82, -122, 42, u) + circ(-96, -134, 11, INK) + circ(-99, -137, 3.5, CREAM) + path("M-114 -108 L-146 -66 L-134 -62 L-100 -100 Z", STEEL2)
    b += path("M-98 -158 Q-140 -230 -190 -214 M-76 -164 Q-90 -246 -140 -262", "none", leg, 5) + circ(-190, -214, 6, STEEL) + circ(-140, -262, 6, STEEL)
    b += path("M-20 -168 Q30 -188 80 -170", "none", "#eef6ff", 5, op(.75))
    if key:
        b += circ(30, -70, 8, INK) + line(30, -62, 30, -20, GOLD, 9) + circ(30, -4, 20, "none", f'stroke="{GOLD}" stroke-width="9"')
    return g(b, x, y, s)


def key(x, y, s=1.0, col=GOLD):
    return g(circ(0, 0, 22, "none", f'stroke="{col}" stroke-width="11"') + rect(18, -6, 84, 12, col) + rect(84, 6, 10, 18, col) + rect(100, 6, 8, 12, col), x, y, s)


def smallscope(x, y, s=1.0):
    """A brass microscope of 1815, standing on (x, y)."""
    d, u = grad([(0, "#6a4320", 1), (.4, "#f3cd7a", 1), (1, "#7a5226", 1)], 0, 0, 1, 0)
    b = d + path("M-120 0 L-70 -34 L70 -34 L120 0 Z", u) + path("M60 -30 Q130 -150 50 -260", "none", "#a8762e", 26) + rect(-100, -130, 190, 18, u, 6)
    b += g(rect(-34, -170, 68, 170, u, 8) + rect(-44, -190, 88, 26, "#8a5b2a", 6) + rect(-22, -222, 44, 36, u, 4) + rect(-20, -4, 40, 40, "#8a5b2a", 6) + rect(-34, -120, 68, 10, "#8a5b2a"), 0, -190, 1, 1)
    return g(b + circ(0, -62, 26, "#cfe3f4", op(.75)) + circ(62, -190, 17, "#8a5b2a"), x, y, s)


def casket(x, y, s=1.0, open_=True):
    b = ""
    if open_:
        b += path("M-130 -110 L-112 -230 L112 -230 L130 -110 Z", "#4a241c") + path("M-104 -118 L-92 -212 L92 -212 L104 -118 Z", "#e9e4ee")
    b += rect(-130, -110, 260, 110, "#6a3222", 10) + rect(-130, -80, 260, 10, GOLD) + rect(-16, -66, 32, 34, GOLD, 6) + circ(0, -50, 6, INK)
    if open_:
        b += ell(0, -110, 110, 20, "#f1ece4") + ell(0, -112, 54, 13, GOLD) + ell(0, -122, 22, 17, "#dff2ff") + path("M-20 -122 L0 -138 L20 -122 L0 -106 Z", "none", "#8fb8d8", 2)
    else:
        b += path("M-134 -108 Q0 -170 134 -108 Z", "#7a3b28") + circ(0, -140, 9, GOLD)
    return g(b, x, y, s)


def glass(x, y, s=1.0, drink="#e8c66a"):
    return g(path("M-24 -76 L24 -76 L18 0 L-18 0 Z", "#cfe0ee", e=op(.55)) + path("M-21 -52 L21 -52 L17 -3 L-17 -3 Z", drink), x, y, s)


def bottle(x, y, s=1.0, col="#2f5a45"):
    return g(path("M-26 0 L-26 -96 Q-24 -122 -10 -130 L-10 -176 L10 -176 L10 -130 Q24 -122 26 -96 L26 0 Z", col) + rect(-13, -188, 26, 14, GOLD, 3) + rect(-26, -76, 52, 40, CREAM, e=op(.85)) + line(-16, -110, -16, -12, "#fff", 4, op(.35)), x, y, s)


def gun(x, y, s=1.0, a=0):
    b = path("M-230 18 L-120 -2 L-100 14 L-215 62 Z", WOOD) + rect(-130, -8, 150, 24, WOOD, 6) + rect(-100, -18, 330, 13, "#8d98a8", 4) + rect(-30, -34, 34, 20, "#5d6776", 4)
    b += path("M-86 14 q14 28 34 0", "none", "#5d6776", 5) + rect(60, -8, 120, 9, WOOD, 3)
    return g(f'<g transform="rotate({a})">{b}</g>', x, y, s)


def troika(x, y, s=1.0, flip=1, col="#241a22"):
    """Three horses, galloping to the right; (x, y) = ground under the middle horse's body."""
    def horse(dx, dy, c, lift):
        h = ell(0, -150, 112, 52, c) + path("M68 -176 Q110 -250 150 -262 L196 -232 L186 -210 L146 -220 Q128 -180 104 -140 Z", c) + poly([(146, -262), (150, -292), (166, -262)], c)
        h += path(f"M-70 -120 Q-130 -90 -150 {-30 - lift} M-40 -116 Q-60 -70 -100 {-8 - lift} M60 -120 Q110 -110 130 {-50 + lift} L168 {-30 + lift} M82 -130 Q140 -140 168 {-100 + lift}", "none", c, 18)
        h += path("M-104 -168 Q-176 -196 -214 -140 Q-160 -168 -110 -134 Z", INK) + path("M80 -190 Q92 -262 148 -264 Q106 -232 112 -176 Z", INK) + circ(164, -242, 5, CREAM)
        return g(h, dx, dy)
    b = horse(80, -34, "#4a2f22", 10) + horse(-40, -16, "#7a4a2c", 22) + horse(20, 6, col, 0)
    b += path("M118 -230 Q160 -370 232 -250", "none", "#b8332c", 14) + circ(180, -308, 12, GOLD) + path("M150 -200 L-300 -150 M150 -200 L-300 -110", "none", "#1a1210", 5)
    return g(b, x, y, s, flip)


def calash(x, y, s=1.0, col="#2c2630"):
    b = path("M-200 -80 L-210 -170 Q-120 -150 -60 -150 L150 -150 L180 -190 L190 -90 Q0 -50 -200 -80 Z", col) + path("M-210 -165 Q-240 -300 -90 -306 Q-120 -250 -100 -152 Z", "#3d3444")
    b += path("M-206 -170 Q-190 -260 -98 -298", "none", GOLD, 4) + rect(150, -200, 60, 16, "#1a1218")
    for cx, r in ((-140, 74), (130, 62)):
        b += circ(cx, -r + 6, r, "none", 'stroke="#171014" stroke-width="15"') + "".join(line(cx, -r + 6, cx + r*math.cos(a*math.pi/6), -r + 6 + r*math.sin(a*math.pi/6), "#4a3a30", 6) for a in range(12)) + circ(cx, -r + 6, 14, GOLD)
    return g(b, x, y, s)


def carriage(x, y, s=1.0, col="#5a1f2a"):
    b = path("M-170 -90 Q-200 -280 -90 -300 L90 -300 Q200 -280 170 -90 Z", col) + rect(-120, -312, 240, 18, GOLD, 8) + rect(-96, -268, 80, 90, LAMP, 14) + rect(16, -268, 80, 90, LAMP, 14)
    b += path("M-6 -296 L-6 -96", "none", GOLD, 4) + circ(0, -135, 24, GOLD)
    for cx, r in ((-165, 72), (165, 72)):
        b += circ(cx, -r + 8, r, "none", 'stroke="#1d1316" stroke-width="14"') + "".join(line(cx, -r + 8, cx + r*math.cos(a*math.pi/5), -r + 8 + r*math.sin(a*math.pi/5), GOLD, 4) for a in range(10)) + circ(cx, -r + 8, 13, GOLD)
    return g(b, x, y, s)


def hut(x, y, s=1.0, lit=False, shut=False, roof=True, col="#6a4a34"):
    """A small log house, 420 wide, (x, y) = bottom left."""
    b = rect(0, -230, 420, 230, col) + "".join(rect(0, -230 + i * 33, 420, 4, "#3f2a1e") + circ(0, -214 + i * 33, 16, "#8a6444") + circ(420, -214 + i * 33, 16, "#8a6444") for i in range(7))
    for wx in (50, 270):
        if shut:
            b += rect(wx - 8, -178, 116, 106, "#2a1a14") + rect(wx, -170, 46, 90, "#3f6a62") + rect(wx + 54, -170, 46, 90, "#3f6a62") + line(wx + 50, -168, wx + 50, -82, LAMP, 4, op(.95)) + glow(wx + 50, -125, 80, LAMP, .45)
            b += rect(wx + 4, -132, 92, 10, "#1d141c")
        else:
            b += window(wx, -170, 100, 90, lit, "#e6d8bc")
    if roof:
        b += poly([(-40, -222), (210, -370), (460, -222)], "#3a2a2a") + poly([(40, -228), (210, -330), (380, -228)], "#5a3a2a") + rect(300, -370, 40, 80, "#4a3030")
    return g(b, x, y, s)


def kreml(x, y, s=1.0, col="#8a3a30"):
    b = rect(-330, -110, 660, 110, col) + "".join(rect(-330 + i * 44, -132, 26, 24, col) for i in range(15))
    for tx in (-300, 0, 300):
        b += rect(tx - 44, -230, 88, 230, col) + poly([(tx - 56, -228), (tx, -350), (tx + 56, -228)], GREEN) + rect(tx - 14, -190, 28, 44, "#2a1618", 12)
    return g(b, x, y, s)


def smoke(x, y, s=1.0, o=.35):
    r = R(int(x + y))
    return g("".join(circ(r.uniform(-14, 14) + i * 22, -i * 34, 20 + i * 8, "#e8e4ea", op(f"{o - i*o/8:.2f}")) for i in range(7)), x, y, s)


def ship(x, y, s=1.0, col="#1d1720", sail="#d9d2c0"):
    b = path("M-260 -70 L260 -80 Q220 10 150 20 L-170 20 Q-230 0 -260 -70 Z", col) + rect(-250, -78, 500, 12, GOLD)
    for mx, h in ((-130, 330), (30, 400), (170, 300)):
        b += rect(mx - 6, -70 - h, 12, h, "#2c1b14")
        for k in range(2):
            yy = -70 - h + 30 + k * h * .4
            b += path(f"M{mx-80} {yy} Q{mx} {yy+14} {mx+80} {yy} Q{mx+100} {yy+h*.2} {mx+72} {yy+h*.32} Q{mx} {yy+h*.26} {mx-72} {yy+h*.32} Q{mx-52} {yy+h*.16} {mx-80} {yy} Z", sail)
    return g(b, x, y, s)


def spire(x, y, s=1.0, col="#2a2f4a"):
    return g(rect(-70, -190, 140, 190, col) + rect(-34, -260, 68, 70, col) + poly([(-24, -258), (0, -470), (24, -258)], GOLD) + circ(0, -476, 8, GOLD), x, y, s)


def quay(y, col="#2a2530"):
    return rect(0, y, W, H - y, col) + rect(0, y, W, 18, "#6a626c") + "".join(rect(x, y + 40 + (i % 2) * 60, 150, 8, "#17121a", e=op(.7)) for i, x in enumerate(range(0, W, 120)))


def row_houses(y, seed, cols=("#c9a060", "#a8584a", "#6a8a86", "#d8c8a0"), lit=False, x0=0, x1=W):
    r = R(seed)
    out, x = "", x0
    while x < x1:
        w, h, c = r.randint(180, 270), r.randint(150, 260), r.choice(cols)
        out += rect(x, y - h, w - 8, h, c) + rect(x - 4, y - h - 14, w, 18, "#3a2a30")
        for i in range(int((w - 40) // 56)):
            for j in range(int((h - 30) // 72)):
                out += window(x + 24 + i * 56, y - h + 24 + j * 72, 28, 40, lit and r.random() < .45, "#efe3c8", "#34466a")
        x += w
    return out


def brickrow(x, y, s=1.0):
    return g("".join(rect(-90 + (j % 2) * 20 + i * 62, -j * 30, 58, 26, "#b4553a", 3) for j in range(3) for i in range(3 - j // 2)), x, y, s)


def day_room(wall="#d9c49a", wall2="#b79a72", floor="#8a5a38"): return room(wall, wall2, floor, 660, True)


def column(x, y=660, h=620, col="#e9e2d4"):
    return rect(x - 34, y - h, 68, h, col) + "".join(rect(x - 24 + i * 18, y - h, 6, h, "#c9c0b0") for i in range(3)) + rect(x - 52, y - h - 26, 104, 28, col, 6) + rect(x - 52, y - 26, 104, 28, col, 6)


def drapes(col="#7a2430"):
    return (path("M0 0 L300 0 Q230 190 90 300 Q170 450 120 660 L0 660 Z", col) + path(f"M{W} 0 L{W-300} 0 Q{W-230} 190 {W-90} 300 Q{W-170} 450 {W-120} 660 L{W} 660 Z", col)
            + path("M0 0 Q400 130 800 40 Q1200 130 1600 0 Z", col) + path("M0 4 Q400 134 800 44 Q1200 134 1600 4", "none", GOLD, 7))


def bust(x, y, s=1.0):
    st = "#e8e4dc"
    return g(rect(-50, -120, 100, 120, "#8a7a6a") + rect(-62, -134, 124, 18, GOLD) + path("M-48 -134 Q-40 -190 -14 -192 L14 -192 Q40 -190 48 -134 Z", st) + rect(-12, -212, 24, 26, st) + ell(0, -240, 32, 38, st)
             + "".join(circ(a, b, 14, st) for a, b in ((-28, -262), (-10, -278), (12, -278), (30, -262))), x, y, s)


def chandelier(x, y, s=1.0):
    b = line(0, -240, 0, -20, GOLD, 6) + glow(0, 0, 260, LAMP, .5) + path("M-130 0 Q0 80 130 0", "none", GOLD, 10)
    for i in (-130, -66, 0, 66, 130):
        yy = 40 - abs(i) * .31
        b += rect(i - 6, yy - 46, 12, 34, CREAM) + path(f"M{i} {yy-74:.0f} q-12 18 0 26 q12 -8 0 -26 Z", "#ffd98a") + circ(i, yy + 20, 7, "#dff2ff")
    return g(b, x, y, s)


def apollo(x, y, s=1.0):
    st = "#eee9df"
    b = rect(-90, -110, 180, 110, "#8a7a6a") + rect(-104, -128, 208, 22, GOLD)
    b += path("M-30 -128 L-22 -260 L22 -260 L36 -128 L10 -128 L0 -220 L-10 -128 Z", st) + path("M-34 -258 L-40 -380 Q0 -400 40 -380 L34 -258 Z", st)
    b += circ(0, -420, 32, st) + "".join(circ(a, c, 12, st) for a, c in ((-24, -442), (0, -454), (24, -442), (-32, -418)))
    b += path("M-36 -372 Q-90 -330 -130 -350", "none", st, 20) + path("M36 -372 Q88 -330 126 -366", "none", st, 20) + path("M36 -380 Q110 -300 46 -180 Q30 -250 34 -300 Z", "#d9d2c4")
    return g(b + gun(-170, -362, .55, -18) + g(path("M0 0 L56 -6 L58 6 L18 10 L14 38 L-6 36 Z", "#8d98a8"), 118, -378), x, y, s)


def sugarloaf(x, y, s=1.0):
    return g(path("M-46 0 Q-40 -110 0 -160 Q40 -110 46 0 Z", "#f4f1ea") + rect(-46, -56, 92, 34, "#2f4a7a") + path("M-20 -40 q20 -14 40 0", "none", GOLD, 4), x, y, s)


# ------------------------------------------------------------------ the pictures
@pic("01_europe_road")
def _():
    domes = "".join(spire(x, 560, k, c) for x, k, c in ((190, .7, "#6a5a7a"), (1420, .85, "#5a4a6a")))
    mill = rect(1080, 380, 230, 190, "#7a4a3a") + poly([(1060, 385), (1195, 290), (1330, 385)], "#4a2a2a") + circ(1070, 540, 70, "none", 'stroke="#3a2418" stroke-width="14"') + smoke(1280, 300, 1.1, .5)
    return (sky("#6f9ac4", "#f0dcae", "#e8b480") + hills(520, 34, "#8aa070", 3) + domes + church(560, 560, .5, "#8a7a94") + mill + hills(640, 22, "#5c7a48", 4) + ground(700, "#7a8a50", "#3f4a2c")
            + path("M0 900 L0 820 Q500 740 900 760 T1600 700 L1600 780 Q1000 820 700 900 Z", "#c9ab7a") + troika(900, 800, .9) + carriage(420, 806, .85) + tsar(345, 640, .38) + platov(500, 640, .38))


@pic("02_platov_night")
def _():
    return (room("#3c3450", "#241f34", "#33241c") + nightwin(1130, 130, 300, 340, moonxy=(1340, 210)) + icons(330, 260, 1.2) + table(1130, 640, 420) + candle(1030, 630, 1.0) + bottle(1170, 645, 1.2) + glass(1260, 648, 1.2)
            + bed(330, 800, 1.15, "#27437a") + g(platov(0, 0, 1.1, burka=True, mouth="open", medals=False, l=(-30, -150), r=(30, -150)), 760, 660, 1, 1, "") .replace("translate(760 660)", "translate(820 640) rotate(-90)")
            + "".join(f'<text x="{400 + i*74}" y="{400 - i*62}" font-family="Georgia, serif" font-style="italic" font-size="{54 + i*20}" fill="{CREAM}" opacity=".8">z</text>' for i in range(3)))


@pic("03_kunstkammer")
def _():
    out = day_room("#8a3f46", "#6a2c36", "#7a5a44") + column(240) + column(1360) + chandelier(430, 160, .8) + chandelier(1180, 160, .8) + apollo(800, 690, 1.0)
    out += path("M600 150 Q800 20 1000 150 L1000 190 Q800 110 600 190 Z", "#3d6ab0") + "".join(circ(x, 188 - 40 * math.sin((x - 600) / 400 * math.pi), 9, GOLD) for x in range(610, 1000, 40))
    return out + bust(520, 690, .9) + bust(1080, 690, .9) + tsar(330, 860, 1.15, l=(-70, -140), r=(110, -240), mouth="smile") + platov(150, 872, 1.15, mouth="sad") + gent(1280, 862, 1.1, flip=-1, r=(110, -220), mouth="smile") + gent(1450, 874, 1.1, flip=-1, coat="#2f4a5a", hair="#d9a85a")


@pic("04_pistol_lock")
def _():
    pistol = (path("M-330 -50 L260 -60 L270 10 L-20 24 L-130 230 L-240 200 L-190 40 L-330 20 Z", WOOD) + rect(-330, -84, 600, 38, "#9aa6b8", 8) + rect(250, -90, 34, 50, "#6d788a")
              + path("M-130 -70 q-20 -60 30 -80 l30 24 q-34 20 -20 56 Z", "#5d6776") + path("M-90 30 q30 80 100 4", "none", "#6d788a", 12) + path("M-50 26 q-4 34 22 46", "none", "#c8d2e0", 13))
    plate = rect(-150, -40, 190, 70, "#c8d2e0", 14) + circ(-130, -22, 9, STEEL2) + circ(22, 12, 9, STEEL2) + f'<text x="-55" y="10" text-anchor="middle" font-family="Georgia, serif" font-size="30" fill="{STEEL2}">ТУЛА</text>'
    driver = rect(-12, -190, 24, 120, "#9aa6b8", 6) + path("M-30 -70 L30 -70 L20 -10 L-20 -10 Z", "#6d788a") + rect(-34, -330, 68, 150, "#8c2f2a", 26) + rect(-34, -210, 68, 16, GOLD)
    return (room("#3a2432", "#22161f", "#2a1a14", 900, False) + glow(800, 440, 760, LAMP, .45) + g(pistol, 800, 500, 1.5) + g(plate, 760, 478, 1.35) + g(f'<g transform="rotate(28)">{driver}</g>', 960, 430, 1.2)
            + ell(1130, 330, 70, 50, SKIN) + path("M1160 310 Q1360 180 1600 150 L1600 330 Q1380 330 1170 360 Z", BLUE) + path("M1190 300 L1240 372", "none", "#b8332c", 22))


@pic("05_platov_awake")
def _():
    return (room("#2c2a48", "#191728", "#241a18") + nightwin(180, 130, 340, 380, moonxy=(260, 220), view=spire(430, 510, .6, "#121830")) + icons(1360, 250, 1.1) + bed(660, 810, 1.15, "#4a2a3a")
            + table(480, 690, 340) + candle(400, 678, 1.0) + bottle(530, 696, 1.2) + glass(610, 700, 1.3) + platov(930, 800, 1.2, sit=True, medals=False, l=(-130, -190), r=(40, -240), mouth="sad"))


@pic("06_sugar_works")
def _():
    vats = "".join(rect(x, 470, 250, 220, "#a8622e", 30) + ell(x + 125, 478, 125, 28, "#e8e2d6") + rect(x, 520, 250, 14, GOLD) + rect(x, 640, 250, 14, GOLD) + smoke(x + 110, 440, .9, .45) for x in (110, 420))
    shelf = rect(1040, 300, 480, 18, WOOD) + "".join(sugarloaf(1090 + i * 90, 300, .9) for i in range(5)) + rect(1040, 520, 480, 18, WOOD) + "".join(sugarloaf(1090 + i * 90, 520, .75) for i in range(5))
    return (day_room("#c9b48a", "#a8906a", "#7a5232") + window(760, 90, 150, 200, False, "#6a432a", "#bcd8ea") + vats + shelf + gent(760, 850, 1.1, l=(-90, -170), r=(70, -150), mouth="sad") + tsar(990, 856, 1.15, r=(120, -170), mouth="calm") + platov(1210, 860, 1.15, flip=-1, r=(120, -230), mouth="open") + sugarloaf(1450, 800, 1.2))


@pic("07_pyramids")
def _():
    pyr = lambda x, y, s: g(poly([(-200, 0), (0, -270), (200, 0)], "#d9b06a") + poly([(0, -270), (200, 0), (60, 0)], "#a8803e") + "".join(line(-200 + i * 36, -i * 49, 200 - i * 36, -i * 49, "#8a6430", 3, op(.7)) for i in range(1, 5)), x, y, s)
    stuffed = rect(1180, 600, 300, 60, WOOD, 8) + ell(1330, 560, 120, 50, "#6a7a44") + path("M1440 550 q90 -10 100 30 l-100 4 Z", "#6a7a44") + circ(1420, 524, 16, "#6a7a44") + circ(1422, 520, 5, INK) + path("M1215 560 q-80 10 -90 60", "none", "#6a7a44", 26)
    stones = "".join(poly([(x - 36, 660), (x - 20, 612), (x + 8, 598), (x + 38, 626), (x + 30, 660)], c) for x, c in ((110, "#6a8ab0"), (190, "#a85a7a"), (270, "#7aa88a")))
    return day_room("#5a6a7a", "#3f4c5c", "#6a4a34") + column(80) + column(1540) + pyr(520, 650, 1.2) + pyr(900, 660, .8) + stuffed + rect(70, 660, 260, 120, "#8a7a6a") + stones + tsar(700, 866, 1.1, mouth="calm") + platov(900, 874, 1.1, mouth="smile") + gent(1080, 868, 1.05, flip=-1, r=(110, -200))


@pic("08_empty_tray")
def _():
    tray = ell(800, 620, 250, 46, "#dfe4ee") + ell(800, 614, 215, 34, "#f6f8fc") + circ(800, 612, 5, INK) + glow(800, 612, 90, "#fff2c0", .8)
    rays = "".join(line(800 + 46 * math.cos(a), 612 + 46 * math.sin(a), 800 + 92 * math.cos(a), 612 + 92 * math.sin(a), GOLD, 5) for a in (-2.7, -2.2, -1.57, -.95, -.45))
    return (day_room("#7a8a86", "#56666a", "#6a4a34") + window(180, 110, 160, 240, False, "#e6d8bc", "#bcd8ea") + window(1260, 110, 160, 240, False, "#e6d8bc", "#bcd8ea") + chandelier(800, 170, 1.0)
            + worker(560, 880, 1.2, r=(170, -200), mouth="smile") + worker(1040, 880, 1.2, flip=-1, r=(170, -200), hair="#c9a05a", mouth="smile") + tray + rays + tsar(240, 884, 1.15, r=(110, -170), mouth="open") + platov(1390, 888, 1.15, flip=-1))


@pic("09_flea_dance")
def _():
    arcs = "".join(path(d, "none", GOLD, 6, 'stroke-dasharray="4 22" opacity=".85"') for d in ("M240 690 Q420 260 640 600", "M960 600 Q1180 230 1360 690", "M520 330 Q800 60 1080 330"))
    notes = "".join(ell(x, y, 17, 12, CREAM) + line(x + 15, y, x + 15, y - 62, CREAM, 6) + path(f"M{x+15} {y-62} q34 8 24 38", "none", CREAM, 6) for x, y in ((250, 320), (380, 180), (1230, 190), (1370, 330)))
    return (room("#2a2350", "#171333", "#2a1a14", 900, False) + glow(800, 430, 760, "#ffe0a0", .45) + ell(800, 720, 560, 90, "#aab4c6") + ell(800, 704, 520, 74, "#e6ebf4") + arcs + notes + flea(790, 640, 1.9, key=True)
            + ell(500, 700, 60, 20, "#000", op(.12)) + stars(9, 50, 500, .7))


@pic("10_diamond_nut")
def _():
    half = lambda x, flip: g(path("M0 -150 C-150 -140 -190 60 -80 130 C-40 160 0 150 0 150 Z", "#cfeaff") + "".join(line(0, -150, a, b, "#7fb4dc", 5) for a, b in ((-110, -90), (-150, 20), (-100, 112))) + path("M-110 -90 L-60 10 L-150 20 M-60 10 L-100 112 M-60 10 L0 40 M-60 10 L0 -150", "none", "#7fb4dc", 5) + ell(-8, 0, 44, 92, "#4a1f2a"), x, 440, 1.25, flip)
    box = ell(1220, 700, 190, 56, "#a8762e") + rect(1030, 650, 380, 52, GOLD) + ell(1220, 650, 190, 56, "#f0c46a") + ell(1220, 650, 130, 34, "#a8762e")
    coins = "".join(ell(250 + R(i).uniform(-130, 130), 720 - R(i + 40).uniform(0, 90), 44, 18, "#d5dbe6", 'stroke="#8d98a8" stroke-width="4"') for i in range(60))
    return (room("#4a2438", "#2a1424", "#3a241c", 640, True) + glow(720, 420, 600, "#cfe6ff", .45) + half(560, 1) + half(900, -1) + flea(735, 500, .62, glowing=False) + key(690, 600, 1.0) + coins + box
            + "".join(path(f"M{x} {y-30} L{x+7} {y-7} L{x+30} {y} L{x+7} {y+7} L{x} {y+30} L{x-7} {y+7} L{x-30} {y} L{x-7} {y-7} Z", "#fff") for x, y in ((420, 250), (1030, 220), (1130, 520))))


@pic("11_road_home")
def _():
    post = rect(1330, 480, 30, 260, CREAM) + "".join(rect(1330, 500 + i * 60, 30, 30, INK) for i in range(4))
    return (sky("#3a4a72", "#c98a6a", "#e8b480") + hills(560, 30, "#4a4a5a", 7) + "".join(tree(x, 640, k, leaf="#6a5a30", seed=x) for x, k in ((120, .8), (300, .55), (1480, .75))) + hills(660, 16, "#5a4a34", 8) + ground(700, "#7a6440", "#3a2c1c")
            + path("M0 840 Q800 760 1600 820 L1600 900 L0 900 Z", "#a88a60") + post + troika(1010, 820, .9) + carriage(520, 830, 1.15) + tsar(447, 620, .5, mouth="sad") + platov(588, 630, .5, mouth="sad") + line(630, 495, 750, 470, WOOD, 9) + circ(760, 466, 16, WOOD) + smoke(775, 440, 1.0, .6))


@pic("12_empress_casket")
def _():
    return (room("#2a2a3a", "#171724", "#2a1c18") + drapes("#17131c") + nightwin(640, 110, 320, 380, view=waves(420, 4, "#3a4a66", "#161c2c"), sk=("#2a3050", "#8a7a80")) + table(1020, 650, 460, "#241c30") + casket(1020, 650, 1.0) + candle(850, 640, 1.0) + candle(1200, 640, 1.0)
            + chair(560, 850, 1.2) + lady(560, 860, 1.2, dress="#15111a", veil="#26202e", r=(130, -170), mouth="sad"))


@pic("13_new_tsar")
def _():
    shelves = rect(90, 130, 340, 520, "#3a241a") + "".join(rect(110, 150 + j * 125, 300, 100, "#241610") + "".join(rect(118 + i * 36, 160 + j * 125 + (i * 7 % 18), 28, 90 - (i * 7 % 18), ["#7a2e30", "#2f5a45", "#27437a", "#a8762e"][(i + j) % 4]) for i in range(8)) for j in range(4))
    return (room("#2f4a45", "#1d302e", "#4a2f20") + shelves + nightwin(1180, 110, 300, 400, view=spire(1330, 510, .6, "#121830"), curtain="#7a2430") + table(850, 640, 620, "#2f5a45") + casket(900, 640, 1.1) + candle(630, 628, 1.1)
            + ell(1090, 628, 24, 18, "#dff2ff") + circ(1088, 624, 6, STEEL2) + tsar(640, 880, 1.35, who="nik", r=(150, -230), mouth="calm", extra=ell(150, -238, 18, 14, "#dff2ff")) + gent(1330, 880, 1.1, flip=-1, coat="#3a2a44", hat=False, hair="#9a9490", r=(80, -190)))


@pic("14_platov_couch")
def _():
    couch = path("M-340 -90 Q-380 -270 -270 -250 L-250 -150 L260 -150 Q290 -230 350 -200 L340 -80 Z", "#8c2f2a") + rect(-340, -110, 690, 60, "#a83c34", 22) + rect(-320, -52, 26, 52, WOOD) + rect(300, -52, 26, 52, WOOD) + "".join(circ(-260 + i * 90, -82, 8, GOLD) for i in range(7))
    lying = g(platov(0, 0, 1.0, old=True, medals=True, r=(90, -240), l=(-30, -160), mouth="calm"), 0, 0).replace("translate(0 0) scale(1.000 1.000)", "translate(930 618) rotate(-81)", 1)
    pipe = path("M668 556 Q610 560 598 420", "none", WOOD, 12) + rect(570, 366, 52, 62, "#6a2c1c", 14) + smoke(590, 340, 1.3, .55)
    return day_room("#b79a6a", "#8a6a48", "#6a4228") + nightwin(1180, 120, 300, 340, sk=("#aecbe0", "#efe0c0")) + icons(260, 260, 1.0) + g(couch, 760, 780) + lying + pipe + table(1340, 680, 300) + bottle(1290, 690, 1.0) + cup(1390, 692, 1.1)


def tula_town(day=True):
    out = sky("#7aa8cc", "#f0d9a8", "#e8b480") if day else sky("#1a2146", "#4b3f63", "#a96b53") + stars(5, 70, 320)
    out += hills(520, 30, "#7a8a68", 11) + kreml(1120, 560, .9) + church(1130, 470, .8, "#e9e0cc") + church(200, 560, .6, "#d9cfba")
    out += "".join(rect(x, 380, 44, 180, "#8a4a3a") + smoke(x + 22, 350, 1.0, .45) for x in (420, 560))
    return out


@pic("15_tula_town")
def _():
    return (tula_town() + ground(700, "#8a7448", "#4a3a24") + hut(60, 740, .85) + hut(450, 720, .65, col="#7a5a40") + fence(790, 90, 0, 460, "#6a4a30", 34) + river_strip()
            + calash(1030, 850, .8) + platov(980, 760, .62, r=(100, -230), medals=True) + master(1300, 870, .95, flip=-1, r=(110, -200)) + master(1430, 880, .95, shirt="#7a3a3a", beard="#2a1a12") + lefty(1190, 880, .95, r=(50, -190)) + flea(1075, 640, .22))


def river_strip():
    return path("M600 700 Q900 740 760 790 Q640 840 800 900 L520 900 Q420 830 560 790 Q700 750 520 700 Z", "#6a90a8")


@pic("16_three_walkers")
def _():
    gate_ = rect(80, 330, 60, 340, "#e9e0cc") + rect(330, 330, 60, 340, "#e9e0cc") + path("M60 340 Q235 200 410 340 Z", "#8a3a30") + circ(235, 262, 16, GOLD)
    bag = lambda x, y: ell(x, y, 40, 52, "#a8885a") + line(x - 16, y - 44, x + 40, y - 96, "#6a432a", 8)
    return (sky("#34406a", "#c9785a", "#f0b070") + circ(1250, 520, 90, "#ffdf90") + glow(1250, 520, 380, "#ffcf7a", .5) + hills(560, 30, "#6a4a5a", 12) + church(1000, 566, .35, "#3a2a44") + hills(640, 20, "#4a3a34", 13) + gate_ + ground(670, "#7a5a38", "#32241a")
            + path("M170 670 L300 670 L1500 900 L500 900 Z", "#b08a58") + master(620, 800, .85, r=(60, -150)) + bag(580, 600) + master(820, 830, .95, shirt="#7a3a3a", beard="#2a1a12") + bag(775, 600) + lefty(1050, 870, 1.05, apron=False, l=(-62, -128), r=(60, -150)) + bag(1000, 615) + fence(840, 80, 1250, W, "#2a1c16"))


@pic("17_stone_cross")
def _():
    cross = rect(-36, -300, 72, 300, "#b8b2a8", 10) + rect(-120, -240, 240, 66, "#b8b2a8", 10) + circ(0, -208, 30, "none", 'stroke="#8a847c" stroke-width="8"') + ell(0, 4, 110, 24, "#8a847c")
    icon = rect(-95, -310, 190, 310, GOLD, 8) + rect(-80, -295, 160, 280, "#3a2418") + circ(0, -230, 52, GOLD) + ell(0, -224, 28, 36, "#9a6a48") + path("M-26 -210 Q0 -150 26 -210 Z", "#e8e2d6") + path("M-60 -20 Q-48 -190 0 -190 Q48 -190 60 -20 Z", "#d9dce6") + line(48, -140, 62, -30, "#c8d2e0", 10) + line(42, -128, 70, -132, GOLD, 8) + rect(-70, -120, 38, 36, "#a8332c") + poly([(-76, -118), (-51, -148), (-26, -118)], GOLD)
    kneel = lambda x, f, c: g(path("M-60 0 L-40 -60 Q-30 -150 20 -160 L50 -140 Q40 -80 30 -40 L60 -20 L56 0 Z", c) + circ(46, -176, 28, SKIN) + path("M20 -190 Q44 -222 72 -188 Q46 -202 20 -178 Z", "#5a3a24"), x, 860, 1, f)
    return (sky("#232a56", "#8a6a8a", "#e8a878") + stars(12, 60, 280) + hills(500, 30, "#3a3a5a", 15) + church(1250, 520, .7, "#e6d8c8", True) + waves(560, 8, "#4a6a8a", "#1c2a44") + hills(780, 22, "#3a4a30", 16) + g(cross, 560, 760, 1.2)
            + glow(900, 560, 330, LAMP, .5) + g(icon, 900, 760, 1.05) + lampada(900, 380, 1.0) + kneel(1100, -1, "#3f6a62") + kneel(1260, -1, "#7a3a3a") + kneel(1420, -1, "#b0453a"))


@pic("18_shuttered_house")
def _():
    taps = "".join(line(x, y, x + dx, y + dy, "#ffe6a0", 6, op(.9)) for x, y, dx, dy in ((590, 430, -40, -30), (610, 470, -50, 0), (1010, 430, 40, -30), (990, 470, 50, 0)))
    return (sky("#12173a", "#2f2c56", "#6a4a66") + stars(18, 110, 380) + moon(1320, 160, 50) + hills(600, 20, "#1d1a30", 18) + ground(740, "#2a2230", "#120e18") + hut(380, 780, 2.0, shut=True) + taps + smoke(1030, 90, 1.0, .4)
            + fence(840, 150, 0, 330) + fence(840, 150, 1290, W) + gent(200, 880, .8, coat="#2a2434", hat=True, hair="#3a2a20") + lady(1440, 880, .8, flip=-1, dress="#3a2440", kerchief="#7a2e30"))


@pic("19_troika")
def _():
    dust = "".join(circ(R(i).uniform(0, 520), R(i + 9).uniform(700, 860), R(i + 3).uniform(20, 70), "#d9c49a", op(.35)) for i in range(40))
    speed = "".join(line(40, y, 330, y, CREAM, 6, op(.5)) for y in (330, 400, 470))
    return (sky("#5a8ac0", "#f0d9a0", "#e8a870") + hills(540, 36, "#8a9a58", 19) + church(300, 540, .4, "#e9e0cc") + hills(660, 20, "#6a7a38", 20) + ground(710, "#9a8048", "#4a3a20") + dust + speed
            + troika(1150, 830, 1.15) + calash(520, 830, 1.2) + cossack(715, 640, .7, r=(130, -300), sit=True) + cossack(810, 650, .68, l=(-90, -320), r=(70, -200), sit=True) + path("M805 440 Q880 340 960 420 Q1040 480 1060 400", "none", "#3a2418", 7) + platov(455, 640, .72, r=(130, -190), mouth="open", sit=True))


@pic("20_roof_off")
def _():
    roof = g(poly([(-250, 0), (0, -160), (250, 0)], "#3a2a2a") + poly([(-170, -6), (0, -112), (170, -6)], "#5a3a2a") + rect(90, -150, 40, 80, "#4a3030"), 960, 270).replace("translate(960 270) scale(1.000 1.000)", "translate(990 250) rotate(17)")
    beam = f'<g transform="rotate(-27 450 640)">{rect(150, 620, 640, 44, WOOD, 20)}</g>'
    spiral = path("M800 470 C700 440 760 340 840 380 C920 420 860 480 800 440 C690 370 800 220 900 290 C1010 370 880 410 850 330 C810 220 900 110 1000 160", "none", "#c9e09a", 16, op(.75))
    return (tula_town() + ground(700, "#8a7448", "#4a3a24") + hut(590, 790, 1.35, lit=True, roof=False) + spiral + roof + beam + cossack(240, 870, 1.0, l=(60, -270), r=(120, -250)) + cossack(430, 890, 1.0, l=(30, -260), r=(110, -270))
            + cossack(1330, 860, .95, l=(-120, -300), r=(110, -310)) + lefty(900, 640, .62, mouth="open"))


@pic("21_open_casket")
def _():
    return (sky("#6a94bc", "#f0d9a8") + ground(660, "#8a7448", "#4a3a24") + hut(60, 700, .8) + calash(1180, 800, 1.3) + casket(780, 650, 2.0) + flea(790, 400, .3, glowing=False) + circ(790, 360, 90, "none", f'stroke="{GOLD}" stroke-width="5" stroke-dasharray="6 14"')
            + platov(430, 880, 1.35, r=(170, -140), mouth="open") + master(1130, 890, 1.15, flip=-1, r=(60, -140)) + lefty(1340, 890, 1.15, mouth="smile") + master(1500, 896, 1.1, shirt="#7a3a3a", beard="#2a1a12"))


@pic("22_lefty_in_calash")
def _():
    dust = "".join(circ(R(i).uniform(0, 420), R(i + 19).uniform(720, 880), R(i + 13).uniform(20, 60), "#d9c49a", op(.35)) for i in range(35))
    return (sky("#4a6a9a", "#e8b480", "#c9786a") + hills(540, 36, "#6a6a4a", 22) + hills(660, 20, "#4a5030", 23) + ground(710, "#8a7040", "#3a2c1a") + dust + troika(1190, 840, 1.0) + calash(600, 840, 1.55)
            + platov(500, 620, .95, sit=True, r=(120, -150), mouth="open") + lefty(720, 640, .72, sit=True, apron=False, mouth="sad", l=(-80, -230), r=(60, -150)) + cossack(850, 610, .68, sit=True, r=(120, -280)))


@pic("23_behind_stove")
def _():
    return (day_room("#7a5a6a", "#563a4c", "#8a5a38") + column(150) + door(1130, 660, 260, 520, "#e9e2d4", True) + stove(520, 700, 1.15, True) + casket(870, 700, .75, False) + platov(1000, 870, 1.25, flip=-1, r=(120, -90), l=(-20, -280), mouth="sad")
            + chandelier(380, 140, .6))


@pic("24_princess_key")
def _():
    return (day_room("#9a6a5a", "#74463e", "#7a4a2a") + drapes() + chandelier(800, 150, .8) + table(800, 640, 620, "#27437a") + casket(1010, 640, .8) + flea(760, 630, .75, key=False) + key(870, 590, .9)
            + lady(480, 880, 1.2, dress="#e8b8c4", hair="#c9a05a", r=(200, -190), mouth="sad") + tsar(1250, 884, 1.25, flip=-1, who="nik", r=(90, -170)) + platov(1440, 890, 1.15, flip=-1, mouth="open"))


@pic("25_porch")
def _():
    steps = "".join(rect(300 - i * 50, 640 + i * 50, 1000 + i * 100, 54, ["#d9d2c4", "#c4bcae"][i % 2]) for i in range(5))
    return (sky("#6a8ab8", "#e8d4b0") + rect(260, 90, 1080, 560, "#d9b06a") + "".join(column(x, 640, 480) for x in (380, 620, 980, 1220)) + door(700, 640, 200, 420, "#5a2f22") + poly([(220, 100), (800, -40), (1380, 100)], "#e9e2d4")
            + ground(840, "#8a7a60", "#4a3c2c") + steps + platov(640, 780, 1.15, r=(150, -270), l=(-100, -190), mouth="open") + lefty(900, 800, 1.05, apron=False, mouth="sad", l=(-70, -150), r=(70, -150))
            + gent(200, 880, .95, coat="#2f4a45", hat=False, hair="#9a9490", mouth="smile") + cossack(1420, 880, 1.0, flip=-1, mouth="calm"))


@pic("26_smallscope")
def _():
    cushion = path("M-220 0 Q-250 -60 -200 -70 Q0 -44 200 -70 Q250 -60 220 0 Q0 30 -220 0 Z", "#8c2f2a") + "".join(circ(x, -34, 13, GOLD) for x in (-224, 224)) + path("M-200 -20 Q0 6 200 -20", "none", GOLD, 5)
    return (day_room("#34506a", "#22364c", "#7a4a2a") + drapes() + chandelier(380, 150, .7) + table(800, 660, 640, "#7a2430") + g(cushion, 800, 660) + smallscope(800, 610, 1.25)
            + tsar(480, 884, 1.35, who="nik", r=(150, -250), mouth="sad") + platov(1180, 890, 1.2, flip=-1, mouth="sad") + gent(1400, 890, 1.05, flip=-1, coat="#4a2a44", hat=False, hair="#e8e2d6"))


@pic("27_lefty_before_tsar")
def _():
    carpet = poly([(660, 660), (940, 660), (1180, 900), (420, 900)], "#8c2f2a") + path("M668 668 L450 892 M932 668 L1150 892", "none", GOLD, 6)
    return (day_room("#c9b080", "#a08458", "#8a5a38") + column(130) + column(330) + column(1270) + column(1470) + chandelier(800, 160, 1.0) + carpet + tsar(1050, 860, 1.4, flip=-1, who="nik", r=(80, -190), mouth="calm")
            + lefty(640, 870, 1.3, apron=False, mouth="smile", l=(-70, -140), r=(80, -230), extra=poly([(6, -110), (46, -110), (56, -60), (10, -70)], "#3d3a4a")) + gent(200, 880, 1.05, coat="#2f5a45", hat=False, hair="#e8e2d6", mouth="sad") + gent(380, 886, 1.05, coat="#4a2a44", hat=False, hair="#9a9490", mouth="open") + platov(1420, 890, 1.15, flip=-1, mouth="sad"))


@pic("28_horseshoe")
def _():
    lens = circ(800, 440, 420, "#d9ecfa") + circ(800, 440, 420, "none", 'stroke="#b8863a" stroke-width="40"') + circ(800, 440, 386, "none", 'stroke="#f3cd7a" stroke-width="8"')
    leg = path("M660 60 Q640 250 740 330 L790 470", "none", STEEL2, 90) + path("M668 70 Q660 240 748 322", "none", STEEL, 24) + circ(750, 330, 56, STEEL) + ell(800, 500, 90, 50, STEEL2)
    shoe = path("M610 720 C560 520 700 470 810 470 C920 470 1060 520 1010 720 L930 716 C960 580 890 548 810 548 C730 548 660 580 690 716 Z", "#e0a83c") + "".join(rect(x - 16, y - 16, 32, 32, "#5a3a14", 4) + circ(x, y, 7, "#fff0c0") for x, y in ((648, 670), (662, 580), (730, 520), (890, 520), (958, 580), (972, 670)))
    name = f'<text x="812" y="518" text-anchor="middle" font-family="Georgia, serif" font-size="30" fill="#5a3a14">ТУЛА</text>'
    return room("#2a2350", "#171333", "#2a1a14", 900, False) + glow(800, 440, 700, "#ffe0a0", .4) + lens + leg + shoe + name + line(1110, 730, 1330, 900, "#8a5b2a", 70) + stars(28, 40, 880, .5)


@pic("29_bathhouse")
def _():
    tub = path("M-190 -190 L-160 0 L160 0 L190 -190 Z", "#9a6a3c") + "".join(line(x, -186, x * .85, -4, "#6a432a", 5) for x in range(-150, 180, 50)) + rect(-185, -150, 370, 18, "#4a4a52") + rect(-170, -50, 340, 18, "#4a4a52") + ell(0, -190, 190, 40, "#cfe6f4")
    bubbles = "".join(circ(R(i).uniform(380, 720), R(i + 33).uniform(520, 600), R(i + 7).uniform(14, 40), "#fff", op(.85)) for i in range(40))
    caftan = path("M-90 -40 L-60 -330 L60 -330 L90 -40 Z", "#8c2f2a") + path("M-60 -320 L-130 -140 L-100 -128 L-44 -240 Z M60 -320 L130 -140 L100 -128 L44 -240 Z", "#8c2f2a") + "".join(rect(-40, -300 + i * 44, 80, 12, GOLD, 6) for i in range(6)) + line(-80, -345, 80, -345, WOOD, 10)
    return (room("#8a6240", "#5f4028", "#4a3020", 660, False) + "".join(rect(0, y, W, 6, "#3a2414", e=op(.6)) for y in range(60, 660, 80)) + stove(60, 700, 1.0, True) + lefty(550, 700, 1.25, apron=False, coat="#e9b98f", mouth="open", l=(-100, -200), r=(100, -200)) + g(tub, 550, 800, 1.25) + bubbles
            + worker(900, 860, 1.15, flip=-1, r=(140, -270), shirt="#e8e2d6") + g(caftan, 1260, 620) + table(1260, 640, 300) + samovar(1240, 630, .8) + smoke(500, 330, 1.2, .35) + smoke(900, 260, 1.4, .3))


@pic("30_road_london")
def _():
    signs = "".join(rect(x, 470, 16, 260, WOOD) + rect(x - 80, 450, 176, 56, CREAM, 8) + f'<text x="{x+8}" y="490" text-anchor="middle" font-family="Georgia, serif" font-size="32" fill="#3a2418">{t}</text>' for x, t in ((170, "ПИТЕР"), (1420, "LONDON")))
    far = spire(430, 600, .7, "#5a4a6a") + rect(620, 480, 90, 120, "#6a5a7a") + poly([(610, 480), (665, 400), (720, 480)], "#4a3a5a") + church(980, 600, .45, "#6a5a7a") + rect(1180, 380, 70, 220, "#5a4a6a") + circ(1215, 420, 24, CREAM) + poly([(1170, 382), (1215, 310), (1260, 382)], "#4a3a5a")
    notes = "".join(ell(x, y, 15, 11, "#3a2a5a") + line(x + 13, y, x + 13, y - 52, "#3a2a5a", 6) for x, y in ((520, 330), (620, 260), (730, 300), (850, 230)))
    return (sky("#7aa8cc", "#f4dca8", "#e8a880") + hills(570, 24, "#8a8aa0", 30) + far + hills(660, 18, "#6a7a48", 31) + ground(700, "#8a7a48", "#40341e") + path("M0 800 Q800 760 1600 800 L1600 900 L0 900 Z", "#b89868") + signs + troika(1040, 830, .85) + calash(580, 830, 1.2) + lefty(520, 620, .75, sit=True, apron=False, coat="#8c2f2a", mouth="open", r=(90, -280), l=(-100, -260)) + gent(660, 630, .72, sit=True, coat="#2f4a45") + bottle(630, 450, .6) + notes)


def tavern(wall="#6a3a2a", wall2="#48261c"):
    return room(wall, wall2, "#4a2f1e", 660, False) + "".join(rect(x, 0, 18, 660, "#2a160e") for x in (40, 520, 1060, 1540)) + rect(0, 60, W, 30, "#2a160e")


@pic("31_inn_table")
def _():
    pudding = ell(0, 0, 120, 24, "#dfe4ee") + path("M-80 -6 Q-76 -110 0 -112 Q76 -110 80 -6 Z", "#5a2a1c") + path("M-70 -70 Q-84 -170 -30 -150 Q-20 -230 20 -170 Q64 -210 56 -140 Q96 -130 70 -66 Q30 -100 0 -84 Q-36 -104 -70 -70 Z", "#6ab4ff", e=op(.85)) + path("M-40 -90 Q-30 -160 0 -132 Q24 -170 40 -92 Z", "#ffd070", e=op(.9))
    return (tavern() + nightwin(620, 130, 320, 300, sk=("#2a3a5a", "#7a7a8a")) + shelf_bottles(1100, 260) + lefty(520, 800, 1.3, sit=True, apron=False, coat="#8c2f2a", l=(-90, -150), r=(10, -240), mouth="open") + table(760, 650, 820, "#e8e0d0")
            + glow(850, 560, 240, "#8ac4ff", .5) + g(pudding, 880, 650) + bottle(1070, 650, 1.0, "#6ac47a") + glass(560, 660, 1.0) + gent(1330, 870, 1.15, flip=-1, hat=False, coat="#2c2a34", r=(150, -190)))


def shelf_bottles(x, y):
    return rect(x, y, 400, 16, "#2a160e") + "".join(bottle(x + 40 + i * 64, y, .7, ["#2f5a45", "#7a2e30", "#a8762e", "#27437a"][i % 4]) for i in range(6))


@pic("32_toast")
def _():
    return (tavern("#7a4a30", "#563220") + shelf_bottles(120, 260) + shelf_bottles(1080, 260) + chandelier(800, 150, .8)
            + gent(330, 830, 1.2, r=(150, -300), mouth="smile") + gent(580, 810, 1.1, coat="#2f4a45", hair="#d9a85a", r=(120, -300), mouth="smile") + lefty(850, 800, 1.3, apron=False, coat="#8c2f2a", l=(-30, -190), r=(110, -310), mouth="smile") + gent(1130, 810, 1.1, flip=-1, coat="#6a2c3a", hair="#3a2a20", r=(150, -300), mouth="smile") + gent(1390, 830, 1.2, flip=-1, coat="#2c2a44", hat=False, r=(140, -280), mouth="open")
            + glass(520, 465, 1.0) + glass(730, 470, .9) + glass(990, 400, 1.2) + glass(960, 475, .9) + glass(1220, 500, 1.0) + table(800, 690, 1240, "#e8e0d0") + "".join(bottle(x, 690, .9) for x in (420, 900, 1220)))


@pic("33_questions")
def _():
    board = rect(980, 130, 420, 280, "#2a3a34", 10) + rect(970, 120, 440, 20, WOOD) + "".join(f'<text x="1190" y="{200 + i*58}" text-anchor="middle" font-family="Georgia, serif" font-size="46" fill="#e8e8e0">{t}</text>' for i, t in enumerate(("2 + 2 = 4", "5 × 5 = 25", "F = m a", "?")))
    siphon = rect(-30, -150, 60, 150, "#a8d4e8", 20, op(.85)) + rect(-18, -196, 36, 50, "#c8d2e0", 8) + path("M16 -186 L52 -180 L52 -164", "none", "#8d98a8", 8) + "".join(circ(a, c, 6, "#fff", op(.8)) for a, c in ((-10, -40), (8, -80), (-4, -118)))
    return (day_room("#8a9a8a", "#66766a", "#6a4228") + nightwin(200, 120, 320, 340, sk=("#bcd8ea", "#f0e0c0"), view=spire(360, 460, .55, "#6a6a8a")) + board + lefty(520, 800, 1.2, sit=True, apron=False, coat="#8c2f2a", mouth="sad", r=(10, -330), l=(-60, -150))
            + table(800, 660, 620, "#2f4a45") + g(siphon, 700, 660) + rect(830, 640, 150, 18, "#e8e2d6") + rect(838, 626, 134, 16, "#7a2e30") + gent(1080, 850, 1.2, flip=-1, hat=False, r=(130, -250), mouth="open") + gent(1360, 860, 1.2, flip=-1, coat="#2c2a44", hair="#9a9490"))


def parlour():
    fire = rect(120, 380, 360, 280, "#d9d2c4") + rect(100, 360, 400, 36, "#b8b0a2") + rect(190, 460, 220, 200, "#17100f", 90) + glow(300, 590, 230, "#ff9a4a", .8) + path("M240 650 q20 -140 56 -60 q20 -90 60 60 Z", "#ffb35a") + rect(180, 280, 70, 80, GOLD, 30) + circ(215, 316, 22, CREAM)
    return day_room("#5a7a6a", "#3f5a4e", "#6a3a28") + fire


@pic("34_english_parlour")
def _():
    return (parlour() + nightwin(1160, 130, 300, 360, view=spire(1300, 490, .55, "#121830"), curtain="#7a2430") + lefty(660, 800, 1.2, sit=True, apron=False, coat="#8c2f2a", l=(-110, -220), r=(40, -180), mouth="sad") + table(900, 680, 380, "#e8e0d0") + samovar(900, 668, .55, True) + cup(1010, 674, 1.0)
            + gent(1150, 850, 1.2, flip=-1, hat=False, r=(150, -220), mouth="smile") + gent(1400, 862, 1.15, flip=-1, hat=False, coat="#6a2c3a", hair="#d9a85a", mouth="smile"))


@pic("34b_matchmaker")
def _():
    lace = "".join(circ(x, 150 + 22 * math.sin(x / 40), 20, "#fff", op(.9)) + circ(x, 150 + 22 * math.sin(x / 40), 7, "#7a2e30") for x in range(500, 1130, 36))
    return (day_room("#b8744a", "#925432", "#8a5a38") + nightwin(540, 130, 540, 340, sk=("#aecbe0", "#f0e0c0"), view=church(900, 470, .5, "#e9e0cc") + tree(640, 470, .5, "#5a4434", "#7f9a6a")) + lace + icons(260, 300, 1.2)
            + lady(420, 876, 1.2, dress="#7a5a2a", kerchief="#b8332c", r=(150, -230), mouth="smile") + table(780, 660, 520, "#e8e0d0") + samovar(780, 648, .9) + cup(640, 656) + cup(920, 656)
            + lady(1130, 876, 1.15, flip=-1, dress="#2f5a8a", hair="#c9a05a", kerchief="#e8e2d6", mouth="smile") + lefty(1400, 886, 1.15, flip=-1, apron=False, coat="#d9d2c2", mouth="smile"))


@pic("35_english_ladies")
def _():
    monkey = path("M-10 -60 q-90 30 -60 -60", "none", "#8a5a30", 14) + ell(0, -50, 38, 52, "#8a5a30") + path("M-46 -70 Q0 -120 46 -70 L60 -10 Q0 10 -60 -10 Z", "#6a2c56") + circ(0, -128, 34, "#8a5a30") + ell(0, -122, 22, 24, SKIN) + circ(-8, -130, 4, INK) + circ(8, -130, 4, INK) + path("M-8 -112 q8 8 16 0", "none", INK, 3) + circ(-36, -132, 12, "#8a5a30") + circ(36, -132, 12, "#8a5a30")
    return (parlour() + chandelier(900, 150, .7) + lady(640, 876, 1.2, dress="#c96a8a", bonnet="#f0d060", mouth="smile") + lady(940, 868, 1.15, dress="#5a8ac0", hair="#c9a05a", bonnet="#e8e2d6", r=(80, -250)) + lady(1220, 878, 1.2, flip=-1, dress="#6aa87a", hair="#3a2418", bonnet="#c95a5a")
            + g(monkey, 220, 360, 1.0) + lefty(1470, 884, 1.15, flip=-1, apron=False, coat="#8c2f2a", mouth="sad", l=(-70, -140), r=(20, -230)))


def works_hall():
    out = day_room("#a8866a", "#7a5a48", "#5a4034")
    out += "".join(path(f"M{x} 400 L{x} 190 Q{x+100} 80 {x+200} 190 L{x+200} 400 Z", "#cfe0ee") + line(x + 100, 130, x + 100, 400, "#5a3a2a", 10) + line(x, 260, x + 200, 260, "#5a3a2a", 10) for x in (120, 440, 760))
    wheel = lambda x, y, r: circ(x, y, r, "none", 'stroke="#3a3440" stroke-width="24"') + "".join(line(x, y, x + r * math.cos(a * math.pi / 4), y + r * math.sin(a * math.pi / 4), "#3a3440", 14) for a in range(8)) + circ(x, y, 24, GOLD)
    return out + wheel(1340, 260, 150) + wheel(1140, 420, 80) + path("M1250 140 L1070 380 M1430 380 L1170 490", "none", "#2a1a12", 12)


@pic("36_english_works")
def _():
    table_ = rect(500, 180, 190, 250, CREAM, 6) + "".join(line(510, 220 + i * 34, 680, 220 + i * 34, "#7a6a58", 3) for i in range(6)) + "".join(line(550 + i * 46, 190, 550 + i * 46, 420, "#7a6a58", 3) for i in range(3)) + circ(595, 180, 8, INK)
    bench = rect(80, 660, 800, 40, WOOD) + rect(120, 700, 30, 110, "#4a2f1e") + rect(800, 700, 30, 110, "#4a2f1e")
    return (works_hall() + table_ + worker(260, 780, 1.1, r=(90, -140)) + worker(660, 780, 1.1, flip=-1, hair="#c9a05a", r=(110, -180)) + bench + gun(420, 640, .8) + rect(560, 610, 130, 50, "#2a3a34", 6) + f'<text x="625" y="645" text-anchor="middle" font-family="Georgia, serif" font-size="30" fill="#e8e8e0">3×7</text>'
            + gent(1120, 866, 1.15, r=(130, -230), mouth="smile") + lefty(1380, 874, 1.2, flip=-1, apron=False, coat="#8c2f2a", mouth="smile"))


@pic("37_gun_barrel")
def _():
    rack = rect(960, 120, 560, 24, WOOD) + rect(960, 520, 560, 24, WOOD) + "".join(gun(1030 + i * 90, 330, .78, -90) for i in range(6))
    barrel = rect(250, 420, 560, 90, "#8d98a8", 12) + rect(250, 432, 560, 18, "#c8d2e0") + ell(810, 465, 24, 46, "#2a2430") + path("M80 470 L270 410 L270 520 L80 600 Z", WOOD)
    return (day_room("#6a6a72", "#484852", "#5a4034") + rack + barrel + lefty(1040, 880, 1.45, flip=-1, apron=False, coat="#8c2f2a", l=(-70, -140), r=(148, -286), mouth="sad") + gent(1400, 880, 1.15, flip=-1, hat=False, r=(70, -190), mouth="open") + glow(815, 465, 120, "#fff2c0", .6))


@pic("38_ship_deck")
def _():
    deck = rect(0, 640, W, 260, "#8a5a38") + "".join(line(800 + i * 90, 640, 800 + i * 230, 900, "#4a2f1e", 4) for i in range(-10, 11))
    rail = rect(0, 540, W, 24, "#4a2f1e") + "".join(rect(x, 560, 18, 90, "#6a432a") for x in range(20, W, 90))
    tarp = path("M130 640 Q210 380 470 420 Q640 450 650 640 Z", "#5a6a4a") + path("M200 560 Q330 470 560 520", "none", "#3a4a30", 7)
    return (sky("#4a5a7a", "#a8a8a8") + ship(1320, 470, .32) + waves(450, 38, "#4a6a7a", "#1c2c3c", "#e8f0f4") + deck + rail + rect(980, 60, 30, 620, "#4a2f1e") + path("M1010 100 Q1260 180 1010 420 Z", "#d9d2c0") + line(995, 70, 300, 640, "#2a1a12", 6) + tarp
            + lefty(420, 820, 1.2, sit=True, apron=False, coat="#5a6a8a", mouth="sad", r=(110, -230), l=(-50, -140), extra=path("M-44 -262 Q-50 -340 0 -340 Q50 -340 44 -262 Q30 -316 0 -314 Q-30 -316 -44 -262 Z", "#7a5a3a") + circ(14, -150, 14, GOLD) + circ(14, -150, 9, CREAM))
            + gent(1230, 870, 1.15, flip=-1, coat="#2c3a4a", r=(140, -250)))


def cabin_sea(storm=True):
    return (sky("#2a3050", "#5a6070", "#7a7a80") + "".join(ell(x, y, 260, 70, "#1c2038", op(.8)) for x, y in ((200, 80), (620, 140), (1100, 60), (1480, 160))) + waves(420, 41, "#3a5a6a", "#0f1c2c", "#cfe0e8"))


def skipper(x, y, s=1.0, flip=1, **kw):
    kw.setdefault("l", (-62, -128)); kw.setdefault("r", (62, -128))
    return worker(x, y, s, flip, shirt="#27437a", apron="#27437a", hair="#c9622e", **kw)


@pic("39_two_drinkers")
def _():
    barrel = path("M-110 -190 Q-150 -95 -110 0 L110 0 Q150 -95 110 -190 Z", "#8a5a38") + rect(-132, -150, 264, 16, "#3a3440") + rect(-132, -56, 264, 16, "#3a3440") + ell(0, -190, 110, 24, "#a8764a")
    return (cabin_sea() + sleet(39, 90) + rect(0, 660, W, 240, "#6a432a") + "".join(rect(0, y, W, 5, "#3a2418") for y in range(700, 900, 52)) + rect(0, 560, W, 22, "#3a2418") + "".join(rect(x, 574, 16, 90, "#4a2f1e") for x in range(30, W, 110))
            + lefty(490, 850, 1.35, sit=True, apron=False, coat="#5a6a8a", r=(150, -230), mouth="smile") + skipper(1110, 850, 1.35, flip=-1, sit=True, r=(150, -230), mouth="smile") + g(barrel, 800, 850) + bottle(800, 660, 1.2) + glass(690, 540, 1.4) + glass(910, 540, 1.4))


@pic("40_sea_devil")
def _():
    devil = (lambda x, col: g(path("M-120 0 Q-130 -190 0 -200 Q130 -190 120 0 Z", col) + path("M-80 -150 Q-130 -260 -70 -290 Q-80 -220 -40 -180 Z M80 -150 Q130 -260 70 -290 Q80 -220 40 -180 Z", col) + circ(-40, -110, 28, "#fff2a0") + circ(40, -110, 28, "#fff2a0") + circ(-34, -108, 11, INK) + circ(34, -108, 11, INK) + path("M-52 -54 Q0 -8 52 -54 Q0 -36 -52 -54 Z", INK) + path("M120 -40 q90 -10 60 -120 l30 20 l-4 -48 l-42 30", "none", col, 14), x, 700, 1.0))
    ship_side = path("M-20 330 L700 380 Q640 700 560 900 L-20 900 Z", "#4a2f1e") + path("M-20 330 L700 380", "none", GOLD, 20) + "".join(path(f"M-20 {440 + i*90} L{680 - i*34} {480 + i*88}", "none", "#2a1a12", 6) for i in range(5))
    return (cabin_sea() + sleet(40, 110) + devil(1180, "#a4491f") + waves(640, 42, "#2c4a5a", "#0a1420", "#cfe0e8", 5) + ship_side + lefty(240, 410, .9, apron=False, coat="#5a6a8a", r=(160, -230), mouth="open") + skipper(470, 425, .9, r=(150, -200), l=(60, -250), mouth="open"))


@pic("41_petersburg_quay")
def _():
    cart = lambda x: rect(x - 150, 720, 300, 60, WOOD, 8) + circ(x - 90, 800, 52, "none", 'stroke="#1d1316" stroke-width="16"') + circ(x + 90, 800, 52, "none", 'stroke="#1d1316" stroke-width="16"') + ell(x, 712, 120, 34, "#8a7a5a")
    return (sky("#6a7a9a", "#c9bcb0", "#d9b090") + spire(380, 470, .85, "#4a5070") + row_houses(520, 41, x0=620) + waves(520, 43, "#5a7080", "#2a3a48", "#dfe8ee", 5) + ship(220, 640, .55) + quay(660) + cart(560) + cart(1130)
            + skipper(560, 735, .55, sit=True, mouth="smile") + lefty(1130, 740, .55, sit=True, apron=False, coat="#5a6a8a", mouth="sad") + gent(300, 880, .95, r=(120, -220)) + cossack(1420, 880, .95, flip=-1, mouth="calm"))


@pic("42_embassy_bed")
def _():
    pill = ell(0, 0, 40, 26, "#3a3a44") + path("M-24 -8 q20 -14 44 -4", "none", "#8a8a98", 5)
    return (room("#6a2c3a", "#481c28", "#4a2a1c") + drapes("#2f4a45") + nightwin(620, 120, 320, 330, moonxy=(860, 200)) + bed(360, 820, 1.35, "#c9a060") + g(skipper(0, 0, .8, mouth="smile"), 0, 0).replace("translate(0 0) scale(0.800 0.800)", "translate(690 600) rotate(-72) scale(0.8)", 1)
            + path("M650 600 Q900 520 1200 610 L1210 690 Q900 700 660 680 Z", "#7a5232") + table(1370, 650, 260) + g(pill, 1360, 636) + candle(1440, 642, .9) + gent(220, 880, 1.15, hat=False, coat="#2c2a34", hair="#9a9490", r=(140, -260)) + gent(1180, 890, 1.1, flip=-1, hat=False, coat="#4a4a3a", r=(90, -230), mouth="smile"))


@pic("43_sledge_night")
def _():
    sledge = path("M-240 -20 L220 -20 Q290 -30 280 -110", "none", "#1d1316", 18) + path("M-200 -40 L-220 -140 L140 -130 L180 -40 Z", "#3a2a30") + line(-140, -36, -140, -18, "#1d1316", 12) + line(100, -36, 100, -18, "#1d1316", 12)
    lamp = lambda x: rect(x, 380, 16, 340, "#14101a") + glow(x + 8, 370, 160, LAMP, .6) + rect(x - 18, 340, 52, 50, "#e8c66a", 6)
    return (sky("#0f1432", "#27284c", "#4a3a5a") + row_houses(660, 43, ("#34304a", "#2c2a40", "#3c3450"), lit=True) + ground(660, "#8a92b0", "#4a5272") + lamp(170) + lamp(1420)
            + troika(1110, 820, .62) + g(sledge, 660, 830, 1.15) + cossack(840, 700, .72, sit=True, mouth="calm") + g(lefty(0, 0, .85, apron=False, coat="#5a6a8a", mouth="sad"), 0, 0).replace("translate(0 0) scale(0.850 0.850)", "translate(735 715) rotate(-78) scale(0.85)", 1)
            + worker(300, 870, 1.0, shirt="#2a3a2a", apron="#2a3a2a", r=(130, -180)) + snow(43, 280))


@pic("44_corridor")
def _():
    walls = (vgrad(0, 0, W, H, "#4a5a5a", "#2a3436") + poly([(0, 0), (620, 230), (620, 560), (0, 900)], "#5a6a68") + poly([(1600, 0), (980, 230), (980, 560), (1600, 900)], "#4e5e5e")
             + poly([(620, 560), (980, 560), (1600, 900), (0, 900)], "#3a302c") + rect(620, 230, 360, 330, "#2a3234"))
    doors = "".join(poly([(x0, y0), (x1, y1), (x1, y2), (x0, y3)], "#1d2224") for x0, y0, x1, y1, y2, y3 in ((120, 200, 260, 250, 720, 810), (380, 290, 470, 322, 640, 690), (1480, 200, 1340, 250, 720, 810), (1220, 290, 1130, 322, 640, 690)))
    return (walls + doors + window(755, 300, 90, 140, False, "#17191c", "#6a7aa0") + glow(800, 150, 330, LAMP, .45) + rect(792, 0, 16, 110, INK) + rect(768, 110, 64, 70, "#ffd98a", 20)
            + g(lefty(0, 0, 1.15, apron=False, coat="#8a8a9a", mouth="sad"), 0, 0).replace("translate(0 0) scale(1.150 1.150)", "translate(980 770) rotate(-80) scale(1.15)", 1))


@pic("45_platov_old")
def _():
    couch = path("M-340 -90 Q-380 -270 -270 -250 L-250 -150 L260 -150 Q290 -230 350 -200 L340 -80 Z", "#6a3a44") + rect(-340, -110, 690, 60, "#7a4450", 22) + rect(-320, -52, 26, 52, WOOD) + rect(300, -52, 26, 52, WOOD)
    return (room("#4a4054", "#2e2838", "#3a2820") + nightwin(130, 120, 300, 340, frost=True) + icons(1380, 260, 1.0) + g(couch, 560, 800) + platov(520, 790, 1.2, old=True, sit=True, medals=False, r=(110, -200), mouth="sad")
            + table(880, 680, 260) + candle(880, 668, 1.0) + skipper(1170, 870, 1.25, flip=-1, r=(150, -260), l=(-20, -230), mouth="open"))


@pic("46_last_words")
def _():
    blanket = path("M470 690 Q800 620 1240 700 L1260 790 Q850 830 470 780 Z", "#6a5a4a")
    lying = g(lefty(0, 0, 1.2, apron=False, coat="#d9d2c2", mouth="calm"), 0, 0).replace("translate(0 0) scale(1.200 1.200)", "translate(820 720) rotate(-84) scale(1.2)", 1)
    return (room("#2c3440", "#171c26", "#2a221e") + nightwin(200, 130, 280, 320, moonxy=(400, 210)) + rect(360, 740, 940, 40, "#2c1b14") + ell(470, 720, 130, 46, "#e8e2d6") + lying + blanket + candle(1420, 700, 1.4) + rect(1360, 700, 120, 24, "#2c1b14") + rect(1380, 720, 20, 140, "#2c1b14") + rect(1450, 720, 20, 140, "#2c1b14")
            + gent(1120, 700, 1.0, flip=-1, hat=False, coat="#1d2230", hair="#3a2a20", r=(150, -170), mouth="sad") + blanket)


@pic("47_crimea")
def _():
    tents = "".join(poly([(x - 110, 640), (x, 500), (x + 110, 640)], "#c9b894") + poly([(x - 24, 640), (x, 560), (x + 24, 640)], "#4a3a2a") for x in (260, 500, 1330))
    bricks = brickrow(1120, 850, 1.7) + path("M980 880 q80 -20 160 4 q60 14 130 -6", "none", "#c4603e", 16, op(.7))
    muskets = "".join(gun(640 + i * 52, 640 - (i % 2) * 8, .62, -90 + (i - 2) * 7) for i in range(5))
    return (sky("#6a5a6a", "#d99a68", "#f0c080") + ship(1000, 520, .22, sail="#8a7a70") + waves(520, 47, "#6a6a80", "#34344a", "#f0d0a0", 4) + hills(620, 20, "#8a6a44", 47) + tents + ground(680, "#9a7a4a", "#4a3420") + muskets
            + smoke(380, 420, 1.2, .45) + smoke(1200, 400, 1.5, .4) + cossack(300, 878, 1.0, mouth="sad", r=(70, -150)) + gun(380, 740, .7, -70) + bricks + crow(1460, 300, 1.1) + crow(1380, 230, .8))


@pic("48_tula_today")
def _():
    factory = rect(560, 330, 760, 340, "#9a4a3a") + "".join(poly([(560 + i * 152, 332), (560 + i * 152, 250), (712 + i * 152, 332)], "#5a2a28") for i in range(5))
    factory += "".join(window(600 + i * 90, 400 + j * 110, 48, 70, True, "#4a2018") for i in range(8) for j in range(2))
    factory += "".join(rect(x, 90, 56, 250, "#8a3a30") + rect(x - 8, 80, 72, 22, "#5a2a28") + smoke(x + 30, 60, 1.2, .5) for x in (1000, 1150, 1300))
    return (sky("#5a6a8a", "#c9a890", "#e8b890") + hills(560, 22, "#6a6a70", 48) + church(250, 620, .8, "#e9e0cc") + factory + ground(670, "#7a6a52", "#3a3026") + fence(760, 80, 0, 520, "#4a3a2c")
            + worker(720, 876, 1.0, r=(80, -130), mouth="smile") + worker(900, 880, 1.0, hair="#4a3a2a", shirt="#8a9aa8", mouth="calm") + master(1100, 884, 1.0, beard="#c9c4bd", r=(110, -210), mouth="smile") + hut(1260, 820, .65, lit=True))


@pic("49_smithy_lamp")
def _():
    anvil = path("M-190 -200 L150 -200 L150 -150 Q60 -150 60 -110 L80 -60 L110 -40 L-110 -40 L-80 -60 L-60 -110 Q-60 -150 -120 -156 Q-180 -170 -190 -200 Z", "#4a5468") + rect(-170, -200, 320, 14, "#8d98a8") + rect(-120, -40, 240, 40, WOOD)
    hammers = "".join(g(f'<g transform="rotate({a})">' + rect(-8, 0, 16, 170, WOOD, 6) + rect(-42, -24, 84, 40, "#6d788a", 8) + "</g>", x, 250) for x, a in ((260, -22), (360, -8), (460, 6)))
    return (room("#5a3a2a", "#2e1c16", "#33211a") + nightwin(1180, 130, 300, 320, moonxy=(1390, 200)) + rect(180, 235, 380, 22, "#2a1810") + hammers + icons(800, 270, 1.1) + glow(800, 600, 560, LAMP, .35) + g(anvil, 800, 820, 1.4)
            + flea(800, 540, .55, shoes=True) + candle(1230, 700, 1.2) + table(1230, 710, 300))


# ------------------------------------------------------------------ covers
def cover(title_lines, author, sub, fs):
    """3000x3000: the shod steel flea dancing over an anvil, a smallscope ring behind it."""
    b = vgrad(0, 0, 3000, 3000, "#16224a", "#4a1c22")
    r = R(91)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 2400), r.uniform(1.5, 5), CREAM, op(f"{r.uniform(.2, .7):.2f}")) for _ in range(180))
    b += glow(1500, 1550, 1100, "#ffe0a0", .45) + circ(1500, 1550, 760, "none", f'stroke="{GOLD}" stroke-width="14"') + circ(1500, 1550, 722, "none", f'stroke="{GOLD}" stroke-width="5"')
    b += "".join(circ(1500 + 800 * math.cos(a / 36 * math.pi), 1550 + 800 * math.sin(a / 36 * math.pi), 9, GOLD) for a in range(72))
    anvil = path("M-190 -200 L150 -200 L150 -150 Q60 -150 60 -110 L80 -60 L110 -40 L-110 -40 L-80 -60 L-60 -110 Q-60 -150 -120 -156 Q-180 -170 -190 -200 Z", "#20283c") + rect(-170, -200, 320, 12, "#8d98a8")
    b += g(anvil, 1500, 2330, 2.6) + flea(1500, 1812, 3.0, shoes=True)
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for i, t in enumerate(title_lines):
        txt += f'<text x="1500" y="{645 + i*(fs+10)}" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2480, 460, 6, GOLD) + rect(1370, 2510, 260, 3, GOLD)
    for i, t in enumerate(sub):
        txt += f'<text x="1500" y="{2660 + i*130}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{t}</text>'
    return svg(b + txt + "</g>", 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in P.items():
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    open("art/cover.svg", "w", encoding="utf-8").write(cover(["Lefty"], "NIKOLAI LESKOV", ["THE TALE OF THE CROSS-EYED SMITH", "AND THE STEEL FLEA · 1881"], 400))
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(["Левша"], "НИКОЛАЙ ЛЕСКОВ", ["СКАЗ О ТУЛЬСКОМ КОСОМ ЛЕВШЕ", "И О СТАЛЬНОЙ БЛОХЕ · 1881"], 400))
    print(len(P), "pictures + 2 covers")
