#!/usr/bin/env python3
"""Illustrations for Radishchev's «Путешествие из Петербурга в Москву»: art/<name>.svg 1600x900 and covers 3000x3000 (EN, RU).
Run in this folder, then render.py. Restraint: punishments, the auction and the wreck are shown without wounds or blood."""
import math, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ------------------------------------------------------------------ settings
def day(sky=("#93b6d0", "#ece4cc")): return vgrad(0, 0, W, H, *sky)
def dusk(): return vgrad(0, 0, W, H, "#4a4a72", "#c88a6a", "#e8c090")
def night(): return vgrad(0, 0, W, H, "#0e1226", "#2c3050")
def stars(seed=3, n=70, h=380):
    r = R(seed); return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1, 2.6), "#f1e6cc", op(f"{r.uniform(.4,.9):.2f}")) for _ in range(n))
def moon(x, y): return glow(x, y, 240, "#dfe6ff", .45) + circ(x, y, 46, "#eef0e4")
def clouds(seed, n=7, col="#f4f0e6", o=.7, h=260):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(50, h)
        b += "".join(ell(x + d * 60, y + abs(d) * 10, 90 - abs(d) * 20, 34 - abs(d) * 6, col, op(o)) for d in (-1, 0, 1))
    return b
def land(y=600, col="#6a7a48", far="#8a9a78", seed=4): return hill(y - 80, far, seed, 40) + hill(y, col, seed + 1, 22) + tufts(seed, y + 60, H, 70, "#4a5a30")
def road(y=600):
    return path(f"M760 {y} L860 {y} L1500 900 L120 900 Z", "#9a7c58") + path(f"M790 {y} L480 900 M830 {y} L1100 900", "none", "#6a503a", 8, op(.6))
def forest(y, seed=8, n=22, h=(140, 260)):
    r = R(seed); return "".join(tree(i * W / n + r.uniform(-30, 30), y + r.uniform(-12, 12), r.uniform(*h), seed=seed + i) for i in range(n + 1))
def river(y, h, cols=("#8fb0c4", "#3f5f7c"), seed=2, glint="#f4f0e0", n=80):
    r = R(seed); b = vgrad(0, y, W, h, *cols)
    for _ in range(n):
        yy = r.uniform(y + 8, y + h - 6); k = (yy - y) / h
        b += rect(r.uniform(-40, W), yy, r.uniform(30, 90) * (.5 + k), 3 + 2 * k, glint, 2, op(f"{r.uniform(.12,.4):.2f}"))
    return b
def waves(y, col, seed, amp=40):
    r = R(seed); d = f"M-100 900 L-100 {y}"
    for i in range(-100, 1700, 200):
        d += f" Q{i+100} {y - r.uniform(amp*.5, amp*1.6):.0f} {i+200} {y}"
    return path(d + " L1700 900 Z", col)
def room(col="#6a5a46", stripe="#5e4e3c", fy=650, floor="#3a2418"): return rect(0, 0, W, H, "#2a2024") + wall(col, stripe, floor, fy)
def izba(fy=650):
    b = rect(0, 0, W, fy, "#5a3e28") + "".join(rect(0, y, W, 5, "#3a2618") for y in range(40, fy, 62))
    return b + vgrad(0, fy, W, H - fy, "#4a3424", "#1a100c") + "".join(line(800 + (x - 800) * .55, fy, x, H, "#000", 3, op(.3)) for x in range(-600, 2300, 140))
def bench(x, y, w, col="#7a5636"): return rect(x, y - 100, w, 20, col, 5) + rect(x + 20, y - 84, 18, 84, col) + rect(x + w - 38, y - 84, 18, 84, col)
def stove(x, y): return rect(x, y - 420, 260, 420, "#d8ccb4", 14) + rect(x - 14, y - 440, 288, 30, "#c8bca4", 6) + path(f"M{x+70} {y-90} v-90 a60 60 0 0 1 120 0 v90 Z", "#2a1810") + glow(x + 130, y - 120, 150, "#ff9a3a", .9)
def bookcase(x, y):
    r = R(int(x)); b = rect(x, y - 440, 300, 440, "#3a2416", 8)
    for row in range(4):
        cx = x + 16
        while cx < x + 270:
            w = r.uniform(16, 30); h = r.uniform(64, 88)
            b += rect(cx, y - 440 + 100 + row * 105 - h, w - 3, h, r.choice(["#7a2e2a", "#2e4a6a", "#3f6a4a", "#8a6a30", "#5a3a5a"])); cx += w
        b += rect(x + 8, y - 440 + 100 + row * 105, 284, 10, "#5a3a24")
    return b
def izbahouse(x, y, s=1.0, lit=False):
    b = rect(-130, -130, 260, 130, "#6a4a30") + "".join(rect(-130, yy, 260, 4, "#4a3020") for yy in range(-112, 0, 24))
    b += path("M-160 -122 L0 -230 L160 -122 Z", "#4a3a2c") + "".join(rect(dx, -92, 36, 42, "#ffc873" if lit else "#2a2430") for dx in (-90, -18, 54))
    return g(b, x, y, s)
def church(x, y, s=1.0, col="#e8e2d4", dome="#3f6a4a"):
    b = rect(-90, -200, 180, 200, col) + rect(-46, -300, 92, 100, col) + path("M-52 -300 C-80 -350 -20 -370 0 -420 C20 -370 80 -350 52 -300 Z", dome) + line(0, -420, 0, -466, GOLD, 7) + line(-18, -450, 18, -450, GOLD, 7)
    b += rect(-16, -90, 32, 90, "#4a3024") + rect(-62, -160, 22, 40, "#4a4450") + rect(40, -160, 22, 40, "#4a4450")
    return g(b, x, y, s)
def spire(x, y, s=1.0): return g(rect(-40, -200, 80, 200, "#3a3448") + rect(-24, -270, 48, 70, "#3a3448") + path("M-20 -270 L0 -460 L20 -270 Z", GOLD) + circ(0, -466, 8, GOLD), x, y, s)
def skyline(y, col="#3a3448", seed=5):
    r = R(seed); b = ""; x = -20
    while x < W:
        w, h = r.uniform(90, 190), r.uniform(50, 120)
        b += rect(x, y - h, w, h, col) + path(f"M{x} {y-h} L{x+w/2:.0f} {y-h-28:.0f} L{x+w:.0f} {y-h} Z", col); x += w
    return b
