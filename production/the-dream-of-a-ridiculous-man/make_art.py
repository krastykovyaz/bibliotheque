#!/usr/bin/env python3
"""The illustrations of The Dream of a Ridiculous Man: art/*.svg (1600x900) and the two covers (3000x3000).
Three worlds: wet Petersburg by gaslight (blue-grey and yellow), the happy earth (emerald, coral and gold), the fallen earth (rust and smoke).
The man is always a thin figure in a dark coat. Nothing graphic: no weapon and no body is drawn anywhere. Run in this folder."""
import math, os
from art_lib import *
from art_lib import _id, _ids

SKIN, SKIN2, MAN, HAIR = "#e2c2a4", "#caa488", "#262430", "#3a2a22"
STAR, LAMPC, EMER = "#f4f1dc", "#ffcf74", "#4fd0a0"


# ---------------------------------------------------------------- figures (feet at 0,0, about 380 high, facing right)
def head(x, y, r=33, hair=HAIR, skin=SKIN, mood="calm", beard=None):
    b = circ(x, y, r, skin)
    b += path(f"M{x-r*1.05} {y+4} Q{x-r*1.15} {y-r*1.25} {x+r*.1} {y-r*1.15} Q{x+r*1.15} {y-r*1.05} {x+r*.98} {y-r*.25} Q{x+r*.45} {y-r*.8} {x-r*.25} {y-r*.55} Q{x-r*.7} {y-r*.3} {x-r*.62} {y+r*.45} Z", hair)
    if mood == "laugh":
        b += path(f"M{x+r*.12} {y-r*.12} q{r*.14} {-r*.18} {r*.28} 0", "none", INK, 3) + path(f"M{x+r*.1} {y+r*.3} Q{x+r*.45} {y+r*.9} {x+r*.74} {y+r*.2} Z", "#5a2430")
    elif mood == "shut":
        b += path(f"M{x+r*.2} {y-r*.05} q{r*.16} {r*.14} {r*.32} 0", "none", INK, 3)
    else:
        b += circ(x + r * .42, y - r * .08, r * .09, INK)
        if mood == "sad":
            b += path(f"M{x+r*.25} {y+r*.55} q{r*.2} {-r*.16} {r*.42} 0", "none", "#6a3a34", 3)
        elif mood == "happy":
            b += path(f"M{x+r*.2} {y+r*.35} q{r*.24} {r*.24} {r*.5} {-r*.04}", "none", "#8a4a3a", 3)
    if beard:
        b += path(f"M{x-r*.3} {y+r*.35} Q{x+r*.3} {y+r*1.9} {x+r*.9} {y+r*.25} Q{x+r*.4} {y+r*.65} {x-r*.3} {y+r*.35} Z", beard)
    return b


def arm(a, e, h, col, w=26, skin=SKIN):
    return path(f"M{a[0]} {a[1]} Q{e[0]} {e[1]} {h[0]} {h[1]}", "none", col, w) + circ(h[0], h[1], w * .5, skin)


def person(x, y, s=1.0, flip=1, coat=MAN, legs="#17151d", hair=HAIR, mood="calm", arms="down", hat=None, beard=None, robe=False, skin=SKIN, e=""):
    """arms: down, point, up, open, reach, chest, hold"""
    sh_l, sh_r = (-34, -282), (34, -282)
    A = {"down": [((-70, -220), (-58, -160)), ((70, -220), (58, -160))],
         "point": [((-66, -220), (-54, -162)), ((80, -262), (140, -292))],
         "up": [((-104, -300), (-96, -392)), ((104, -300), (96, -392))],
         "open": [((-104, -250), (-142, -214)), ((104, -250), (142, -214))],
         "wide": [((-90, -290), (-168, -294)), ((90, -290), (168, -294))],
         "reach": [((10, -226), (84, -222)), ((86, -246), (134, -256))],
         "chest": [((-78, -224), (-4, -232)), ((78, -224), (10, -250))],
         "hold": [((-60, -220), (-52, -160)), ((72, -218), (96, -196))]}[arms]
    b = arm(sh_l, A[0][0], A[0][1], coat, 24, skin)
    if robe:
        b += ell(-18, -3, 20, 8, skin) + ell(24, -3, 20, 8, skin)
        b += path("M-44 -288 Q0 -312 44 -288 L40 -196 L74 -12 Q0 8 -74 -12 L-40 -196 Z", coat) + path("M-40 -196 Q0 -184 40 -196", "none", "#fff6da", 9, op(.8))
        b += path("M-14 -170 L-32 -14 M16 -170 L30 -14", "none", "#ffffff", 4, op(.35))
    else:
        b += path("M-26 -130 L-30 -8 M22 -130 L30 -8", "none", legs, 28) + ell(-22, -5, 27, 10, INK) + ell(40, -5, 27, 10, INK)
        b += path("M-46 -290 Q0 -312 46 -290 L50 -190 L66 -86 Q0 -72 -66 -86 L-48 -190 Z", coat)
        b += path("M2 -298 L4 -90", "none", "#ffffff", 3, op(.14)) + poly([(-16, -298), (2, -262), (20, -298)], "#c9c2b4")
    b += rect(-11, -312, 24, 22, skin)
    b += head(2, -340, 33, hair, skin, mood, beard)
    if hat:
        b += ell(2, -366, 52, 9, hat) + path("M-30 -366 Q-32 -420 2 -420 Q36 -420 34 -366 Z", hat)
    b += arm(sh_r, A[1][0], A[1][1], coat, 24, skin)
    return g(b, x, y, s, flip, e)


