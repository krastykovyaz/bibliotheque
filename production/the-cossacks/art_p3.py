"""Pictures 41-60 of The Cossacks (arrival in the stanitsa, the cornet's hut, evenings and nights)."""
from chars import *
from artlib import _id


# ------------------------------------------------------------------ helpers
def p3_clip(x, y, w, h, inner):
    i = _id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def p3_dark(cx, cy, r, o=.85, col="#04050e"):
    i = _id()
    return (f'<defs><radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset=".55" stop-color="{col}" stop-opacity="{o*.55:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="{o}"/></radialGradient></defs>' + rect(0, 0, W, H, f"url(#{i})"))


def p3_tint(col, o):
    return rect(0, 0, W, H, col, 0, op(o))


def p3_shadow(inner, dx=0, dy=0, sk=0, o=.3, sy=1.0):
    i = _id()
    return (f'<defs><filter id="{i}"><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0"/></filter></defs>'
            f'<g filter="url(#{i})" opacity="{o}" transform="translate({dx} {dy}) skewX({sk}) scale(1 {sy})">{inner}</g>')


def p3_pig(x, y, s=1.0, flip=1):
    b = ell(0, -40, 62, 36, "#e6b6a8") + ell(54, -46, 26, 24, "#e6b6a8") + ell(78, -42, 10, 9, "#c88c80") + circ(60, -56, 3.5, INK)
    b += path("M40 -66 l-6 -20 l18 10 Z", "#c88c80") + path("M-60 -50 q-16 -10 -10 -22", "none", "#c88c80", 5)
    b += rect(-42, -20, 12, 20, "#d49c90") + rect(-14, -20, 12, 20, "#d49c90") + rect(20, -20, 12, 20, "#d49c90") + rect(42, -20, 12, 20, "#d49c90")
    return g(b, x, y, s, flip)


def p3_hen(x, y, s=1.0, flip=1, col="#b8602c"):
    b = ell(0, -26, 24, 18, col) + path("M-20 -34 q-18 -14 -10 -30 q14 6 16 22 Z", "#8a3a1c") + circ(22, -44, 10, col) + path("M30 -44 l12 4 l-12 4 Z", "#e0a030")
    b += circ(28, -46, 2, INK) + path("M18 -52 q4 -10 10 -2 Z", "#c0392b") + line(-4, -10, -4, 0, "#d49a30", 3) + line(6, -10, 8, 0, "#d49a30", 3)
    return g(b, x, y, s, flip)


def p3_dog(x, y, s=1.0, flip=1, col="#6a5a48"):
    b = ell(0, -34, 44, 22, col) + ell(46, -52, 20, 17, col) + path("M58 -50 l22 6 l-4 12 l-18 -2 Z", col) + path("M36 -66 l-4 -20 l14 10 Z", "#4a3a2c") + circ(54, -56, 2.5, INK)
    b += path("M-44 -40 q-28 -10 -24 -34", "none", col, 8) + rect(-30, -20, 9, 20, col) + rect(-6, -20, 9, 20, col) + rect(22, -20, 9, 20, col) + rect(38, -20, 9, 20, col)
    return g(b, x, y, s, flip)


def p3_wheel(x, y, r, col="#5a3a20"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="10"') + circ(x, y, 10, col)
    for k in range(8):
        a = k * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 5)
    return b


def p3_cart(x, y, s=1.0, flip=1, shafts="up", col="#7a5a34"):
    """Two-wheeled peasant cart, bed 150 above y, facing right."""
    b = ""
    if shafts == "down":
        b += line(120, -140, 330, -8, "#5a3a20", 12) + line(120, -120, 330, 0, "#5a3a20", 12)
    else:
        b += line(120, -140, 330, -150, "#5a3a20", 12) + line(120, -120, 330, -130, "#5a3a20", 12)
    b += p3_wheel(-30, -70, 70) + rect(-170, -158, 320, 22, col, 4) + rect(-170, -196, 14, 40, col) + rect(136, -196, 14, 40, col) + rect(-170, -200, 320, 10, col)
    b += p3_wheel(60, -70, 70, "#4a2e18") if False else ""
    return g(b, x, y, s, flip)


def p3_trunk(x, y, w=110, h=78, col="#6a4a2c", s=1.0):
    return g(rect(-w / 2, -h, w, h, col, 5) + rect(-w / 2, -h * .62, w, 8, "#3a2614") + rect(-6, -h, 12, h, "#b58a42") + rect(-w / 2, -h, w, 8, "#8a6a40"), x, y, s)


def p3_bundle(x, y, s=1.0, col="#a8845a", col2="#6a8a5a"):
    return g(ell(0, -34, 46, 36, col) + path("M-46 -34 q46 20 92 0", "none", "#5a3a20", 5) + ell(30, -76, 30, 22, col2) + line(-8, -66, -8, -2, "#5a3a20", 4), x, y, s)


def p3_yoke(x, y, s=1.0, flip=1, full=True):
    """Yoke with two buckets over the shoulder of a woman standing at (x, y)."""
    sy = y - 258 * s
    d = flip
    b = line(x - 78 * s, sy, x + 78 * s, sy + 2 * s, "#6a4a2c", 8 * s)
    for k in (-1, 1):
        bx = x + k * 74 * s
        b += line(bx, sy, bx, sy + 70 * s, "#3a2614", 3) + path(f"M{bx-26*s:.0f} {sy+70*s:.0f} L{bx+26*s:.0f} {sy+70*s:.0f} L{bx+22*s:.0f} {sy+128*s:.0f} L{bx-22*s:.0f} {sy+128*s:.0f} Z", "#8a6a40")
        b += ell(bx, sy + 70 * s, 26 * s, 6 * s, "#4a7a9a" if full else "#3a2a1c") + rect(bx - 24 * s, sy + 92 * s, 48 * s, 5 * s, "#3a2614")
    return b


def p3_log(x, y, w=170, r=44, col="#6a4a30"):
    return rect(x - w / 2, y - 2 * r, w, 2 * r, col, r) + ell(x + w / 2 - 4, y - r, r * .5, r, "#b89a6a") + ell(x + w / 2 - 4, y - r, r * .22, r * .5, "#8a6a40")


def p3_bottle(x, y, s=1.0, col="#2a4a2c"):
    return g(rect(-12, -50, 24, 50, col, 5) + rect(-5, -78, 10, 30, col) + rect(-6, -82, 12, 6, "#c9b88a"), x, y, s)


def p3_jug(x, y, s=1.0, col="#8a5a38"):
    return g(path("M-26 0 C-34 -30 -26 -56 -12 -64 L-10 -78 L10 -78 L12 -64 C26 -56 34 -30 26 0 Z", col) + path("M26 -52 q26 4 8 34", "none", col, 7), x, y, s)


def p3_sunflower(x, y, h=300, s=1.0):
    b = line(x, y, x + 6, y - h, "#4a6a2c", 9) + ell(x - 28, y - h * .5, 30, 12, "#5a7a30") + ell(x + 34, y - h * .7, 30, 12, "#5a7a30")
    hx, hy = x + 6, y - h
    for k in range(14):
        a = k * math.pi * 2 / 14
        b += ell(hx + 34 * math.cos(a), hy + 34 * math.sin(a), 20, 9, "#e8b020", f'transform="rotate({k*360/14:.0f} {hx+34*math.cos(a):.0f} {hy+34*math.sin(a):.0f})"')
    return b + circ(hx, hy, 26, "#4a2c18")


