#!/usr/bin/env python3
"""The illustrations of The Black Monk: art/*.svg (1600x900) and the two covers (3000x3000). The great garden, the park above the river, the rye
field, the black monk, and the bay at Sevastopol. Nothing painful is shown (the death is the garden remembered). No words in the pictures (only
the year 1862 that is planted in plum trees): they serve both languages. Run in this folder, then render.py."""
import math, os, random

W, H = 1600, 900
INK, GOLD, LAMP, RED, CREAM = "#14101c", "#c79a4a", "#ffcf7a", "#9c3b30", "#f1e6cc"
SKIN, WOOD, WOOD2 = "#e2b793", "#6b3426", "#4a231c"
KHAIR, THAIR, MONKBLK = "#7a5230", "#2a1a14", "#0f0c14"

def R(s): return random.Random(s)
def op(o): return f'opacity="{o}"'
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e="", rot=0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'


_ids = [0]
def sky(c1, c2, x=0, y=0, w=W, h=H):
    _ids[0] += 1
    i = f"g{_ids[0]}"
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            + rect(x, y, w, h, f"url(#{i})"))


def glow(x, y, r, col=LAMP, o=0.6):
    _ids[0] += 1
    i = f"r{_ids[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#08050a" stop-opacity=".55"/></radialGradient></defs>'
             f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


def stars(seed, n=120, y1=520, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, y1), r.uniform(.8, 2.8), CREAM, op(f"{r.uniform(.25, .9):.2f}")) for _ in range(n))


def room(wall, floor, fy=640, stripe=None):
    b = sky(wall, "#1c1620", 0, 0, W, fy + 40)
    if stripe:
        b += "".join(rect(x, 0, 14, fy, stripe, 0, op(.22)) for x in range(30, W, 90))
    b += rect(0, fy, W, H - fy, floor) + rect(0, fy - 14, W, 18, "#00000055")
    b += "".join(line(x, fy, 800 + (x - 800) * 1.7, H, "#00000033", 3) for x in range(-200, 1800, 140))
    return b


def window(x, y, w, h, s1="#7f8ca3", s2="#c0c4c8", curtain=None, extra="", frame="#d8cbb0"):
    b = rect(x - 16, y - 16, w + 32, h + 32, frame) + sky(s1, s2, x, y, w, h) + extra
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 10) + line(x, y + h * .36, x + w, y + h * .36, frame, 9) + rect(x - 34, y + h + 14, w + 68, 18, frame)
    if curtain:
        b += path(f"M{x-40} {y-30} L{x+w*.22} {y-30} Q{x+w*.12} {y+h*.5} {x-14} {y+h*.7} L{x-40} {y+h*.7} Z", curtain)
        b += path(f"M{x+w+40} {y-30} L{x+w*.78} {y-30} Q{x+w*.88} {y+h*.5} {x+w+14} {y+h*.7} L{x+w+40} {y+h*.7} Z", curtain)
    return b


def table(x, y, w, h=200, top=WOOD, leg=WOOD2):
    return rect(x + 20, y, 26, h, leg) + rect(x + w - 46, y, 26, h, leg) + rect(x + 14, y + 20, w - 28, 34, leg) + rect(x, y - 8, w, 30, top, 8)


def candle(x, y, s=1.0):
    return g(glow(0, -110, 300, LAMP, .6) + rect(-11, -78, 22, 78, CREAM) + path("M0 -130 Q22 -100 0 -80 Q-22 -100 0 -130 Z", "#ffd36a") + ell(0, -93, 5, 10, "#fff3c4")
             + ell(0, 2, 46, 11, GOLD) + path("M40 -2 q34 -8 18 -28", "none", GOLD, 8), x, y, s)


def paper(x, y, w, h, rot=0, lines=6, col="#efe6cf"):
    r = R(int(x * 7 + y))
    b = rect(-w / 2, -h / 2, w, h, col, 3)
    for i in range(lines):
        yy = -h / 2 + (i + 1) * h / (lines + 1)
        b += line(-w / 2 + 12, yy, -w / 2 + 12 + r.uniform(.5, .9) * (w - 24), yy, "#6b5a4a", max(2, h / 60))
    return g(b, x, y, rot=rot)


def quill(x, y, rot=0, s=1.0, col=CREAM):
    return g(path("M0 0 Q-8 -90 24 -190 Q44 -120 8 -30 Z", col) + line(0, 14, 22, -176, "#8a7a62", 4), x, y, s, rot=rot)


def chair(x, y, col=WOOD2, s=1.0):
    return g(rect(-90, -150, 180, 26, col, 6) + rect(-82, -130, 18, 130, col) + rect(64, -130, 18, 130, col) + rect(-82, -340, 18, 200, col) + rect(-82, -340, 110, 24, col, 10)
             + rect(-82, -270, 100, 18, col), x, y, s)


# ---------------------------------------------------------------- people (feet at 0,0; about 400 high; facing right)
def face(hx, hy, r=38, skin=SKIN, brow=INK, old=False, closed=False):
    b = circ(hx, hy, r, skin)
    if closed:
        b += path(f"M{hx+8} {hy-2} q9 6 18 0", "none", INK, 3)
    else:
        b += circ(hx + 17, hy - 2, 4, INK)
    b += path(f"M{hx+7} {hy-14} q11 -6 23 0", "none", brow, 4)
    b += path(f"M{hx+r-6} {hy} l14 15 l-13 4", "none", "#b98a6a", 4) + path(f"M{hx+12} {hy+22} q9 3 18 -2", "none", "#8a4a3a", 3)
    return b


def man(coat="#34405c", hair=KHAIR, long=True, legs="#1b1822", arm="down", closed=False):
    """Kovrin by default: young, long hair. arm: down, out (reaching forward), book, chest"""
    b = rect(-34, -150, 26, 150, legs) + rect(8, -150, 26, 150, legs) + ell(-14, -4, 34, 11, INK) + ell(30, -4, 34, 11, INK)
    b += path("M-50 -300 Q0 -324 50 -300 L62 -112 Q0 -96 -62 -112 Z", coat) + path("M-40 -290 Q-70 -230 -60 -172", "none", coat, 28) + circ(-59, -166, 13, SKIN)
    b += poly([(-20, -312), (0, -262), (20, -312)], CREAM)
    if long:
        b += path("M-34 -386 Q-62 -340 -44 -296 L-12 -306 L-20 -380 Z", hair)
    if arm == "out":
        b += path("M34 -290 Q70 -250 126 -262", "none", coat, 28) + circ(134, -264, 13, SKIN)
    elif arm == "book":
        b += path("M36 -290 Q56 -220 70 -224", "none", coat, 28) + poly([(52, -262), (118, -274), (126, -226), (60, -214)], "#7a2f30") + poly([(60, -256), (114, -266), (120, -230), (66, -220)], CREAM) + circ(70, -220, 13, SKIN)
    else:
        b += path("M40 -292 Q74 -232 62 -172", "none", coat, 28) + circ(60, -165, 13, SKIN)
    b += face(2, -350, closed=closed) + path("M-40 -348 Q-46 -400 4 -396 Q48 -398 42 -358 Q22 -380 -2 -374 Q-24 -370 -40 -348 Z", hair)
    return b


def tanya(dress="#e8e0ee", hair=THAIR, arm="down", closed=False, sash="#8a5a7a"):
    b = path("M-24 -250 Q0 -262 24 -250 L88 0 Q0 18 -88 0 Z", dress) + path("M-74 -34 Q0 -14 74 -34", "none", "#00000022", 6)
    b += path("M-24 -248 Q-36 -308 0 -310 Q36 -308 24 -248 Z", dress) + line(-24, -250, 24, -250, sash, 9) + path("M-28 -290 Q-54 -240 -38 -204", "none", dress, 19) + circ(-37, -197, 9, SKIN)
    if arm == "out":
        b += path("M26 -290 Q52 -256 100 -268", "none", dress, 19) + circ(108, -270, 9, SKIN)
    elif arm == "face":
        b += path("M26 -290 Q70 -266 34 -322", "none", dress, 19) + circ(32, -326, 11, SKIN)
    else:
        b += path("M28 -290 Q54 -240 38 -204", "none", dress, 19) + circ(37, -197, 9, SKIN)
    b += face(0, -344, 32, brow=INK, closed=closed) + path("M-36 -334 Q-44 -392 2 -386 Q42 -384 33 -346 Q18 -370 0 -364 Q-22 -362 -36 -334 Z", hair) + circ(-30, -360, 18, hair)
    return b


def yegor(coat="#6a5a42", arm="down", cap=True):
    """The old gardener: tall, broad, big-bellied, grey whiskers, high boots."""
    b = rect(-48, -150, 38, 150, "#3a2c24") + rect(14, -150, 38, 150, "#3a2c24") + rect(-50, -78, 42, 78, INK) + rect(12, -78, 42, 78, INK) + ell(-24, -4, 40, 13, INK) + ell(40, -4, 40, 13, INK)
    b += path("M-68 -318 Q0 -352 66 -316 Q122 -240 80 -128 Q0 -108 -72 -128 Q-92 -230 -68 -318 Z", coat) + "".join(circ(30 + (y + 220) * 0, y, 6, GOLD) for y in (-290, -250, -210, -170))
    if arm == "up":
        b += path("M52 -306 Q130 -320 120 -410", "none", coat, 36) + circ(121, -420, 18, SKIN) + path("M-54 -306 Q-130 -330 -112 -418", "none", coat, 36) + circ(-111, -428, 18, SKIN)
    elif arm == "out":
        b += path("M52 -300 Q100 -250 160 -268", "none", coat, 36) + circ(170, -270, 17, SKIN) + path("M-54 -306 Q-92 -240 -76 -176", "none", coat, 34) + circ(-75, -168, 16, SKIN)
    elif arm == "head":
        b += path("M52 -306 Q112 -330 40 -392", "none", coat, 36) + path("M-54 -306 Q-112 -330 -40 -392", "none", coat, 36)
    else:
        b += path("M56 -306 Q96 -240 80 -176", "none", coat, 34) + circ(79, -168, 16, SKIN) + path("M-54 -306 Q-92 -240 -76 -176", "none", coat, 34) + circ(-75, -168, 16, SKIN)
    b += face(0, -376, 42, brow="#cfc8bc") + path("M-8 -372 Q-30 -318 14 -326 Q4 -344 12 -366 Z", "#d8d2c8") + path("M14 -352 Q30 -362 46 -348", "none", "#d8d2c8", 8)
    b += path("M-44 -374 Q-52 -420 -20 -416 Q-34 -398 -28 -366 Z", "#d8d2c8")
    if cap:
        b += path("M-46 -398 Q-40 -440 8 -436 Q46 -434 46 -402 Z", "#3a3a34") + path("M34 -404 L66 -396", "none", INK, 9)
    if arm == "head":
        b += circ(34, -394, 17, SKIN) + circ(-36, -394, 17, SKIN)
    return b