def onion(x, y, s=1.0, col="#3a3448"): return g(rect(-22, -180, 44, 180, col) + path("M-30 -180 C-62 -230 -14 -240 0 -296 C14 -240 62 -230 30 -180 Z", col) + line(0, -296, 0, -326, GOLD, 5), x, y, s)
def post(x, y): return "".join(rect(x - 9, y - 170 + i * 34, 18, 34, "#efe9dc" if i % 2 == 0 else INK) for i in range(5)) + circ(x, y - 178, 16, INK)
def paper(x, y, s=1.0, ang=0): return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">' + rect(-34, -46, 68, 92, "#f4efe2", 2) + "".join(line(-22, -30 + i * 13, 22, -30 + i * 13, "#6a5a52", 3) for i in range(6)) + "</g>"
def book_(x, y, s=1.0): return g(path("M-60 -10 Q-30 -28 0 -8 Q30 -28 60 -10 L60 10 Q30 -6 0 12 Q-30 -6 -60 10 Z", "#f4efe2") + path("M-64 12 Q-30 -4 0 16 Q30 -4 64 12", "none", "#7a2e2a", 7), x, y, s)

def bed(x, y, blanket="#8a3c34"):
    return (rect(x, y - 260, 36, 260, "#4a2e1e", 8) + rect(x + 30, y - 110, 620, 34, "#6a4a30") + rect(x + 626, y - 190, 36, 190, "#4a2e1e", 8) +
            ell(x + 140, y - 140, 110, 40, "#ece6d8") + path(f"M{x+200} {y-160} C{x+330} {y-200} {x+500} {y-160} {x+630} {y-140} L{x+646} {y-80} L{x+180} {y-80} Z", blanket))

# ------------------------------------------------------------------ people
def _sh(sit, tall=1.0): return (-100 if sit else -140 * tall) - 122 * tall
def tricorn(cx, cy, col="#17121a"):
    return path(f"M{cx-46} {cy-16} Q{cx-26} {cy-30} {cx-22} {cy-44} Q{cx+2} {cy-62} {cx+24} {cy-42} Q{cx+28} {cy-30} {cx+52} {cy-22} Q{cx+4} {cy-10} {cx-46} {cy-16} Z", col) + path(f"M{cx-40} {cy-18} Q{cx+4} {cy-13} {cx+46} {cy-22}", "none", GOLD, 3)
def gent(x, y, s=1.0, flip=1, coat="#2e4468", sit=False, hat=False, wig="#d8d4cc", arm=None, arm2=None, seat=None, tilt=0, **k):
    """an 18th-century gentleman: tied powdered hair, long coat, optional tricorn"""
    b = man(x, y, s, flip, coat=coat, trousers="#2a2430", hair=wig, style="short", sit=sit, arm=arm, arm2=arm2, seat=seat, tilt=tilt, **k)
    sh = _sh(sit, k.get("tall", 1.0)); hx, hy = 6, sh - 40
    c = circ(hx - 26, hy + 8, 9, wig) + path(f"M{hx-30} {hy+14} q-12 16 -6 34", "none", wig, 9) + path(f"M{hx-36} {hy+14} l14 4", "none", INK, 7)
    c += "".join(circ(10, sh + 34 + i * 22, 4, GOLD) for i in range(3))
    if hat: c += tricorn(hx, hy)
    if tilt: c = f'<g transform="rotate({tilt} {hx} {hy+20})">{c}</g>'
    return b + g(c, x, y, s, flip)
