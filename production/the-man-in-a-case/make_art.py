#!/usr/bin/env python3
"""The illustrations of The Man in a Case: art/*.svg (1600x900) and the two covers (3000x3000). Flat storybook drawing: blue moonlight for the
frame (the hunters in the elder's barn), faded ochres and greens for Burkin's town. Belikov is always the same: dark overcoat with the collar up,
dark round spectacles, galoshes, an umbrella in its case. Run in this folder."""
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


def legs(col, shoe=INK, galosh=False, stride=0):
    b = limb([(-18, -150), (-22 - stride, -14)], col, 27) + limb([(18, -150), (24 + stride, -14)], col, 27)
    for x in (-22 - stride, 24 + stride):
        if galosh:
            b += path(f"M{x-20} -24 C{x-24} 0 {x-14} 4 {x+2} 3 L{x+40} 3 C{x+48} -14 {x+22} -22 {x+10} -24 Z", "#0b0a10")
            b += path(f"M{x-14} -10 q24 6 48 -2", "none", "#6a6a7a", 3)
        else:
            b += path(f"M{x-15} -20 L{x-16} 2 L{x+30} 2 C{x+32} -12 {x+16} -16 {x+12} -20 Z", shoe)
    return b


def belikov(x, y, s=1.0, flip=1, arms="umbrella", mouth="calm", hat=True, umbrella=True, stride=0, pale=PALE):
    coat, dk = "#3c3a46", "#26242e"
    b = legs("#1d1b24", galosh=True, stride=stride)
    b += path("M-44 -268 C-20 -284 22 -284 44 -268 L60 -66 L-60 -66 Z", coat)
    b += path("M6 -262 L10 -68", "none", dk, 6) + "".join(circ(22, yy, 5, "#14121a") for yy in (-220, -180, -140, -100))
    b += circ(6, -312, 33, pale)
    b += face(pale, "#4a3a34", mouth, eyes=False)
    # dark spectacles
    b += circ(-5, -314, 12, "#12121a") + circ(21, -314, 12, "#12121a") + path("M6 -316 L10 -316 M-17 -316 L-27 -320", "none", "#12121a", 4)
    b += path("M-10 -320 l6 -3 M16 -320 l6 -3", "none", "#9ab0c8", 2.5)
    # the turned-up collar
    b += path("M-42 -264 L-40 -312 C-24 -300 -10 -288 0 -272 L4 -262 Z", "#4a4756") + path("M44 -264 L44 -306 C34 -294 18 -284 10 -270 L6 -262 Z", "#4a4756")
    if hat:
        b += ell(5, -338, 48, 9, "#1a1820") + path("M-24 -340 C-26 -376 -8 -384 6 -382 C24 -384 38 -374 36 -340 Z", "#23212b") + path("M-25 -348 L36 -348", "none", "#0d0c12", 7)
    else:
        b += path("M-27 -318 C-30 -356 36 -362 40 -320 C24 -340 -6 -342 -27 -318 Z", "#7a6a50")
    if arms == "umbrella":
        b += limb([(-32, -252), (-50, -196), (-44, -150)], coat, 24, pale, 13)
        b += limb([(32, -250), (56, -200), (62, -168)], coat, 24)
        if umbrella:
            b += line(64, -190, 76, -14, "#0f0e16", 6) + path("M60 -160 L68 -164 L86 -40 L76 -24 L68 -40 Z", "#22202c") + path("M64 -190 q-2 -20 -18 -12", "none", "#5a3a20", 7)
        b += circ(65, -167, 13, pale)
    elif arms == "finger":
        b += limb([(-32, -252), (-48, -196), (-36, -152)], coat, 24, pale, 13)
        b += limb([(32, -248), (74, -230), (80, -290)], coat, 24, pale, 13) + line(80, -296, 82, -332, pale, 9)
    elif arms == "up":
        b += limb([(-32, -250), (-84, -262), (-94, -318)], coat, 24, pale, 13) + limb([(32, -250), (86, -268), (104, -326)], coat, 24, pale, 13)
    elif arms == "hunched":
        b += limb([(-32, -250), (-38, -190), (2, -170)], coat, 24, pale, 12) + limb([(32, -250), (40, -188), (6, -168)], coat, 24, pale, 12)
    elif arms == "offer":
        b += limb([(-32, -252), (-48, -196), (-40, -152)], coat, 24, pale, 13) + limb([(30, -248), (50, -192), (94, -190)], coat, 24, pale, 13)
    elif arms == "none":
        pass
    return g(b, x, y, s, flip)


def burkin(x, y, s=1.0, flip=1, arms="down", mouth="calm"):
    """Short, stout, completely bald, a black beard almost to the waist."""
    coat = "#56664a"
    b = legs("#3a3a30", "#1c140e")
    b += path("M-48 -262 C-20 -282 28 -282 50 -262 C82 -200 76 -140 56 -112 L-54 -112 C-72 -150 -72 -210 -48 -262 Z", coat)
    b += circ(4, -312, 35, SKIN) + circ(-30, -308, 9, SKIN) + path("M-6 -343 q12 -8 24 -2", "none", "#fff2da", 5, op(.6))
    b += face(SKIN, "#1a1410", mouth, True)
    b += path("M-24 -298 C-34 -260 -20 -196 8 -168 C36 -196 46 -262 36 -298 C24 -278 14 -296 6 -288 C-4 -298 -14 -280 -24 -298 Z", "#17120f")
    b += path("M-8 -292 q15 -10 30 0", "none", "#17120f", 8)
    if arms == "down":
        b += limb([(-40, -246), (-62, -192), (-56, -142)], coat, 26, SKIN) + limb([(40, -246), (64, -192), (60, -142)], coat, 26, SKIN)
    elif arms == "talk":
        b += limb([(-40, -246), (-62, -192), (-56, -142)], coat, 26, SKIN) + limb([(40, -242), (80, -200), (124, -226)], coat, 26, SKIN)
    elif arms == "behind":
        pass
    return g(b, x, y, s, flip)


def ivan(x, y, s=1.0, flip=1, pipe=True, sit=True, hand="pipe"):
    """A tall, lean old man with long grey moustaches. sit: on a block, feet at 0,0."""
    coat = "#7a5c3c"
    b = ""
    if sit:
        b += rect(-70, -96, 100, 96, "#4a3426", 10) + path("M-62 -70 h84 M-62 -40 h84", "none", "#2e2018", 4)
        b += limb([(-16, -108), (80, -118), (86, -14)], "#3e3a34", 28) + limb([(-30, -100), (58, -96), (52, -14)], "#34302c", 28)
        b += "".join(path(f"M{xx-16} -34 L{xx-14} 2 L{xx+34} 2 C{xx+36} -14 {xx+16} -20 {xx+14} -34 Z", "#241a12") for xx in (52, 86))
        up = 50
    else:
        b += legs("#3e3a34", "#241a12")
        up = 0
    t = path("M-36 -266 C-14 -282 20 -282 36 -266 L40 -130 L-46 -130 Z", coat) + path("M-44 -150 L40 -150", "none", "#2a1c10", 9)
    t += circ(2, -312, 31, SKIN) + face(SKIN, "#d8d4cc", "calm")
    t += path("M-28 -320 C-34 -352 22 -362 34 -330 C14 -340 -8 -338 -20 -314 Z", "#c9c6c0")
    t += path("M8 -292 C-14 -296 -24 -280 -30 -256 M8 -292 C30 -296 40 -280 46 -254", "none", "#e8e4da", 8)
    if hand == "pipe":
        t += limb([(26, -252), (60, -190), (62, -268)], coat, 23, SKIN, 13)
        if pipe:
            t += path("M18 -284 L62 -272", "none", "#3a2010", 7) + path("M54 -296 h24 l-4 26 q-8 6 -16 0 Z", "#5a2c14")
            t += "".join(path(f"M{66+i*14} {-310-i*34} q-22 -18 0 -34 q18 -14 2 -32", "none", "#dfe4ee", 7 - i, op(.5 - i * .1)) for i in range(4))
        t += limb([(-28, -252), (-46, -188), (6, -150)], coat, 23, SKIN, 13)
    else:
        t += limb([(26, -252), (52, -196), (88, -176)], coat, 23, SKIN, 13) + limb([(-28, -252), (-46, -188), (6, -150)], coat, 23, SKIN, 13)
    b += g(t, 0, up)
    return g(b, x, y, s, flip)