def p3_lantern(x, y, s=1.0, halo=330):
    b = glow(x, y - 40 * s, halo * s, "#ffc060", .6) + g(rect(-18, -62, 36, 62, "#2a2018", 4) + rect(-12, -54, 24, 40, "#ffd27a") + path("M-20 -62 L0 -82 L20 -62 Z", "#2a2018") + path("M-6 -86 q6 -16 12 0", "none", "#2a2018", 3), x, y, s)
    return b


def p3_winnight(x, y, w, h, shut=True, seed=2, sky=("#0c1230", "#1c2750")):
    b = rect(x - 14, y - 14, w + 28, h + 28, "#2a1a14", 4) + vgrad(x, y, w, h, *sky)
    r = R(seed)
    b += "".join(circ(r.uniform(x + 6, x + w - 6), r.uniform(y + 6, y + h - 10), r.uniform(1.2, 2.4), "#fffbe6", op(".8")) for _ in range(9))
    b += rect(x - 24, y + h + 8, w + 48, 16, "#3a261c")
    if shut:
        b += path(f"M{x-14} {y-14} L{x-w*.38:.0f} {y+8} L{x-w*.38:.0f} {y+h-8} L{x-14} {y+h+14} Z", "#4a3220") + path(f"M{x+w+14} {y-14} L{x+w+w*.38:.0f} {y+8} L{x+w+w*.38:.0f} {y+h-8} L{x+w+14} {y+h+14} Z", "#4a3220")
    return b


def p3_icon(x, y, s=1.0, lamp_=True):
    b = rect(-34, -80, 68, 100, "#6a4a22", 5) + rect(-28, -74, 56, 88, "#b8863a", 3) + circ(0, -48, 14, "#e4b890") + path("M-20 10 Q0 -34 20 10 Z", "#7a2a2a") + circ(0, -48, 22, "none", f'stroke="{GOLD}" stroke-width="3"')
    b += rect(-48, -100, 96, 8, "#e8e0cc")
    out = g(b, x, y, s)
    if lamp_:
        out = glow(x, y - 10 * s, 150 * s, "#ff9a50", .55) + out + circ(x + 62 * s, y + 20 * s, 7 * s, "#ff7a3a") + glow(x + 62 * s, y + 20 * s, 60 * s, "#ff8a40", .6)
    return out


def p3_rifle(x, y, s=1.0):
    return g(path("M-150 6 L140 -8", "none", "#2a2420", 7) + path("M-150 6 L-196 22 L-210 40 L-170 36 L-130 14 Z", "#6a4428") + path("M20 -2 L140 -8", "none", "#8a8a90", 5), x, y, s)


def p3_street(base=420, sky=("#9cc2e2", "#f4e8cc"), seed=11, ground=("#d8c28a", "#b89c64")):
    return mountains(base, seed, sky=sky) + vgrad(0, base + 20, W, H - base - 20, *ground)


def p3_roadpoly(y0, xl0, xr0, y1, xl1, xr1, col="#e6d4a0"):
    return path(f"M{xl0} {y0} L{xr0} {y0} L{xr1} {y1} L{xl1} {y1} Z", col)


def p3_room_door(x, y, w, h, outer=("#bcdcf0", "#9aba70")):
    return rect(x - 16, y - 16, w + 32, h + 16, "#3a2616") + vgrad(x, y, w, h, *outer) + glow(x + w / 2, y + h * .5, w * 1.1, "#fff4cc", .5)


def p3_stars_moon(seed=3, mx=1250, my=140, crescent=True, n=60):
    b = stars(seed, n, 420)
    if crescent:
        b += glow(mx, my, 150, "#fff6cc", .4) + path(f"M{mx} {my-44} A44 44 0 1 0 {mx} {my+44} A26 44 0 1 1 {mx} {my-44} Z", "#f5f0d4")
    else:
        b += moon(mx, my, 44)
    return b


def p3_grass(y0, y1, c1, c2, seed, n=60):
    return vgrad(0, y0, W, y1 - y0, c1, c2) + tufts(seed, y0 + 20, y1, n, c2)


# ------------------------------------------------------------------ 41
def p41():
    b = p3_street(400, ("#8fb4d8", "#f1e6c6"), 5)
    b += p3_roadpoly(400, 700, 900, 900, -100, 1700, "#e2cc98") + p3_roadpoly(440, 740, 860, 900, 300, 1200, "#ecd9ab")
    b += hut(210, 470, .55) + hut(1330, 470, .6, wall_="#d6c6a0") + hut(560, 440, .38) + hut(1060, 440, .4, roof="#9a8434")
    b += fence(60, 420, 520, 50) + fence(1100, 1560, 520, 54, seed=4)
    b += hut(110, 700, .95, roof="#a89040") + hut(1480, 720, 1.05, wall_="#d2c29a") + fence(240, 480, 700, 70, seed=5)
    b += GIRL(830, 520, .45, 1, dress="#7a4a8a") + p3_yoke(830, 520, .45)
    b += HORSE(930, 800, 1.0, 1, "#5a3420")
    b += p3_cart(520, 800, 1.0)
    b += p3_trunk(440, 646, 120, 90) + p3_trunk(610, 646, 110, 80, "#5a3a24")
    b += VAN(440, 646, 1.0, -1, sit=True, tilt=-6, arm=[(30, 50), (50, 70)])
    b += OLEN(600, 646, 1.0, 1, sit=True, tilt=-10, arm=[(40, 20), (84, -20)])
    b += tufts(3, 760, 880, 40, "#9a8250")
    return svg(b)


# ------------------------------------------------------------------ 42
def p42():
    b = p3_street(430, ("#86b0d6", "#f6ecd0"), 8, ("#dcc88e", "#bda468"))
    b += p3_roadpoly(430, 650, 950, 900, -200, 1500, "#e6d3a0")
    b += hut(1290, 600, 1.3, wall_="#d6c6a0", roof="#b09a44") + fence(820, 1000, 700, 70, seed=6) + fence(0, 300, 640, 66, seed=7)
    b += p3_cart(320, 690, .8, 1, "down") + p3_bundle(240, 636, .8)
    b += p3_pig(1090, 800, .8, -1)
    b += VAN(560, 820, 1.1, 1, arm=[(28, 66), (52, 40)], arm2=[(24, 62), (46, 36)], tilt=-4)
    b += p3_bundle(656, 600, 1.0) + p3_bundle(650, 650, .9, "#8a6a4a", "#a8845a") + g(rect(-30, -50, 60, 50, "#7a5a3a", 4) + rect(-30, -26, 60, 6, "#d9c9a0"), 640, 560, 1.0)
    b += OLEN(900, 820, 1.1, -1, tilt=-14, arm=[(20, 70), (26, 46)])
    b += tufts(4, 780, 890, 40, "#9a8250")
    return svg(b)