def man(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", MAN)
    return person(x, y, s, flip, **k)


def folk(x, y, s, col, flip=1, hair="#6a3d22", arms="down", mood="happy", **k):
    """One of the people of the happy earth: a light robe, a flower in the hair."""
    b = person(x, y, s, flip, coat=col, hair=hair, arms=arms, mood=mood, robe=True, skin=SKIN2, **k)
    fx, fy = x - 18 * s * flip, y - 372 * s
    return b + "".join(circ(fx + dx * s, fy + dy * s, 7 * s, "#fff0c0") for dx, dy in ((-8, 0), (8, 0), (0, -8), (0, 8))) + circ(fx, fy, 5 * s, "#e8782f")


def girl(x, y, s=1.0, flip=1, reach=True, dress="#7a6670", kerchief="#a2584e", mood="sad", glowing=False):
    b = path("M-22 -78 L-26 -6 M18 -78 L22 -6", "none", SKIN2, 17) + ell(-20, -5, 24, 10, "#2a1c18") + ell(30, -5, 24, 10, "#2a1c18") + line(14, -5, 34, -8, "#8a7468", 3)
    b += path("M-30 -188 Q0 -202 30 -188 L52 -62 Q0 -48 -52 -62 Z", dress)
    b += arm((-24, -178), (-50, -140), (-30, -112), dress, 17) if reach else arm((-24, -178), (-48, -138), (-42, -100), dress, 17)
    b += head(2, -232, 30, "#5a3a20", SKIN, mood)
    b += path("M-34 -228 Q-40 -278 4 -272 Q42 -270 34 -240 Q8 -262 -12 -246 Q-24 -232 -18 -204 L-40 -184 Q-26 -206 -34 -228 Z", kerchief)
    b += arm((24, -178), (60, -168), (86, -204), dress, 17) if reach else arm((24, -178), (48, -138), (42, -100), dress, 17)
    return (glow(x, y - 130 * s, 230 * s, "#fff0d0", .35) if glowing else "") + g(b, x, y, s, flip)


# ---------------------------------------------------------------- the town
def rain(seed, n=200, o=.35):
    r = R(seed)
    return "".join(line(x := r.uniform(-60, W), y := r.uniform(0, H), x + 9, y + r.uniform(26, 44), "#c8d6ee", 2, op(f"{r.uniform(.1, o):.2f}")) for _ in range(n))


def houses(y, seed, col="#141622", n=8, h0=300, h1=500, lit=.16, x0=-30, w=215):
    r = R(seed)
    b = ""
    for i in range(n):
        x, hh = x0 + i * w, r.uniform(h0, h1)
        b += rect(x, y - hh, w - 6, hh + 2, col) + rect(x - 4, y - hh - 10, w + 2, 14, col) + rect(x + r.uniform(30, 150), y - hh - 42, 22, 36, col)
        for fy in range(int(y - hh + 36), int(y - 80), 76):
            for fx in range(int(x + 26), int(x + w - 50), 58):
                b += rect(fx, fy, 28, 44, "#ffc46a" if r.random() < lit else "#252a3c")
    return b


def street(y=700, seed=3):
    r = R(seed)
    b = vgrad(0, y, W, H - y, "#262a3a", "#101119")
    b += "".join(ell(r.uniform(0, W), r.uniform(y + 14, H), r.uniform(18, 44), r.uniform(5, 10), "#3a4054", op(.6)) for _ in range(150))
    return b + "".join(rect(r.uniform(0, W), r.uniform(y + 20, H - 20), r.uniform(60, 200), 4, "#8e9cc0", 2, op(.25)) for _ in range(30))


def lamp(x, y, s=1.0, lit=True):
    b = glow(0, -430, 330, LAMPC, .6) if lit else ""
    b += rect(-8, -400, 16, 400, "#0d0e16") + rect(-20, -14, 40, 14, "#0d0e16") + poly([(-30, -462), (30, -462), (20, -400), (-20, -400)], "#fff0b8" if lit else "#3a3e50")
    b += poly([(-40, -462), (0, -496), (40, -462)], "#0d0e16") + line(-24, -400, 24, -400, "#0d0e16", 8)
    if lit:
        b += path("M0 -450 Q12 -432 0 -418 Q-12 -432 0 -450 Z", "#ff9a2c") + rect(-6, 14, 12, 150, LAMPC, 6, op(.22))
    return g(b, x, y, s)


def star(x, y, r=7, halo=90):
    return glow(x, y, halo, STAR, .75) + path(f"M{x} {y-r*3.4} Q{x+r*.35} {y-r*.35} {x+r*3.4} {y} Q{x+r*.35} {y+r*.35} {x} {y+r*3.4} Q{x-r*.35} {y+r*.35} {x-r*3.4} {y} Q{x-r*.35} {y-r*.35} {x} {y-r*3.4} Z", STAR) + circ(x, y, r, "#ffffff")


def cloud(x, y, s, col, o=1.0):
    b = "".join(ell(dx, dy, rx, ry, col) for dx, dy, rx, ry in ((0, 0, 190, 46), (-130, 14, 120, 34), (120, 10, 140, 38), (30, -28, 100, 40), (-60, -20, 90, 34)))
    return g(b, x, y, s, e=op(o))


# ---------------------------------------------------------------- the room
def candle(x, y, s=1.0, lit=True, h=90):
    b = glow(0, -h - 40, 340, LAMPC, .6) if lit else ""
    b += ell(0, 2, 44, 11, "#8a6a30") + rect(-8, -14, 16, 14, "#8a6a30") + rect(-12, -h - 10, 24, h, "#e8dfc6", 4) + line(0, -h - 10, 0, -h - 22, INK, 3)
    if lit:
        b += path(f"M0 {-h-66} Q20 {-h-36} 0 {-h-20} Q-20 {-h-36} 0 {-h-66} Z", "#ffd36a") + ell(0, -h - 31, 5, 10, "#fff6d0")
    return g(b, x, y, s)


def table(x, y, w=380, h=190, col="#4a2e20"):
    return rect(x - w / 2, y - h, w, 24, col, 5) + rect(x - w / 2 + 6, y - h + 24, w - 12, 36, "#38221a") + rect(x - w / 2 + 18, y - h + 40, 22, h - 40, col) + rect(x + w / 2 - 40, y - h + 40, 22, h - 40, col) + circ(x, y - h + 42, 7, GOLD)


def books(x, y, s=1.0):
    return g("".join(rect(dx, dy, w, 26, c, 3) + rect(dx + 8, dy + 5, w - 10, 16, "#d9ceb0") + rect(dx, dy, 10, 26, c) for dx, dy, w, c in ((0, -26, 130, "#5a2a30"), (10, -52, 115, "#2f4a44"), (-4, -78, 120, "#3a3454"))), x, y, s)


def armchair(x, y, s=1.0, col="#5a3434"):
    b = path("M-118 -330 Q-120 -392 -50 -392 Q30 -396 36 -330 L40 -120 L-118 -120 Z", col) + rect(-122, -140, 250, 70, col, 24) + rect(70, -200, 62, 130, col, 26) + rect(-130, -205, 54, 135, col, 24)
    b += line(-100, -70, -108, 0, "#2a1810", 18) + line(104, -70, 114, 0, "#2a1810", 18) + path("M-96 -350 Q-40 -372 16 -348", "none", "#ffffff", 6, op(.14))
    return g(b, x, y, s)


def seated(x, y, s=1.0, mood="calm", lean=0, hand=(130, -188)):
    """The man sitting in an armchair; x,y is the floor under the chair, facing right."""
    b = path("M-20 -140 L100 -134", "none", "#17151d", 44) + path("M100 -134 L116 -14", "none", "#17151d", 36) + ell(140, -8, 36, 12, INK)
    b += path("M-86 -120 Q-98 -280 -44 -300 Q18 -290 22 -120 Z", MAN) + poly([(-48, -300), (-26, -264), (-10, -298)], "#c9c2b4")
    hx, hy = -26 + lean, -342 + abs(lean) * .4
    b += head(hx, hy, 34, HAIR, SKIN, mood) + arm((-30, -262), (6, -170), hand, MAN, 26)
    return g(b, x, y, s)


def window(x, y, w, h, sky0, sky1, frame="#2a1e1c"):
    """A semicircular garret window; x,y = middle of the sill."""
    i = _id()
    d = f"M{x-w/2} {y} L{x-w/2} {y-h+w/2} A{w/2} {w/2} 0 0 1 {x+w/2} {y-h+w/2} L{x+w/2} {y} Z"
    b = f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky0}"/><stop offset="1" stop-color="{sky1}"/></linearGradient></defs>'
    b += path(d, f"url(#{i})") + path(d, "none", frame, 18) + line(x, y, x, y - h, frame, 9) + line(x - w / 2, y - h + w / 2, x + w / 2, y - h + w / 2, frame, 9)
    return b + rect(x - w / 2 - 24, y, w + 48, 20, frame, 4)


def room(wall0="#2c2430", wall1="#4a3430", floor=720):
    b = vgrad(0, 0, W, floor, wall0, wall1) + vgrad(0, floor, W, H - floor, "#3a261c", "#170f0c")
    b += "".join(line(i, floor, i - (800 - i) * .35, H, "#1d120d", 3) for i in range(0, W + 1, 130))
    return b + rect(0, floor - 8, W, 12, "#221713")


# ---------------------------------------------------------------- the happy earth
def sea(y, c0="#3fbf9c", c1="#0f5a66", seed=4, h=H):
    r = R(seed)
    b = vgrad(0, y, W, h - y, c0, c1)
    return b + "".join(path(f"M{(x:=r.uniform(0,W)):.0f} {(yy:=r.uniform(y+12,h)):.0f} q22 -10 44 0 q22 10 44 0", "none", "#d9fff0", 3, op(f"{r.uniform(.2,.6):.2f}")) for _ in range(90))