def kovalenko(x, y, s=1.0, flip=1, arms="books", mouth="calm", stride=0, flush=False, cap=True):
    """Tall, broad, swarthy: embroidered shirt, a forelock, enormous hands, high boots."""
    sh, skin = "#eee8da", ("#c96a52" if flush else TAN)
    b = limb([(-22, -158), (-28 - stride, -10)], "#27304c", 36) + limb([(22, -158), (30 + stride, -10)], "#27304c", 36)
    for xx in (-28 - stride, 30 + stride):
        b += path(f"M{xx-19} -84 L{xx-18} 2 L{xx+36} 2 C{xx+40} -18 {xx+22} -22 {xx+19} -30 L{xx+19} -84 Z", "#17110d")
    b += path("M-60 -272 C-26 -292 30 -292 62 -272 L44 -156 L-42 -156 Z", sh) + rect(-44, -168, 90, 20, "#a8332c")
    b += rect(-6, -276, 22, 108, "#fbf7ec")
    b += "".join(path(f"M-4 {yy} l18 10 M14 {yy} l-18 10", "none", "#a8332c" if k % 2 == 0 else INK, 3.5) for k, yy in enumerate(range(-268, -178, 14)))
    b += rect(-10, -290, 30, 20, skin) + circ(4, -316, 35, skin) + face(skin, "#140e0a", mouth)
    b += path("M-31 -320 C-36 -360 34 -368 40 -326 C20 -346 -8 -340 -31 -320 Z", "#1a120c")
    b += path("M-10 -296 q18 -10 36 0", "none", "#1a120c", 7)
    if cap:
        b += path("M-34 -340 C-30 -376 38 -378 42 -342 L66 -336 L36 -332 Z", "#222c3c")
    b += path("M18 -340 C48 -340 40 -312 30 -306 C34 -322 26 -328 10 -332 Z", "#1a120c")
    cuff = lambda x1, y1: circ(x1, y1, 16, "#a8332c")
    if arms == "books":
        b += limb([(-52, -258), (-76, -200), (-34, -186)], sh, 32) + "".join(rect(-62, -220 + k * 17, 66, 15, c, 2) for k, c in enumerate(("#7a3030", "#35553f", "#8a6a2a"))) + circ(-30, -180, 20, skin)
        b += limb([(52, -258), (84, -200), (96, -158)], sh, 32) + cuff(94, -166) + line(92, -190, 138, 0, "#4a2c14", 15) + circ(108, -130, 9, "#4a2c14") + circ(124, -60, 9, "#4a2c14") + circ(97, -156, 21, skin)
    elif arms == "down":
        b += limb([(-52, -258), (-76, -196), (-72, -134)], sh, 32, skin, 21) + limb([(52, -258), (78, -196), (74, -134)], sh, 32, skin, 21)
    elif arms == "grab":
        b += limb([(-52, -258), (10, -232), (112, -250)], sh, 32, skin, 22) + limb([(52, -256), (104, -214), (146, -232)], sh, 32, skin, 22)
    elif arms == "point":
        b += limb([(-52, -258), (-76, -196), (-70, -140)], sh, 32, skin, 21) + limb([(52, -256), (106, -232), (160, -236)], sh, 32, skin, 21)
    elif arms == "ride":
        b += limb([(40, -256), (90, -214), (140, -200)], sh, 30, skin, 19)
    return g(b, x, y, s, flip)


def varenka(x, y, s=1.0, flip=1, arms="hips", mouth="smile", skirt=True):
    """Tall, black-browed, red-cheeked; embroidered sleeves, a dark red skirt, coral beads, her braid round her head."""
    sh, sk = "#f1ebdd", "#8e2f3a"
    b = ""
    if skirt:
        b += rect(-24, -30, 18, 30, INK) + rect(10, -30, 18, 30, INK)
        b += path("M-36 -178 L36 -178 L82 -18 Q0 6 -82 -18 Z", sk) + path("M-72 -38 Q0 -16 72 -38", "none", GOLD, 6) + path("M-12 -174 L-24 -12 M14 -174 L28 -12", "none", "#6e1f2a", 4)
    b += path("M-40 -264 C-16 -280 20 -280 42 -264 L36 -178 L-36 -178 Z", sh) + path("M-34 -222 L-26 -178 L26 -178 L34 -222 Q0 -200 -34 -222 Z", "#2c2440")
    b += rect(-8, -290, 22, 22, SKIN) + circ(4, -314, 32, SKIN) + face(SKIN, "#120c08", mouth, True)
    b += path("M-29 -312 C-40 -362 42 -368 40 -316 C28 -338 12 -342 6 -332 C-4 -342 -22 -334 -29 -312 Z", "#1c1210")
    b += path("M-30 -332 C-18 -364 28 -366 40 -332", "none", "#2c1c16", 13) + "".join(circ(a, c, 6, "#c0453a") for a, c in ((-22, -352), (28, -352), (3, -362)))
    b += "".join(circ(4 + 25 * math.sin(a / 5), -272 + 15 * math.cos(a / 5), 4.5, "#c0453a") for a in range(-7, 8, 2))

    def arm(pts):
        out = limb(pts, sh, 26, SKIN, 12)
        mx, my = pts[1]
        return out + path(f"M{mx-10} {my-6} l20 12 M{mx+10} {my-6} l-20 12", "none", "#a8332c", 4)

    if arms == "hips":
        b += arm([(-36, -254), (-82, -212), (-36, -180)]) + arm([(38, -254), (84, -212), (38, -180)])
    elif arms == "sing":
        b += arm([(-36, -254), (-84, -232), (-116, -268)]) + arm([(38, -254), (72, -204), (34, -226)])
    elif arms == "fan":
        b += arm([(-36, -254), (-56, -198), (-10, -186)]) + arm([(38, -254), (66, -204), (54, -250)])
        b += "".join(path(f"M54 -248 L{54 + 82 * math.cos(math.radians(a)):.0f} {-248 - 82 * math.sin(math.radians(a)):.0f} L{54 + 82 * math.cos(math.radians(a + 16)):.0f} {-248 - 82 * math.sin(math.radians(a + 16)):.0f} Z",
                          "#d9b45a" if a % 32 else "#b8862f") for a in range(20, 132, 16))
    elif arms == "books":
        b += arm([(-36, -254), (-52, -196), (-8, -190)]) + rect(-34, -224, 56, 17, "#35553f", 2) + rect(-30, -208, 56, 17, "#7a3030", 2) + arm([(38, -254), (74, -230), (82, -290)])
    elif arms == "down":
        b += arm([(-36, -254), (-54, -198), (-48, -150)]) + arm([(38, -254), (56, -198), (50, -150)])
    elif arms == "arm":
        b += arm([(-36, -254), (-54, -198), (-48, -150)]) + arm([(38, -254), (56, -200), (90, -206)])
    elif arms == "ride":
        b += arm([(34, -254), (84, -214), (136, -198)])
    return g(b, x, y, s, flip)


def man(x, y, s=1.0, flip=1, coat="#2f3a55", hair="#3a2a1c", beard=None, mouth="calm", arms="down", glasses=False, skin=SKIN):
    """A schoolmaster or official in a uniform frock coat."""
    b = legs("#22242e")
    b += path("M-40 -266 C-18 -282 20 -282 42 -266 L48 -112 L-48 -112 Z", coat) + "".join(circ(10, yy, 5, GOLD) for yy in (-236, -204, -172, -140))
    b += path("M-12 -276 L4 -256 L20 -276 Z", "#efe9da")
    b += circ(4, -312, 31, skin) + face(skin, hair, mouth)
    b += path("M-28 -310 C-36 -356 36 -362 36 -322 C18 -342 -10 -338 -28 -310 Z", hair)
    if beard:
        b += path("M-22 -298 C-18 -246 28 -246 34 -298 C20 -282 -6 -282 -22 -298 Z", beard) + path("M-6 -292 q13 -8 28 0", "none", beard, 7)
    if glasses:
        b += circ(-4, -314, 10, "none", 'stroke="#2a2a30" stroke-width="3"') + circ(19, -314, 10, "none", 'stroke="#2a2a30" stroke-width="3"')
    if arms == "down":
        b += limb([(-34, -252), (-52, -196), (-48, -146)], coat, 23, skin, 13) + limb([(34, -252), (52, -196), (48, -146)], coat, 23, skin, 13)
    elif arms == "clasp":
        b += limb([(-34, -252), (-46, -188), (4, -168)], coat, 23, skin, 13) + limb([(34, -252), (46, -188), (8, -168)], coat, 23, skin, 13)
    elif arms == "glass":
        b += limb([(-34, -252), (-52, -196), (-48, -146)], coat, 23, skin, 13) + limb([(34, -250), (60, -208), (88, -232)], coat, 23, skin, 13)
        b += path("M82 -272 h24 l-8 28 h-8 Z", "#e0b050") + line(94, -244, 94, -228, "#e8e8f0", 3)
    return g(b, x, y, s, flip)