def monk(op_=1.0, float_=True):
    """The black monk: arms crossed, bare grey head, black brows, bare feet that do not touch the ground."""
    y = -40 if float_ else 0
    b = ""
    if float_:
        b += glow(0, -200, 300, "#b8c4e8", .28)
    b += path(f"M-40 {-300+y} Q0 {-326+y} 40 {-300+y} L78 {-30+y} L46 {-44+y} L30 {-16+y} L6 {-40+y} L-24 {-14+y} L-46 {-40+y} L-80 {-20+y} Z", MONKBLK)
    b += ell(-16, -4 + y, 15, 8, "#cfb4a0") + ell(18, -2 + y, 15, 8, "#cfb4a0")
    b += path(f"M-44 {-292+y} Q-62 {-220+y} -6 {-222+y} L28 {-250+y}", "none", "#1e1a28", 26) + path(f"M44 {-292+y} Q62 {-212+y} 4 {-220+y} L-28 {-252+y}", "none", "#26222f", 24)
    b += circ(32, -253 + y, 11, "#d9c6b6") + circ(-31, -255 + y, 11, "#d9c6b6")
    b += ell(2, -346 + y, 32, 40, "#ddd0c4") + path(f"M-32 {-342+y} Q-44 {-398+y} 4 {-392+y} Q40 {-390+y} 36 {-362+y} Q16 {-380+y} -4 {-372+y} Q-22 {-362+y} -24 {-318+y} Z", "#b9bcc4")
    b += path(f"M2 {-358+y} q11 -9 24 -2 M-20 {-357+y} q9 -6 16 -2", "none", INK, 5) + circ(15, -347 + y, 3.6, INK) + circ(-10, -347 + y, 3.2, INK)
    b += path(f"M6 {-344+y} l6 17 l-8 3", "none", "#a89484", 3.5) + path(f"M-8 {-314+y} Q4 {-308+y} 20 {-318+y}", "none", "#6a4a4a", 3)
    return f'<g opacity="{op_}">{b}</g>'


# ---------------------------------------------------------------- nature and things
def tree(x, y, h=260, leaf="#3f6a48", blossom=None, seed=1, trunk="#4a3428"):
    r = R(seed)
    b = line(x, y, x, y - h * .55, trunk, max(6, h * .06)) + line(x, y - h * .35, x - h * .18, y - h * .62, trunk, max(4, h * .03)) + line(x, y - h * .42, x + h * .2, y - h * .66, trunk, max(4, h * .03))
    for _ in range(11):
        b += circ(x + r.uniform(-.24, .24) * h, y - h * .7 + r.uniform(-.2, .16) * h, r.uniform(.11, .18) * h, leaf, op(.92))
    if blossom:
        for _ in range(34):
            b += circ(x + r.uniform(-.34, .34) * h, y - h * .7 + r.uniform(-.3, .24) * h, r.uniform(.014, .03) * h, blossom)
    return b


def pine(x, y, h=420, col="#1d3430", roots=True, seed=1):
    r = R(seed)
    b = path(f"M{x-h*.035} {y} L{x-h*.012} {y-h} L{x+h*.012} {y-h} L{x+h*.04} {y} Z", "#4a2e24")
    for i in range(7):
        yy = y - h + i * h * .085
        w = h * (.07 + .03 * i) * r.uniform(.8, 1.2)
        b += path(f"M{x} {yy-h*.06} L{x+w} {yy+h*.07} Q{x} {yy+h*.025} {x-w} {yy+h*.07} Z", col)
    if roots:
        b += "".join(path(f"M{x} {y-14} q{dx*.5:.0f} {-10} {dx:.0f} {dy:.0f} q{dx*.12:.0f} 14 {dx*.2:.0f} 40", "none", "#4a2e24", h * .022) for dx, dy in ((-h * .2, 16), (-h * .09, 30), (h * .11, 26), (h * .22, 12)))
    return b


