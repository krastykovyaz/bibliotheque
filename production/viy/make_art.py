#!/usr/bin/env python3
"""The illustrations of Viy: art/*.svg (1600x900) and the two covers (3000x3000). Flat storybook drawing in moonlight blues, candle gold and earth
browns: gothic and eerie, never gory. The creatures of the church are only shadows, silhouettes and a looming figure of earth. Helpers in artlib.py.
Run in this folder (build_all.sh does)."""
import math, os, random
from artlib import *
from artlib import _ids, _id

NIGHT = ("#080c1c", "#14204a", "#27386a")
MOON = "#ecebc8"
THATCH, WHITE = "#9a7a3c", "#ddd6c2"
EARTH, IRON = "#2a1c14", "#8d949c"


# ---------------------------------------------------------------- skies, ground, buildings
def sky(seed, cols=NIGHT, stars=90, moon=None, h=620):
    b = vgrad(0, 0, W, h + 120, *cols)
    r = R(seed)
    for _ in range(stars):
        b += circ(r.uniform(0, W), r.uniform(0, h * .8), r.uniform(.8, 2.2), "#f4f0d8", op(f"{r.uniform(.3, .9):.2f}"))
    if moon:
        x, y, rad = moon
        b += glow(x, y, rad * 5, "#cfe0ff", .38) + circ(x, y, rad, MOON) + circ(x - rad * .25, y - rad * .1, rad * .85, "#f6f2d8", op(.6))
    return b


def crescent(x, y, rad):
    i = _id()
    return glow(x, y, rad * 5, "#cfe0ff", .3) + f'<mask id="{i}"><rect x="{x-rad*2:.0f}" y="{y-rad*2:.0f}" width="{rad*4:.0f}" height="{rad*4:.0f}" fill="#fff"/><circle cx="{x+rad*.55:.0f}" cy="{y-rad*.1:.0f}" r="{rad*.92:.0f}" fill="#000"/></mask>' + circ(x, y, rad, MOON, f'mask="url(#{i})"')


def clouds(seed, y0, y1, n, col="#101830", o=.7):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, y, w = r.uniform(-100, W), r.uniform(y0, y1), r.uniform(200, 460)
        b += ell(x, y, w, w * .1, col, op(o)) + ell(x + w * .2, y - w * .05, w * .5, w * .08, col, op(o))
    return b


def ground(y, a="#1a2a24", b2="#0a100e"):
    return vgrad(0, y, W, H - y, a, b2)


def hut(x, y, s=1.0, wall=WHITE, lit=True, roof=THATCH, door=True):
    b = rect(-150, -120, 300, 120, wall) + path("M-190 -112 L-96 -230 L96 -230 L190 -112 Z", roof) + path("M-190 -112 L190 -112", "none", "#00000050", 6)
    b += "".join(line(-96 + k * 24, -226, -150 + k * 30, -116, "#00000030", 3) for k in range(8))
    for dx in (-100, 60):
        b += (glow(dx + 20, -70, 90, "#ffc873", .6) if lit else "") + rect(dx, -92, 40, 46, "#ffc873" if lit else "#2a2a38") + rect(dx + 18, -92, 4, 46, "#3a2a20") + rect(dx - 4, -48, 48, 6, "#5a3a20")
    if door:
        b += rect(-24, -78, 38, 78, "#3a281c")
    b += rect(-150, -14, 300, 14, "#000", 0, op(.25))
    return g(b, x, y, s)


def fence(x0, x1, y, h=70, col="#3a281c"):
    b = "".join(line(x, y, x, y - h, col, 9) + path(f"M{x-4} {y-h} l4 -12 l4 12 Z", col) for x in range(int(x0), int(x1), 34))
    return b + line(x0, y - h * .35, x1, y - h * .35, col, 6) + line(x0, y - h * .72, x1, y - h * .72, col, 6)


def poplar(x, base, h, col="#1c2c20"):
    return path(f"M{x-6} {base} L{x-5} {base-h*.2:.0f} C{x-h*.1:.0f} {base-h*.45:.0f} {x-h*.07:.0f} {base-h*.85:.0f} {x} {base-h} C{x+h*.07:.0f} {base-h*.85:.0f} {x+h*.1:.0f} {base-h*.45:.0f} {x+5} {base-h*.2:.0f} L{x+6} {base} Z", col)


def willow(x, base, h, col="#14241c", seed=1):
    r = R(seed)
    b = path(f"M{x-12} {base} L{x-6} {base-h*.5:.0f} L{x+8} {base-h*.5:.0f} L{x+14} {base} Z", "#1a1410")
    for _ in range(9):
        a = r.uniform(-1.1, 1.1)
        b += path(f"M{x:.0f} {base-h*.5:.0f} Q{x+a*h*.35:.0f} {base-h*.95:.0f} {x+a*h*.55:.0f} {base-h*.28:.0f}", "none", col, h * .06)
    return b + ell(x, base - h * .75, h * .36, h * .2, col)


def church_ext(x, y, s=1.0, lit=True, col="#2a1e18", moss="#3a5a3c"):
    """Wooden church with three cone-shaped cupolas; (x, y) = the ground under the middle; about 420 wide, 360 high."""
    b = rect(-170, -150, 340, 150, col) + path("M-190 -150 L190 -150 L150 -178 L-150 -178 Z", "#1c140f")
    b += "".join(line(-160 + k * 34, -150, -160 + k * 34, 0, "#00000040", 4) for k in range(10))
    for cx, wd, hh in ((-100, 80, 120), (0, 110, 190), (100, 80, 120)):
        b += rect(cx - wd / 2, -178 - hh * .35, wd, hh * .35 + 30, col) + path(f"M{cx-wd*.62:.0f} {-178-hh*.33:.0f} L{cx:.0f} {-178-hh-30:.0f} L{cx+wd*.62:.0f} {-178-hh*.33:.0f} Z", "#1c140f")
        b += line(cx, -178 - hh - 30, cx, -178 - hh - 64, "#c9a24a", 5) + line(cx - 12, -178 - hh - 50, cx + 12, -178 - hh - 50, "#c9a24a", 5)
    for dx in (-110, -30, 50, 120):
        b += rect(dx, -112, 30, 52, "#ffc873" if lit else "#0a0810") + (glow(dx + 15, -86, 70, "#ffc873", .55) if lit else "")
    b += rect(-26, -70, 52, 70, "#120c08") + path("M-26 -70 Q0 -96 26 -70", "#120c08")
    b += "".join(ell(-150 + k * 52, -150, 30, 7, moss, op(.8)) for k in range(7))
    return g(b, x, y, s)


def stairs(x, y, n, w, h=22, col="#2c2018"):
    return "".join(rect(x - w / 2 - k * 6, y - k * h, w + k * 12, h + 2, col) for k in range(n))


# ---------------------------------------------------------------- people
def hat(tall=1.0, col="#17120e", kind="kuchma"):
    y = -302 * tall
    if kind == "kuchma":
        return ell(4, y - 36, 34, 22, col) + ell(8, y - 52, 24, 12, col) + path(f"M{-26} {y-30} L{36} {y-30}", "none", "#00000060", 3)
    if kind == "lock":                                  # a seminarian's scalp-lock (oseledets)
        return path(f"M10 {y-46} C30 {y-70} 56 {y-48} 52 {y-20}", "none", "#2a1a10", 7)
    return ""


def pipe_(tall=1.0, col="#3a2418"):
    y = -302 * tall
    return line(24, y + 14, 56, y + 30, "#2a1a10", 6) + path(f"M54 {y+26} l14 -2 l0 18 l-14 0 Z", col) + glow(64, y + 22, 26, "#ffb050", .5)