# ------------------------------------------------------------------ 43
def p43():
    b = rect(0, 0, W, H, "#1a110d") + vgrad(0, 0, W, 640, "#2e1e14", "#20150f") + "".join(rect(x, 0, 12, 640, "#150d09", 0, op(.6)) for x in range(40, W, 110))
    b += vgrad(0, 640, W, 260, "#3a2618", "#120b08")
    b += path("M60 640 L360 640 L380 900 L0 900 Z", "#c8b070", "", op(.35)) if False else ""
    b += p3_room_door(60, 120, 290, 520, ("#d6ecf8", "#b4cc80"))
    b += path("M60 640 L350 640 L520 900 L-60 900 Z", "#e8d490", e=op(.3))
    b += rect(520, 260, 340, 18, "#4a3220") + "".join(ell(580 + k * 90, 250, 28, 22, ["#7a5a3a", "#5a4430", "#6a4a34"][k % 3]) for k in range(4))
    b += rect(1180, 80, 12, 560, "#120a07") + rect(1160, 80, 50, 14, "#120a07")
    b += MAR(1290, 730, .95, -1, tilt=-6, arm=[(10, 60), (4, 100)])
    b += rect(1190, 80, 140, 700, "#0d0805", 0, op(.3))
    b += ULI(1080, 800, 1.1, -1, arm=[(26, 60), (-8, 64)], arm2=[(-10, 62), (32, 60)])
    b += OLEN(430, 820, 1.1, 1, hat=None, arm=[(26, 60), (66, 60)], arm2=[(-4, 62), (10, 112)])
    b += cap("#3b4a3c", "#b03a2a")(430 + 74, 820 - 262 * 1.1 + 75 + 30 * 0 + 0) if False else ""
    b += g(cap("#3b4a3c", "#b03a2a")(0, 0), 430 + 66 * 1.1, 820 - 262 * 1.1 + 70 * 1.1, .8)
    return svg(b)


# ------------------------------------------------------------------ 44
def p44():
    b = vgrad(0, 0, W, 560, "#f2b46a", "#fbe3a8", "#fbe8c0") + glow(300, 540, 520, "#ffd890", .7)
    b += hill(520, "#a8a068", 4, 20) + forest_wall(540, 5, ("#5a6a34", "#6a7a3a", "#4a5a2c"), 180, n=14)
    b += vgrad(0, 560, W, 340, "#d2b472", "#a48a52") + tufts(2, 640, 890, 40, "#8a7440")
    b += hut(400, 640, 1.15, wall_="#e0cfa4", roof="#b09a44", lit=True)
    b += fence(880, 1060, 700, 76) + fence(1300, 1600, 700, 76, seed=3)
    b += rect(1050, 520, 16, 190, "#5a4028") + rect(1290, 520, 16, 190, "#5a4028") + rect(1046, 514, 270, 14, "#6a4a2c")
    b += p3_cart(830, 800, .95, 1, "down") + p3_trunk(740, 646, 110, 78) + p3_trunk(870, 660, 100, 70, "#5a3a24")
    b += ULI(300, 840, 1.1, 1, arm=[(70, -10), (140, -20)])
    b += VAN(620, 850, 1.0, 1, arm=[(30, 60), (52, 40)], arm2=[(30, 60), (52, 40)]) + p3_trunk(690, 740, 100, 70, "#7a5a3a", 1.0)
    b += ILY(1190, 850, 1.1, -1, arm=[(14, 70), (30, 120)], arm2=[(10, 60), (40, 100)])
    b += path("M1132 640 Q1150 700 1176 760 L1210 762 Q1180 690 1170 600 Z", "#a89a70", e=op(.9)) + g(path("M-34 -10 L34 -10 L28 50 L-28 50 Z", "#7a6a50") + path("M-34 -10 C-30 -26 30 -26 34 -10", "none", "#6a5a40", 5) + ell(0, -12, 30, 8, "#9ac0d0") + path("M-20 -10 l8 -14 l8 10 l8 -12 l6 14", "none", "#d8d4c8", 5), 1157, 776, 1.0) + path("M1127 764 Q1157 700 1187 764", "none", "#4a3a28", 4)
    b += p3_tint("#ff9a40", .08)
    return svg(b)


# ------------------------------------------------------------------ room helper
def p3_room(night=True, fy=640):
    b = wall("#6a4a30" if night else "#c8a878", "#563a26" if night else "#b08a5c", "#4a2e1e" if night else "#8a5a38", fy)
    b += rect(0, fy - 90, W, 14, "#3a2616" if night else "#8a6238")
    return b


def p3_bed(x, y, s=1.0):
    return g(rect(-170, -90, 340, 30, "#5a3a20", 4) + rect(-170, -60, 14, 60, "#4a2e18") + rect(156, -60, 14, 60, "#4a2e18") + rect(-160, -120, 320, 40, "#9a3a34", 8)
             + ell(-110, -134, 60, 22, "#efe9dc") + ell(-30, -130, 50, 20, "#e4dcc8") + rect(-160, -96, 320, 18, "#6a2a28"), x, y, s)


# ------------------------------------------------------------------ 45
def p45():
    b = p3_room(True)
    b += p3_winnight(900, 150, 260, 300, True)
    b += p3_bed(250, 700, 1.15) + p3_rifle(560, 300, 1.1) + circ(420, 290, 7, "#2a1a14") + circ(700, 292, 7, "#2a1a14")
    b += g(rect(-60, -10, 120, 20, "#5a3a24") + rect(-50, 10, 12, 80, "#3a2614") + rect(38, 10, 12, 80, "#3a2614"), 1440, 770, 1.1) + VAN(1420, 700, .7, -1, hat=None) if False else ""
    b += rect(1260, 710, 330, 22, "#5a3a24", 4) + rect(1280, 732, 18, 100, "#3a2614") + rect(1550, 732, 18, 100, "#3a2614")
    b += f'<g transform="translate(1560 676) rotate(-90)">' + man(0, 0, .8, 1, coat="#6a5a48", trousers="#3a3228", hair="#d8b068", wide=1.05, tall=.92) + '</g>'
    b += ell(1450, 696, 120, 14, "#8a3a34")
    b += table(820, 640, 330, 170)
    b += rect(640, 790, 16, 90, "#2a1a14") if False else ""
    b += g(rect(-48, -44, 96, 44, "#3a2a1c", 4) + rect(-48, -44, 96, 6, "#d9c9a0") + rect(-40, -38, 80, 4, "#8a2a2a"), 740, 640, 1.0)
    b += OLEN(560, 840, 1.15, 1, mode="home", sit=True, seat="#4a2e1c", tilt=4, arm=[(50, 40), (100, 20)])
    b += candle(940, 646, 1.1)
    b += p3_dark(940, 560, 1050, .8)
    b += glow(940, 560, 300, "#ffc060", .35)
    return svg(b)


