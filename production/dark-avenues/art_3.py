"""Illustrations for Dark Avenues, stories XV (Zoyka and Valeria) and XVI (Tanya)."""
import math
from cast import *

# ------------------------------------------------------------------ shared helpers
def lev(x, y, s=1.0, flip=1, white=False, **k):      # Levitsky: lean, red curly hair, worn student coat or white tunic
    k.setdefault("coat", "#e6e0d0" if white else "#4a4a42")
    return man(x, y, s, flip, hair="#b4501e", style="short", wide=.82, trousers="#2a2a30", **k)
def danilevsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3232")
    return man(x, y, s, flip, hair="#2a1c18", style="bald", beard=("#2a1c18", 36), wide=1.5, **k)
def pine(x, base, h, seed=0, greens=("#2f4a2c", "#3a5a34", "#27401f"), bark="#a4623a", shade="#00000033"):
    r = R(seed)
    top = base - h
    b = path(f"M{x-h*.03:.0f} {base} L{x-h*.017:.0f} {top} L{x+h*.017:.0f} {top} L{x+h*.035:.0f} {base} Z", bark)
    b += path(f"M{x+h*.008:.0f} {base} L{x+h*.007:.0f} {top} L{x+h*.017:.0f} {top} L{x+h*.035:.0f} {base} Z", shade)
    for _ in range(8):
        b += ell(x + r.uniform(-.1, .1) * h, top + r.uniform(-.02, .1) * h, r.uniform(.06, .11) * h, r.uniform(.025, .05) * h, r.choice(greens))
    return b
def fir(x, base, h, col="#10201c", col2="#1a2e26", w=.36):
    b = rect(x - h * .02, base - h * .1, h * .04, h * .1, "#1a1210")
    n = 6
    for i in range(n):
        yy = base - h * .08 - i * h * .85 / n
        ww = h * w * (1 - i / n * .88)
        b += path(f"M{x-ww:.0f} {yy:.0f} Q{x:.0f} {yy-h*.12:.0f} {x+ww:.0f} {yy:.0f} Q{x:.0f} {yy-h*.04:.0f} {x-ww:.0f} {yy:.0f} Z", col2 if i % 2 else col)
    return b + path(f"M{x:.0f} {base-h:.0f} L{x-h*.03:.0f} {base-h*.82:.0f} L{x+h*.03:.0f} {base-h*.82:.0f} Z", col)