def lady(x, y, s=1.0, flip=1, dress="#5a3e6a", hair="#5a4030", arms="clasp", mouth="smile", hat=None):
    b = path("M-40 -180 L40 -180 C62 -110 86 -50 92 0 L-92 0 C-84 -50 -62 -110 -40 -180 Z", dress) + path("M-80 -28 Q0 -8 80 -28", "none", "#00000040", 8)
    b += path("M-40 -262 C-16 -280 20 -280 42 -262 L38 -178 L-38 -178 Z", dress) + path("M-14 -274 L4 -250 L22 -274 Z", "#efe9da")
    b += circ(4, -312, 31, SKIN) + face(SKIN, hair, mouth)
    b += path("M-30 -306 C-42 -358 40 -366 38 -318 C20 -342 -8 -340 -30 -306 Z", hair) + circ(-10, -352, 19, hair)
    if hat:
        b += ell(4, -346, 56, 11, hat) + path("M-22 -350 C-20 -378 30 -378 32 -350 Z", hat) + path("M24 -366 q30 -22 34 6 q-18 -8 -34 -6 Z", "#d9c8b0")
    if arms == "clasp":
        b += limb([(-34, -250), (-50, -190), (2, -176)], dress, 22, SKIN, 11) + limb([(34, -250), (52, -190), (8, -174)], dress, 22, SKIN, 11)
    elif arms == "gasp":
        b += limb([(-34, -250), (-52, -200), (-18, -262)], dress, 22, SKIN, 11) + limb([(34, -250), (58, -200), (30, -262)], dress, 22, SKIN, 11)
    elif arms == "whisper":
        b += limb([(-34, -250), (-50, -190), (2, -176)], dress, 22, SKIN, 11) + limb([(34, -250), (68, -226), (38, -288)], dress, 22, SKIN, 11)
    return g(b, x, y, s, flip)


def afanasy(x, y, s=1.0, flip=1, mouth="sad"):
    """An old drunken cook: apron, stubble, arms folded."""
    sh = "#8a8478"
    b = legs("#4a4034", "#2a2018")
    b += path("M-40 -262 C-18 -276 18 -276 38 -262 L44 -120 L-44 -120 Z", sh) + path("M-30 -214 L30 -214 L40 -70 L-40 -70 Z", "#d8d2c0") + ell(-8, -120, 12, 9, "#a89a78", op(.8))
    b += circ(4, -308, 31, "#d8a084") + face("#d8a084", "#b8b2a6", mouth) + circ(10, -297, 8, "#c0503c")
    b += path("M-20 -296 C-12 -270 26 -270 32 -296", "none", "#b8b2a6", 7, 'stroke-dasharray="2 7"')
    b += path("M-30 -310 l-16 -8 l12 -4 l-14 -16 l22 4 l-4 -18 l18 12 l10 -16 l10 18 l16 -10 l-2 20 l14 6 l-18 8 C16 -340 -10 -338 -30 -310 Z", "#c4beb2")
    b += limb([(-34, -250), (-52, -196), (20, -200)], sh, 24, "#d8a084", 12) + limb([(34, -250), (54, -190), (-18, -184)], sh, 24, "#d8a084", 12)
    return g(b, x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#2a2018"):
    b = path("M-70 0 L-62 -44 C-66 -74 -30 -80 20 -74 C36 -100 56 -118 70 -108 L100 -98 L96 -84 L72 -82 C68 -62 62 -50 52 -42 L56 0 L42 0 L34 -34 L-34 -34 L-48 0 Z", col)
    b += path("M62 -110 q-18 -6 -18 24 q10 -4 18 -14 Z", "#140e0a") + path("M-62 -62 q-30 -8 -34 -40", "none", col, 10) + circ(76, -100, 3, "#e8d8a0")
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- night in the village
def stars(seed, n=90, h=380, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(.8, 2.4) * k, "#eef2ff", op(f"{r.uniform(.2, .85):.2f}")) for _ in range(n))


def moon(x, y, r=56):
    return glow(x, y, r * 4.5, "#bccaf0", .5) + circ(x, y, r, "#f2f0e0") + circ(x - r * .3, y - r * .2, r * .22, "#d8d8cc") + circ(x + r * .25, y + r * .3, r * .15, "#d8d8cc")


def night(seed, mx=1320, my=150, h=900):
    return vgrad(0, 0, W, h, "#0a1030", "#1c2a58", "#3a4a78") + stars(seed, 130, 420) + moon(mx, my)


def hut(x, y, s=1.0, wall="#8a98b8", roof="#2c2c48", lit=False):
    b = rect(-90, -86, 180, 88, wall) + path("M-116 -80 C-70 -150 -30 -170 0 -170 C40 -170 80 -140 116 -80 Z", roof)
    b += "".join(path(f"M{a} -84 q8 -34 22 -52", "none", "#4a4a6a", 3) for a in range(-90, 80, 30))
    for a in (-56, 24):
        b += rect(a, -62, 32, 34, "#ffcc6a" if lit else "#232c4c") + path(f"M{a+16} -62 v34 M{a} -45 h32", "none", "#c8d0e4", 3)
    return g(b, x, y, s)


def willow(x, y, s=1.0, col="#17263c", seed=3):
    r = R(seed)
    b = path("M-16 0 C-6 -60 -22 -100 -4 -160 L16 -158 C6 -100 22 -60 20 0 Z", "#101a2c")
    b += ell(4, -214, 100, 78, col)
    for _ in range(54):
        a = r.uniform(-104, 104)
        top = -214 - 70 * math.cos(a / 74) + r.uniform(0, 46)
        b += path(f"M{a:.0f} {top:.0f} q{a*.12:.0f} 30 {a*.1:.0f} {r.uniform(90, 150):.0f}", "none", r.choice([col, "#223652", col]), 7)
    return g(b, x, y, s)


def haystack(x, y, s=1.0, col="#4a5070"):
    return g(path("M-100 0 C-92 -90 -40 -150 0 -158 C44 -148 96 -86 104 0 Z", col) + "".join(path(f"M{a} -8 q6 -60 {-a*.5:.0f} -110", "none", "#6a7090", 3) for a in range(-70, 90, 28)), x, y, s)


