#!/usr/bin/env python3
"""The illustrations of The Shot: art/*.svg (1600x900) and the two covers (3000x3000). Flat storybook drawing in candlelight and dawn colours: the officers'
garrison town in warm browns and dark greens, the Count's house in cool blues. Silvio is always the same: tall, pale, black hair and moustache, a worn black frock
coat; the young Count in a light-blue hussar's dolman, later in a dark civil coat; the narrator in an army officer's green coat, later a civilian. The duels are
drawn with restraint: pistols point at the floor or the sky, nobody is shown being hit. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD = "#16131a", "#efe6d2", "#c79a4a"
SKIN, PALE, TAN = "#e6b792", "#e3d2bd", "#c78a62"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def rot(inner, a, x, y): return f'<g transform="rotate({a} {x} {y})">{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col="#ffd27a", o=0.7):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#0a0610" stop-opacity=".45"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- people (feet at 0,0; facing right; about 360 high)
def limb(pts, col, w, hand=None, hr=15):
    d = f"M{pts[0][0]} {pts[0][1]} " + " ".join(f"L{x} {y}" for x, y in pts[1:])
    out = path(d, "none", "#000", w + 4, op(.28)) + path(d, "none", col, w)
    if hand:
        out += circ(pts[-1][0], pts[-1][1], hr, hand)
    return out


def face(skin=SKIN, brow="#3a2418", mouth="calm", cheeks=False, eyes=True):
    b = ""
    if eyes:
        b += circ(-4, -314, 3.6, INK) + circ(19, -314, 3.6, INK)
    b += path("M-13 -324 q9 -6 18 -1 M12 -325 q9 -5 17 1", "none", brow, 4)
    b += path("M8 -312 q9 12 -1 16", "none", "#9a6a50", 3)
    if cheeks:
        b += ell(-10, -298, 9, 7, "#d86a5a", op(.6)) + ell(25, -298, 8, 7, "#d86a5a", op(.6))
    if mouth == "calm":
        b += path("M-1 -286 q8 3 17 0", "none", "#7a3a30", 3.5)
    elif mouth == "smile":
        b += path("M-5 -290 q13 14 27 -1", "none", "#8a2e28", 4)
    elif mouth == "laugh":
        b += path("M-7 -292 q15 24 30 -1 Z", "#7a2420")
    elif mouth == "sad":
        b += path("M-3 -283 q10 -8 20 0", "none", "#7a3a30", 3.5)
    elif mouth == "shout":
        b += ell(8, -284, 10, 11, "#5a1a18")
    return b



def legs(col, shoe="#16110e", stride=0, boots=False):
    b = limb([(-18, -150), (-22 - stride, -14)], col, 27) + limb([(18, -150), (24 + stride, -14)], col, 27)
    for x in (-22 - stride, 24 + stride):
        b += path(f"M{x-15} -22 L{x-16} 2 L{x+30} 2 C{x+32} -12 {x+16} -16 {x+12} -22 Z", shoe)
        if boots:
            b += rect(x - 15, -80, 28, 62, shoe)
    return b


KINDS = {
    "silvio": dict(coat="#1f1d27", dk="#121118", trou="#16151c", hair="#15110f", skin="#dcc6b0", collar="#2c2a36", cravat="#cfcabd", stache=True, boots=True),
    "officer": dict(coat="#2f4a3a", dk="#1f3226", trou="#3a3a4c", hair="#5a3a22", skin=SKIN, collar="#a8332c", epaulette=True, boots=True),
    "officer2": dict(coat="#34503f", dk="#22362a", trou="#3c3c50", hair="#22180f", skin="#e0b08c", collar="#a8332c", epaulette=True, boots=True),
    "officer3": dict(coat="#2c4636", dk="#1c2e22", trou="#363648", hair="#a8844a", skin=SKIN, collar="#a8332c", epaulette=True, stache=True, boots=True),
    "young": dict(coat="#4a6ea8", dk="#2c4a7a", trou="#e8e2d0", hair="#c9a45a", skin="#ecc3a0", collar="#4a6ea8", braid=True, boots=True),
    "count": dict(coat="#26324c", dk="#161e32", trou="#3a342e", hair="#6a4a2a", skin=SKIN, collar="#26324c", cravat="#f2eee2", boots=True),
    "narr": dict(coat="#2f4a3a", dk="#1f3226", trou="#3a3a4c", hair="#7a4a26", skin=SKIN, collar="#a8332c", epaulette=True, boots=True),
    "narr2": dict(coat="#5a4630", dk="#3a2c1c", trou="#403830", hair="#7a4a26", skin=SKIN, collar="#5a4630", cravat="#e8e2d0", whisker=True, boots=True),
    "soldier": dict(coat="#6a6a58", dk="#44443a", trou="#4a4a40", hair="#8a8478", skin="#d8a084", collar="#6a6a58", stache=True, boots=True),
    "servant": dict(coat="#6a2c34", dk="#42181e", trou="#2c2a34", hair="#3a2a1c", skin=SKIN, collar="#c9a45a", boots=True),
}


def pistol(x, y, ang=0, s=1.0, col="#2a2630"):
    b = path("M0 -7 L74 -9 L74 3 L14 5 Z", "#4a4650") + path("M-4 -8 C-22 -4 -28 12 -26 28 L-12 28 C-12 14 -6 8 12 4 Z", "#6a4428") + circ(-1, 0, 2.5, GOLD)
    return g(b, x, y, s, 1, f'transform="rotate({ang})"') if False else f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s})">{b}</g>'


def cherry(x, y, r=11, rot_=0):
    return (path(f"M{x} {y-r} q{r*.6:.0f} {-r*2.2:.0f} {r*1.6:.0f} {-r*2.6:.0f}", "none", "#3e5a2a", 3) + circ(x, y, r, "#9a1428") + circ(x - r * .3, y - r * .3, r * .28, "#e8566a", op(.7)))


def person(kind, x, y, s=1.0, flip=1, arms="down", mouth="calm", hat=None, back=False):
    K = KINDS[kind]
    coat, dk, skin = K["coat"], K["dk"], K["skin"]
    b = legs(K["trou"], boots=K.get("boots", False))
    b += path("M-42 -268 C-20 -284 24 -284 44 -268 L56 -92 L-56 -92 Z", coat) + path("M6 -262 L10 -96", "none", dk, 5)
    if K.get("braid"):
        b += "".join(path(f"M-24 {yy} L30 {yy}", "none", GOLD, 5) for yy in (-250, -226, -202, -178)) + "".join(circ(4, yy, 5, GOLD) for yy in (-250, -226, -202, -178))
    elif K.get("cravat"):
        b += path("M-14 -274 L6 -250 L22 -272 Z", K["cravat"]) + "".join(circ(12, yy, 4.5, "#d8b44a") for yy in (-226, -190, -154))
    else:
        b += "".join(circ(12, yy, 4.5, GOLD) for yy in (-236, -204, -172, -140))
    if K.get("epaulette"):
        b += ell(-36, -268, 20, 8, GOLD) + ell(40, -268, 20, 8, GOLD)
    b += path("M-40 -266 L-34 -290 C-18 -280 -4 -270 0 -262 Z", K["collar"]) + path("M42 -266 L38 -288 C26 -280 14 -270 8 -262 Z", K["collar"])
    b += rect(-8, -292, 22, 24, skin) + circ(4, -314, 32, skin) + face(skin, K["hair"], mouth, eyes=True)
    b += path("M-29 -314 C-38 -362 38 -366 38 -326 C20 -346 -10 -340 -29 -314 Z", K["hair"])
    if K.get("stache"):
        b += path("M-2 -296 q14 -7 28 -1 q-12 8 -28 1 Z", K["hair"])
    if K.get("whisker"):
        b += path("M-26 -316 q-8 24 6 34 q2 -16 4 -30 Z", K["hair"])
    if hat == "cap":
        b += path("M-30 -340 C-34 -376 40 -382 44 -342 L62 -334 L40 -330 Z", K["coat"]) + rect(-30, -346, 74, 12, K["collar"], 3)
    if hat == "redcap":
        b += path("M-30 -338 C-36 -376 42 -384 46 -340 C26 -350 -6 -352 -30 -338 Z", "#b8323a") + circ(14, -368, 6, "#1a0c0a") + circ(14, -368, 9, "none", 'stroke="#6a1018" stroke-width="2"') + path("M-30 -338 C-6 -352 26 -350 46 -340", "none", GOLD, 6) + path("M44 -352 q22 6 20 40", "none", GOLD, 5) + circ(64, -310, 8, GOLD)
    sl = coat
    if arms == "down":
        b += limb([(-34, -252), (-50, -196), (-46, -146)], sl, 23, skin, 13) + limb([(34, -252), (52, -196), (48, -146)], sl, 23, skin, 13)
    elif arms == "clasp":
        b += limb([(-34, -252), (-48, -190), (2, -170)], sl, 23, skin, 13) + limb([(34, -252), (48, -190), (8, -168)], sl, 23, skin, 13)
    elif arms == "pistol_down":
        b += limb([(-34, -252), (-50, -196), (-46, -146)], sl, 23, skin, 13) + limb([(34, -252), (56, -196), (66, -150)], sl, 23, skin, 13) + pistol(66, -150, 82, .9)
    elif arms == "aim":
        b += limb([(-34, -252), (-50, -196), (-40, -160)], sl, 23, skin, 13) + limb([(34, -254), (82, -262), (128, -266)], sl, 23, skin, 13) + pistol(128, -266, -2, .9)
    elif arms == "clean":
        b += limb([(-34, -252), (-50, -196), (-4, -176)], sl, 23, skin, 13) + limb([(34, -252), (58, -196), (22, -176)], sl, 23, skin, 13) + pistol(-26, -170, -6, .9)
    elif arms == "throw":
        b += limb([(-34, -252), (-50, -196), (-46, -146)], sl, 23, skin, 13) + limb([(34, -254), (80, -300), (60, -372)], sl, 23, skin, 13)
    elif arms == "pipe":
        b += limb([(-34, -252), (-48, -190), (2, -170)], sl, 23, skin, 13) + limb([(34, -252), (60, -204), (54, -282)], sl, 23, skin, 13)
        b += path("M52 -290 L96 -272", "none", "#3a2010", 7) + path("M92 -296 h22 l-4 26 q-8 6 -14 0 Z", "#5a2c14")
        b += "".join(path(f"M{110+i*10} {-308-i*30} q-20 -16 0 -30 q16 -12 2 -28", "none", "#dfe4ee", 6 - i, op(.5 - i * .1)) for i in range(4))
    elif arms == "point":
        b += limb([(-34, -252), (-50, -196), (-46, -146)], sl, 23, skin, 13) + limb([(34, -254), (84, -246), (132, -262)], sl, 23, skin, 13)
    elif arms == "letter":
        b += limb([(-34, -252), (-48, -190), (0, -176)], sl, 23, skin, 13) + limb([(34, -252), (66, -214), (50, -236)], sl, 23, skin, 13)
        b += path("M30 -270 L72 -264 L68 -222 L26 -228 Z", "#efe6d2") + "".join(path(f"M{34+k} {-262+k*.4:.0f} l30 2", "none", "#8a7a60", 2) for k in (0, 8, 16, 24))
    elif arms == "cards":
        b += limb([(-34, -252), (-50, -196), (-4, -190)], sl, 23, skin, 13) + limb([(34, -252), (56, -200), (30, -206)], sl, 23, skin, 13)
        b += "".join(path(f"M{4+k*7} -212 l-6 -34 l14 -2 l4 34 Z", "#f4eee0", e=op(.95)) for k in range(4))
    elif arms == "plead":
        b += limb([(-34, -252), (-70, -270), (-60, -330)], sl, 23, skin, 13) + limb([(34, -252), (74, -266), (64, -328)], sl, 23, skin, 13)
    elif arms == "wide":
        b += limb([(-34, -252), (-96, -230), (-130, -200)], sl, 23, skin, 13) + limb([(34, -252), (100, -230), (136, -200)], sl, 23, skin, 13)
    elif arms == "cap":
        b += limb([(-34, -252), (-50, -196), (-46, -146)], sl, 23, skin, 13) + limb([(34, -252), (62, -208), (88, -230)], sl, 23, skin, 13)
        b += path("M64 -226 C62 -256 112 -258 114 -226 Z", "#5a4a8a") + rect(62, -232, 54, 12, "#3a2e5a", 3)
        b += "".join(cherry(78 + k * 14, -250 + (k % 2) * 4, 8) for k in range(3))
    elif arms == "behind":
        b += limb([(-34, -252), (-50, -196), (-40, -150)], sl, 23, skin, 13)
    return g(b, x, y, s, flip)


def lady(x, y, s=1.0, flip=1, dress="#e8dcc8", hair="#4a3426", arms="clasp", mouth="calm", sash="#8a3a4a", faint=False):
    b = path("M-40 -180 L40 -180 C62 -110 96 -50 104 0 L-104 0 C-96 -50 -62 -110 -40 -180 Z", dress) + path("M-92 -26 Q0 -6 92 -26", "none", "#00000030", 8)
    b += path("M-40 -262 C-16 -280 20 -280 42 -262 L38 -178 L-38 -178 Z", dress) + path("M-38 -190 L38 -190 L38 -172 L-38 -172 Z", sash)
    b += path("M-34 -262 C-16 -250 22 -250 38 -262 L36 -274 C16 -284 -14 -284 -34 -274 Z", SKIN)
    b += circ(4, -312, 31, SKIN) + face(SKIN, hair, mouth)
    b += path("M-30 -306 C-44 -360 40 -368 38 -318 C20 -342 -8 -340 -30 -306 Z", hair) + circ(-12, -352, 21, hair) + "".join(path(f"M{-34+k*8} -346 q-6 22 4 34", "none", hair, 6) for k in range(3))
    if arms == "clasp":
        b += limb([(-34, -250), (-50, -190), (2, -176)], dress, 22, SKIN, 11) + limb([(34, -250), (52, -190), (8, -174)], dress, 22, SKIN, 11)
    elif arms == "gasp":
        b += limb([(-34, -250), (-52, -200), (-18, -262)], dress, 22, SKIN, 11) + limb([(34, -250), (58, -200), (30, -262)], dress, 22, SKIN, 11)
    elif arms == "reach":
        b += limb([(-34, -250), (-60, -214), (-84, -190)], dress, 22, SKIN, 11) + limb([(34, -250), (80, -224), (126, -232)], dress, 22, SKIN, 11)
    elif arms == "fan":
        b += limb([(-34, -250), (-50, -190), (2, -176)], dress, 22, SKIN, 11) + limb([(34, -250), (66, -204), (52, -250)], dress, 22, SKIN, 11)
        b += "".join(path(f"M52 -248 L{52 + 66 * math.cos(math.radians(a)):.0f} {-248 - 66 * math.sin(math.radians(a)):.0f} L{52 + 66 * math.cos(math.radians(a + 16)):.0f} {-248 - 66 * math.sin(math.radians(a + 16)):.0f} Z", "#d9b45a" if a % 32 else "#b8862f") for a in range(20, 132, 16))
    if faint:
        return rot(g(b, x, y, s, flip), 74 * flip, x, y)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- places and props
def bullet_holes(seed, x0, y0, w, h, n=140, col="#120e0c"):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c, rr = r.uniform(x0, x0 + w), r.uniform(y0, y0 + h), r.uniform(3, 7)
        out += circ(a, c, rr, col) + circ(a, c, rr + 3, "none", f'stroke="#00000060" stroke-width="2"')
        if r.random() < .3:
            out += path(f"M{a:.0f} {c:.0f} l{r.uniform(-14,14):.0f} {r.uniform(-14,14):.0f}", "none", "#00000050", 2)
    return out


def planks(x, y, w, h, col="#6a4a2c", gap="#3a2616", step=64):
    return rect(x, y, w, h, col) + "".join(line(x + a, y, x + a, y + h, gap, 4) for a in range(step, int(w), step))


def candle(x, y, s=1.0, lit=True):
    b = rect(x - 7 * s, y - 60 * s, 14 * s, 60 * s, "#efe6c8", 2) + rect(x - 22 * s, y - 4 * s, 44 * s, 8 * s, "#c79a4a", 3)
    if lit:
        b = glow(x, y - 90 * s, 170 * s, "#ffc96a", .55) + b + path(f"M{x} {y-60*s} q{-9*s:.0f} {-22*s:.0f} 0 {-40*s:.0f} q{9*s:.0f} {18*s:.0f} 0 {40*s:.0f}", "#ffd466") + circ(x, y - 70 * s, 4 * s, "#fff0b0")
    return b


def candelabra(x, y, s=1.0):
    b = rect(x - 6, y - 150 * s, 12, 150 * s, "#c79a4a") + rect(x - 40 * s, y - 8, 80 * s, 12, "#c79a4a", 4)
    b += path(f"M{x-70*s:.0f} {y-170*s:.0f} Q{x:.0f} {y-110*s:.0f} {x+70*s:.0f} {y-170*s:.0f}", "none", "#c79a4a", 7)
    return b + "".join(candle(x + d * s, y - 168 * s + abs(d) * .3, .55) for d in (-70, 0, 70))


def chair(x, y, s=1.0, col="#5a3420", seat="#8a3a34"):
    return g(rect(-40, -150, 12, 150, col) + rect(34, -150, 12, 150, col) + rect(-48, -150, 100, 18, seat, 6) + rect(-48, -330, 14, 190, col) + rect(-48, -330, 14, 16, "#c79a4a"), x, y, s)


def gabled(x, y, w, h, wall, roof, lit=True):
    b = rect(x, y - h, w, h, wall) + path(f"M{x-16} {y-h} L{x+w/2:.0f} {y-h-w*.28:.0f} L{x+w+16} {y-h} Z", roof)
    for a in range(int(x + 22), int(x + w - 40), 54):
        b += rect(a, y - h * .7, 30, 40, "#ffcc6a" if lit else "#2a3048") + line(a + 15, y - h * .7, a + 15, y - h * .7 + 40, "#3a2a20", 3)
    return b


def trees_bg(seed, y, n, col="#2f4a2a", s0=1.0, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, k = r.uniform(0, w), r.uniform(.7, 1.3) * s0
        out += rect(a - 6 * k, y - 80 * k, 12 * k, 82 * k, "#2a1e18") + ell(a, y - 130 * k, 70 * k, 70 * k, col) + ell(a - 30 * k, y - 100 * k, 40 * k, 40 * k, col)
    return out


def window(x, y, w=240, h=300, sky="#bfe0ee", curtain="#8a3a34"):
    b = rect(x - 16, y - 16, w + 32, h + 32, "#e8dcc0") + rect(x, y, w, h, sky) + path(f"M{x} {y+h} q{w*.3:.0f} -70 {w*.55:.0f} -40 q{w*.25:.0f} -40 {w*.45:.0f} -10 v50 Z", "#7a9a5a")
    b += line(x + w / 2, y, x + w / 2, y + h, "#e8dcc0", 10) + line(x, y + h * .36, x + w, y + h * .36, "#e8dcc0", 10)
    if curtain:
        for sx, d in ((x - 16, 1), (x + w + 16, -1)):
            b += path(f"M{sx} {y-30} h{d*90} C{sx+d*70} {y+h*.4:.0f} {sx+d*20} {y+h*.6:.0f} {sx+d*52} {y+h+60} L{sx} {y+h+60} Z", curtain)
        b += rect(x - 40, y - 46, w + 80, 20, "#5a3a24", 6)
    return b


def swiss(x, y, w=240, h=170, holes=True):
    """The Swiss view with two bullet holes, one on the other."""
    b = rect(x - 14, y - 14, w + 28, h + 28, GOLD) + rect(x - 6, y - 6, w + 12, h + 12, "#6a4a20") + rect(x, y, w, h, "#9ec4dc")
    b += path(f"M{x} {y+h*.7:.0f} L{x+w*.22:.0f} {y+h*.22:.0f} L{x+w*.4:.0f} {y+h*.5:.0f} L{x+w*.62:.0f} {y+h*.14:.0f} L{x+w:.0f} {y+h*.62:.0f} L{x+w:.0f} {y+h} L{x} {y+h} Z", "#d8e4ee")
    b += path(f"M{x+w*.22:.0f} {y+h*.22:.0f} l-14 26 l14 -6 l10 14 Z M{x+w*.62:.0f} {y+h*.14:.0f} l-16 30 l16 -8 l14 14 Z", "#ffffff")
    b += rect(x, y + h * .68, w, h * .32, "#4a7a4a") + ell(x + w * .5, y + h * .86, w * .28, h * .08, "#5a9ac0")
    if holes:
        hx, hy = x + w * .56, y + h * .46
        b += circ(hx, hy, 7, "#120c0a") + circ(hx + 1, hy + 1, 5, "#120c0a") + circ(hx, hy, 10, "none", 'stroke="#00000070" stroke-width="2"')
    return b


def hearth(x, y, w=300, h=260, mirror=True):
    b = rect(x - 30, y - h, w + 60, 36, "#e0dccc", 4) + rect(x, y - h + 36, 36, h - 36, "#d8d4c4") + rect(x + w - 36, y - h + 36, 36, h - 36, "#d8d4c4")
    b += rect(x + 36, y - h + 36, w - 72, h - 36, "#0e0a08") + path(f"M{x+60} {y} q{w*.2:.0f} -90 {w*.3:.0f} -60 q{w*.1:.0f} -50 {w*.4:.0f} -10 Z", "#a8421c") + path(f"M{x+100} {y} q20 -70 40 -30 q20 -50 40 0 Z", "#ffb84a")
    if mirror:
        b += rect(x + 24, y - h - 250, w - 48, 232, GOLD, 6) + rect(x + 38, y - h - 236, w - 76, 204, "#8aa0b0") + path(f"M{x+50} {y-h-60} l{w*.3:.0f} -150 l16 0 l-{w*.3-10:.0f} 150 Z", "#c8dae4", e=op(.5))
    return b


def bookcase(x, y, w=240, h=380, seed=1):
    r = R(seed)
    b = rect(x, y - h, w, h, "#4a2c18", 4)
    for k in range(4):
        sy = y - h + 14 + k * (h - 20) / 4
        b += rect(x + 10, sy + (h - 20) / 4 - 10, w - 20, 8, "#2e1a0e")
        a = x + 14
        while a < x + w - 22:
            bw, bh = r.uniform(10, 22), r.uniform(46, 70)
            b += rect(a, sy + (h - 20) / 4 - 10 - bh, bw, bh, r.choice(["#7a3030", "#35553f", "#8a6a2a", "#2e3a5a", "#6a4a38"]), 1)
            a += bw + 1.5
    return b


def bust(x, y, s=1.0):
    return g(rect(-22, -20, 44, 20, "#3a2c20", 2) + path("M-20 -22 L-16 -56 C-10 -62 10 -62 16 -56 L20 -22 Z", "#8a6a3a") + circ(0, -78, 19, "#8a6a3a") + path("M-18 -86 q18 -26 36 0", "#6a4e2a"), x, y, s)


def sky(kind):
    return {"dawn": vgrad(0, 0, W, 560, "#3a4a7a", "#d8906a", "#f6d08a"), "dusk": vgrad(0, 0, W, 560, "#2a3258", "#a8567a", "#f0a860"),
            "day": vgrad(0, 0, W, 560, "#8cc4e4", "#cfe6ee"), "night": vgrad(0, 0, W, 900, "#0c1230", "#1c2a58")}[kind]


# ================================================================ the pictures
def room_dark(wall="#4a3626", floor="#2a1c12", fy=720):
    b = rect(0, 0, W, fy, wall) + rect(0, fy, W, H - fy, floor)
    b += "".join(line(0, y, W, y, "#160e08", 3, op(.6)) for y in range(fy + 36, H, 46)) + rect(0, fy - 26, W, 26, "#2e2014")
    return b


def p01_hut():
    b = room_dark("#6a5238", "#34241a", 700) + vgrad(0, 0, W, 700, "#00000000", "#00000055")
    b += bullet_holes(7, 30, 30, 1540, 620, 260, "#1a120c")
    b += rect(980, 120, 360, 240, "#3a2616") + "".join(rect(1000 + a * 66, 150, 46, 22, "#2a1c10") for a in range(5))      # pistol rack on the wall
    for k in range(6):
        b += pistol(1002 + k * 54, 176 + (k % 2) * 4, 90 - 6, .7, "#2a2630") if False else rot(pistol(1004 + k * 52, 150, 0, .55), 90, 1004 + k * 52, 150)
    b += "".join(rot(pistol(1012 + k * 52, 250, 0, .55), 90, 1012 + k * 52, 250) for k in range(6))
    b += rect(80, 380, 150, 260, "#241810", 6) + rect(96, 400, 118, 200, "#10100c") + path("M96 400 h118 l-20 -30 h-78 Z", "#241810")   # stove
    b += rect(360, 560, 640, 24, "#5a3a22") + rect(390, 584, 24, 130, "#3a2414") + rect(946, 584, 24, 130, "#3a2414")                 # table
    b += rect(520, 540, 90, 22, "#8a8478") + circ(640, 548, 10, "#c8c0b0") + rect(700, 530, 120, 30, "#5a3a22", 3)
    b += person("soldier", 250, 700, .8, 1, "down")
    b += person("silvio", 640, 720, 1.18, -1, "clean", "calm")
    b += candle(930, 560, 1.0) + glow(640, 400, 520, "#ffb04a", .28)
    b += g(rect(-52, -14, 104, 14, "#3a2616") + rect(-30, -60, 60, 46, "#4a2e1a"), 1300, 770, 1.3) + rect(1210, 640, 190, 18, "#3a2414")
    return b


def p02_faro():
    b = room_dark("#5a3e2a", "#2a1c12", 640) + glow(800, 330, 700, "#ffb04a", .3)
    b += rect(260, 120, 120, 150, GOLD) + rect(272, 132, 96, 126, "#6a5a48") + rect(1230, 140, 120, 150, GOLD) + rect(1242, 152, 96, 126, "#4a5a48")
    b += path("M360 600 L1240 600 L1330 780 Q800 830 270 780 Z", "#2e6a42") + rect(330, 590, 940, 20, "#5a3420", 6)
    b += candelabra(430, 600, 1.0) + candelabra(1180, 600, 1.0)
    b += rect(700, 560, 200, 30, "#e8e0c8", 2) + "".join(circ(730 + k * 28, 548, 9, GOLD) for k in range(6)) + rect(560, 570, 40, 22, "#e8e0c8")
    b += person("officer", 360, 700, .86, 1, "cards", "calm") + person("officer2", 1280, 700, .86, -1, "cards", "smile")
    b += person("officer3", 160, 780, .92, 1, "down", "laugh") + person("officer", 1440, 780, .92, -1, "clap" if False else "down", "smile")
    b += person("silvio", 800, 650, 1.02, 1, "down", "calm") + rect(760, 560, 60, 14, "#e8e0c8", 2) + rect(836, 566, 24, 8, "#efe6c8", 2)
    b += person("young", 1020, 760, .92, -1, "throw", "shout") + rot(rect(1080, 370, 16, 90, "#d8b44a", 3) + rect(1068, 362, 40, 12, "#c79a4a", 3), -30, 1088, 400)
    return b


def p03_ace():
    b = sky("day") + path("M0 560 Q400 520 800 560 T1600 560 L1600 900 L0 900 Z", "#6a8a4a") + rect(0, 640, W, 260, "#a8946a")
    b += planks(940, 90, 620, 640, "#8a6a3a", "#4a3418", 80) + rect(920, 70, 660, 30, "#5a3e22") + rect(1180, 90, 120, 640, "#3a2616", 0, op(.4))
    b += rect(1110, 250, 110, 160, "#f4eee0", 4) + path("M1165 330 l-22 26 l22 -6 l22 6 Z M1138 290 l12 -18 l12 18 Z", "#b8323a") + text_ace(1165, 290)
    b += "".join(circ(1165 + math.cos(k * 1.1) * 6, 330 + math.sin(k * 1.1) * 8, 5, "#120e0c") for k in range(9)) + circ(1165, 330, 11, "#120e0c")
    b += hut(120, 700, 1.6) if False else gabled(60, 640, 380, 220, "#b8a07a", "#6a3a2a", False)
    b += person("silvio", 640, 800, 1.25, 1, "aim", "calm") + person("officer", 300, 840, .95, 1, "down", "calm") + person("officer2", 150, 860, .9, 1, "down", "smile")
    b += path("M840 540 q60 -6 100 8", "none", "#e0e0e0", 4, op(.5))
    return b


def text_ace(x, y):
    return f'<text x="{x-30}" y="{y-8}" font-family="Lora, Georgia, serif" font-size="40" font-weight="700" fill="#b8323a">A</text>'


def p04_postday():
    b = room_dark("#8a7452", "#4a3420", 640) + rect(0, 0, W, 640, "#8a7452")
    b += "".join(rect(a, 0, 20, 640, "#7a6444", 0, op(.7)) for a in range(30, W, 100)) + rect(0, 614, W, 26, "#4a3420")
    b += window(120, 120, 220, 280, "#b8d8e4", "#7a3a34") + rect(1060, 120, 260, 160, "#e8dcc0") + path("M1080 160 h220 M1080 190 h200 M1080 220 h220", "none", "#8a7a60", 4)
    b += rect(500, 470, 600, 28, "#5a3a22") + rect(520, 498, 20, 160, "#3a2414") + rect(1060, 498, 20, 160, "#3a2414") + "".join(rect(600 + k * 70, 454, 46, 20, "#efe6d2", 2) for k in range(5))
    b += person("officer", 230, 780, .95, 1, "letter", "smile") + person("officer3", 1400, 780, .95, -1, "letter", "calm") + person("officer2", 1160, 800, 1.0, -1, "cards", "calm") if False else ""
    b += person("officer", 220, 780, .95, 1, "letter", "smile") + person("officer3", 1420, 780, .95, -1, "letter", "calm") + person("officer2", 1250, 760, .9, -1, "down", "calm")
    b += person("narr", 440, 790, 1.0, 1, "down", "calm")
    b += person("silvio", 800, 830, 1.28, 1, "letter", "shout") + glow(880, 520, 160, "#ffe9a0", .25) + circ(868, 562, 9, "#b8323a")
    return b


def p05_pipes():
    b = room_dark("#5a4430", "#2a1c12", 640) + vgrad(0, 0, W, 640, "#00000000", "#00000066") + bullet_holes(11, 0, 20, W, 580, 240, "#150e0a")
    b += rect(40, 380, 160, 220, "#2a1c12") + rect(1300, 200, 220, 270, "#d8d0b8", 4) + "".join(path(f"M1320 {240+k*50} h180", "none", "#8a7a60", 3) for k in range(4))
    b += rect(380, 540, 840, 26, "#4a2e1a") + rect(420, 566, 24, 190, "#2e1a0e") + rect(1156, 566, 24, 190, "#2e1a0e")
    b += rect(600, 500, 26, 44, "#2e5a2a", 6) + rect(660, 508, 20, 36, "#2e5a2a", 6) + candle(800, 545, 1.1) + glow(800, 380, 480, "#ffa840", .35)
    b += person("silvio", 1060, 780, 1.3, -1, "pipe", "calm") + person("narr", 560, 790, 1.25, 1, "clasp", "sad")
    b += path("M0 900 L0 780 Q300 760 520 790 L1600 800 L1600 900 Z", "#120c08", e=op(.55))
    return b


def p06_redcap():
    b = vgrad(0, 0, W, H, "#1c1410", "#3a2a1c") + glow(700, 360, 760, "#ffb04a", .4) + bullet_holes(13, 0, 40, W, 560, 90, "#0e0a08")
    b += rect(980, 560, 380, 130, "#8a7a5a", 6) + path("M1000 560 l-40 -80 h400 l-0 80 Z", "#6a5a42") + rect(960, 480, 420, 22, "#a89868", 4)     # the card box
    b += person("silvio", 700, 900, 1.9, 1, "down", "calm", "redcap") + path("M702 160 q-8 14 2 24", "none", "#0e0a08", 5)
    b += circ(793, 332, 8, "#0e0a08") + circ(793, 332, 13, "none", 'stroke="#ffcf6a" stroke-width="3"', ) if False else ""
    b += person("narr", 1330, 900, 1.15, -1, "clasp", "sad") if False else ""
    b += candle(1120, 560, 1.1)
    return b


def p07_ball():
    b = vgrad(0, 0, W, 640, "#3a2a3a", "#7a5a5a") + rect(0, 640, W, 260, "#6a4a30") + "".join(line(a, 640, a * 1.4 - 320, 900, "#3a2616", 3, op(.5)) for a in range(0, 1700, 120))
    b += "".join(rect(a, 40, 14, 600, "#d8c8a8", 0, op(.5)) for a in range(100, W, 240))
    for cx in (360, 800, 1240):
        b += line(cx, 0, cx, 120, "#c79a4a", 4) + glow(cx, 190, 260, "#ffd890", .55) + path(f"M{cx-80} 120 L{cx+80} 120 L{cx+50} 200 L{cx-50} 200 Z", "#c79a4a") + "".join(candle(cx + d, 118, .3) for d in (-60, -20, 20, 60))
    for k, (x, d, h) in enumerate(((140, "#4a6a9a", "#5a3a22"), (330, "#8a3a4a", "#22180f"), (1280, "#6a5a8a", "#4a3426"), (1470, "#4a8a6a", "#6a4a2a"))):
        b += lady(x, 840 - (k % 2) * 30, .8, 1 if x < 800 else -1, d, h, "fan" if k % 2 else "clasp")
    b += lady(560, 820, .8, 1, "#e0cfc0", "#3a2a20", "gasp", "shout", faint=False) + lady(1060, 830, .8, -1, "#8a5a7a", "#2a2018", "gasp", "shout")
    b += person("silvio", 640, 860, 1.2, 1, "down", "calm") if False else ""
    b += person("silvio", 690, 880, 1.25, 1, "down", "calm") + person("young", 910, 880, 1.25, -1, "throw", "shout")
    b += rect(1500, 700, 100, 200, "#0000", 0)
    return b


def p08_cherries():
    b = sky("dawn") + glow(800, 560, 520, "#ffe0a0", .55) + circ(800, 540, 70, "#fff0c0")
    b += path("M0 540 Q300 480 560 540 T1100 520 T1600 540 L1600 900 L0 900 Z", "#58703c") + path("M0 640 Q500 600 1000 640 T1600 640 L1600 900 L0 900 Z", "#6a8442")
    b += trees_bg(21, 560, 9, "#3a5a34", .7) + vgrad(0, 540, W, 40, "#ffffff22", "#ffffff00")
    b += rect(0, 700, W, 200, "#6a8a46", 0, op(.5)) + "".join(path(f"M{a} {y} q4 -20 10 -30", "none", "#486a30", 3) for a in range(0, W, 26) for y in (780, 840, 880))
    b += line(420, 770, 1180, 770, "#e8d8a0", 3, 'stroke-dasharray="8 40"')
    b += person("silvio", 470, 800, .92, 1, "pistol_down", "calm") + person("officer2", 340, 800, .7, 1, "down", "calm") + person("officer", 250, 790, .62, 1, "down", "calm") + person("officer3", 110, 800, .6, 1, "down", "calm")
    b += person("young", 1150, 800, .92, -1, "cap", "smile") + person("officer3", 1330, 800, .7, -1, "down", "calm")
    b += "".join(cherry(1006 + k * 22, 872 - (k % 2) * 6, 10) for k in range(4)) + "".join(cherry(1240 + k * 30, 876, 9) for k in range(2))
    return b


def p09_letter():
    b = room_dark("#3a2c22", "#221610", 700) + vgrad(0, 0, W, 700, "#00000000", "#00000077") + bullet_holes(17, 0, 30, W, 600, 220, "#0e0a08")
    b += rect(1180, 220, 300, 190, "#10100c") + rect(1190, 230, 280, 170, "#233456") + "".join(circ(1200 + (k * 97) % 270, 240 + (k * 53) % 150, 2, "#d8e0ff") for k in range(14)) + path("M1330 230 v170 M1190 315 h280", "none", "#3a2a20", 6)
    b += rect(80, 560, 420, 20, "#4a2e1a") + rect(100, 580, 18, 130, "#2e1a0e") + rect(462, 580, 18, 130, "#2e1a0e") + path("M200 556 l60 -10 l30 14 l-50 8 Z", "#efe6d2")
    b += person("silvio", 880, 800, 1.55, 1, "down", "calm", None) + g(path("M-60 20 L420 20 L360 60 L-100 60 Z", "#00000050"), 700, 840) if False else ""
    b += rect(560, 790, 520, 34, "#00000050", 14) if False else ""
    b += person("silvio", 600, 830, 1.35, 1, "down", "shout") + person("silvio", 1000, 830, 1.35, -1, "down", "calm") if False else ""
    b += ell(880, 840, 330, 26, "#00000066") + person("silvio", 880, 820, 1.38, -1, "down", "shout") + ell(1090, 812, 40, 14, "#b8323a") + path("M1052 812 q36 -34 76 0", "#b8323a") + circ(1128, 800, 7, GOLD)
    b += person("narr", 360, 760, .92, 1, "down", "sad") if False else ""
    b += g(rect(-60, -20, 120, 20, "#4a2e1a") + rect(-50, -120, 100, 100, "#7a3a34", 8) + rect(-60, -130, 120, 20, "#5a2a28", 8), 380, 720, 1.4) + person("narr", 380, 700, 1.0, -1, "clasp", "sad")
    return b


def p10_solitude():
    b = room_dark("#4a3e30", "#2a2018", 640) + vgrad(0, 0, W, 640, "#00000000", "#00000066")
    b += rect(1060, 90, 360, 330, "#1c2038") + rect(1076, 106, 328, 298, "#2a3458") + path("M1240 106 v298 M1076 255 h328", "none", "#3a2e24", 10) + "".join(circ(1090 + (k * 89) % 300, 120 + (k * 41) % 260, 2.4, "#f0f4ff") for k in range(26))
    b += rect(80, 130, 340, 20, "#3a2616") + "".join(rect(100 + k * 22, 90 + (k % 3) * 4, 16, 40 - (k % 3) * 4, c) for k, c in enumerate(["#7a3030", "#35553f", "#8a6a2a", "#2e3a5a", "#6a4a38", "#7a3030", "#35553f"]))
    b += rect(520, 540, 480, 22, "#4a2e1a") + rect(540, 562, 18, 140, "#2e1a0e") + rect(964, 562, 18, 140, "#2e1a0e") + candle(760, 540, 1.2) + glow(760, 400, 520, "#ffb04a", .3)
    b += rect(860, 480, 24, 60, "#8a2a2a", 6) + rect(886, 500, 26, 40, "#d8c8a0", 4)
    b += chair(520, 740, 1.2) + person("narr2", 610, 740, 1.0, 1, "down", "sad") + g(rect(-20, -50, 40, 50, "#5a4a3a", 6), 1250, 690, 1.0) if False else ""
    b += chair(540, 780, 1.3, "#5a3420", "#6a3a34") + person("narr2", 640, 780, 1.05, 1, "clasp", "sad")
    b += lady(1280, 820, .9, -1, "#8a7a68", "#8a8478", "clasp", "calm", "#7a5a4a") if False else ""
    return b


def p11_manor():
    b = sky("dusk") + path("M0 520 Q400 470 800 520 T1600 500 L1600 900 L0 900 Z", "#4a6a3a")
    b += trees_bg(31, 540, 14, "#2c4a2c", .9) + rect(380, 260, 840, 270, "#e0d4b8") + rect(380, 250, 840, 22, "#c79a4a")
    b += path("M340 270 L800 130 L1260 270 Z", "#8a3a3a") + "".join(rect(470 + k * 120, 280, 54, 250, "#f4ecd8") + rect(460 + k * 120, 270, 74, 16, "#d8cca8") for k in range(6))
    b += "".join(rect(480 + (k % 5) * 130, 330 + (k // 5) * 90, 40, 60, "#ffcf7a") for k in range(10) if (k % 5) != 2) + rect(760, 400, 80, 130, "#3a2616", 4)
    b += path("M600 900 L780 530 L820 530 L1000 900 Z", "#c8b48a")
    b += trees_bg(33, 760, 5, "#26442a", 1.5)
    b += person("narr2", 800, 830, .72, 1, "down", "smile")
    return b


def p12_study():
    b = rect(0, 0, W, 700, "#4a5a76") + "".join(rect(a, 0, 4, 700, "#3e4c68") for a in range(0, W, 80)) + rect(0, 700, W, 200, "#2e5a3e") + rect(260, 730, 1100, 150, "#7a3a3a", 8) + rect(280, 744, 1060, 122, "#8a4a40")
    b += rect(0, 676, W, 26, "#3a2616")
    b += bookcase(60, 680, 250, 440, 41) + bust(185, 250, 1.0) + bookcase(1290, 680, 250, 440, 42) + bust(1415, 250, 1.0)
    b += hearth(560, 680, 320, 240) if False else hearth(620, 680, 300, 230)
    b += swiss(1030, 300, 230, 160) if False else ""
    b += swiss(380, 300, 250, 175)
    b += g(person("count", 0, 0, 1.0, -1, "down", "smile") + "", 1000, 790, 1.0) + lady(1190, 790, .98, -1, "#cfd8e8", "#3a2a20", "clasp", "smile", "#4a6a9a")
    b += person("narr2", 250, 800, 1.05, 1, "point", "calm")
    return b


def p13_fly():
    b = room_dark("#7a6a48", "#3a2a1c", 660) + rect(0, 0, W, 660, "#a89468") + "".join(rect(a, 0, 20, 660, "#98835a", 0, op(.7)) for a in range(30, W, 100)) + rect(0, 634, W, 26, "#4a3420")
    b += window(160, 140, 230, 280, "#cfe6ee", "#7a3a34")
    b += rect(1180, 190, 200, 230, "#f0e8d4", 6) + circ(1280, 398, 12, "#120e0c") + circ(1280, 398, 20, "none", 'stroke="#00000060" stroke-width="3"')
    b += person("silvio", 900, 800, 1.55, 1, "aim", "calm") if False else ""
    b += person("silvio", 760, 800, 1.5, 1, "aim", "smile") + person("servant", 440, 810, 1.1, 1, "clasp", "calm")
    b += path("M1060 400 q50 4 90 -4", "none", "#e8e8e8", 5, op(.4))
    b += rect(1100, 420, 12, 12, "#120e0c") if False else ""
    return b


def p14_return():
    b = rect(0, 0, W, 680, "#222c44") + "".join(rect(a, 0, 4, 680, "#1a2238") for a in range(0, W, 80)) + rect(0, 680, W, 220, "#1c3a28") + rect(0, 654, W, 26, "#2a1c14")
    b += hearth(1080, 680, 320, 250) + bookcase(40, 660, 250, 420, 51) + bust(165, 240)
    b += swiss(560, 250, 250, 175) + glow(1240, 560, 700, "#ff9a3a", .35) + rect(300, 700, 700, 150, "#4a2a2a", 8) + candle(1000, 640, 1.1) if False else ""
    b += swiss(580, 250, 250, 175) + glow(1240, 540, 700, "#ff9a3a", .32) + rect(380, 720, 760, 140, "#4a2a2a", 8)
    b += person("silvio", 1000, 810, 1.32, -1, "down", "calm") + rect(940, 450, 80, 14, "#00000000")
    b += person("count", 380, 830, 1.2, 1, "plead", "sad")
    b += path("M880 440 l30 -8", "none", "#c8c0b0", 4) + pistol(1010, 568, 96, .62)
    b += g(rect(0, 0, 200, 20, "#00000040"), 700, 880) if False else ""
    b += vgrad(0, 0, W, H, "#00000000", "#00000055")
    return b


def p15_masha():
    b = rect(0, 0, W, 680, "#26324c") + "".join(rect(a, 0, 4, 680, "#1c2640") for a in range(0, W, 80)) + rect(0, 680, W, 220, "#1c3a28") + rect(0, 654, W, 26, "#2a1c14")
    b += swiss(1130, 250, 260, 180) + bookcase(40, 660, 250, 420, 61) + bust(165, 240) + rect(600, 150, 200, 420, "#4a2c18") if False else ""
    b += swiss(1130, 250, 260, 180) + bookcase(40, 660, 250, 420, 61) + bust(165, 240)
    b += rect(560, 120, 260, 540, "#3a2616", 6) + rect(574, 134, 232, 512, "#2a1c10") + circ(780, 400, 7, GOLD) + glow(690, 400, 420, "#ffd890", .18)
    b += candle(1000, 680, 1.1) + glow(1000, 560, 480, "#ffb04a", .25)
    b += person("count", 440, 830, 1.28, 1, "clasp", "calm") + lady(350, 840, 1.05, 1, "#f0e8d8", "#3a2a20", "reach", "shout")
    b += person("silvio", 1000, 830, 1.35, -1, "pistol_down", "calm")
    b += vgrad(0, 0, W, H, "#00000000", "#00000055")
    return b


PICTURES = {"01_hut": p01_hut, "02_faro": p02_faro, "03_ace": p03_ace, "04_postday": p04_postday, "05_pipes": p05_pipes, "06_redcap": p06_redcap, "07_ball": p07_ball,
            "08_cherries": p08_cherries, "09_letter": p09_letter, "10_solitude": p10_solitude, "11_manor": p11_manor, "12_study": p12_study, "13_fly": p13_fly,
            "14_return": p14_return, "15_masha": p15_masha}


def cover(title_lines, size, author, sub):
    """3000x3000: the red cap with a bullet hole and the cherries, framed in gold."""
    b = vgrad(0, 0, 3000, 3000, "#141a34", "#3a2c3c", "#a8567a", "#e69a62") + glow(1500, 2150, 1300, "#ffd89a", .55)
    b += path("M0 2300 Q700 2200 1500 2290 T3000 2280 L3000 3000 L0 3000 Z", "#3a4a2e") + path("M0 2540 Q900 2470 1700 2540 T3000 2520 L3000 3000 L0 3000 Z", "#4a5c36")
    cap = path("M-420 0 C-440 -260 -230 -470 20 -470 C260 -470 450 -280 430 0 C250 -90 -230 -110 -420 0 Z", "#b8323a")
    cap += path("M-420 0 C-230 -110 250 -90 430 0 L426 70 C250 -20 -230 -40 -416 70 Z", GOLD) + path("M-300 -130 C-120 -190 150 -190 330 -130", "none", "#8a1e28", 10, op(.6))
    cap += path("M380 -300 q150 60 120 340", "none", GOLD, 18) + circ(500, 52, 36, GOLD) + circ(500, 52, 18, "#8a6a20")
    cap += circ(60, -300, 40, "#1a0c0a") + circ(60, -300, 58, "none", 'stroke="#6a1018" stroke-width="12"') + circ(60, -300, 78, "none", 'stroke="#00000040" stroke-width="6"')
    b += ell(1450, 2650, 640, 76, "#000", e=op(.35)) + g(cap, 1450, 2480, 1.5)
    b += "".join(cherry(2050 + k * 90 + (k % 2) * 30, 2660 + (k % 3) * 30, 46) for k in range(4)) + "".join(cherry(760 + k * 80, 2700 + (k % 2) * 25, 40) for k in range(3))
    b += vgrad(0, 0, 3000, 1180, "#101630", "#16204a")
    b += ('<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16204a"/><stop offset="1" stop-color="#16204a" stop-opacity="0"/></linearGradient></defs>'
          + rect(0, 1178, 3000, 420, "url(#fade)"))
    b += rect(110, 110, 2780, 2780, "none", 24, f'stroke="{GOLD}" stroke-width="10"') + rect(150, 150, 2700, 2700, "none", 16, f'stroke="{GOLD}" stroke-width="3"')
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="340" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for k, line_ in enumerate(title_lines):
        t += f'<text x="1500" y="{680 + k * (size + 20)}" font-size="{size}" font-weight="700" fill="{CREAM}">{line_}</text>'
    t += rect(1270, 1050, 460, 7, GOLD) + rect(1370, 1082, 260, 3, GOLD) + f'<text x="1500" y="1210" font-size="80" letter-spacing="16" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["The Shot"], 300, "ALEXANDER PUSHKIN", "A TALE · 1830")),
                  ("cover_ru", (["Выстрел"], 300, "АЛЕКСАНДР ПУШКИН", "ПОВЕСТЬ · 1830"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