def trav(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e4468"); k.setdefault("wig", "#8a6a48")
    return gent(x, y, s, flip, **k)
def peasant(x, y, s=1.0, flip=1, coat="#8a6a44", beard="#6a4424", sit=False, arm=None, arm2=None, seat=None, hat=False, **k):
    b = man(x, y, s, flip, coat=coat, shirt=coat, trousers="#4a4650", hair=beard, style="long", beard=(beard, 56), moust=beard, sit=sit, arm=arm, arm2=arm2, seat=seat, **k)
    sh = _sh(sit, k.get("tall", 1.0)); hip = -100 if sit else -140
    c = path(f"M-38 {hip-8} L38 {hip-8}", "none", "#9a3a2a", 11)
    if hat: c += path(f"M-22 {sh-58} C-22 {sh-100} 30 {sh-100} 32 {sh-58} Z", "#4a3a30") + rect(-30, sh - 64, 72, 10, "#4a3a30", 4)
    return b + g(c, x, y, s, flip)
def girl(x, y, s=1.0, flip=1, dress="#a8383a", sit=False, arm=None, arm2=None, seat=None, scarf=None, **k):
    """peasant woman in a sarafan, with a headband or a kerchief"""
    b = woman(x, y, s, flip, dress=dress, hair="#7a5430", style="scarf" if scarf else "bun", sit=sit, arm=arm, arm2=arm2, seat=seat, collar="#f4f0e8", **k)
    sh = (-108 if sit else -140) - 112
    c = "" if scarf else path(f"M-20 {sh-60} Q6 {sh-84} 32 {sh-58}", "none", "#c8382c", 11) + path(f"M-18 {sh-44} C-34 {sh-10} -30 {sh+20} -38 {sh+50}", "none", "#7a5430", 13)
    c += path(f"M6 {sh+8} L6 {sh+108}", "none", GOLD, 5)
    return b + g(c, x, y, s, flip)
def kid(x, y, s=1.0, flip=1, col="#c8b898", **k): return peasant(x, y, s * .58, flip, coat=col, beard="#c89a50", **k) if False else g(man(0, 0, 1, 1, coat=col, shirt=col, trousers="#4a4650", hair="#c89a50", headk=1.3, **k), x, y, s * .58, flip)

def wheel(x, y, r): return circ(x, y, r, "none", 'stroke="#2a1a12" stroke-width="12"') + "".join(line(x, y, x + r * math.cos(a), y + r * math.sin(a), "#4a2e1e", 6) for a in (i * math.pi / 4 for i in range(8))) + circ(x, y, 12, "#2a1a12")
def kibitka(x, y, s=1.0, flip=1, rider=""):
    """the covered post-cart, facing right; (x, y) = ground under its middle"""
    b = path("M-170 -150 C-170 -270 -40 -290 10 -270 L10 -150 Z", "#4a3a30") + path("M-150 -150 C-150 -250 -50 -265 -8 -250 L-8 -150 Z", "#1e1614")
    b += rider + path("M-180 -150 L150 -150 L120 -76 L-160 -76 Z", "#7a4e2e") + line(-170, -114, 134, -114, "#4a2e1c", 7) + line(140, -104, 300, -120, "#3a2416", 9)
    b += wheel(-110, -58, 58) + wheel(86, -58, 58)
    return g(b, x, y, s, flip)
def troika(x, y, s=1.0, flip=1, rider="", driver=True):
    b = horse(410, -8, .82, 1, "#3a2a24") + horse(440, 14, .9, 1, "#8a4a28") + path("M430 -250 C420 -360 540 -350 530 -260", "none", "#7a2e22", 14) + circ(476, -318, 13, GOLD)
    b += kibitka(0, 0, 1, 1, rider) + (peasant(120, -40, .72, 1, coat="#5a4a6a", sit=True, hat=True, arm=[(50, 50), (120, 70)]) if driver else "") + path("M180 -190 Q300 -150 520 -220", "none", "#2a1a12", 4)
    return g(b, x, y, s, flip)
def sitter(x, y, s, fn, flip=1, seatcol="#5a3a24", **k): return fn(x, y, s, flip, sit=True, seat=seatcol, **k)

# ------------------------------------------------------------------ pictures
def dedication():
    b = room("#3a3448", "#342e40", 660) + window(150, 110, 300, 360, sky=("#1a2040", "#4a4a6a"), rain=False, garden=False, curtain="#6e2a34")
    b += table(960, 620, 620, 190, "#5a3040") + candle(1150, 600, 2.0) + paper(930, 600, 1.2, -6) + paper(830, 606, 1.0, 12) + path("M990 598 C1020 540 1060 500 1100 470 C1080 520 1040 570 1000 604 Z", "#eeeae0") + rect(1210, 570, 44, 40, "#17121a", 8)
    b += sitter(640, 860, 1.7, trav, arm=[(44, 50), (110, 40)], arm2=[(30, 60), (96, 62)], tilt=10)
    return b
def departure():
    b = night() + stars() + moon(1330, 160) + skyline(560) + spire(330, 500, 1.0) + rect(0, 560, W, 340, "#2a2a3c") + road(560)
    b += troika(520, 830, 1.15, 1, rider=trav(-60, -60, .8, 1, sit=True, arm=[(20, 60), (60, 60)]))
    return b
def sofia():
    b = room("#6a5a46", "#5e4e3c", 650) + window(1180, 120, 260, 260, sky=("#141a34", "#3a3a5a"), rain=False, garden=False, curtain=None)
    b += bed(130, 830, "#5a6a4a") + circ(330, 640, 42, SKIN) + path("M295 628 C300 580 370 582 372 630 C350 612 316 612 295 628 Z", "#efe9dc") + path("M320 640 q10 6 20 0 M345 640 q8 5 16 0", "none", INK, 4) + ell(345, 668, 12, 8, "#5a2420")
    b += rect(820, 420, 150, 18, "#4a2e1e") + candle(895, 420, 1.4) + trav(1000, 850, 1.75, -1, hat=True, arm=[(44, 44), (116, 24)])
    return b
def tosna():
    b = day() + clouds(3) + land(600) + road(600) + forest(590, 8, 12, (110, 190))
    b += izbahouse(1280, 620, .9) + table(760, 690, 420, 170, "#c8b890") + paper(690, 670, 1.1, -12) + paper(770, 668, 1.0, 8) + rect(800, 610, 120, 76, "#8a6a44", 8) + paper(852, 600, .9, -4)
    b += sitter(470, 880, 1.6, trav, arm=[(40, 56), (100, 50)]) + gent(1080, 870, 1.65, -1, coat="#5a4a3a", wig="#b8b4ac", arm=[(34, 34), (92, 6)], arm2=[(30, 60), (80, 60)], wide=.9)
    return b
def ploughman():
    b = day(("#9ac0dc", "#f4e4b0")) + circ(1350, 150, 70, "#fff2b0") + glow(1350, 150, 380, "#ffd870", .7) + clouds(9, 4) + land(560, "#7a5a36", "#8a9a60")
    b += "".join(line(-40, 620 + i * 34, W, 600 + i * 40, "#5a3e26", 9) for i in range(8))
    b += horse(830, 790, 1.35, 1, "#8a5a30") + path("M700 640 L560 720 M560 720 L520 650 M560 720 L600 790", "none", "#3a2416", 14) + path("M640 680 L750 620", "none", "#3a2416", 8)
    b += peasant(470, 800, 1.55, 1, coat="#d8d0bc", arm=[(40, 60), (68, 36)], arm2=[(30, 60), (60, 52)])
    b += trav(1260, 840, 1.6, -1, hat=True, arm=[(30, 50), (80, 34)]) + kibitka(1470, 600, .45, -1)
    return b
def boat():
    b = vgrad(0, 0, W, H, "#141828", "#3a4256", "#6a6a74") + clouds(11, 16, "#262a3c", .85, 330) + waves(560, "#2c4456", 2, 60)
    b += path("M1050 40 L990 190 L1040 196 L970 330", "none", "#eef0ff", 7) + spire(1420, 520, .5)
    hull = path("M-300 -120 L320 -130 L240 0 L-240 0 Z", "#6a4a30") + line(-285, -84, 300, -92, "#3a2618", 9) + line(0, -130, -30, -430, "#3a2618", 16) + path("M-28 -420 C60 -380 120 -300 200 -150 L-8 -160 Z", "#cfc8b8")
    hull += gent(-200, -40, .8, 1, coat="#5a3a4a", arm=[(20, 20), (40, -50)]) + peasant(-80, -36, .82, 1, coat="#4a5a6a", arm=[(40, 30), (90, 30)]) + gent(120, -40, .8, -1, coat="#2e4a3a", arm=[(30, 10), (50, -60)])
    b += f'<g transform="translate(720 690) rotate(-12)">{hull}</g>'
    for x, y, s in ((300, 700, 1.0), (980, 760, 1.4), (1280, 690, .8), (520, 780, .9)):
        b += path(f"M{x-90*s} {y} Q{x} {y-90*s} {x+90*s} {y} Z", "#1e2028")
    b += waves(740, "#1e3444", 5, 70) + rain(4, 220, .45)
    return b
def dream_throne():
    b = rect(0, 0, W, H, "#3a1c28") + "".join(rect(x, 0, 60, 640, "#c8a860", 0) + rect(x + 14, 0, 10, 640, "#e8d090") for x in (90, 330, 1210, 1450))
    b += path("M430 0 Q800 260 1170 0 L1170 40 Q800 360 430 40 Z", "#7a2430") + vgrad(0, 640, W, 260, "#5a3028", "#1a0c10") + glow(800, 300, 520, "#ffd870", .55)
    for i, w in enumerate((640, 500, 370)): b += rect(800 - w / 2, 800 - i * 56, w, 56, ["#8a6a30", "#a88a40", "#c8a850"][i], 6)
    b += rect(690, 250, 220, 430, "#c79a4a", 30) + rect(712, 276, 176, 380, "#7a2430", 20)
    b += sitter(770, 696, 1.5, gent, coat="#6a2a6a", seatcol="#8a6a30", arm=[(50, 40), (90, 6)])
    b += path("M785 318 L785 280 L808 304 L828 266 L848 304 L872 280 L872 318 Z", "#ffd860")
    b += gent(250, 860, 1.6, 1, coat="#2e5a4a", tilt=26, arm=[(36, 60), (74, 80)]) + gent(470, 880, 1.55, 1, coat="#2e3a6a", tilt=30, arm=[(36, 60), (74, 80)])
    b += gent(1370, 860, 1.6, -1, coat="#8a5a2a", tilt=28, arm=[(36, 60), (74, 80)])
    b += girl(1150, 850, 1.65, -1, dress="#e8e4dc", scarf=True, arm=[(40, 30), (100, -10)])
    return b
def truth():
    b = rect(0, 0, W, H, "#1c1420") + glow(560, 340, 620, "#fff0c8", .85) + vgrad(0, 700, W, 200, "#3a2028", "#100a10")
    b += rect(980, 250, 220, 430, "#8a6a30", 30) + rect(1002, 276, 176, 380, "#4a1a24", 20)
    b += sitter(1060, 790, 1.55, gent, flip=-1, coat="#6a2a6a", seatcol="#6a5028", arm=[(10, -10), (30, -80)], tilt=14)
    b += path("M1052 420 L1046 380 L1070 404 L1092 366 L1112 404 L1136 382 L1132 424 Z", "#c8a840")
    b += woman(560, 830, 2.0, 1, dress="#f4f0e4", hair="#e8c870", style="scarf", arm=[(46, 20), (112, -14)], collar=GOLD)
    b += path("M780 380 Q840 340 880 392 Q830 420 780 380 Z", "#2a1c24", e=op(.85))
    return b
def student():
    b = day(("#a8b8c8", "#e8dcc0")) + skyline(520, "#8a8290", 9) + rect(0, 520, W, 380, "#8a7a64") + road(520) + izbahouse(230, 640, 1.1)
    b += kibitka(1200, 760, 1.1, -1) + gent(690, 860, 1.75, 1, coat="#4a4650", wig="#3a2a20", arm=[(30, 56), (70, 40)], wide=.86)
    b += paper(850, 640, 1.0, 14) + book_(745, 650, 1.0) + trav(1010, 860, 1.75, -1, hat=True, arm=[(30, 50), (86, 36)])
    return b
def novgorod():
    b = dusk() + clouds(6, 6, "#e8b890", .6) + river(600, 300, ("#c8907a", "#3a3450"), 7) + hill(590, "#4a4238", 3, 16, h=640)
    b += church(520, 600, 1.0) + onion(690, 600, .9, "#e8e2d4") + onion(360, 600, .75, "#e8e2d4")
    b += "".join(rect(x, 540, 46, 60, "#a8584a") + rect(x, 524, 14, 18, "#a8584a") + rect(x + 30, 524, 14, 18, "#a8584a") for x in range(760, 1180, 46))
    b += path("M1210 320 h150 v30 h-150 Z", "#3a2416") + line(1220, 340, 1220, 600, "#3a2416", 18) + line(1350, 340, 1350, 600, "#3a2416", 18) + path("M1245 440 C1250 360 1320 360 1325 440 L1345 470 L1225 470 Z", "#8a6a30") + circ(1285, 478, 12, "#5a4420")
    b += trav(190, 880, 1.45, 1, hat=True, arm=[(30, 60), (60, 70)])
    return b
def bronnitsy():
    b = vgrad(0, 0, W, H, "#2c3458", "#a86a5a", "#f0c080") + glow(800, 520, 600, "#ffd890", .7) + clouds(12, 8, "#8a5a6a", .7) + hill(700, "#3a3428", 6, 30) + river(780, 120, ("#c88a68", "#3a3450"), 3)
    b += path("M260 900 C460 560 620 480 800 480 C990 480 1150 580 1340 900 Z", "#4a4430") + church(800, 500, .55, "#d8cdb8") + tufts(3, 640, 880, 60, "#2a2c1c")
    b += trav(610, 640, .95, 1, arm=[(30, 20), (70, -20)], arm2=[(20, 40), (60, 20)])
    return b
def zaitsovo_court():
    b = room("#5a5a4a", "#505040", 640) + frame(690, 90, 220, 260) + table(800, 610, 700, 180, "#6a2a2a") + paper(700, 590, 1.0, -8) + paper(840, 592, 1.0, 10) + book_(960, 590, 1.1) + candle(1100, 590, 1.2)
    b += sitter(330, 860, 1.6, gent, coat="#4a5a3a", arm=[(50, 40), (110, 30)]) + sitter(1270, 860, 1.6, gent, flip=-1, coat="#6a4a2a", wig="#b8b4ac", arm=[(50, 40), (110, 30)])
    b += gent(800, 336, .68, 1, coat="#7a3a3a", wide=1.3, arm=[(30, 40), (50, 20)])
    return b
def letter_wedding():
    b = room("#7a5a5a", "#6e4e50", 660) + window(120, 100, 260, 320, rain=False) + frame(1180, 120, 240, 290, "#5a4050")
    b += sitter(640, 850, 1.7, woman, dress="#8a5a8a", hair="#e8e4dc", arm=[(40, 46), (80, 40)])
    b += gent(880, 850, 1.55, -1, coat="#3a6a7a", wig="#e8e4dc", arm=[(36, 40), (92, 44)])
    b += table(1220, 650, 300, 170) + cup(1180, 648, 1.3) + samovar(1270, 640, 1.0)
    return b
def kresttsy():
    b = day(("#9ab4cc", "#f0d8b0")) + clouds(14) + land(590, "#7a7a44") + road(590) + house(330, 660, 1.3) + forest(585, 15, 8, (130, 200))
    b += horse(1240, 840, 1.3, 1, "#3a2a24") + horse(1400, 800, 1.1, 1, "#8a5a30")
    b += gent(600, 860, 1.75, 1, coat="#5a3a3a", wig="#cfc9c0", arm=[(40, 36), (96, 30)], arm2=[(30, 30), (110, 46)])
    b += gent(850, 860, 1.75, -1, coat="#2e5a4a", wig="#5a3a24", tilt=14, arm=[(40, 40), (96, 30)])
    b += gent(1030, 870, 1.65, -1, coat="#3a4a7a", wig="#4a2c1c", hat=True)
    return b
def counsel():
    b = room("#4a4650", "#403c48", 650) + bookcase(1150, 760) + window(180, 100, 280, 320, sky=("#1a2040", "#5a4a6a"), rain=False, garden=False) + table(760, 640, 300, 150) + candle(760, 620, 2.0)
    b += sitter(510, 860, 1.7, gent, coat="#5a3a3a", wig="#cfc9c0", arm=[(46, 40), (100, 0)])
    b += sitter(990, 860, 1.7, gent, flip=-1, coat="#2e5a4a", wig="#5a3a24", arm=[(30, 60), (80, 66)], tilt=8) + sitter(1180, 880, 1.6, gent, flip=-1, coat="#3a4a7a", wig="#4a2c1c", arm=[(30, 60), (80, 66)])
    return b
def yazhelbitsy():
    b = vgrad(0, 0, W, H, "#8a8a9a", "#c8c0b8") + clouds(17, 8, "#9a96a0", .7) + land(600, "#6a6a48", "#8a8a80") + church(1200, 620, .9) + forest(590, 21, 7, (120, 190))
    b += "".join(line(x, y, x, y - 90, "#5a4030", 12) + line(x - 30, y - 62, x + 30, y - 62, "#5a4030", 10) for x, y in ((180, 700), (330, 660), (1450, 720), (1040, 690)))
    b += path("M620 800 Q760 750 900 800 Z", "#4a3424") + line(760, 776, 760, 620, "#5a4030", 16) + line(712, 666, 808, 666, "#5a4030", 13)
    b += gent(540, 860, 1.7, 1, coat="#2a2430", wig="#cfc9c0", tilt=24, arm=[(20, 60), (40, 110)]) + trav(1010, 870, 1.5, -1, arm=[(20, 60), (30, 108)], tilt=8)
    return b
def valdai():
    b = day(("#a8c4d8", "#f4e0c0")) + clouds(19) + hill(470, "#7a9a80", 2, 50) + river(520, 160, ("#a8c8d8", "#5a7a94"), 4) + onion(820, 530, .7, "#e8e2d4") + hill(660, "#6a7a48", 9, 18)
    b += izbahouse(240, 700, 1.4, True) + table(800, 710, 340, 150, "#f4efe2") + "".join(circ(740 + i * 34, 692, 17, "none", 'stroke="#c8903c" stroke-width="11"') for i in range(4))
    b += girl(640, 870, 1.65, 1, arm=[(40, 40), (80, 30)]) + girl(1000, 870, 1.65, -1, dress="#3a5a8a", arm=[(30, 50), (90, 40)]) + trav(1320, 860, 1.6, -1, hat=True, arm=[(30, 56), (60, 80)]) + kibitka(1490, 640, .5, -1)
    return b
def washing():
    b = day(("#8ab4d4", "#f4e8c4")) + clouds(23) + land(520, "#7a9a50") + forest(510, 31, 14, (110, 180)) + river(640, 260, ("#9ac4d8", "#3f6888"), 8)
    b += path("M0 660 Q500 620 900 700 L900 720 L0 720 Z", "#8a7a50") + rect(830, 690, 330, 22, "#7a5636") + line(860, 712, 860, 780, "#5a3a24", 12) + line(1120, 712, 1120, 780, "#5a3a24", 12)
    b += girl(260, 720, 1.25, 1, dress="#3a5a8a", scarf=True, arm=[(40, 40), (70, 20)]) + girl(440, 710, 1.2, -1, dress="#5a7a4a", arm=[(30, 30), (60, -10)])
    b += girl(940, 696, 1.55, 1, dress="#a8383a", arm=[(40, 44), (92, 70)]) + ell(1100, 694, 56, 14, "#f4f0e8") + trav(1340, 760, 1.45, -1, hat=True, arm=[(30, 50), (76, 30)])
    return b
def anyuta_house():
    b = izba() + window(1220, 140, 220, 220, sky=("#9ac0dc", "#e8e0c0"), rain=False, curtain=None) + stove(90, 700) + table(830, 640, 420, 160) + samovar(830, 624, 1.0) + cup(720, 624) + rect(930, 596, 90, 40, "#8a5a30", 16)
    b += sitter(560, 870, 1.65, girl, scarf=True, dress="#5a4a6a", arm=[(40, 44), (90, 40)])
    b += sitter(1100, 870, 1.65, trav, flip=-1, arm=[(46, 44), (100, 30)]) + girl(1340, 870, 1.65, -1, arm=[(20, 56), (40, 96)])
    return b
def project():
    b = room("#3a3a48", "#343442", 660) + bookcase(110, 770) + window(1200, 100, 260, 340, sky=("#141a34", "#3a3a5a"), rain=False, garden=False) + table(830, 620, 520, 190, "#2e4a3a") + candle(1000, 600, 1.9) + paper(820, 596, 1.3, -5) + paper(720, 604, 1.1, 14) + paper(910, 612, .9, -18)
    b += sitter(600, 860, 1.75, trav, arm=[(46, 46), (108, 30)], tilt=12)
    return b
def locks():
    b = day() + clouds(27) + land(520) + forest(510, 40, 12, (110, 170)) + rect(0, 620, W, 280, "#7a6a54") + river(640, 190, ("#8fb0c4", "#3f5f7c"), 12)
    b += "".join(rect(x, 560, 60, 290, "#8a8078") for x in (700, 1040)) + rect(760, 620, 140, 210, "#5a3a24") + rect(900, 620, 140, 210, "#4a2e1c") + line(760, 640, 1040, 640, "#2a1a12", 14)
    for x, s in ((300, 1.0), (1330, .85)):
        b += g(path("M-220 -60 L230 -60 L190 0 L-190 0 Z", "#6a4a30") + line(0, -60, 0, -300, "#3a2618", 12) + path("M6 -290 L130 -110 L6 -110 Z", "#e8e0d0") + "".join(ell(-150 + i * 46, -66, 26, 28, "#c8b890") for i in range(6)), x, 790, s)
    b += trav(870, 620, .9, 1, hat=True, arm=[(30, 40), (70, 30)])
    return b
def court_ranks():
    b = room("#5a3a4a", "#503442", 650, "#3a1c1c") + window(640, 80, 320, 420, rain=False, garden=False, curtain="#a88a40") + rug(800, 800, 560)
    b += "".join(gent(x, 850, 1.55, f, coat=c, wide=1.05, tilt=t, chain=True, arm=[(30, 50), (80, 40)]) for x, f, c, t in ((260, 1, "#8a2a3a", 0), (480, 1, "#2e5a4a", 20), (1120, -1, "#2e3a6a", 22), (1350, -1, "#7a5a20", 0)))
    b += paper(800, 700, 1.4, -10)
    return b
def press():
    b = room("#6a5640", "#5e4a36", 650) + window(1220, 110, 240, 260, rain=False, curtain=None)
    b += rect(520, 300, 40, 560, "#4a2e1c") + rect(900, 300, 40, 560, "#4a2e1c") + rect(500, 280, 460, 50, "#5a3a24", 8) + rect(716, 320, 28, 260, "#8a8a90") + path("M730 420 L1010 500", "none", "#3a2416", 16) + rect(590, 580, 280, 44, "#6a6a70", 6) + rect(560, 640, 340, 40, "#5a3a24") + paper(730, 618, .8, 90)
    b += man(330, 860, 1.65, 1, coat="#d8d0bc", trousers="#3a342c", hair="#3a2414", apron=True, arm=[(46, 44), (112, 40)])
    b += gent(1100, 860, 1.65, -1, coat="#4a3a5a", arm=[(30, 40), (96, 20)])
    b += "".join(paper(x, 190, .9, a) for x, a in ((130, -4), (230, 3), (330, -6))) + line(80, 140, 390, 140, "#2a1a12", 4)
    return b
def censor_fire():
    b = vgrad(0, 0, W, H, "#171224", "#3a2230") + skyline(620, "#241c2c", 30) + rect(0, 620, W, 280, "#2c2028") + glow(800, 640, 560, "#ff8a30", .75)
    b += "".join(g(rect(-60, -14, 120, 28, c, 4) + rect(-52, -8, 104, 16, "#f4efe2"), x, y, 1) for x, y, c in ((720, 800, "#7a2e2a"), (850, 790, "#2e4a6a"), (790, 766, "#3f6a4a"), (690, 752, "#8a6a30")))
    b += path("M680 760 C640 640 730 620 724 520 C780 570 770 620 800 640 C820 580 870 570 860 510 C940 610 920 690 920 760 Z", "#ff7a22") + path("M740 760 C720 690 780 660 784 590 C820 640 870 680 860 760 Z", "#ffc43a")
    b += man(410, 850, 1.75, 1, coat="#1c1620", hair="#1c1620", style="scarf", arm=[(46, 30), (116, 10)]) + book_(668, 500, 1.2) + gent(1200, 850, 1.7, -1, coat="#2a2a30", arm=[(30, 56), (80, 40)])
    return b
def auction():
    b = day(("#8a94a4", "#c8c0b0")) + rect(0, 0, 420, 640, "#8a7a68") + "".join(rect(60 + i * 130, 140, 70, 130, "#4a4450") for i in range(3)) + rect(0, 640, W, 260, "#7a6a58")
    b += rect(420, 790, 640, 40, "#5a3a24") + peasant(540, 794, 1.3, 1, coat="#7a7060", beard="#cfc9c0", arm=[(8, 70), (30, 110)], tilt=16) + girl(700, 794, 1.3, 1, dress="#5a4a5a", scarf=True, tilt=18) + girl(860, 794, 1.3, -1, dress="#8a5a4a", arm=[(20, 40), (40, 60)]) + kid(980, 794, 1.4, -1)
    b += table(1240, 700, 240, 150, "#3a2a2a") + rect(1210, 660, 70, 30, "#8a5a30", 6) + line(1245, 660, 1290, 610, "#5a3a24", 10) + gent(1360, 860, 1.6, -1, coat="#2a2430", arm=[(30, 10), (60, -50)]) + gent(170, 870, 1.55, 1, coat="#5a4a2a", hat=True)
    return b
def poet():
    b = room("#4a5a5a", "#425050", 650) + window(150, 110, 260, 300, rain=False) + table(810, 630, 380, 160) + plate(750, 628) + cup(900, 628, 1.3) + paper(820, 612, 1.0, 14)
    b += sitter(520, 860, 1.7, trav, arm=[(40, 56), (96, 50)])
    b += gent(1100, 860, 1.75, -1, coat="#6a3a5a", wig="#3a2a20", arm=[(40, 10), (96, -44)], arm2=[(30, 50), (80, 40)], wide=.88) + paper(930, 420, 1.3, -14)
    return b
def liberty():
    b = vgrad(0, 0, W, H, "#141a3a", "#6a3a5a", "#f0a060") + glow(800, 640, 800, "#ffd880", .8)
    b += "".join(line(800, 640, 800 + 1100 * math.cos(math.radians(a)), 640 - 1100 * math.sin(math.radians(a)), "#ffe0a0", 16, op(.16)) for a in range(8, 180, 16))
    b += hill(700, "#2a2030", 5, 30) + woman(800, 750, 1.9, 1, dress="#efe4cc", hair="#c89a50", style="bun", arm=[(36, -10), (52, -84)], collar=GOLD)
    b += glow(910, 334, 130, "#fff0b0", .9) + path("M902 344 C880 306 912 300 910 266 C940 296 946 326 922 348 Z", "#ffc43a")
    for x, s in ((330, 1.0), (1280, .9), (520, .7), (1080, .65)):
        b += g(path("M-80 -40 q20 30 40 4 M40 -36 q20 34 46 -2", "none", "#8a8a90", 9) + "".join(ell(-20 + i * 18, -6 + (i % 2) * 8, 13, 9, "none", 'stroke="#8a8a90" stroke-width="6"') for i in range(3)), x, 830, s)
    return b
def recruits():
    b = vgrad(0, 0, W, H, "#8a90a0", "#d0c4ac") + clouds(33, 6, "#a8a4a8", .6) + land(580, "#7a6a44", "#8a8a70") + road(580) + izbahouse(200, 620, 1.0) + izbahouse(1420, 610, .8)
    b += peasant(560, 850, 1.7, 1, coat="#8a7a5a", beard="#a87c40", arm=[(30, 56), (60, 90)]) + girl(360, 860, 1.6, 1, dress="#5a4a5a", scarf=True, tilt=20, arm=[(40, 40), (90, 20)])
    b += girl(740, 860, 1.55, -1, arm=[(40, 40), (86, 30)]) + trav(1010, 860, 1.55, -1, hat=True, arm=[(30, 40), (90, 20)]) + gent(1220, 850, 1.6, -1, coat="#2e5a3a", hat=True, arm=[(30, 50), (70, 40)])
    b += kibitka(1420, 830, .8, -1)
    return b
def zavidovo():
    b = day() + clouds(35) + land(590) + road(590) + house(1220, 640, 1.2) + forest(580, 44, 9, (120, 180))
    b += troika(360, 830, 1.0, 1, driver=False) + gent(1020, 860, 1.75, -1, coat="#2e6a4a", hat=True, chain=True, wide=1.2, arm=[(40, 0), (100, -30)])
    b += peasant(1250, 860, 1.6, -1, coat="#6a5a44", tilt=22, arm=[(30, 60), (60, 90)]) + trav(1450, 870, 1.45, -1, tilt=4)
    return b
def blind_singer():
    b = day(("#9ab8d0", "#f4dcb0")) + clouds(37) + land(580, "#7a8a48") + izbahouse(230, 640, 1.2) + izbahouse(1390, 630, 1.0) + church(1100, 590, .6)
    b += bench(640, 860, 260) + peasant(740, 864, 1.7, 1, coat="#6a6070", beard="#e4e0d8", sit=True, arm=[(40, 40), (90, 30)]) + path("M802 594 l16 0", "none", INK, 7) + line(860, 660, 880, 880, "#5a3a24", 12)
    b += girl(440, 870, 1.55, 1, scarf=True, dress="#8a5a4a") + girl(320, 860, 1.45, 1, dress="#3a6a5a") + kid(560, 875, 1.6, 1) + trav(1060, 870, 1.65, -1, hat=True, arm=[(30, 40), (80, 20)])
    return b
def peshki():
    b = izba() + stove(1240, 700) + window(160, 150, 200, 190, sky=("#8a94a4", "#c8c0b0"), rain=False, curtain=None) + table(760, 640, 460, 160, "#8a6a44") + rect(670, 590, 110, 44, "#3a2a1c", 20) + cup(850, 628, 1.2) + circ(940, 620, 16, "#f4f4f4") + circ(966, 624, 14, "#f4f4f4")
    b += sitter(500, 870, 1.65, trav, arm=[(40, 46), (100, 44)]) + girl(1050, 870, 1.7, -1, dress="#6a5a4a", scarf=True, arm=[(36, 40), (84, 36)]) + kid(1200, 870, 1.5, -1, col="#9a8a70")
    return b
def milestone():
    b = vgrad(0, 0, W, H, "#4a5a84", "#d8a070", "#f0d8a0") + glow(900, 560, 520, "#ffe0a0", .7) + hill(560, "#4a4a58", 8, 26)
    b += onion(720, 560, .7) + onion(820, 560, 1.0) + onion(930, 560, .8) + spire(1060, 560, .55) + skyline(600, "#3a3448", 41) + rect(0, 600, W, 300, "#4a4a38") + road(600) + post(1270, 760)
    b += troika(330, 850, .95, 1, rider=trav(-60, -60, .8, 1, sit=True, arm=[(30, 40), (80, 0)]))
    return b
def lomonosov_grave():
    b = vgrad(0, 0, W, H, "#3a4a70", "#b88a80", "#f0d0a0") + skyline(560, "#4a4458", 47) + spire(1330, 540, .8) + rect(0, 560, W, 340, "#4a5440") + church(240, 640, 1.1) + forest(600, 52, 7, (170, 300)) + tufts(9, 700, 900, 60, "#2e3a24")
    b += rect(690, 520, 240, 300, "#d8d4cc", 8) + rect(670, 800, 280, 40, "#b8b4ac", 6) + path("M730 520 C730 440 890 440 890 520 Z", "#d8d4cc") + circ(810, 560, 34, "#b8b4ac") + "".join(line(730, 630 + i * 30, 890, 630 + i * 30, "#8a867e", 6) for i in range(5))
    b += trav(1110, 870, 1.7, -1, arm=[(30, 56), (64, 76)], tilt=14)
    return b
def young_lomonosov():
    b = night() + stars(5) + moon(280, 170) + rect(0, 620, W, 280, "#c8d4e4") + hill(640, "#dfe6f0", 4, 20) + izbahouse(1380, 660, 1.1, True)
    b += "".join(line(x, 700, x + 6, 560, "#4a3a30", 9) for x in (90, 140, 190)) + road(640)
    b += peasant(700, 860, 1.65, 1, coat="#8a6a44", beard="#6a4424", arm=[(30, 56), (66, 80)]) if False else man(700, 860, 1.7, 1, coat="#8a6a44", trousers="#4a4650", hair="#6a4424", style="long", arm=[(30, 56), (60, 60)])
    b += book_(810, 700, 1.0) + g(rect(-120, -60, 240, 60, "#6a4a30") + wheel(-70, 0, 34) + wheel(70, 0, 34), 1010, 826, 1) + horse(1190, 860, 1.0, 1)
    r = R(6); b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 4), "#ffffff", op(f"{r.uniform(.3,.8):.2f}")) for _ in range(150))
    return b