def flowerbed(x0, x1, y0, y1, n, seed, cols=("#e8a0a8", "#f6f0e8", "#c0405a", "#f0c050", "#8a6ac0", "#2a1830"), s=1.0):
    r = R(seed)
    pts = sorted(((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    b = ""
    for x, y in pts:
        c = cols[r.randrange(len(cols))]
        k = s * r.uniform(.8, 1.25)
        b += line(x, y, x + r.uniform(-4, 4), y - 30 * k, "#3f6a3c", 4 * k) + ell(x - 7 * k, y - 8 * k, 9 * k, 4 * k, "#4f7a46")
        if r.random() < .45:      # a tulip
            b += path(f"M{x-10*k} {y-48*k} L{x-4*k} {y-38*k} L{x} {y-50*k} L{x+4*k} {y-38*k} L{x+10*k} {y-48*k} Q{x+12*k} {y-26*k} {x} {y-26*k} Q{x-12*k} {y-26*k} {x-10*k} {y-48*k} Z", c)
        else:
            b += "".join(circ(x + 8 * k * math.cos(a * 1.256), y - 34 * k + 8 * k * math.sin(a * 1.256), 7.5 * k, c) for a in range(5)) + circ(x, y - 34 * k, 5 * k, GOLD)
    return b


def smoke(seed, n, y0, y1, o=.2, col="#8a8490"):
    r = R(seed)
    return "".join(ell(r.uniform(-50, W + 50), r.uniform(y0, y1), r.uniform(70, 170), r.uniform(24, 58), col, op(o)) for _ in range(n))


def rye(seed, y0, y1, n=700, col=("#a8a458", "#8f9a52", "#bcae62"), h=60):
    r = R(seed)
    pts = sorted(((r.uniform(-20, W + 20), r.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    b = ""
    for x, y in pts:
        k = .45 + .8 * (y - y0) / max(1, y1 - y0)
        c = col[r.randrange(len(col))]
        top = x + r.uniform(8, 22) * k
        b += path(f"M{x:.0f} {y:.0f} Q{x:.0f} {y-h*k*.6:.0f} {top:.0f} {y-h*k:.0f}", "none", c, 3 * k) + ell(top + 3 * k, y - h * k - 6 * k, 3.6 * k, 11 * k, c)
    return b


def horse(x, y, col="#4a2e22", s=1.0, flip=1):
    b = ell(0, -170, 118, 58, col) + "".join(path(f"M{x_} -140 L{x_+k} -70 L{x_+k-6} 0", "none", col, 19) + ell(x_ + k - 2, -4, 17, 8, INK) for x_, k in ((-76, -8), (-42, 8), (48, -4), (84, 10)))
    b += path("M60 -200 L138 -312 L212 -262 L192 -240 L146 -252 L112 -150 Z", col) + poly([(132, -308), (140, -342), (156, -306)], col) + circ(160, -284, 5, INK)
    b += path("M136 -308 Q96 -280 76 -206", "none", INK, 16) + path("M-112 -188 q-56 20 -46 100", "none", INK, 24)
    return g(b, x, y, s, flip)


def wheels(xs, y, r, col=INK):
    return "".join(circ(x, y, r, "none", f'stroke="{col}" stroke-width="12"') + "".join(line(x, y, x + (r - 4) * math.cos(a), y + (r - 4) * math.sin(a), col, 5) for a in [i * math.pi / 4 for i in range(8)]) + circ(x, y, 12, col) for x in xs)


def carriage(x, y, s=1.0, closed=False, body="#3a2a30"):
    b = path("M-180 -170 Q-170 -90 -80 -92 L90 -92 Q160 -100 170 -170 Z", body) + wheels((-130, 108), -62, 66)
    if closed:
        b += rect(-150, -320, 280, 170, body, 40) + rect(-100, -290, 80, 74, LAMP, 14) + rect(10, -290, 80, 74, "#33384a", 14)
    else:
        b += path("M-180 -170 Q-230 -300 -120 -290 L-96 -170 Z", INK)
    h = horse(390, 0, "#5a3524")
    return g(h + b + line(150, -150, 300, -170, INK, 8), x, y, s)


def piano(x, y, s=1.0, col="#17101a"):
    return g(path("M-190 -190 L130 -190 Q190 -190 190 -150 Q120 -130 130 -96 L-190 -96 Z", col) + rect(-190, -120, 220, 24, CREAM) + "".join(rect(-182 + i * 17, -120, 7, 15, INK) for i in range(12))
             + rect(-180, -96, 18, 96, col) + rect(100, -96, 18, 96, col) + poly([(-150, -190), (160, -190), (100, -300)], col, op(.9)), x, y, s)


def violin(x, y, s=1.0, rot=0):
    return g(ell(0, 0, 26, 34, "#a8602c") + ell(0, -44, 20, 24, "#a8602c") + rect(-5, -118, 10, 62, INK) + line(0, -110, 0, 26, CREAM, 2) + line(-66, -20, 62, -62, "#d8c8a8", 5), x, y, s, rot=rot)


def armchair(x, y, col="#6a2c34", s=1.0):
    return g(rect(-120, -330, 240, 250, col, 70) + rect(-140, -150, 280, 90, col, 30) + rect(-160, -200, 60, 150, "#7a3640", 26) + rect(100, -200, 60, 150, "#7a3640", 26) + rect(-132, -62, 20, 62, WOOD2) + rect(112, -62, 20, 62, WOOD2), x, y, s)


def sofa(x, y, col="#3c5a50", s=1.0):
    return g(rect(-300, -270, 600, 170, col, 40) + rect(-320, -150, 640, 94, col, 26) + rect(-340, -210, 72, 170, "#466a5e", 30) + rect(268, -210, 72, 170, "#466a5e", 30) + "".join(rect(px, -60, 22, 60, WOOD2) for px in (-296, 274)), x, y, s)


def glass(x, y, col="#8a1f32", s=1.0):
    return g(path("M-22 -110 L22 -110 Q24 -62 0 -58 Q-24 -62 -22 -110 Z", "#dfe8ee", e=op(.55)) + path("M-19 -92 L19 -92 Q18 -64 0 -62 Q-18 -64 -19 -92 Z", col) + line(0, -58, 0, -8, "#cfdae2", 6) + ell(0, -5, 26, 6, "#cfdae2"), x, y, s)


def cup(x, y, s=1.0):
    return g(path("M-34 -48 L34 -48 Q30 -8 0 -8 Q-30 -8 -34 -48 Z", "#f6f2ea") + path("M32 -42 q26 0 6 24", "none", "#f6f2ea", 8) + line(-32, -38, 32, -38, "#33557a", 5) + ell(0, -4, 52, 8, "#f6f2ea"), x, y, s)


def bench(x, y, s=1.0, col="#6a4a34"):
    return g(rect(-200, -110, 400, 22, col, 6) + rect(-200, -204, 400, 20, col, 6) + rect(-200, -162, 400, 20, col, 6) + "".join(rect(px, -200, 18, 200, "#4a3226") for px in (-186, 168)), x, y, s)


def moon(x, y, r=60, col="#eef0dc"):
    return glow(x, y, r * 6, col, .35) + circ(x, y, r, col) + circ(x - r * .3, y - r * .2, r * .18, "#d4d8c0") + circ(x + r * .25, y + r * .3, r * .24, "#d4d8c0")


def column(x, y_top, y_bot, w_top, w_bot, seed=5):
    """The black whirlwind: a column of turning bands from the earth to the sky."""
    r = R(seed)
    b = path(f"M{x-w_top} {y_top} C{x-w_top*.2} {y_top+(y_bot-y_top)*.35} {x-w_top*.7} {y_top+(y_bot-y_top)*.65} {x-w_bot} {y_bot} L{x+w_bot} {y_bot} C{x+w_top*.15} {y_top+(y_bot-y_top)*.65} {x-w_top*.05} {y_top+(y_bot-y_top)*.35} {x+w_top} {y_top} Z", MONKBLK, e=op(.86))
    for i in range(26):
        t = i / 26
        yy = y_top + (y_bot - y_top) * t
        w = w_top * (1 - t) ** 1.6 + w_bot * 1.3 + 10
        cx = x - w_top * .12 * math.sin(t * 3.14)
        b += path(f"M{cx-w*r.uniform(.7,1.15)} {yy} Q{cx} {yy+w*r.uniform(.14,.3)} {cx+w*r.uniform(.7,1.15)} {yy-r.uniform(4,22)}", "none", r.choice(("#1c1826", "#2e2a3e", MONKBLK)), r.uniform(5, 13), op(.8))
    return b


def snow(seed, n, x0, y0, w, h):
    r = R(seed)
    return "".join(circ(x0 + r.uniform(0, w), y0 + r.uniform(0, h), r.uniform(2, 5), "#ffffff", op(.8)) for _ in range(n))


def scraps(seed, n, cx, cy, sx, sy, s=1.0):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, y = cx + r.gauss(0, sx), cy + r.gauss(0, sy)
        pts = [(x + s * r.uniform(-30, 30), y + s * r.uniform(-20, 20)) for _ in range(r.choice((3, 4)))]
        b += poly(pts, r.choice(("#f2ead4", "#e4d6b4", "#fbf6e8"))) + line(x - 10 * s, y, x + 9 * s, y + r.uniform(-4, 4), "#5a4a40", 2.5 * s)
    return b


# ---------------------------------------------------------------- the pictures
PICTURES = {}
def pic(f):
    PICTURES[f.__name__[1:]] = f
    return f


@pic
def p01_road_to_borisovka():
    b = sky("#8fb6d8", "#f2e6c8") + circ(1330, 150, 70, "#fff4c8") + glow(1330, 150, 460, "#fff0b8", .6)
    b += path("M0 520 Q400 430 820 505 T1600 480 L1600 900 L0 900 Z", "#9ab46a") + path("M0 600 Q500 540 1000 610 T1600 590 L1600 900 L0 900 Z", "#7c9c54")
    b += path("M-40 860 Q420 720 840 700 Q1200 680 1180 560 L1220 556 Q1300 720 900 760 Q500 800 240 900 L-40 900 Z", "#c9a878")
    r = R(11)
    for x in (80, 190, 300, 1340, 1450, 1560):
        h = r.uniform(260, 380); y = 640
        b += line(x, y, x + 8, y - h, "#ece8dc", 17) + "".join(line(x - 6 + 8 * k / h, y - k, x + 6 + 8 * k / h, y - k - 3, "#3a342c", 4) for k in range(30, int(h), 36))
        b += "".join(circ(x + 8 + r.uniform(-60, 60), y - h + r.uniform(-60, 90), r.uniform(18, 34), r.choice(("#a8c860", "#8cb450", "#bcd478")), op(.85)) for _ in range(14))
    b += g(man("#34405c", arm="book"), 640, 700, .55) + carriage(660, 795, .85)
    b += flowerbed(900, 1580, 800, 890, 60, 12, ("#f6e060", "#ffffff", "#8a9ae0"), .7)
    return b


@pic
def p02_house_and_park():
    b = sky("#7f9ec0", "#e8d8c0") + "".join(pine(x, 520, h, "#2f4a44", False, x) for x, h in ((1000, 260), (1080, 330), (1170, 280), (1270, 360), (1370, 300), (1480, 350), (1570, 280)))
    b += path("M0 520 L1600 500 L1600 900 L0 900 Z", "#6f8c54")
    # the house
    b += rect(90, 250, 740, 330, "#e6d3a8") + poly([(250, 250), (460, 150), (670, 250)], "#e6d3a8") + path("M236 256 L460 146 L684 256", "none", "#8a4a38", 18) + rect(70, 232, 780, 26, "#8a4a38")
    b += "".join(rect(x, y, 56, 82, "#4a5470") + line(x + 28, y, x + 28, y + 82, "#e6d3a8", 5) for x in (120, 200, 724, 784 - 6) for y in (292, 440))
    b += "".join(rect(x, 292, 50, 82, "#4a5470") for x in (322, 435, 548)) + rect(430, 440, 62, 140, WOOD2, 30)
    b += "".join(rect(x, 262, 28, 318, "#f6efdc") + rect(x - 8, 262, 44, 14, "#f6efdc") + rect(x - 8, 566, 44, 14, "#f6efdc") for x in (282, 380, 514, 612))
    b += rect(250, 580, 420, 26, "#cfc0a0") + rect(230, 606, 460, 24, "#bfae8c")
    lion = ell(0, -34, 54, 32, "#d8ccb0") + circ(42, -70, 30, "#c9b894") + circ(46, -68, 20, "#d8ccb0") + rect(24, -30, 18, 30, "#d8ccb0") + rect(-46, -26, 60, 26, "#d8ccb0", 12) + circ(54, -72, 3, INK) + circ(-14, -40, 12, "#a89878")
    b += g(lion, 190, 630) + g(lion, 730, 630, 1, -1) + g(man("#17151c", long=False), 540, 606, .42)
    # the park falls to a clay bank and the river
    b += path("M980 600 Q1180 560 1600 600 L1600 700 Q1280 690 1120 760 Z", "#a8683c") + path("M1060 900 Q1070 760 1230 720 Q1420 680 1600 700 L1600 900 Z", "#5d7f9a")
    b += "".join(line(x, y, x + 80, y, "#cfe0ea", 4, op(.5)) for x, y in ((1220, 760), (1380, 790), (1180, 830), (1460, 850), (1310, 872)))
    b += pine(1160, 640, 360, seed=3) + pine(1520, 630, 420, seed=4) + path("M1330 780 q20 -20 40 0 q20 -20 40 0", "none", INK, 5) + path("M1420 740 q16 -16 32 0 q16 -16 32 0", "none", INK, 4)
    b += flowerbed(40, 940, 700, 890, 170, 21)
    return b + path("M360 900 L430 630 L520 630 L640 900 Z", "#d9c49a")


@pic
def p03_whimsical_garden():
    b = sky("#9cc0dc", "#f4ecd4") + rect(0, 520, W, 380, "#7e9c56") + poly([(700, 520), (900, 520), (1180, 900), (420, 900)], "#d6c098")
    for x in (110, 1490):            # globe oaks and limes
        b += line(x, 640, x, 480, "#5a3a28", 20) + circ(x, 420, 96, "#4f7a44") + circ(x - 28, 390, 40, "#6a9456", op(.7))
    b += path("M260 640 Q240 420 300 180 Q360 420 340 640 Z", "#3f6a40") + line(300, 640, 300, 700, "#5a3a28", 18)     # a pear like a poplar
    b += line(500, 650, 500, 410, "#5a3a28", 16) + path("M370 440 Q500 300 630 440 Q600 420 565 440 Q532 418 500 440 Q468 418 435 440 Q402 420 370 440 Z", "#568448") + "".join(circ(x, y, 9, RED) for x, y in ((420, 415), (470, 385), (540, 372), (585, 412), (505, 420)))
    b += path("M690 540 Q800 330 910 540", "none", "#4f7a44", 42) + path("M728 545 Q800 420 872 545", "none", "#6a9456", 10)
    b += f'<text x="1180" y="520" font-family="Georgia, serif" font-size="176" font-weight="700" text-anchor="middle" fill="none" stroke="#3f6a40" stroke-width="22" stroke-linejoin="round">1862</text>'
    b += f'<text x="1180" y="520" font-family="Georgia, serif" font-size="176" font-weight="700" text-anchor="middle" fill="#5f8a48">1862</text>'
    r = R(31)
    b += "".join(circ(r.uniform(1000, 1360), r.uniform(405, 515), 5, "#6a3a70", op(.85)) for _ in range(30)) + "".join(line(x, 520, x, 580, "#5a3a28", 10) for x in (1040, 1130, 1230, 1320))
    # candelabrum of branches
    b += line(1400, 660, 1400, 430, "#5a3a28", 14) + "".join(path(f"M1400 {y} q{-w} 0 {-w} -90 M1400 {y} q{w} 0 {w} -90", "none", "#5a3a28", 11) + "".join(circ(1400 + s * w, y - 98, 20, "#6a9456") for s in (-1, 1)) for w, y in ((70, 520), (38, 590))) + circ(1400, 420, 22, "#6a9456")
    for x, y, s, f in ((620, 760, .62, 1), (1010, 700, .5, -1), (260, 820, .75, 1)):
        b += g(man("#a8764a", long=False, arm="out"), x, y, s, f)
    b += wheels((800,), 792, 28) + poly([(720, 720), (860, 720), (835, 780), (745, 780)], "#8a5a34") + line(860, 724, 920, 700, WOOD2, 9)
    b += flowerbed(40, 520, 720, 890, 110, 32) + flowerbed(1120, 1580, 720, 890, 110, 33)
    return b


@pic
def p04_smoke_orchard():
    b = sky("#0e1330", "#4a3a52") + stars(41, 140, 330) + rect(0, 420, W, 480, "#241c22")
    for i, (y, h) in enumerate(((470, 120), (540, 170), (640, 240), (790, 330))):
        n = 11 - i * 2
        for j in range(n):
            x = 800 + (j - (n - 1) / 2) * (150 + i * 75)
            b += tree(x, y, h, "#2c3a34", "#e8e0e8", 40 + i * 20 + j)
        b += smoke(400 + i, 16, y - 90, y + 20, .22)
        for j in range(n - 1):
            x = 800 + (j - (n - 2) / 2) * (150 + i * 75)
            if (i + j) % 2 == 0:
                s = .5 + i * .22
                b += glow(x, y + 6, 100 * s, "#ff8a3a", .7) + ell(x, y + 10, 46 * s, 13 * s, "#3a2018") + path(f"M{x-24*s} {y+8} Q{x-10*s} {y-36*s} {x} {y-8} Q{x+14*s} {y-46*s} {x+26*s} {y+8} Z", "#ff9a3a")
    b += g(man("#0c0a12", long=False, arm="out"), 1190, 700, .55, -1) + g(man("#0c0a12", long=False), 330, 640, .4)
    return b + smoke(42, 14, 780, 900, .18)


@pic
def p04b_two_in_smoke():
    b = sky("#141a38", "#5a4658") + stars(43, 90, 260)
    b += "".join(tree(x, 660, h, "#2a3832", "#efe8ee", x) for x, h in ((90, 420), (330, 330), (1250, 340), (1510, 430))) + smoke(44, 40, 420, 700, .2, "#9a929c")
    b += rect(0, 700, W, 200, "#2a2026") + glow(230, 740, 380, "#ff8a3a", .55)
    b += g(man("#2c3452", arm="out"), 640, 850, 1.45) + g(tanya("#6a5a78", arm="down", sash="#4a3a58") + path("M-30 -312 L-40 -352 L-14 -318 M30 -312 L40 -352 L14 -318", "none", "#4a3a58", 12), 940, 850, 1.45, -1)
    return b + smoke(45, 16, 780, 900, .22, "#9a929c")


@pic
def p05_dawn_walk():
    b = sky("#5a6a9a", "#f4c8a0") + glow(1180, 520, 620, "#ffe0a8", .7) + "".join(tree(x, 590, h, "#6a7a6a", "#f6eef2", x) for x, h in ((60, 300), (250, 250), (430, 200), (1180, 190), (1370, 260), (1550, 320)))
    b += smoke(51, 22, 470, 600, .2, "#e8dce0") + rect(0, 590, W, 310, "#7a8a5c") + poly([(660, 590), (860, 590), (1200, 900), (320, 900)], "#cfb490")
    b += g(man("#2c3452"), 700, 820, 1.05) + g(tanya("#c8b0cc", arm="out"), 850, 824, 1.05, -1)
    b += path("M300 190 q22 -20 44 0 q22 -20 44 0", "none", INK, 5) + path("M410 140 q16 -16 32 0 q16 -16 32 0", "none", INK, 4)
    return b + flowerbed(0, 360, 690, 890, 70, 52) + flowerbed(1180, 1600, 690, 890, 80, 53)


@pic
def p06_horse_apple_tree():
    b = sky("#3a4068", "#c89080") + rect(0, 600, W, 300, "#4a4a3c") + "".join(tree(x, 610, 220, "#34443a", "#e8dce4", x) for x in (90, 300, 1330, 1520)) + smoke(61, 24, 420, 640, .2)
    b += tree(900, 760, 640, "#40563e", "#fbf2f4", 62) + path("M886 560 q16 14 30 0 M884 590 q18 14 34 0 M884 620 q18 12 34 0", "none", "#d8b890", 9)
    b += horse(520, 780, "#5a3524", 1.15) + path("M722 460 Q800 560 900 590", "none", "#2a1c14", 7)
    b += g(yegor(arm="up"), 1210, 840, 1.2, -1) + "".join(line(x, y, x + dx, y + dy, CREAM, 6, op(.8)) for x, y, dx, dy in ((1100, 320, -40, -30), (1140, 270, -14, -46), (1290, 270, 20, -44), (1340, 320, 44, -26)))
    return b + smoke(63, 8, 800, 890, .18)


@pic
def p07_morning_tea():
    b = room("#b89a72", "#6a4030", 700, "#f4e4bc") + window(480, 80, 640, 460, "#9cc4e8", "#f8eccc", "#8c3a40", tree(620, 560, 360, "#6a9456", "#fbf0f2", 71) + tree(980, 560, 320, "#5a8450", "#fbf0f2", 72))
    b += glow(800, 300, 640, "#fff2c8", .4) + g(chair(0, 0), 250, 800, 1.2) + g(yegor("#7a6448", cap=False, arm="out"), 300, 820, 1.05) + g(chair(0, 0), 1340, 800, 1.2, -1) + g(man("#34405c", arm="out"), 1300, 820, 1.05, -1)
    b += table(460, 640, 680, 220, "#f2ecdc", "#7a4a34") + path("M460 640 L1140 640 L1160 700 L440 700 Z", "#f6f0e2")
    # samovar
    b += g(path("M-60 -180 Q-86 -80 -40 -40 L40 -40 Q86 -80 60 -180 Z", "#d8a448") + rect(-34, -214, 68, 36, "#c08c34", 8) + circ(0, -226, 14, "#c08c34") + rect(-26, -40, 52, 40, "#c08c34") + rect(-56, -6, 112, 14, "#a8782c") + path("M-66 -150 q-46 4 -20 54 M66 -150 q46 4 20 54", "none", "#a8782c", 10) + path("M50 -80 l46 10 l0 20", "none", "#a8782c", 9) + path("M-6 -240 q-24 -36 4 -66 q24 -30 0 -60", "none", "#ffffff", 8, op(.6)), 800, 634)
    b += cup(610, 640) + cup(990, 640) + g(ell(0, 0, 80, 14, "#f6f2ea"), 700, 650)
    b += "".join(path(f"M{x} {y} q-28 -34 0 -34 q28 0 0 34 q-34 -6 -22 -20 M{x} {y} q34 -6 22 -20", "none", "#c8863c", 10) for x, y in ((680, 648), (730, 640), (710, 622)))
    return b + g(flowers_vase(), 900, 636, .8)


def flowers_vase():
    return flowerbed(-60, 60, -50, -40, 14, 73, s=1.5) + path("M-40 -90 L40 -90 Q56 -20 22 0 L-22 0 Q-56 -20 -40 -90 Z", "#5a7f9c")


@pic
def p08_music_evening():
    b = sky("#2c3460", "#b87a70") + stars(81, 40, 200) + "".join(pine(x, 700, h, "#1c2c30", False, x) for x, h in ((60, 420), (170, 520), (290, 400)))
    b += rect(560, 80, 1040, 650, "#caa87c") + rect(540, 60, 1060, 36, "#7a3c30")
    b += rect(660, 160, 800, 470, "#ffd890", 10) + glow(1060, 380, 620, LAMP, .45) + "".join(line(x, 160, x, 630, "#8a6040", 12) for x in (660, 860, 1260, 1460)) + line(660, 160, 1460, 160, "#8a6040", 14)
    b += piano(970, 640, 1.15) + g(tanya("#f6eef6", arm="out"), 790, 636, .95) + g(tanya("#a8506a", hair="#7a4a28"), 1170, 636, .95, -1)
    b += g(man("#26202c", long=False, arm="out"), 1340, 640, .95, -1) + violin(1270, 372, .9, -62)
    for x, y in ((880, 250), (990, 220), (1100, 270), (560, 190)):
        b += ell(x, y, 13, 10, "#3a2c28") + line(x + 11, y, x + 11, y - 46, "#3a2c28", 4) + path(f"M{x+11} {y-46} q24 8 18 30", "none", "#3a2c28", 5)
    b += rect(0, 730, W, 170, "#4a3a34") + rect(0, 720, 640, 26, "#e8dcc0") + "".join(rect(x, 746, 24, 120, "#e8dcc0", 10) for x in range(20, 640, 76)) + rect(0, 860, 640, 20, "#e8dcc0")
    b += g(chair(0, 0), 330, 880, 1.15) + g(man("#34405c", arm="book", closed=True), 370, 880, 1.15)
    return b


@pic
def p09_legend_mirages():
    b = sky("#0c1034", "#d89868") + stars(91, 170, 420)
    b += circ(1420, 130, 46, "#c9603c") + glow(1420, 130, 180, "#ff9a60", .5) + "".join(circ(x, y, 7, CREAM) + glow(x, y, 40, CREAM, .6) for x, y in ((1090, 80), (1090, 230), (1030, 150), (1160, 160)))
    b += path("M0 600 Q300 520 620 590 Q900 640 1600 560 L1600 900 L0 900 Z", "#c89058") + path("M0 700 Q500 640 900 720 T1600 700 L1600 900 L0 900 Z", "#a8743c")
    b += ell(1130, 660, 400, 62, "#5a7a94") + "".join(line(x, y, x + 90, y, "#cfe0ea", 4, op(.5)) for x, y in ((850, 650), (1020, 690), (1300, 665), (1180, 635)))
    b += g(monk(1, False), 260, 800, .95) + g(monk(.7, False), 900, 662, .6) + f'<g transform="translate(900 668) scale(.6 -.34)" opacity=".28">{monk(1, False)}</g>'
    b += g(monk(.5), 920, 470, .55) + g(monk(.38), 1080, 360, .42) + g(monk(.27), 1210, 270, .31) + g(monk(.18), 1300, 200, .22) + g(monk(.12), 1360, 160, .15)
    b += "".join(ell(x, 800 + (i % 2) * 14, 16, 7, "#7a5028", op(.7)) for i, x in enumerate(range(20, 220, 46)))
    return b


def evening_field(seed, col=("#a8a458", "#8f9a52", "#bcae62")):
    b = sky("#46508a", "#f6a860") + glow(900, 520, 700, "#ffcf70", .75) + path("M830 520 a70 70 0 0 1 140 0 Z", "#ffe6a0")
    b += "".join(ell(x, y, w, 12, "#c8587a", op(.55)) for x, y, w in ((380, 250, 240), (1200, 320, 280), (820, 170, 190), (1420, 210, 160)))
    b += path("M0 520 L1600 520 L1600 900 L0 900 Z", "#6a6a3c") + rye(seed, 530, 900, 900, col, 74)
    return b


@pic
def p10_evening_rye():
    b = evening_field(101) + poly([(870, 522), (910, 522), (860, 640), (1060, 900), (620, 900), (800, 640)], "#c9a470")
    b += g(man("#34405c"), 790, 830, 1.0) + rye(102, 840, 910, 90, h=80)
    return b + "".join(pine(x, 540, h, "#2a2c3c", False, x) for x, h in ((40, 230), (130, 300), (220, 200)))


@pic
def p11_black_column():
    b = sky("#232a52", "#d87a52") + glow(1250, 540, 560, "#ffb060", .6) + rect(0, 540, W, 360, "#565832") + rye(111, 550, 900, 900, ("#8f8a4a", "#a89850", "#767a42"), 74)
    b += column(800, 0, 600, 210, 26, 112) + g(monk(1, True), 800, 640, .62)
    b += "".join(path(f"M{x} {y} q60 -22 130 -6", "none", "#e8d8b0", 4, op(.5)) for x, y in ((300, 300), (420, 420), (1030, 360), (1140, 250), (200, 480), (1220, 470)))
    b += g(man("#34405c", arm="out"), 360, 880, 1.15, rot=-8) + rye(113, 860, 920, 100, h=84)
    return b


@pic
def p12_pamphlets():
    b = room("#4c5a68", "#4a2c24", 690, "#c8b890") + window(80, 110, 260, 340, "#141c3c", "#3a4468", "#7a2f38", moon(250, 200, 34))
    b += sofa(780, 810, s=1.05) + g(man("#34405c", long=True, arm="out"), 640, 840, 1.1) + g(tanya("#e8dcea", arm="out"), 940, 840, 1.1, -1)
    b += "".join(paper(800 + i * 4, 536 + i * 13, 120, 24, -4 + i * 5, 1, c) for i, c in enumerate(("#e8d8a8", "#d8e0d0", "#f2e8d0", "#e0c8a8")))
    b += rect(1240, 120, 250, 570, "#2a1c18") + g(yegor(cap=False), 1370, 700, 1.05, -1) + table(180, 640, 220, 190) + candle(290, 630, 1.1)
    return b


@pic
def p13_old_gardener():
    b = sky("#8cb4d4", "#f2ead0") + "".join(tree(x, 560, 250, "#6a9456", "#ffffff", x) for x in (90, 290, 1100, 1290, 1500)) + rect(0, 560, W, 340, "#7c9a52")
    for x in (180, 420, 1180, 1420):
        b += line(x, 700, x, 600, "#6a4a30", 12) + "".join(ell(x + dx, y, 22, 11, "#5a8a44", f'transform="rotate({rt} {x+dx} {y})"') for dx, y, rt in ((-22, 626, 30), (24, 606, -34), (-14, 586, 44), (10, 570, -60)))
    b += tree(1000, 840, 560, "#4f7a46", "#fbeef0", 131)
    y_ = yegor("#6a5a42", arm="out")
    b += g(y_, 640, 860, 1.4) + path("M876 480 Q930 470 990 520", "none", "#4a3428", 20) + path("M884 478 L860 420", "none", "#4a3428", 11) + ell(856, 410, 20, 10, "#6a9a48") + ell(880, 424, 18, 9, "#6a9a48")
    b += path("M866 482 L920 452", "none", "#cfd8e0", 9) + path("M862 470 q22 18 4 28", "none", "#d8c080", 8)
    b += g(rect(-70, -90, 140, 90, "#8a5a34", 10) + path("M-60 -90 Q0 -170 60 -90", "none", "#8a5a34", 12) + line(-30, -90, -44, -150, "#cfd8e0", 9) + line(14, -90, 30, -160, "#6a4a30", 10), 300, 850)
    return b + flowerbed(1150, 1580, 760, 890, 80, 132)


@pic
def p13b_fiddler():
    b = room("#566a54", "#3d2a22", 690, "#d8c898")
    view = rect(180, 440, 520, 80, "#3c5440") + tree(260, 520, 300, "#4a7048", None, 133) + g(man("#26202c", long=False, arm="out"), 520, 520, .8, -1) + violin(462, 286, .72, -62)
    b += window(180, 90, 520, 430, "#4a5890", "#e8b890", "#8a4040", view)
    b += g(yegor(arm="down", cap=False), 840, 830, 1.2, -1) + armchair(1270, 830, "#5a3440") + g(man("#34405c"), 1250, 840, 1.0, -1)
    return b + table(1420, 650, 160, 190) + candle(1500, 640, 1.0)


@pic
def p14_reading_night():
    b = room("#33304c", "#30201e", 680) + window(1180, 90, 280, 370, "#0c1230", "#2a3260", "#4a2c48", moon(1380, 190, 36) + stars(141, 0))
    b += sofa(640, 800, "#3c4a60") + g(man("#34405c", arm="book"), 520, 850, 1.1) + table(940, 620, 280, 190) + candle(1090, 610, 1.4)
    for x, y, rt, c in ((800, 640, 12, "#e8d8a8"), (890, 800, -20, "#d8e0d0"), (760, 846, 6, "#f2e8d0"), (260, 836, -10, "#e0c8a8"), (1000, 600, -4, "#f2e8d0")):
        b += paper(x, y, 150, 62, rt, 3, c)
    b += g(monk(.28), 230, 560, .8)
    return b


@pic
def p14b_wine_at_dawn():
    b = sky("#3a3450", "#241c2c") + window(840, 70, 560, 480, "#4a5a92", "#f2b890", "#5a3048", circ(1120, 520, 70, "#ffd8a0") + tree(960, 550, 220, "#2a3a3a", None, 142) + tree(1300, 550, 260, "#2a3a3a", None, 143))
    b += rect(0, 640, W, 260, WOOD) + rect(0, 640, W, 22, "#8a4a34")
    bottle = path("M-50 0 L-50 -190 Q-50 -230 -20 -246 L-20 -330 L20 -330 L20 -246 Q50 -230 50 -190 L50 0 Z", "#233a2c") + rect(-50, -150, 100, 80, CREAM) + rect(-22, -344, 44, 18, RED) + rect(-34, -180, 10, 150, "#6a8a6a", 5, op(.6))
    b += g(bottle, 520, 760, 1.2) + glass(700, 770, s=2.0) + paper(960, 760, 230, 90, -6, 4) + paper(1140, 790, 190, 80, 9, 3)
    return b + candle(260, 740, 1.2) + glow(1120, 400, 480, "#ffd0a0", .25)


@pic
def p15_locked_door():
    b = room("#8a7058", "#5a3a2a", 740, "#e0c898")
    b += rect(700, 100, 380, 640, "#e8dcc0") + rect(724, 124, 332, 616, "#8a5a3c") + "".join(rect(760, y, 260, h, "#74482e", 10) for y, h in ((160, 200), (400, 130), (560, 150))) + circ(790, 470, 18, GOLD) + path("M788 490 l0 24 l10 0", "none", INK, 5)
    b += g(yegor(cap=False), 500, 820, 1.3, rot=7) + path("M590 440 Q660 420 708 396", "none", "#6a5a42", 40) + circ(716, 392, 20, SKIN)
    b += window(120, 140, 240, 320, "#8a94a8", "#c8c4bc", "#7a4040") + table(1190, 620, 300, 150) + cup(1270, 612) + g(ell(0, 0, 90, 18, "#f6f2ea") + ell(0, -16, 50, 22, "#c89a5a"), 1390, 606)
    return b


@pic
def p15b_comforting():
    b = room("#a88a98", "#5a3c36", 700, "#f0dce0") + window(1180, 90, 280, 380, "#c8a0a8", "#f8d8b8", "#8a4a60")
    b += sofa(700, 830, "#6a7a9a", 1.05) + g(tanya("#efe6f0", arm="face", closed=True), 580, 860, 1.25, rot=5) + g(man("#34405c", arm="out"), 960, 860, 1.25, -1)
    b += "".join(path(f"M{x} {y} q-9 16 0 22 q9 -6 0 -22 Z", "#b8d8f0") for x, y in ((650, 440), (636, 480)))
    b += table(150, 640, 240, 180) + g(flowers_vase(), 270, 632, .9) + paper(520, 850, 70, 40, 14, 0, "#ffffff")
    return b


@pic
def p16_bread_and_salt():
    b = sky("#8ab8e0", "#f4eccc") + glow(300, 150, 500, "#fff2c0", .6) + rect(0, 560, W, 340, "#7c9c52") + poly([(690, 560), (910, 560), (1260, 900), (340, 900)], "#d6bc92")
    for i, (x, y, h) in enumerate(((620, 580, 150), (500, 640, 240), (320, 730, 340), (60, 860, 480))):
        b += tree(x, y, h, "#4f7a44", "#f8e8ec" if i % 2 else None, 160 + i) + tree(1600 - x, y, h, "#5a8448", None, 170 + i)
    bread = path("M-30 0 Q-34 -40 0 -42 Q34 -40 30 0 Z", "#7a4a24") + path("M-22 -2 Q-24 -30 0 -32 Q24 -30 22 -2 Z", "#a8743c") + "".join(circ(x, y, 2.5, "#ffffff") for x, y in ((-8, -22), (6, -28), (10, -14), (-2, -10)))
    b += g(yegor("#7a6448", arm="out"), 680, 850, 1.1) + g(bread, 875, 556, 1.2) + g(tanya("#e0c8e0", arm="face"), 1000, 852, 1.1, -1) + g(bread, 962, 496, .9)
    return b + flowerbed(0, 330, 790, 890, 40, 161) + flowerbed(1270, 1600, 790, 890, 40, 162)


def dusk_park(seed):
    b = sky("#252b55", "#a8707a") + stars(seed, 50, 220)
    b += "".join(pine(x, 700, h, "#18282e", False, x + seed) for x, h in ((70, 480), (200, 380), (330, 540), (1230, 420), (1390, 560), (1530, 430)))
    b += path("M0 680 Q600 640 1600 690 L1600 900 L0 900 Z", "#2f3a30")
    return b


@pic
def p17_monk_on_bench():
    b = dusk_park(171) + pine(1130, 760, 740, "#152428", True, 172)
    b += bench(700, 820, 1.15) + g(man("#34405c", arm="chest"), 560, 840, 1.1) + g(monk(1, False), 900, 840, 1.1, -1) + glow(900, 520, 320, "#b8c4e8", .3)
    return b


@pic
def p18_eternal_truth():
    b = sky("#070a24", "#3c3470") + stars(181, 380, 700)
    r = R(182)
    b += "".join(circ(x := r.uniform(100, 1500), y := r.uniform(40, 460), 4, CREAM) + glow(x, y, 46, "#cfd8ff", .55) for _ in range(16))
    b += glow(820, 250, 520, "#d8c8ff", .35) + "".join(path(f"M{820-r_} 250 a{r_} {r_*.36:.0f} -16 1 0 {2*r_} 0 a{r_} {r_*.36:.0f} -16 1 0 {-2*r_} 0", "none", CREAM, 2, op(.28)) for r_ in (180, 290, 420))
    b += path("M0 740 Q400 680 800 730 T1600 710 L1600 900 L0 900 Z", "#0d0b16") + "".join(pine(x, 760, h, "#0d0b16", False, x) for x, h in ((80, 300), (170, 220), (1450, 260), (1550, 340)))
    b += g(man("#0d0b16", hair="#2a1c14"), 560, 800, .95) + g(monk(1, True), 1060, 790, .95, -1)
    return b


@pic
def p19_monk_close():
    b = sky("#141836", "#3a2c4c") + stars(191, 90, 600) + pine(150, 900, 900, "#10181e", False, 192) + pine(1470, 900, 820, "#10181e", False, 193) + glow(800, 380, 620, "#aab8e0", .35)
    b += path("M360 900 Q470 640 800 620 Q1130 640 1240 900 Z", MONKBLK) + path("M660 640 Q800 760 940 640", "none", "#2a2636", 20)
    b += ell(800, 400, 180, 235, "#ddd0c4")
    b += path("M620 420 Q580 150 800 156 Q1030 150 980 430 Q970 320 930 280 Q880 220 800 236 Q710 224 668 292 Q634 340 620 420 Z", "#b9bcc4")
    b += "".join(path(f"M{x} 180 q{dx} 40 {dx*1.6:.0f} 90", "none", "#8f929c", 5) for x, dx in ((740, -40), (800, -14), (860, 36), (900, 44)))
    b += path("M672 362 Q725 330 778 356 M824 356 Q878 328 930 366", "none", INK, 19)
    for x in (728, 874):
        b += path(f"M{x-34} 398 Q{x} 374 {x+34} 398 Q{x} 414 {x-34} 398 Z", "#f4eee6") + circ(x + 6, 395, 12, INK) + circ(x + 10, 391, 3.5, "#ffffff") + path(f"M{x-36} 396 Q{x} 370 {x+36} 396", "none", "#6a5048", 5) + path(f"M{x-30} 428 q30 10 60 0", "none", "#bca898", 4)
    b += path("M806 392 Q796 460 778 492 Q798 508 826 496", "none", "#a89080", 8) + path("M732 548 Q800 570 878 530", "none", "#7a5050", 10) + path("M878 530 q10 -4 14 -16", "none", "#7a5050", 6)
    b += path("M660 460 q20 50 56 66 M944 458 q-16 50 -50 70", "none", "#c4b0a2", 7)
    return b


@pic
def p20_tanya_in_park():
    b = dusk_park(201) + moon(820, 170, 48) + poly([(720, 690), (880, 690), (1180, 900), (420, 900)], "#6a5a54")
    b += g(man("#34405c", arm="out"), 640, 860, 1.25) + g(tanya("#f0e4f2", arm="out"), 940, 864, 1.25, -1)
    return b + flowerbed(0, 420, 760, 890, 60, 202) + flowerbed(1190, 1600, 760, 890, 60, 203) + glow(800, 500, 420, "#ffd8c0", .28)


@pic
def p21_peaches():
    b = sky("#a8cce8", "#f6ecc8") + "".join(line(x, 0, x, 640, "#e8e4d8", 9) for x in range(0, 1601, 160)) + "".join(line(0, y, W, y, "#e8e4d8", 7) for y in (90, 250, 430))
    b += rect(0, 620, W, 280, "#9a6a4a")
    r = R(211)
    for x in (130, 480, 1330):
        b += rect(x - 80, 590, 160, 100, "#a8502c", 8) + tree(x, 600, 440, "#4f7a3c", None, x)
        b += "".join(circ(x + r.uniform(-120, 120), 600 - 440 * .7 + r.uniform(-90, 80), 19, r.choice(("#f09860", "#e8784a", "#f4b070"))) for _ in range(15))
    b += g(tanya("#c8d8e8", arm="out"), 760, 800, 1.05) + g(yegor("#7a6448", arm="out"), 1130, 820, 1.1, -1)
    for x, y in ((840, 800), (1000, 860), (620, 870)):
        b += rect(x - 100, y - 80, 200, 80, "#c89a5c", 6) + line(x - 100, y - 42, x + 100, y - 42, "#8a6434", 6) + "".join(circ(x - 72 + i * 36, y - 84, 18, "#ee8c54") + circ(x - 72 + i * 36, y - 84, 18, "none", 'stroke="#f6e8c8" stroke-width="5"') for i in range(5))
    return b


@pic
def p22_trousseau():
    b = room("#b890a0", "#6a4438", 690, "#f6e0e4") + window(620, 80, 360, 400, "#a8c8e8", "#f6e4d0", "#8a4a58")
    # the white dress on a form
    b += line(300, 810, 300, 620, WOOD2, 14) + path("M230 820 L370 820", "none", WOOD2, 16) + path("M250 300 Q300 276 350 300 L338 420 L470 700 Q300 750 130 700 L262 420 Z", "#fbf8f4") + path("M200 640 Q300 680 400 640 M236 560 Q300 590 364 560", "none", "#d8d0e0", 7) + circ(300, 276, 22, "#c8b098")
    b += path("M300 300 Q420 120 480 330 Q500 520 560 640", "#ffffff", e=op(.45))
    b += table(720, 620, 600, 200, "#a8744c", "#6a4028")
    sm = path("M-110 0 L110 0 L110 -26 L90 -26 L90 -120 Q80 -170 20 -160 L-60 -150 Q-100 -146 -96 -100 L-96 -60 L-66 -60 L-66 -100 L40 -110 L50 -26 L-110 -26 Z", INK) + circ(104, -96, 36, "none", f'stroke="{GOLD}" stroke-width="10"') + line(-80, -60, -80, -26, "#cfd8e0", 5) + circ(-30, -134, 12, GOLD)
    b += g(sm, 940, 610, 1.15) + path("M720 612 Q820 580 860 612 L860 780 Q790 740 740 800 Z", "#fbf8f4")
    sc = circ(-60, 30, 22, "none", 'stroke="#e8eaee" stroke-width="9"') + circ(-60, -30, 22, "none", 'stroke="#e8eaee" stroke-width="9"') + path("M-42 20 L90 -30 M-42 -20 L90 30", "none", "#e8eaee", 11)
    b += g(sc, 1170, 596, .8) + g(path("M-60 0 Q-50 -56 20 -56 L60 -56 L70 0 Z", "#4a4a54") + path("M-24 -56 Q0 -100 44 -56", "none", INK, 12), 1260, 610)
    b += g(tanya("#7a5a7a", hair="#a8a0a0"), 1420, 830, 1.15, -1) + g(tanya("#e8d8ec", arm="face"), 590, 830, 1.1, -1)
    return b


@pic
def p22b_two_yegors():
    b = sky("#8cb0d0", "#f0e4c4") + "".join(tree(x, 600, 300, "#5a8448", None, x) for x in (80, 330, 1270, 1520)) + rect(0, 600, W, 300, "#82985a")
    b += g(yegor("#c8a870", arm="down"), 590, 800, 1.2, e=op(.42)) + glow(590, 480, 420, "#fff0b0", .55)
    b += g(yegor("#6a5a42", arm="head"), 800, 850, 1.3) + g(man("#4a5a3a", hair="#c8a060", long=False, arm="out"), 1180, 850, 1.15, -1)
    for x, y in ((470, 190), (560, 120), (660, 170)):
        b += path(f"M{x} {y} q-24 -30 0 -34 q24 -6 24 20 q0 20 -24 44 q-24 -24 -24 -44", "#f6d070", e=op(.55))
    return b + flowerbed(0, 420, 760, 890, 60, 221) + flowerbed(1300, 1600, 760, 890, 40, 222)


def dinner_table(x, y, w):
    b = rect(x, y, w, 200, "#f2ecdc", 10) + "".join(path(f"M{x+i} {y+20} q16 90 -4 180", "none", "#d8ceb8", 6) for i in range(80, int(w), 150))
    for i in range(3):
        cx = x + 130 + i * (w - 260) / 2
        b += ell(cx, y + 16, 74, 15, "#ffffff", 'stroke="#33557a" stroke-width="5"') + glass(cx + 100, y + 14, s=.8)
    return b


@pic
def p23_monk_at_dinner():
    b = room("#6a4c3c", "#3d2820", 690, "#d8b878") + window(1150, 90, 340, 430, "#3a4a80", "#e8a878", "#7a2f38")
    b += g(monk(.95, False), 1300, 790, 1.1, -1) + glow(1300, 450, 340, "#b8c4e8", .35)
    b += g(yegor("#6a5a42", cap=False), 260, 780, 1.05) + g(tanya("#e8dcea"), 550, 760, 1.15) + g(man("#34405c", arm="out"), 850, 770, 1.15)
    b += dinner_table(140, 620, 940) + candle(420, 630, .9) + candle(760, 630, .9) + g(path("M-60 -50 Q0 -90 60 -50 L50 0 L-50 0 Z", "#f6f2ea") + circ(0, -86, 12, GOLD), 600, 630)
    return b


@pic
def p24_wedding():
    b = room("#7a3c40", "#5a3626", 660, "#e8c890")
    b += "".join(path(f"M{x} 520 L{x} 180 Q{x+90} 80 {x+180} 180 L{x+180} 520 Z", "#242850") + line(x + 90, 110, x + 90, 520, CREAM, 7) for x in (90, 380, 1040, 1330))
    b += line(800, 0, 800, 90, GOLD, 6) + path("M640 110 Q800 200 960 110", "none", GOLD, 9) + "".join(glow(x, y - 34, 60, LAMP, .8) + rect(x - 5, y - 30, 10, 34, CREAM) + ell(x, y - 40, 6, 11, "#ffd36a") for x, y in ((640, 110), (720, 145), (880, 145), (960, 110)))
    b += g(man("#2c3452"), 740, 700, 1.0) + g(tanya("#ffffff", arm="out", sash="#e8e0f0") + path("M-30 -380 Q-90 -330 -70 -180", "none", "#ffffff", 30, op(.55)), 880, 700, 1.0, -1)
    b += g(yegor("#26202c", cap=False, arm="up"), 1130, 720, 1.0, -1) + glass(1020, 296, "#f4d890", 1.0)
    b += g(man("#4a2c28", long=False, arm="out"), 470, 720, .95) + glass(606, 484, "#f4d890", .9)
    b += g(man("#1c3428", hair=INK, long=False, arm="out"), 170, 740, .95) + violin(236, 452, .8, -62)
    b += g(man("#2a2a30", hair="#9a9a9a", long=False, arm="out"), 1440, 740, .95, -1) + path("M1330 470 q-60 0 -50 50 q40 30 70 -20", "none", GOLD, 16)
    b += dinner_table(40, 700, 1520) + "".join(g(flowers_vase(), x, 706, .75) for x in (330, 800, 1270))
    b += "".join(g(path("M-18 -86 L18 -86 L12 0 L-12 0 Z", "#2c4a34") + rect(-7, -122, 14, 38, "#2c4a34") + rect(-8, -132, 16, 12, GOLD), x, 716) for x in (560, 1060))
    return b


@pic
def p25_winter_bedroom():
    view = snow(251, 90, 1180, 90, 280, 380) + house_snow()
    b = room("#2c3048", "#2a1c20", 700) + window(1180, 90, 280, 380, "#101838", "#3a4268", "#3c3050", view)
    b += rect(90, 480, 30, 330, WOOD2, 10) + rect(120, 640, 640, 100, "#5a4a5a", 18) + rect(740, 600, 26, 210, WOOD2, 10)
    b += ell(210, 612, 90, 36, CREAM) + g(circ(0, 0, 34, SKIN) + path("M-36 4 Q-40 -42 6 -38 Q40 -34 30 -6 Q0 -22 -36 4 Z", THAIR) + path("M6 0 q9 6 18 0", "none", INK, 3), 232, 596)
    b += g(man("#d8d4c8", arm="book"), 590, 800, 1.0) + path("M130 652 Q420 580 750 652 L750 730 L130 730 Z", "#6a7a8a")
    b += armchair(960, 820, s=1.05) + g(monk(1, False), 960, 810, .92, -1) + glow(960, 500, 300, "#b8c4e8", .35)
    return b + table(780, 660, 120, 150) + candle(840, 650, 1.0)


def house_snow():
    return rect(1180, 380, 140, 90, "#1c2038") + poly([(1172, 384), (1250, 340), (1328, 384)], "#cfd8ea") + rect(1230, 400, 24, 28, LAMP) + rect(1320, 410, 140, 60, "#242846") + rect(1316, 396, 148, 18, "#cfd8ea")


@pic
def p26_ring_of_polycrates():
    b = sky("#2a2c62", "#f0a860") + glow(500, 430, 620, "#ffd080", .7) + circ(500, 430, 90, "#ffe8b0")
    b += rect(0, 450, W, 450, "#1f4a62") + "".join(path(f"M{x} {y} q40 -16 80 0", "none", "#8ac0d0", 5, op(.55)) for x, y in [(R(i).uniform(0, 1540), 470 + (i * 53) % 420) for i in range(70)])
    ship = path("M-320 -40 Q-360 -140 -300 -170 L-250 -80 L260 -80 Q330 -90 350 -190 Q400 -70 290 0 L-250 0 Z", "#5a2c20") + line(0, -80, 0, -400, WOOD2, 14) + path("M-170 -370 Q10 -330 170 -370 Q130 -260 170 -140 Q0 -100 -170 -140 Q-130 -260 -170 -370 Z", "#e8dcc0") + "".join(path(f"M{x} -260 l0 140", "none", RED, 24) for x in (-60, 60)) + "".join(line(x, -30, x - 70, 70, "#8a5a34", 8) for x in range(-220, 260, 66))
    b += g(ship, 1120, 600, .95)
    b += g(path("M-30 -250 Q0 -270 30 -250 L50 0 L-50 0 Z", "#7a2f6a") + circ(0, -290, 30, SKIN) + path("M-30 -300 Q0 -340 30 -300", "none", GOLD, 12) + path("M-24 -236 Q-90 -270 -130 -300", "none", "#7a2f6a", 20) + circ(-134, -303, 11, SKIN), 960, 530, .8)
    ring = ell(0, 0, 52, 62, "none", 'stroke="#f4c850" stroke-width="18"') + path("M-24 -66 L0 -96 L24 -66 L0 -46 Z", "#3aa07a")
    b += glow(560, 660, 240, "#ffe090", .7) + g(ring, 560, 650, 1.0, rot=-24) + "".join(path(f"M{x} {y} q40 -40 70 -60", "none", CREAM, 5, op(.6)) for x, y in ((610, 590), (650, 620), (580, 556)))
    fish = path("M-90 0 Q0 -70 100 0 Q0 70 -90 0 Z", "#9ac0c8") + path("M-80 0 L-140 -46 L-134 46 Z", "#9ac0c8") + circ(58, -10, 9, INK) + path("M100 0 L76 12", "none", INK, 6)
    return b + g(fish, 330, 800, 1.1, rot=-20) + path("M470 740 q50 -26 90 0 q40 26 90 0", "none", "#cfe8f0", 8)


@pic
def p27_empty_armchair():
    b = room("#34384e", "#2a1c20", 700) + window(1230, 90, 250, 350, "#5a6890", "#b8c0d0", "#3c3050", snow(271, 70, 1230, 90, 250, 350))
    b += armchair(1060, 820, s=1.15) + glow(1060, 500, 300, "#b8c4e8", .22)
    b += rect(60, 470, 30, 340, WOOD2, 10) + rect(90, 660, 560, 90, "#5a4a5a", 18)
    b += g(tanya("#f2f0f6", arm="out"), 330, 780, 1.05) + path("M90 672 Q330 620 650 672 L650 750 L90 750 Z", "#6a7a8a")
    b += g(man("#d8d4c8", arm="out"), 660, 830, 1.15) + table(760, 680, 110, 140) + candle(815, 670, 1.0)
    return b


@pic
def p28_winter_carriage():
    b = sky("#8a94aa", "#d8d8dc") + house(0, 640, 460, 480, "#7a6c70", 4, 4, 281, .2, "#e8ecf4") + house(470, 620, 520, 380, "#8c7c70", 3, 5, 282, .2, "#e8ecf4") + house(1000, 640, 600, 440, "#6a6a7c", 4, 5, 283, .2, "#e8ecf4")
    b += rect(0, 640, W, 260, "#e4e8f0") + "".join(path(f"M0 {y} Q800 {y-40} 1600 {y}", "none", "#bcc4d4", 10) for y in (810, 856))
    b += carriage(640, 810, 1.1, True, "#26222e") + g(man("#2a2430", long=False), 1240, 640, .5) + street_lamp(200, 700)
    return b + snow(284, 380, 0, 0, W, H)


def house(x, y, w, h, wall, floors, cols, seed=1, lit=.3, roof="#2c2633"):
    r = R(seed)
    b = rect(x, y - h, w, h, wall) + rect(x - 8, y - h - 18, w + 16, 22, roof)
    cw, fh = w / cols, h / floors
    for i in range(floors):
        for j in range(cols):
            wx, wy = x + j * cw + cw * .24, y - h + i * fh + fh * .22
            b += rect(wx, wy, cw * .52, fh * .56, LAMP if r.random() < lit else "#2f3446") + line(wx + cw * .26, wy, wx + cw * .26, wy + fh * .56, wall, 4) + rect(wx - 4, wy + fh * .56, cw * .52 + 8, 7, roof)
    return b


def street_lamp(x, y, h=300):
    return glow(x, y - h, 130) + line(x, y, x, y - h + 20, INK, 9) + poly([(x - 20, y - h - 24), (x + 20, y - h - 24), (x + 14, y - h + 22), (x - 14, y - h + 22)], LAMP) + poly([(x - 26, y - h - 24), (x, y - h - 46), (x + 26, y - h - 24)], INK)


def terrace(b):
    b += rect(980, 60, 620, 600, "#d8c098") + rect(960, 40, 640, 34, "#7a3c30") + "".join(rect(x, 74, 34, 566, "#f2ead6") for x in (1000, 1180, 1520))
    b += rect(1260, 180, 200, 460, "#3a3048") + rect(1276, 196, 168, 444, "#c89a60", 4, op(.5))
    b += "".join(rect(900 - i * 90, 640 + i * 66, 700 + i * 90, 66, c) for i, c in enumerate(("#cbb894", "#bca884", "#a89474", "#968466")))
    return b


@pic
def p29_summer_milk():
    b = sky("#a8c4d8", "#eee4c8") + "".join(tree(x, 640, 320, "#6a8a50", None, x) for x in (110, 380, 660)) + rect(0, 640, W, 260, "#8a9458")
    b = terrace(b)
    b += g(man("#c8c0ac", hair="#8a6a48", long=False), 900, 790, 1.2, -1) + table(380, 620, 340, 220, "#e8dcc0", "#8a6a48")
    jug = path("M-50 0 Q-74 -90 -34 -130 L-44 -164 L40 -164 L34 -130 Q74 -90 50 0 Z", "#f4f2ec") + path("M44 -130 q50 10 8 72", "none", "#f4f2ec", 14) + line(-52, -66, 52, -66, "#33557a", 9)
    b += g(jug, 480, 612) + g(path("M-34 -100 L34 -100 L28 0 L-28 0 Z", "#dfe8ee", e=op(.6)) + path("M-30 -82 L30 -82 L26 -4 L-26 -4 Z", "#fdfbf4"), 640, 612)
    b += g(rect(-26, -90, 52, 90, "#6a4a30", 8) + rect(-18, -104, 36, 16, "#d8d0c0") + rect(-18, -62, 36, 36, CREAM), 396, 612)
    return b + flowerbed(0, 320, 760, 890, 60, 291, ("#d8b0b8", "#e8e0d0", "#c8a060"))


@pic
def p30_reaped_field():
    b = sky("#3a3c5c", "#d8603c") + glow(900, 540, 760, "#ff6a40", .7) + "".join(ell(x, y, w, 14, "#8a2c3c", op(.65)) for x, y, w in ((500, 300, 320), (1180, 380, 380), (860, 210, 240)))
    b += rect(0, 540, W, 360, "#8a6a3c")
    r = R(301)
    for i, y in enumerate((565, 600, 650, 720, 820)):
        k = .35 + i * .2
        for x in range(-40, 1640, int(150 * k) + 20):
            b += "".join(line(x + r.uniform(-30, 30) * k, y + 20 * k, x + 60 * k + r.uniform(-20, 20) * k, y - 12 * k + r.uniform(-10, 10) * k, r.choice(("#c8a860", "#b89850", "#d8bc74")), 5 * k) for _ in range(8))
    b += g(man("#2a2c3c", hair="#6a4c30", long=False), 560, 850, 1.2)
    return b + "".join(pine(x, 550, h, "#221e2c", False, x) for x, h in ((1300, 200), (1390, 280), (1490, 230), (1570, 300)))


@pic
def p31_terrace_quarrel():
    b = sky("#3a3c64", "#c87c60") + "".join(tree(x, 640, 330, "#34443c", None, x) for x in (100, 360, 640)) + rect(0, 640, W, 260, "#4a4a38")
    b = terrace(b)
    b += table(1200, 470, 240, 140, "#e8dcc0", "#8a6a48") + cup(1260, 462, .9) + cup(1380, 462, .9)
    b += g(yegor("#6a5a42", cap=False), 1380, 780, 1.1, -1) + g(tanya("#d8c8dc", arm="face"), 1150, 780, 1.15, -1)
    b += g(man("#c8c0ac", hair="#8a6a48", long=False, arm="out"), 650, 850, 1.3)
    return b + flowerbed(0, 420, 780, 890, 50, 311, ("#a87888", "#c8c0c8", "#a88050"))


@pic
def p32_moonlit_hall():
    b = rect(0, 0, W, H, "#121a22") + rect(0, 640, W, 260, "#1c1c22")
    for x in (140, 620):
        view = moon(x + 200, 180, 40) + tree(x + 70, 540, 260, "#142420", None, x)
        b += window(x, 90, 280, 450, "#1c3448", "#5a8c88", "#1c1c30", view, "#8a9490")
        b += poly([(x + 20, 660), (x + 150, 660), (x + 300, 880), (x + 110, 880)], "#8ad0a8", op(.3)) + poly([(x + 170, 660), (x + 290, 660), (x + 500, 880), (x + 330, 880)], "#8ad0a8", op(.3))
    b += piano(1250, 800, 1.35, "#07070c") + poly([(1070, 540), (1300, 540), (1330, 556), (1100, 556)], "#8ad0a8", op(.35))
    b += g(man("#0c0e14", hair="#2a2420", long=False), 960, 850, 1.15, -1)
    return b + glow(450, 400, 600, "#a8e8c8", .2) + flowerbed(150, 400, 590, 600, 18, 321, ("#e8f0e8", "#cfe8d8"), 1.2)


@pic
def p33_two_apart():
    b = room("#3c3a52", "#2c1e20", 700, "#a8a0b8") + window(660, 90, 280, 380, "#101c38", "#3a5870", "#3a2c40", moon(860, 180, 34))
    b += rect(90, 450, 34, 360, WOOD2, 10) + rect(120, 650, 560, 90, "#4a3c4c", 18) + ell(220, 636, 90, 36, "#e8e4d8")
    b += g(tanya("#e8e4ee", arm="face", closed=True), 420, 800, 1.1, rot=-14) + path("M120 664 Q390 622 680 664 L680 742 L120 742 Z", "#5a6880")
    b += g(man("#c8c0ac", hair="#8a6a48", long=False), 1240, 830, 1.25) + table(780, 660, 130, 150) + candle(845, 650, 1.0)
    return b + rect(1420, 120, 180, 580, "#1c1418")


@pic
def p34_empty_lecture_hall():
    b = room("#5a5a64", "#33241e", 420) + "".join(window(x, 60, 220, 270, "#8c96ac", "#ccd0da", None, snow(341 + x, 40, x, 60, 220, 270), "#bcb4a4") for x in (120, 690, 1260))
    b += rect(560, 300, 480, 150, "#26302c") + rect(548, 290, 504, 14, WOOD) + g(path("M-70 -170 L70 -170 L56 0 L-56 0 Z", "#7a4a2c") + rect(-86, -196, 172, 28, "#8a5a34", 6), 800, 540) + paper(800, 336, 90, 18, -4, 1)
    for i, y in enumerate((620, 720, 840)):
        for x0, x1 in ((60 - i * 30, 690 - i * 20), (910 + i * 20, 1540 + i * 30)):
            b += rect(x0, y - 66, x1 - x0, 26, "#8a5a34", 6) + rect(x0 + 10, y - 40, x1 - x0 - 20, 40, "#5a3620") + rect(x0 + 6, y, 20, 40, "#3a2214") + rect(x1 - 26, y, 20, 40, "#3a2214")
    return b


@pic
def p35_torn_pages():
    b = sky("#8a9cb4", "#d8d0bc") + rect(0, 660, W, 240, "#7c8458") + "".join(tree(x, 740, h, "#5a7448", None, x) for x, h in ((830, 420), (1160, 560), (1470, 470))) + flowerbed(680, 1580, 760, 890, 130, 351)
    b += rect(0, 0, 600, H, "#c8ac84") + rect(110, 130, 390, 520, "#2c2430") + rect(90, 110, 430, 24, "#f2ead6") + rect(70, 650, 470, 34, "#f2ead6")
    b += path("M110 130 L40 150 L40 630 L110 650 Z", "#e8e0d0") + path("M500 130 L580 150 L580 630 L500 650 Z", "#e8e0d0")
    b += g(man("#33303c", hair="#7a5a38", long=True, arm="out"), 270, 770, 1.35) + rect(70, 650, 470, 250, "#b89c76") + rect(70, 650, 470, 34, "#f2ead6")
    return b + scraps(352, 40, 640, 330, 70, 70, 1.1) + scraps(353, 70, 1000, 430, 230, 130) + scraps(354, 24, 1260, 720, 180, 40, .7)


def bay(seed, horizon=420):
    b = sky("#0e1640", "#3a6c88", 0, 0, W, horizon + 10) + stars(seed, 90, horizon - 150) + moon(1080, 150, 54)
    b += path(f"M0 {horizon} L0 {horizon-110} Q170 {horizon-170} 330 {horizon-90} Q430 {horizon-40} 560 {horizon} Z", "#182c40") + path(f"M1230 {horizon} Q1380 {horizon-130} 1600 {horizon-100} L1600 {horizon} Z", "#182c40")
    b += sky("#2c6c80", "#12384c", 0, horizon, W, H - horizon)
    r = R(seed + 1)
    for i in range(150):
        y = r.uniform(horizon + 8, 880)
        w = 14 + (y - horizon) * r.uniform(.05, .18)
        x = 1080 + r.gauss(0, 26 + (y - horizon) * .24)
        b += line(x - w / 2, y, x + w / 2, y, "#e8f0d8", 4, op(f"{r.uniform(.3, .85):.2f}"))
    for i in range(46):
        x = r.choice((r.uniform(20, 540), r.uniform(1240, 1580)))
        y = horizon - r.uniform(4, 40)
        b += circ(x, y, 3.5, LAMP) + line(x, horizon + 8, x, horizon + 8 + r.uniform(20, 90), LAMP, 3, op(.4))
    return b


def balustrade(y=700):
    return rect(0, y, W, 30, "#e0d8c8") + "".join(path(f"M{x} {y+30} q-18 50 0 70 q18 20 0 70 l30 0 q-18 -50 0 -70 q18 -20 0 -70 Z", "#cfc6b4") for x in range(20, 1600, 90)) + rect(0, y + 168, W, 40, "#b8ae9c")


@pic
def p36_sevastopol_bay():
    b = bay(361) + line(720, 470, 720, 330, INK, 6) + poly([(726, 340), (726, 440), (800, 440)], "#2a3c54") + path("M670 470 L790 470 L766 496 L694 496 Z", INK)
    b += balustrade(690) + g(man("#3a3640", hair="#6a4c30", long=False), 360, 872, 1.25)
    return b + paper(480, 600, 74, 48, -16, 0, "#f6f0e0") + path("M446 584 L480 610 L514 576", "none", "#a89878", 3)


@pic
def p37_table_and_letter():
    b = sky("#2a2c44", "#1a1824") + window(1080, 60, 400, 480, "#0e1640", "#3a6c88", "#7a3a40", moon(1340, 170, 40) + rect(1080, 400, 400, 140, "#1c4c60") + "".join(line(1300 + i % 3 * 12, 412 + i * 13, 1370 + i % 2 * 20, 412 + i * 13, "#e8f0d8", 4, op(.6)) for i in range(9)))
    b += rect(0, 620, W, 280, "#4a2c20") + "".join(line(0, y, W, y, "#33190f", 5) for y in (700, 790))
    b += g(chair(0, 0), 250, 830, 1.2) + g(man("#3a3640", hair="#6a4c30", long=False, arm="out"), 300, 830, 1.2) + table(380, 540, 640, 230)
    b += g(rect(-130, -36, 260, 46, "#9c2c2c", 10) + rect(-100, -44, 200, 12, "#7a1c1c", 5) + circ(0, -14, 9, GOLD), 880, 526)
    b += paper(600, 520, 190, 44, -3, 3) + candle(740, 530, 1.15) + scraps(371, 26, 1110, 840, 150, 24) + scraps(372, 5, 1250, 566, 60, 6, .8)
    return b


@pic
def p38_column_over_bay():
    b = bay(381, 480) + column(930, 0, 620, 200, 30, 382) + g(monk(1, True), 930, 680, .66) + "".join(path(f"M{930-w} {y} Q930 {y+26} {930+w} {y}", "none", "#cfe8e0", 5, op(.7)) for w, y in ((70, 640), (130, 668), (200, 696)))
    b += balustrade(730) + path("M0 0 L260 0 Q150 300 230 760 L0 760 Z", "#6a2c3c") + path("M70 0 Q40 400 90 760 M160 0 Q100 330 150 760", "none", "#4a1c2c", 16)
    return b + g(man("#3a3640", hair="#6a4c30", long=False, arm="out"), 360, 890, 1.15)


@pic
def p39_garden_in_memory():
    b = sky("#8cb8e4", "#fff0c8") + glow(800, 340, 900, "#fff4c0", .85) + "".join(tree(x, 590, h, "#78a860", "#ffffff", x) for x, h in ((90, 420), (330, 320), (520, 240), (1080, 250), (1270, 330), (1510, 430)))
    b += rect(0, 590, W, 310, "#8cb060") + poly([(740, 590), (860, 590), (1080, 900), (520, 900)], "#ecd8ac")
    b += g(tanya("#ffffff", sash="#e8a0b0"), 800, 690, .72) + glow(800, 520, 260, "#ffffff", .5) + g(monk(.35), 1180, 600, .5, -1)
    b += flowerbed(0, 640, 640, 890, 330, 391) + flowerbed(960, 1600, 640, 890, 330, 392)
    r = R(393)
    b += "".join(circ(x := r.uniform(60, 1540), y := r.uniform(420, 860), 3.5, "#ffffff") + path(f"M{x-12} {y} L{x+12} {y} M{x} {y-12} L{x} {y+12}", "none", "#ffffff", 2, op(.8)) for _ in range(80))
    return b


def cover(title_lines, author, sub):
    """3000x3000: evening over the rye field and the pines; the black column and the monk floating out of it; a young man on the path."""
    b = sky("#12163a", "#c8704c", 0, 0, 3000, 2150) + stars(401, 260, 1300, 3000) + glow(1500, 2050, 1300, "#ffb868", .65)
    b += column(1500, 1040, 2160, 330, 45, 402) + "".join(ell(1500 + dx, 1040 + dy, rx, ry, MONKBLK, op(o)) for dx, dy, rx, ry, o in ((0, 4, 340, 46, .8), (-90, -28, 300, 34, .45), (120, -44, 250, 28, .35), (-20, -74, 380, 22, .2), (210, 6, 230, 24, .4), (-230, 14, 200, 22, .4)))
    b += path("M0 2100 L3000 2100 L3000 3000 L0 3000 Z", "#3c3c26") + g(rye(403, 0, 300, 900, ("#8f8a4a", "#a89850", "#767a42"), 80), 0, 2090, 1.9) + g(rye(404, 0, 190, 300, ("#a89c50", "#8f8a4a"), 80), 1500, 2070, 1.9)
    b += "".join(pine(x, 2180, h, "#14202a", False, x) for x, h in ((90, 900), (320, 720), (520, 520), (2520, 560), (2740, 820), (2940, 700)))
    b += g(monk(1, True), 1500, 2250, 2.15) + g(man("#252c48", hair="#6a4628"), 780, 2640, 2.0) + g(rye(405, 0, 40, 130, ("#a89c50", "#8f8a4a", "#bcae62"), 90), 0, 2380, 1.9)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="260" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for i, (t, fs) in enumerate(title_lines):
        txt += f'<text x="1500" y="{570 + i*270}" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2700, 460, 6, GOLD) + rect(1370, 2730, 260, 3, GOLD) + f'<text x="1500" y="2870" font-size="84" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover([("The", 190), ("Black Monk", 300)], "ANTON CHEKHOV", "A STORY · 1894"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover([("Чёрный", 300), ("монах", 300)], "АНТОН ЧЕХОВ", "ПОВЕСТЬ · 1894"))
    print(len(PICTURES), "pictures + 2 covers")