# ------------------------------------------------------------------ 46
def p46():
    b = vgrad(0, 0, W, 560, "#08102c", "#1c2a58") + p3_stars_moon(5, 330, 130) + hill(560, "#10162a", 2, 20)
    b += tree(180, 640, 330, "#0e0c14", ("#142030", "#10202a", "#18283a"), 4) + tree(460, 650, 270, "#0e0c14", ("#142030", "#10202a", "#18283a"), 8)
    b += vgrad(0, 620, W, 280, "#1e2430", "#0c0f18") + tufts(3, 700, 890, 30, "#1a2a2a")
    b += rect(740, 140, 900, 760, "#5a4a38") + "".join(rect(740, 200 + k * 90, 900, 4, "#463828") for k in range(8)) + path("M700 150 L1640 150 L1640 70 L800 70 Z", "#a89040")
    iw = rect(840, 380, 320, 240, "#4a2c18") + glow(1000, 500, 300, "#ffb860", .8) + "".join(rect(840, 380 + k * 0, 320, 0, "#000") for k in range(0))
    b += rect(826, 366, 348, 266, "#2a1a14", 4) + iw + p3_clip(840, 380, 320, 240, g(man(0, 0, 1, 1, coat="#d9d2c2", trousers="#26222a", hair="#2a1d16", moust="#2a1d16", wide=.92, sit=True, tilt=-10), 1060, 706, .62, -1) + candle(950, 624, .9))
    b += line(1000, 380, 1000, 620, "#2a1a14", 8) + rect(812, 626, 376, 20, "#3a261c")
    b += p3_dark(1000, 500, 1100, .55)
    b += p3_dog(630, 880, .8, 1, "#7a6a58")
    b += ERO(780, 880, 1.2, 1, tilt=-6, arm=[(46, 56), (80, 16)], arm2=[(30, 40), (86, 40)])
    b += p3_jug(780 + 96 * 1.2, 880 - 262 * 1.2 + 30, .9)
    b += glow(900, 560, 260, "#ffb860", .3)
    return svg(b)


# ------------------------------------------------------------------ 47
def p47():
    b = p3_room(True, 650)
    b += p3_icon(260, 360, 1.5) + p3_winnight(1000, 150, 220, 260, True, 4)
    b += rect(660, 620, 300, 12, "#3a2616") if False else ""
    b += g(ERO(0, 0, 1, 1, arm=[(70, 20), (130, -10)], arm2=[(-70, 20), (-130, -10)], tilt=-4, hat=None) if False else "", 0, 0)
    b += p3_shadow(ERO(560, 700, 1.2, 1, arm=[(70, 20), (130, -10)], arm2=[(-70, 20), (-130, -10)]), 380, 20, -28, .28) if False else ""
    b += p3_shadow(g(ERO(0, 0, 1.2, 1), 0, 0), 0, 0, 0, 0) if False else ""
    b += p3_shadow(ERO(560, 740, 1.2, 1, arm=[(70, 20), (130, -10)], arm2=[(-70, 20), (-130, -10)]), 160, -10, -22, .3, 1.0)
    b += table(850, 640, 300, 170) + p3_jug(790, 640, 1.0) + candle(930, 646, 1.1) + g(rect(-38, -52, 76, 52, "#7a5a38", 6) + ell(0, -52, 38, 9, "#8a2a38") + line(-38, -50, 38, -50, "#4a2e18", 6), 1010, 800, 1.0)
    b += p3_bed(1420, 760, .9) if False else ""
    b += ERO(560, 840, 1.2, 1, arm=[(70, 20), (130, -10)], arm2=[(-70, 20), (-130, -10)], tilt=-3)
    b += OLEN(1220, 850, 1.1, -1, mode="home", sit=True, seat="#4a2e1c", tilt=4)
    b += p3_dark(920, 560, 1000, .8) + glow(900, 560, 340, "#ffc060", .35)
    return svg(b)



# ------------------------------------------------------------------ 48
def p48():
    b = p3_room(False, 650)
    b += p3_winnight(260, 170, 260, 300, False, 3, ("#bfe0f4", "#f6f0d8")) + p3_dark(0, 0, 1, 0) if False else ""
    b += window(250, 150, 260, 300, ("#bfe0f4", "#f4eed0"), False, 3, None, False)
    b += path("M250 450 L510 450 L900 900 L150 900 Z", "#fff2b0", e=op(.22)) + path("M250 150 L510 150 L760 450 L420 450 Z", "#fff6c8", e=op(.12))
    b += rect(740, 250, 330, 14, "#4a3220") + "".join(circ(780 + k * 80, 276, 8, "#2a1a14") for k in range(4))
    b += g(path("M-22 0 L-22 70 Q-22 90 6 90 L20 90 L20 60 L8 60 L8 0 Z", "#3a2614"), 800, 262, 1.0) + g(path("M-22 0 L-22 70 Q-22 90 6 90 L20 90 L20 60 L8 60 L8 0 Z", "#2a1a14"), 880, 262, 1.0)
    b += g(path("M-40 0 L40 0 L56 150 L-56 150 Z", "#4a5a74") + rect(-12, -10, 24, 14, "#a62a2a") + path("M-40 0 l-14 60", "none", "#4a5a74", 18), 980, 262, 1.0)
    b += rug(560, 830, 380, "#7a3a34") + rug(1100, 770, 220, "#3a5a74")
    b += samovar(1000, 860, 1.0) + p3_trunk(330, 800, 210, 130, "#6a4a2c") + p3_trunk(160, 830, 170, 100, "#5a3a24")
    b += rect(250, 650, 190, 60, "#efe9dc", 8) + rect(254, 620, 180, 38, "#f6f1e4", 8) + rect(280, 590, 120, 36, "#dcd2bc", 8)
    b += g(path("M-10 0 L-10 -60 L20 -60 L26 0 Z", "#2a1a14") + rect(-10, -64, 30, 10, "#4a3220"), 560, 790, 1.0) + g(path("M-10 0 L-10 -60 L20 -60 L26 0 Z", "#3a2614"), 620, 790, 1.0)
    b += p3_room_door(1280, 190, 220, 470, ("#c4e4f6", "#a4c47a"))
    b += VAN(660, 860, 1.15, 1, arm=[(60, -40), (126, -100)], arm2=[(20, 50), (60, 30)], tilt=-3)
    b += OLEN(1390, 705, .95, -1, tilt=2)
    return svg(b)


# ------------------------------------------------------------------ yard base
def p3_yard(sky=("#82b0dc", "#f2ead0"), base=460, seed=6, ground=("#d6c088", "#b49c60")):
    return p3_street(base, sky, seed, ground) + forest_wall(base + 30, seed, ("#4a6a34", "#5a7a3c", "#3c5a2c"), 150, n=16)[:0] + tufts(seed, base + 80, 890, 50, "#9a8250")