def fog(y0, y1, col="#9ab0c4", o=.6, n=2):
    i = _fid()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset=".5" stop-color="{col}" stop-opacity="{o}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>') + rect(0, y0, W, y1 - y0, f"url(#{i})")
def _fid():
    _ids[0] += 1
    return f"d{_ids[0]}"
from artlib import _ids
def clock(x, y, s=1.0):
    b = rect(-52, -500, 104, 500, "#3a2216", 6) + rect(-64, -40, 128, 40, "#2a180e", 4) + path("M-60 -500 L-60 -540 Q0 -590 60 -540 L60 -500 Z", "#2a180e")
    b += circ(0, -450, 40, "#efe6d2") + circ(0, -450, 40, "none", 'stroke="#b58a42" stroke-width="5"')
    b += line(0, -450, 0, -482, INK, 4) + line(0, -450, 20, -440, INK, 4) + "".join(circ(30 * math.sin(a * math.pi / 6), -450 - 30 * math.cos(a * math.pi / 6), 2, INK) for a in range(12))
    b += rect(-34, -380, 68, 280, "#1a100c", 4) + rect(-30, -376, 60, 272, "#4a3426", 3) + line(0, -376, 0, -170, "#b58a42", 3) + circ(0, -150, 24, "#e6bd5a") + circ(-6, -156, 8, "#fff4c0", op(.6))
    return g(b, x, y, s)
def peg_rack(x, y, w=160):
    b = rect(x, y, w, 16, "#3a2216", 3)
    for i in range(4):
        b += line(x + 20 + i * (w - 40) / 3, y + 8, x + 20 + i * (w - 40) / 3, y + 34, "#b58a42", 6)
    return b
def student_cap(x, y, s=1.0):
    return g(ell(0, 0, 26, 12, "#26302e") + rect(-27, 0, 54, 8, "#1a1a1a", 3) + path("M-8 8 Q18 22 34 8 Z", "#1a1a1a"), x, y, s)
def cheek(x, y, r=7):
    return circ(x, y, r, "#e0705c", op(.55))
def armchair(x, y, s=1.0, col="#5a2e34", flip=1):
    return g(rect(-70, -260, 140, 190, col, 26) + rect(-90, -130, 44, 130, col, 18) + rect(46, -130, 44, 130, col, 18) + rect(-60, -100, 120, 60, "#6e3a40", 16), x, y, s, flip)
def sunbeams(x, y, n, col="#fff4c8", o=.12, length=900, spread=1.2, a0=1.9):
    out = ""
    for i in range(n):
        a = a0 + (i - n / 2) * spread / n
        x2, y2 = x + length * math.cos(a), y + length * math.sin(a)
        out += path(f"M{x:.0f} {y:.0f} L{x2-60:.0f} {y2:.0f} L{x2+60:.0f} {y2:.0f} Z", col, e=op(o))
    return out
def sand(y, col1="#d8c08a", col2="#9a7c4a", seed=3):
    b = vgrad(0, y, W, H - y, col1, col2)
    r = R(seed)
    for _ in range(40):
        b += ell(r.uniform(0, W), r.uniform(y + 20, H - 6), r.uniform(30, 90), r.uniform(3, 8), "#00000014")
    return b

# ================================================================== XV  Zoyka and Valeria
def p15a():
    b = wall("#5c3a38", "#4e302e", "#4a3426", 610)
    b += rect(0, 540, W, 80, "#3a2420") + rect(0, 536, W, 8, "#b58a42", 0, op(.5))
    b += glow(800, 330, 700, "#ffc873", .3)
    b += path("M450 700 L1050 700 L1250 900 L250 900 Z", "#6e2a2c") + path("M480 706 L1020 706 L1190 890 L310 890 Z", "none", GOLD, 4, op(.5))
    # heavy old sideboard with mirror
    b += mirror(250, 190, 170, 250) + rect(180, 470, 310, 40, "#3a2216", 4) + rect(190, 510, 290, 150, "#2e1a10", 6) + rect(200, 660, 20, 30, "#1c100a") + rect(450, 660, 20, 30, "#1c100a")
    b += rect(225, 515, 110, 130, "#3a2216") + rect(345, 515, 110, 130, "#3a2216") + circ(330, 580, 5, GOLD) + circ(350, 580, 5, GOLD)
    b += g(path("M-20 0 L-14 -60 L14 -60 L20 0 Z", "#6a8aa0") + ell(0, -66, 22, 8, "#8aa6bc"), 400, 470) + candlestick(300, 470, .8)
    # clock
    b += clock(1250, 700, 1.1)
    # double doors to the living part, warm light
    b += rect(930, 250, 190, 390, "#ffc873") + glow(1025, 450, 300, "#ffd89a", .45) + rect(920, 240, 12, 400, "#2a1a14") + rect(1118, 240, 12, 400, "#2a1a14") + rect(920, 236, 210, 16, "#2a1a14")
    b += rect(930, 250, 70, 390, "#3a2216", 0, op(.9)) + rect(1076, 250, 44, 390, "#3a2216", 0, op(.9)) + path("M1000 250 L1000 640", "none", "#2a1a14", 6)
    b += g(man(0, 0, 1, 1, coat="#8a8a8a", hair="#2a1c18") , 1040, 640, .5, 1, op(.0))
    # pegs and the student
    b += peg_rack(670, 470, 220) + path("M690 505 L690 640 Q700 660 720 640 L730 505 Z", "#3a3a4a") + path("M770 505 L760 660 L800 660 L800 505 Z", "#5a4430")
    b += lev(580, 850, 1.12, 1, arm=[(30, -6), (62, -52)], arm2=[(-6, 62), (4, 110)])
    b += student_cap(655, 482, .9)
    b += ell(500, 872, 70, 10, "#5a7a9a", op(.35)) + ell(640, 870, 40, 7, "#5a7a9a", op(.3))
    return b

def p15c():
    b = wall("#7a5a3c", "#6c4e34", "#3a251c", 650)
    b += window(130, 110, 300, 330, ("#1a2240", "#3a4a70"), rain=False, curtain="#6a2a34", garden=False)
    b += snowfall(15, 60, .9, 140, 420, 120, 430) + circ(330, 300, 5, "#ffc873") + circ(250, 360, 4, "#ffc873")
    b += glow(880, 270, 620, "#ffc873", .38)
    b += frame(1190, 130, 190, 150, "#5a4a60") + rug(800, 860, 740, "#5a2a3c")
    b += line(880, 0, 880, 240, "#2a1a14", 4) + path("M810 250 L950 250 L930 290 L830 290 Z", "#c8603c") + ell(880, 250, 70, 8, "#fff0c0") + glow(880, 282, 120, "#ffd89a", .6)
    # Daria in the armchair, far left
    b += armchair(250, 840, 1.0, "#5a3a40")
    b += woman(250, 836, 1.0, 1, dress="#4a3a58", hair="#1c141a", style="short", sit=True, tilt=-6, arm=[(18, 50), (50, 74)], arm2=[(-6, 52), (14, 80)])
    b += ell(251, 836 - 258 - 16, 28, 14, "#101014") + cheek(274, 836 - 246, 8)
    b += lev(560, 790, 1.0, 1, white=False, sit=True, tilt=10, arm=[(18, 54), (50, 90)], arm2=[(-6, 56), (10, 90)])
    b += cheek(560 + 24, 790 - 252, 9)
    b += danilevsky(1250, 790, 1.0, -1, sit=True, tilt=-14, arm=[(20, 50), (46, 70)], arm2=[(-4, 60), (18, 88)], chain=True)
    # table
    b += table(880, 650, 560, 190, "#efe8d6")
    b += samovar(760, 654, 1.1) + glow(760, 530, 150, "#ffc873", .3)
    for cx in (900, 990, 1060, 640 + 130):
        b += cup(cx, 662, .9)
    b += ell(960, 660, 36, 9, "#dfe3ea") + ell(960, 654, 24, 6, "#8a1c2c") + ell(1050, 668, 30, 8, "#dfe3ea") + ell(1050, 662, 20, 5, "#a8402c")
    b += ell(850, 672, 40, 9, "#dfe3ea") + ell(850, 665, 28, 6, "#b8782c")
    return b

def p15e():
    b = vgrad(0, 0, W, 520, "#9cc4e0", "#f2ecd0") + glow(1250, 90, 380, "#fff6d0", .75)
    b += hill(430, "#6a8a5a", 21, 14) + vgrad(0, 440, W, 460, "#d4b678", "#8a6a3c")
    for i, (x, h) in enumerate(((60, 520), (330, 430), (560, 380), (1060, 390), (1330, 470), (1560, 560))):
        b += pine(x, 470 + (i % 3) * 25, h, 30 + i)
    b += sunbeams(1250, 90, 7, "#fff4c8", .1, 900, .9, 1.9)
    b += path("M0 780 C400 640 900 600 1600 640 L1600 800 C1000 760 500 820 0 900 Z", "#e6cc92") + path("M0 840 C500 770 1000 730 1600 720", "none", "#b08c50", 10, op(.35))
    b += tufts(8, 760, 880, 18, "#6a7a3a")
    # the cart (drawn in local coordinates, wheels on the ground at y=0)
    c = g(horse(0, 0, 1, 1, "#8a5a34"), -200, -4, .72) + path("M-110 -110 L-30 -100", "none", "#3a2216", 8)
    c += man(-6, -58, .82, 1, coat="#5a4a6a", hair="#4a3020", style="short", sit=True) if False else ""
    c += lev(20, -34, .9, 1, sit=True, arm=[(14, 56), (28, 70)])
    c += woman(150, -34, .86, 1, dress="#7a6a8a", hair="#1c141a", style="short", sit=True, arm=[(14, 50), (28, 80)], arm2=[(-4, 50), (6, 80)], tilt=-4)
    c += ell(149, -34 - 215 * .86 - 10, 42, 9, "#d8c8a8") + ell(150, -34 - 206 * .86, 28, 16, "#d8c8a8") + path(f"M{128} {-34-206*.86:.0f} q22 -20 44 0", "none", "#b09870", 5)
    c += path("M-70 -96 L270 -96 L292 -40 L250 -4 L-40 -4 L-70 -50 Z", "#6a4428") + rect(-70, -104, 346, 12, "#3a2216") + rect(-70, -96, 346, 10, "#00000028")
    c += rect(190, -150, 80, 50, "#8a6a40", 4) + rect(200, -162, 60, 16, "#6a4a2a", 3) + ell(80, -112, 42, 22, "#7a4a26") + path("M44 -118 q36 -26 76 0", "none", "#4a2a14", 5)
    c += man(-140, -34, .86, 1, coat="#5a4a6a", hair="#4a3020", style="short", sit=True) if False else ""
    for wx in (-10, 220):
        c += circ(wx, -42, 48, "#3a2216") + circ(wx, -42, 38, "#d4b678") + circ(wx, -42, 8, "#3a2216")
        c += "".join(line(wx, -42, wx + 38 * math.cos(a * math.pi / 4), -42 + 38 * math.sin(a * math.pi / 4), "#3a2216", 4) for a in range(8))
    c += ell(100, 4, 280, 12, "#6a5028", op(.4))
    b += g(c, 700, 760, 1.35)
    return b

def p15g():
    b = vgrad(0, 0, W, 480, "#7a9ac0", "#d6e0e6") + glow(1300, 120, 420, "#fff6d0", .8)
    b += ell(300, 120, 260, 60, "#ffffff", op(.7)) + ell(700, 70, 200, 40, "#ffffff", op(.6)) + ell(1000, 190, 240, 50, "#eef2f4", op(.6)) + ell(120, 220, 200, 40, "#d8e0e8", op(.7))
    # rainbow
    for k, c in enumerate(("#d86a5a", "#e6b05a", "#9ac07a", "#7aa8d0")):
        b += path(f"M120 520 Q560 {40+k*14} 1000 520", "none", c, 12, op(.22))
    for i in range(22):
        b += pine(30 + i * 75, 520 + (i % 4) * 8, 300 + (i * 37 % 120), 40 + i, ("#2a4a2a", "#375a34", "#264224"))
    b += rect(0, 500, W, 70, "#3a5a34", 0, op(.6))
    # platform, station building, train
    b += rect(0, 548, W, 60, "#8a8478") + rect(0, 548, W, 10, "#a8a294") + rect(0, 600, W, 14, "#4a4640")
    b += rect(160, 390, 360, 160, "#4f8a6a") + path("M130 392 L340 320 L550 392 Z", "#7a2a2a") + rect(160, 520, 360, 30, "#e6e0d0") + "".join(rect(190 + i * 90, 430, 50, 70, "#f0d890") + line(215 + i * 90, 430, 215 + i * 90, 500, "#e6e0d0", 4) for i in range(4))
    b += rect(150, 375, 380, 14, "#e6e0d0") + rect(300, 336, 80, 26, "#e6e0d0") + circ(340, 360, 14, "#efe6d2") + circ(340, 360, 10, "#6a6a6a")
    b += rect(590, 390, 14, 220, "#5a4a3a", 2)
    for i in range(5):
        x0 = 640 + i * 190
        b += rect(x0, 400, 180, 170, "#3f7a52", 8) + rect(x0, 400, 180, 18, "#2e5a3c", 6) + rect(x0 + 6, 540, 168, 12, "#1a2a20") + "".join(rect(x0 + 18 + j * 52, 438, 38, 50, "#bcd4d8") + rect(x0 + 18 + j * 52, 438, 38, 14, "#ffffff", 0, op(.5)) for j in range(3))
        b += path(f"M{x0+10} 410 L{x0+170} 410", "none", "#ffffff", 5, op(.38)) + "".join(ell(x0 + 90, 410 + k * 40, 70, 6, "#ffffff", op(.08)) for k in range(3))
        b += circ(x0 + 30, 580, 14, "#1a1a1a") + circ(x0 + 150, 580, 14, "#1a1a1a")
    b += rect(1560, 420, 60, 150, "#26302e", 6) + rect(1520, 340, 80, 90, "#26302e", 6) + rect(1540, 300, 24, 50, "#26302e")
    for j, (x, y, r) in enumerate(((1560, 270, 50), (1610, 210, 66), (1540, 170, 74), (1470, 110, 64))):
        b += circ(x, y, r, "#ffffff", op(.85 - j * .08))
    # crowd on platform
    cols = ["#e8e0d0", "#b0602c", "#6a8aa8", "#d8c868", "#a8484a", "#ece8e0", "#4a6a4a"]
    rr = R(4)
    for i in range(22):
        px = rr.uniform(60, 1560)
        if rr.random() < .5:
            b += man(px, 600 + rr.uniform(0, 14), .26, 1, coat=rr.choice(cols), hair=rr.choice(["#2a1c18", "#8a8a8a", "#5a3a24"]), style="short")
        else:
            b += woman(px, 604 + rr.uniform(0, 12), .25, 1, dress=rr.choice(cols), hair=rr.choice(["#2a1c18", "#e2b45c", "#5a3a24"]), style="short")
    b += sand(660, "#e0c88e", "#a07c48", 9)
    # wet streaks of sunshower
    r = R(5)
    for _ in range(120):
        a, c = r.uniform(0, W), r.uniform(0, 640)
        b += line(a, c, a - 18, c + r.uniform(26, 50), "#ffffff", 2, op(f"{r.uniform(.15, .5):.2f}"))
    # cab carts on the square
    for (x, y, s_, f) in ((330, 790, .62, 1), (760, 840, .7, -1), (1230, 790, .6, 1), (1470, 860, .72, -1)):
        cart = rect(-250, -86, 130, 40, "#5a3a22", 4) + rect(-258, -92, 146, 8, "#3a2216") + rect(-210, -120, 50, 34, "#8a6a40", 3) + circ(-230, -34, 34, "#3a2216") + circ(-230, -34, 25, "#d4b678") + circ(-140, -34, 34, "#3a2216") + circ(-140, -34, 25, "#d4b678") + line(-120, -66, -90, -150, "#3a2216", 5)
        b += g(horse(0, 0, 1, 1, "#7a4a2a") + cart, x, y, s_, f)
    return b

def p15h():
    b = vgrad(0, 0, W, 420, "#8ab8e0", "#f2ecd0") + glow(900, 60, 400, "#fff6d0", .7)
    b += hill(400, "#2e4a30", 41, 12) + rect(0, 390, W, 70, "#274026")
    for i in range(18):
        b += fir(40 + i * 92, 440, 170 + (i * 31 % 50), "#1f3a26", "#2a4a30")
    b += vgrad(0, 440, W, 460, "#7a9a4a", "#c8b070")
    b += ell(800, 520, 800, 30, "#6a8a40", op(.6))
    # croquet far
    r = R(11)
    b += rect(1190, 500, 300, 8, "#5a8a3a")
    for x, c in ((1230, "#e8e0d0"), (1290, "#a8484a"), (1360, "#d8c868"), (1420, "#6a8aa8")):
        b += man(x, 520, .22, 1, coat=c, hair="#2a1c18", arm=[(18, 40), (28, 90)]) if c != "#a8484a" else woman(x, 520, .22, 1, dress=c, hair="#5a3a24", style="short")
    # the house opposite
    b += house(660, 520, 1.5, "#e6d8a8", "#4a6a4a", True)
    b += rect(540, 400, 240, 30, "#3a2a1c") + rect(560, 430, 200, 6, "#2a1a10") + "".join(rect(566 + i * 40, 430, 6, 90, "#f0e8d0") for i in range(6))
    # birches and lindens behind the wing
    b += "".join(tree(x, 540, 190, "#e8e4da", ("#6a9a4a", "#7ab05a", "#4e8038"), 50 + i) for i, x in enumerate((1000, 1070, 1150)))
    b += rect(900, 440, 340, 90, "#c8b88a") + path("M880 442 L1070 400 L1260 442 Z", "#5a3a2a") + "".join(rect(920 + i * 60, 470, 28, 34, "#4a4450") for i in range(5))
    # old stable with hayloft, right
    b += rect(1180, 400, 400, 260, "#8a7a5a") + path("M1150 404 L1380 320 L1610 404 Z", "#5a4a36") + rect(1260, 420, 120, 90, "#2a1c14") + rect(1250, 410, 140, 14, "#6a5a3a") + path("M1270 500 L1370 500 L1370 520 L1270 520 Z", "#c8a850")
    b += rect(1280, 540, 100, 120, "#3a2a1c") + line(1330, 540, 1330, 660, "#5a4a36", 4) + rect(1440, 540, 100, 70, "#3a2a1c", 2) + "".join(line(1180, 420 + i * 36, 1580, 420 + i * 36, "#00000028", 3) for i in range(7))
    # pines with giant stride and swings, left
    b += pine(120, 700, 640, 60) + pine(420, 640, 520, 61) + pine(300, 560, 360, 62, ("#2a4a2a", "#375a34", "#264224"))
    b += rect(200, 360, 8, 360, "#8a6a42") + rect(190, 350, 28, 20, "#6a4a2a") + "".join(path(f"M204 {366} Q{204+d*70} 520 {204+d*150} 600", "none", "#b8a070", 3) + ell(204 + d * 150, 604, 9, 4, "#6a4a2a") for d in (-1, 1, 1.6))
    b += path("M440 220 L440 560", "none", "#b8a070", 3) + path("M500 220 L500 560", "none", "#b8a070", 3) + rect(432, 560, 76, 10, "#6a4a2a", 3)
    b += glow(300, 700, 200, "#000000", .12)
    # maids in new dresses crossing the yard
    for x, y, c, f in ((980, 640, "#e87a8a", 1), (1050, 670, "#6a9ad0", -1), (860, 700, "#f0d86a", 1)):
        b += woman(x, y, .38, f, dress=c, hair="#5a3a24", style="short")
    b += path("M600 900 C700 760 760 700 780 660 L860 660 C880 720 960 800 1300 900 Z", "#d8c08a", op=None) if False else path("M600 900 C700 780 740 720 760 650 L840 650 C860 740 1000 830 1350 900 Z", "#dac48c")
    b += tufts(14, 760, 880, 20, "#5a7a30") + sunbeams(900, 60, 6, "#fff4c8", .07, 800, .8, 1.85)
    return b

def p15i():
    b = vgrad(0, 0, W, 520, "#9ac0a0", "#e8e8c0") + glow(1100, 120, 400, "#fff6d0", .5)
    # garden seen through the balcony: croquet lawn far away
    b += hill(470, "#4a7a3a", 71, 12) + rect(0, 470, W, 120, "#6a9a44") + "".join(tree(x, 480, 300, "#4a3a2a", ("#4e7a3a", "#5e8a44", "#3a6030"), 80 + i) for i, x in enumerate((140, 420, 1300, 1500)))
    for x, c in ((700, "#e8e0d0"), (760, "#a8484a")):
        b += man(x, 540, .2, 1, coat=c, hair="#2a1c18") if c != "#a8484a" else woman(x, 540, .2, 1, dress=c, hair="#5a3a24", style="short")
    # shaded balcony
    b += rect(0, 0, W, 140, "#6a5a3c", 0, op(.95)) + rect(0, 120, W, 20, "#4a3a28") + "".join(rect(40 + i * 330, 0, 36, 700, "#7a6648") for i in range(5))
    b += rect(0, 140, W, 12, "#00000030")
    b += rect(0, 600, W, 300, "#9a7a52") + "".join(line(0, 640 + i * 60, W, 640 + i * 60, "#00000030", 3) for i in range(5)) + rect(0, 560, W, 40, "#7a5a38") + "".join(rect(i * 80 + 10, 470, 12, 100, "#e4d8bc") for i in range(20)) + rect(0, 460, W, 16, "#e4d8bc")
    b += rect(0, 0, W, 900, "#14100a", 0, op(.12))
    # Klavdia
    b += woman(380, 860, 1.12, 1, dress="#d8d0c4", hair="#5a3a24", style="bun", sit=True, seat="#7a5a3c", wide=.9, arm=[(34, 50), (80, 110)], arm2=[(-6, 56), (40, 120)])
    b += lev(1160, 860, 1.12, -1, white=True, sit=True, seat="#7a5a3c", tilt=14, arm=[(30, 70), (84, 142)], arm2=[(8, 84), (50, 150)])
    # table
    b += table(780, 650, 520, 220, "#efe8d6")
    b += ell(780, 640, 90, 24, "#dfe3ea") + ell(780, 626, 74, 18, "#f8f6ee") + "".join(circ(780 + dx, 612 + dy, 17, c) for dx, dy, c in ((-38, 4, "#6a1020"), (-10, -8, "#7a1428"), (22, -4, "#5a0c1c"), (46, 6, "#7a1428"), (6, 10, "#8a1c30"), (-26, 16, "#5a0c1c"), (32, 14, "#6a1020")))
    b += ell(960, 640, 50, 12, "#dfe3ea") + ell(960, 634, 36, 8, "#9a2030") + line(820, 612, 900, 590, GOLD, 4) + ell(640, 642, 44, 10, "#dfe3ea") + "".join(circ(630 + 14 * i, 634, 8, "#8a1c2c") for i in range(3))
    b += circ(520, 800, 5, "#c04a5a", op(.0))
    return b

def p15k():
    b = vgrad(0, 0, W, 560, "#24344e", "#6a7aa0", "#e8a870") + glow(300, 560, 600, "#ffb070", .4)
    b += hill(520, "#1a2a2a", 91, 12)
    # lindens in bloom behind the kitchen
    for x, h in ((140, 330), (280, 400), (1300, 360), (1440, 420)):
        b += tree(x, 640, h, "#1a1410", ("#2e4a30", "#3a5a38", "#4a6a3e", "#8a8a3a"), int(x))
    b += "".join(circ(120 + i * 61 % 360, 330 + i * 37 % 200, 3, "#e6d880", op(.5)) for i in range(20))
    # kitchen wing with lit window
    b += rect(80, 440, 480, 230, "#2e2a2a") + path("M60 444 L320 380 L580 444 Z", "#1c1618") + rect(160, 500, 120, 90, "#ffc873") + glow(220, 545, 220, "#ffc873", .6) + line(220, 500, 220, 590, "#2a1a14", 6) + line(160, 545, 280, 545, "#2a1a14", 6)
    b += ell(380, 440, 40, 18, "#ffffff", op(.18)) + ell(420, 400, 50, 24, "#ffffff", op(.12))
    b += vgrad(0, 640, W, 260, "#3a3a34", "#14140e")
    # dark pines and the swing
    b += pine(840, 700, 760, 92, ("#14261c", "#1c3226", "#10201a"), "#2e2018", "#00000040") + pine(1150, 720, 640, 93, ("#14261c", "#1c3226", "#10201a"), "#2e2018", "#00000040") + pine(520, 720, 520, 94, ("#14261c", "#1c3226", "#10201a"), "#2e2018", "#00000040")
    top = 700 - 760 + 20
    ang = -26
    b += line(790, top + 20, 790 + 36, 560, "#b8a888", 3) + line(900, top + 20, 920, 560, "#b8a888", 3)
    sw = woman(0, 0, .6, 1, dress="#eae0d0", hair="#1c141a", style="short", sit=True, arm=[(14, 50), (22, 90)], arm2=[(-4, 50), (6, 90)])
    b += f'<g transform="translate(870 610) rotate(-22)">{sw}<rect x="-70" y="-6" width="140" height="10" fill="#6a4a2a"/></g>'
    b += glow(870, 540, 230, "#ffd2a0", .15)
    b += lev(1060, 860, .95, -1, coat="#e6e0d0", hair="#b4501e", style="back", tilt=-6) if False else man(1030, 870, .95, -1, coat="#cfc9b8", hair="#b4501e", style="back", wide=.82, trousers="#2a2a30", tilt=-6)
    b += "".join(circ(r_[0], r_[1], 2.2, "#f4efd8", op(.6)) for r_ in ((60, 60), (400, 90), (900, 40), (1300, 80), (1500, 150), (700, 130)))
    return b

def p15l():
    b = vgrad(0, 0, W, 900, "#060a1c", "#16224a", "#2a3a5e")
    r = R(5)
    b += f'<g transform="rotate(-24 800 300)">{ell(800, 300, 1100, 120, "#a8b4d8", op(.14))}{ell(800, 300, 900, 60, "#c8d0e8", op(.12))}</g>'
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 640), r.uniform(.8, 2.6), "#f4efd8", op(f"{r.uniform(.35, 1):.2f}")) for _ in range(520))
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 500), r.uniform(2.2, 3.6), "#fffbe8", op(.9)) + glow(r.uniform(0, W), r.uniform(0, 500), 14, "#dfe8ff", .4) for _ in range(30))
    b += hill(640, "#060810", 51, 14) + rect(0, 650, W, 250, "#06080c")
    b += rect(420, 380, 700, 290, "#07090e") + path("M390 384 L770 280 L1150 384 Z", "#050609") + rect(1000, 250, 40, 70, "#050609") + rect(560, 330, 110, 70, "#07090e")
    for x, y in ((470, 440), (560, 440), (650, 440), (870, 440), (960, 440), (470, 540), (560, 540), (870, 540), (960, 540)):
        b += rect(x, y, 56, 70, "#1a2644") + path(f"M{x} {y} L{x+22} {y} L{x} {y+34} Z", "#6a7aa8", e=op(.7)) + line(x + 28, y, x + 28, y + 70, "#07090e", 4) + line(x, y + 35, x + 56, y + 35, "#07090e", 4)
    b += "".join(path(f"M{x} 650 L{x+10} {650-h} L{x+24} 650 Z", "#04060a") for x, h in ((100, 380), (1200, 340), (1340, 440)))
    b += "".join(fir(x, 700, h, "#04060a", "#06080c") for x, h in ((80, 400), (200, 300), (1260, 380), (1420, 460), (1540, 320)))
    b += man(780, 860, 1.0, 1, coat="#2a2e3a", hair="#b4501e", style="back", wide=.82, trousers="#14161c", tilt=-34, arm=[(14, 66), (22, 116)])
    b += glow(780, 520, 500, "#7a8ab8", .08)
    return b