def blossom(x, y, h, seed, crown="#2f8a5a", bloom="#ffd0c4", trunk="#5a3a2a", fruit=None):
    r = R(seed)
    b = path(f"M{x-h*.05:.0f} {y} Q{x-h*.02:.0f} {y-h*.4:.0f} {x:.0f} {y-h*.62:.0f} Q{x+h*.02:.0f} {y-h*.4:.0f} {x+h*.06:.0f} {y} Z", trunk)
    b += path(f"M{x} {y-h*.42} Q{x-h*.14} {y-h*.55} {x-h*.2} {y-h*.7} M{x} {y-h*.48} Q{x+h*.14} {y-h*.58} {x+h*.2} {y-h*.74}", "none", trunk, h * .028)
    cl = [(0, -.8, .24), (-.22, -.7, .17), (.22, -.72, .18), (-.1, -.94, .16), (.12, -.92, .15)]
    b += "".join(circ(x + dx * h, y + dy * h, rr * h, crown) for dx, dy, rr in cl)
    for _ in range(90):
        dx, dy, rr = r.choice(cl)
        a, d = r.uniform(0, 6.28), math.sqrt(r.random()) * rr * h * .95
        px, py = x + dx * h + math.cos(a) * d, y + dy * h + math.sin(a) * d
        b += circ(px, py, r.uniform(.008, .018) * h, fruit if fruit and r.random() < .25 else bloom, op(.95))
    return b


def meadow(y, col, seed, flowers=True, amp=24):
    r = R(seed)
    b = hill(y, col, seed, amp)
    if flowers:
        b += "".join(circ(r.uniform(0, W), r.uniform(y + 40, H), r.uniform(3, 8), r.choice(("#fff0c0", "#ff9a8a", "#ffd24a", "#e8b0ff"))) for _ in range(170))
    return b


def bird(x, y, s=1.0, col="#fdf6e0", flip=1):
    return g(path("M0 0 Q-18 -30 -52 -30 Q-24 -12 -22 4 Q-4 14 18 4 L34 0 L18 -6 Q22 -34 48 -50 Q8 -44 0 0 Z", col) + circ(20, -2, 2.5, INK), x, y, s, flip)


def deer(x, y, s=1.0, flip=1, col="#a8683a"):
    b = "".join(line(a, -80, a + d, 0, col, 12) for a, d in ((-60, -8), (-38, 6), (40, -4), (62, 8)))
    b += ell(0, -102, 86, 44, col) + path("M50 -120 L92 -196", "none", col, 30) + ell(104, -204, 34, 21, col) + circ(112, -210, 4, INK) + path("M86 -216 L70 -240 L98 -222 Z", col)
    b += path("M96 -222 Q88 -270 60 -290 M92 -252 L108 -284 M76 -276 L74 -300", "none", "#6a4428", 6) + ell(-84, -108, 14, 10, "#f0e0c8")
    return g(b, x, y, s, flip)


def lion(x, y, s=1.0, flip=1):
    b = ell(-20, -44, 110, 46, "#d9a04a") + rect(20, -26, 110, 24, "#d9a04a", 12) + path("M-122 -40 Q-170 -30 -158 -80", "none", "#d9a04a", 14) + circ(-158, -84, 14, "#8a5424")
    b += circ(76, -90, 58, "#9a5c28") + circ(82, -86, 38, "#e8b25a") + path("M66 -92 q8 8 16 0 M94 -92 q8 8 16 0", "none", INK, 4) + poly([(84, -76), (96, -76), (90, -68)], INK)
    return g(b, x, y, s, flip)


def lamb(x, y, s=1.0, flip=1):
    b = "".join(circ(dx, dy, 24, "#f4eedc") for dx, dy in ((-30, -44), (0, -56), (28, -44), (-4, -36), (-26, -34), (22, -34))) + line(-24, -26, -24, 0, "#4a3a30", 8) + line(20, -26, 22, 0, "#4a3a30", 8)
    return g(b + circ(52, -70, 18, "#e8d8c0") + circ(58, -74, 3, INK) + ell(40, -82, 12, 6, "#e8d8c0"), x, y, s, flip)


def sun(x, y, r, halo=4.2, core="#fff6d0"):
    out = glow(x, y, r * halo, "#ffd060", .85)
    out += "".join(line(x + math.cos(a) * r * 1.25, y + math.sin(a) * r * 1.25, x + math.cos(a) * r * (1.7 if k % 2 else 2.2), y + math.sin(a) * r * (1.7 if k % 2 else 2.2), "#ffe29a", 6, op(.55))
                   for k, a in ((k, k * math.pi / 12) for k in range(24)))
    return out + circ(x, y, r, core)


def planet(x, y, r, seed=5, sea_="#1f8f86", land="#6fd08a"):
    i, c = _id(), _id()
    rr = R(seed)
    b = glow(x, y, r * 1.9, EMER, .6)
    b += f'<defs><radialGradient id="{i}" cx=".34" cy=".32" r=".8"><stop offset="0" stop-color="#7fe8c8"/><stop offset=".55" stop-color="{sea_}"/><stop offset="1" stop-color="#082838"/></radialGradient><clipPath id="{c}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath></defs>'
    b += circ(x, y, r, f"url(#{i})")
    inner = ""
    for _ in range(9):
        px, py, k = x + rr.uniform(-.75, .75) * r, y + rr.uniform(-.75, .75) * r, rr.uniform(.12, .3) * r
        pts = [(px + math.cos(a) * k * rr.uniform(.5, 1.4), py + math.sin(a) * k * rr.uniform(.35, 1)) for a in (j * 6.283 / 11 for j in range(11))]
        inner += poly(pts, land, op(.8))
    inner += "".join(path(f"M{x-r} {y+d*r} Q{x} {y+d*r-.18*r} {x+r} {y+d*r+.05*r}", "none", "#ffffff", r * .045, op(.22)) for d in (-.45, .05, .5))
    return b + f'<g clip-path="url(#{c})">{inner}</g>'


def being(x, y, s=1.0, rot=0):
    """The dark being: a tall shadow with something like a human face, and long trailing drapery."""
    b = path("M-30 -200 C-130 -150 -200 -40 -470 60 C-330 40 -300 80 -420 170 C-240 120 -220 150 -300 230 C-120 190 40 90 56 -60 C70 -150 30 -210 -30 -200 Z", "#05060e")
    b += path("M-30 -196 C-110 -120 -210 -20 -400 56", "none", "#5a6aa8", 5, op(.5)) + path("M-20 -266 Q40 -290 62 -230 Q72 -180 30 -160 Q-30 -170 -20 -266 Z", "#05060e")
    b += ell(30, -218, 24, 32, "#39406a") + path("M24 -224 l14 0 M30 -202 q8 3 14 0", "none", "#aab8e8", 3, op(.8))
    return g(b, x, y, s, rot=rot)


def flyer(x, y, s=1.0, rot=62):
    """The man carried through space."""
    return g(man(0, 190, 1.0, 1, arms="open", mood="calm"), x, y, s, rot=rot)


def column(x, y, h, col="#e8dcc4"):
    return rect(x - 26, y - h, 52, h, col) + rect(x - 38, y - h - 22, 76, 24, col) + rect(x - 36, y - 18, 72, 20, col) + "".join(line(x + d, y - h + 8, x + d, y - 22, "#b8a888", 4) for d in (-12, 4, 18))


def banner(x, y, s, col, mark, flip=1):
    b = rect(-6, -430, 12, 430, "#3a261a") + path("M6 -424 Q80 -450 150 -418 Q190 -404 214 -416 L206 -280 Q160 -262 120 -290 Q60 -312 6 -280 Z", col)
    if mark == "o":
        b += circ(100, -358, 34, "none", 'stroke="#f0dca0" stroke-width="12"')
    elif mark == "t":
        b += poly([(100, -398), (138, -326), (62, -326)], "#f0dca0")
    else:
        b += rect(68, -388, 64, 62, "#f0dca0")
    return g(b + circ(0, -438, 12, GOLD), x, y, s, flip)