def khoma(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c3550"); k.setdefault("trousers", "#1c2038")
    return man(x, y, s, flip, hair="#3a2418", style="short", moust="#3a2418", wide=1.12, shirt="#d8d2c0", **k)


def khalyava(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3b3a2c"); k.setdefault("trousers", "#25241c")
    return man(x, y, s, flip, hair="#16100c", style="short", tall=1.1, wide=1.18, shirt="#cfc8b4", **k)


def tiberius(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4630"); k.setdefault("trousers", "#33281c")
    k["extra"] = k.get("extra", "") + hat(.8, kind="lock")
    return man(x, y, s * .72, flip, hair="#6a4a28", style="short", tall=.8, wide=.8, shirt="#cfc8b4", **k)


def cossack(x, y, s=1.0, flip=1, coat="#7a3a2a", hair="#bdb8ae", moust="#c9c4b8", **k):
    k["extra"] = k.get("extra", "") + hat(1.0)
    return man(x, y, s, flip, coat=coat, trousers="#2a2a3c", hair=hair, style="short", moust=moust, wide=1.1, shirt="#d6d0c0", **k)


def old_woman(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, dress="#b8a584", hair="#7a4a3a", style="scarf", collar="#8a6a4a", wide=.9, **k)


def centurion(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#6a2230", trousers="#241c28", hair="#bdbdbd", style="short", moust="#cfcfcf", wide=1.12, shirt="#d6d0c0", **k)


def rector(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#2a2230", trousers="#1c1620", hair="#7a7a7a", style="bald", beard=("#8a8a8a", 36), wide=1.1, shirt="#cfc8b4", **k)


def girl(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d8d2e2")
    return woman(x, y, s, flip, hair="#1a0e14", style="long", collar="#ffffff", **k)


def lying_girl(x, y, s=1.0, flip=1, tint="#e8dcd8", glowing=True):
    """The beauty on her back, head to the left; (x, y) = the middle of the body on its support."""
    b = ell(-3, -10, 190, 24, "#d8d2e2") + path("M-60 -22 C-20 -48 90 -44 180 -16 L186 0 L-60 0 Z", "#cfc6dc")
    b += path("M-186 -22 C-168 -54 -118 -50 -112 -22 C-112 4 -168 8 -186 -22 Z", tint) + path("M-176 -34 C-150 -62 -122 -50 -112 -30 C-136 -40 -160 -36 -176 -34 Z", "#1a0e14")
    b += path("M-110 -40 C-60 -20 0 -10 60 -4", "none", "#1a0e14", 14) + path("M-168 -26 q8 -4 16 0 M-146 -28 q8 -4 16 0", "none", "#3a2430", 3) + path("M-160 -8 q10 5 20 0", "none", "#a8505a", 3.5)
    b += limb("M-40 -14 L10 -2", tint, 14) + limb("M-30 -22 L24 -6", tint, 14)
    return (glow(x - 100 * s * flip, y - 20, 200 * s, "#f0e0ff", .22) if glowing else "") + g(b, x, y, s, flip)


def shadow_beast(x, y, s=1.0, flip=1, col="#05040a", eyes=True):
    """A winged, horned silhouette with two small cold eyes."""
    b = path("M0 0 C-30 -40 -20 -90 0 -120 C24 -90 30 -40 0 0 Z", col)
    b += path("M-6 -100 C-90 -150 -150 -110 -170 -40 C-120 -80 -80 -70 -50 -50 C-80 -100 -40 -100 -6 -60 Z", col)
    b += path("M6 -100 C90 -150 150 -110 170 -40 C120 -80 80 -70 50 -50 C80 -100 40 -100 6 -60 Z", col)
    b += path("M-12 -116 L-30 -170 L-4 -124 Z M12 -116 L30 -170 L4 -124 Z", col) + ell(0, -112, 16, 20, col)
    if eyes:
        b += circ(-6, -114, 3.2, "#bcd8ff") + circ(7, -114, 3.2, "#bcd8ff")
    b += path("M-4 0 C10 20 40 20 60 50", "none", col, 6)
    return g(b, x, y, s, flip)


def claw(x, y, s=1.0, flip=1, col="#05040a"):
    b = path("M0 0 C-14 -30 -10 -60 -30 -90 L-20 -92 C0 -70 8 -50 16 -30 Z", col) + "".join(path(f"M{k*14-14} -80 q{k*3} -34 {k*8} -52", "none", col, 6) for k in range(-1, 3))
    return g(b, x, y, s, flip)


def viy(x, y, s=1.0, flip=1, lids=0.0, earth=EARTH, face=True):
    """The earth-man: squat, broad, bow-legged, grown over with roots and clods; the long lids hang to the ground (lids=1 lifts them).
    Feet at (0, 0); about 330 high."""
    b = path("M-90 0 C-110 -60 -96 -120 -70 -150 C-80 -230 -40 -290 0 -300 C50 -290 84 -230 76 -150 C100 -120 112 -60 92 0 Z", earth)
    b += "".join(path(f"M{px} {py} q{dx} {dy} {dx*1.6:.0f} {dy*2.2:.0f}", "none", "#4a3424", 7) for px, py, dx, dy in ((-80, -90, -22, 16), (-70, -40, -18, 20), (78, -110, 24, 18), (84, -50, 20, 24), (-50, -170, -26, -8), (60, -176, 26, -10)))
    b += "".join(ell(px, py, r1, r1 * .6, "#3c2a1e") for px, py, r1 in ((-30, -60, 18), (28, -90, 22), (-52, -130, 14), (50, -40, 16), (0, -20, 20), (-6, -210, 12)))
    b += path("M-98 -120 C-136 -110 -150 -60 -140 -10 L-120 -14 C-122 -60 -112 -96 -84 -104 Z", earth) + path("M98 -120 C136 -110 150 -60 140 -10 L120 -14 C122 -60 112 -96 84 -104 Z", earth)
    b += rect(-100, -8, 60, 16, "#17100c", 6) + rect(40, -8, 60, 16, "#17100c", 6)
    if face:
        b += path("M-42 -296 C-46 -250 -38 -214 0 -208 C38 -214 46 -250 42 -296 C22 -318 -22 -318 -42 -296 Z", IRON) + path("M-30 -290 C-30 -250 -24 -226 -8 -218 L-8 -296 Z", "#b9c0c8", op(.5))
        b += path("M-36 -290 C-24 -306 24 -306 36 -290", "none", "#4a5058", 5) + path("M-6 -252 L-4 -230 M6 -252 L4 -230", "none", "#4a5058", 4) + path("M-14 -226 q14 8 28 0", "none", "#4a5058", 4)
        if lids <= 0:   # the long lids: two dark curtains from the eyes to the ground
            b += path("M-40 -276 L-6 -276 C-4 -200 -10 -100 -16 0 L-48 0 C-52 -100 -48 -200 -40 -276 Z", "#120c08") + path("M6 -276 L40 -276 C48 -200 52 -100 48 0 L16 0 C10 -100 4 -200 6 -276 Z", "#120c08")
            b += path("M-40 -276 L-6 -276", "none", "#4a3a2c", 5) + path("M6 -276 L40 -276", "none", "#4a3a2c", 5)
        else:           # lifted: the lids are folded over the brow, the eyes are two cold sparks
            b += path("M-40 -280 C-30 -296 -8 -296 -6 -280 Z M6 -280 C8 -296 30 -296 40 -280 Z", "#120c08") + circ(-22, -270, 5, "#d8ecff") + circ(22, -270, 5, "#d8ecff") + glow(0, -268, 90, "#cfe6ff", .4)
    return g(b, x, y, s, flip)


def iron_finger(x, y, ang, ln=380, s=1.0):
    b = path(f"M0 -22 L{ln} -14 L{ln+60} 0 L{ln} 14 L0 22 Z", IRON) + path(f"M0 -22 L{ln} -14 L{ln+60} 0 L{ln*.5:.0f} -2 Z", "#c4cbd2", op(.6)) + path(f"M{ln-40} -14 L{ln-40} 14", "none", "#4a5058", 4) + path(f"M{ln*.5:.0f} -18 L{ln*.5:.0f} 18", "none", "#4a5058", 4)
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">{b}</g>'


def book_stand(x, y, s=1.0):
    return g(rect(-8, -130, 16, 130, "#3a281c") + path("M-60 -130 L60 -130 L48 -162 L-48 -162 Z", "#4a3424") + path("M-52 -134 L0 -142 L52 -134 L52 -148 L0 -156 L-52 -148 Z", "#e4d8b8"), x, y, s)


def chalk_circle(x, y, rx, col="#e8e4d4", o=.8):
    return ell(x, y, rx, rx * .22, "none", f'stroke="{col}" stroke-width="5" opacity="{o}"') + ell(x, y, rx * .94, rx * .2, "none", f'stroke="{col}" stroke-width="2" opacity="{o*.5}"')


def coffin(x, y, s=1.0, tilt=0, col="#14100e"):
    b = path("M-190 -30 L-150 -90 L150 -90 L200 -30 L170 20 L-170 20 Z", col) + path("M-190 -30 L200 -30", "none", "#5a4630", 5)
    b += path("M-150 -90 L150 -90 L200 -30 L-190 -30 Z", "#1e1814") + path("M10 -80 v50 M-10 -66 h40", "none", GOLD, 6)
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})">{b}</g>'


def iconostasis(x, y, w, h, lit=.6):
    """A gilded wooden screen with rows of dark icons; (x, y) = top left."""
    b = rect(x, y, w, h, "#3a2814") + rect(x + 10, y + 10, w - 20, h - 20, "#241810")
    cols = max(3, int(w / 130))
    cw = (w - 20) / cols
    for row, rh in enumerate((.28, .34, .3)):
        ry = y + 14 + sum((.28, .34, .3)[:row]) * (h - 30)
        for c in range(cols):
            ix = x + 14 + c * cw
            hh = rh * (h - 30)
            b += rect(ix, ry, cw - 8, hh - 8, "#0e0a08", 4, f'stroke="{GOLD}" stroke-width="3" opacity=".9"')
            b += circ(ix + (cw - 8) / 2, ry + hh * .3, 16, "#c9a24a", op(.55)) + path(f"M{ix+14:.0f} {ry+hh-14:.0f} C{ix+14:.0f} {ry+hh*.5:.0f} {ix+cw-22:.0f} {ry+hh*.5:.0f} {ix+cw-22:.0f} {ry+hh-14:.0f} Z", "#4a3020", op(.8))
    b += "".join(rect(x + c * (w / cols) - 5, y, 10, h, GOLD, 0, op(.6)) for c in range(cols + 1))
    return b + rect(x, y, w, h, "#000", 0, op(1 - lit))


def church_wall(floor_y=640, beams=True):
    """Interior: planked back wall, roof beams and a worn floor."""
    b = vgrad(0, 0, W, floor_y, "#0a0706", "#1c130d") + "".join(rect(x, 0, 3, floor_y, "#000", 0, op(.35)) for x in range(0, W, 62))
    b += vgrad(0, floor_y, W, H - floor_y, "#241812", "#0c0806")
    b += "".join(line(800 + (x - 800) * .3, floor_y, x, H, "#000", 3, op(.4)) for x in range(-700, 2400, 190))
    if beams:
        b += path(f"M0 0 L{W} 0 L{W} 110 Q800 60 0 110 Z", "#050403") + "".join(line(x, 0, 800 + (x - 800) * .2, 120, "#120c08", 22) for x in range(0, W, 300))
    return b


def dark(o=.55):
    return f'<defs><radialGradient id="dk"><stop offset=".4" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{o}"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#dk)"/>'


def candles(xs, y, s=1.0):
    return "".join(candle(x, y, s) for x in xs)


def room_wall(col="#3a2a20", fy=640, tone="#00000030"):
    b = rect(0, 0, W, fy, col) + "".join(rect(x, 0, 6, fy, "#00000022") for x in range(0, W, 120)) + vgrad(0, fy, W, H - fy, "#2a1c14", "#100a08")
    return b + rect(0, fy - 6, W, 6, "#0000004a")


def icon_corner(x, y, s=1.0):
    return g(rect(-60, -120, 120, 150, "#4a3420") + rect(-48, -108, 96, 126, "#1c120c") + circ(0, -78, 22, "#c9a24a", op(.6)) + path("M-30 6 C-30 -40 30 -40 30 6 Z", "#5a3a26") + rect(-6, 34, 12, 40, "#3a2818") + glow(0, 60, 80, "#ff9a40", .5) + ell(0, 66, 8, 12, "#ffcf6a"), x, y, s)


def sheaf(x, y, s=1.0, col="#b08a42"):
    return g("".join(path(f"M{k*6-12} 0 C{k*9-18} -50 {k*14-28} -90 {k*18-36} -118", "none", col, 6) for k in range(-3, 5)) + path("M-30 -50 L26 -50", "none", "#6a4a22", 8), x, y, s)


# ---------------------------------------------------------------- the pictures
def p01_seminary_gate():
    b = vgrad(0, 0, W, 560, "#9ab4cc", "#e8d8b0") + glow(1240, 150, 380, "#fff0c0", .8) + circ(1240, 150, 54, "#fff6d8")
    b += hill(520, "#7a9a70", 11) + vgrad(0, 540, W, 360, "#8a7a5a", "#5a4a34")
    b += rect(40, 250, 420, 340, "#d9d0b8") + path("M20 250 L250 150 L480 250 Z", "#8a3a30") + rect(140, 340, 220, 250, "#2a1c14", 0) + path("M140 340 Q250 270 360 340 Z", "#2a1c14")
    b += path("M210 330 C210 300 290 300 290 330 L296 372 L204 372 Z", "#c9a24a") + circ(250, 376, 10, "#6a4a22") + line(250, 296, 250, 280, "#3a2818", 6)
    b += rect(40, 590, 420, 14, "#00000030") + rect(480, 470, 150, 130, "#cfc6aa") + rect(0, 470, 40, 130, "#cfc6aa")
    b += tree(760, 600, 330, seed=3) + tree(1500, 600, 300, seed=7)
    for k, (x, y, c) in enumerate(((640, 700, "#6a4a3a"), (760, 740, "#3a4a60"), (880, 700, "#5a3a40"), (1000, 760, "#4a5a3a"), (1120, 720, "#5a4a5a"), (1260, 790, "#3a3a4a"))):
        b += man(x, y + 40, .62 + k * .03, -1, coat=c, hair=BROWN, style="short", arm=[(-10, 60), (-6, 100)])
    b += child(580, 800, 1.3, 1, "#7a5a3a") + child(520, 780, 1.1, 1, "#4a5a7a")
    for x, c in ((1380, "#a8484a"), (1480, "#4f6f9c")):
        b += woman(x, 800, .9, -1, c, "#7a4a3a", "scarf", arm=[(-24, 70), (-40, 100)]) + g(ell(0, 0, 54, 14, "#7a5230") + path("M-54 0 C-50 -34 50 -34 54 0 Z", "#9a6a38") + "".join(circ(k * 16 - 32, -18, 9, "#d8a860") for k in range(5)), x - 56, 760, 1)
    return b


def p02_classroom_brawl():
    b = room_wall("#4a3a2c", 600) + window(180, 120, 150, 190, ("#8aa0b8", "#cfd8c8"), False, 3, None, False) + window(1260, 120, 150, 190, ("#8aa0b8", "#cfd8c8"), False, 4, None, False)
    b += "".join(rect(60 + k * 40, 600, 380, 16, "#2a1a10") + rect(80 + k * 40, 616, 14, 90, "#2a1a10") for k in range(0, 1))
    b += rect(40, 640, 420, 18, "#2a1a10") + rect(1140, 640, 420, 18, "#2a1a10")
    cols = ("#2c3550", "#5a3a3a", "#3a4a30", "#4a3a5a", "#6a5030")
    for k, x in enumerate((420, 560, 700, 840, 980, 1120)):
        flip = 1 if k % 2 == 0 else -1
        b += man(x, 800 - (k % 3) * 18, .78 + (k % 3) * .06, flip, coat=cols[k % 5], hair=BROWN, style="short", wide=1.1, arm=[(30, -10), (50, -70)], arm2=[(-20, -20), (-4, -80)] if k % 2 else None)
    b += khalyava(1320, 820, 1.0, -1, arm=[(30, -20), (60, -90)]) + man(250, 800, .7, 1, coat="#3a4a30", hair=BROWN, style="short", arm=[(20, 50), (10, 100)])
    b += man(800, 690, .4, 1, coat="#2c3550", hair=BROWN, style="short") + man(1470, 700, .38, -1, coat="#5a3a3a", hair=BROWN, style="short")
    b += glow(800, 400, 700, "#ffe0a0", .12) + path("M740 330 q60 -50 120 0", "none", "#e8e0c0", 4, op(.5))
    return b


def p03_garden_raid():
    b = sky(31, stars=80, moon=(1240, 190, 66)) + clouds(32, 240, 360, 4) + hill(560, "#0e1a1c", 33)
    b += vgrad(0, 580, W, 320, "#1a2c24", "#06100c") + fence(0, 600, 640, 80) + fence(1200, 1600, 640, 80)
    r = R(34)
    for k in range(18):
        x, y = r.uniform(80, 1500), r.uniform(690, 870)
        if k % 2:
            b += ell(x, y, 40, 36, "#3a5a30") + path(f"M{x-30} {y} C{x-10} {y-30} {x+10} {y-30} {x+30} {y}", "none", "#1a3a20", 3) + line(x - 8, y - 34, x + 6, y - 44, "#2a4a20", 6)
        else:
            b += ell(x, y, 46, 34, "#c8782a") + path(f"M{x-14} {y-30} C{x-10} {y} {x-10} {y} {x-14} {y+30} M{x+14} {y-30} C{x+10} {y} {x+10} {y} {x+14} {y+30}", "none", "#9a5a1c", 3) + line(x, y - 34, x + 4, y - 46, "#4a6a20", 7)
    b += g(path("M-40 -40 C-60 -70 -40 -100 -10 -90 C20 -100 40 -70 36 -40 Z", "#6a5a40") + path("M-10 -90 L14 -108", "none", "#4a3a28", 6), 640, 790, 1.2)
    b += khalyava(560, 830, 1.0, 1, arm=[(30, 40), (60, 70)], arm2=[(-20, 50), (-30, 90)]) + tiberius(820, 860, 1.0, 1, arm=[(20, 50), (28, 96)]) + khoma(1010, 810, .9, -1, arm=[(30, 40), (50, 70)])
    b += g(ell(0, 0, 60, 40, "#7a5a3a") + path("M-60 0 C-50 -70 50 -70 60 0 Z", "#8a6a44") + path("M-30 -64 L-10 -80 L10 -64", "none", "#4a3624", 6), 1210, 800, 1.1)
    b += g(shadow_beast(0, 0, 1, 1), 1480, 460, .35)
    return b


def p04_road_home():
    b = vgrad(0, 0, W, 560, "#7aa6d0", "#f0e6c0") + glow(300, 130, 360, "#fff6d0", .7) + circ(300, 130, 44, "#fff9e0") + clouds(41, 100, 280, 5, "#ffffff", .7)
    b += hill(470, "#7fa468", 42, 30) + hill(540, "#5e8c4e", 43, 22) + vgrad(0, 560, W, 340, "#7a9a4a", "#3a5a30")
    b += path("M300 900 C500 760 700 700 880 640 C1000 600 1120 590 1300 560 L1340 566 C1160 610 1040 630 940 680 C820 740 700 800 620 900 Z", "#a8885a")
    b += hut(1230, 560, .42) + tree(1420, 590, 240, seed=9) + tree(120, 560, 280, seed=10) + tree(1530, 560, 190, seed=11)
    b += "".join(tufts(46, 700, 880, 50, "#2a4a20") for _ in range(1))
    for x, y, s, fn, k in ((420, 840, 1.0, "H", 0), (780, 780, .88, "K", 1), (1010, 700, .66, "T", 2)):
        stick = line(40, -330 * s, 80, -250 * s, "#4a3420", 6)
        boots = path("M70 -250 l20 0 l0 -34 l-24 0 Z M96 -246 l20 0 l0 -34 l-24 0 Z", "#2a1a10")
        ext = g(stick + boots, 0, 0, 1)
        if fn == "H":
            b += khalyava(x, y, s, 1, arm=[(20, 40), (40, 20)], extra=line(30, -300, 70, -392, "#4a3420", 7) + path("M64 -392 l24 0 l0 -40 l-28 0 Z M92 -388 l24 0 l0 -40 l-28 0 Z", "#2a1a10"))
        elif fn == "K":
            b += khoma(x, y, s, 1, arm=[(20, 40), (36, 10)], extra=line(30, -280, 70, -372, "#4a3420", 7) + path("M64 -372 l24 0 l0 -40 l-28 0 Z M92 -368 l24 0 l0 -40 l-28 0 Z", "#2a1a10") + pipe_())
        else:
            b += tiberius(x, y, s * 1.2, 1, arm=[(20, 50), (28, 96)])
    return b + "".join(rect(0, 880, W, 20, "#2a4a20", 0, op(.4)) for _ in range(1))


def p05_steppe_dusk():
    b = vgrad(0, 0, W, 700, "#0c1226", "#2a2a52", "#7a4a4a", "#d89a5a") + clouds(51, 250, 460, 6, "#181a30", .8) + path("M0 560 C300 520 600 540 900 520 C1200 500 1400 530 1600 510 L1600 900 L0 900 Z", "#101830")
    b += glow(1300, 600, 500, "#ff9a5a", .35) + vgrad(0, 560, W, 340, "#14203a", "#070b16")
    b += hill(580, "#16203a", 52, 24) + hill(640, "#0e1628", 53, 18) + hill(760, "#0a1020", 54, 14)
    b += "".join(g(ell(0, 0, 22, 12, "#070b16") + path("M-12 -4 q12 -28 24 0", "none", "#070b16", 7), x, y, 1) for x, y in ((300, 690), (1180, 720), (920, 800)))
    b += tufts(55, 760, 890, 60, "#060a12") + g(shadow_beast(0, 0, 1, 1, "#040610", False), 1470, 590, .0)
    b += g(path("M0 0 q16 -30 40 -24 l16 -20 l6 22 q22 -2 30 14 l-12 10 l8 18 l-20 -8 Z", "#05070f") + circ(60, -36, 2.6, "#ffd88a"), 1360, 640, 1.0)
    b += khalyava(560, 806, .8, 1, arm=[(20, 50), (28, 96)], extra=pipe_(1.1)) + khoma(700, 830, .74, 1, arm=[(34, 50), (60, 20)], extra=pipe_()) + tiberius(810, 850, .8, 1, arm=[(30, 20), (50, -20)])
    b += "".join(rect(0, 0, 0, 0, "#000") for _ in range(1))
    return b


def p06_farm_gate():
    b = sky(61, stars=70) + clouds(62, 200, 340, 3) + hill(560, "#0e1626", 63) + vgrad(0, 570, W, 330, "#161e30", "#080c16")
    b += hut(420, 640, 1.1, "#c6bea8") + hut(1180, 650, .9, "#bdb59f", lit=True) + "".join(tree(x, 640, 150, "#1a1410", ("#1e2a1c", "#243222"), seed=x) for x in (860, 940, 1010))
    b += fence(560, 1560, 700, 120, "#2a1c14") + rect(780, 600, 24, 120, "#2a1c14") + rect(1000, 600, 24, 120, "#2a1c14")
    for x, y in ((690, 760), (1420, 770)):
        b += g(rect(-130, -80, 260, 70, "#4a3420", 8) + path("M-120 -80 C-100 -170 100 -170 120 -80 Z", "#6a5a44") + circ(-80, 0, 34, "#2a1c14") + circ(80, 0, 34, "#2a1c14") + circ(-80, 0, 12, "#6a4a30") + circ(80, 0, 12, "#6a4a30"), x, y, .8)
    b += glow(900, 700, 220, "#ffc873", .5) + old_woman(900, 840, 1.1, -1, arm=[(30, 40), (60, 20)], extra=g(rect(-8, -12, 16, 26, "#ffd27a") + glow(0, 0, 40, "#ffd27a", .8), 66, -240 + 68, 1)) + "".join("")
    b += khalyava(1130, 860, 1.0, -1, arm=[(30, 60), (40, 100)]) + khoma(1270, 840, .92, -1, arm=[(34, 40), (56, 10)]) + tiberius(1390, 860, .95, -1, arm=[(30, 30), (46, 0)])
    return b + glow(150, 400, 200, "#ffc873", .15)


def p08_sheep_pen():
    b = rect(0, 0, W, 900, "#1c1410")
    r = R(81)
    for x in range(-40, W + 60, 70):
        b += path(f"M{x} 0 Q{x+34} 300 {x} 640 T{x} 900", "none", "#3a2a1c", 14) + path(f"M{x+35} 0 Q{x+1} 300 {x+35} 640 T{x+35} 900", "none", "#2e2216", 12)
    for y in range(80, 700, 110):
        b += path(f"M0 {y} Q400 {y+22} 800 {y} T1600 {y}", "none", "#4a3624", 12)
    b += vgrad(0, 700, W, 200, "#4a3a22", "#1a1208") + "".join(path(f"M{r.uniform(0,1600):.0f} {r.uniform(710,890):.0f} l{r.uniform(30,80):.0f} {r.uniform(-8,8):.0f}", "none", "#b09040", 3, op(.6)) for _ in range(60))
    b += rect(1100, 250, 280, 520, "#0a0c18") + glow(1240, 300, 400, "#9ab4e8", .3) + path("M1100 770 L900 900 L1380 900 L1380 770 Z", "#9ab4e8", op(.12)) + circ(1280, 340, 36, MOON)
    b += g(ell(0, 0, 70, 56, "#c89a8a") + ell(60, -4, 34, 28, "#d8aa9a") + circ(70, -8, 5, "#4a2a2a") + circ(60, -16, 6, "#3a1a1a") + path("M-30 -50 l-12 -30 l24 18 Z", "#c89a8a"), 270, 700, 1.0)
    b += khoma(520, 830, 1.15, -1, arm=[(30, 30), (50, 0)], arm2=[(-14, 30), (-30, 60)], extra="") + glow(870, 560, 200, "#ffe090", .3)
    b += old_woman(960, 830, 1.2, 1, arm=[(44, 20), (110, -10)], arm2=[(40, 30), (96, 10)])
    b += circ(1010, 570, 6, "#fff0a0") + circ(1032, 566, 6, "#fff0a0") + glow(1020, 568, 50, "#fff0a0", .7)
    return b + dark(.4)


def p09_witch_ride():
    b = sky(91, stars=80) + crescent(1260, 160, 60) + clouds(92, 200, 360, 3, "#0c1226", .6) + vgrad(0, 560, W, 340, "#162240", "#070b18")
    b += hill(580, "#0a1220", 93, 28) + "".join(path(f"M{x} 600 L{x-30} 600 L{x} 440 L{x+20} 600 Z", "#04070e") for x in range(1100, 1700, 40))
    b += path("M1050 600 C1150 570 1300 580 1600 560 L1600 700 L1000 700 Z", "#04070e") + tufts(94, 700, 890, 40, "#05080f")
    b += "".join(path(f"M{x} {y} l-120 -6", "none", "#c8d8ff", 3, op(.25)) for x, y in ((420, 700), (360, 740), (330, 800), (400, 640)))
    b += ell(780, 892, 170, 12, "#000", op(.45))
    b += rot(khoma(780, 860, 1.3, 1, arm=[(40, 50), (70, 100)], arm2=[(30, 60), (50, 130)]), 28, 780, 860)
    b += old_woman(800, 640, .85, 1, arm=[(30, 40), (70, 10)], arm2=[(20, 50), (50, 60)])
    b += line(840, 480, 700, 420, "#3a2418", 7) + path("M706 420 l-50 -22 l8 26 l-32 6 Z", "#5a4020")
    return b


def p10_moon_ride():
    b = sky(101, stars=70, h=420) + crescent(300, 130, 52) + vgrad(0, 420, W, 480, "#1c2c50", "#2e5a6a", "#9ab8a0")
    b += glow(900, 640, 520, "#fff0a0", .5) + circ(900, 640, 80, "#fff2b0") + glow(900, 640, 140, "#ffffff", .5)
    r = R(102)
    b += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(-14,14):.0f} {-r.uniform(30,70):.0f} {r.uniform(-10,10):.0f} {-r.uniform(60,120):.0f}", "none", "#4e8a5a", 4, op(.6)) for x, y in ((r.uniform(0, 1600), r.uniform(560, 900)) for _ in range(90)))
    for x, y in ((520, 800), (640, 830), (1200, 760), (1340, 820), (240, 760)):
        b += "".join(g(ell(0, -k * 14, 12, 18, "#6a98e8") + line(0, 0, 0, 24, "#2a5a40", 4), x + k * 22, y + k * 6, 1) for k in range(3))
    b += path("M980 600 C1040 560 1100 560 1130 610 C1090 610 1030 640 980 660 Z", "#e8f0f0", op(.9)) + circ(1100, 590, 22, "#e6d8d8") + path("M1100 590 C1160 600 1200 650 1180 720", "none", "#f4f0e0", 16, op(.8))
    b += path("M1180 720 C1230 750 1280 740 1300 700", "none", "#aee0e8", 10, op(.7)) + circ(1076, 590, 4, "#243040") + path("M1012 640 C1060 700 1120 690 1150 650", "none", "#fff", 5, op(.5))
    b += rot(khoma(420, 700, .76, 1, arm=[(30, 60), (50, 100)]), 20, 420, 700) + old_woman(372, 522, .64, 1) + "".join(ell(500 + k * 4, 706, 120 - k * 20, 10 + k * 3, "#9ad8ff", op(.18)) for k in range(3))
    return b + glow(900, 640, 700, "#9ad8ff", .12)


def p11_witch_beaten():
    b = vgrad(0, 0, W, 620, "#3a3a6a", "#a85a6a", "#f2b878", "#fadf9a") + glow(1250, 520, 500, "#fff0b0", .65)
    b += hill(560, "#4a4a6a", 111, 16) + vgrad(0, 600, W, 300, "#4a5a3a", "#1c2a1c")
    b += "".join(g(rect(-14, -140, 28, 140, "#e8e0cc") + path("M-26 -140 C-26 -200 26 -200 26 -140 Z", "#d8b050") + path("M0 -190 L0 -222", "none", "#d8b050", 5) + circ(0, -228, 6, "#d8b050"), x, 570, s) for x, s in ((1040, .7), (1180, 1.0), (1300, .62), (1400, .8)))
    b += rect(980, 560, 480, 14, "#b99a60", 0, op(.5)) + tufts(112, 700, 890, 50, "#243420")
    b += lying_girl(700, 800, 1.35, 1) + khoma(1180, 860, 1.12, -1, arm=[(10, 50), (-10, 100)], arm2=[(20, 40), (40, 60)]) + line(1060, 680, 1010, 840, "#3a2418", 12)
    return b


def p12_empty_bursa():
    b = room_wall("#4a3828", 620) + path("M0 0 L1600 0 L1600 130 L1000 40 L600 40 L0 130 Z", "#2a1c12")
    b += "".join(line(x, 0, x, 620, "#1c120a", 14) for x in (0, 400, 1200, 1600)) + path("M700 40 L880 40 L840 120 L740 120 Z", "#9ab0c8", op(.7))
    b += path("M700 120 L1000 900 L560 900 Z", "#fff0c0", op(.08))
    for x in (260, 560, 1040, 1340):
        b += rect(x - 150, 700, 300, 20, "#2a1a10") + rect(x - 140, 720, 14, 100, "#2a1a10") + rect(x + 126, 720, 14, 100, "#2a1a10")
    b += khoma(820, 860, 1.2, 1, arm=[(30, 40), (60, 20)], arm2=[(-20, 50), (-30, 90)], extra=g(path("M0 0 C30 30 50 80 20 120 L-20 120 C-40 80 -30 30 0 0 Z", "#8a7a5a") + path("M-20 120 l40 0", "none", "#3a2a1a", 5), 74, -170, .9)) + g(ell(0, 0, 36, 14, "#000"), 1200, 880, 1) + g(ell(0, -10, 14, 8, "#c0b090"), 400, 850, 1)
    return b + dark(.35)


def p14_rector_study():
    b = room_wall("#34261e", 640) + window(1130, 120, 260, 320, ("#202a48", "#3a4a70"), False, 5, "#4a2a3a", False) + icon_corner(250, 330, 1.5)
    b += rector(930, 905, 1.55, -1, arm=[(-40, 70), (-100, 90)], arm2=[(30, 60), (80, 40)])
    b += rect(520, 700, 780, 40, "#2a1a10") + rect(560, 740, 30, 160, "#2a1a10") + rect(1230, 740, 30, 160, "#2a1a10") + rect(540, 690, 720, 14, "#5a3a24")
    b += "".join(rect(700 + k * 8, 660 - k * 4, 140, 30, ("#6a2a2a", "#2a3a5a", "#5a4a2a")[k], 3) for k in range(3)) + candle(1020, 700, 1.1) + candle(640, 700, .9)
    b += "".join(line(1130 + k * 5, 660, 1160 + k * 9, 584, "#a8884a", 4) for k in range(-4, 5))
    b += khoma(300, 880, 1.25, 1, arm=[(30, 20), (60, -90)], arm2=[(-10, 60), (-14, 110)])
    return b + glow(1020, 620, 380, "#ffc873", .35) + dark(.5)


def p15_wagon():
    b = vgrad(0, 0, W, 560, "#7aa6d0", "#f4e8c4") + clouds(151, 80, 260, 4, "#ffffff", .8) + hill(520, "#6a8a60", 152) + vgrad(0, 540, W, 360, "#8a8a5a", "#4a4a30")
    b += rect(0, 380, 400, 190, "#cfc6aa") + path("M-20 380 L200 280 L420 380 Z", "#8a3a30") + rect(60, 420, 60, 90, "#2a1c14") + path("M60 420 Q90 390 120 420 Z", "#2a1c14") + rect(220, 430, 40, 80, "#2a1c14")
    b += tree(460, 580, 260, seed=15) + path("M0 760 C400 700 900 720 1600 760 L1600 900 L0 900 Z", "#b8985a")
    wag = rect(-300, -200, 600, 190, "#6a4a2c", 14) + path("M-320 -190 C-300 -330 300 -330 320 -190 Z", "#a89868") + "".join(path(f"M{x} -190 C{x} -300 {x} -300 {x+10} -320", "none", "#6a5a38", 6) for x in range(-240, 260, 80))
    wag += rect(-300, -112, 600, 8, "#00000040") + circ(-190, 0, 76, "#4a321e") + circ(210, 0, 76, "#4a321e") + circ(-190, 0, 26, "#1c120a") + circ(210, 0, 26, "#1c120a") + "".join(line(-190, 0, -190 + 70 * math.cos(a), 70 * math.sin(a), "#2a1a10", 6) + line(210, 0, 210 + 70 * math.cos(a), 70 * math.sin(a), "#2a1a10", 6) for a in (0, 1.05, 2.1, 3.15, 4.2, 5.25))
    b += g(wag, 780, 800, 1.1) + horse(1330, 800, .85, -1, "#4a3020") + horse(1160, 790, .8, -1, "#7a5a3a")
    for k, (x, c) in enumerate(((560, "#2f4a6a"), (660, "#7a3a2a"), (760, "#3d5a3a"), (870, "#6a2a4a"), (980, "#4a5a7a"))):
        b += cossack(x, 640, .6, 1, coat=c, hair="#bdb8ae" if k % 2 else "#2a2018", moust="#c9c4b8" if k % 2 else "#2a2018")
    b += khoma(830, 640, .6, 1, arm=[(20, 40), (40, 10)])
    return b


def p16_dorosh_asks():
    b = room_wall("#4a3424", 600) + "".join(rect(x, 80, 8, 520, "#2a1a10") for x in (0, 800, 1592)) + rect(0, 80, W, 14, "#2a1a10")
    b += window(1240, 150, 200, 240, ("#202a48", "#3a4a70"), False, 6, None, False) + "".join(g(ell(0, 0, 80, 100, "#5a3a20") + rect(-80, -40, 160, 6, "#2a1a10") + rect(-80, 20, 160, 6, "#2a1a10"), x, y, .9) for x, y in ((140, 560), (300, 600)))
    b += path("M320 720 L1280 720 L1330 760 L270 760 Z", "#6a4a2c") + rect(360, 760, 30, 140, "#4a321e") + rect(1210, 760, 30, 140, "#4a321e")
    b += "".join(g(path("M-20 -40 L20 -40 L16 0 L-16 0 Z", "#a8683a") + ell(0, -40, 20, 6, "#4a2a14"), x, 720, 1) for x in (480, 640, 800, 960, 1120)) + g("".join(path(f"M{k*30-30} 0 C{k*30-24} -16 {k*30-6} -16 {k*30} 0", "none", "#d8b090", 14) for k in range(3)), 800, 700, 1)
    b += cossack(430, 640, 1.0, 1, coat="#7a3a2a", arm=[(40, 40), (70, 10)]) + cossack(1180, 640, 1.0, -1, coat="#3d5a3a") + cossack(1000, 640, 1.0, -1, coat="#2f4a6a", hair="#2a2018", moust="#2a2018")
    b += cossack(630, 640, 1.0, 1, coat="#6a2a4a", hair="#bdb8ae", arm=[(30, 40), (46, 10)], extra="")
    b += khoma(820, 650, 1.0, 1, arm=[(30, 30), (60, 60)], extra="")
    b += glow(800, 600, 500, "#ffc873", .25)
    return b + dark(.4)


def p17_night_arrival():
    b = sky(171, stars=100) + clouds(172, 180, 320, 4) + vgrad(0, 560, W, 340, "#10162a", "#05070f")
    b += path("M700 600 L700 460 L880 380 L1060 380 L1240 460 L1240 600 Z", "#0a0a14") + path("M780 400 L760 330 L840 380 Z M1160 400 L1180 330 L1100 380 Z", "#0a0a14") + rect(950, 330, 40, 80, "#0a0a14") + circ(970, 330, 18, "#0a0a14")
    b += "".join(rect(x, 600, 14, 120, "#0a0a14") for x in (700, 760, 820, 880, 940, 1000, 1060, 1120, 1180, 1226)) + rect(700, 600, 540, 12, "#0a0a14")
    b += g(path("M0 0 C-10 -40 20 -80 40 -76 C50 -90 80 -90 90 -70 L120 -60 L114 -40 C100 -10 60 0 40 0 Z", "#0a0a14") + circ(88, -72, 2.6, "#ffe0a0"), 1370, 800, 1.1) + g(path("M0 0 C-10 -40 20 -80 40 -76 C50 -90 80 -90 90 -70 L120 -60 L114 -40 C100 -10 60 0 40 0 Z", "#0a0a14"), 360, 840, .8, -1)
    wag = rect(-300, -200, 600, 190, "#2a1c12", 14) + path("M-320 -190 C-300 -330 300 -330 320 -190 Z", "#3a3020") + circ(-190, 0, 76, "#1c120a") + circ(210, 0, 76, "#1c120a")
    b += g(wag, 520, 800, .8) + horse(900, 840, .7, -1, "#1a1210") + "".join(circ(x, 640, 3, "#ffd88a") for x in (740, 1190))
    b += khoma(1050, 860, .96, -1, arm=[(30, 30), (50, -40)], arm2=[(10, 60), (20, 110)]) + glow(780, 440, 140, "#ffc873", .3)
    return b + clouds(173, 700, 800, 2, "#0a0e1c", .5)


def p18_manor_yard():
    b = vgrad(0, 0, W, 520, "#8aaedc", "#f4ead0") + clouds(181, 80, 240, 4, "#ffffff", .85) + path("M900 0 L1600 0 L1600 700 L1060 700 C1100 500 1000 220 900 0 Z", "#a4885a", op(.0))
    b += path("M1000 100 C1100 60 1300 80 1600 40 L1600 620 L1040 620 C1060 500 1020 260 1000 100 Z", "#a07850") + "".join(path(f"M{1060+k*60} 180 q{k%2*14-7} 200 {k*8-20} 430", "none", "#7a5a38", 6, op(.6)) for k in range(8))
    b += "".join(line(1060 + k * 60, 100 + (k % 3) * 8, 1070 + k * 60, 70, "#4a5a2a", 3) for k in range(9)) + hut(1330, 480, .46, "#cfc6aa", False) + g(tree(0, 0, 150, seed=3), 1240, 450, 1)
    b += vgrad(0, 560, W, 340, "#7a9a50", "#4a6a38") + path("M120 900 L560 560 L1000 560 L1400 900 Z", "#c8aa70", op(.7)) + "".join(g(rect(-14, -50, 28, 50, "#c9b88a") + path("M-24 -50 L0 -104 L24 -50 Z", "#9a7a3c"), x, 600, s) for x, s in ((90, .9), (200, 1.1)))
    b += rect(450, 360, 560, 190, "#d6cbb0") + path("M420 370 L520 260 L940 260 L1040 370 Z", THATCH) + path("M690 260 L730 120 L770 260 Z", "#e9d9a0") + path("M700 250 L730 150 L760 250 Z", "#e9d9a0") + rect(716, 190, 28, 20, "#4a6a9a")
    b += "".join(rect(x, 330, 22, 26, "#3a4a6a") for x in (510, 590, 660, 790, 860, 930)) + rect(670, 400, 120, 150, "#3a281c") + rect(660, 390, 140, 16, "#3a281c")
    b += "".join(path(f"M{x} 300 l10 -10 l10 10 l-10 10 Z", "#c14a3a") for x in (560, 910)) + ell(730, 330, 40, 6, "#c14a3a", op(.8))
    b += g(path("M-110 0 L0 -130 L110 0 Z", "#cfc3a4") + rect(-24, -60, 40, 60, "#3a281c") + g(ell(0, -80, 22, 28, "#d8c8a0"), 0, 0, 0), 280, 640, 1.0) + g(path("M-110 0 L0 -130 L110 0 Z", "#cfc3a4") + rect(-24, -60, 40, 60, "#3a281c"), 1210, 640, 1.0)
    b += g(circ(0, -70, 20, "#c14a3a") + rect(-8, -50, 16, 50, "#6a4a22"), 230, 600, 1) + tree(1090, 560, 340, trunk="#3a2a1a", seed=4) + g(path("M-14 0 L14 0 L10 -190 Q0 -230 -10 -190 Z", "#8a6a3a") + "".join(line(0, -200, 70 * math.cos(a), -200 + 70 * math.sin(a), "#c9b070", 7) for a in (0, 1.6, 3.2, 4.8)), 1500, 580, 1.1)
    b += g(rect(-60, -24, 120, 24, "#2a2a30", 4) + circ(-40, 0, 26, "#3a2a1a") + path("M20 -20 L120 -34 L120 -16 L20 -4 Z", "#1c1c22"), 420, 840, 1) + g(rect(-60, -24, 120, 24, "#2a2a30", 4) + circ(-40, 0, 26, "#3a2a1a") + path("M20 -20 L120 -34 L120 -16 L20 -4 Z", "#1c1c22"), 1150, 850, 1, -1)
    b += cossack(800, 690, .5, 1, coat="#7a3a2a") + cossack(960, 760, .5, -1, coat="#3d5a3a") + woman(640, 770, .48, 1, "#a8484a", "#7a4a3a", "scarf") + khoma(1280, 880, .6, -1, arm=[(20, 40), (36, 20)])
    b += g(ell(0, 0, 40, 8, "#000"), 800, 700, 1, 1, op(.0))
    return b


def p18b_hill_view():
    b = vgrad(0, 0, W, 480, "#6a9ad0", "#f4e4b4") + clouds(191, 120, 300, 4, "#ffffff", .7) + path("M0 330 C200 300 300 330 520 310 C800 290 1000 320 1600 290 L1600 480 L0 480 Z", "#6a8aa8", op(.6))
    b += vgrad(0, 430, W, 470, "#7aaa60", "#3a6a38") + path("M620 440 C800 420 1100 450 1600 420 L1600 460 C1200 480 900 470 620 450 Z", "#3a6aa0", op(.8)) + path("M0 460 C500 450 1100 480 1600 450", "none", "#2a5a98", 8, op(.6))
    for k, x in enumerate(range(80, 1560, 150)):
        b += hut(x + (k % 2) * 40, 440 + (k % 3) * 8, .12, "#e6e0cc", False) + ell(x, 436, 36, 14, "#4a7a48", op(.8))
    b += "".join(g(ell(0, 0, 90, 20, "#3a5a30", op(.6)), x, y, 1) for x, y in ((300, 560), (900, 600), (1300, 540)))
    b += path("M0 680 C400 620 900 640 1600 700 L1600 900 L0 900 Z", "#4a7a3a") + tufts(192, 700, 890, 60, "#2a5a24")
    b += khoma(470, 900, 1.5, 1, arm=[(30, 30), (60, 0)], extra=pipe_()) + cossack(1140, 900, 1.4, -1, coat="#6a2a4a", arm=[(-30, 30), (-70, 10)])
    return b + glow(900, 220, 500, "#fff0c0", .25)


def p19_centurion_hall():
    b = room_wall("#46362a", 620) + icon_corner(240, 360, 1.9) + window(1190, 150, 240, 300, ("#a8b8d0", "#d8dcd8"), False, 7, "#6a2a3a", False)
    b += ell(840, 900, 600, 40, "#6a2a2c", op(.8)) + centurion(900, 905, 1.55, -1, sit=True, seat="#3a2616", arm=[(-20, 80), (-60, 60)], arm2=[(-10, 70), (-50, 50)])
    b += rect(560, 690, 600, 36, "#3a2616") + rect(600, 726, 28, 180, "#3a2616") + rect(1090, 726, 28, 180, "#3a2616") + rect(520, 680, 680, 14, "#5a3a22")
    b += g(rect(-30, -14, 60, 28, "#c9a24a", 6) + circ(0, -28, 14, "#c9a24a"), 1060, 690, 1) + candle(700, 690, 1.0)
    b += cossack(260, 900, 1.3, 1, coat="#3d5a3a", arm=[(20, 50), (30, 100)]) + khoma(420, 900, 1.3, 1, arm=[(10, 60), (6, 108)])
    return b + glow(840, 400, 520, "#ffc873", .15) + dark(.45)


def p20_dead_girl_room():
    b = room_wall("#3a2c22", 600) + rect(0, 600, W, 300, "#7a2230") + "".join(line(800 + (x - 800) * .5, 600, x, H, "#00000040", 3) for x in range(-600, 2300, 150)) + icon_corner(800, 280, 2.2)
    b += g(rect(-300, -20, 600, 200, "#241810") + path("M-300 -20 L300 -20 L270 -120 L-270 -120 Z", "#2a3c7a") + path("M-300 -20 L300 -20", "none", GOLD, 8) + "".join(path(f"M{x} -20 l0 36", "none", GOLD, 5) for x in range(-290, 300, 40)), 760, 740, 1.0)
    b += lying_girl(760, 640, 1.2, 1) + "".join(g(rect(-8, -190, 16, 190, "#f4efe2") + ell(0, -190, 12, 5, "#e8e0cc") + path("M0 -226 C16 -204 10 -194 0 -190 C-10 -194 -14 -206 0 -226 Z", "#ffd04a") + glow(0, -200, 120, "#ffd27a", .6) + "".join(circ(k * 7 - 14, -110 + (k % 2) * 12, 8, "#c14a3a") for k in range(5)) + "".join(circ(k * 7 - 14, -60 + (k % 2) * 14, 8, "#c14a3a") for k in range(5)), x, y, s) for x, y, s in ((380, 760, 1.0), (1160, 760, 1.0), (300, 620, .5)))
    b += centurion(1340, 900, 1.5, -1, sit=False, arm=[(-30, 80), (-20, 130)], arm2=[(-10, 60), (-30, 20)]) + book_stand(280, 900, 1.2) + khoma(450, 900, 1.2, 1, arm=[(30, 30), (70, -30)], arm2=[(10, 60), (20, 110)])
    return b + dark(.45)


def p21_procession():
    b = vgrad(0, 0, W, 600, "#3a2a5a", "#c05a4a", "#f2a860") + glow(1200, 560, 600, "#ffcf7a", .5) + circ(1200, 580, 70, "#ffd890") + clouds(211, 200, 360, 4, "#5a2a4a", .7)
    b += hill(580, "#2a2438", 212) + vgrad(0, 600, W, 300, "#3a3a28", "#14140c") + path("M0 760 C500 700 900 690 1280 680 L1600 700 L1600 900 L0 900 Z", "#5a4a30", op(.7))
    b += church_ext(1300, 700, 1.15, True) + tree(960, 700, 320, trunk="#1c140f", leaf=("#1c2a1a", "#243822"), seed=5) + willow(1540, 760, 250, "#1c2a1c", 6)
    b += g(coffin(0, 0, 1.0), 640, 620, 1) if False else ""
    pall = path("M-270 -10 L-200 -80 L280 -80 L350 -10 L300 36 L-230 36 Z", "#16100d") + path("M-200 -80 L280 -80 L350 -10 L-270 -10 Z", "#241a14") + path("M20 -70 v70 M-12 -48 h64", "none", GOLD, 7)
    b += centurion(360, 880, 1.15, 1, arm=[(30, 60), (80, 10)]) + g(pall, 760, 540, .78)
    for x, c, s in ((580, "#7a3a2a", 1.0), (700, "#2f4a6a", 1.0), (860, "#3d5a3a", 1.0)):
        b += cossack(x, 880 + (s - 1) * 100, 1.0, 1, coat=c, hair="#2a2018", moust="#2a2018", arm=[(20, -30), (36, -150)])
    b += khoma(1000, 890, 1.0, 1, arm=[(20, -30), (46, -150)], arm2=[(-8, 40), (0, 70)])
    return b


def p22_kitchen_supper():
    b = sky(221, ("#0a1022", "#1a2448", "#3a3a60"), 60, h=520) + hill(540, "#0c1420", 222)
    b += vgrad(0, 540, W, 360, "#2a2418", "#0a0806") + rect(980, 220, 540, 400, "#cfc6aa") + path("M940 230 L1250 100 L1560 230 Z", THATCH) + rect(1100, 330, 80, 100, "#ffc873") + glow(1140, 380, 160, "#ffc873", .55) + rect(1290, 400, 120, 220, "#3a281c") + glow(1350, 500, 220, "#ffb050", .4)
    b += poplar(900, 600, 340) + poplar(1580, 640, 380)
    b += g(ell(0, 0, 80, 24, "#6a4a30") + path("M-70 0 C-70 -70 70 -70 70 0 Z", "#1a1a1e") + "".join(ell(k * 24 - 40, -56, 20, 12, "#f0e6c8") for k in range(4)) + glow(0, -60, 100, "#ffb050", .3), 720, 780, 1.3)
    for k, (x, c, f) in enumerate(((300, "#7a3a2a", 1), (440, "#2f4a6a", 1), (580, "#3d5a3a", 1), (900, "#6a2a4a", -1), (1040, "#4a5a7a", -1), (160, "#7a5a3a", 1))):
        b += cossack(x, 800 + (k % 2) * 50, .88, f, coat=c, hair="#2a2018" if k % 2 else "#bdb8ae", moust="#2a2018" if k % 2 else "#c9c4b8", sit=False)
    b += khoma(760, 880, 1.0, 1, arm=[(20, 30), (50, 60)]) + woman(1220, 640, 1.0, -1, "#a8484a", "#c14a3a", "scarf", arm=[(-30, 80), (-50, 110)])
    b += g(shadow_beast(0, 0, 1, 1), 50, 100, 0)
    return b + dark(.4)


def p22b_circle():
    b = vgrad(0, 0, W, 900, "#080a14", "#0e1224") + glow(800, 700, 900, "#ffb050", .38)
    b += ell(800, 800, 460, 80, "#241810") + ell(800, 796, 420, 66, "#3a2818")
    b += "".join(circ(x, y, 3, "#ffb050", op(.8)) for x, y in ((720, 560), (860, 540), (790, 500), (910, 600), (650, 520), (950, 470)))
    for k, (x, y, c, f, s) in enumerate(((250, 800, "#7a3a2a", 1, 1.3), (1350, 800, "#2f4a6a", -1, 1.3), (470, 700, "#3d5a3a", 1, 1.15), (1130, 700, "#6a2a4a", -1, 1.15), (110, 700, "#4a5a7a", 1, 1.0), (1490, 700, "#7a5a3a", -1, 1.0))):
        b += cossack(x, y + 100, s, f, coat=c, hair="#2a2018" if k % 2 else "#bdb8ae", moust="#2a2018" if k % 2 else "#c9c4b8", arm=[(30, 60), (60, 70)] if k % 2 else [(20, 50), (24, 100)])
    b += khoma(800, 800, 1.1, 1, arm=[(30, 50), (50, 90)])
    b += g(ell(0, 0, 80, 24, "#6a4a30") + path("M-70 0 C-70 -70 70 -70 70 0 Z", "#1a1a1e") + "".join(ell(k * 24 - 40, -56, 20, 12, "#f0e6c8") for k in range(4)) + glow(0, -60, 220, "#ffb050", .6), 800, 860, 1.7)
    return b + dark(.55)


def p23_spirid_mikita():
    b = sky(231, stars=90, moon=(1250, 190, 74)) + clouds(232, 220, 380, 4) + hill(560, "#0e1824", 233) + vgrad(0, 580, W, 320, "#1a2a24", "#06100c")
    b += tufts(234, 640, 890, 70, "#0a1814") + willow(160, 700, 300, "#0a1a14", 235) + willow(1500, 700, 260, "#0a1a14", 236)
    b += glow(700, 560, 360, "#cfe0ff", .18) + girl(690, 745, 1.15, 1, arm=[(30, 20), (90, -20)], arm2=[(10, 40), (50, 60)])
    b += g(ell(0, -80, 150, 54, "#4a3424") + limb("M-110 -60 L-130 0", "#3a2a1c", 30) + limb("M-60 -50 L-70 0", "#3a2a1c", 30) + limb("M80 -60 L110 0", "#3a2a1c", 30) + limb("M120 -66 L150 0", "#3a2a1c", 30) + circ(172, -108, 36, "#e0b090") + path("M144 -130 C150 -158 196 -156 204 -126 C188 -134 162 -132 144 -130 Z", "#2a1a10") + circ(184, -112, 3.4, INK), 650, 860, 1.25)
    b += "".join(path(f"M{x} {y} l-110 -8", "none", "#c8d8ff", 3, op(.25)) for x, y in ((460, 760), (420, 810), (380, 860)))
    b += "".join(g(path("M0 0 C-10 -34 20 -66 40 -60 C50 -74 80 -74 88 -56 L116 -48 L110 -30 C96 -4 56 0 40 0 Z", "#05070e"), x, y, s, f) for x, y, s, f in ((1150, 800, .8, -1), (1300, 770, .6, -1), (1420, 830, .7, -1)))
    return b


def p24_sheptunikha():
    b = rect(0, 0, W, 900, "#1a1410")
    for x in range(0, W + 120, 120):
        b += rect(x, 0, 6, 700, "#2a1e14", 0, op(.7)) + rect(x + 60, 0, 4, 700, "#241a12", 0, op(.7))
    b += vgrad(0, 700, W, 200, "#3a2a1a", "#0e0a06") + rect(0, 690, W, 12, "#00000050") + rect(1100, 120, 220, 340, "#0a0e20") + glow(1210, 300, 400, "#8aa8e0", .25) + line(1210, 120, 1210, 460, "#2a1a10", 10) + line(1100, 290, 1320, 290, "#2a1a10", 10)
    # the great shadow on the wall: a tall slender silhouette bending over the cradle, two cold eyes
    b += path("M180 700 C150 560 190 380 260 300 C300 250 380 240 420 290 C470 340 500 420 520 500 C560 560 520 640 480 700 Z", "#06050a", op(.8)) + circ(300, 300, 5, "#cfe6ff") + circ(340, 296, 5, "#cfe6ff") + glow(320, 298, 60, "#cfe6ff", .3)
    b += path("M260 300 C200 280 160 330 170 420", "none", "#06050a", 18, op(.8)) + path("M400 330 C470 340 560 380 600 440", "none", "#06050a", 18, op(.8))
    b += line(700, 0, 700, 360, "#8a6a40", 4) + line(900, 0, 900, 360, "#8a6a40", 4) + path("M660 360 L940 360 L920 420 C860 460 740 460 680 420 Z", "#6a4a2c") + path("M680 380 C740 350 860 350 920 380 L910 416 C860 440 750 440 690 416 Z", "#d8d0c0") + circ(800, 372, 24, "#e8c8b0")
    b += girl(560, 890, 1.55, 1, dress="#3a4a8a", arm=[(50, 40), (130, 20)], arm2=[(30, 50), (100, 40)], tilt=18, extra=circ(17, -294, 6, "#e8f0ff") + glow(17, -294, 30, "#cfe6ff", .8)) + glow(560, 560, 300, "#6a80ff", .28)
    b += woman(1380, 890, 1.2, -1, "#8a6a5a", "#7a4a3a", "scarf", arm=[(-24, 40), (-52, 20)], extra=g(line(0, 0, -10, -170, "#3a3a44", 7), -20, -240, 1))
    return b + dark(.5)


def p25_church_door():
    b = sky(251, stars=100) + clouds(252, 190, 330, 3) + vgrad(0, 640, W, 260, "#10182c", "#04060c") + hill(650, "#0a1020", 253, 14)
    b += church_ext(780, 700, 2.05, True, "#1e1612") + stairs(780, 750, 5, 220, 20, "#241a12")
    b += "".join(g(rect(-8, -50, 16, 34, "#ffd27a") + glow(0, -36, 60, "#ffd27a", .8) + line(0, -66, 0, -50, "#2a1c10", 5), x, y, 1) for x, y in ((300, 760), (1280, 790)))
    b += cossack(300, 880, 1.2, -1, coat="#7a3a2a", hair="#bdb8ae", arm=[(20, 30), (30, 80)]) + cossack(1280, 900, 1.2, -1, coat="#3d5a3a", arm=[(20, 20), (30, 70)]) + cossack(1420, 880, 1.2, -1, coat="#2f4a6a", hair="#2a2018", moust="#2a2018") + khoma(780, 690, 1.0, 1, arm=[(10, 60), (6, 108)])
    b += tufts(254, 820, 890, 40, "#050810")
    return b + dark(.4)


def candle_banks(xs, ys, s=.8):
    return "".join(candle(x, y, s) for x, y in zip(xs, ys))


def p26_church_interior():
    b = church_wall() + iconostasis(420, 130, 760, 440, .75) + glow(800, 400, 900, "#ffc873", .18)
    b += g(path("M-340 0 L-300 -60 L300 -60 L340 0 Z", "#16100d") + path("M-300 -60 L300 -60 L330 -4 L-330 -4 Z", "#241a14") + path("M0 -54 v42 M-22 -34 h44", "none", GOLD, 6), 800, 800, 1.05)
    b += candle_banks((470, 560, 1040, 1130, 360, 1240, 620, 980), (560, 560, 560, 560, 610, 610, 800, 800), .9) + "".join(candle(x, 720 + (k % 2) * 40, .7) for k, x in enumerate((140, 220, 1380, 1460)))
    b += khoma(300, 880, 1.2, 1, arm=[(20, -20), (50, -90)], arm2=[(-10, 40), (-14, 92)]) + glow(1420, 640, 340, "#ffc873", .25)
    b += g(line(0, 0, 0, -20, "#000", 1), 0, 0, 1) + "".join(path(f"M{x} 130 q20 {110} 0 {200}", "none", "#00000030", 10) for x in (200, 1400))
    return b + dark(.5)


def p27_corpse_walks():
    b = church_wall() + iconostasis(300, 100, 1000, 320, .5) + glow(800, 700, 1000, "#ffc873", .18)
    b += chalk_circle(380, 840, 190) + book_stand(380, 790, 1.1) + khoma(360, 820, 1.2, 1, arm=[(30, -30), (66, -100)], arm2=[(10, 40), (20, 90)]) + coffin(1180, 840, .9, 0)
    b += girl(840, 860, 1.5, -1, dress="#cfd8e8", arm=[(-30, 20), (-100, -30)], arm2=[(-30, 40), (-100, 20)]) + glow(840, 640, 300, "#9ab8ff", .35)
    b += candle_banks((200, 620, 1060, 1420, 1500), (700, 640, 640, 700, 800), 1.0)
    return b + dark(.5)


def p28_coffin_flies():
    b = church_wall() + iconostasis(200, 100, 1200, 300, .45) + glow(800, 400, 1000, "#ffc873", .15)
    b += chalk_circle(800, 860, 220) + book_stand(800, 810, 1.1) + khoma(780, 850, 1.3, 1, arm=[(30, -30), (66, -100)], arm2=[(10, 40), (20, 90)])
    b += coffin(1000, 420, 1.15, -18) + "".join(path(f"M{x} {y} q-60 20 -140 10", "none", "#ffffff", 5, op(.12)) for x, y in ((1300, 440), (1280, 500), (1250, 380)))
    b += coffin(400, 520, .6, 24) + g("", 0, 0)
    b += candle_banks((120, 1480, 1400, 220), (700, 760, 640, 790), 1.0)
    return b + dark(.5)


def p29_game_yard():
    b = vgrad(0, 0, W, 520, "#7aa6d0", "#f4e8c4") + clouds(291, 90, 260, 4, "#ffffff", .8) + hill(500, "#6a8a60", 292) + vgrad(0, 520, W, 380, "#8a9a58", "#4a6a38")
    b += hut(1280, 560, .7, "#d6cdb4", False) + tree(180, 560, 300, seed=2) + rect(700, 800, 8, 8, "#000", 0, op(0))
    b += g(ell(0, 0, 120, 16, "#000", op(.2)), 640, 800, 1) + khalyava(0, 0, 0, 1)
    b += man(560, 800, 1.1, 1, coat="#6a4a2a", hair=BROWN, style="short", wide=1.4, arm=[(30, 80), (50, 140)], arm2=[(20, 80), (40, 140)], tilt=0) if False else ""
    # a man on all fours with another riding him
    b += g(ell(0, -80, 80, 36, "#6a4a2a") + limb("M-60 -50 L-70 0", "#2c2a38", 22) + limb("M60 -50 L70 0", "#2c2a38", 22) + circ(92, -90, 22, SKIN2) + path("M74 -104 C80 -126 108 -122 112 -100 C100 -108 86 -108 74 -104 Z", "#2a1a10"), 540, 800, 1.1)
    b += cossack(560, 700, .6, 1, coat="#7a3a2a", arm=[(20, 50), (24, 100)], sit=False)
    b += g(ell(0, -60, 36, 20, "#c8a060") + limb("M-20 -50 L-24 0", "#2c2a38", 14) + limb("M20 -50 L24 0", "#2c2a38", 14) + circ(46, -62, 14, SKIN2), 900, 810, 1.1)
    b += cossack(900, 660, .7, 1, coat="#2f4a6a", hair="#2a2018", moust="#2a2018", arm=[(30, -30), (50, -90)], arm2=[(-10, -30), (-30, -80)])
    for x, c, f in ((1200, "#3d5a3a", -1), (1100, "#6a2a4a", -1), (360, "#4a5a7a", 1), (260, "#7a5a3a", 1)):
        b += man(x, 850 + (x % 50), 1.0, f, coat=c, hair=BROWN, style="short", arm=[(24, -30), (40, -90)])
    b += khoma(780, 890, 1.0, 1, arm=[(10, 60), (6, 108)]) + g(line(0, 0, 0, 0, "#000", 0), 0, 0)
    return b


def p30_second_night():
    b = church_wall() + iconostasis(500, 90, 600, 340, .35)
    for x in (130, 1330):
        b += rect(x, 150, 140, 280, "#0a0f22", 6) + glow(x + 70, 280, 260, "#7a8ad0", .25) + line(x + 70, 150, x + 70, 430, "#3a2a1c", 8) + line(x, 290, x + 140, 290, "#3a2a1c", 8)
        b += shadow_beast(x + 70, 330, .9, 1 if x < 600 else -1, "#03040a") + claw(x + 20, 430, .8, 1) + claw(x + 120, 430, .8, -1)
    b += glow(800, 700, 800, "#ffc873", .12) + chalk_circle(400, 860, 200) + book_stand(400, 810, 1.05) + khoma(380, 840, 1.2, 1, arm=[(30, -30), (66, -100)], arm2=[(10, 40), (20, 90)], extra="")
    b += girl(930, 860, 1.5, -1, dress="#cfd8e8", arm=[(-30, 20), (-110, -20)], arm2=[(-30, 40), (-110, 20)]) + glow(930, 640, 300, "#9ab8ff", .3) + coffin(1300, 850, .7)
    b += candle_banks((200, 640, 1160, 1500), (700, 660, 660, 720), 1.0)
    return b + dark(.55)


def p31_grey_hair():
    b = room_wall("#3a2a20", 620) + g(path("M0 0 L220 -30 L180 280 Z", "#bcc8d0") + path("M20 -6 L200 -34 L172 250 Z", "#dce6ec", op(.5)) + "".join(circ(x, y, 3, "#2a2a2a", op(.6)) for x, y in ((100, 90), (140, 60), (70, 160))), 1050, 230, 1.6) + "".join(circ(1050 + k * 44, 650, 18, ("#7a8ad8", "#e8a0c0", "#d8b040", "#7a8ad8", "#e8a0c0")[k % 5]) for k in range(7))
    b += rect(900, 700, 480, 200, "#4a321e") + rect(0, 0, 0, 0, "#000")
    b += khoma(1170, 860, 1.7, -1, arm=[(20, 40), (40, 0)], arm2=[(0, 60), (-14, 90)]) + circ(1076, 460, 3, "#fff")
    b += g(path("M-30 -60 C-34 -110 34 -110 30 -60 Z", "#e6e2dc", op(.0)), 0, 0, 1)
    b += woman(360, 880, 1.2, 1, "#a8484a", "#c14a3a", "scarf", arm=[(20, 50), (30, 20)]) + cossack(560, 880, 1.2, 1, coat="#6a2a4a", arm=[(20, 50), (10, 10)]) + cossack(740, 880, 1.2, 1, coat="#2f4a6a", hair="#2a2018", moust="#2a2018")
    b += rect(0, 0, 0, 0, "#000") + glow(1100, 460, 300, "#ffe0a0", .2)
    return b + dark(.45)


def p32_centurion_threat():
    b = room_wall("#46362a", 620) + icon_corner(250, 360, 1.9) + rect(1200, 120, 200, 400, "#1a1208") + "".join(g(shadow_beast(0, 0, 1, 1, "#05040a", False), 0, 0, 0))
    b += ell(800, 900, 700, 40, "#6a2a2c", op(.7)) + centurion(1000, 900, 2.0, -1, arm=[(-30, 80), (-80, 40)], arm2=[(-10, 60), (-60, 10)]) + glow(1000, 420, 520, "#ffc873", .15)
    b += khoma(330, 900, 1.5, 1, arm=[(10, 60), (6, 108)], extra="")
    b += "".join(g(man(0, 0, 1.0, -1, coat="#05040a", trousers="#05040a", hair="#05040a", style="short", arm=[(-24, -40), (-30, -110)], shirt="#05040a") , 1340 + k * 60, 900 - k * 30, 1.2 - k * .1) for k in range(3))
    return b + dark(.5)


def p34_garden_escape():
    b = vgrad(0, 0, W, 420, "#7aaad8", "#f0e6c0") + clouds(341, 80, 240, 3, "#ffffff", .8) + vgrad(0, 400, W, 500, "#4a7a38", "#1c3a1c")
    r = R(342)
    for k in range(18):
        b += tree(r.uniform(-60, 1660), r.uniform(560, 700), r.uniform(220, 360), "#2a1c12", ("#2c5a2c", "#3a6a34", "#244a28", "#4a7a3c"), seed=k)
    b += "".join(path(f"M{r.uniform(0,1600):.0f} {r.uniform(540,860):.0f} q30 -60 70 -30 q10 30 -40 40 Z", "#c83a4a" if k % 5 == 0 else "#6a8a3a", op(.8)) for k in range(30))
    b += "".join(line(x, 600, x, 800, "#3a281c", 10) + path(f"M{x-6} 600 l6 -16 l6 16 Z", "#3a281c") for x in range(1000, 1600, 34)) + line(1000, 690, 1600, 690, "#3a281c", 7)
    b += "".join(path(f"M{x} 560 C{x+30} 640 {x-30} 700 {x+10} 780", "none", "#5a8a3a", 6) + circ(x + 10, 780, 8, "#e8a0c0") for x in range(1000, 1600, 90))
    b += "".join(g(ell(0, 0, 30, 60, "#5a7a30") + ell(10, -20, 16, 12, "#c06a8a"), x, y, 1.2) for x, y in ((250, 800), (440, 840), (1500, 850)))
    b += tufts(343, 820, 890, 40, "#1c3a1c") + khoma(1060, 840, 1.4, -1, arm=[(30, 20), (60, -30)], arm2=[(-10, 60), (-30, 100)], extra="") + g(cossack(0, 0, 1.0, 1, coat="#6a2a4a"), 120, 900, 0)
    b += g(man(0, 0, 1.0, 1, coat="#3a4a2a", hair="#bdb8ae", style="short", sit=False), 0, 0, 0)
    return b


def p35_spring_yavtukh():
    b = vgrad(0, 0, W, 520, "#7aaad8", "#f0e6c0") + vgrad(0, 400, W, 500, "#4a7a38", "#223e22") + willow(300, 620, 480, "#2a5a30", 351) + willow(1380, 600, 440, "#2a5a30", 352)
    b += ell(760, 780, 340, 70, "#9ad0f0") + ell(760, 776, 310, 54, "#cfeeff") + ell(700, 770, 150, 20, "#ffffff", op(.5)) + path("M520 760 C700 740 900 740 1060 760", "none", "#ffffff", 4, op(.5))
    b += tufts(353, 800, 890, 50, "#1c3a1c") + khoma(540, 860, 1.4, 1, tilt=0, arm=[(40, 90), (70, 150)], arm2=[(10, 80), (40, 150)])
    b += cossack(1060, 900, 1.8, -1, coat="#7a3a2a", arm=[(-30, 40), (-60, -10)], arm2=[(-10, 50), (-30, 100)]) + glow(1060, 520, 300, "#ffe8a0", .1)
    return b


def p36_tropak():
    b = vgrad(0, 0, W, 560, "#2a2a52", "#d07a5a", "#f4b878") + glow(300, 540, 500, "#ffcf7a", .45) + hill(560, "#2a2a3a", 361) + vgrad(0, 560, W, 340, "#6a5a38", "#2a2216")
    b += hut(1280, 600, .8, "#c6bea8") + rect(80, 300, 300, 300, "#8a6a3a") + path("M50 300 L230 190 L410 300 Z", "#5a4020") + ell(800, 880, 380, 40, "#00000030")
    for k, (x, c, f) in enumerate(((330, "#7a3a2a", 1), (440, "#2f4a6a", 1), (1180, "#3d5a3a", -1), (1060, "#6a2a4a", -1), (230, "#4a5a7a", 1), (1300, "#7a5a3a", -1))):
        b += cossack(x, 780 + (k % 3) * 40, .86, f, coat=c, hair="#2a2018" if k % 2 else "#bdb8ae", moust="#2a2018" if k % 2 else "#c9c4b8", arm=[(24, -30), (40, -100)] if k % 2 else None)
    b += khoma(780, 880, 1.45, 1, arm=[(50, 40), (90, 10)], arm2=[(-50, 40), (-90, 10)], extra="") + "".join(path(f"M{x} {y} q-30 10 -60 0", "none", "#ffe0a0", 5, op(.4)) for x, y in ((640, 780), (620, 820), (950, 790)))
    b += g(rect(-12, -50, 24, 50, "#3a5a3a") + rect(-5, -64, 10, 16, "#3a5a3a"), 420, 900, 1.2)
    return b


def p37_third_night():
    b = church_wall() + iconostasis(300, 80, 1000, 330, .4) + glow(800, 600, 1000, "#ffc873", .15)
    b += chalk_circle(300, 850, 190) + khoma(290, 840, 1.15, 1, arm=[(30, -20), (60, -80)], arm2=[(-10, 40), (-20, 90)], tilt=-8)
    b += g(path("M0 0 L180 -40 L360 0 L330 40 L30 40 Z", "#14100e") + path("M110 -20 L260 -50 L330 -10 L120 -10 Z", "#1e1814"), 1000, 880, 1.0)
    b += girl(1060, 780, 1.5, -1, dress="#cfd8e8", arm=[(-30, 0), (-110, -60)], arm2=[(-30, 20), (-110, 0)]) + glow(1060, 580, 360, "#9ab8ff", .35)
    b += "".join(path(f"M{x} {y} l-18 14 l8 4 l-24 22 Z", "#c9a24a", op(.6)) for x, y in ((700, 340), (900, 160), (460, 450)))
    for x, y, s, f in ((1380, 330, .9, -1), (1480, 520, .7, -1), (200, 330, .8, 1), (150, 560, .6, 1)):
        b += shadow_beast(x, y, s, f)
    b += candle_banks((560, 800, 1300, 150), (700, 640, 700, 760), 1.0) + g(ell(0, 0, 36, 12, "#000", op(.3)), 700, 700, 1)
    return b + dark(.55)


def p38_swarm():
    b = church_wall() + iconostasis(250, 80, 1100, 280, .3) + glow(800, 700, 700, "#ffc873", .1)
    b += g(ell(0, 0, 440, 300, "#07050a") + "".join(path(f"M{k*40-200} -240 C{k*40-210} -110 {k*40-190} 40 {k*40-200} 200", "none", "#120c14", 12) for k in range(11)) + circ(-100, -40, 22, "#ffeea0") + circ(100, -40, 22, "#ffeea0") + circ(-100, -40, 8, "#1a1008") + circ(100, -40, 8, "#1a1008") + path("M-150 -88 C-120 -108 -80 -108 -60 -90 M150 -88 C120 -108 80 -108 60 -90", "none", "#02010a", 14), 1100, 420, .8)
    b += g(ell(0, 0, 160, 110, "#07050a") + "".join(line(0, 0, 220 * math.cos(a), 220 * math.sin(a), "#07050a", 8) + circ(220 * math.cos(a), 220 * math.sin(a), 10, "#07050a") for a in (0.2, 0.9, 1.6, 2.3, 2.9, 3.6, 4.3, 5.0, 5.7)) + "".join(ell(k * 40 - 80, 130, 20, 40, "#2a1c14") for k in range(5)), 480, 330, .9)
    for x, y, s, f in ((780, 470, .8, 1), (260, 640, .6, 1), (1400, 640, .7, -1), (980, 200, .6, -1)):
        b += shadow_beast(x, y, s, f)
    b += chalk_circle(740, 860, 170) + khoma(730, 840, 1.15, 1, arm=[(20, 60), (20, 20)], arm2=[(-10, 40), (14, 18)], tilt=8)
    b += candle_banks((560, 920, 1300), (780, 800, 740), 1.0)
    return b + dark(.6)


def p39_viy_led_in():
    b = church_wall() + iconostasis(200, 80, 1200, 300, .3) + glow(800, 700, 800, "#ffc873", .1)
    b += viy(800, 880, 1.7, 1, 0) + g(shadow_beast(0, 0, 1, 1, "#04030a", True), 400, 800, 1.2) + g(shadow_beast(0, 0, 1, -1, "#04030a", True), 1230, 790, 1.2)
    b += g(claw(0, 0, 1.2, 1), 650, 800, 1) + g(claw(0, 0, 1.2, -1), 960, 800, 1)
    b += chalk_circle(200, 870, 130) + khoma(200, 860, .9, 1, arm=[(30, 40), (50, 20)], tilt=6)
    b += "".join(g(ell(0, 0, 14, 6, "#2a1c14"), x, y, 1) for x, y in ((600, 880), (1010, 890), (500, 870)))
    return b + dark(.6)


def p40_viy_eyelids():
    b = church_wall() + glow(800, 600, 900, "#9ab8ff", .12)
    b += viy(800, 900, 2.2, 1, 1.0) + "".join(g(claw(0, 0, 1.4, f), x, y, 1) for x, y, f in ((590, 410, 1), (1010, 410, -1))) + "".join(shadow_beast(x, y, s, f) for x, y, s, f in ((230, 720, 1.1, 1), (1390, 720, 1.1, -1), (400, 330, .6, 1), (1200, 330, .6, -1)))
    b += chalk_circle(190, 880, 120) + khoma(190, 870, 1.0, 1, arm=[(30, -30), (50, -90)]) + glow(190, 640, 120, "#ffc873", .2)
    return b + dark(.6)


def p41_viy_finger():
    b = vgrad(0, 0, W, 900, "#04050c", "#0e1224") + glow(1000, 340, 800, "#9ab8ff", .2)
    b += viy(1250, 960, 2.8, 1, 1.0) + iron_finger(1040, 560, 192, 640, .9) + g(circ(0, 0, 20, "#8d949c"), 1050, 560, 1) if False else ""
    b += viy(1260, 980, 2.7, 1, 1.0) + iron_finger(1150, 640, 188, 520, 1.0)
    b += khoma(280, 760, 1.2, 1, tilt=-22, arm=[(-30, 60), (-60, 100)], arm2=[(-20, 30), (-50, 20)]) + chalk_circle(260, 880, 160, "#e8e4d4", .5)
    b += "".join(shadow_beast(x, y, s, f) for x, y, s, f in ((560, 240, .9, 1), (140, 280, .7, 1), (760, 740, .8, -1))) + "".join(g(claw(0, 0, 1.3, 1), x, y, 1) for x, y in ((520, 560), (610, 520)))
    return b + dark(.65)


def p42_church_ruin():
    b = vgrad(0, 0, W, 600, "#3a4a6a", "#9a9ab0", "#e8d4b0") + glow(1100, 520, 500, "#fff0c0", .5) + hill(520, "#4a5a6a", 421) + vgrad(0, 540, W, 360, "#3a4a30", "#141c14")
    r = R(422)
    b += "".join(tree(r.uniform(-50, 1650), r.uniform(560, 620), r.uniform(300, 480), "#1c140f", ("#14281a", "#1c3420", "#10201a"), seed=k) for k in range(12))
    b += church_ext(800, 800, 1.7, False, "#1c1814", "#4a6a40") + "".join(path(f"M{x} 800 C{x+20} 700 {x-20} 620 {x+8} 520", "none", "#3a5a30", 9) for x in (520, 620, 980, 1100))
    b += "".join(path(f"M{x} {y} C{x+40} {y-60} {x-30} {y-80} {x+20} {y-140}", "none", "#4a6a40", 8) for x, y in ((340, 820), (1260, 830), (440, 860), (1180, 870)))
    for x, y, s in ((800, 770, 1.0), (700, 690, .7), (900, 690, .7)):
        pass
    b += shadow_beast(800, 770, .9, 1, "#07050a", False) + g(shadow_beast(0, 0, 1, 1, "#07050a", False), 860, 640, .6) + g(shadow_beast(0, 0, 1, -1, "#07050a", False), 690, 640, .6) + g(claw(0, 0, 1, 1), 740, 730, .9) + g(claw(0, 0, 1, -1), 880, 730, .9)
    b += ell(800, 880, 700, 60, "#cfd8e0", op(.22)) + ell(400, 840, 400, 40, "#cfd8e0", op(.2)) + tufts(423, 850, 895, 40, "#0a140c")
    b += man(1380, 900, 1.15, -1, coat="#20202a", trousers="#16161e", hair="#bdb8ae", style="bald", beard=("#cfcfcf", 40), arm=[(-20, 40), (-60, 10)], arm2=[(-10, 60), (-14, 100)], extra=path("M-40 -396 L50 -396 L40 -360 L-30 -360 Z", "#20202a") + circ(6, -410, 8, GOLD))
    return b


def p43_tavern_epilogue():
    b = room_wall("#4a3424", 620) + rect(0, 60, W, 14, "#2a1a10") + "".join(rect(x, 60, 10, 560, "#2a1a10") for x in (0, 800, 1590))
    b += window(1180, 140, 280, 340, ("#7a9ac8", "#d8dcc8"), False, 8, None, False) + g(rect(-20, -200, 40, 200, "#6a5a48") + rect(-34, -222, 68, 26, "#8a7a62") + path("M-30 -222 L0 -300 L30 -222 Z", "#8a3a30") + circ(0, -150, 14, "#c9a24a"), 1320, 420, 1.2) + "".join(g(ell(0, 0, 60, 96, "#5a3a20") + rect(-60, -40, 120, 6, "#2a1a10") + rect(-60, 24, 120, 6, "#2a1a10"), x, y, 1) for x, y in ((150, 560), (330, 610)))
    b += rect(560, 740, 520, 40, "#6a4a2c") + rect(600, 780, 26, 120, "#4a321e") + rect(1020, 780, 26, 120, "#4a321e") + "".join(g(path("M-20 -40 L20 -40 L16 0 L-16 0 Z", "#a8683a") + ell(0, -40, 20, 6, "#4a2a14"), x, 740, 1.1) for x in (700, 830, 960))
    b += khalyava(560, 900, 1.5, 1, arm=[(30, 20), (80, -20)], extra="") + tiberius(1080, 900, 1.6, -1, arm=[(-20, 30), (-50, 0)]) + man(1420, 900, 1.3, -1, coat="#4a3a2a", hair="#3a2a1a", style="short", moust="#3a2a1a", arm=[(-20, 50), (-30, 90)])
    b += glow(800, 640, 600, "#ffc873", .25) + g(ell(0, 0, 40, 30, "#c8785a", op(.5)), 640, 570, 1, 1, op(0))
    return b + dark(.35)


PICTURES = {"01_seminary_gate": p01_seminary_gate, "02_classroom_brawl": p02_classroom_brawl, "03_garden_raid": p03_garden_raid, "04_road_home": p04_road_home,
            "05_steppe_dusk": p05_steppe_dusk, "06_farm_gate": p06_farm_gate, "08_sheep_pen": p08_sheep_pen, "09_witch_ride": p09_witch_ride,
            "10_moon_ride": p10_moon_ride, "11_witch_beaten": p11_witch_beaten, "12_empty_bursa": p12_empty_bursa, "14_rector_study": p14_rector_study,
            "15_wagon_departure": p15_wagon, "16_dorosh_asks": p16_dorosh_asks, "17_night_arrival": p17_night_arrival, "18_manor_yard": p18_manor_yard,
            "18b_hill_view": p18b_hill_view, "19_centurion_hall": p19_centurion_hall, "20_dead_girl_room": p20_dead_girl_room, "21_procession": p21_procession,
            "22_kitchen_supper": p22_kitchen_supper, "22b_the_circle": p22b_circle, "23_spirid_mikita": p23_spirid_mikita, "24_sheptunikha": p24_sheptunikha,
            "25_church_door": p25_church_door, "26_church_interior": p26_church_interior, "27_corpse_walks": p27_corpse_walks, "28_coffin_flies": p28_coffin_flies,
            "29_game_yard": p29_game_yard, "30_second_night": p30_second_night, "31_grey_hair": p31_grey_hair, "32_centurion_threat": p32_centurion_threat,
            "34_garden_escape": p34_garden_escape, "35_spring_yavtukh": p35_spring_yavtukh, "36_tropak": p36_tropak, "37_third_night": p37_third_night,
            "38_swarm": p38_swarm, "39_viy_led_in": p39_viy_led_in, "40_viy_eyelids": p40_viy_eyelids, "41_viy_finger": p41_viy_finger,
            "42_church_ruin": p42_church_ruin, "43_tavern_epilogue": p43_tavern_epilogue}


def cover(title_lines, size, author, sub):
    """3000x3000: a moonlit wooden church, a lone lit circle of candles in its door, and above it a huge figure of earth with eyelids to the ground."""
    b = vgrad(0, 0, 3000, 3000, "#05070f", "#10183a", "#27386a", "#14203a")
    r = R(900)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 1700), r.uniform(1.5, 4), "#f4f0d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(130))
    b += glow(2350, 1000, 1000, "#cfe0ff", .3) + circ(2350, 1000, 150, MOON) + circ(2310, 980, 130, "#f6f2d8", op(.6))
    b += g(viy(0, 0, 1, 1, 0), 1500, 2300, 3.9, 1, op(.96))
    b += vgrad(0, 2000, 3000, 1000, "#0c1018", "#04060a") + g(church_ext(0, 0, 1, True, "#1c1410"), 1500, 2560, 3.0)
    b += "".join(g(poplar(0, 0, 640, "#05080c"), x, 2720, 1) for x in (330, 560, 2520, 2760)) + "".join(path(f"M{x} 2740 q20 -80 60 -50", "none", "#05080c", 7) for x in range(80, 2950, 90))
    b += g(chalk_circle(0, 0, 140, "#e8e4d4", .7) + candle(-90, 0, .6) + candle(90, 0, .6), 1500, 2790, 1.6)
    b += vgrad(0, 0, 3000, 1000, "#05070f", "#10183a") + ('<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10183a"/><stop offset="1" stop-color="#10183a" stop-opacity="0"/></linearGradient></defs>' + rect(0, 998, 3000, 300, "url(#fade)"))
    b += rect(110, 110, 2780, 2780, "none", 24, f'stroke="{GOLD}" stroke-width="10"') + rect(150, 150, 2700, 2700, "none", 16, f'stroke="{GOLD}" stroke-width="3"')
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="340" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for k, line_ in enumerate(title_lines):
        t += f'<text x="1500" y="{700 + k * (size + 20)}" font-size="{size}" font-weight="700" fill="{CREAM}">{line_}</text>'
    t += rect(1270, 800 + (size + 20) * (len(title_lines) - 1), 460, 7, GOLD) + f'<text x="1500" y="{930 + (size + 20) * (len(title_lines) - 1)}" font-size="80" letter-spacing="16" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["Viy"], 400, "NIKOLAI GOGOL", "A TALE · 1835")),
                  ("cover_ru", (["Вий"], 400, "НИКОЛАЙ ГОГОЛЬ", "ПОВЕСТЬ · 1835"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