def orator():
    b = room("#4a4a68", "#424260", 660) + window(130, 90, 280, 400, rain=False, garden=False, curtain="#7a2430") + rect(620, 620, 220, 240, "#5a3a24", 8) + rect(600, 600, 260, 36, "#7a5636", 6) + book_(730, 590, 1.2)
    b += gent(540, 860, 1.85, 1, coat="#7a3a3a", wig="#e8e4dc", wide=1.2, arm=[(46, 20), (100, -50)])
    b += "".join(sitter(x, 890, 1.35, gent, flip=-1, coat=c, seatcol="#3a2416", arm=[(30, 56), (70, 66)]) for x, c in ((1050, "#2e5a4a"), (1240, "#2e3a6a"), (1430, "#6a5a2a")))
    return b

# name: (function, part, is_opener, paragraph marker, alt, caption_en, caption_ru)
def O(f, part, alt): return (f, part, True, None, alt, "", "")
def F(f, part, mark, alt, en, ru): return (f, part, False, mark, alt, en, ru)
ART = {
 "dedication": O(dedication, "✦", "A man in an old-fashioned coat writes by candlelight at a table."),
 "departure": O(departure, "I", "A covered post-cart with its horses leaves Petersburg by night."),
 "sofia": O(sofia, "II", "The traveller stands over a post commissar asleep in bed."),
 "tosna": O(tosna, "III", "A poor official shows the traveller his bundles of genealogies."),
 "ploughman": O(ploughman, "IV", "A peasant ploughs under a hot sun while the traveller speaks to him."),
 "boat": O(boat, "V", "A boat stuck among rocks in a storm on the Gulf of Finland."),
 "dream_throne": O(dream_throne, "VI", "In a dream the traveller sits on a throne among bowing courtiers; a woman in white approaches."),
 "truth": F(truth, "VI", "сняла с них толстую плену", "Truth, a woman in white, stands before the ruler on his throne.", "Truth takes the film from the sleeper’s eyes", "Истина снимает бельмо с глаз спящего"),
 "student": O(student, "VII", "The traveller talks with a young seminary student in a street."),
 "novgorod": O(novgorod, "VIII", "Old Novgorod at sunset: churches, the river Volkhov and a great bell."),
 "bronnitsy": O(bronnitsy, "IX", "The traveller on a hill with a small church at sunset."),
 "zaitsovo_court": O(zaitsovo_court, "X", "Officials quarrel across a court table."),
 "letter_wedding": F(letter_wedding, "X", "Любезный мой!", "An elderly lady and a young fop sit over tea.", "The news from Petersburg: an old woman’s marriage", "Вести из Петербурга: свадьба старухи"),
 "kresttsy": O(kresttsy, "XI", "A father takes leave of his two sons; horses wait."),
 "counsel": F(counsel, "XI", "Будьте опрятны", "By one candle a father gives advice to his two sons.", "A father’s last counsel to his sons", "Последнее наставление отца"),
 "yazhelbitsy": O(yazhelbitsy, "XII", "A grieving father in a village churchyard."),
 "valdai": O(valdai, "XIII", "Young women of Valdai offer ring-shaped rolls to travellers."),
 "washing": O(washing, "XIV", "Village women at the river; the traveller watches from the bank."),
 "anyuta_house": F(anyuta_house, "XIV", "В избе я нашел Анютину", "Anyuta, her mother and the traveller at the table in a peasant hut.", "In the house of Anyuta’s mother", "В доме у матери Анюты"),
 "project": O(project, "XV", "A man reads a manuscript project by candlelight."),
 "locks": O(locks, "XVI", "Loaded barges pass the locks at Vyshny Volochok."),
 "court_ranks": O(court_ranks, "XVII", "Courtiers in gold chains bow to one another in a palace hall."),
 "press": O(press, "XVIII", "A printer works a wooden press while a gentleman looks on."),
 "censor_fire": F(censor_fire, "XVIII", "КРАТКОЕ ПОВЕСТВОВАНИЕ", "Books burn in a square at night.", "Books condemned to the fire", "Книги, осужденные на сожжение"),
 "auction": O(auction, "XIX", "A serf family stands on a platform to be sold at auction."),
 "poet": O(poet, "XX", "A poet declaims his verses to the traveller at an inn table."),
 "liberty": F(liberty, "XX", "§1", "Liberty, a woman holding a flame, rises over broken chains.", "The ode «Liberty»", "Ода «Вольность»"),
 "recruits": O(recruits, "XXI", "Recruits are sent off from a village amid weeping."),
 "zavidovo": O(zavidovo, "XXII", "A haughty official in green demands horses at a post-station."),
 "blind_singer": O(blind_singer, "XXIII", "A blind old singer sits on a bench, surrounded by listeners."),
 "peshki": O(peshki, "XXIV", "A peasant woman in her dark hut with the traveller, who has sugar on the table."),
 "milestone": O(milestone, "XXV", "The towers of Moscow ahead on the road at evening."),
 "lomonosov_grave": O(lomonosov_grave, "XXVI", "The traveller stands by a white monument in a monastery churchyard."),
 "young_lomonosov": F(young_lomonosov, "XXVI", "Михаиле Васильевич Ломоносов родился", "A youth with a book walks along a snowy road on a winter night.", "Young Lomonosov sets out to learn", "Юный Ломоносов идет за учением"),
 "orator": F(orator, "XXVI", "Но если тщетный его был труд", "A speaker in a powdered wig addresses a seated assembly.", "Lomonosov the orator", "Ломоносов-витийствователь"),
}