def mask(x, y, s=1.0, rot=0, col="#e8b64a"):
    b = path("M-50 -50 Q0 -78 50 -50 Q62 20 0 74 Q-62 20 -50 -50 Z", col) + ell(-20, -12, 13, 8, INK) + ell(22, -12, 13, 8, INK) + path("M-22 28 Q0 48 24 28", "none", INK, 5)
    return g(b, x, y, s, rot=rot)


def crowd(seed, y, n, x0, x1, cols, s=.9, mood="calm", arms=("down",), face=0, hats=True):
    r = R(seed)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n + r.uniform(-28, 28)
        out += person(x, y + r.uniform(-14, 20), s * r.uniform(.9, 1.05), face or (1 if x < W / 2 else -1), coat=r.choice(cols), mood=mood, arms=r.choice(arms),
                      hat=r.choice((None, "#1c1a22", None)) if hats else None, hair=r.choice(("#3a2a22", "#7a4a2a", "#1c1410", "#9a8a78")))
    return out


# ---------------------------------------------------------------- the pictures
def p01():
    b = room("#3a2c38", "#7a523c") + window(260, 420, 220, 300, "#1a2442", "#3a4a6c") + glow(800, 230, 620, LAMPC, .35)
    b += person(330, 800, 1.15, 1, coat="#5a3c30", mood="laugh", arms="point", beard="#6a4a30") + person(560, 770, 1.0, 1, coat="#34504a", mood="laugh", arms="chest", hair="#1c1410")
    b += person(1110, 775, 1.02, -1, coat="#6a3040", mood="laugh", arms="point", hair="#9a8a78") + person(1330, 805, 1.16, -1, coat="#3a3e5c", mood="laugh", arms="open", hair="#7a4a2a")
    return b + ell(830, 822, 120, 20, INK, op(.45)) + man(830, 820, 1.2, 1, mood="sad", arms="down")


def p02():
    b = room("#34403c", "#6a6048", 690) + rect(300, 100, 760, 330, "#6a4a30") + rect(320, 118, 720, 294, "#1d2e2a")
    r = R(21)
    b += "".join(path(f"M{360+i%2*340} {160+(i//2)*58} " + " ".join(f"q{r.uniform(8,20):.0f} {r.uniform(-18,14):.0f} {r.uniform(16,34):.0f} 0" for _ in range(7)), "none", "#cfe0d4", 4, op(.55)) for i in range(8))
    b += window(1380, 440, 220, 330, "#8fa6c0", "#d8d0b0")
    for x, f, a in ((260, 1, "point"), (520, 1, "chest"), (1200, -1, "point")):
        b += person(x, 790, .78, f, coat="#2f3a54", mood="laugh", arms=a, hair=R(x).choice(("#7a4a2a", "#c89a58", "#1c1410"))) + table(x, 850, 250, 150) + books(x - 60, 702, .7)
    return b + ell(860, 842, 100, 18, INK, op(.4)) + man(860, 840, .92, 1, mood="sad", arms="chest", coat="#22283c") + books(1370, 850, 1.3)


def p02b():
    b = vgrad(0, 0, W, 700, "#1b2236", "#46506a") + houses(700, 22, "#171a28", lit=.1) + street(700, 23) + lamp(180, 760, 1.1) + lamp(1420, 740, .9)
    r = R(24)
    for x, y, s, f in ((300, 780, .95, 1), (500, 740, .8, 1), (1050, 750, .85, -1), (1260, 800, 1.0, -1), (660, 725, .7, 1), (930, 728, .72, -1)):
        b += person(x, y, s, f, coat=r.choice(("#4a5068", "#565a6e", "#3e465c")), legs="#2c3040", mood="shut", hat="#33384c", skin="#b8b0ac", e=op(.62))
    return b + man(800, 840, 1.15, 1, mood="shut", hat="#14121a", arms="down") + rain(25, 160, .3)


def p03():
    b = room("#2a2430", "#6a4436") + glow(900, 250, 640, LAMPC, .55) + rect(880, 0, 6, 180, INK) + path("M810 236 Q883 130 956 236 Z", "#2f6a52") + ell(883, 240, 60, 14, "#fff0b8")
    b += person(640, 830, 1.05, 1, coat="#34504a", mood="calm", arms="open", beard="#4a3020") + person(1170, 830, 1.05, -1, coat="#6a3040", mood="laugh", arms="reach", hair="#7a4a2a")
    b += person(1010, 760, .95, -1, coat="#4a4468", mood="laugh", arms="up", hair="#1c1410") + table(900, 860, 600, 230)
    b += g(ell(900, 626, 70, 12, "#c9962f") + path("M850 624 Q826 548 862 508 L938 508 Q974 548 950 624 Z", "#d9a63e") + rect(878, 478, 44, 32, "#b8862a", 8) + line(826, 548, 800, 560, "#b8862a", 12), 134, 188, .7)
    b += "".join(rect(x, 598, 36, 32, "#e8e0cc", 4) for x in (720, 1020, 1090))
    return b + ell(220, 842, 110, 16, INK, op(.4)) + rect(120, 650, 24, 190, "#38221a") + rect(120, 650, 170, 24, "#4a2e20") + g(path("M-40 -168 L110 -164", "none", "#17151d", 40) + path("M108 -164 L120 -14", "none", "#17151d", 34) + ell(142, -8, 34, 11, INK)
            + path("M-92 -160 Q-100 -330 -44 -348 Q16 -336 12 -160 Z", MAN) + head(-36, -386, 34, mood="shut") + arm((-34, -308), (0, -220), (62, -190), MAN, 24), 220, 840)


def p04():
    b = vgrad(0, 0, W, 740, "#05070f", "#2a3350")
    r = R(41)
    for x, y, s in ((250, 130, 1.4), (640, 90, 1.1), (1330, 110, 1.5), (1480, 300, 1.0), (330, 330, 1.0), (760, 330, .8), (1170, 300, 1.1)):
        b += cloud(x, y, s, r.choice(("#222a42", "#2c344e", "#1b2136")))
    b += ell(980, 170, 190, 120, "#030408") + star(985, 165, 8, 130)
    b += houses(740, 42, "#10121c", 8, 230, 330, .08) + street(740, 43) + lamp(300, 800, 1.1) + man(760, 842, 1.1, 1, hat="#14121a", mood="calm", e="")
    return b + path("M800 454 L968 188", "none", STAR, 3, 'opacity=".22" stroke-dasharray="2 18"') + rain(44, 50, .2)


def p05():
    b = vgrad(0, 0, W, 700, "#0d1222", "#3a4460") + star(1260, 100, 5, 70) + houses(700, 51, "#141724", lit=.1) + street(700, 52) + lamp(420, 780, 1.15)
    cab = ell(-60, -70, 62, 62, "none", 'stroke="#090a10" stroke-width="12"') + ell(110, -56, 48, 48, "none", 'stroke="#090a10" stroke-width="10"') + rect(-90, -128, 220, 26, "#090a10", 10) + path("M-60 -128 Q-70 -230 4 -214 Q50 -200 40 -128 Z", "#1b1d2a") + circ(-12, -238, 26, "#1b1d2a")
    cab += ell(300, -104, 92, 46, "#090a10") + path("M250 -90 L240 0 M290 -76 L296 0 M350 -86 L362 0 M360 -110 L420 -176", "none", "#090a10", 16) + ell(430, -180, 34, 20, "#090a10") + line(130, -108, 230, -116, "#090a10", 8)
    b += g(cab, 1130, 735, .6)
    b += man(700, 850, 1.3, 1, hat="#14121a", mood="calm") + girl(900, 850, 1.2, -1, reach=True)
    return b + rain(53, 220, .38) + "".join(ell(x, 860, 46, 8, "#8e9cc0", op(.35)) for x in (870, 940))


