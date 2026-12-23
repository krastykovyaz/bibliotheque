#!/usr/bin/env python3
"""The Frigate Pallada, block 10 (IV.104-147: the colony's administration and Kaffir wars; the first day of the journey inland): the pictures with people (the no-people ones are in art_10h.py)."""
from fp_common import *

try:
    import art_10h as H10      # (not H: H is the picture height of artlib)
except ImportError:
    H10 = None


def _h(name):
    f = getattr(H10, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


# ---------------------------------------------------------------- helpers
SIL = "#0e0812"


def b10_sil(x, y, s=1.0, flip=1, col=SIL, **k):
    """A dark silhouette man (for dusk and night)."""
    return tint(man(x, y, s, flip, **{**dict(coat=col, trousers=col, shirt=col, hair=col, style="short", wide=.95), **k}), col, col)


def b10_warrior(x, y, s=1.0, flip=1, col=SIL, spear=True, shield=True, **k):
    """A Xhosa warrior in silhouette, with a long spear and an oval shield."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat=col, trousers=col, shirt=col, hair=col, style="short", wide=.9, arm=[(20, 40), (40, 10)], arm2=[(-4, 60), (-14, 100)]), **k}), col, col)
    if spear:
        b += line(56, -300, 52, 0, col, 5) + path("M50 -300 L56 -352 L62 -300 Z", col)
    if shield:
        b += ell(-30, -120, 22, 74, col)
    return g(b, x, y, s, flip)


def b10_ox(x, y, s=1.0, flip=1, col="#6a4a32", horns="#e8dcc0", walk=0):
    b = ""
    for a, c in ((-60, -66 + walk), (-34, -30 - walk), (36, 40 + walk), (62, 66 - walk)):
        b += path(f"M{a} -70 L{(a+c)/2:.0f} -34 L{c} 0", "none", col, 15) + ell(c, -2, 10, 5, INK)
    b += ell(0, -96, 84, 40, col) + path("M-30 -130 Q0 -154 40 -126 Z", col) + ell(70, -120, 36, 28, col)
    b += path("M90 -130 L134 -108 L132 -84 L96 -86 Z", col) + path("M94 -142 Q120 -176 146 -150", "none", horns, 8) + circ(112, -112, 3, INK)
    b += path("M-84 -104 Q-110 -90 -108 -50", "none", INK, 7)
    return g(b, x, y, s, flip)


def b10_wagon(x, y, s=1.0, flip=1, people="", canvas="#e8dcc0", body="#5a6a8a", hood=True, front=""):
    """Cape ox-wagon (bow right, pole to the right); (x, y) = the ground under the middle. People are given in wagon-local coordinates (feet at y 0 -> box floor at -120 is where they sit/stand)."""
    b = ""
    if hood:
        b += path("M-200 -130 Q-200 -330 0 -340 Q200 -330 200 -130 Z", canvas) + "".join(path(f"M{k} -130 Q{k} -330 {k*.2:.0f} -338", "none", "#b8a880", 3, e=op(.7)) for k in (-150, -90, -30, 40, 100, 160))
        b += path("M-200 -130 Q-210 -250 -120 -318 Q-170 -230 -170 -130 Z", "#2a2218", e=op(.35))
    b += people
    b += path("M-210 -120 L210 -120 L196 -60 L-196 -60 Z", body) + rect(-210, -126, 420, 10, "#3a2a1c") + line(210, -90, 330, -70, "#3a2a1c", 9)
    for wx, r in ((-120, 66), (110, 56)):
        b += circ(wx, -r + 4, r, "none", f'stroke="#3a2a1c" stroke-width="10"') + circ(wx, -r + 4, 9, "#3a2a1c") + "".join(line(wx, -r + 4, wx + math.cos(a * math.pi / 6) * r, -r + 4 + math.sin(a * math.pi / 6) * r, "#5a3a22", 4) for a in range(12))
    b += front
    return g(b, x, y, s, flip)


def b10_cart(x, y, s=1.0, flip=1, people="", hood="#e8dcc0", body="#3f4a62", wheel="#3a2a1c", hood_on=True):
    """A Cape cart ('kart'), bow right: two big wheels, a box, a canvas hood. People (sit=True, drawn at y=-40) go in `people` in cart-local coordinates."""
    b = ""
    if hood_on:
        b += path("M-150 -150 Q-160 -380 -10 -390 Q60 -388 80 -330 L40 -150 Z", hood) + path("M-150 -150 Q-160 -330 -80 -380 L-110 -150 Z", "#2a2218", e=op(.3))
        b += "".join(path(f"M{k} -150 Q{k-8} -330 {k+30} -384", "none", "#b8a880", 3, e=op(.7)) for k in (-110, -60, -10))
    b += people
    b += path("M-150 -112 L150 -112 L140 -34 L-140 -34 Z", body) + rect(-154, -120, 308, 12, wheel) + path("M150 -90 L330 -66", "none", wheel, 8)
    for wx, r in ((-70, 76), (80, 76)):
        b += circ(wx, -r + 4, r, "none", f'stroke="{wheel}" stroke-width="10"') + circ(wx, -r + 4, 10, wheel) + "".join(line(wx, -r + 4, wx + math.cos(a * math.pi / 6) * r, -r + 4 + math.sin(a * math.pi / 6) * r, "#5a3a22", 3) for a in range(12))
    return g(b, x, y, s, flip)


def b10_pair(x, y, s=1.0, flip=1, cols=("#6a3c24", "#2a1c14")):
    """two horses side by side in a team (the far one a little higher), facing right; (x, y) = feet of the near one."""
    return g(horse(-30, -16, 1, 1, cols[1]) + horse(0, 0, 1, 1, cols[0]) + line(-150, -176, -330, -130, "#1a1410", 3), x, y, s, flip)


def b10_vandyk(x, y, s=1.0, flip=1, sit=False, **k):
    """vandyk() that also puts the hat right on a seated man."""
    if not sit:
        return vandyk(x, y, s, flip, **k)
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#8a7a5a", trousers="#4a4036", hair="#1c1410", style="short", wide=1.0, shirt="#d8d0b8"), **k, "sit": True}))
    sh = -222
    b += ell(8, sh - 60, 56, 9, "#5a4a38") + ell(8, sh - 74, 26, 14, "#4a3c2c")
    return g(b, x, y, s * .96, flip)


def b10_hottentot(x, y, s=1.0, flip=1, sit=False, **k):
    if not sit:
        return hottentot(x, y, s, flip, **k)
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#9a8f6c", trousers="#6a5a44", hair="#14100c", style="short", wide=.95, shirt="#cfc7a8"), **k, "sit": True}), "#b88a5a", "#9a7048")
    sh = -222
    b += ell(8, sh - 58, 44, 8, "#6a5a44") + ell(8, sh - 70, 22, 12, "#5a4a38")
    return g(b, x, y, s * .94, flip)


def b10_smoke(x, y, h, o=.4):
    return "".join(ell(x + math.sin(i) * 14 * (i + 1) * .3, y - i * h / 6, 18 + i * 9, 16 + i * 6, "#5a5048", op(f"{o*(1-i*.1):.2f}")) for i in range(7))


def b10_whip(x0, y0, x1, y1):
    return path(f"M{x0} {y0} L{(x0+x1)/2:.0f} {y0-20} Q{x1-20} {y1-60} {x1} {y1}", "none", "#2a1c14", 4)


def b10_mount(y, col, seed, amp=40, step=170, rough=1.0):
    """Jagged bare mountains (angular, grey-green) standing on y, from the left to the right edge."""
    r = R(seed)
    pts, x = [], -60
    while x < W + 80:
        pts.append((x, y - r.uniform(.2, 1.0) * amp * 3))
        x += r.uniform(step * .6, step * 1.2)
    d = f"M-100 {y+400} L-100 {y-40} " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts) + f" L{W+100} {y-30} L{W+100} {y+400} Z"
    b = path(d, col)
    for px, py in pts[::2]:
        b += path(f"M{px:.0f} {py:.0f} l{r.uniform(20, 60)*rough:.0f} {r.uniform(60, 130):.0f} l-26 {r.uniform(30, 70):.0f}", "none", "#000", 14, op(.08))
    return b


def b10_table_mtn(x, y, s, col="#8a9ab0", cloud=True):
    b = path("M-420 0 L-380 -110 L-300 -150 L-260 -200 L-210 -208 L200 -208 L250 -200 L300 -150 L380 -100 L430 0 Z", col)
    if cloud:
        b += ell(0, -206, 240, 22, "#ffffff", op(.85)) + ell(120, -190, 160, 18, "#ffffff", op(.8))
    return g(b, x, y, s)


def b10_protea(x, y, s=1.0):
    b = line(0, 0, 0, -50, "#4a5a30", 5) + "".join(path(f"M0 -40 L{dx} {-50 - dy}", "none", "#5a7a3c", 5) for dx, dy in ((-22, 6), (-12, 22), (14, 20), (24, 4)))
    b += ell(0, -64, 22, 18, "#d9628a") + ell(0, -66, 12, 10, "#f2b8c8") + "".join(path(f"M{dx} -60 q{dx*.6:.0f} -26 {dx*.2:.0f} -34", "none", "#e07aa0", 4) for dx in (-16, -8, 8, 16))
    return g(b, x, y, s)


def b10_bush(x, y, w, h, cols=("#5a6a3a", "#4a5a30", "#6a7a44"), seed=1):
    r = R(seed)
    return "".join(ell(x + r.uniform(-w, w) * .5, y - r.uniform(0, h) * .5, r.uniform(.2, .4) * w, r.uniform(.25, .5) * h, r.choice(cols)) for _ in range(9))


def b10_aloe(x, y, s=1.0):
    b = "".join(path(f"M0 0 Q{dx*.5:.0f} {-dy*.6:.0f} {dx} {-dy}", "none", "#6a8a62", 9) for dx, dy in ((-60, 70), (-34, 100), (0, 120), (34, 100), (60, 70)))
    b += line(0, 0, 0, -170, "#6a5a3a", 5) + ell(0, -178, 9, 26, "#d9622a")
    return g(b, x, y, s)


def b10_fence(x0, x1, y, col="#f2efe6", h=44, step=22):
    return rect(x0, y - h + 12, x1 - x0, 6, col) + rect(x0, y - 16, x1 - x0, 6, col) + "".join(rect(px, y - h, 8, h, col) + path(f"M{px} {y-h} l4 -8 l4 8 Z", col) for px in range(int(x0), int(x1), step))


def b10_smile(x, y, s=1.0, flip=1, skin=("#4a3022", "#3a2418"), **k):
    """a dark-skinned man with a broad white smile (the young Negro servant)."""
    b = tint(man(0, 0, 1.0, 1, **k), *skin)
    b += path("M13 -290 Q24 -270 36 -292 Q24 -284 13 -290 Z", "#ffffff") + path("M13 -290 Q24 -284 36 -292", "none", "#2a1a14", 2)
    return g(b, x, y, s, flip)


def b10_walker(x, y, s=1.0, flip=1, skin=("#5a3a28", "#4a2e20"), bundle="#8a7a5a", **k):
    """a man walking home with a bundle on a stick over his shoulder."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(arm=[(18, 40), (44, 66)], arm2=[(-8, 62), (-2, 112)]), **k}), *skin)
    b += line(52, -190, -112, -300, "#6a4a2a", 5) + ell(-120, -306, 32, 26, bundle) + path("M-146 -306 L-94 -306", "none", "#2a1c14", 3)
    return g(b, x, y, s, flip)


def b10_ground(y, c1, c2, seed, tuft="#5a5a30"):
    return vgrad(0, y, W, H - y, c1, c2) + tufts(seed, y + 8, H - 10, 40, tuft)


# ================================================================ 1001
def b10_legislative_council():
    b = rect(0, 0, W, 640, "#7a6a54") + "".join(rect(x, 0, 12, 640, "#6a5a46", 0, op(.5)) for x in range(20, W, 110)) + rect(0, 600, W, 50, "#5a4a38")
    b += vgrad(0, 640, W, 260, "#4a3626", "#1e140e")
    # tall window onto Table Mountain
    b += rect(560, 80, 420, 400, "#3a2a1c", 6) + vgrad(580, 100, 380, 360, "#8ab4dc", "#e8efe6") + b10_table_mtn(770, 400, .4, "#8a9ab0") + rect(580, 400, 380, 60, "#6a8a5a")
    b += rect(765, 100, 10, 360, "#3a2a1c") + rect(580, 270, 380, 8, "#3a2a1c") + rect(540, 486, 460, 16, "#3a2a1c")
    for fx, d in ((548, 1), (992, -1)):
        b += path(f"M{fx-d*10} 60 L{fx+d*40} 60 C{fx+d*34} 240 {fx+d*14} 330 {fx+d*40} 500 L{fx-d*14} 500 Z", "#7a2a34")
    # royal arms picture and a flag
    b += frame(150, 130, 220, 280, "#7a3a40") + frame(1230, 140, 200, 250, "#3a4a6a")
    b += circ(260, 270, 50, "#c79a4a") + path("M230 330 L260 220 L290 330 Z", "#efe6d2", e=op(.8))
    b += line(1100, 70, 1100, 520, "#4a3220", 8) + path("M1100 80 L1210 100 L1100 150 Z", "#b0392f") + path("M1100 100 L1180 108", "none", "#efe6d2", 6)
    # long table with green cloth
    b += ell(630, 620, 560, 22, "#3a6a46") + path("M70 620 L1190 620 L1190 640 L70 640 Z", "#2e5a3a")
    # councillors behind the table, all facing right toward the reader at the head (right side)
    cols = [("#2a2a34", "#9a8a70"), ("#3a3028", "#cfc9c0"), ("#222a38", "#6a4a30"), ("#2e2a30", "#b8a070"), ("#34302a", "#8a8a88")]
    for i, (cx, (c, hr)) in enumerate(zip((300, 470, 640, 810, 980), cols)):
        b += englishman(cx, 760 + (i % 2) * 6, 1.0, 1, hat=False, sit=True, coat=c, hair=hr, beard=("#9a8870", 22) if i % 2 == 0 else None, arm=[(20, 70), (70, 80)], arm2=[(10, 70), (50, 86)], seat="#4a2a1a", tilt=(-3 if i % 2 else 3))
    # a clerk writing at the left end
    b += englishman(160, 764, .96, 1, hat=False, sit=True, coat="#3a3a48", hair="#2a1c14", beard=None, arm=[(20, 70), (80, 84)], arm2=[(10, 70), (60, 90)], seat="#4a2a1a", tilt=8)
    b += path("M70 636 L1190 636 L1210 780 L50 780 Z", "#2e5a3a") + rect(50, 780, 1160, 14, "#1a1410") + rect(100, 790, 18, 110, "#2a1a10") + rect(1130, 790, 18, 110, "#2a1a10")
    # the Governor standing at the head, reading a paper, epaulettes and a sash
    b += g(officer(0, 0, 1.0, -1, coat="#a8322a", trousers="#1c1f2a", hair="#b8b4ac", moust=None, beard=("#b8b4ac", 26), arm=[(-30, 60), (-70, 30)], arm2=[(-10, 70), (-30, 40)]), 1350, 800, 1.12)
    b += path("M1278 560 L1340 548 L1342 600 L1280 608 Z", "#f4efe2")
    # papers, inkwells, a candlestick
    b += "".join(rect(px, 612, 56, 8, "#f4efe2", 1) for px in (250, 420, 590, 760, 930)) + candle(1090, 628, .6)
    return b


# ================================================================ 1004
def b10_kaffir_ridge():
    b = vgrad(0, 0, W, 640, "#3a2a5e", "#c8586a", "#f7b25a") + sun(1060, 520, 78, "#ffe2a0") + cloud(300, 150, 1.5, "#f2a8a0", .6) + cloud(1200, 110, 1.2, "#e8a0b0", .55) + cloud(700, 250, 1.0, "#f6c0a0", .5)
    b += hill(520, "#6a3a5a", 5, 50) + hill(590, "#4a2a4e", 3, 40)
    # the valley with the kraal: round huts and fires
    b += rect(0, 700, W, 200, "#3a2444")
    for hx, hy, hs in ((260, 720, 1.0), (420, 750, .9), (560, 715, .8), (160, 760, 1.1)):
        b += g(path("M-60 0 Q-60 -64 0 -78 Q60 -64 60 0 Z", "#2a1a30") + ell(0, -4, 60, 8, "#120a18") + path("M-14 0 L-10 -30 L14 -30 L18 0 Z", "#0e0810"), hx, hy, hs)
    b += glow(330, 790, 120, "#ff8a3a", .5) + ell(330, 790, 14, 6, "#ffcf70") + line(200, 780, 460, 780, "#1a1020", 3, op(0))
    # the ridge with silhouetted warriors looking out over the country
    b += path("M600 700 Q760 600 1000 612 Q1260 620 1700 560 L1700 900 L600 900 Z", "#2a1a34")
    for wx, wy, ws, fl in ((880, 622, .72, 1), (1010, 614, .8, 1), (1150, 612, .74, -1), (1290, 596, .86, 1), (1420, 584, .78, -1)):
        b += b10_warrior(wx, wy + 40, ws, fl, spear=True, shield=(wx % 2 == 0))
    # cattle on the near slope
    for ox_, oy, osc, fl in ((700, 830, .62, 1), (820, 850, .56, -1), (960, 880, .7, 1), (1500, 870, .66, -1)):
        b += b10_ox(ox_, oy, osc, fl, col=SIL, horns=SIL)
    b += path("M0 900 L0 820 Q200 800 420 840 L520 900 Z", "#120a18")
    return b


# ================================================================ 1005
def b10_farm_burning():
    b = vgrad(0, 0, W, 600, "#0a0c26", "#2a1c42", "#8a3a3a") + "".join(circ(R(3).uniform(0, 1), 0, 0, "#000", op(0)) for _ in range(0))
    rr = R(9)
    b += "".join(circ(rr.uniform(0, W), rr.uniform(0, 330), rr.uniform(1, 2.4), "#f4efe0", op(f"{rr.uniform(.3, .9):.2f}")) for _ in range(60))
    b += glow(1100, 520, 520, "#ff7a2a", .55) + hill(500, "#1c1a30", 4, 40) + hill(560, "#14122a", 6, 30)
    # the burning farmstead on the hill
    b += g(house(0, 0, 1.0, "#3a2e30", "#1a1218", lit=False), 1120, 590, .75)
    for fx, fy, fh in ((1040, 520, 130), (1120, 480, 190), (1190, 520, 150), (1090, 440, 120)):
        b += path(f"M{fx-34} {fy+40} Q{fx-40} {fy-fh*.5:.0f} {fx} {fy-fh} Q{fx+10} {fy-fh*.4:.0f} {fx+40} {fy+40} Z", "#ff7a1c", e=op(.9)) + path(f"M{fx-18} {fy+40} Q{fx-16} {fy-fh*.3:.0f} {fx} {fy-fh*.6:.0f} Q{fx+12} {fy-fh*.2:.0f} {fx+20} {fy+40} Z", "#ffd86a")
    b += ell(1130, 360, 160, 70, "#3a2a2a", op(.55)) + ell(1220, 300, 120, 50, "#3a2a2a", op(.4))
    # the road, trees
    b += path("M-40 900 L-40 700 Q400 640 800 690 Q1250 740 1700 700 L1700 900 Z", "#2a2030") + tree(120, 690, 360, trunk="#1a1014", leaf=("#142018", "#1a2a1c", "#101c14"), seed=3) + tree(1500, 700, 300, trunk="#1a1014", leaf=("#142018", "#1a2a1c", "#101c14"), seed=8)
    # a flight: an ox-wagon moving left, the farmer leading, a mother with a child, running children, cattle driven ahead
    b += b10_wagon(980, 790, .9, -1, people=woman(30, -120, 1.0, 1, dress="#6a5a74", hair="#8a6a40", style="scarf", arm=[(14, 50), (40, 40)]) + child(-60, -120, 1.2, 1, col="#8a4a4a") + child(-100, -120, 1.1, 1, col="#4a5a7a"), canvas="#cdbf9c", body="#4a4a60")
    for k in range(3):
        b += b10_ox(520 - k * 150, 810, .55, -1, col="#4a3a2c")
    b += dutch_farmer(330, 860, 1.1, -1, arm=[(-30, 60), (-60, 20)], arm2=[(-10, 70), (-20, 100)]) + line(310, 640, 270, 860, "#2a1c14", 6)
    b += child(150, 880, 1.1, -1, col="#8a6a4a") + woman(60, 890, 1.1, -1, dress="#5a4a64", hair="#8a6a40", style="scarf", arm=[(-10, 60), (-30, 90)])
    b += rect(0, 0, W, H, "#080a22", 0, op(.25)) + glow(1120, 520, 360, "#ff9a3a", .22)
    b += "".join(circ(rr.uniform(960, 1300), rr.uniform(200, 520), rr.uniform(1.5, 3), "#ffb04a", op(f"{rr.uniform(.4, .9):.2f}")) for _ in range(40))
    return b


# ================================================================ 1006
def b10_column_veld():
    b = sky_day("#8ab8e0", "#f4ecd6", 480) + cloud(300, 120, 1.4, o=.8) + cloud(1100, 160, 1.1, o=.7) + b10_mount(470, "#8a9ab6", 3, 40) + b10_mount(500, "#9a8a7a", 7, 26, 230)
    b += rect(0, 480, W, 420, "#b89a62") + vgrad(0, 480, W, 420, "#c8aa70", "#8a6a3c")
    b += "".join(b10_bush(rr, ry, 90, 50, ("#6a7a3c", "#8a8a48", "#5a6a30"), seed=i) for i, (rr, ry) in enumerate(((140, 560), (680, 540), (1480, 560), (1160, 520))))
    b += tufts(4, 500, 880, 50, "#8a7a3c") + b10_aloe(1530, 640, .8) + b10_aloe(90, 700, 1.0)
    # winding road
    b += path("M0 700 Q600 610 1100 560 Q1400 540 1700 520 L1700 580 Q1400 604 1100 622 Q600 680 0 800 Z", "#a07a4c") + path("M0 800 Q600 680 1100 622 Q1400 604 1700 580", "none", "#70522e", 3)
    def soldier(x, y, s, fl=-1):
        b = man(x, y, s, fl, coat="#b0372f", trousers="#e4dfd2", hair="#4a3322", style="short", wide=.95, arm=[(14, 60), (26, 100)], arm2=[(-8, 62), (4, 110)], shirt="#efe9dc")
        b += g(rect(-8, -372, 34, 40, "#1a1a22", 4) + rect(-12, -336, 42, 6, "#1a1a22") + rect(0, -388, 18, 18, "#e8e0d0", 3), x, y, s * 1.0, fl)
        b += g(line(34, -230, 40, -4, "#4a3220", 6) + line(34, -240, 38, -300, "#cfd6e0", 3) + path("M-18 -246 L40 -190", "none", "#efe9dc", 7, op(.9)), x, y, s, fl)
        return b
    # the column from the far right toward the left foreground: rows
    rows = ((1330, 584, .52), (1200, 604, .6), (1040, 636, .7), (850, 686, .84), (650, 760, 1.0), (460, 850, 1.18))
    for (rx, ry, rs) in rows:
        for k in (-1, 0, 1):
            b += soldier(rx + k * 54 * rs, ry + k * 12 * rs, rs)
    # the commander on horseback at the head
    hx, hy, hs = 230, 880, .85
    b += horse(hx, hy, hs, -1, "#5a3a24") + officer(hx + 10 * hs, hy - 196 * hs + 80 * hs, .8, -1, sit=True, coat="#b0372f", hair="#8a8a88", moust=None, arm=[(-20, 60), (-50, 60)], arm2=[(-10, 70), (-30, 90)])
    # an ox-drawn gun carriage behind
    b += g(rect(-100, -70, 200, 24, "#3a2a1c") + path("M-100 -70 L-140 -88 L-170 -80 L100 -70 Z", "#3a3a40") + path("M-100 -74 L120 -92 L120 -78 L-100 -60 Z", "#2a2a30") + circ(-60, -50, 50, "none", 'stroke="#3a2a1c" stroke-width="9"') + circ(-60, -50, 8, "#3a2a1c") + circ(60, -50, 50, "none", 'stroke="#3a2a1c" stroke-width="9"') + circ(60, -50, 8, "#3a2a1c"), 1320, 610, .5, -1)
    b += glow(900, 470, 600, "#fff2c0", .15)
    return b


# ================================================================ 1007
def b10_harry_smith():
    b = rect(0, 0, W, 900, "#c8b88a") + vgrad(0, 0, W, 560, "#d8ccA0".replace("A", "a"), "#b8a874")
    # tent walls with a wide opening to the dry veld
    b += path("M0 0 L1600 0 L1600 60 Q800 200 0 60 Z", "#e2d6b0") + path("M0 0 L460 0 Q320 260 360 900 L0 900 Z", "#d6c89c") + path("M1600 0 L1140 0 Q1280 260 1240 900 L1600 900 Z", "#d6c89c")
    b += vgrad(380, 100, 840, 520, "#9cc4e4", "#ece0b8") + b10_mount(520, "#a09a8a", 5, 28) + rect(380, 520, 840, 100, "#c8aa70") + b10_aloe(520, 620, .6) + b10_aloe(1040, 616, .5)
    b += rect(0, 700, W, 200, "#8a6a44") + vgrad(0, 700, W, 200, "#9a7a50", "#6a4a2c") + rect(560, 690, 560, 14, "#7a5a38", 0, op(.0))
    b += rect(620, 640, 480, 14, "#5a3a22") + rect(640, 654, 14, 90, "#4a2e1a") + rect(1070, 654, 14, 90, "#4a2e1a") + path("M640 640 L1080 640 L1090 660 L630 660 Z", "#7a2a34") + rect(700, 628, 130, 12, "#f4efe2", 2) + rect(880, 626, 90, 14, "#e8dcc0", 2) + candle(1030, 636, .5)
    b += line(120, 70, 120, 820, "#4a3220", 8) + path("M120 90 L250 110 L120 170 Z", "#b0392f") + path("M120 112 L220 124", "none", "#efe6d2", 6)
    # General Sir Harry Smith: white hair, red coat with epaulettes, a sash, hand held out
    b += g(officer(0, 0, 1.0, -1, coat="#a8322a", trousers="#1c1f2a", hair="#d8d4cc", moust=None, beard=None, arm=[(-30, 54), (-70, 30)], arm2=[(-10, 64), (-30, 100)]), 1020, 760, 1.18)
    b += path("M965 520 L1070 600", "none", "#d9b24c", 7) 
    # the chiefs in their karosses (cloaks): dignified, standing, hands open; one lays a spear on the ground
    for cx, cy, cs, col, tilt in ((540, 800, 1.1, "#8a5a3c", -3), (700, 790, 1.14, "#a0724a", -5), (860, 812, 1.08, "#6a4a38", -2)):
        b += tint(man(cx, cy, cs, 1, coat=col, trousers="#4a3624", shirt=col, hair="#14100c", style="short", wide=1.15, arm=[(18, 60), (44, 50)], arm2=[(-4, 62), (10, 104)], tilt=tilt), "#6a4028", "#5a3420")
    b += line(430, 880, 770, 860, "#3a2a1c", 5) + path("M770 860 l30 -4 l-26 -10 Z", "#cfd6e0") + circ(470, 868, 26, "#8a5a3a", op(.0))
    # officers behind the general and two sentries
    b += officer(1190, 740, .95, -1, hair="#2a1c14") + officer(1320, 750, .9, -1, hair="#8a6a40", moust="#8a6a40")
    b += g(man(0, 0, 1, 1, coat="#b0372f", trousers="#e4dfd2", hair="#4a3322", style="short", wide=.95, arm=[(14, 60), (26, 100)], arm2=[(-8, 62), (4, 110)]) + line(34, -230, 40, -4, "#4a3220", 6) + line(34, -240, 38, -300, "#cfd6e0", 3), 190, 800, 1.0, 1)
    b += glow(800, 300, 500, "#fff0c0", .2)
    return b


# ================================================================ 1009
def b10_laager():
    b = sky_day("#a8c0d8", "#f2e4c0", 470) + cloud(400, 130, 1.5, "#f0e8d8", .7) + b10_mount(470, "#8a8a94", 6, 36) + b10_mount(500, "#a89a82", 2, 22, 240)
    # far smoke of burning farms
    for sx in (240, 520, 1380):
        b += b10_smoke(sx, 470, 340, .45)
    b += b10_ground(470, "#c4a468", "#8a6a3c", 3, "#8a7a3a")
    # the circle of wagons (seen from the side), a cattle herd inside, farmers with guns
    b += b10_wagon(260, 640, .72, 1, hood=True, canvas="#d8cdae", body="#5a6a8a") + b10_wagon(1330, 620, .68, -1, hood=True, canvas="#cfc4a4", body="#6a5a4a")
    b += b10_wagon(800, 600, .52, 1, hood=True, canvas="#d8cdae", body="#4a5a70")
    for ox_, oy, osc, fl in ((560, 700, .6, 1), (680, 730, .55, -1), (860, 700, .58, 1), (1000, 740, .6, -1), (1100, 690, .5, 1)):
        b += b10_ox(ox_, oy, osc, fl, col="#7a5a3a")
    # people: the men on watch, the women and children by the wheels in front
    def gun(x, y, s, fl):
        return g(line(20, -150, 100, -250, "#3a2a1c", 8) + line(100, -250, 130, -276, "#2a2a30", 5), x, y, s, fl)
    b += dutch_farmer(420, 830, 1.15, 1, arm=[(30, 50), (90, 30)], arm2=[(10, 62), (60, 66)]) + gun(420 + 0, 830, 1.15, 1)
    b += dutch_farmer(1130, 838, 1.12, -1, hair="#6a5a40", beard=("#6a5a40", 30), arm=[(30, 50), (90, 30)], arm2=[(10, 62), (60, 66)]) + gun(1130, 838, 1.12, -1)
    b += dutch_farmer(720, 810, 1.0, 1, coat="#4a3a2c", arm=[(24, 70), (50, 80)])
    b += woman(940, 880, 1.15, -1, dress="#5a4a64", hair="#8a6a40", style="scarf", sit=True, arm=[(-14, 60), (-30, 70)], arm2=[(-10, 60), (-20, 80)]) + child(870, 886, 1.3, 1, col="#a8484a") + child(1010, 890, 1.15, -1, col="#4a6a8a")
    b += woman(560, 884, 1.12, 1, dress="#7a5a4a", hair="#6a4a30", style="scarf", arm=[(14, 60), (34, 100)]) + child(640, 890, 1.2, -1, col="#6a8a5a")
    b += b10_aloe(60, 700, .9) + tufts(5, 700, 890, 25, "#8a7a3a")
    return b


# ================================================================ 1011
def b10_inn_ram():
    b = sky_day("#78a8d8", "#f2ead2", 470) + cloud(400, 120, 1.3, o=.8) + cloud(1150, 170, 1.0, o=.7) + hill(400, "#7a9a82", 3, 30) + b10_table_mtn(1080, 440, .55, "#7a8aa8") + hill(450, "#6a8a62", 7, 18)
    b += b10_ground(450, "#6f9a52", "#5a7a3c", 6, "#3f6a2a") + rect(0, 740, W, 160, "#b89868") + path("M0 740 L1600 760 L1600 900 L0 900 Z", "#a8885a") + tufts(8, 760, 890, 16, "#8a7a4a")
    # the small whitewashed inn with a palisade (picket fence)
    b += rect(740, 350, 640, 260, "#f4eee0") + path("M710 352 L1060 250 L1410 352 Z", "#7a5a3a") + rect(780, 400, 90, 120, "#3a4a6a") + rect(1210, 400, 90, 120, "#3a4a6a") + rect(980, 440, 110, 170, "#5a3a22") + rect(1000, 462, 70, 100, "#4a2e1a", 0, op(.4))
    b += rect(740, 590, 640, 20, "#d8cdb0") + b10_fence(600, 1500, 650, "#faf6ea", 56, 24) + tree(1450, 560, 360, seed=4) + tree(660, 560, 300, seed=2)
    # the host in the doorway: a short Dutchman with a carefree face
    b += dutch_farmer(1100, 640, .84, 1, coat="#6a5a4a", arm=[(14, 60), (30, 96)])
    # the ram butting at the passers-by
    ram = ell(0, -62, 54, 34, "#f2eee2") + "".join(circ(dx, -70 + dy, 24, "#ece7d8") for dx, dy in ((-30, 0), (0, -16), (30, -4), (-10, 12))) + path("M54 -70 L96 -62 L92 -34 L56 -40 Z", "#3a2a22") + path("M60 -84 Q84 -112 100 -86 Q92 -78 84 -84", "none", "#cdbf9c", 9) + circ(80, -60, 3, "#f4efe0")
    for a in (-30, -10, 22, 44):
        ram += line(a, -36, a, 0, "#3a2a22", 8)
    b += g(ram, 640, 800, 1.5)
    # Zelyony hurries back, the Baron laughs; Goncharov watches; the carts stand behind
    b += zelyony(480, 840, 1.12, -1, arm=[(-24, 40), (-60, 20)], arm2=[(-10, 60), (-40, 80)]) + baron(330, 850, 1.1, 1, arm=[(20, 60), (60, 40)]) + goncharov(220, 870, 1.15, 1, arm=[(24, 50), (60, 20)])
    b += posyet(880, 700, 1.0, 1, arm=[(30, 40), (86, 20)], arm2=[(0, 62), (20, 110)])
    b += b10_cart(1330, 790, .82, 1, hood="#e8dcc0") + g(horse(0, 0, 1, 1, "#6a3c24"), 1530, 760, .44) + vandyk(1190, 800, 1.0, -1, arm=[(-10, 60), (-30, 100)]) + hottentot(1110, 830, .62, -1)
    return b


# ================================================================ 1013
def b10_road_rain():
    b = vgrad(0, 0, W, 560, "#2a3a5c", "#6a7a98", "#a8b0bc") + path("M0 0 L1600 0 L1600 150 Q1100 80 700 190 Q300 280 0 190 Z", "#1c2640", e=op(.7))
    b += ell(1250, 150, 300, 80, "#2c3452", op(.6)) + ell(500, 120, 260, 70, "#323e5e", op(.6))
    b += path("M1240 150 L1196 270 L1230 268 L1170 420 L1280 270 L1244 272 L1290 150 Z", "#fff6c8") + glow(1230, 280, 120, "#fff6c8", .35)
    b += b10_mount(520, "#4a5a78", 4, 44) + b10_table_mtn(300, 530, .8, "#4a5870", False) + b10_mount(560, "#4a6a58", 9, 22, 240)
    b += vgrad(0, 540, W, 360, "#4a6a44", "#2f4a2c") + tufts(3, 560, 700, 50, "#8a9a58")
    # a marshy valley with reeds and standing water
    b += ell(1120, 640, 300, 28, "#6a8aa0", op(.6)) + ell(260, 680, 220, 22, "#6a8aa0", op(.5)) + "".join(path(f"M{x} 660 q4 -40 -2 -62", "none", "#3a4a28", 4) for x in range(1000, 1240, 14))
    b += path("M0 900 L0 770 Q500 700 1000 720 Q1400 730 1700 700 L1700 900 Z", "#8a6a4a") + path("M0 800 Q500 740 1000 756 Q1400 764 1700 740", "none", "#6a4a30", 3) + ell(300, 850, 180, 12, "#9ab0c0", op(.5)) + ell(1100, 860, 150, 10, "#9ab0c0", op(.5))
    # the first cart: Vandyk driving, Goncharov and the Baron, Zelyony singing with arm raised
    b += b10_pair(1080, 830, .62, 1) + b10_cart(660, 840, .95, 1, people=(
        b10_vandyk(110, -30, .96, 1, sit=True, arm=[(30, 50), (110, 20)], arm2=[(20, 60), (80, 70)])
        + zelyony(-10, -34, .96, 1, sit=True, arm=[(30, 20), (50, -40)], arm2=[(10, 64), (50, 80)], tilt=-8)
        + goncharov(-90, -30, .96, 1, sit=True, arm=[(20, 70), (70, 80)], arm2=[(10, 60), (40, 90)])))
    b += b10_whip(780, 640, 940, 650)
    # the second cart far behind (small), the scholars under the hood
    b += b10_pair(1500, 740, .28, 1, ("#4a3020", "#2a1c14")) + b10_cart(1300, 750, .42, 1)
    b += rain(5, 220, .45, "#dce6f0") + rect(0, 0, W, H, "#1c2a44", 0, op(.12))
    return b


# ================================================================ 1014
def b10_fox_and_hounds():
    b = vgrad(0, 0, W, 600, "#101836", "#2c3a5e", "#6a6a82") + "".join(circ(R(7).uniform(0, 1), 0, 0, "#000", op(0)) for _ in range(0))
    b += hill(560, "#1a2438", 4, 40) + b10_table_mtn(1250, 600, .5, "#1a2438", False)
    b += rect(0, 620, W, 280, "#34301f") + vgrad(0, 620, W, 280, "#4a3e2a", "#241c12") + path("M0 760 Q600 720 1700 780 L1700 900 L0 900 Z", "#3a3022")
    # the long one-storey stone inn with a wide veranda and lit windows
    b += rect(440, 380, 1100, 250, "#6a5e52") + "".join(rect(440 + (i % 8) * 138, 392 + (i // 8) * 40, 130, 34, "#7a6e60", 0, op(.5)) for i in range(16)) + path("M410 384 L1000 300 L1570 384 L1570 400 L410 400 Z", "#3a2a24")
    for wx in (500, 700, 1160, 1360):
        b += glow(wx + 40, 480, 120, "#ffc873", .45) + rect(wx, 440, 80, 110, "#ffd27a") + rect(wx + 38, 440, 6, 110, "#4a3a2a") + rect(wx, 488, 80, 5, "#4a3a2a")
    b += rect(430, 600, 1120, 24, "#4a3a2c") + rect(430, 626, 1120, 16, "#3a2c20") + "".join(rect(px, 560, 12, 66, "#4a3a2c") for px in range(450, 1540, 160))
    b += rect(940, 450, 110, 150, "#4a2e1a") + rect(955, 470, 80, 130, "#ffd27a", 0, op(.7)) + lantern(1000, 520, 1.0) + lantern(520, 560, .7)
    b += g(path("M-30 0 L30 0 L26 40 L-26 40 Z", "#d9a24a") + rect(-3, 40, 6, 50, "#4a3a2c"), 760, 620, .001)
    # the carts stopped on the left: horses already being unharnessed by the coachmen
    b += b10_cart(210, 870, .9, 1, people=(officer(-70, -34, .95, 1, sit=True, coat="#2a2a38", hair="#6a4a30", moust="#6a4a30", arm=[(10, 70), (60, 80)], arm2=[(10, 60), (50, 90)], tilt=6)
                                           + man(40, -34, .95, 1, coat="#3a3a48", trousers="#1c1f2a", hair="#5a3a24", style="bald", beard=("#8a6a44", 26), sit=True, arm=[(14, 70), (50, 76)], arm2=[(10, 60), (40, 90)], tilt=-4)))
    b += g(horse(0, 0, 1, 1, "#6a3c24"), 540, 850, .62) + vandyk(690, 850, 1.1, -1, arm=[(-20, 60), (-50, 90)]) + hottentot(780, 860, 1.0, -1, arm=[(-14, 60), (-30, 90)])
    # the Baron, Goncharov and Zelyony going up the veranda steps; Posyet protests, arms spread
    b += rect(1120, 640, 360, 12, "#4a3a2c") + baron(1250, 646, 1.0, 1, arm=[(20, 60), (50, 90)]) + goncharov(1370, 650, 1.0, 1, arm=[(20, 60), (50, 90)]) + zelyony(1450, 654, .98, 1, arm=[(10, 60), (30, 96)])
    b += posyet(960, 800, 1.1, -1, arm=[(-40, 20), (-90, -10)], arm2=[(-30, 40), (-70, 40)], tilt=-5)
    b += rain(8, 260, .5, "#c8d6e8") + rect(0, 0, W, H, "#0a1030", 0, op(.18)) + glow(1000, 520, 500, "#ffc873", .18)
    return b


# ================================================================ 1015
def b10_supper_room():
    b = rect(0, 0, W, 640, "#d8cca8") + "".join(rect(x, 0, 6, 640, "#c8b890", 0, op(.7)) for x in range(20, W, 70)) + rect(0, 590, W, 60, "#a8906a") + vgrad(0, 640, W, 260, "#7a4a2a", "#3a2214")
    b += "".join(line(800 + (x - 800) * .55, 640, x, H, "#2a160c", 3, op(.3)) for x in range(-600, 2300, 150))
    b += piano(210, 700, 1.15) + frame(500, 130, 220, 180, "#8a9a7a") + frame(1260, 120, 170, 220, "#7a8aa0")
    b += lamp(780, 520, 1.1, "#d9a24a") + rug(800, 840, 720, "#6e2a2c")
    # a long table with white cloth, a Bible, notebooks, needlework
    b += path("M300 640 L1500 640 L1530 800 L270 800 Z", "#f1eadb") + ell(900, 640, 600, 18, "#faf6ea") + rect(320, 800, 16, 100, "#2a160c") + rect(1440, 800, 16, 100, "#2a160c")
    b += rect(560, 622, 100, 22, "#2a2018", 3) + rect(566, 626, 88, 3, "#c79a4a") + rect(1180, 626, 80, 12, "#c8483a", 2) + rect(1200, 622, 70, 12, "#3a5a8a", 2) + "".join(plate(x, 642, "#b8602c", .5) for x in (940, 1040))
    # the travellers seated behind: all face right, toward the servant
    seat = "#4a2e1a"
    b += goncharov(400, 790, 1.0, 1, sit=True, seat=seat, arm=[(20, 70), (70, 80)], arm2=[(10, 60), (50, 90)]) + baron(560, 790, 1.0, 1, sit=True, seat=seat, arm=[(20, 70), (60, 70)], arm2=[(10, 60), (50, 90)])
    b += zelyony(720, 790, 1.0, 1, sit=True, seat=seat, arm=[(20, 70), (60, 60)], arm2=[(10, 60), (40, 90)]) + posyet(1060, 790, 1.0, 1, sit=True, seat=seat, arm=[(20, 70), (80, 70)], arm2=[(10, 60), (50, 90)])
    b += man(1200, 790, 1.0, 1, coat="#3a3a48", trousers="#1c1f2a", hair="#5a3a24", style="short", beard=("#8a6a44", 26), sit=True, seat=seat, arm=[(20, 70), (60, 80)], arm2=[(10, 60), (40, 90)])
    # the laughing young Negro servant with a tray (mutton, ham, chicken, tea, bread, cheese)
    b += b10_smile(1420, 870, 1.18, -1, coat="#e8e2d4", trousers="#3a3a48", hair="#14100c", style="short", wide=1.15, shirt="#f4efe2", apron=True, arm=[(-30, 60), (-70, 40)], arm2=[(-10, 60), (-50, 50)])
    b += g(ell(0, 0, 80, 12, "#c9ced6") + ell(-20, -10, 34, 14, "#c89048") + ell(24, -10, 28, 14, "#e8a8a0") + ell(0, -12, 18, 10, "#f4e8a0"), 1290, 600 + 36 + 6, 1.0)
    return b


# ================================================================ 1016
def b10_morning_protea():
    b = sky_day("#78b4e4", "#f6f0d8", 480) + sun(260, 130, 54) + cloud(700, 140, 1.6, o=.85) + cloud(1280, 100, 1.0, o=.7)
    b += b10_mount(500, "#8a9aa8", 11, 50, 200) + b10_mount(560, "#a0988a", 5, 30, 260)
    b += vgrad(0, 540, W, 360, "#8aa05a", "#5a7a38") + tufts(3, 560, 700, 60, "#5a7a30")
    # fields with grazing cattle and a fence on the hills
    b += path("M0 640 Q500 560 1100 600 Q1450 620 1700 590 L1700 700 L0 720 Z", "#9ab068") + b10_fence(60, 560, 640, "#8a7a5a", 26, 40)
    for ox_, oy, osc, fl in ((880, 650, .26, 1), (960, 660, .24, -1), (1040, 645, .22, 1), (200, 690, .3, -1)):
        b += b10_ox(ox_, oy, osc, fl, col="#6a4a32")
    b += b10_bush(1420, 660, 170, 80, seed=2) + b10_bush(120, 780, 230, 100, ("#4a6a34", "#5a7a3c", "#3a5a2c"), seed=4)
    # the road after rain: clay, wheel ruts and puddles
    b += path("M-40 900 L-40 780 Q600 700 1100 720 Q1400 730 1700 700 L1700 900 Z", "#b0704a") + path("M-40 840 Q600 760 1100 780 Q1400 790 1700 760", "none", "#8a5030", 5) + ell(420, 860, 150, 12, "#cfe0ec", op(.55)) + ell(1180, 850, 110, 9, "#cfe0ec", op(.5))
    for px, py, ps in ((120, 840, 1.4), (300, 820, 1.1), (1500, 800, 1.2), (1350, 790, .9)):
        b += b10_protea(px, py, ps)
    for px, py, ps in ((1530, 880, 1.7), (50, 890, 1.5)):
        b += b10_protea(px, py, ps)
    b += b10_pair(1060, 800, .66, 1) + b10_cart(640, 810, 1.0, 1, people=(
        b10_vandyk(110, -30, .96, 1, sit=True, arm=[(30, 50), (100, 20)], arm2=[(20, 60), (80, 70)])
        + zelyony(-10, -34, .96, 1, sit=True, arm=[(20, 70), (60, 60)], arm2=[(10, 64), (40, 90)])
        + goncharov(-90, -30, .96, 1, sit=True, arm=[(20, 50), (70, 20)], arm2=[(10, 60), (40, 90)])))
    b += b10_whip(760, 610, 900, 640) + b10_cart(1360, 720, .46, 1) + b10_pair(1500, 700, .26, 1, ("#4a3020", "#2a1c14"))
    return b


# ================================================================ 1018
def b10_ox_wagons():
    b = sky_day("#78aada", "#f6efd8", 450) + cloud(400, 130, 1.5, o=.85) + cloud(1200, 90, 1.1, o=.7) + b10_mount(450, "#8a98ac", 6, 40, 210) + b10_mount(500, "#a89a82", 3, 22, 260)
    b += vgrad(0, 480, W, 420, "#b8a060", "#8a6a3c") + tufts(2, 500, 680, 40, "#7a7a36") + b10_bush(1380, 560, 160, 70, seed=3) + b10_bush(150, 540, 200, 70, ("#5a6a38", "#4a5a30", "#6a7a44"), seed=5)
    # the road
    b += path("M-40 900 L-40 640 Q500 600 1100 620 Q1450 630 1700 600 L1700 900 Z", "#c09860") + path("M-40 760 Q500 720 1100 740 Q1450 750 1700 720", "none", "#9a7040", 4)
    # the Malay wagon in the middle distance, going left: arched canvas, crammed with colourful people in checked red kerchiefs
    ppl = ""
    for px, fem, col, sc in ((-150, True, "#d8483a", .9), (-80, False, "#3a7a8a", .9), (-10, True, "#e8a82a", .9), (60, False, "#8a3a6a", .9), (130, True, "#4a8a5a", .9)):
        sk = ("#a8704a", "#8a5a3c") if px % 2 == 0 else ("#b88a5a", "#9a7048")
        if fem:
            ppl += tint(woman(px, -100, sc, 1, dress=col, hair="#b8382a", style="scarf", arm=[(10, 50), (24, 76)]), *sk)
        else:
            ppl += malay(px, -100, sc, 1, coat=col)
    ppl += tint(child(-190, -100, 1.0, 1, col="#d8483a", hair="#14100c"), "#a8704a", "#8a5a3c") + "".join(circ(x, -310, 3, "#000", op(0)) for x in (0,))
    b += b10_wagon(1000, 700, .66, -1, people=ppl, canvas="#e4d8b4", body="#a84a3a", hood=False)
    b += path("M-200 -130 Q-200 -250 0 -262 Q200 -250 200 -130", "none", "#e4d8b4", 10)
    b += b10_ox(280, 680, .52, -1, col="#7a5a3a") + b10_ox(160, 690, .52, -1, col="#5a3a26")
    # foreground: a long ox-wagon with a Hottentot driver on the box, a boy running at the oxen, four oxen in a row
    b += b10_wagon(440, 850, .82, 1, people=b10_hottentot(110, -30, 1.0, 1, sit=True, arm=[(30, 50), (110, 10)], arm2=[(20, 60), (60, 70)], coat="#8a7a5a"), canvas="#d8c9a0", body="#4a6a58")
    for i, (ox_, oy, col) in enumerate(((800, 850, "#6a4632"), (990, 860, "#8a6444"), (1180, 850, "#3a2a22"), (1370, 860, "#6a4632"))):
        b += b10_ox(ox_, oy, .8, 1, col=col, walk=(i % 2) * 12 - 6)
    b += b10_whip(610, 660, 1060, 770) + b10_hottentot(900, 905, .7, 1, arm=[(30, 50), (70, 20)], arm2=[(-10, 60), (-30, 100)])
    # dust
    b += ell(150, 880, 200, 24, "#d8c090", op(.4)) + ell(760, 890, 150, 14, "#d8c090", op(.4))
    return b


# ================================================================ 1019
def b10_men_home_from_war():
    b = sky_day("#7ab0e0", "#f4ecd6", 460) + cloud(300, 140, 1.4, o=.8) + cloud(1100, 100, 1.2, o=.7) + b10_mount(460, "#8a9ab0", 7, 36, 200) + b10_mount(510, "#9a9a82", 5, 24, 260)
    b += vgrad(0, 490, W, 410, "#8aa05a", "#6a7a3c") + tufts(4, 510, 700, 50, "#5a6a2a") + b10_bush(1480, 590, 150, 70, seed=6) + b10_bush(300, 580, 200, 60, seed=7)
    b += path("M-40 900 L-40 700 Q500 650 1100 660 Q1450 664 1700 640 L1700 900 Z", "#b0804c") + path("M-40 810 Q500 760 1100 770 Q1450 774 1700 750", "none", "#8a5a30", 4)
    # the cart with Goncharov asking Vandyk, going right on the far side; the men walk left in the foreground
    b += b10_pair(1450, 740, .5, 1) + b10_cart(1050, 750, .78, 1, people=(
        b10_vandyk(110, -30, .96, 1, sit=True, arm=[(30, 50), (100, 20)], arm2=[(20, 60), (80, 70)])
        + goncharov(-40, -30, .96, 1, sit=True, arm=[(30, 40), (86, 20)], arm2=[(10, 60), (40, 90)], tilt=6)))
    b += b10_whip(1160, 560, 1290, 586)
    cols = (("#7a6a5a", "#4a4036", "#c8b898"), ("#3a4a6a", "#4a4036", "#d8d0b8"), ("#8a5a3a", "#3a3a44", "#d8c8a0"), ("#5a6a4a", "#4a3a30", "#d0c8a8"), ("#6a4a5a", "#3a3a40", "#e0d8c0"))
    for i, (cx, cy, csc, (cc, tc, sh_)) in enumerate(((760, 800, 1.14, cols[0]), (560, 830, 1.2, cols[1]), (330, 810, 1.16, cols[2]), (140, 850, 1.22, cols[3]), (880, 700, .76, cols[4]), (700, 690, .72, cols[0]))):
        b += b10_walker(cx, cy, csc, -1, coat=cc, trousers=tc, shirt=sh_, hair="#14100c", style="short", wide=1.0, bundle=("#8a7a5a", "#6a7a8a", "#a07a5a")[i % 3])
        b += g(ell(8, -334, 52, 9, "#5a4a36") + ell(8, -346, 24, 14, "#4a3c2c"), cx, cy, csc, -1) if i % 2 == 0 else ""
    b += ell(500, 885, 300, 14, "#d8b880", op(.35))
    return b


# ================================================================ 1020
def b10_birds_vanish():
    b = sky_day("#6aa4dc", "#f2ecd4", 470) + cloud(500, 120, 1.6, o=.85) + cloud(1200, 80, 1.1, o=.7) + b10_mount(470, "#8a9aae", 4, 36, 220) + b10_mount(520, "#9a9684", 8, 22, 280)
    b += vgrad(0, 500, W, 400, "#8aa05a", "#6a8a3c") + tufts(6, 520, 700, 50, "#4a6a28") + b10_bush(1250, 590, 200, 80, seed=2) + b10_bush(240, 600, 220, 70, seed=9) + b10_aloe(700, 600, .5)
    # a white farmhouse with a gable far away, an omnibus and a horseman on the road
    b += g(rect(-60, -50, 120, 50, "#f4eee0") + path("M-72 -48 L-30 -96 L30 -96 L72 -48 Z", "#7a5a3a"), 940, 600, 1.0)
    b += path("M-40 900 L-40 720 Q500 660 1100 676 Q1450 684 1700 650 L1700 900 Z", "#b0804c") + path("M-40 810 Q500 760 1100 776 Q1450 784 1700 750", "none", "#8a5a30", 4)
    b += g(rect(-90, -110, 180, 70, "#c8483a", 4) + rect(-80, -140, 160, 34, "#e8d8a8", 4) + circ(-50, -30, 28, "none", 'stroke="#3a2a1c" stroke-width="7"') + circ(50, -30, 28, "none", 'stroke="#3a2a1c" stroke-width="7"') + "".join(rect(-70 + k * 40, -134, 24, 22, "#4a5a6a") for k in range(4)), 640, 690, .9, -1) + g(horse(0, 0, 1, 1, "#3a2a22"), 380, 690, .38)
    b += horse(1180, 700, .34, -1, "#5a3a24") + dutch_farmer(1180 - 4, 700 - 196 * .34 + 30, .3, -1, sit=True)
    # the scholars' cart (behind, left), the artists' cart in front (right), both going right
    b += b10_pair(520, 850, .62, 1, ("#4a3020", "#2a1c14")) + b10_cart(160, 860, .95, 1, people=(
        man(110, -30, .96, 1, coat="#5a5a4a", trousers="#3a3a40", hair="#3a2a1c", style="short", moust="#3a2a1c", sit=True, arm=[(30, 50), (100, 20)], arm2=[(20, 60), (80, 70)])
        + posyet(-8, -34, .96, 1, sit=True, arm=[(20, 70), (60, 60)], arm2=[(10, 64), (40, 90)], tilt=-5)
        + man(-100, -34, .96, 1, coat="#4a4a58", trousers="#2a2a34", hair="#8a6a40", style="short", beard=("#8a6a44", 24), sit=True, arm=[(20, 70), (50, 80)], arm2=[(10, 60), (40, 90)], tilt=5)))
    b += b10_pair(1500, 850, .7, 1) + b10_cart(980, 870, 1.08, 1, people=(
        b10_vandyk(110, -30, .96, 1, sit=True, arm=[(30, 50), (100, 20)], arm2=[(20, 60), (80, 70)])
        + zelyony(-10, -34, .96, 1, sit=True, arm=[(30, 20), (70, -70)], arm2=[(10, 64), (50, 80)], tilt=-6)
        + goncharov(-90, -30, .96, 1, sit=True, arm=[(30, 20), (80, -50)], arm2=[(10, 60), (40, 90)], tilt=-4)))
    # the birds that fly up ahead
    def bird(x, y, s, col, wing):
        return g(path("M-26 0 Q-12 -16 0 -2 Q12 -16 26 0 Q12 -6 0 4 Q-12 -6 -26 0 Z", col) + path(f"M-26 0 Q-30 {wing} -22 {wing+4}", "none", col, 3), x, y, s)
    for bx, by, bs, bc in ((1250, 420, 1.1, "#2a2a36"), (1340, 360, .9, "#e8a82a"), (1450, 470, 1.0, "#3a6aa8"), (1180, 330, .8, "#c8483a"), (1380, 270, .7, "#2a2a36"), (1540, 380, .8, "#e8d8a8")):
        b += bird(bx, by, bs, bc, -10)
    # a lizard on the road
    b += g(path("M0 0 Q30 -10 70 -4 Q94 -2 110 -12 L120 -6 Q108 6 90 6 Q50 14 0 8 Z", "#5a7a3a") + "".join(line(x, 4, x + dx, 24, "#4a6a30", 4) for x, dx in ((28, -10), (40, 8), (70, -8), (82, 10))) + path("M0 4 Q-30 10 -60 0", "none", "#5a7a3a", 5) + circ(104, -8, 3, "#14100c"), 700, 840, 1.1)
    return b


SCENES_10 = [
    ("IV", 104, "1001_legislative_council", b10_legislative_council),
    ("IV", 106, "1002_customs_quay_table_bay", _h("b10_customs_quay")),
    ("IV", 109, "1003_frontier_fort", _h("b10_frontier_fort")),
    ("IV", 112, "1004_kaffir_ridge_dusk", b10_kaffir_ridge),
    ("IV", 114, "1005_farm_burning_flight", b10_farm_burning),
    ("IV", 116, "1006_column_in_the_veld", b10_column_veld),
    ("IV", 120, "1007_harry_smith_chiefs", b10_harry_smith),
    ("IV", 123, "1008_ambush_valley_christmas", _h("b10_ambush_valley")),
    ("IV", 126, "1009_laager_of_wagons", b10_laager),
    ("IV", 131, "1010_table_bay_new_era", _h("b10_table_bay_new_era")),
    ("IV", 134, "1011_inn_and_the_ram", b10_inn_ram),
    ("IV", 135, "1012_dutch_inn_room", _h("b10_dutch_room")),
    ("IV", 136, "1013_road_in_the_rain", b10_road_rain),
    ("IV", 138, "1014_fox_and_hounds_arrival", b10_fox_and_hounds),
    ("IV", 141, "1015_supper_room", b10_supper_room),
    ("IV", 143, "1016_morning_road_protea", b10_morning_protea),
    ("IV", 144, "1017_autumn_vineyards", _h("b10_autumn_vineyards")),
    ("IV", 145, "1018_ox_wagons_and_malay_cart", b10_ox_wagons),
    ("IV", 146, "1019_black_men_home_from_war", b10_men_home_from_war),
    ("IV", 147, "1020_carts_and_vanishing_birds", b10_birds_vanish),
]

PART_ART_10 = {}

FIGURES_10 = [
    {"part": "IV", "after": 107, "art": "1001_legislative_council", "caption": "The Legislative Council of the Cape", "caption_ru": "Законодательный совет колонии"},
    {"part": "IV", "after": 122, "art": "1007_harry_smith_chiefs", "caption": "Sir Harry Smith and the Kaffir chiefs", "caption_ru": "Герри Смит и кафрские вожди"},
    {"part": "IV", "after": 137, "art": "1013_road_in_the_rain", "caption": "Zelyony sings a funeral march in the rain", "caption_ru": "Зеленый поет похоронный марш под дождем"},
    {"part": "IV", "after": 145, "art": "1018_ox_wagons_and_malay_cart", "caption": "Ox-wagons and a cart full of Malays on the road", "caption_ru": "Фуры с волами и набитая малайцами фура на дороге"},
]