# ------------------------------------------------------------------ 49
def p49():
    b = p3_yard()
    b += hut(1330, 640, 1.35, wall_="#d6c6a0", roof="#b09a44")
    b += rect(1070, 600, 240, 14, "#6a4a2c") + "".join(rect(1090 + k * 52, 614, 10, 90, "#5a4028") for k in range(5)) + rect(1330, 560, 100, 12, "#6a4a2c") if False else ""
    b += rect(1050, 610, 380, 16, "#7a5a38") + rect(1170, 626, 14, 80, "#5a4028") + rect(1000, 640, 60, 12, "#7a5a38") + rect(1000, 676, 80, 12, "#7a5a38") + rect(1030, 652, 8, 40, "#5a4028")
    b += ERO(330, 760, 1.1, 1, arm=[(30, 60), (90, 96)], arm2=[(20, 50), (86, 90)], tilt=-2, e="") if False else ""
    b += ERO(330, 770, 1.1, 1, arm=[(30, 60), (92, 100)], arm2=[(20, 50), (86, 90)], tilt=-2)
    b += fence(0, 640, 770, 90, seed=3)
    b += rect(640, 640, 14, 140, "#5a4028") + rect(940, 640, 14, 140, "#5a4028") + rect(636, 634, 322, 12, "#6a4a2c")
    b += fence(954, 1060, 770, 90, seed=4)
    b += MAR(800, 840, 1.1, 1, tilt=0, arm=[(30, 40), (52, -2)], arm2=[(-34, 40), (-50, -2)]) + p3_yoke(800, 840, 1.1)
    b += OLEN(1210, 626, 1.0, -1, mode="home", tilt=-2) if False else OLEN(1230, 626, .95, -1, tilt=-2)
    b += tufts(7, 800, 890, 24, "#9a8250")
    return svg(b)


# ------------------------------------------------------------------ 50
def p50():
    b = p3_yard(("#86b4de", "#f4ecd4"), 450, 9)
    b += hut(760, 620, 1.2, wall_="#d9c9a0", roof="#b09a44", lit=False)
    b += rect(590, 630, 340, 14, "#7a5a38") + rect(660, 644, 14, 60, "#5a4028") + rect(840, 644, 14, 60, "#5a4028") + rect(700, 660, 100, 12, "#7a5a38") + rect(690, 690, 120, 12, "#7a5a38")
    b += fence(1000, 1600, 700, 80, seed=2) + fence(0, 140, 700, 80, seed=5)
    b += ERO(330, 800, 1.1, 1, tilt=-18, arm=[(30, 40), (60, 70)])
    b += "".join(ell(130 + k * 66, 790 - (k % 2) * 8 - 52 + 12, 90, 30, "#8a5a32", f'transform="rotate({-2 + k} 0 0)"') for k in range(0))
    wp = ""
    for r in range(4):
        for k in range(7 - r):
            wp += ell(150 + k * 62 + r * 31, 862 - r * 46, 34, 24, ["#8a5a34", "#7a4a2c", "#9a6a3e"][(k + r) % 3]) + circ(150 + k * 62 + r * 31 + 10, 862 - r * 46 - 4, 12, "#c9a070")
    b += wp
    b += OLEN(760, 632, 1.0, 1, tilt=3, arm=[(30, 20), (14, -50)], arm2=[(-10, 60), (6, 110)])
    b += MAR(1250, 850, 1.15, -1, tilt=0, arm=[(56, 56), (20, 112)], arm2=[(-52, 56), (-18, 112)], dress="#b8506c")
    b += p3_hen(1000, 840, .9, -1) + p3_hen(1080, 800, .8, 1, "#e8d8b0") + p3_hen(930, 880, .7, -1, "#7a4a2a") + p3_hen(1500, 860, .8, 1, "#e8d8b0")
    return svg(b)


# ------------------------------------------------------------------ dusk village base
def p3_dusk(sky=("#3a3060", "#9a6c96", "#f0b890"), base=470, seed=4):
    return mountains(base, seed, far="#8f86ad", mid="#7a729e", snow="#d6cee6", sky=sky)


def p3_scythe(x, y, s=1.0, flip=1):
    return g(line(0, -10, 50, -300, "#6a4a2c", 7) + path("M50 -300 Q10 -360 -50 -300 Q10 -330 50 -296 Z", "#b8bcc4"), x, y, s, flip)


# ------------------------------------------------------------------ 51
def p51():
    b = p3_dusk()
    b += vgrad(0, 480, W, 420, "#6a5a68", "#2e2434") + p3_roadpoly(480, 100, 1500, 900, -400, 2000, "#8a7478") if False else vgrad(0, 480, W, 420, "#7a6670", "#3a2c3a")
    for hx, hy, hs in ((100, 540, .55), (330, 520, .45), (1500, 540, .5), (1200, 520, .4), (700, 500, .38)):
        b += hut(hx, hy, hs, wall_="#9c8a90", roof="#6a5a50", lit=True)
    b += fence(0, 260, 560, 40) + fence(1300, 1600, 560, 40, seed=5)
    b += g(rect(-210, -190, 420, 190, "#b8a89c") + path("M-230 -188 L-170 -250 L170 -250 L230 -188 Z", "#5a4a50") + rect(-26, -110, 52, 110, "#3a2a30") + "".join(rect(dx, -150, 40, 50, "#ffcf7a") for dx in (-150, -90, 60, 110)) + rect(-210, -30, 420, 30, "#8a7a80"), 760, 640, 1.0)
    b += line(560, 640, 560, 380, "#4a3a3c", 8) + path("M560 384 L640 400 L560 424 Z", "#a62a2a")
    for k, (px, ps) in enumerate(((220, .62), (400, .7), (520, .6))):
        b += COS(px, 700 + k * 10, ps, 1 if k % 2 == 0 else -1, coat=["#4a3a2c", "#3a3a4c", "#5a4a38"][k]) + p3_scythe(px + 30 * ps, 700 + k * 10, ps)
    for px, py, ps, fl in ((300, 790, .8, 1), (950, 760, .75, -1), (1050, 700, .62, 1)):
        b += GIRL(px, py, ps, fl, dress=["#8a4a6a", "#4a6a8a", "#8a6a3a"][int(px) % 3]) + ell(px + 6 * ps, py - 340 * ps, 44 * ps, 30 * ps, "#c9b88a")
    b += g(p3_cart(0, 0, 1, -1) + ell(-60, -210, 150, 70, "#c8aa60") + ell(10, -250, 100, 50, "#b89a50"), 1180, 830, .55)
    b += p3_trunk(1040, 790, 1, 1) if False else ""
    for k in range(5):
        b += NAZ(1080 + k * 78, 790 + (k % 2) * 6, .78, 1, coat="#5a6a50", hat=cap("#4a5a4a", "#a62a2a"), gaz=None) + line(1080 + k * 78 + 40, 780, 1080 + k * 78 + 40, 540, "#3a2a22", 4) + line(1080 + k * 78 + 40, 540, 1080 + k * 78 + 40, 505, "#b8bcc4", 3)
    b += g(ell(0, -30, 54, 20, "#6a4a2c") + rect(-54, -110, 108, 80, "#a8452a", 6) + rect(-54, -78, 108, 6, "#e8d8b0") + rect(-54, -102, 108, 6, "#e8d8b0"), 755, 790, 1.0) if False else ""
    b += COS(760, 830, 1.05, 1, coat="#3a4a3c", hat=cap("#3b4a3c", "#b03a2a"), gaz=None, arm=[(50, 40), (74, 70)], arm2=[(50, 50), (84, 60)])
    b += g(rect(-44, -26, 88, 50, "#7a4a2c", 6) + ell(0, -26, 44, 10, "#d8d0b8") + ell(0, 24, 44, 10, "#5a3a20"), 830, 696, 1.0)
    b += line(790, 600, 830, 630, "#e8e0c8", 5) + line(870, 590, 840, 640, "#e8e0c8", 5) if False else ""
    b += p3_tint("#2a1a5a", .12)
    return svg(b)