def _garret():
    b = room("#241f2a", "#46322e") + window(430, 400, 280, 250, "#0e1428", "#26304c") + star(480, 250, 4, 40)
    return b + path("M1120 0 L1136 720", "none", "#160f10", 22) + vgrad(1146, 0, 460, 720, "#4a2e22", "#7a4a2c")


def p06():
    b = _garret()
    b += person(1250, 600, .8, 1, coat="#1e100c", skin="#1e100c", hair="#1e100c", mood="shut", arms="up", e=op(.75)) + person(1390, 610, .85, -1, coat="#1e100c", skin="#1e100c", hair="#1e100c", mood="shut", arms="point", e=op(.75)) + person(1520, 600, .75, -1, coat="#1e100c", skin="#1e100c", hair="#1e100c", mood="shut", e=op(.75))
    b += rect(90, 640, 330, 90, "#2f3a30", 26) + rect(78, 560, 70, 170, "#2f3a30", 26) + line(120, 730, 116, 780, INK, 14) + line(390, 730, 394, 780, INK, 14)
    b += armchair(620, 810, 1.0) + table(900, 810, 340, 200) + books(940, 610, 1.0) + candle(840, 610, 1.0)
    return b + man(1040, 830, 1.05, -1, mood="calm", arms="hold")


def p07():
    b = _garret() + armchair(620, 830, 1.2) + seated(620, 830, 1.2, "calm", 6, (150, -196)) + table(900, 830, 420, 220) + candle(900, 610, 1.15) + books(990, 610, .9)
    shade = dict(coat="#241410", skin="#241410", hair="#241410", mood="shut", e=op(.45))
    return b + circ(900, 652, 9, GOLD) + person(1300, 640, .85, 1, arms="point", **shade) + person(1460, 640, .8, -1, arms="down", **shade)


def p08():
    b = _garret() + armchair(470, 830, 1.2) + seated(470, 830, 1.2, "sad", 20, (80, -300)) + table(790, 830, 380, 220) + candle(760, 610, 1.15)
    b += path("M764 440 C720 380 860 360 840 290 C826 240 900 220 950 240", "none", "#d9d2e8", 22, op(.16)) + glow(990, 270, 240, "#cfd8f4", .5)
    return b + g(girl(0, 0, 1.0, -1, reach=True, mood="sad"), 990, 450, 1.2, e=op(.55))


def p09():
    b = vgrad(0, 0, W, H, "#04050c", "#121a30") + stars(91, 220, 900) + planet(1180, 240, 150, 92, "#2a6aa0", "#8ab870")
    b += path("M-100 900 L-100 700 Q420 560 800 630 Q1250 700 1700 600 L1700 900 Z", "#8c8a96")
    r = R(93)
    b += "".join(ell(x := r.uniform(0, W), r.uniform(700, 890), w := r.uniform(14, 66), w * .3, "#6e6c7a") for _ in range(30))
    return b + ell(600, 640, 70, 12, INK, op(.5)) + man(600, 642, .95, 1, mood="sad", arms="chest") + path("M650 320 L1060 262", "none", STAR, 3, 'opacity=".3" stroke-dasharray="2 18"')


def p10():
    b = _garret() + armchair(640, 830, 1.2) + seated(640, 830, 1.2, "shut", 40, (110, -176)) + table(990, 830, 380, 220) + candle(990, 610, 1.15, h=34) + books(1070, 610, .9)
    r = R(101)
    b += glow(560, 300, 330, "#8fb8ff", .35) + "".join(circ(r.gauss(660, 180), r.gauss(240, 90), r.uniform(2, 7), r.choice(("#cfe0ff", "#fff0c0", "#8fe8c8")), op(f"{r.uniform(.4,.9):.2f}")) for _ in range(110))
    return b + circ(250, 190, 70, "#d9ceb0") + circ(250, 190, 70, "none", 'stroke="#6a4a30" stroke-width="12"') + line(250, 190, 250, 144, INK, 6) + line(250, 190, 282, 212, INK, 8)


def p11():
    b = vgrad(0, 0, W, H, "#0a0a18", "#241a2c")
    inner = room("#2a2434", "#5a3c34") + window(380, 420, 260, 250, "#0e1428", "#26304c") + table(900, 810, 380, 210) + candle(900, 600, 1.2) + armchair(620, 810, 1.1) + seated(620, 810, 1.1, "shut", 10, (120, -190))
    for k, (rot, sc, o) in enumerate(((0, 1.0, 1.0), (4, 1.0, .3), (-5, 1.03, .22))):
        b += f'<g transform="rotate({rot} 800 450) translate({800*(1-sc)} {450*(1-sc)}) scale({sc})" opacity="{o}">{inner}</g>'
    b += "".join(ell(900, 480, 150 + i * 130, 100 + i * 90, "none", f'stroke="#ffe0a0" stroke-width="{10-i}" opacity="{.4-i*.06:.2f}"') for i in range(6))
    return b + glow(900, 480, 520, "#fff0c8", .45)


def p12():
    b = vgrad(0, 0, W, H, "#0b0a12", "#020204")
    r = R(121)
    b += "".join(path(f"M-20 {y} " + " ".join(f"Q{x+80} {y+r.uniform(-30,30):.0f} {x+160} {y+r.uniform(-12,12):.0f}" for x in range(-20, W, 160)) + f" L{W+20} 0 L-20 0 Z", c)
                 for y, c in ((250, "#241a1c"), (170, "#2e2220"), (90, "#1c1a2a")))
    b += "".join(ell(r.uniform(0, W), r.uniform(20, 240), r.uniform(6, 22), r.uniform(4, 11), "#4a3a34", op(.7)) for _ in range(90))
    b += "".join(path(f"M{(x:=r.uniform(0,W)):.0f} 60 q{r.uniform(-30,30):.0f} 80 {r.uniform(-60,60):.0f} {r.uniform(100,230):.0f}", "none", "#4a362c", 4, op(.6)) for _ in range(16))
    drop = lambda x, y, s: g(glow(0, 0, 60, "#9ec8ff", .6) + path("M0 -34 Q22 0 18 12 A18 18 0 1 1 -18 12 Q-22 0 0 -34 Z", "#bfe0ff") + circ(-6, 10, 5, "#ffffff"), x, y, s)
    b += drop(800, 360, .6) + drop(800, 500, 1.1) + drop(800, 660, 1.5) + line(800, 258, 800, 330, "#bfe0ff", 3, op(.35))
    b += "".join(ell(800, 790, 60 + i * 95, 12 + i * 18, "none", f'stroke="#9ec8ff" stroke-width="{6-i}" opacity="{.7-i*.13:.2f}"') for i in range(5))
    return b + glow(800, 790, 260, "#6a90d0", .35)


def _space(seed, c0="#03040c", c1="#151a3a"):
    r = R(seed)
    b = vgrad(0, 0, W, H, c0, c1) + glow(r.uniform(200, 600), r.uniform(500, 800), 600, "#3a3a8a", .3) + glow(1300, 200, 520, "#5a2a6a", .22)
    return b + stars(seed + 1, 340, 900)


def p13():
    b = _space(131) + "".join(line(x, y, x - 150, y + 66, "#aab8e8", 3, op(.25)) for x, y in ((300, 200), (500, 120), (1300, 700), (1100, 800), (250, 620), (1450, 520)))
    return b + star(1330, 200, 8, 150) + being(790, 480, 1.15, 0) + flyer(850, 460, .85, 66)