def p15m():
    b = vgrad(0, 0, W, 900, "#08101c", "#0e1e24", "#101a16")
    r = R(2)
    b += "".join(circ(r.uniform(560, 1040), r.uniform(0, 260), r.uniform(.8, 2), "#f4efd8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(60))
    b += glow(800, 400, 380, "#2a4a50", .35)
    vx, vy = 800, 470
    b += path(f"M{vx-30} {vy} L{vx+30} {vy} L1180 900 L420 900 Z", "#26302a") + path(f"M{vx-12} {vy} L{vx+12} {vy} L{vx+190} 900 L{vx-190} 900 Z", "#34402e", e=op(.55))
    # rows of firs, far to near
    for i in range(10, 0, -1):
        t = i / 10
        for sd in (-1, 1):
            xx = vx + sd * (70 + (1 - t) ** 1.2 * 800 + 40)
            yy = vy + (1 - t) ** 1.3 * 520 + 8
            hh = 220 + (1 - t) ** 1.3 * 1500
            b += fir(xx, yy, hh, "#050c0c", "#0c1a16", .11)
    # the broad fir at the end
    b += path(f"M{vx-90} {vy+6} Q{vx} {vy-120} {vx+90} {vy+6} Z", "#060e0e") + path(f"M{vx-60} {vy-30} Q{vx} {vy-150} {vx+60} {vy-30} Z", "#0a1612")
    b += glow(vx, vy + 4, 90, "#7a9a8a", .12)
    # shawl on the needles
    b += path(f"M{vx-30} {vy+16} Q{vx-8} {vy+4} {vx+8} {vy+12} Q{vx+26} {vy+14} {vx+36} {vy+22} Q{vx+8} {vy+30} {vx-30} {vy+24} Z", "#e6dcc8") + path(f"M{vx-24} {vy+20} Q{vx} {vy+16} {vx+28} {vy+22}", "none", "#b8a888", 1.5)
    # glow-worms
    for _ in range(46):
        x, y = r.uniform(120, 1480), r.uniform(560, 880)
        b += glow(x, y, 16, "#c8f080", .55) + circ(x, y, 2.4, "#eaffb0")
    for _ in range(40):
        x, y = r.uniform(500, 1100), r.uniform(480, 640)
        b += circ(x, y, 1.6, "#d8ff98", op(.8))
    b += glow(800, 900, 500, "#101810", .0)
    return b


# ================================================================== XVI  Tanya
def petr(x, y, s=1.0, flip=1, **k):        # Pyotr Nikolayevich: dark, moustached, a fox-lined peasant coat for the country
    k.setdefault("coat", "#6a4a30")
    k.setdefault("hair", "#2a1c18")
    return man(x, y, s, flip, style="short", moust="#2a1c18", wide=1.0, **k)
def tanya(x, y, s=1.0, flip=1, **k):       # small, brown-haired, grey eyes, brown woollen dress, white silk kerchief
    k.setdefault("dress", "#7a5638")
    return woman(x, y, s * .88, flip, hair="#f2eee6", style="scarf", **k)
def logs(x, y, w, h, col="#6a4a2e", seed=1, row=46):
    r = R(seed)
    b = rect(x, y, w, h, "#1a100a")
    n = int(h // row) + 1
    for i in range(n):
        c = col if i % 2 else "#5e4228"
        yy = y + i * row
        hh = min(row - 3, y + h - yy - 1)
        if hh <= 4: continue
        b += rect(x, yy, w, hh, c, 16) + rect(x, yy + 3, w, 7, "#ffffff", 4, op(.07)) + rect(x, yy + hh - 9, w, 8, "#000", 4, op(.22))
        for _ in range(int(w / 260)):
            b += path(f"M{x + r.uniform(10, w-80):.0f} {yy+hh*.5:.0f} q30 -6 {r.uniform(40, 90):.0f} 0", "none", "#00000040", 2)
    return b
def bare(x, base, h, seed=1, col="#2a2018", lean=0.0):
    r = R(seed)
    out = []
    def br(px, py, ang, ln, w, d):
        qx, qy = px + ln * math.sin(ang), py - ln * math.cos(ang)
        out.append(line(px, py, qx, qy, col, max(w, 1.5)))
        if d <= 0: return
        for k in range(2 + (r.random() < .35)):
            br(qx, qy, ang + r.uniform(-.7, .7) + lean * .3, ln * r.uniform(.66, .8), w * .66, d - 1)
    br(x, base, lean, h * .34, h * .035, 6)
    return "".join(out)
def kneel_back(x, y, s=1.0, dress="#6a5a68", hair="#6a4a2a", flip=1, candle_arm=True):
    b = path("M-72 0 C-84 -70 -44 -122 0 -122 C44 -122 84 -70 72 0 Z", dress) + path("M-40 -112 L-46 -250 Q0 -280 46 -250 L40 -112 Z", dress)
    b += path("M-40 -112 L40 -112", "none", "#00000040", 8) + head(0, -304, hair, "back") + path("M-44 -240 L-60 -170", "none", dress, 20) + circ(-60, -166, 10, SKIN)
    b += limb("M36 -240 L78 -300 L96 -372", dress, 20) + circ(96, -378, 11, SKIN)
    return g(b, x, y, s, flip)
def crouch_girl(x, y, s=1.0, flip=1, dress="#5a4a52", kerch="#d6d2c6"):
    b = path("M-66 0 C-76 -70 -42 -112 0 -112 C42 -112 64 -70 72 0 Z", dress) + ell(0, -4, 78, 10, "#00000030")
    b += path("M-26 -100 L20 -202 L64 -184 L32 -96 Z", dress) + path("M-24 -102 L34 -98", "none", "#00000040", 8)
    b += head(56, -230, kerch, "scarf") + limb("M44 -190 L96 -150 L128 -132", dress, 18) + circ(130, -130, 9, SKIN)
    return g(b, x, y, s, flip)
def ottoman(x, y, w=360, quilt="#6a2c34", s=1.0):
    return g(rect(-w / 2, -80, w, 80, "#3a2216", 6) + rect(-w / 2 - 14, -150, 24, 150, "#3a2216", 6) + rect(-w / 2 + 8, -118, w - 16, 44, quilt, 14) + path(f"M{-w/2+10} -118 q{w/2} -30 {w-20} 0", "none", "#ffffff", 3, op(.1)), x, y, s)
def moon_sky(h=620, c1="#0a1230", c2="#2a3e68"):
    return vgrad(0, 0, W, h, c1, c2)
def streaks(seed, n, col="#ffffff", o=.5, ln=(60, 200), slope=.35, y0=0, y1=H, x0=0, x1=W, w=2.5):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c = r.uniform(x0, x1), r.uniform(y0, y1)
        l = r.uniform(*ln)
        out += line(a, c, a - l, c + l * slope, col, w * r.uniform(.5, 1.3), op(f"{r.uniform(.1, o):.2f}"))
    return out
def fur_cap(x, y, s=1.0):
    return g(ell(0, 0, 30, 18, "#5a4a3c") + ell(0, 8, 32, 8, "#3a2e26"), x, y, s)

def p16a():
    b = vgrad(0, 0, W, 560, "#aab0a8", "#e6d4a8") + glow(1100, 380, 600, "#f4d890", .35)
    b += ell(400, 160, 460, 60, "#d6d4cc", op(.55)) + ell(1200, 110, 520, 50, "#c8c8c0", op(.5))
    b += hill(470, "#a89a6a", 61, 18) + vgrad(0, 520, W, 380, "#9a8250", "#4e3e24")
    b += "".join(bare(x, 600 + k * 20, 340 - k * 30, 70 + k, "#2c2218") for k, x in enumerate((120, 300, 470, 220)))
    # leaves lying on the ground
    r = R(3)
    b += "".join(ell(r.uniform(0, W), r.uniform(600, 880), r.uniform(6, 14), 3, r.choice(["#c89a3a", "#a86a2a", "#8a5a24"]), op(.7)) for _ in range(90))
    # the manor: weathered logs
    b += rect(700, 360, 760, 250, "#5a4630") + logs(700, 360, 760, 250, "#6a5238", 5, 42) + path("M670 366 L1080 250 L1490 366 Z", "#3a3028") + path("M670 366 L1080 250 L1490 366", "none", "#2a2018", 8)
    b += "".join(rect(x, 440, 76, 100, "#2a2a30") + rect(x - 8, 432, 92, 12, "#c8b898") + rect(x - 8, 540, 92, 10, "#c8b898") + line(x + 38, 440, x + 38, 540, "#c8b898", 5) + line(x, 490, x + 76, 490, "#c8b898", 5) for x in (860, 1180, 1330))
    b += rect(1000, 520, 150, 20, "#6a5238") + rect(1000, 440, 150, 80, "#2a1c14") + rect(1010, 420, 130, 20, "#4a3a2a") + "".join(rect(1010 + i * 44, 440, 12, 100, "#7a6244") for i in range(4))
    for k in range(3):
        b += rect(1000 - k * 14, 560 - k * 16 + 16, 160 + k * 28, 14, "#8a7050")
    b += rect(980, 540, 190, 18, "#8a7050") + rect(990, 556, 170, 50, "#5a4630") + rect(966, 596, 220, 14, "#8a7050") + rect(1000, 610, 190, 30, "#6a5238")
    b += dog(1080, 700, .75, 1, "#9a7a52")
    b += woman(560, 780, .62, 1, dress="#8a6a50", hair="#f0ece4", style="scarf", arm=[(14, 70), (22, 112)], arm2=[(-4, 68), (14, 114)])
    b += g(path("M0 0 L36 0 L30 -44 L6 -44 Z", "#8a7a6a") + path("M2 -44 Q18 -76 34 -44", "none", "#5a4a3a", 4), 590, 784, .8)
    b += rect(1500, 450, 10, 200, "#2c2218") + tufts(5, 700, 880, 14, "#7a6a3a")
    b += fog(500, 640, "#e0d8b8", .3)
    return b

def p16c():
    b = logs(0, 0, W, 760, "#5e4430", 2, 54) + rect(0, 0, W, 760, "#0a0504", 0, op(.35))
    b += vgrad(0, 640, W, 260, "#2a1810", "#0e0806")
    b += "".join(line(0, 700 + i * 50, W, 700 + i * 50, "#00000050", 3) for i in range(5))
    # doorway on the left with the cold night beyond
    b += rect(150, 170, 250, 520, "#101828") + rect(140, 160, 270, 20, "#2a1a10") + rect(140, 170, 14, 520, "#2a1a10") + rect(396, 170, 14, 520, "#2a1a10") + vgrad(160, 180, 230, 500, "#16203a", "#2a3a58")
    b += glow(1060, 350, 620, "#ffb050", .6) + glow(1040, 280, 230, "#ffd890", .6)
    b += ottoman(1030, 700, 640, "#4a2a40")
    b += rect(560, 540, 90, 160, "#3a2216", 4) + rect(550, 530, 110, 14, "#4a2e1c", 3)
    b += kneel_back(1010, 600, 1.0, dress="#5a6a82", hair="#6a4a2a")
    b += candle(1106, 244, .55) + glow(1106, 218, 150, "#ffd890", .7)
    b += petr(300, 700, 1.05, 1, coat="#4e4034", hair="#2a1c18", arm=[(14, 66), (22, 116)])
    b += line(300 + 8, 700 - 262 * 1.05 + 4, 300 + 100, 700 - 262 * 1.05 - 40, "#1a1410", 8) + rect(300 - 30, 700 - 262 * 1.05 - 8, 20, 10, "#6a4a30", 3)
    b += fur_cap(306, 700 - 302 * 1.05 - 20, .95) + rect(0, 0, W, H, "#000", 0, op(.0))
    b += glow(600, 700, 300, "#ffb050", .12)
    return b

def p16f():
    b = vgrad(0, 0, W, 520, "#0a1430", "#2c4272") + moon(1180, 170, 54)
    b += ell(300, 380, 520, 40, "#8a9ac0", op(.35)) + ell(900, 410, 700, 36, "#7a8cb4", op(.35)) + ell(1400, 340, 340, 30, "#a8b6d4", op(.35))
    b += "".join(circ(R(i).uniform(0, W), R(i + 90).uniform(0, 260), 1.8, "#f4efd8", op(.7)) for i in range(40))
    b += vgrad(0, 500, W, 400, "#52627e", "#1a2438") + tufts(6, 600, 880, 20, "#a8b8d0")
    # barn, carriage shed
    b += rect(80, 330, 440, 250, "#1e2638") + path("M40 336 L300 250 L560 336 Z", "#3a4254") + path("M40 336 L300 250 L560 336", "none", "#6a7894", 4, op(.8))
    b += rect(100, 380, 260, 200, "#0c1018") + rect(100, 360, 260, 16, "#2a3244") + "".join(rect(120 + i * 70, 376, 14, 204, "#2a3244") for i in range(4))
    b += rect(980, 340, 520, 230, "#1c2436") + path("M940 346 L1240 262 L1540 346 Z", "#3a4456") + path("M940 346 L1240 262 L1540 346", "none", "#7a88a4", 4, op(.8)) + rect(1030, 400, 90, 130, "#0c1018") + rect(1330, 420, 80, 100, "#0c1018")
    # the tarantass
    cx = 790
    t = path(f"M{cx-250} 690 Q{cx} 640 {cx+250} 690 L{cx+250} 706 Q{cx} 656 {cx-250} 706 Z", "#3a2e24") + rect(cx - 170, 600, 250, 70, "#4a3a2c", 8) + path(f"M{cx-190} 600 Q{cx-120} 520 {cx-30} 600 Z", "#2a2018")
    t += path(f"M{cx-190} 600 Q{cx-120} 526 {cx-34} 600", "none", "#8a9ab8", 3, op(.6)) + rect(cx - 170, 650, 250, 18, "#00000040")
    t += "".join(circ(wx, 740, 62, "#3a2e24") + circ(wx, 740, 50, "#52627e") + circ(wx, 740, 10, "#2a2018") + "".join(line(wx, 740, wx + 50 * math.cos(a * math.pi / 5), 740 + 50 * math.sin(a * math.pi / 5), "#3a2e24", 5) for a in range(10)) + circ(wx, 740, 62, "none", 'stroke="#a8b4cc" stroke-width="2" opacity=".5"') for wx in (cx - 190, cx + 200))
    t += "".join(ell(cx + r_[0], r_[1], 20, 8, "#6a5238", op(.8)) for r_ in ((-210, 780), (170, 790), (-40, 700), (60, 690), (-120, 650)))
    t += rect(cx + 80, 700, 100, 14, "#3a2e24", 3)
    b += ell(cx + 290, 805, 520, 24, "#0a1020", op(.6)) + path(f"M{cx+90} 800 L{cx+900} 830 L{cx+880} 860 L{cx+60} 820 Z", "#0a1020", e=op(.55))
    b += t
    b += man(cx + 210, 724, .95, 1, coat="#2e2a30", hair="#2a1c18", style="back", sit=True, tilt=24, arm=[(18, 70), (40, 110)], arm2=[(-4, 72), (30, 112)])
    b += glow(1180, 170, 300, "#c8d4f0", .1) + fog(560, 760, "#8aa0c8", .14)
    return b

def p16g():
    b = vgrad(0, 0, W, 560, "#586a7c", "#aeb0a8") + hill(480, "#4a4e48", 8, 14) + vgrad(0, 480, W, 420, "#6a6a5c", "#3a3a30")
    b += "".join(bare(x, 520, 300, 20 + i, "#26221c") for i, x in enumerate((220, 560, 1200, 1380)))
    b += rect(700, 360, 300, 150, "#2e2822") + path("M690 364 L850 300 L1010 364 Z", "#1e1a18") + rect(1240, 380, 210, 130, "#2e2822")
    # house wall, posts, porch
    b += rect(0, 0, W, 130, "#2a1c14") + rect(0, 120, W, 14, "#4a3424")
    b += rect(0, 130, 360, 520, "#3a2a1e") + logs(0, 130, 360, 520, "#5a4230", 4, 52) + rect(0, 130, 360, 520, "#0a0504", 0, op(.3))
    b += rect(80, 260, 150, 170, "#ffc873") + glow(155, 345, 300, "#ffc873", .6) + rect(70, 250, 170, 14, "#2a1a14") + line(155, 260, 155, 430, "#2a1a14", 8) + line(80, 345, 230, 345, "#2a1a14", 8)
    b += rect(1360, 130, 240, 520, "#3a2a1e") + logs(1360, 130, 240, 520, "#5a4230", 9, 52) + rect(1360, 130, 240, 520, "#0a0504", 0, op(.3))
    b += rect(360, 130, 40, 560, "#6a4a30") + rect(1300, 130, 40, 560, "#6a4a30") + rect(360, 560, 980, 24, "#5a3e28") + "".join(rect(380 + i * 70, 460, 18, 100, "#5a3e28") for i in range(14) if 380 + i * 70 < 1290 and not (800 < 380 + i * 70 < 1100))
    b += rect(0, 690, W, 210, "#7a5a3a") + "".join(rect(0, 690 + i * 52, W, 3, "#00000050") for i in range(5)) + path("M0 690 L1600 690 L1600 710 L0 710 Z", "#4a3220")
    b += glow(700, 600, 700, "#ffc873", .12)
    b += crouch_girl(560, 840, 1.15, 1, "#5a4658", "#d6d2c6")
    b += samovar(960, 830, 1.75) + glow(960, 460, 300, "#ffb050", .4) + glow(960, 540, 90, "#ff8a30", .7)
    r = R(9)
    for k in range(8):
        b += ell(960 + r.uniform(-30, 40), 500 - k * 56, 40 + k * 14, 26 + k * 6, "#ffffff", op(f"{.28 - k * .03:.2f}"))
    b += line(740, 760, 900, 530, "#ffb040", 6) + line(740, 760, 900, 530, "#fff0a0", 2) + circ(900, 530, 6, "#fff0a0") + glow(900, 530, 60, "#ffa030", .6)
    b += "".join(circ(930 + r.uniform(-40, 70), 470 - r.uniform(0, 140), 2.4, "#ffc060", op(.9)) for _ in range(12))
    return b

def p16i():
    b = vgrad(0, 0, W, 900, "#2a3846", "#556878", "#2e3c4c")
    for x, y in ((140, 500), (360, 520), (1380, 510), (1200, 530)):
        b += rect(x - 70, y - 40, 140, 70, "#18202a") + path(f"M{x-86} {y-38} L{x} {y-90} L{x+86} {y-38} Z", "#10161e") + rect(x - 14, y - 16, 28, 24, "#ff6a3a") + glow(x, y - 4, 90, "#ff6a3a", .6)
        b += ell(x + 40, y - 120, 36, 18, "#ff9a70", op(.18))
    b += rect(0, 580, W, 320, "#14180e", 0, op(.7)) + vgrad(0, 600, W, 300, "#2a2e26", "#0e100c")
    b += path("M0 790 C500 760 1000 760 1600 780 L1600 840 C1000 810 500 820 0 850 Z", "#12150f") + path("M0 700 C500 690 1100 690 1600 700 L1600 730 C1100 722 500 722 0 735 Z", "#12150f", e=op(.6))
    gx = 560
    gig = path(f"M{gx-160} 700 L{gx+190} 700 L{gx+210} 630 L{gx-130} 630 Z", "#3a2c20") + rect(gx - 150, 590, 40, 100, "#3a2c20") + rect(gx - 150, 690, 340, 8, "#6a5a48", 0, op(.5)) + path(f"M{gx+190} 680 L{gx+440} 660", "none", "#2a2018", 10) + path(f"M{gx+190} 700 L{gx+440} 690", "none", "#2a2018", 10)
    gig += circ(gx + 20, 726, 74, "#14100c") + circ(gx + 20, 726, 62, "#3e4a58") + circ(gx + 20, 726, 8, "#14100c") + "".join(line(gx + 20, 726, gx + 20 + 62 * math.cos(a * math.pi / 6), 726 + 62 * math.sin(a * math.pi / 6), "#14100c", 4) for a in range(12))
    b += horse(1130, 770, 1.12, 1, "#101018") + gig
    b += petr(gx + 30, 690, .98, 1, coat="#38424c", hair="#2a1c18", sit=True, tilt=18, arm=[(30, 60), (96, 70)], arm2=[(30, 60), (96, 70)])
    b += fur_cap(gx + 36, 690 - 300 * .98 + 20, .8)
    b += glow(gx + 130, 690 - 245, 40, "#ff8a30", .9) + circ(gx + 130, 690 - 245, 4, "#ffc060")
    b += fog(380, 560, "#7a93aa", .5) + fog(700, 880, "#6a8298", .35) + fog(120, 420, "#8aa2b8", .3)
    b += streaks(4, 40, "#c8d8e8", .15, (10, 30), .1, 400, 880)
    return b

def p16k():
    b = vgrad(0, 0, W, 900, "#0a1018", "#1a2634", "#0c121a")
    gx = 640
    b += path("M0 760 C500 740 1100 740 1600 760 L1600 900 L0 900 Z", "#0c0e0a")
    b += ell(380, 860, 220, 44, "#06070a") + path("M240 840 Q300 790 380 800 Q470 795 520 830 L500 870 Q380 890 250 872 Z", "#1a1c26") + path("M300 820 Q380 800 460 820", "none", "#4a5470", 3, op(.7)) + path("M250 842 Q190 862 170 880 Q210 890 262 870 Z", "#1a1c26") + path("M500 836 Q560 832 600 860 Q560 878 506 868 Z", "#1a1c26")
    b += ell(380, 800, 150, 14, "#1a2230", op(.5))
    # horse standing
    b += horse(1180, 770, 1.12, 1, "#1c1a22")
    gig = path(f"M{gx-160} 690 L{gx+190} 690 L{gx+210} 640 L{gx-130} 640 Z", "#241c14") + rect(gx - 150, 600, 40, 90, "#241c14") + path(f"M{gx+190} 680 L{gx+470} 660", "none", "#12100c", 10) + path(f"M{gx+190} 700 L{gx+470} 690", "none", "#12100c", 10)
    gig += circ(gx + 20, 726, 74, "#0c0a08") + circ(gx + 20, 726, 62, "#1a222c") + circ(gx + 20, 726, 8, "#0c0a08") + "".join(line(gx + 20, 726, gx + 20 + 62 * math.cos(a * math.pi / 6), 726 + 62 * math.sin(a * math.pi / 6), "#0c0a08", 4) for a in range(12))
    b += gig
    b += rect(gx + 190, 604, 8, 40, "#1a1410") + rect(gx + 182, 640, 24, 14, "#c89040", 3) + glow(gx + 194, 648, 340, "#ffb060", .45) + glow(gx + 194, 648, 90, "#ffd890", .7)
    b += glow(1100, 560, 220, "#ffb060", .16)
    b += fog(380, 760, "#4a6070", .25) + fog(620, 900, "#4a6070", .2)
    return b

def p16m():
    b = vgrad(0, 0, W, 560, "#7a838c", "#c4cacc")
    b += ell(400, 150, 600, 70, "#9aa2aa", op(.5)) + ell(1200, 220, 600, 60, "#aab2b8", op(.4))
    b += path("M0 520 C300 440 700 420 1100 460 C1300 480 1500 440 1600 420 L1600 600 L0 600 Z", "#dfe4ea") + path("M0 560 L1600 540", "none", "#3a4a54", 12) + "".join(bare(x, 560, 120, 40 + i, "#2c3234") for i, x in enumerate((300, 460, 1200, 1340)))
    b += vgrad(0, 580, W, 320, "#7a7468", "#3e3a32") + ell(800, 780, 900, 70, "#dfe4ea", op(.22))
    r = R(12)
    b += "".join(ell(r.uniform(0, W), r.uniform(600, 890), r.uniform(10, 40), 3, "#e8eef2", op(.5)) for _ in range(80))
    # huts
    def hut(x, y, s_, wall="#6a5a46"):
        h = logs(-170, -150, 340, 150, wall, int(x), 38) + path("M-206 -146 L-130 -250 L130 -250 L206 -146 Z", "#8a7a52") + path("M-206 -146 L-130 -250 L130 -250 L206 -146", "none", "#a8986a", 6) + ell(0, -246, 130, 12, "#e8eef2", op(.8))
        h += rect(-90, -108, 50, 44, "#2a2e3a") + rect(-98, -116, 66, 8, "#c8b898") + rect(40, -116, 60, 116, "#3a2a1e") + rect(30, 0, 90, 14, "#8a7a62") + "".join(path(f"M{-206+i*26} -146 l5 18 l5 -18", "#6a5a38") for i in range(16))
        return g(h, x, y, s_)
    b += hut(330, 700, 1.05) + hut(960, 640, .85, "#5e5242") + hut(1420, 720, 1.1)
    for x, y, s_, f, c in ((330, 780, .5, 1, "#8a7a6a"), (520, 810, .5, -1, "#6a6a72"), (960, 730, .42, -1, "#8a6a5a"), (1400, 800, .5, 1, "#7a7a6a"), (1600 - 70, 790, .48, -1, "#6a5a5a")):
        b += rect(x - 70 * s_ * 2, y - 8, 150 * s_ * 2, 14, "#a8905a") + ell(x - 40, y - 6, 34, 14, "#7a5a3a") + ell(x + 10, y - 8, 28, 12, "#6a4a2a") + woman(x + 30 * f, y + 4, s_ * .88, f, dress=c, hair="#b8b0a0", style="scarf", sit=True)
    b += petr(780, 810, .58, 1, coat="#8a5a30", hair="#2a1c18")
    b += fur_cap(786, 810 - 302 * .58 - 8, .55) + streaks(3, 40, "#ffffff", .8, (6, 12), .2, 0, 600)
    return b

def p16n():
    b = vgrad(0, 0, W, 900, "#1a2038", "#4a5478", "#8a8aa0")
    # buildings of Tverskaya on the right, the restaurant lit
    b += rect(980, 200, 620, 500, "#2a2c3c") + path("M960 204 L1600 204 L1600 170 L960 170 Z", "#1a1c2a")
    for i in range(5):
        for j in range(3):
            b += rect(1020 + i * 114, 260 + j * 150, 70, 96, "#ffcc78") + glow(1055 + i * 114, 308 + j * 150, 120, "#ffc060", .25) + rect(1020 + i * 114, 260 + j * 150, 70, 8, "#ffe8b0")
    b += rect(1000, 600, 560, 110, "#e8b060") + rect(1000, 600, 560, 10, "#6a1c24") + "".join(rect(1030 + i * 90, 618, 50, 80, "#ffe0a0") for i in range(6)) + path("M980 700 L1600 700 L1600 730 L960 730 Z", "#8a1c2c", e=op(.9))
    # the Iberian chapel left with a gilt dome
    b += rect(80, 350, 360, 330, "#b8b0a0") + rect(80, 350, 360, 330, "#3a3a50", 0, op(.35)) + path("M70 354 L260 260 L450 354 Z", "#5a8a6a") + rect(220, 150, 80, 110, "#b8b0a0") + path("M210 156 L260 70 L310 156 Z", "#e6bd5a") + circ(260, 64, 12, "#e6bd5a") + line(260, 40, 260, 10, "#e6bd5a", 5) + line(248, 24, 272, 24, "#e6bd5a", 4)
    b += "".join(path(f"M{x} 520 a24 40 0 0 1 48 0 v110 h-48 Z", "#ffcc78") for x in (130, 220, 310)) + glow(260, 560, 360, "#ffc060", .3) + rect(140, 640, 280, 40, "#6a6070")
    # square
    b += vgrad(0, 660, W, 240, "#8a90a8", "#444a5e") + ell(800, 780, 900, 40, "#ffffff", op(.2))
    # electric lamps
    for x in (620, 920, 1500):
        b += rect(x - 5, 240, 10, 450, "#12141e") + glow(x, 240, 260, "#fff4d8", .8) + circ(x, 240, 18, "#ffffff") + line(x - 24, 250, x + 24, 250, "#12141e", 6)
    # sleigh with two horses, driver in a padded blue coat
    sl = horse(0, 0, 1, 1, "#4a3a34") + g(horse(0, 0, 1, 1, "#2a2428"), 40, -16, 1)
    sl += path("M-360 -20 Q-420 -60 -440 -120 M-120 -50 L-420 -50", "none", "#2a1c14", 8) + path("M-440 -60 L-90 -60 L-100 -120 L-380 -140 Q-440 -130 -440 -60 Z", "#4a2a24") + path("M-460 -10 Q-400 0 -90 -10", "none", "#12141e", 9)
    sl += man(-130, -100, .9, 1, coat="#2e4a8a", hair="#2a1c18", sit=True) + petr(-290, -90, .9, 1, coat="#5a4a3a", sit=True) + g(rect(-96, -380, 16, 10, "#e6bd5a") + path("M-85 -372 q0 14 -6 14", "none", "#c8a040", 4), 0, 0, 1)
    b += g(sl, 1020, 820, .62)
    b += snowfall(22, 260, .9, 0, W, 0, H) + streaks(8, 120, "#ffffff", .5, (30, 80), .2) + glow(1000, 820, 380, "#c8c8e0", .14)
    return b

def p16o():
    b = vgrad(0, 0, W, 900, "#0c1426", "#34425e", "#6a7a98")
    b += moon(1280, 150, 40, "#e8eef8")
    b += ell(800, 700, 1200, 200, "#dfe6f0", op(.5))
    b += path("M0 640 C300 600 600 640 900 620 C1200 600 1400 640 1600 620 L1600 900 L0 900 Z", "#cfd8e6") + path("M0 760 C400 720 900 760 1600 720 L1600 900 L0 900 Z", "#a8b6cc")
    b += rect(420, 340, 760, 330, "#1c1820") + logs(420, 340, 760, 330, "#3a2e26", 7, 46) + rect(420, 340, 760, 330, "#0a0c18", 0, op(.35))
    b += path("M380 348 L800 190 L1220 348 Z", "#2a2630") + path("M370 350 L800 180 L1230 350 L1200 380 L800 232 L400 380 Z", "#e8eef6") + rect(560, 150, 40, 70, "#1c1820")
    for x, lit in ((520, False), (800, True), (1000, False)):
        b += rect(x, 440, 110, 110, "#ffc873" if lit else "#14182a") + (glow(x + 55, 495, 240, "#ffc873", .5) if lit else "") + line(x + 55, 440, x + 55, 550, "#2a1a14", 6) + line(x, 495, x + 110, 495, "#2a1a14", 6)
        b += rect(x - 26, 440, 24, 110, "#3a2a22") + path(f"M{x+110} 440 L{x+140} 460 L{x+140} 560 L{x+110} 550 Z", "#3a2a22")
    b += path("M360 690 C420 600 500 590 580 640 C640 570 760 560 860 630 C960 570 1100 580 1180 640 C1260 600 1300 640 1360 700 L1360 740 L360 740 Z", "#f2f6fb") + path("M360 690 C420 620 500 612 580 662", "none", "#aab8d0", 4, op(.7))
    b += bare(220, 700, 360, 31, "#12101a", 0.5) + bare(1380, 700, 330, 32, "#12101a", -0.5)
    b += streaks(5, 360, "#ffffff", .75, (80, 260), .12, 0, H, 0, W + 300, 3.2) + streaks(6, 120, "#e8f0ff", .5, (200, 400), .08, 0, H, 0, W + 300, 2)
    b += fog(300, 720, "#c8d4e8", .28)
    return b

def p16r():
    b = logs(0, 0, W, 700, "#6a5038", 11, 56) + rect(0, 0, W, 700, "#0c0a14", 0, op(.15))
    b += vgrad(0, 640, W, 260, "#4a3424", "#1c120c") + "".join(line(0, 700 + i * 46, W, 700 + i * 46, "#00000050", 3) for i in range(5))
    for x in (440, 940):
        b += rect(x - 12, 118, 330, 424, "#2a1a14", 4) + vgrad(x, 130, 306, 400, "#e8eef4", "#c4d0dc")
        b += "".join(ell(x + 20 + k * 50, 520, 70, 40, "#ffffff") for k in range(7)) + rect(x, 380, 306, 150, "#f4f8fc") + path(f"M{x} 520 Q{x+80} 330 {x+160} 400 T{x+306} 360 L{x+306} 530 L{x} 530 Z", "#ffffff")
        b += streaks(int(x), 40, "#ffffff", .8, (30, 90), .2, 140, 380, x, x + 306, 2.5)
        b += "".join(line(x + 51 * k, 130, x + 51 * k, 530, "#2a1a14", 7) for k in range(1, 6)) + line(x, 260, x + 306, 260, "#2a1a14", 7) + line(x, 400, x + 306, 400, "#2a1a14", 7)
        b += rect(x - 26, 540, 358, 16, "#4a3424")
    b += glow(740, 330, 900, "#d8e4f4", .22) + stove(150, 700, 1.1, False)
    b += ottoman(1470, 740, 230, "#4a2a40")
    b += armchair(790, 810, 1.1, "#5a3a2a", -1) if False else ""
    b += g(rect(-60, -280, 20, 190, "#4a3424", 6) + rect(-60, -110, 190, 30, "#5a3a2a", 12) + rect(-62, -200, 30, 120, "#6a4a38", 12) + rect(-40, -140, 160, 64, "#6a4a38", 14) + rect(-60, -80, 14, 80, "#3a2216") + rect(104, -80, 14, 80, "#3a2216"), 780, 800, 1.35)
    b += petr(820, 800, 1.1, 1, coat="#5a5a6e", hair="#2a1c18", sit=True, tilt=8, arm=[(26, 70), (66, 90)], arm2=[(26, 66), (60, 86)])
    b += rect(850, 800 - 100 * 1.1 - 36, 70, 52, "#efe6d2", 3) + line(850, 800 - 100 * 1.1 - 36, 920, 800 - 100 * 1.1 - 36, "#3a2216", 3) if False else ""
    b += g(rect(-34, -50, 68, 50, "#efe6d2", 3) + line(0, -50, 0, 0, "#a89878", 3) + path("M-34 -50 L0 -60 L34 -50", "#d8ccb0"), 880, 800 - 100 * 1.1 - 20 + 0, 1.0, 1)
    # small table with the unlit lamp
    b += rect(1090, 640, 200, 16, "#4a2e1c", 4) + rect(1100, 656, 14, 150, "#3a2216") + rect(1266, 656, 14, 150, "#3a2216") + lamp(1190, 640, .9, "#8a5030", False)
    b += "".join(f for f in ())
    return b

def p16t():
    b = rect(0, 0, W, H, "#06080e")
    b += logs(0, 0, W, 700, "#2a2420", 13, 56) + rect(0, 0, W, 700, "#05060c", 0, op(.4)) + vgrad(0, 680, W, 220, "#0a0a0e", "#040406")
    # shutters with grey chinks
    b += rect(160, 120, 300, 380, "#0c0e14") + "".join(rect(160 + k * 100, 120, 6, 380, "#8a96aa", 0, op(.35)) for k in (0, 1, 2, 3)) + rect(160, 200, 300, 4, "#8a96aa", 0, op(.25)) + rect(158, 118, 304, 6, "#1c1a20")
    b += "".join(rect(166 + k * 100, 120, 3, 380, "#c8d4e4", 0, op(.4)) for k in (1, 2))
    b += glow(310, 300, 240, "#8a96aa", .08)
    # ottoman, quilt, two sleepers (low relief)
    b += rect(520, 640, 900, 60, "#14100e", 6) + rect(500, 560, 30, 140, "#14100e", 6) + path("M560 640 C600 520 780 500 900 520 C1060 500 1200 540 1380 640 Z", "#3a2230") + path("M560 640 C600 560 780 520 900 540", "none", "#8a96aa", 3, op(.25))
    b += ell(630, 590, 70, 30, "#3a4258") + circ(660, 560, 30, "#4a4650") + circ(715, 568, 24, "#3e3c48") + path("M644 540 q16 -14 30 0 M700 550 q14 -12 26 0", "none", "#0a0808", 12)
    b += path("M630 580 Q660 600 690 590", "none", "#3a3a4c", 5, op(.5))
    # cigarette glow
    b += glow(820, 520, 150, "#ff7a2a", .45) + circ(820, 520, 6, "#ff9a3a") + circ(820, 520, 3, "#ffe8a0") + line(780, 530, 818, 521, "#d8d0c0", 5)
    b += ell(850, 470, 30, 14, "#ffffff", op(.07)) + ell(880, 420, 40, 18, "#ffffff", op(.05))
    b += glow(730, 560, 360, "#ff7a2a", .14)
    return b

def p16v():
    b = logs(0, 0, W, 720, "#5a4230", 15, 58) + rect(0, 0, W, 720, "#0a0608", 0, op(.35))
    b += vgrad(0, 700, W, 200, "#4a3220", "#1a100a") + "".join(rect(0, 720 + i * 44, W, 3, "#00000060") for i in range(5))
    b += rect(250, 200, 160, 480, "#1e1410") + rect(256, 210, 148, 470, "#2a1c14", 4)
    # the tall window with the bright yard
    wx, wy, ww, wh = 900, 90, 400, 560
    b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#2a1a14", 4) + vgrad(wx, wy, ww, wh, "#dce8f4", "#f4f8fc")
    b += rect(wx, wy + 330, ww, 230, "#f0f4fa") + path(f"M{wx} {wy+360} Q{wx+120} {wy+320} {wx+220} {wy+350} T{wx+ww} {wy+330} L{wx+ww} {wy+wh} L{wx} {wy+wh} Z", "#ffffff")
    b += rect(wx + 40, wy + 250, 150, 90, "#5a5248") + path(f"M{wx+30} {wy+254} L{wx+115} {wy+200} L{wx+200} {wy+254} Z", "#8a8a8a") + bare(wx + 300, wy + 360, 190, 41, "#3a3430") + ell(wx + 112, wy + 200, 100, 8, "#ffffff", op(.9))
    b += "".join(line(wx + ww / 3 * k, wy, wx + ww / 3 * k, wy + wh, "#2a1a14", 9) for k in (1, 2)) + line(wx, wy + 190, wx + ww, wy + 190, "#2a1a14", 9) + line(wx, wy + 380, wx + ww, wy + 380, "#2a1a14", 9) + rect(wx - 30, wy + wh + 18, ww + 60, 16, "#3a261c")
    b += glow(wx + ww / 2, wy + wh / 2, 800, "#dce8f4", .3) + path(f"M{wx} {wy+wh+30} L{wx+ww} {wy+wh+30} L{wx+ww+260} 900 L{wx-380} 900 Z", "#cfd8e4", e=op(.1))
    # chest and girl
    b += rect(700, 640, 520, 150, "#5a3a22", 8) + rect(700, 640, 520, 18, "#7a5232", 6) + rect(690, 700, 540, 10, "#2a1a10") + rect(960, 676, 22, 30, "#c8a040", 3) + "".join(rect(x, 650, 8, 140, "#2a1a10") for x in (740, 1170))
    b += woman(830, 790, 1.25, 1, dress="#6a4a32", hair="#f2f0ea", style="scarf", sit=True, arm=[(14, 56), (26, 90)], arm2=[(-4, 56), (6, 92)], tilt=4)
    b += rect(0, 0, W, H, "#0a0608", 0, op(.0)) + glow(1000, 450, 500, "#e8f0fc", .15)
    return b

def p16x():
    b = vgrad(0, 0, W, 620, "#122040", "#5a7098") + moon(1220, 170, 58, "#f0f0e0")
    b += ell(500, 150, 420, 50, "#7a8ca8", op(.5)) + ell(1000, 300, 500, 40, "#8a9cb8", op(.45)) + ell(260, 360, 360, 30, "#7a8ca8", op(.4))
    b += "".join(circ(R(i).uniform(0, W), R(i + 70).uniform(0, 300), 1.8, "#f4efd8", op(.6)) for i in range(30))
    b += vgrad(0, 600, W, 300, "#202a2a", "#0a0e0e") + hill(610, "#1a2220", 17, 10)
    # manor with a lit golden window
    b += rect(40, 400, 540, 240, "#12161c") + path("M20 404 L310 300 L600 404 Z", "#0a0c12") + rect(380, 480, 110, 100, "#ffc060") + glow(435, 530, 340, "#ffb040", .6) + line(435, 480, 435, 580, "#12161c", 6) + line(380, 530, 490, 530, "#12161c", 6) + rect(120, 480, 90, 100, "#1c2230")
    # bare trees tossing in the wind
    for k, (x, h, l) in enumerate(((700, 520, .3), (880, 560, -.25), (1040, 480, .35), (1340, 540, -.3), (1520, 460, .28), (620, 400, -.2))):
        b += bare(x, 700 + (k % 2) * 30, h, 90 + k, "#0a0c10", l)
    # pit among young firs, dogs around
    b += ell(1010, 790, 190, 44, "#030304") + ell(1010, 780, 150, 32, "#000")
    for x, h in ((780, 220), (860, 160), (1180, 200), (1260, 250), (1330, 160), (720, 150)):
        b += fir(x, 800 + (x % 3) * 12, h, "#0a1812", "#10241a", .3)
    for x, y, s_, f in ((860, 810, .5, 1), (910, 850, .55, 1), (1130, 850, .55, -1), (1180, 810, .5, -1), (1010, 872, .6, 1), (950, 760, .4, 1)):
        b += dog(x, y, s_, f, "#2a2018")
    b += streaks(2, 20, "#c8d4e8", .12, (30, 80), .02, 100, 600)
    return b

def p16y():
    b = rect(0, 0, W, H, "#080c18")
    b += logs(0, 0, W, 700, "#1e2430", 19, 58) + rect(0, 0, W, 700, "#05080f", 0, op(.4)) + vgrad(0, 690, W, 210, "#10151f", "#05070c")
    # moonlit window on the wall and its pale square on the floor
    b += rect(140, 110, 320, 380, "#0a1020") + vgrad(150, 120, 300, 360, "#5a76a8", "#a8bcdc") + line(300, 120, 300, 480, "#0a1020", 10) + line(150, 300, 450, 300, "#0a1020", 10) + circ(380, 190, 24, "#f0f0e0") + glow(380, 190, 100, "#d8e0f0", .5)
    b += path("M280 700 L650 700 L820 880 L90 880 Z", "#6a82b4", e=op(.3)) + path("M300 704 L640 704 L790 874 L130 874 Z", "none", "#10151f", 6, op(.5)) + line(470, 704, 470, 874, "#10151f", 6) + line(210, 790, 730, 790, "#10151f", 6)
    b += ottoman(1000, 700, 700, "#3a2234") + rect(720, 520, 120, 30, "#2a2a40", 10)
    # two figures from behind
    b += path("M880 640 C870 520 890 440 960 430 C1030 440 1050 520 1040 640 Z", "#6a7898") + path("M880 560 Q960 590 1040 560", "none", "#4a5878", 5) + circ(960, 396, 40, "#12141c") + path("M926 410 Q960 450 996 410", "#12141c")
    b += rect(930, 430, 60, 12, "#9aa8c4", 0, op(.5))
    b += path("M1040 650 C1040 560 1060 520 1110 520 C1150 530 1160 600 1140 650 Z", "#8a96b4") + path("M1040 580 Q1090 610 1140 585", "none", "#5a6888", 4) + circ(1086, 496, 28, "#2a1c1c") + path("M1064 508 Q1086 540 1110 506", "#2a1c1c")
    b += circ(1030, 480, 0, "none") + line(1010, 470, 1030, 490, "#8a96b4", 0)
    b += glow(960, 460, 380, "#7a96c8", .12)
    return b

PICS = {"15a_moscow_flat_door": p15a, "15c_tea_table_blush": p15c, "15e_kursk_station_cart": p15e, "15g_station_in_sun_rain": p15g,
        "15h_dacha_yard_croquet": p15h, "15i_cherries_on_balcony": p15i, "15k_swing_at_dusk": p15k, "15l_starry_yard_night": p15l, "15m_fir_avenue_night": p15m,
        "16a_kazakova_manor": p16a, "16c_candle_on_the_wall": p16c, "16f_tarantass_step": p16f, "16g_samovar_on_porch": p16g, "16i_gig_in_the_fog": p16i,
        "16k_fog_road_at_night": p16k, "16m_first_snow_village": p16m, "16n_moscow_in_snow": p16n, "16o_house_in_the_blizzard": p16o,
        "16r_study_by_day_snow": p16r, "16t_dark_room_after_candle": p16t, "16v_girl_waiting_on_the_chest": p16v, "16x_february_night_dogs": p16x, "16y_two_on_the_ottoman": p16y}
FX = {"16c_candle_on_the_wall": "flicker", "16n_moscow_in_snow": "snow", "16o_house_in_the_blizzard": "snow"}