# ------------------------------------------------------------------ 52
def p52():
    b = vgrad(0, 0, W, 560, "#1c2050", "#6a4a78", "#e8a890") + stars(2, 35, 280) + glow(300, 560, 500, "#ffb890", .35)
    b += hill(540, "#241c3c", 3, 16) + vgrad(0, 640, W, 260, "#4a3a50", "#1e1626") + tufts(2, 700, 890, 30, "#2e2a3a")
    b += rect(820, 200, 780, 480, "#8a7a78") + path("M780 210 L1640 210 L1640 130 L880 130 Z", "#5a4a44") + rect(1080, 340, 60, 70, "#ffcf7a") + rect(1360, 340, 60, 70, "#ffcf7a") + p3_tint("#2a1a50", .3)
    b += fence(0, 780, 700, 90, "#4a3c40", 3) if False else ""
    b += rect(840, 650, 760, 120, "#5a4438") + rect(840, 644, 760, 14, "#6a5448")
    for px, nm in ((1000, "mar"), (1130, "ust"), (1250, "g1"), (1370, "old"), (1490, "g2")):
        if nm == "mar": b += MAR(px, 770, 1.0, -1, sit=True, tilt=-3)
        elif nm == "ust": b += UST(px, 770, 1.0, -1, sit=True, tilt=3)
        elif nm == "g1": b += GIRL(px, 770, 1.0, -1, sit=True, dress="#4a6a8a", kerchief="#d8d0e0")
        elif nm == "old": b += GIRL(px, 770, 1.0, -1, sit=True, dress="#4a3e52", kerchief="#a0a098", wide=1.2)
        else: b += GIRL(px, 770, 1.0, -1, sit=True, dress="#6a7a4a", kerchief="#e0c8c8")
    b += NAZ(480, 830, 1.0, 1, tilt=-2, arm=[(14, 66), (22, 116)])
    b += LUK(690, 850, 1.12, 1, hat=None, arm=[(30, 20), (50, -40)], arm2=[(-4, 62), (10, 112)])
    b += g(papakha("#15100d", "#a62a2a")(0, 0), 520 + 52 * 1.12, 850 - 262 * 1.12 - 40 * 1.12 + 0 + 20 * 0 + 50 * 1.12 + 10, 1.0) if False else ""
    b += g(papakha("#15100d", "#a62a2a")(0, 0), 690 + 52 * 1.12, 850 - 262 * 1.12 - 40, 1.0)
    b += p3_tint("#1a1850", .18)
    return svg(b)


# ------------------------------------------------------------------ 53
def p53():
    b = vgrad(0, 0, W, 560, "#08102c", "#243a6a") + stars(6, 60, 330) + moon(520, 140, 54) + hill(560, "#121a34", 5, 18)
    b += vgrad(0, 620, W, 280, "#4a587a", "#1a2238") + tufts(3, 700, 890, 40, "#6a7a9a")
    b += hut(1230, 650, 1.35, wall_="#8a8aa0", roof="#4a4a54", lit=False) if False else ""
    b += rect(780, 200, 820, 460, "#6a6a82") + path("M740 210 L1640 210 L1640 110 L860 110 Z", "#46485a") + rect(1000, 330, 70, 80, "#ffcf7a") + rect(1360, 330, 70, 80, "#ffcf7a") + glow(1035, 370, 120, "#ffc060", .35)
    b += fence(0, 780, 690, 100, "#6a6a80", 3)
    b += rect(820, 640, 780, 130, "#58587a") + rect(820, 634, 780, 14, "#7a7a98")
    b += ULI(1010, 770, 1.0, -1, sit=True, dress="#4a3e52", tilt=3, arm=[(-40, 50), (-90, 10)]) + GIRL(1180, 770, 1.0, -1, sit=True, dress="#5a4a6a", kerchief="#b0b0b8", wide=1.1, tilt=-3)
    b += GIRL(1350, 770, 1.0, -1, sit=True, dress="#4a5a6a", kerchief="#9a9aa8", wide=1.1) + GIRL(1500, 770, 1.0, -1, sit=True, dress="#6a4a5a", kerchief="#c0b8c0")
    b += COS(300, 850, 1.0, 1, coat="#5a5a48", hat_col="#2a2018", tilt=8, arm=[(14, 66), (60, 70)], arm2=[(-30, 40), (-60, 10)])
    b += NAZ(500, 860, 1.0, -1, arm=[(-50, 40), (-90, 20)]) if False else NAZ(520, 860, 1.0, -1, arm=[(-44, 40), (-86, 20)])
    b += p3_tint("#0c1850", .3)
    b += glow(1035, 370, 130, "#ffc060", .3)
    return svg(b)


# ------------------------------------------------------------------ 54
def p54():
    b = vgrad(0, 0, W, 560, "#08102c", "#1c2a58") + stars(7, 70, 300) + p3_stars_moon(7, 460, 130, True, 0) + hill(540, "#10162a", 4, 18)
    b += vgrad(0, 600, W, 300, "#3a4868", "#12182a") + tufts(3, 780, 890, 30, "#5a6a8a")
    b += rect(840, 120, 760, 480, "#6a5a52") + "".join(rect(840, 180 + k * 80, 760, 4, "#4a3a34") for k in range(6)) + path("M800 130 L1640 130 L1640 50 L920 50 Z", "#8a7a38")
    b += rect(1180, 270, 200, 170, "#2a1a14", 4) + rect(1194, 284, 172, 142, "#ffcf7a") + line(1280, 284, 1280, 426, "#2a1a14", 8) + line(1194, 355, 1366, 355, "#2a1a14", 8) + glow(1280, 355, 280, "#ffc060", .5)
    b += rect(940, 600, 660, 24, "#7a6046") + rect(940, 624, 660, 176, "#5a4838") + rect(780, 700, 160, 14, "#7a6046") + rect(780, 714, 160, 86, "#4a3a2c") + rect(980, 700, 20, 100, "#3a2c20") if False else ""
    b += rect(940, 600, 660, 20, "#8a6e4e") + rect(940, 620, 660, 180, "#4a3a2c") + rect(780, 700, 160, 16, "#8a6e4e") + rect(780, 716, 160, 84, "#3a2c22")
    b += rect(1100, 360, 0, 0, "#000") if False else ""
    b += p3_tint("#0c1850", .3)
    b += MAR(1020, 700, 1.0, -1, sit=True, tilt=-2, arm=[(-10, 70), (-40, 100)])
    b += LUK(660, 800, 1.05, 1, hat=None, arm=[(26, 50), (60, 20)]) + g(papakha("#15100d", "#a62a2a")(0, 0), 726, 560, .9)
    b += g(papakha("#15100d", "#a62a2a")(0, 0), 660 + 6 * 1.05 + 15, 800 - 262 * 1.05 + 70 * 1.05 + 10, .9) if False else ""
    b += p3_tint("#0c1850", .0)
    return svg(b)