def p14():
    b = _space(141) + sun(1120, 330, 170)
    return b + being(520, 640, .75, 0) + flyer(580, 620, .5, 66)


def p15():
    b = _space(151, "#02060c", "#0e2a34") + sun(180, 130, 46, 5) + planet(1020, 420, 300, 152) + being(380, 700, .62, 0) + flyer(430, 686, .42, 66)
    return b + g(girl(0, 0, 1.0, 1, reach=False, glowing=True), 330, 380, .8, e=op(.45))


def _happy_sky(c0="#58c6d8", c1="#ffe6b4", y=520):
    return vgrad(0, 0, W, y + 10, c0, c1) + rect(0, y + 9, W, 140 if y > 400 else 0, c1)


def p16():
    b = _happy_sky() + sun(1250, 170, 80) + sea(470)
    b += path("M80 480 Q220 380 380 470 Z", "#3f8a70") + path("M900 478 Q1020 420 1160 474 Z", "#58a084") + path("M1240 480 Q1420 360 1640 480 Z", "#3f8a70")
    b += path("M-100 900 L-100 700 Q300 600 800 700 Q1200 780 1700 650 L1700 900 Z", "#f0d49a") + meadow(740, "#5aaa5c", 161)
    b += blossom(170, 800, 480, 162) + blossom(1450, 760, 540, 163, bloom="#fff0d8") + blossom(1220, 690, 300, 164, "#3f9a6a")
    b += man(760, 840, 1.1, 1, arms="open", mood="happy")
    return b + "".join(bird(x, y, s, flip=f) for x, y, s, f in ((600, 462, .9, 1), (922, 590, .8, -1), (815, 426, .6, -1), (470, 280, .8, 1), (1000, 250, .65, 1), (1080, 380, .5, -1)))


def p17():
    b = _happy_sky("#6cc8d0", "#fff0c0") + sun(800, 200, 90) + sea(460) + meadow(620, "#5cae58", 171) + blossom(110, 700, 460, 172) + blossom(1500, 690, 500, 173)
    b += folk(300, 810, 1.05, "#f4e6c8", 1, arms="reach") + folk(500, 760, .95, "#ff9a7a", 1, "#2a1810", "open") + folk(1100, 765, .95, "#8fd8c8", -1, "#c89a58", "open") + folk(1310, 815, 1.05, "#f0c860", -1, arms="reach")
    b += man(800, 825, 1.1, 1, mood="sad", arms="down") + folk(640, 850, .62, "#fdf6e0", 1, "#c89a58", "up") + folk(985, 852, .66, "#ffc0b0", -1, "#2a1810", "reach")
    return b + "".join(bird(x, y, .7, flip=f) for x, y, f in ((420, 230, 1), (1180, 190, -1), (1060, 300, -1)))


def p18():
    b = _happy_sky("#7ad0d0", "#fbe8b0") + sun(180, 150, 60) + meadow(580, "#6ab85c", 181)
    b += blossom(280, 720, 560, 182, "#2f8a5a", "#c8f0b0", fruit="#ff8a3a") + blossom(1320, 700, 580, 183, "#3a9460", "#d8f4b8", fruit="#e8402f") + blossom(800, 600, 300, 184, fruit="#ffd24a")
    b += folk(430, 800, .95, "#f4e6c8", 1, arms="up") + folk(1120, 805, .95, "#ff9a7a", -1, "#2a1810", "up")
    b += ell(960, 835, 80, 26, "#8a5a30") + "".join(circ(x, y, 22, c) for x, y, c in ((930, 815, "#ff8a3a"), (965, 805, "#e8402f"), (1000, 818, "#ffd24a")))
    return b + man(700, 830, 1.0, 1, arms="chest", mood="calm")


def p19():
    b = _happy_sky("#2a6a8a", "#b8e0b8", 640) + stars(191, 70, 260) + meadow(650, "#3f8a56", 192)
    b += blossom(520, 780, 700, 193, "#2a7a54", "#ffe0d0") + g(folk(0, 0, 1.0, "#f4e6c8", -1, arms="reach", mood="shut"), 668, 800)
    b += blossom(1430, 720, 440, 194, "#35905e") + deer(960, 780, 1.1, -1) + lion(1240, 850, 1.05, -1) + lamb(1050, 862, 1.1, 1)
    b += glow(500, 380, 200, "#fff0c0", .25) + "".join(bird(x, y, s, flip=f) for x, y, s, f in ((700, 250, .8, -1), (310, 330, .7, 1), (1080, 300, .55, -1)))
    return b + man(160, 850, .95, 1, arms="down", mood="calm")


def p20():
    b = _happy_sky("#6cc0c8", "#ffe0a8") + meadow(560, "#3f8a58", 201, False)
    b += "".join(blossom(x, 640, h, 202 + i, "#2c7450", "#a8e0a0") for i, (x, h) in enumerate(((90, 520), (330, 420), (1240, 440), (1490, 540))))
    b += meadow(640, "#6cb45a", 207)
    for x, y, s, c, f, hair in ((620, 760, .62, "#fdf6e0", 1, "#c89a58"), (760, 735, .58, "#ff9a7a", 1, "#2a1810"), (920, 735, .6, "#8fd8c8", -1, "#6a3d22"), (1050, 765, .62, "#f0c860", -1, "#2a1810")):
        b += folk(x, y, s, c, f, hair, "open")
    b += folk(320, 850, 1.0, "#f4e6c8", 1, "#d8d0c0", "reach", beard="#e8e0d0") + folk(1330, 855, 1.0, "#e8a0b0", -1, arms="chest")
    b += folk(835, 862, .6, "#ffd8a0", 1, "#2a1810", "up") + lamb(500, 862, .9) + deer(1150, 875, .65, -1)
    return b + path("M700 856 q-18 -60 24 -70 q40 10 22 70 Z", "#b8662f") + path("M900 862 q-16 -44 20 -52 q34 8 18 52 Z", "#8a4a2a")


def p21():
    b = vgrad(0, 0, W, 640, "#1c2458", "#e8785a", "#ffd08a") + stars(211, 90, 260) + sun(1230, 560, 80, 3.4, "#ffe6a8") + sea(580, "#b86a68", "#26325a", 212)
    b += hill(700, "#2a4a40", 213, 18)
    cols = ("#f4e6c8", "#ff9a7a", "#8fd8c8", "#f0c860", "#e8a0b0", "#c8b0f0", "#fdf6e0")
    for i, c in enumerate(cols):
        x = 190 + i * 180
        b += folk(x, 790 + (i % 2) * 26 - 18 * math.sin(i / 6 * math.pi), .86 if i != 3 else .6, c, 1 if i < 4 else -1, ("#6a3d22", "#2a1810", "#c89a58")[i % 3], ("open", "chest", "down")[i % 3], "laugh" if i % 3 == 1 else "happy")
    r = R(214)
    return b + "".join(g(path("M0 0 L0 -44 Q18 -40 22 -26", "none", "#fff0c0", 5) + ell(-9, 2, 11, 8, "#fff0c0"), r.uniform(240, 1300), r.uniform(180, 380), r.uniform(.6, 1.0), e=op(.7)) for _ in range(12))