# ------------------------------------------------------------------ covers
def cover(lang):
    S = 3000
    sc = vgrad(0, -200, 1600, 900, "#1a2244", "#7a4a62", "#e8a868") + moon(1330, 100) + glow(800, 560, 520, "#ffd890", .55) + hill(600, "#4a4050", 8, 26) + onion(1030, 590, .6) + onion(1110, 590, .85) + onion(1200, 590, .7) + spire(330, 590, .6)
    sc += rect(-100, 620, 1800, 700, "#3a3430") + road(620) + post(1330, 860) + troika(430, 920, 1.0, 1, rider=trav(-60, -60, .8, 1, sit=True, arm=[(20, 60), (60, 60)]))
    k = S / 1600
    b = rect(0, 0, S, S, "#1a2244") + g(sc, 0, 900, k)
    a, lines, sub = (("АЛЕКСАНДР РАДИЩЕВ", [("Путешествие", 300), ("из Петербурга", 250), ("в Москву", 300)], "1790") if lang == "ru"
                     else ("ALEXANDER RADISHCHEV", [("A Journey from", 220), ("Petersburg", 330), ("to Moscow", 290)], "1790"))
    t = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="220" font-size="96" letter-spacing="20" fill="{GOLD}">{a}</text>'
    y = 520
    for i, (w, fs) in enumerate(lines):
        y += max(0, fs - lines[i - 1][1]) if i else 0
        t += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    t += f'<rect x="1270" y="{y-150}" width="460" height="6" fill="{GOLD}"/><text x="1500" y="{y-30}" font-size="90" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, S, S)

if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    only = sys.argv[1:]
    for n, v in ART.items():
        if not only or n in only:
            artlib._ids[0] = 0
            open(f"art/{n}.svg", "w", encoding="utf-8").write(svg(v[0]()))
    if not only or "covers" in only:
        for n, l in (("cover", "en"), ("cover_ru", "ru")):
            artlib._ids[0] = 0
            open(f"art/{n}.svg", "w", encoding="utf-8").write(cover(l))
    print(len(ART), "pictures")