# ------------------------------------------------------------------ 55
def p55():
    b = vgrad(0, 0, W, 600, "#050a22", "#16224a") + stars(8, 45, 380) + p3_stars_moon(8, 380, 150, True, 0) + hill(580, "#0c1226", 4, 16)
    b += vgrad(0, 640, W, 260, "#1e2844", "#080b16") + tufts(3, 780, 890, 24, "#2a3a5a")
    b += rect(900, 160, 700, 560, "#4a3e3c") + "".join(rect(900, 220 + k * 80, 700, 4, "#352c2a") for k in range(6)) + path("M860 170 L1640 170 L1640 80 L960 80 Z", "#5a5028") + rect(900, 700, 700, 120, "#2a2220")
    b += rect(1086, 366, 270, 244, "#20160f", 4) + rect(1100, 380, 242, 216, "#07050a")
    b += ell(1218, 520, 44, 50, "#ecebe4") + path("M1176 520 C1170 590 1180 596 1230 596 L1262 596 C1268 560 1262 540 1258 520 Z", "#c8c6c0") + ell(1200, 534, 20, 28, "#4a3432") + circ(1192, 528, 2.4, "#1a1010")
    b += rect(1076, 600, 290, 18, "#3a2a22")
    b += fence(0, 900, 800, 100, "#4a4a5a", 3)
    b += LUK(950, 810, 1.0, 1, tilt=5, arm=[(60, 24), (130, 52)], arm2=[(-4, 62), (10, 112)])
    b += p3_tint("#050c30", .38)
    return svg(b)


# ------------------------------------------------------------------ 56
def p56():
    b = mountains(470, 7, far="#c0a0a8", mid="#a8869a", snow="#fde6d2", sky=("#f2a060", "#fcdc98"))
    b += glow(230, 500, 560, "#ffe2a0", .8) + circ(230, 496, 62, "#fff0c0") + hill(500, "#9a7a50", 3, 14)
    b += vgrad(0, 500, W, 400, "#d6b068", "#8a6a3c") + tufts(2, 600, 890, 40, "#7a5a30")
    b += "".join(p3_sunflower(x, 700, h, 1) for x, h in ((880, 310), (960, 350), (1040, 300)))
    b += rect(1080, 230, 520, 470, "#e0c898") + path("M1040 236 L1130 130 L1600 130 L1600 236 Z", "#b09a44") + rect(1100, 700, 500, 12, "#7a5a38") + "".join(rect(px, 712, 16, 100, "#5a4028") for px in (1110, 1300, 1500))
    b += rect(1330, 400, 130, 300, "#2a1a10") + glow(1395, 560, 200, "#ffb860", .5) + rect(1130, 400, 100, 90, "#3c3640") + line(1180, 400, 1180, 490, "#e0c898", 5)
    b += line(1130, 706, 1090, 806, "#6a4a2c", 8) + line(1190, 706, 1150, 806, "#6a4a2c", 8) + "".join(line(1120 - k * 8, 726 + k * 24, 1180 - k * 8, 726 + k * 24, "#6a4a2c", 6) for k in range(4))
    b += ell(560, 826, 130, 14, "#3a2a1c", op(.3)) + ell(930, 836, 110, 12, "#3a2a1c", op(.3))
    b += p3_log(850, 822, 200, 56)
    b += OLEN(520, 820, 1.05, 1, mode="home", arm=[(14, 66), (22, 116)], tilt=3, e="") if False else OLEN(520, 820, 1.05, 1, mode="army", tilt=3)
    b += ERO(850, 822, 1.1, 1, sit=True, arm=[(40, 50), (74, 70)])
    b += p3_bottle(1010, 822, .8)
    b += ell(1290, 704, 24, 5, "#3a2a1c", op(.25))
    b += MAR(1296, 700, 1.0, 1, arm=[(30, 50), (46, 100)], tilt=-2)
    b += line(1342, 548, 1342, 596, "#3a2614", 3) + path("M1320 598 L1366 598 L1362 650 L1324 650 Z", "#8a6a40") + ell(1343, 598, 23, 5, "#4a7a9a")
    b += p3_sunflower(60, 880, 380, 1) + p3_sunflower(150, 900, 330, 1) + p3_sunflower(1560, 900, 360, 1)
    b += p3_tint("#ff9a30", .1)
    return svg(b)


# ------------------------------------------------------------------ 57
def p57():
    b = vgrad(0, 0, W, 560, "#070c26", "#1c2850") + stars(9, 60, 380) + hill(560, "#0e1426", 3, 18)
    b += "".join(tree(x, 620, h, "#0e0c14", ("#162636", "#12202c", "#1c3040"), x) + "".join(circ(x + (k * 37 % 120) - 60, 620 - h * .64 + (k * 53 % 100) - 50, 8, "#6a2a2a") for k in range(7)) for x, h in ((120, 360), (420, 300), (1000, 330)))
    b += vgrad(0, 620, W, 280, "#1e2840", "#0a0d18") + fence(0, 1600, 700, 80, "#2a2a3a", 3)
    b += rect(260, 720, 1240, 26, "#8a6a44") + rect(260, 746, 1240, 74, "#3a2c20") + "".join(rect(x, 560, 14, 160, "#6a5034") for x in (1230, 1380, 1520)) + rect(1220, 556, 310, 14, "#6a5034")
    b += p3_bottle(330, 720, .9) + p3_jug(900, 720, .8) + g(ell(0, -12, 46, 12, "#c89048") + ell(0, -20, 38, 10, "#d8a860"), 990, 720, 1.0) + lamp(740, 720, .55, "#c8603c", False)
    b += ERO(500, 820, 1.1, 1, sit=True, arm=[(70, -30), (130, -70)], arm2=[(40, 50), (74, 20)], tilt=-4)
    b += g(path("M-14 -22 L14 -22 L10 0 L-10 0 Z", "#d8d0c0"), 500 + 82 * 1.1, 820 - (262 - 20 - 20) * 1.1 - 0, 1.0) if False else ""
    b += OLEN(1130, 820, 1.1, -1, mode="home", sit=True, tilt=4)
    b += p3_dark(760, 600, 1000, .82) + glow(740, 600, 380, "#ffc060", .4)
    return svg(b)