def p22():
    b = vgrad(0, 0, W, 560, "#2a3266", "#e8704a", "#ffcc7a") + sun(980, 515, 110, 3.6, "#ffe0a0") + sea(540, "#d87a5a", "#2a3460", 221)
    b += "".join(rect(980 - w / 2, 560 + i * 30, w, 8, "#ffd890", 4, op(f"{.75-i*.07:.2f}")) for i, w in enumerate((260, 220, 250, 180, 150, 120, 90, 70)))
    b += hill(760, "#1c2a2e", 222, 16) + blossom(160, 790, 520, 223, "#17302c", "#a87070", "#140f14")
    back = lambda x, s, col, hair: g(path("M-90 0 Q-96 -150 -40 -176 Q0 -190 40 -176 Q96 -150 90 0 Z", col) + circ(0, -222, 40, hair) + path("M-30 -206 Q0 -170 30 -206", "none", hair, 20), x, 830, s)
    return b + back(580, 1.15, "#16131f", "#1c130f") + back(790, .95, "#e8c8a8", "#8a4a28")


def p23():
    b = room("#2c2c42", "#6a5048") + window(190, 430, 200, 300, "#1a2442", "#3a4a6c") + glow(800, 190, 420, "#8fe8c8", .45)
    i = _id()
    inner = _happy_sky("#58c6d8", "#ffe6b4", 220) + sun(880, 140, 40, 3) + sea(190, h=330) + path("M560 330 Q800 220 1060 330 Z", "#5aaa5c") + blossom(690, 300, 190, 231) + blossom(950, 300, 160, 232)
    b += f'<defs><clipPath id="{i}"><ellipse cx="800" cy="190" rx="250" ry="150"/></clipPath></defs><g clip-path="url(#{i})" opacity=".9">{inner}</g>'
    b += ell(800, 190, 250, 150, "none", 'stroke="#fff6da" stroke-width="8" opacity=".7"') + circ(800, 372, 20, "#fff6da", op(.6)) + circ(800, 414, 11, "#fff6da", op(.5))
    b += person(300, 820, 1.1, 1, coat="#4a2f36", mood="laugh", arms="point", beard="#9a8a78", hair="#9a8a78") + person(520, 835, 1.0, 1, coat="#2f4a40", mood="laugh", arms="chest")
    b += person(1100, 835, 1.0, -1, coat="#38304c", mood="laugh", arms="point", hair="#7a4a2a") + person(1320, 820, 1.12, -1, coat="#5a3c28", mood="laugh", arms="up", hair="#1c1410")
    return b + man(800, 850, 1.1, 1, arms="chest", mood="sad")


def p24():
    b = vgrad(0, 0, W, 560, "#6a9ab0", "#f0c890") + sun(1380, 170, 60, 3) + sea(500, "#5a9a8a", "#1f4a56", 241) + meadow(630, "#6a9448", 242) + blossom(1450, 760, 500, 243, "#4a7a4a", "#e8b0a0")
    b += blossom(130, 760, 460, 244, "#5a8048", "#f0c0a8") + folk(560, 820, 1.1, "#f4e6c8", 1, arms="reach", mood="happy") + mask(716, 530, .85, -8)
    b += folk(1010, 820, 1.1, "#ff9a7a", -1, "#2a1810", "chest") + man(300, 840, .95, 1, mood="happy", arms="open")
    flower = "".join(g(ell(0, -34, 18, 32, "#e86a7a"), 800, 790, rot=a) for a in range(0, 360, 60)) + g(ell(0, -34, 18, 32, "#4a2a30"), 800, 790, rot=210) + circ(800, 790, 17, "#ffd24a")
    return b + line(800, 800, 806, 880, "#3a5a30", 8) + flower + glow(808, 752, 60, "#14060c", .8) + circ(808, 752, 7, "#14060c")


def p25():
    b = vgrad(0, 0, W, 700, "#3a2a3c", "#c8704a") + cloud(350, 160, 1.3, "#4a3040", .8) + cloud(1200, 120, 1.5, "#3a2638", .8) + sun(800, 560, 70, 2.6, "#ffb870")
    b += "".join(tree(x, 640, h, "#241a22", int(x), 14) for x, h in ((60, 260), (170, 300), (1460, 310), (1560, 250))) + hill(630, "#5a4032", 251, 20)
    b += g(deer(0, 0, .55, 1, "#2a1a14"), 1390, 640) + g(deer(0, 0, .45, -1, "#2a1a14"), 190, 645)
    b += "".join(rect(772 + (j % 2) * 8, 840 - j * 38, 56, 34, "#7a6a62", 4) for j in range(7))
    b += banner(250, 810, 1.0, "#8a2f2f", "o") + banner(520, 790, .85, "#8a2f2f", "o") + banner(1350, 810, 1.0, "#2f4a6a", "t", -1) + banner(1090, 790, .85, "#2f4a6a", "t", -1)
    b += crowd(252, 850, 4, 150, 700, ("#6a3a34", "#7a4a30", "#5a2f38"), .85, "calm", ("down", "point", "chest"), 1, False)
    return b + crowd(253, 850, 4, 900, 1450, ("#34485e", "#3a3e54", "#2f5058"), .85, "calm", ("down", "point", "chest"), -1, False)


def p26():
    b = vgrad(0, 0, W, 700, "#241c34", "#a8604a") + stars(261, 50, 200) + hill(650, "#3a2a2c", 262, 14)
    b += poly([(430, 250), (800, 100), (1170, 250)], "#c8b498") + rect(440, 250, 720, 40, "#e8dcc4") + "".join(column(x, 660, 350) for x in (500, 650, 950, 1100))
    b += rect(400, 660, 800, 30, "#a89478") + rect(360, 690, 880, 30, "#8a7a64")
    b += glow(800, 440, 300, "#ffd860", .9) + rect(740, 520, 120, 140, "#7a6040") + circ(800, 440, 76, "#ffe6a0") + circ(800, 440, 76, "none", f'stroke="{GOLD}" stroke-width="12"')
    b += path("M740 462 Q800 420 862 462 Z", "#4faa7a") + circ(826, 414, 16, "#fff6d0") + path("M752 478 q24 -10 48 0 q24 10 48 0", "none", "#2f9a96", 6)
    r = R(263)
    for i, x in enumerate((130, 300, 470, 1130, 1300, 1470)):
        f = 1 if x < 800 else -1
        body = path("M-20 -10 L-90 -8", "none", "#241a1c", 34) + path("M-50 -10 Q-40 -170 14 -180 Q54 -160 40 -10 Z", r.choice(("#6a3a34", "#54445a", "#3a4a52", "#7a5a34"))) + head(34, -208, 30, mood="shut") + arm((20, -150), (70, -140), (100, -196), "#4a3438", 20)
        b += g(body, x, 840 - (i % 3 == 1) * 20, 1.05, f)
    return b


def p27():
    b = vgrad(0, 0, W, 700, "#2a2434", "#8a5a48") + cloud(400, 130, 1.2, "#342a3c", .8) + cloud(1150, 180, 1.4, "#2a2030", .8)
    b += "".join(column(x, 600, 380, "#a89888") for x in (1060, 1210, 1360, 1510)) + rect(1000, 190, 600, 36, "#a89888") + hill(660, "#3a2c2c", 271, 10)
    b += "".join(rect(960 - i * 50, 600 + i * 42, 700 + i * 50, 42, c) for i, c in enumerate(("#8a7a70", "#75675f", "#60544e")))
    b += glow(1160, 450, 260, "#fff0c8", .5) + person(1160, 640, 1.0, -1, coat="#ece4d0", hair="#d8d0c0", beard="#e8e0d0", mood="sad", arms="open", robe=True)
    b += crowd(272, 820, 5, 120, 880, ("#4a2f30", "#3a3448", "#54402a", "#2f3a40"), 1.0, "laugh", ("point", "up", "point", "down"), 1, False)
    r = R(273)
    return b + "".join(ell(r.uniform(880, 1080), r.uniform(790, 870), r.uniform(12, 28), r.uniform(9, 17), r.choice(("#8a807a", "#6a625e"))) for _ in range(11))