def tufts(seed, y0, y1, n, col, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += "".join(path(f"M{x:.0f} {y:.0f} q{d*.3:.0f} -18 {d:.0f} {-r.uniform(18, 36):.0f}", "none", col, 3) for d in (-14, -3, 9, 18))
    return out


def hay(x0, y0, w, h, seed, n=260):
    r = R(seed)
    out = path(f"M{x0} {y0+h} C{x0+w*.1} {y0} {x0+w*.5} {y0-h*.25} {x0+w} {y0+h*.4} L{x0+w} {y0+h} Z", "#8a6c30")
    for _ in range(n):
        a, c = x0 + r.uniform(.05, .95) * w, y0 + r.uniform(.2, .95) * h
        out += line(a, c, a + r.uniform(-50, 50), c + r.uniform(-16, 16), r.choice(["#c8a450", "#a8863c", "#e0c070"]), 3, op(.7))
    return out


def barn(x=0, door_x=420, dw=560):
    """The elder's barn front: planks, thatch, a wide open door (dark inside)."""
    b = rect(x, 170, 1130, 640, "#3a2a2c") + "".join(line(x + a, 170, x + a, 810, "#22181c", 5) for a in range(40, 1130, 62))
    b += rect(door_x, 300, dw, 510, "#0c0a14") + rect(door_x - 26, 280, dw + 52, 26, "#5a4238") + rect(door_x - 26, 300, 26, 510, "#4a352e") + rect(door_x + dw, 300, 26, 510, "#4a352e")
    b += path(f"M{x-60} 230 C{x+200} 40 {x+800} 20 {x+1190} 220 L{x+1190} 258 C{x+820} 190 {x+260} 190 {x-60} 264 Z", "#4a4256")
    r = R(5)
    b += "".join(line(a := x + r.uniform(0, 1100), c := r.uniform(130, 220), a - r.uniform(6, 20), c + r.uniform(30, 60), "#6a607a", 4, op(.7)) for _ in range(120))
    return b


def burkin_lying(x, y, s=1.0, tone=None):
    """Lying in the hay, propped on an elbow."""
    coat = "#3e4c3c"
    b = path("M-40 0 C-30 -60 20 -100 80 -92 C150 -70 220 -56 300 -50 L306 -6 C220 6 80 12 -40 0 Z", coat) + path("M298 -52 l34 -22 l16 74 l-46 0 Z", "#1c140e")
    b += circ(34, -130, 34, "#c89a7c") + path("M12 -118 C2 -84 22 -30 50 -16 C70 -44 78 -88 64 -116 C50 -100 34 -122 12 -118 Z", "#120e0c")
    b += circ(30, -134, 3.4, INK) + circ(52, -134, 3.4, INK) + path("M22 -145 q9 -5 16 0 M46 -145 q9 -4 15 1", "none", "#120e0c", 4) + path("M22 -158 q12 -8 26 -2", "none", "#e8d8c8", 4, op(.6))
    b += limb([(20, -80), (-24, -20), (22, -104)], coat, 24, "#c89a7c", 13)
    return g(b, x, y, s)


# ---------------------------------------------------------------- the town and its rooms
def room(wall="#b79a6a", stripe="#a8895a", floor="#6a4628", fy=700, seed=1):
    b = rect(0, 0, W, fy, wall) + "".join(rect(a, 0, 22, fy, stripe, 0, op(.6)) for a in range(30, W, 110))
    b += "".join(circ(a + 66, c, 7, stripe) for a in range(30, W, 110) for c in range(60, fy - 100, 110))
    b += rect(0, fy - 34, W, 34, "#5a3a24") + rect(0, fy, W, H - fy, floor)
    b += "".join(line(0, y, W, y, "#3a2416", 4, op(.55)) for y in range(fy + 40, H, 50)) + "".join(line(a, fy, a + (a - 800) * .35, H, "#3a2416", 3, op(.4)) for a in range(0, W + 200, 230))
    return b


def window(x, y, w=240, h=300, sky="#bfe0ee", curtain="#8a3a34"):
    b = rect(x - 16, y - 16, w + 32, h + 32, "#e8dcc0") + rect(x, y, w, h, sky) + path(f"M{x} {y+h} q{w*.3:.0f} -70 {w*.55:.0f} -40 q{w*.25:.0f} -40 {w*.45:.0f} -10 v50 Z", "#7a9a5a")
    b += line(x + w / 2, y, x + w / 2, y + h, "#e8dcc0", 10) + line(x, y + h * .36, x + w, y + h * .36, "#e8dcc0", 10)
    if curtain:
        for sx, d in ((x - 16, 1), (x + w + 16, -1)):
            b += path(f"M{sx} {y-30} h{d*90} C{sx+d*70} {y+h*.4:.0f} {sx+d*20} {y+h*.6:.0f} {sx+d*52} {y+h+60} L{sx} {y+h+60} Z", curtain)
        b += rect(x - 40, y - 46, w + 80, 20, "#5a3a24", 6)
    return b


def frame_pic(x, y, w=150, h=190, inner="#6a7458"):
    return rect(x, y, w, h, GOLD) + rect(x + 12, y + 12, w - 24, h - 24, inner) + circ(x + w / 2, y + h * .42, w * .17, "#d8b89a") + path(f"M{x+w*.22:.0f} {y+h-12} q{w*.28:.0f} {-h*.42:.0f} {w*.56:.0f} 0 Z", "#2a2430")


def table(x, y, w, col="#5a3420", h=150, cloth=None):
    b = ""
    if cloth:
        b += path(f"M{x} {y} L{x+w} {y} L{x+w+30} {y+h*.8:.0f} Q{x+w/2} {y+h*.95:.0f} {x-30} {y+h*.8:.0f} Z", cloth)
    else:
        b += rect(x + 30, y, 24, h, col) + rect(x + w - 54, y, 24, h, col)
    return b + rect(x - 14, y - 12, w + 28, 24, col, 6)


def house(x, y, w, h, wall, roof, n=3, door=False):
    b = rect(x, y - h, w, h, wall) + path(f"M{x-20} {y-h} L{x+40} {y-h-76} L{x+w-40} {y-h-76} L{x+w+20} {y-h} Z", roof) + rect(x, y - h, w, 12, "#f0e6cc") + rect(x, y - 26, w, 26, "#7a6a5a")
    step = w / n
    for k in range(n):
        a = x + k * step + step / 2 - 30
        if door and k == n // 2:
            b += rect(a, y - 150, 60, 150, "#4a2c1c") + circ(a + 48, y - 74, 5, GOLD)
        else:
            b += rect(a - 8, y - h + 50, 76, 106, "#f0e6cc") + rect(a, y - h + 58, 60, 90, "#4a5a6a") + line(a + 30, y - h + 58, a + 30, y - h + 148, "#f0e6cc", 6) + line(a, y - h + 90, a + 60, y - h + 90, "#f0e6cc", 6)
    return b


def street(sky=("#9ac4dc", "#e8e4cc"), ground="#a8926a", pave="#8a7a62", gy=640):
    b = vgrad(0, 0, W, gy, *sky)
    b += "".join(ell(a, c, 130, 30, "#fbf6e8", op(.7)) + ell(a + 60, c - 18, 80, 30, "#fbf6e8", op(.7)) for a, c in ((260, 110), (1180, 80)))
    b += house(-40, gy, 420, 300, "#d8b46a", "#4a6a52") + house(430, gy, 380, 250, "#c8d0c0", "#8a4a3a") + house(870, gy, 330, 330, "#e0c8a0", "#4a6a52", 3, True) + house(1260, gy, 420, 260, "#b8a0a0", "#5a5a66")
    b += rect(0, gy, W, H - gy, ground) + rect(0, gy, W, 56, pave) + "".join(line(a, gy, a - 24, gy + 56, "#6a5a46", 3) for a in range(40, W + 60, 90))
    r = R(8)
    b += "".join(ell(r.uniform(0, W), r.uniform(gy + 80, H - 10), r.uniform(10, 30), r.uniform(4, 9), "#8a7452", op(.6)) for _ in range(60))
    return b


def blossom_tree(x, y, s=1.0, seed=4, leaf="#5a8a46"):
    r = R(seed)
    b = path("M-12 0 L-6 -170 L10 -170 L16 0 Z", "#4a3424")
    for _ in range(40):
        b += circ(r.uniform(-90, 90), r.uniform(-310, -170), r.uniform(26, 48), r.choice([leaf, "#6a9a52", "#4a7a3a"]))
    b += "".join(circ(r.uniform(-100, 100), r.uniform(-320, -170), 7, "#fbf0ee") for _ in range(26))
    return g(b, x, y, s)


# ---------------------------------------------------------------- the pictures
def p01_barn():
    b = night(1, 1400, 150) + hut(1280, 690, .8) + hut(1500, 700, .65) + willow(1170, 720, 1.1) + vgrad(0, 700, W, 200, "#2c3a4a", "#0e121c")
    b += barn(0, 330, 640) + rect(0, 800, 1130, 100, "#161620")
    b += hay(350, 660, 600, 160, 2) + burkin_lying(500, 722, 1.2)
    b += rect(356, 306, 588, 500, "#0a0818", 0, op(.22))
    b += ivan(1040, 850, 1.35, 1) + dog(1290, 862, 1.05, -1) + dog(180, 870, 1.0, 1, "#3a2a20")
    return b + tufts(3, 830, 895, 40, "#0a0e16")


def p02_mavra():
    b = rect(0, 0, W, H, "#3a2c3a") + "".join(line(0, y, W, y, "#2a1e2a", 7) for y in range(60, 720, 92))
    b += rect(0, 720, W, 180, "#2a1c18") + "".join(line(a, 720, a + (a - 800) * .3, 900, "#180f0c", 4) for a in range(0, 1800, 200))
    # the window with the night outside
    b += rect(150, 170, 350, 340, "#8a6a48") + rect(168, 188, 314, 304, "#1c2a58") + moon(400, 270, 34) + path("M168 492 q90 -90 170 -40 q70 -60 144 -20 v60 Z", "#101830")
    b += line(325, 188, 325, 492, "#8a6a48", 14) + line(168, 340, 482, 340, "#8a6a48", 14)
    b += path("M168 492 L482 492 L760 880 L330 880 Z", "#bccaf0", e=op(.09))
    # the great stove
    b += rect(820, 240, 560, 500, "#d8d0c0", 18) + rect(940, 20, 150, 220, "#c8c0b0") + rect(800, 220, 600, 40, "#b8ac98", 8) + rect(800, 520, 600, 26, "#b8ac98")
    b += path("M900 720 L900 620 Q990 560 1080 620 L1080 720 Z", "#1a0e0a") + glow(990, 680, 150, "#ff8a3a", .85) + path("M950 718 q20 -60 40 -20 q16 -44 34 -10 q20 -20 20 30 Z", "#ffb050")
    b += "".join(rect(a, 300, 100, 70, "#c4bcaa", 8) for a in (880, 1040, 1200))
    # Mavra, sitting behind the stove
    m = rect(-70, -110, 130, 110, "#5a3c24", 10) + path("M-50 -100 C-60 -200 -26 -236 4 -236 C36 -236 52 -196 50 -130 L112 -120 L124 0 L26 0 L20 -90 Z", "#5a5a7a")
    m += path("M-40 -150 C0 -120 60 -130 80 -118 L110 -10 L40 -10 Z", "#8a3a30")
    m += g(circ(4, -312, 33, "#d8a888") + face("#d8a888", "#4a3020", "calm"), 4, 48)
    m += path("M-30 -262 C-40 -312 42 -318 44 -268 C30 -292 -4 -292 -14 -262 C-18 -240 -10 -220 -20 -208 L-52 -214 Z", "#b83c34")
    m += limb([(-20, -200), (-30, -140), (50, -128)], "#5a5a7a", 28, "#d8a888", 15) + limb([(30, -200), (60, -150), (60, -126)], "#5a5a7a", 28, "#d8a888", 15)
    b += g(m, 1440, 850, 1.25, -1)
    b += ell(660, 838, 70, 34, "#2a1c14") + path("M612 826 q-30 -50 14 -52 q6 18 16 20 q22 -10 40 4 q18 -4 22 -22 q30 14 4 50 Z", "#2a1c14")
    return b


def p03_galoshes():
    b = street(("#7ab4e0", "#f4ecc8")) + glow(1420, 130, 230, "#fff0a0", .9) + circ(1420, 130, 58, "#ffe27a")
    b += blossom_tree(330, 700, 1.0, 11) + blossom_tree(1480, 700, .9, 12)
    # people in summer clothes look round at him
    b += lady(1180, 800, .85, -1, "#e8d8e0", "#6a4a30", "whisper", "smile", "#e0c070") + man(1330, 805, .9, -1, "#e4dcc4", "#8a5a30", mouth="smile")
    b += man(320, 810, .85, 1, "#d8d0b4", "#2a1a10", "#2a1a10", "smile")
    b += ell(790, 858, 150, 20, "#000", e=op(.2)) + belikov(760, 855, 1.75, 1)
    return b


def blackboard(x, y, w, h):
    return rect(x - 16, y - 16, w + 32, h + 32, "#6a4424", 8) + rect(x, y, w, h, "#25392f") + rect(x, y + h, w, 14, "#8a6038")


def txt(x, y, s, t, f, e=""):
    return f'<text x="{x}" y="{y}" font-family="Lora, Georgia, serif" font-size="{s}" text-anchor="middle" fill="{f}" {e}>{t}</text>'


def p04_anthropos():
    b = room("#9a9a7a", "#8c8c6c") + blackboard(150, 120, 820, 400)
    b += txt(560, 300, 128, "ἄνθρωπος", "#eef0e4", 'font-style="italic"') + txt(560, 430, 66, "α β γ δ ε", "#b8c4b4")
    b += frame_pic(1230, 90, 170, 220)
    b += belikov(1140, 820, 1.6, -1, "finger", "smile", hat=False)
    b += glow(1010, 340, 90, "#ffe0a0", .4)
    # boys at their desks, seen from behind
    for k, x in enumerate((190, 480, 770)):
        b += circ(x, 700, 50, ("#6a4224", "#2c1c12", "#a8783c")[k]) + circ(x - 50, 712, 12, SKIN) + circ(x + 50, 712, 12, SKIN)
        b += path(f"M{x-86} 860 C{x-80} 760 {x-40} 748 {x} 748 C{x+40} 748 {x+80} 760 {x+86} 860 Z", "#38466a")
        b += rect(x - 125, 820, 250, 26, "#7a4c28", 6) + rect(x - 110, 846, 220, 60, "#5a3418")
    return b


def p05_council():
    b = room("#8a7a5a", "#7e6e50") + window(120, 130, 220, 290, "#b0b8c0", "#4a5a40") + window(1260, 130, 220, 290, "#b0b8c0", "#4a5a40") + frame_pic(715, 80, 180, 230)
    # a clock
    b += circ(1080, 170, 66, "#5a3a24") + circ(1080, 170, 54, "#efe6d2") + line(1080, 170, 1080, 126, INK, 5) + line(1080, 170, 1110, 186, INK, 7)
    b += man(300, 770, 1.15, 1, "#2f3a55", "#6a4a2a", None, "sad", "clasp") + man(520, 730, 1.1, 1, "#3a3248", "#2a1a10", "#2a1a10", "sad", "clasp")
    b += man(1100, 730, 1.1, -1, "#2f4a45", "#8a8a88", "#a8a8a4", "sad", "clasp", True) + man(1330, 770, 1.15, -1, "#2f3a55", "#4a2a18", None, "sad", "clasp", True)
    b += burkin(1500, 800, 1.1, -1, "down", "sad")
    b += belikov(800, 730, 1.15, 1, "finger", "sad", hat=False)
    b += table(240, 590, 1140, "#4a2a18", 250, "#2e5a46")
    r = R(51)
    for x in (360, 560, 960, 1180):
        b += rect(x, 556, 90, 24, "#efe9da", 2, f'transform="rotate({r.uniform(-8, 8):.0f} {x} 560)"')
    b += rect(760, 540, 80, 40, "#1a1a22", 6) + line(800, 540, 830, 488, "#e8e4da", 5)
    return b


def p05b_home():
    b = room("#6a6a72", "#5c5c66", "#4a3220")
    # closed shutters, bolts
    for x in (140, 460):
        b += rect(x, 150, 240, 340, "#5a3a24") + "".join(line(x + 20, y, x + 220, y, "#3a2414", 9) for y in range(190, 470, 40)) + line(x + 120, 150, x + 120, 490, "#2a1a0e", 8) + rect(x + 70, 310, 100, 18, "#8a8a92", 4)
    # a door with many bolts
    b += rect(1230, 90, 280, 610, "#4a2e1c", 6) + rect(1262, 130, 216, 230, "#3a2214") + rect(1262, 400, 216, 250, "#3a2214")
    b += "".join(rect(1236, y, 90, 20, "#9a9aa4", 5) + circ(1316, y + 10, 8, "#5a5a64") for y in (230, 330, 450, 540))
    b += glow(790, 380, 380, "#ffc060", .55)
    b += belikov(700, 800, 1.35, 1, "hunched", "sad", hat=False)
    b += g(path("M-30 -322 C-34 -372 20 -382 42 -352 C70 -340 84 -312 88 -286 L66 -300 C54 -322 40 -332 34 -334 C14 -344 -12 -340 -30 -322 Z", "#d8d4c8") + circ(89, -282, 12, "#d8d4c8"), 700, 800, 1.35)
    b += table(560, 660, 460, "#5a3420", 190, "#d8d0ba")
    # supper: a fish, a candle
    b += ell(800, 640, 110, 18, "#eee8da") + path("M720 636 q70 -34 130 0 q-60 32 -130 0 Z", "#b89a5a") + path("M848 636 l34 -18 v36 Z", "#b89a5a") + circ(738, 632, 4, INK)
    b += rect(950, 560, 18, 90, "#efe9da") + ell(959, 650, 40, 9, "#8a6a30") + path("M959 520 q-16 26 0 40 q16 -14 0 -40 Z", "#ffc050") + glow(959, 540, 90, "#ffd060", .8)
    b += afanasy(1180, 830, 1.35, -1)
    return b


def p06_bed():
    b = vgrad(0, 0, W, 900, "#14142a", "#2a1e30")
    # a room like a box
    b += path("M120 60 L1480 60 L1480 760 L120 760 Z", "#3a3048") + path("M0 0 L120 60 L120 760 L0 900 Z", "#262036") + path("M1600 0 L1480 60 L1480 760 L1600 900 Z", "#262036")
    b += path("M0 900 L120 760 L1480 760 L1600 900 Z", "#2c1c18")
    # the half open door and Afanasy's shadow
    b += rect(1250, 190, 190, 570, "#ffb860", 0, op(.5)) + glow(1340, 470, 260, "#ff9a40", .4) + path("M1330 760 L1330 440 C1310 420 1310 360 1350 350 C1392 356 1394 414 1374 436 C1420 460 1424 560 1410 760 Z", "#1a0e14")
    # the bed with its curtains
    b += rect(250, 170, 40, 640, "#4a2c1c") + rect(1060, 170, 40, 640, "#4a2c1c") + rect(230, 140, 890, 50, "#6a2838", 8)
    b += "".join(circ(a, 190, 30, "#6a2838") for a in range(270, 1100, 60))
    b += rect(290, 190, 770, 460, "#1c1626")
    b += rect(260, 600, 830, 160, "#5a3a24", 10) + ell(420, 570, 150, 70, "#cfc8bc")
    # Belikov, the blanket up to his spectacles, nightcap
    b += circ(450, 520, 62, PALE) + path("M392 500 C394 420 500 414 520 480 C560 460 600 500 616 540 C560 520 540 520 516 500 Z", "#e4e0d2") + circ(620, 548, 18, "#c8c4b4")
    b += circ(428, 520, 23, "#101018") + circ(480, 520, 23, "#101018") + line(450, 518, 458, 518, "#101018", 6) + path("M416 512 l12 -7 M468 512 l12 -7", "none", "#9ab0c8", 4)
    b += path("M300 640 C340 560 400 534 460 556 C540 580 640 520 760 548 C900 580 1000 560 1070 600 L1070 700 L300 700 Z", "#7a4a5a") + path("M390 566 q70 -26 140 0", "none", "#e8e0d0", 22)
    b += circ(390, 566, 18, PALE) + circ(536, 566, 18, PALE)
    b += path("M290 190 C400 220 380 420 300 640 L270 640 L270 190 Z", "#8a3448") + path("M1060 190 C900 240 940 460 1000 700 L1085 700 L1085 190 Z", "#8a3448") + path("M1010 200 C950 360 980 520 1030 690", "none", "#6a2438", 12)
    # galoshes and umbrella by the bed
    b += "".join(path(f"M{a} 790 C{a-6} 830 {a+10} 836 {a+40} 834 L{a+110} 834 C{a+124} 800 {a+70} 788 {a+40} 784 Z", "#08070c") for a in (330, 480))
    b += line(1150, 400, 1180, 800, "#0a0810", 10) + path("M1146 450 L1166 446 L1194 740 L1180 780 L1166 744 Z", "#16141f")
    # the dreams
    b += "".join(txt(x, y, s, "?", "#8a80b0", op(.55)) for x, y, s in ((660, 330, 110), (760, 420, 70), (850, 300, 90)))
    return b


def p07_nameday():
    b = room("#a86a54", "#9a5c48", "#7a5230") + window(90, 120, 220, 300, "#1c2a58", "#d8b45a") + frame_pic(420, 110, 150, 190) + frame_pic(1150, 100, 160, 200, "#5a4a60")
    b += glow(800, 120, 460, "#ffd880", .6) + line(800, 0, 800, 90, GOLD, 6) + ell(800, 110, 110, 16, GOLD) + "".join(rect(a - 6, 70, 12, 42, "#efe9da") + path(f"M{a} 44 q-9 16 0 26 q9 -10 0 -26 Z", "#ffd060") for a in (710, 770, 830, 890))
    b += man(220, 780, 1.1, 1, "#2f3a55", "#8a8a88", "#a8a8a4", "calm", "glass", True) + lady(430, 770, 1.05, 1, "#5a3e6a", "#5a4030", "clasp") + man(1420, 780, 1.1, -1, "#3a3248", "#2a1a10", None, "smile", "glass")
    b += burkin(1250, 790, 1.15, -1, "down", "smile")
    b += varenka(800, 810, 1.5, 1, "sing", "laugh")
    b += belikov(1050, 825, 1.2, -1, "hunched", "smile", hat=False)
    r = R(71)
    for _ in range(11):
        x, y = r.uniform(560, 1100), r.uniform(150, 380)
        b += ell(x, y, 15, 11, "#fff0c0") + line(x + 13, y, x + 13, y - 52, "#fff0c0", 5) + path(f"M{x+13:.0f} {y-52:.0f} q24 8 18 30", "none", "#fff0c0", 5)
    return b


def p08_theatre():
    b = rect(0, 0, W, H, "#3a1020") + "".join(rect(a, 0, 36, H, "#4a1628") for a in range(0, W, 120))
    b += glow(800, 320, 620, "#ffc860", .35)
    # the box
    b += rect(330, 90, 940, 600, "#1a0810") + path("M330 90 L1270 90 L1270 200 Q1150 130 1040 200 Q920 130 800 200 Q680 130 560 200 Q450 130 330 200 Z", "#9a2838")
    b += path("M330 90 C470 220 420 480 330 690 Z", "#9a2838") + path("M1270 90 C1130 220 1180 480 1270 690 Z", "#9a2838")
    b += varenka(640, 820, 1.55, 1, "fan", "smile", skirt=False)
    b += belikov(990, 800, 1.2, -1, "hunched", "sad", hat=False, umbrella=False)
    b += rect(290, 590, 1020, 60, GOLD, 12) + rect(320, 650, 960, 150, "#8a2434") + "".join(circ(a, 725, 40, "none", f'stroke="{GOLD}" stroke-width="9"') + circ(a, 725, 12, GOLD) for a in range(400, 1260, 160)) + rect(290, 795, 1020, 30, GOLD, 8)
    for x in (140, 1460):
        b += line(x, 300, x, 380, GOLD, 8) + circ(x, 285, 20, "#ffe8a0") + glow(x, 285, 110, "#ffd060", .7)
    # heads in the stalls
    r = R(81)
    b += "".join(circ(x, 892 - r.uniform(0, 14), 44, "#120610") + ell(x, 960, 80, 50, "#120610") for x in range(60, 1640, 130))
    return b


def p09_street():
    b = street() + blossom_tree(820, 700, .9, 91)
    b += kovalenko(1010, 850, 1.45, 1, "books", "shout", stride=22)
    b += varenka(520, 845, 1.35, 1, "books", "shout")
    b += man(150, 790, .8, 1, "#4a5a4a", "#8a8a88", "#a8a8a4", "smile") + dog(1400, 850, .9, -1, "#8a6a40")
    b += "".join(path(f"M{x} {y} l{dx} {dy}", "none", "#7a2a22", 9) for x, y, dx, dy in ((660, 350, 40, -26), (680, 400, 52, -4), (850, 300, -36, -30), (830, 355, -50, -10)))
    return b


def portrait(x, y, s=1.0):
    b = rect(-76, -190, 152, 190, GOLD, 6) + rect(-62, -176, 124, 162, "#d8c8a8")
    b += path("M-52 -14 C-46 -70 -20 -76 0 -76 C24 -76 46 -70 52 -14 Z", "#8e2f3a") + circ(0, -108, 34, SKIN) + path("M-34 -104 C-44 -158 44 -158 34 -104 C20 -132 -18 -134 -34 -104 Z", "#1c1210")
    b += path("M-20 -120 q9 -7 16 -1 M6 -121 q9 -5 15 1", "none", INK, 4) + circ(-11, -108, 4, INK) + circ(13, -108, 4, INK) + path("M-14 -92 q15 14 30 0", "none", "#8a2e28", 4)
    b += "".join(circ(a, -66 - abs(a) * -.2, 4, "#c0453a") for a in range(-22, 24, 11))
    return g(b, x, y, s)


def p10_portrait():
    b = room("#6a6e62", "#5e6256", "#4a3220") + window(140, 130, 230, 300, "#24345c", "#5a4a60") + moon(300, 200, 22)
    b += glow(1010, 470, 420, "#ffc860", .55)
    b += rect(390, 460, 40, 300, "#4a2c1c", 8) + rect(390, 450, 150, 40, "#4a2c1c", 8)
    b += belikov(600, 800, 1.45, 1, "hunched", "sad", hat=False)
    b += table(620, 640, 680, "#5a3420", 230)
    b += portrait(900, 632, 1.15)
    b += rect(1150, 590, 40, 42, "#c8a040", 8) + path("M1140 590 q30 -90 60 0 Z", "#4a8a60", e=op(.85)) + glow(1170, 560, 130, "#ffe090", .75)
    b += rect(1040, 616, 74, 14, "#7a3030", 2) + rect(1034, 602, 80, 14, "#35553f", 2)
    b += frame_pic(1330, 140, 150, 190)
    return b


def p10b_walk():
    b = vgrad(0, 0, W, 640, "#f0a868", "#f8d8a0", "#e8e0c0") + circ(1250, 430, 70, "#ffe9a8") + glow(1250, 430, 300, "#ffd070", .8)
    b += path("M0 560 C300 480 600 580 900 520 C1200 470 1400 540 1600 500 L1600 700 L0 700 Z", "#8a9a5a") + village_far(1000, 540)
    b += vgrad(0, 620, W, 280, "#7a8a46", "#4a5a30")
    b += path("M500 900 C620 760 760 700 940 620 L1010 620 C920 710 980 780 1100 900 Z", "#c8a874")
    b += blossom_tree(230, 760, 1.5, 101) + blossom_tree(1430, 730, 1.25, 102) + blossom_tree(520, 640, .6, 103)
    b += ell(800, 852, 230, 22, "#000", e=op(.2))
    b += belikov(690, 850, 1.35, 1, "umbrella", "sad", umbrella=True)
    b += varenka(900, 850, 1.45, -1, "arm", "laugh")
    return b + tufts(104, 780, 895, 50, "#3a4a24")


def village_far(x, y):
    b = ""
    for dx, w in ((-140, 70), (-50, 56), (60, 80), (160, 60)):
        b += rect(dx, -36, w, 40, "#d8c0a0") + path(f"M{dx-12} -34 L{dx+w/2} -78 L{dx+w+12} -34 Z", "#7a5a4a")
    b += rect(10, -110, 36, 80, "#f0e6d0") + ell(28, -116, 24, 26, "#4a7a6a") + line(28, -140, 28, -170, GOLD, 5) + line(18, -158, 38, -158, GOLD, 4)
    return g(b, x, y)


def p11_caricature():
    b = rect(0, 0, W, H, "#5a3420") + "".join(line(0, y, W, y, "#48281a", 5) for y in range(40, 900, 70))
    b += glow(300, 200, 700, "#ffd890", .35)
    # two more copies underneath
    b += rect(330, 100, 960, 700, "#d8ccac", 4, 'transform="rotate(-8 800 450)"') + rect(310, 95, 970, 700, "#e4d8b8", 4, 'transform="rotate(5 800 450)"')
    b += rect(320, 70, 960, 750, "#f4ecd4", 4) + rect(350, 100, 900, 690, "none", 0, 'stroke="#3a2a20" stroke-width="5"')
    # the drawing: Belikov in galoshes, trousers tucked up, under his umbrella, with Varenka on his arm
    d = line(704, 650, 696, 280, INK, 6) + path("M520 310 Q696 130 880 300 Q830 280 790 308 Q745 280 700 306 Q655 280 610 310 Q566 288 520 310 Z", "#4a4a52") + line(700, 215, 700, 188, INK, 6)
    d += limb([(640, 560), (632, 630)], "#e8d8c0", 16) + limb([(680, 560), (692, 630)], "#e8d8c0", 16)
    d += belikov(655, 650, 1.0, 1, "offer", "smile", umbrella=False)
    d += path("M606 556 h34 M660 556 h36", "none", INK, 9)
    d += varenka(860, 650, 1.18, -1, "arm", "laugh")
    d += line(440, 656, 1160, 656, INK, 4) + "".join(path(f"M{a} 664 l-16 18", "none", INK, 3) for a in range(470, 1160, 50))
    b += f'<g style="filter:grayscale(.55) sepia(.35)">{d}</g>'
    # the caption is shared by both editions, so it is a heart and the Greek word only
    b += path("M610 722 C590 700 560 722 576 744 L610 772 L644 744 C660 722 630 700 610 722 Z", "#8a2e28")
    b += txt(850, 756, 70, "ἄνθρωπος", "#3a2a20", 'font-style="italic"')
    b += line(1330, 720, 1480, 420, "#2a1a10", 16) + path("M1330 720 l-12 40 l30 -30 Z", INK) + rect(120, 640, 110, 90, "#1a1a2a", 18) + ell(175, 642, 42, 12, "#3a3a5a")
    return b


def bicycle(x, y, s=1.0, col="#17151c"):
    b = ""
    for cx in (-120, 130):
        b += circ(cx, -80, 80, "none", f'stroke="{col}" stroke-width="11"') + circ(cx, -80, 10, col)
        b += "".join(line(cx, -80, cx + 75 * math.cos(k * math.pi / 6), -80 + 75 * math.sin(k * math.pi / 6), col, 2) for k in range(12))
    b += path("M-120 -80 L-50 -180 L90 -180 L0 -74 L-50 -180 M0 -74 L-120 -80 M90 -180 L130 -80 M90 -180 L84 -216 L116 -222 M-50 -180 L-58 -200", "none", col, 10)
    b += ell(-62, -204, 30, 8, col) + circ(0, -74, 18, col)
    return g(b, x, y, s)


def rider_m(x, y, s=1.0):
    k = bicycle(0, 0)
    k += limb([(-46, -214), (40, -168), (24, -80)], "#27304c", 32) + path("M10 -90 l40 0 l4 18 l-48 0 Z", "#17110d")
    k += g(path("M-60 -272 C-26 -292 30 -292 62 -272 L44 -156 L-42 -156 Z", "none"), 0, 0)
    k += g(kovalenko_torso("laugh"), -44, -36, 1.0, 1, "")
    return g(k, x, y, s)


def kovalenko_torso(mouth):
    sh = "#eee8da"
    b = path("M-30 -276 C4 -292 50 -276 66 -250 L40 -170 L-34 -168 Z", sh) + rect(-36, -182, 80, 18, "#a8332c")
    b += path("M14 -276 l22 4 l-8 90 l-20 -2 Z", "#fbf7ec") + "".join(path(f"M13 {yy} l17 10 M30 {yy} l-17 10", "none", "#a8332c", 3.5) for yy in range(-262, -190, 15))
    b += g(circ(4, -316, 35, TAN) + face(TAN, "#140e0a", mouth) + path("M-10 -296 q18 -10 36 0", "none", "#1a120c", 7)
           + path("M-34 -340 C-30 -376 38 -378 42 -342 L66 -336 L36 -332 Z", "#222c3c") + path("M18 -336 C46 -336 40 -312 30 -306 C34 -322 26 -328 10 -332 Z", "#1a120c"), 24, 4)
    b += limb([(36, -252), (86, -206), (132, -184)], sh, 30, TAN, 19)
    return b


def rider_f(x, y, s=1.0):
    k = bicycle(0, 0)
    k += limb([(-40, -212), (40, -180), (14, -84)], "#8e2f3a", 40) + rect(2, -92, 38, 16, INK)
    k += path("M-84 -214 C-60 -240 0 -226 54 -170 L20 -150 C-30 -170 -70 -170 -104 -160 Z", "#8e2f3a")
    torso = varenka(0, 0, 1.0, 1, "ride", "laugh", skirt=False)
    k += g(torso, -40, -34, 1.0, 1, 'transform-origin="0 0"')
    k += path("M-56 -380 C-110 -376 -130 -350 -168 -358", "none", "#c0453a", 12) + path("M-58 -366 C-100 -350 -120 -330 -150 -330", "none", "#d9b45a", 9)
    return g(k, x, y, s)


def p12_bicycles():
    b = street(("#8ac0e4", "#f4ecc8"), "#b49c70") + glow(180, 120, 220, "#fff0a0", .9) + circ(180, 120, 52, "#ffe27a")
    b += blossom_tree(380, 695, .85, 121) + blossom_tree(1500, 695, .85, 122)
    b += rider_f(500, 830, 1.05) + rider_m(980, 850, 1.15)
    b += "".join(line(x, y, x + 100, y, "#fbf6e8", 8, op(.8)) for x, y in ((150, 640), (110, 700), (170, 760), (660, 690), (640, 750)))
    b += belikov(1400, 860, 1.4, -1, "up", "shout", umbrella=False)
    b += line(1300, 640, 1262, 868, "#0f0e16", 8) + path("M1292 690 l16 4 l-26 140 l-14 22 l-2 -26 Z", "#22202c")
    b += burkin(1540, 850, 1.05, -1, "down", "smile")
    return b


def kov_room(bike=True):
    b = room("#9a8a5a", "#8e7e50", "#6a4628") + window(640, 120, 260, 320, "#cfe8f0", "#a8332c")
    b += path("M140 130 h260 v34 h-260 Z", "#efe9da") + "".join(path(f"M{a} 136 l18 22 M{a+18} 136 l-18 22", "none", "#a8332c" if (a // 30) % 2 else INK, 4) for a in range(150, 390, 30))
    b += rect(160, 200, 220, 16, "#5a3a24") + "".join(rect(170 + k * 34, 130 + 70 - h, 26, h, c, 2) for k, (h, c) in enumerate(((50, "#7a3030"), (42, "#35553f"), (54, "#2f3a55"), (46, "#8a6a2a"), (50, "#5a3e6a"))))
    if bike:
        b += bicycle(1330, 700, 1.15)
    return b


def p13_visit():
    b = kov_room()
    b += rect(150, 480, 90, 290, "#4a2c1c", 12) + rect(170, 720, 330, 50, "#6a3a34", 14)
    b += kovalenko(340, 830, 1.4, 1, "down", "sad", cap=False)
    b += table(610, 660, 330, "#5a3420", 200, "#e8e0cc") + path("M720 640 q50 -90 100 0 q6 30 -50 30 q-56 0 -50 -30 Z", "#c89a40") + path("M820 610 q40 -6 46 -34", "none", "#c89a40", 12)
    b += belikov(1070, 830, 1.35, -1, "offer", "sad")
    return b


def p13b_quarrel():
    b = kov_room()
    b += kovalenko(480, 850, 1.55, 1, "point", "shout", flush=True, cap=False)
    # the chair he has pushed back
    b += rot(rect(120, 600, 40, 220, "#4a2c1c", 8) + rect(120, 700, 170, 30, "#4a2c1c", 8) + rect(256, 720, 28, 120, "#4a2c1c"), -14, 200, 840)
    b += belikov(980, 840, 1.38, -1, "up", "shout", umbrella=False, pale="#eee8e0")
    b += line(1120, 560, 1160, 850, "#0f0e16", 9) + path("M1118 610 l18 -4 l24 180 l-12 30 l-12 -28 Z", "#22202c")
    b += "".join(path(f"M{x} {y} l{dx} {dy}", "none", "#8a1c18", 10) for x, y, dx, dy in ((560, 250, -30, -44), (620, 230, -4, -52), (690, 250, 28, -42)))
    return b


def p14_stairs():
    b = rect(0, 0, W, H, "#b8a884") + "".join(rect(a, 0, 24, H, "#ac9c78", 0, op(.6)) for a in range(30, W, 120))
    b += rect(1180, 60, 300, 210, "#4a2e1c") + rect(1200, 80, 260, 190, "#2a1a10")
    # the steep staircase, from top right down to bottom left
    n = 12
    pts = "M1600 270 "
    for k in range(n):
        x, y = 1180 - k * 70, 270 + k * 46
        pts += f"L{x} {y} L{x} {y+46} "
    b += path(pts + "L340 900 L1600 900 Z", "#7a4c28")
    for k in range(n):
        x, y = 1180 - k * 70, 270 + k * 46
        b += rect(x - 6, y - 4, 82, 12, "#a87448")
    b += kovalenko(1330, 272, .74, -1, "grab", "shout", flush=True, cap=False)
    b += line(1160, 150, 340, 690, "#4a2810", 20) + "".join(line(1180 - k * 70, 270 + k * 46, 1180 - k * 70, 138 + k * 46, "#4a2810", 10) for k in range(0, 12, 1))
    # Belikov head over heels
    b += rot(belikov(760, 640, 1.15, -1, "up", "shout", hat=False, umbrella=False), -112, 760, 440)
    gal = lambda x, y, a: rot(path(f"M{x} {y} C{x-6} {y+40} {x+10} {y+46} {x+40} {y+44} L{x+100} {y+44} C{x+114} {y+10} {x+60} {y-2} {x+30} {y-6} Z", "#08070c"), a, x + 50, y + 20)
    b += gal(930, 120, 38) + gal(520, 290, -50)
    b += rot(ell(1000, 250, 50, 10, "#1a1820") + path("M970 248 q4 -42 32 -42 q28 0 30 42 Z", "#23212b"), -26, 1000, 240)
    b += rot(line(580, 120, 640, 330, "#0f0e16", 9) + path("M576 160 l20 -6 l40 130 l-6 34 l-18 -28 Z", "#22202c"), 18, 610, 220)
    b += "".join(path(f"M{x} {y} q30 -10 40 -40", "none", "#4a3424", 7) for x, y in ((880, 530), (940, 570), (1000, 500)))
    # at the bottom: Varenka laughing and two ladies
    b += lady(110, 880, 1.15, 1, "#4a5a6a", "#4a3020", "gasp", "shout", "#2a2a38") + varenka(300, 890, 1.35, 1, "hips", "laugh") + lady(480, 895, .98, 1, "#6a3e50", "#8a6a30", "whisper", "smile", "#c8a050")
    return b


def umbrella_open(x, y, r, col="#17151e"):
    return line(x, y, x, y + r * 1.5, "#0a0810", 6) + path(f"M{x-r} {y} C{x-r*.8:.0f} {y-r*.9:.0f} {x+r*.8:.0f} {y-r*.9:.0f} {x+r} {y} q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 Z", col) + line(x, y - r * .68, x, y - r * .86, col, 6)


def p15_funeral():
    b = vgrad(0, 0, W, 600, "#4a525e", "#7a828a", "#9aa0a0") + path("M0 520 C400 470 900 560 1600 490 L1600 640 L0 640 Z", "#5a665a") + village_far(1300, 520)
    b += vgrad(0, 590, W, 310, "#565c48", "#2e3228")
    for x, y, s in ((110, 640, .8), (260, 620, .6), (1480, 660, .9), (1360, 615, .55)):
        b += g(line(0, 0, 0, -140, "#2a2420", 14) + line(-40, -104, 40, -104, "#2a2420", 12) + line(-24, -56, 24, -40, "#2a2420", 9), x, y, s)
    for k, x in enumerate((230, 420, 610, 990, 1180, 1370)):
        s = .92 + (k % 2) * .06
        b += (man(x, 760, s, 1 if x < 800 else -1, "#23262e", "#2a1a10", "#2a1a10" if k % 2 else None, "calm", "clasp") if k != 1 else varenka(x, 760, s, 1, "down", "sad"))
        b += umbrella_open(x + (24 if x < 800 else -24), 760 - 400 * s, 118 * s, ("#17151e", "#22242c", "#2a2028")[k % 3])
    b += burkin(800, 740, .95, 1, "down", "calm") + umbrella_open(815, 360, 116)
    # the grave and the coffin on its cloths
    b += path("M520 800 L1100 800 L1180 880 L440 880 Z", "#15120e") + path("M400 890 C430 830 470 820 520 828 L450 890 Z", "#6a5232") + path("M1220 890 C1190 820 1130 800 1100 806 L1170 890 Z", "#6a5232")
    b += path("M560 770 L650 726 L1010 726 L1070 770 L1000 830 L630 830 Z", "#2a1c18") + path("M560 770 L1070 770", "none", "#6a4a30", 8) + path("M790 740 v60 M766 756 h48", "none", GOLD, 8)
    b += line(520, 760, 640, 830, "#cfc8b4", 10) + line(1120, 760, 990, 830, "#cfc8b4", 10)
    r = R(151)
    b += "".join(line(x := r.uniform(-40, 1620), y := r.uniform(-20, 880), x - 12, y + 40, "#dce6f0", 2.4, op(f"{r.uniform(.18, .5):.2f}")) for _ in range(380))
    return b


def p16_village():
    b = night(161, 1180, 170)
    b += path("M0 520 L560 520 L560 640 L0 640 Z", "#1c2a48") + path("M0 540 C200 525 400 545 700 530", "none", "#4a5a86", 6, op(.6))
    b += vgrad(0, 540, W, 360, "#2c3c60", "#101828")
    b += "".join(line(520 - k * 90, 545, -300 - k * 210 + 500, 900, "#46598a", 6, op(.4)) for k in range(0, 6))
    b += path("M760 545 L820 545 L1250 900 L420 900 Z", "#5a6890", e=op(.75))
    for k, (x, y, s) in enumerate(((725, 556, .22), (680, 572, .33), (610, 600, .5), (500, 650, .78), (300, 740, 1.2))):
        b += hut(x, y, s, "#a8b4d4")
    for x, y, s in ((870, 556, .24), (930, 575, .36), (1040, 610, .55), (1200, 668, .85), (1440, 765, 1.3)):
        b += hut(x, y, s, "#8c9abe")
    b += haystack(120, 640, .7) + haystack(1090, 580, .35) + haystack(1530, 640, .75)
    b += willow(800, 548, .3, seed=162) + willow(1320, 690, .9, seed=163) + willow(90, 880, 1.6, "#0e182a", 164) + willow(1560, 890, 1.35, "#0e182a", 165)
    b += burkin(500, 872, .8, 1, "down") + dog(610, 874, .65, 1, "#0e0c12") + dog(390, 878, .6, -1, "#0e0c12")
    return b


def p17_pipe():
    b = night(171, 1250, 170) + hut(1230, 720, .9) + hut(1470, 735, .7) + willow(1050, 730, 1.0) + haystack(1590, 760, .9) + vgrad(0, 735, W, 165, "#283648", "#0c101a")
    b += barn(-330, 90, 420) + rect(0, 800, 820, 100, "#161620")
    b += hay(100, 690, 400, 130, 172, 150) + burkin_lying(150, 760, .95) + rect(116, 306, 368, 500, "#0a0818", 0, op(.55)) + txt(300, 560, 60, "z z z", "#8a90b8", op(.7))
    b += glow(850, 450, 150, "#ffa040", .35)
    b += ivan(720, 880, 1.65, 1) + dog(1000, 878, 1.15, -1)
    return b + tufts(173, 840, 895, 40, "#0a0e16")


PICTURES = {"01_barn": p01_barn, "02_mavra": p02_mavra, "03_galoshes": p03_galoshes, "04_anthropos": p04_anthropos, "05_council": p05_council,
            "05b_home": p05b_home, "06_bed": p06_bed, "07_nameday": p07_nameday, "08_theatre": p08_theatre, "09_street": p09_street,
            "10_portrait": p10_portrait, "10b_walk": p10b_walk, "11_caricature": p11_caricature, "12_bicycles": p12_bicycles, "13_visit": p13_visit,
            "13b_quarrel": p13b_quarrel, "14_stairs": p14_stairs, "15_funeral": p15_funeral, "16_village": p16_village, "17_pipe": p17_pipe}


def cover(title_lines, size, author, sub):
    """3000x3000: Belikov under his umbrella in broad sunshine, framed like an open case."""
    b = vgrad(0, 0, 3000, 3000, "#1c2a48", "#3a4a68", "#c8a870", "#8a6a48")
    b += glow(2420, 1540, 800, "#ffe090", .85) + circ(2420, 1540, 170, "#ffe6a0")
    b += g(house(-40, 640, 420, 300, "#c8a460", "#3e5a46") + house(430, 640, 380, 250, "#a8b0a4", "#7a4034") + house(870, 640, 330, 330, "#c4aa84", "#3e5a46", 3, True) + house(1260, 640, 420, 260, "#9a8488", "#4a4a56"), 0, 1000, 1.88)
    b += vgrad(0, 2200, 3000, 800, "#8a7456", "#3a2c24")
    b += ell(1500, 2830, 520, 70, "#000", e=op(.35))
    b += belikov(1480, 2820, 3.75, 1, "umbrella", "sad", umbrella=False)
    b += line(1722, 2180, 1790, 2790, "#0f0e16", 22) + path("M1700 2260 L1740 2250 L1820 2680 L1780 2760 L1748 2690 Z", "#22202c") + circ(1724, 2194, 48, PALE)
    # keep the title area calm
    b += vgrad(0, 0, 3000, 1180, "#141c34", "#1c2a48")
    b += ('<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2a48"/><stop offset="1" stop-color="#1c2a48" stop-opacity="0"/></linearGradient></defs>'
          + rect(0, 1178, 3000, 420, "url(#fade)"))
    b += rect(110, 110, 2780, 2780, "none", 24, f'stroke="{GOLD}" stroke-width="10"') + rect(150, 150, 2700, 2700, "none", 16, f'stroke="{GOLD}" stroke-width="3"')
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="340" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for k, line_ in enumerate(title_lines):
        t += f'<text x="1500" y="{640 + k * (size + 20)}" font-size="{size}" font-weight="700" fill="{CREAM}">{line_}</text>'
    t += rect(1270, 1050, 460, 7, GOLD) + rect(1370, 1082, 260, 3, GOLD) + f'<text x="1500" y="1210" font-size="80" letter-spacing="16" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["The Man", "in a Case"], 280, "ANTON CHEKHOV", "A STORY · 1898")),
                  ("cover_ru", (["Человек", "в футляре"], 280, "АНТОН ЧЕХОВ", "РАССКАЗ · 1898"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