# ------------------------------------------------------------------ 58
def p58():
    b = vgrad(0, 0, W, 560, "#060a20", "#16204a") + stars(10, 70, 400) + moon(1450, 110, 36) if False else vgrad(0, 0, W, 560, "#060a20", "#16204a") + stars(10, 70, 400) + hill(560, "#0c1226", 6, 16)
    b += tree(1380, 700, 430, "#0e0c14", ("#162636", "#12202c", "#1c3040"), 5) + "".join(circ(1380 + (k * 47 % 200) - 100, 700 - 290 + (k * 61 % 140) - 70, 9, "#8a2a2a") for k in range(9))
    b += vgrad(0, 640, W, 260, "#1e2840", "#080b14") + fence(0, 1200, 700, 90, "#2a2a3a", 3) + tufts(2, 780, 890, 30, "#1a2a3a")
    b += g(p3_dog(0, 0, 1, -1, "#0a0c14"), 230, 700, .4)
    b += p3_clip(0, 0, W, 806, ERO(540, 806 + 101, 1.1, 1, sit=True, arm=[(60, 10), (124, -36)], arm2=[(44, 30), (104, -4)], tilt=-3))
    b += path("M540 796 Q630 758 706 796", "none", "#3a3228", 38) + path("M706 796 Q640 818 560 804", "none", "#2e281f", 32) + ell(712, 800, 24, 12, INK) + ell(556, 806, 24, 11, INK) + p3_bottle(630, 800, .8)
    b += p3_lantern(800, 806, 1.0)
    b += rect(980, 706, 100, 100, "#6a4a2c", 4) if False else g(rect(-50, -100, 100, 14, "#7a5a38") + rect(-42, -86, 12, 86, "#5a4028") + rect(30, -86, 12, 86, "#5a4028"), 1040, 806, 1.0)
    b += OLEN(1040, 806, 1.05, -1, mode="home", sit=True, tilt=3, arm=[(20, 50), (46, -14)])
    b += p3_dark(800, 700, 1050, .82) + glow(800, 740, 320, "#ffc060", .3)
    return svg(b)


# ------------------------------------------------------------------ 59
def p59():
    b = vgrad(0, 0, W, 700, "#10202c", "#2c4a54", "#4a6a6a") + glow(1090, 170, 280, "#dcecf0", .35) + circ(1090, 170, 52, "#e8f0ea")
    b += vgrad(0, 640, W, 260, "#1a2c2c", "#080e10")
    r = R(5)
    for k in range(70):
        b += ell(r.uniform(-40, 760), r.uniform(120, 740), r.uniform(60, 130), r.uniform(40, 90), r.choice(["#0e1c16", "#122418", "#0a1612", "#16281c"]))
    for k in range(14):
        x0, y0 = r.uniform(300, 900), r.uniform(60, 300)
        b += path(f"M{x0:.0f} {y0:.0f} q{r.uniform(60,140):.0f} {r.uniform(-60,40):.0f} {r.uniform(160,320):.0f} {r.uniform(-40,80):.0f}", "none", "#0c1612", r.uniform(5, 11))
    b += "".join(line(x, 700, x + r.uniform(-12, 12), 700 - r.uniform(200, 340), "#0a1410", 4, op(.8)) for x in range(840, 1560, 18))
    b += tufts(4, 760, 890, 24, "#1a2c26")
    b += ellb(1230, 700) + "".join(ell(1000 + k * 70, 722, 20, 11, "#0a0f10") for k in range(0))
    b += p3_log(560, 760, 300, 46, "#2a2018")
    b += man(540, 756, .95, 1, coat="#7a3a30", trousers="#2a2420", hair="#3a2a1c", style="short", moust="#3a2a1c", sit=True, wide=1.05, hat=papakha("#2a2018"), arm=[(40, 20), (90, -10)], arm2=[(30, 30), (80, 10)])
    b += p3_rifle(640, 640, .9)
    b += p3_log(560, 780, 300, 44, "#3a2c20")
    b += p3_tint("#04101c", .2)
    b += "".join(path(f"M{x} 860 q{r.uniform(-10,10):.0f} -{h*.5:.0f} {r.uniform(-18,18):.0f} -{h}", "none", "#0c1812", 4) for x, h in ((int(1010 + k * 14), r.uniform(120, 260)) for k in range(36)))
    return svg(b)


def ellb(x, y):
    """sow and four piglets in silhouette."""
    c = "#070b0c"
    b = ell(x, y - 40, 96, 48, c) + ell(x - 106, y - 36, 38, 32, c) + path(f"M{x-136} {y-44} l-34 12 l8 22 l30 -4 Z", c) + path(f"M{x-100} {y-62} l-4 -26 l18 14 Z", c)
    b += "".join(rect(x + dx, y - 12, 14, 40, c) for dx in (-60, -20, 30, 66))
    for k, (dx, s) in enumerate(((140, 1.0), (200, .9), (250, .85), (300, .8))):
        b += ell(x + dx, y + 2, 32 * s, 20 * s, c) + ell(x + dx - 30 * s, y - 2, 14 * s, 12 * s, c) + "".join(rect(x + dx + d * s, y + 10, 7, 22, c) for d in (-18, 14))
    return b


# ------------------------------------------------------------------ 60
def p60():
    b = mountains(430, 12, far="#4a5a88", mid="#38487a", snow="#b8c6e0", sky=("#0a1030", "#26366a"))
    b += stars(11, 60, 330) + glow(900, 200, 320, "#dce4ff", .3) + path("M900 150 A52 52 0 0 0 900 254 Z", "#f2eed2") + ""
    b += vgrad(0, 430, W, 470, "#4a5a8a", "#8a9ac0")
    b += p3_roadpoly(430, 720, 880, 900, 180, 1500, "#a8b8d8") + p3_roadpoly(470, 760, 840, 900, 340, 1260, "#bccae4")
    for hx, hy, hs, wc in ((1000, 470, .4, "#7a80a0"), (760, 468, .34, "#7a80a0"), (1230, 520, .62, "#8a90ac"), (1560, 640, 1.2, "#9094b0")):
        b += hut(hx, hy, hs, wall_=wc, roof="#3e4260", lit=False)
    b += fence(1300, 1600, 560, 50, "#6a6a88", 4)
    b += rect(0, 250, 660, 450, "#6a6a88") + path("M-20 256 L40 130 L660 130 L720 256 Z", "#3e4260") + rect(260, 330, 130, 110, "#2a2c44") + rect(0, 700, 700, 20, "#8a7a64") + rect(0, 720, 700, 100, "#3a3448")
    b += ERO(260, 820, 1.1, 1, sit=True, tilt=-2, arm=[(14, 70), (44, 60)]) + OLEN(470, 820, 1.1, 1, mode="home", sit=True, tilt=-2)
    b += p3_tint("#0a1450", .34)
    b += glow(900, 200, 120, "#fff6cc", .25)
    return svg(b)


PICS = {"41_olenin_vanyusha_cart_street": p41, "42_vanyusha_grumbling": p42, "43_hut_passage_ulita": p43, "44_cornet_back_from_fishing": p44, "45_olenin_room_night_candle": p45, "46_eroshka_at_window": p46, "47_eroshka_bows_to_icons": p47, "48_vanyusha_unpacks_room": p48, "49_maryanka_water_yoke_gate": p49, "50_maryanka_angry_yard": p50, "51_tattoo_square_dusk": p51, "52_lukashka_girls_circle": p52, "53_ulita_old_women_bench_night": p53, "54_lukashka_maryanka_porch": p54, "55_lukashka_under_window_night": p55, "56_olenin_yard_maryanka_enters_hut": p56, "57_eroshka_olenin_porch_chikhir": p57, "58_eroshka_olenin_bottle_lantern": p58, "59_boar_tale_thicket_silhouette": p59, "60_sleeping_stanitsa_moon_song": p60}