def p28():
    b = vgrad(0, 0, W, 700, "#1a1420", "#7a3c34") + cloud(300, 150, 1.4, "#241a26", .9) + cloud(900, 90, 1.2, "#2c1e2a", .9) + cloud(1380, 200, 1.4, "#241a26", .9)
    b += "".join(rect(x, 700 - h, 90, h, "#241820") + circ(x + 45, 700 - h - 40, 30, "#5a3434", op(.5)) for x, h in ((110, 300), (300, 220), (1180, 260), (1390, 340))) + hill(690, "#2c2022", 281, 14)
    cols = ("#4a3438", "#3c3646", "#4e4034", "#34383e")
    b += crowd(282, 780, 4, 60, 640, cols, .8, "laugh", ("point", "down", "chest"), 1, False) + crowd(283, 780, 4, 960, 1540, cols, .8, "laugh", ("point", "down", "up"), -1, False)
    return b + glow(800, 520, 320, "#ffd0a0", .35) + ell(800, 850, 120, 18, INK, op(.5)) + man(800, 850, 1.2, 1, arms="wide", mood="sad")


def p29():
    b = room("#4a4258", "#b88a70") + window(1150, 520, 440, 440, "#5a78b0", "#ffd0a0") + glow(1150, 330, 560, "#ffd8a0", .55)
    b += sun(1150, 505, 34, 4) + houses(508, 291, "#4a3a50", 3, 70, 130, 0, 946, 138)
    b += line(1150, 520, 1150, 80, "#2a1e1c", 9) + armchair(330, 830, 1.1) + table(640, 830, 330, 210) + candle(590, 620, 1.0, False, 16) + circ(640, 662, 9, GOLD)
    b += path("M592 586 C570 540 616 520 596 470", "none", "#e8e0ec", 5, op(.4))
    return b + man(900, 850, 1.25, 1, arms="up", mood="happy")


def p30():
    b = vgrad(0, 0, W, 700, "#7a9ac8", "#ffe0b0") + sun(1320, 190, 60, 4) + houses(700, 301, "#5a4a62", lit=0) + vgrad(0, 700, W, 200, "#8a7a78", "#4a3e48")
    b += lamp(120, 780, 1.0, False)
    b += person(310, 800, 1.0, 1, coat="#34504a", mood="laugh", arms="point", hat="#1c1a22") + person(490, 830, .95, 1, coat="#6a3040", mood="calm", arms="chest", robe=True)
    b += person(1160, 830, 1.0, -1, coat="#3a3e5c", mood="laugh", arms="chest", hat="#1c1a22") + person(1360, 805, .92, -1, coat="#5a3c30", mood="calm", beard="#6a4a30") + girl(1010, 850, .85, -1, reach=False, mood="happy")
    return b + glow(780, 450, 340, "#fff0c8", .45) + man(780, 840, 1.18, 1, arms="open", mood="happy")


def p30b():
    b = vgrad(0, 0, W, 520, "#3a5a9a", "#ffb87a", "#ffe6a8") + sun(800, 470, 90, 4.4) + stars(311, 30, 180) + hill(500, "#6a6a8a", 312, 20) + hill(560, "#5a7a58", 313, 24) + hill(640, "#486a40", 314, 18)
    b += path("M300 900 Q640 740 770 650 Q830 600 790 540 L812 540 Q900 610 880 660 Q860 740 1120 900 Z", "#d8b888") + tufts(315, 700, 890, 60, "#2f4a2c")
    b += tree(200, 760, 420, "#2c2430", 316, 18) + tree(1430, 730, 360, "#2c2430", 317, 15)
    return b + ell(740, 805, 70, 14, INK, op(.35)) + man(740, 806, .9, 1, arms="hold", hat="#14121a") + line(826, 630, 842, 808, "#5a3a22", 9) + bird(560, 260, .7, "#2a2440") + bird(660, 220, .55, "#2a2440")


def p31():
    b = vgrad(0, 0, W, 700, "#34466e", "#e8a888", "#ffdcb0") + star(330, 120, 4, 60) + houses(700, 321, "#3a3450", lit=.07) + street(700, 322) + lamp(1330, 790, 1.15)
    b += glow(800, 560, 420, "#ffe0b0", .5) + ell(720, 856, 90, 14, INK, op(.45)) + ell(900, 856, 60, 12, INK, op(.45))
    b += man(720, 856, 1.28, 1, arms="hold", mood="happy") + girl(920, 856, 1.18, -1, reach=False, mood="happy", dress="#8a5a6a")
    return b + path("M842 605 Q860 650 876 690", "none", "#8a5a6a", 18) + circ(842, 606, 15, SKIN)


PICTURES = {"01_ridiculous": p01, "02_pupil": p02, "02b_street": p02b, "03_engineer": p03, "04_star": p04, "05_girl": p05, "06_room": p06, "07_candle": p07,
            "08_question": p08, "09_moon": p09, "10_asleep": p10, "11_wavering": p11, "12_grave": p12, "13_flight": p13, "14_new_sun": p14, "15_green_star": p15,
            "16_island": p16, "17_children_of_sun": p17, "18_orchard": p18, "19_trees_and_beasts": p19, "20_forest_life": p20, "21_evening_choir": p21,
            "22_sunset_longing": p22, "23_mockers": p23, "24_first_lie": p24, "25_banners": p25, "26_temples": p26, "27_stones": p27, "28_among_them": p28,
            "29_dawn": p29, "30_preaching": p30, "30b_road": p30b, "31_found_girl": p31}


def cover(lines, size, author, sub):
    """3000x3000: the night over Petersburg, one star, and inside its light the green earth of the dream; the man looks up."""
    b = vgrad(0, 0, 3000, 2500, "#05081a", "#18244a", "#3a4466") + stars(401, 260, 1900, 3000, 1.8)
    r = R(402)
    for x, y, s in ((260, 1320, 2.0), (2760, 1250, 2.2), (700, 1750, 1.7), (2330, 1830, 1.8), (150, 1900, 1.5)):
        b += cloud(x, y, s, r.choice(("#222c4a", "#1b2340")), .85)
    b += planet(1760, 1500, 430, 403) + sun(1180, 1190, 44, 6) + path("M960 2200 Q1250 1900 1470 1730", "none", STAR, 7, 'opacity=".45" stroke-dasharray="4 40"')
    b += g(houses(0, 404, "#0c0e18", 8, 280, 520, .1, -30, 215), 0, 2480, 1.8)
    b += vgrad(0, 2470, 3000, 530, "#20253a", "#0a0b12") + "".join(ell(r.uniform(0, 3000), r.uniform(2500, 2990), r.uniform(30, 90), r.uniform(8, 18), "#3a4258", op(.5)) for _ in range(180))
    b += lamp(2480, 2640, 2.0) + man(800, 2640, 2.1, 1, hat="#14121a")
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="250" font-size="96" letter-spacing="26" fill="{GOLD}">{author}</text>'
    for k, t in enumerate(lines):
        txt += f'<text x="1500" y="{520 + k * size * 1.16:.0f}" font-size="{size}" font-weight="700" letter-spacing="4" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2720, 460, 6, GOLD) + rect(1370, 2750, 260, 3, GOLD) + f'<text x="1500" y="2880" font-size="76" letter-spacing="16" fill="{CREAM}">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, fn in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(fn()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover(["The Dream of a", "Ridiculous Man"], 270, "FYODOR DOSTOEVSKY", "A FANTASTIC STORY · 1877"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(["Сон смешного", "человека"], 300, "ФЁДОР ДОСТОЕВСКИЙ", "ФАНТАСТИЧЕСКИЙ РАССКАЗ · 1877"))
    print(len(PICTURES), "pictures + 2 covers")
