import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *
_rect = artlib.rect
def rect(x, y, w, h, f, rx=0, e=""):
    if isinstance(rx, str): rx, e = 0, rx
    return _rect(x, y, w, h, f, rx, e)
_path = artlib.path
def path(d, f="none", s=None, w=0, e=""):
    if isinstance(s, str) and s.startswith('opacity'): s, e = None, s
    return _path(d, f, s, w, e)

def moon(x, y, r=46, col="#f4ecc8"):
    return glow(x, y, r * 5, "#dfe6f4", .35) + circ(x, y, r, col)

def sheaf(x, y, s=1.0):
    b = ""
    for dx in (-16, -8, 0, 8, 16):
        b += path(f"M{dx*.5} 0 L{dx*1.6} -86", "none", "#c8a04c", 7)
    b += path("M-16 -46 L16 -46", "none", "#7a5a2c", 5) + "".join(path(f"M{d} -86 l{d*.3:.0f} -14", "none", "#b88a3c", 4) for d in (-26, -14, 0, 14, 26))
    return g(b, x, y, s)

def stand(x, y, s, col="#b99440"):
    return g(path("M-30 0 L-20 -90 L0 -110 L20 -90 L30 0 Z", col) + line(-20, -50, 20, -50, "#7a5a2c", 4), x, y, s)

def scythe(x, y, s=1.0, flip=1):
    return g(path("M0 0 L-26 -150", "none", "#6a4a2c", 6) + path("M-30 -146 C-80 -150 -110 -120 -128 -86 C-100 -112 -70 -130 -30 -136 Z", "#d6dde4"), x, y, s, flip)

def willows(xs, base, h, seed, col=("#3f6a38", "#5b8a44", "#34562e")):
    r = R(seed); b = ""
    for x in xs:
        b += path(f"M{x-12} {base} L{x-4} {base-h*.6:.0f} L{x+8} {base-h*.6:.0f} L{x+14} {base} Z", "#3a2a1e")
        for k in range(14):
            a = r.uniform(-1, 1)
            x0 = x + a * h * .25
            b += path(f"M{x:.0f} {base-h*.6:.0f} C{x+a*h*.3:.0f} {base-h*.95:.0f} {x0+a*30:.0f} {base-h*.85:.0f} {x0+a*40:.0f} {base-h*.2:.0f}", "none", r.choice(col), r.uniform(5, 10), op(.9))
        for k in range(10):
            b += ell(x + r.uniform(-.3, .3) * h, base - h * .8 + r.uniform(-.1, .12) * h, r.uniform(30, 60), r.uniform(18, 30), r.choice(col), op(.9))
    return b

def hut(x, y, s=1.0, wall_="#7a6244", roof="#a89258", lit=True):
    b = rect(-120, -110, 240, 110, wall_) + path("M-146 -108 L-100 -176 L100 -176 L146 -108 Z", roof)
    b += rect(-80, -86, 40, 40, "#ffc873" if lit else "#3a3040") + rect(30, -86, 40, 40, "#ffc873" if lit else "#3a3040") + rect(-12, -70, 26, 70, "#3a2a20")
    return g(b, x, y, s)

def bent(inner, x, y, ang):
    return f'<g transform="rotate({ang} {x} {y-120})">{inner}</g>'

def window_frame(x, y, w, h, inner):
    return rect(x - 12, y - 12, w + 24, h + 24, "#2a1a14", 4) + inner + line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 8) + line(x, y + h / 2, x + w, y + h / 2, "#2a1a14", 6)

# ------------------------------------------------------------ 1 June pond
def june_pond():
    b = vgrad(0, 0, W, 520, "#8cc4e4", "#d8ecf0") + hill(440, "#6f9a5a", 3, 20) + hill(480, "#4f8044", 4, 18)
    b += vgrad(0, 540, W, 360, "#7fb3b0", "#3f7a80")
    for i in range(18):
        r = R(i); y = 560 + i * 18; b += path(f"M{r.uniform(0,1400):.0f} {y} q40 -6 90 0", "none", "#d8f0f0", 3, op(.4))
    b += rect(0, 700, 560, 200, "#4d7a3c") + tufts(5, 700, 890, 30, "#3a6030", 560)
    b += willows([140, 400, 1280, 1500], 700, 380, 7)
    b += g(house_small(), 1130, 520, 1)
    for x, y in ((800, 640), (700, 720), (900, 700)): b += ell(x, y, 22, 7, "#e8f4e8", op(.5))
    b += alexei_youth(300, 790, 1.5, 1, arm=[(30, 30), (60, 70)])
    b += circ(246, 800, 7, "#f6f0e0") + circ(240, 760, 6, "#e86a7a") + circ(342, 775, 6, "#e86a7a")
    for x, y in ((220, 700), (480, 680), (90, 760)): b += circ(x, y, 8, "#f4d4dc") + circ(x + 12, y + 6, 8, "#e8a0b4")
    b += glow(1300, 80, 300, "#fff2b0", .5)
    return b

def house_small():
    return rect(-140, -90, 280, 90, "#d9cdb0") + path("M-160 -88 L-100 -150 L100 -150 L160 -88 Z", "#6a8a58") + "".join(rect(dx, -70, 26, 40, "#4a5a68") for dx in (-110, -50, 20, 80))

# ------------------------------------------------------------ 2 night room, candles
def night_candles():
    b = vgrad(0, 0, W, H, "#1c1a2c", "#2c2430") + wall("#3a2c34", "#46343c", "#2a1a14", 660)
    b += window_frame(980, 140, 380, 360, vgrad(980, 140, 380, 360, "#0e1a3a", "#243a6a") + moon(1160, 260, 40) + willows([1050], 500, 200, 3, ("#16301e", "#1c3a26", "#12281a")) + rect(980, 440, 380, 60, "#12281a"))
    b += rect(980, 120, 380, 10, "#00000000")
    b += g(rect(-260, -30, 520, 30, "#4a2e1c") + rect(-250, 0, 24, 160, "#2a1a14") + rect(226, 0, 24, 160, "#2a1a14"), 470, 620, 1)
    b += rect(250, 560, 440, 40, "#4a2e1c") + rect(260, 600, 24, 160, "#2a1a14") + rect(660, 600, 24, 160, "#2a1a14")
    b += alexei_youth(450, 800, 1.5, 1, sit=True, seat=None) if False else ""
    b += rect(300, 520, 300, 12, "#e8dfc8", op(.9)) + rect(340, 506, 80, 8, "#f2ead6") + rect(470, 504, 100, 12, "#d8c8a0")
    b += rect(370, 640, 130, 14, "#3a2414") + rect(374, 654, 12, 110, "#2a1a10") + rect(480, 654, 12, 110, "#2a1a10") + rect(330, 520, 14, 130, "#3a2414")
    b += alexei_youth(430, 720, 1.5, 1, sit=True, arm=[(30, 40), (70, 60)])
    b += candle(620, 560, 1.4) + candle(300, 560, 1.0)
    b += glow(520, 520, 460, "#ffc873", .35)
    for i in range(7): b += rect(60 + i * 20, 90, 14, 330, "#2a1a2c", op(.5)) if False else ""
    return b

# ------------------------------------------------------------ 3 laundry on the dam
def laundry_dam():
    b = vgrad(0, 0, W, 460, "#8ec4ea", "#e6f2ee") + hill(400, "#7aa45a", 9, 18) + willows([200, 1380], 470, 360, 5)
    b += vgrad(0, 440, W, 200, "#6aaeb0", "#3e7e88")
    b += path("M0 560 L1600 520 L1600 640 L0 660 Z", "#6a4a2c") + path("M0 520 L1600 480 L1600 540 L0 570 Z", "#8a6a3c") + tufts(4, 500, 520, 40, "#58803a")
    b += rect(0, 640, W, 260, "#4f8044") + tufts(7, 650, 880, 90, "#3a6030") + ell(700, 640, 140, 30, "#8a8a84") + ell(700, 628, 110, 20, "#a4a49c")
    for i, x in enumerate((420, 590, 760, 930)):
        yy = 745 + (i % 2) * 22
        b += bent(baba(x, yy, 1.05, 1 if i < 2 else -1), x, yy, 24 if i < 2 else -24)
    b += alexei_youth(1300, 800, 1.3, -1)
    for i in range(10): b += ell(540 + i * 55, 650 + (i % 3) * 8, 20, 6, "#d8f0f0", op(.4))
    return b

# ------------------------------------------------------------ 4 Asya, croquet
def croquet():
    b = vgrad(0, 0, W, 420, "#9ccbec", "#f2ecd0") + hill(380, "#6f9a5a", 2, 16)
    b += tree(160, 560, 520, seed=4) + tree(1450, 560, 480, seed=5) + g(house_small(), 800, 470, 1.4)
    b += rect(0, 520, W, 380, "#6a9a48") + tufts(3, 540, 890, 100, "#4f8038")
    for i, x in enumerate((500, 760, 1060)):
        b += rect(x, 740 - i * 20, 6, -30, "#f4f0e0") if False else ""
    for x, y in ((460, 790), (760, 760), (1080, 790)):
        b += line(x - 30, y, x - 30, y - 40, "#f2f0e0", 4) + line(x + 30, y, x + 30, y - 40, "#f2f0e0", 4) + line(x - 30, y - 40, x + 30, y - 40, "#f2f0e0", 4) + path(f"M{x-30} {y-40} L{x+30} {y-40}", "none", "#c43a3a", 4)
    b += circ(560, 820, 14, "#c43a3a") + circ(900, 790, 14, "#3a6ac4")
    b += alexei_youth(430, 830, 1.45, 1, arm=[(30, 40), (60, 70)])
    b += g(rect(-4, -4, 8, 90, "#6a4a2c", 2) + rect(-24, -10, 48, 22, "#8a5a30"), 540, 840, 1) if False else ""
    b += woman(1000, 830, 1.5, -1, dress="#e8d8c8", hair="#5a3a24", style="bun", arm=[(-30, 40), (-60, 70)])
    b += line(1040, 830, 1070, 700, "#6a4a2c", 8) + rect(1050, 690, 40, 20, "#8a5a30")
    b += horse(1440, 760, .55, -1, "#5a3a24") if False else ""
    b += glow(1400, 120, 300, "#fff2b0", .4)
    return b

# ------------------------------------------------------------ 5 mowing
def mowing():
    b = vgrad(0, 0, W, 460, "#7fb2d8", "#e8f0ec") + glow(1200, 100, 340, "#fff6c0", .6) + circ(1200, 100, 60, "#fffbe0")
    b += rect(0, 400, W, 500, "#d8b860") + hill(400, "#c8a850", 6, 14)
    b += vgrad(0, 400, W, 500, "#e0c068", "#b89040")
    r = R(2)
    for i in range(160):
        x = r.uniform(0, W); y = r.uniform(410, 700) ; hh = 40 + (y - 400) * .2
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-6,6):.0f} {-hh/2:.0f} {r.uniform(-14,14):.0f} {-hh:.0f}", "none", r.choice(["#e8cc78", "#d0a850", "#c4963c"]), 3)
    for k in range(5):
        y = 640 + k * 50
        b += path(f"M0 {y} L1600 {y-10}", "none", "#c4a048", 14, op(.7))
    b += rect(0, 680, 1600, 260, "#c8a450", op(.0))
    b += tufts(3, 730, 890, 120, "#8a6a2c")
    for i, x in enumerate((1160, 1010, 860, 710, 560)):
        yy = 640 + i * 38; sc = .75 + i * .1
        b += scythe(x - 40 * sc, yy, sc * 1.1, 1)
        b += bent(peasant(x, yy, sc, -1, arm=[(-30, 50), (-60, 70)]), x, yy, -22)
    b += stand(260, 830, 1.2) + stand(1400, 700, .8)
    b += alexei_youth(380, 880, 1.2, 1, sit=True, coat="#7a6a50")
    b += ell(330, 872, 60, 10, "#a8803a") if False else ""
    return b

# ------------------------------------------------------------ 6 threshing barn, grey September
def threshing():
    b = vgrad(0, 0, W, H, "#6a6a70", "#8a8a88") + rect(0, 0, W, 360, "#4a4038")
    b += path("M0 0 L0 520 L240 320 L240 0 Z", "#3a3028") + path("M1600 0 L1600 520 L1360 320 L1360 0 Z", "#3a3028")
    b += rect(240, 0, 1120, 330, "#1a1410") + rect(0, 520, W, 380, "#7a6a50")
    b += vgrad(240, 0, 1120, 330, "#2a2018", "#5a4a36")
    # machine
    b += rect(560, 400, 460, 200, "#4a3a2c", 6) + rect(600, 440, 380, 100, "#7a5a34", 4) + circ(660, 620, 56, "#2a2420") + circ(920, 620, 56, "#2a2420") + circ(660, 620, 24, "#6a5a48") + circ(920, 620, 24, "#6a5a48")
    b += path("M1010 430 C1100 380 1160 340 1220 260", "none", "#3a3028", 40)
    for i in range(14):
        r = R(i); b += ell(1200 + r.uniform(-120, 120) + i * 8, 240 - i * 14, 70 + i * 6, 34 + i * 3, "#9a9690", op(.35))
    b += path("M300 700 C500 680 900 690 1300 700 L1300 900 L300 900 Z", "#c8a850", op(.7))
    for i, x in enumerate((380, 470, 1060, 1160)):
        yy = 840 - (i % 2) * 40
        b += bent(baba(x, yy, 1.0, 1 if i < 2 else -1), x, yy, 18 if i < 2 else -18)
    for i, x in enumerate((700, 800, 900)):
        b += rect(x - 30, 650, 60, 40, "#c8a850") if False else ""
    b += alexei_youth(780, 870, 1.3, 1, coat="#7a6a50")
    b += rect(0, 0, W, H, "#2a2a30", op(.12))
    return b

# ------------------------------------------------------------ 7 night gallop
def gallop():
    b = vgrad(0, 0, W, 560, "#1a1a24", "#4a3a3e") + path("M0 520 C400 490 900 530 1600 500 L1600 900 L0 900 Z", "#241e20")
    b += rect(0, 540, W, 360, "#2a2422") + path("M-100 900 C500 700 900 620 1700 560 L1700 640 C1000 700 600 780 100 900 Z", "#4a3c34")
    r = R(8)
    for i in range(40):
        x = r.uniform(0, W); y = r.uniform(130, 440); b += line(x, y, x + r.uniform(60, 170), y + r.uniform(-4, 4), "#6a5a5a", 4, op(.15))
    b += glow(1400, 480, 300, "#c88a4a", .3)
    for k, x in enumerate((1230, 1330, 1440, 1520)):
        b += rect(x, 500 - k % 2 * 14, 70, 40, "#120c10") + path(f"M{x-6} {500-k%2*14} L{x+35} {470-k%2*14} L{x+76} {500-k%2*14} Z", "#120c10") + rect(x + 20, 512 - k % 2 * 14, 14, 14, "#ffc873")
    b += horse(780, 790, 1.15, 1, "#2a1a14")
    b += alexei_youth(780, 560, 1.2, 1, sit=True, arm=[(40, 30), (70, 70)], coat="#4a3a2c") if False else ""
    b += man(790, 600, 1.1, 1, coat="#4a3a2c", hair=BROWN, moust="#4a3020", sit=True, seat=None, arm=[(30, 30), (60, 60)]) if False else ""
    b += alexei_youth(790, 725, 1.15, 1, sit=True, seat=None, arm=[(40, 30), (80, 40)])
    for i in range(14): b += line(100 + i * 110, 700 + (i % 3) * 40, 40 + i * 110, 700 + (i % 3) * 40, "#8a7a74", 3, op(.25))
    return b

# ------------------------------------------------------------ 8 inn parlor at night
def inn_night():
    b = wall("#4a3a30", "#54443a", "#2a1a14", 640)
    # kiot in the corner
    b += rect(1020, 80, 420, 560, "#1a1210", 6) + rect(1040, 100, 380, 520, "#2a1a14", 4)
    for i in range(3):
        for j in range(3):
            b += rect(1060 + j * 120, 130 + i * 160, 100, 140, "#d4a840", 3) + rect(1068 + j * 120, 138 + i * 160, 84, 124, "#8a2a2a" if (i + j) % 2 else "#2a4a6a", 2) + circ(1110 + j * 120, 180 + i * 160, 20, "#f0d090")
    b += glow(1230, 100, 200, "#d02a2a", .55) + circ(1230, 90, 14, "#e84a3a") + line(1230, 20, 1230, 76, "#6a4a2c", 3)
    b += rug(560, 760, 460, "#4a2a30")
    b += g(rect(-200, -90, 400, 90, "#4a2e1c") + rect(-210, -200, 20, 200, "#4a2e1c") + rect(-190, -170, 380, 20, "#5a3a24"), 340, 600, 1)
    b += g(rect(-60, -50, 120, 50, "#7a5a3a"), 760, 840, 1) + rect(700, 800, 220, 22, "#8a8a82", op(.6))
    for x in (500, 860): b += ell(x, 830, 130, 30, "#a89a82") + path(f"M{x-130} 830 q130 -80 260 0", "#9a8a72")
    b += alexei_youth(330, 615, 1.3, 1, sit=True, seat=None, arm=[(30, 40), (40, 70)])
    b += ell(560, 560, 100, 40, "#6a5a4a", op(.0))
    b += g(rect(-5, -1, 10, 1, "#000"), 0, 0)
    b += lamp(700, 600, .0) if False else ""
    b += candle(380, 380, .8)
    b += ell(1200, 790, 100, 20, "#00000030")
    b += rect(0, 0, W, H, "#0a0610", 0, op(.2)) + glow(1230, 100, 260, "#e84a3a", .35)
    return b

# ------------------------------------------------------------ 9 Balavin's office
def balavin():
    b = wall("#7a6a54", "#84745e", "#3a2a1e", 650)
    b += rect(60, 80, 300, 440, "#3a2a1e", 4)
    for k in range(4): b += rect(70, 90 + k * 108, 280, 98, "#4a3a2c") + "".join(rect(80 + j * 28, 98 + k * 108, 20, 80, c) for j, c in zip(range(9), ["#6a2a2a", "#2a4a6a", "#8a7a3a", "#3a5a3a"] * 3))
    b += rect(560, 120, 170, 260, "#3a2a1e", 4) + rect(572, 132, 146, 236, "#c8d8e0", 2) + rect(572, 132, 146, 90, "#a0b0b8", 2)
    b += rect(1100, 80, 20, 80, "#00000000")
    b += rect(800, 620, 130, 14, "#2a180e") + rect(930, 520, 14, 130, "#2a180e") + man(880, 700, 1.3, -1, coat="#52523c", hair="#e0d8b8", moust="#c8b060", sit=True, seat=None)
    b += g(rect(-300, 0, 600, 36, "#3a2418") + rect(-300, 36, 600, 200, "#2a180e"), 820, 560, 1)
    b += rect(560, 540, 520, 8, "#1a3a2a") if False else ""
    b += rect(580, 548, 480, 12, "#3a5a40", op(.0))
    # sacks of grain on desk
    b += g(path("M-40 0 C-50 -40 -30 -70 -10 -76 C10 -70 30 -40 20 0 Z", "#cdbf9a") + ell(-10, -76, 12, 6, "#8a7a54"), 740, 570, .8) + g(path("M-40 0 C-50 -40 -30 -70 -10 -76 C10 -70 30 -40 20 0 Z", "#cdbf9a"), 820, 570, .7)
    b += ell(700, 562, 60, 8, "#c8a850") + ell(700, 554, 30, 10, "#d8b860")
    b += alexei_youth(430, 820, 1.55, 1, coat="#6a5a42", arm=[(30, 40), (50, 70)])
    b += lamp(1250, 560, .9, "#3a7a4a") + g(rect(-80, 0, 160, 10, "#2a180e") + rect(-8, 10, 16, 150, "#2a180e"), 1250, 560, 1)
    b += glow(1250, 450, 340, "#ffe0a0", .35)
    return b

# ------------------------------------------------------------ 10 winter village
def winter_village():
    b = vgrad(0, 0, W, 520, "#a8b4c4", "#e4e8ec") + hill(480, "#e4ecf0", 3, 14) + hill(540, "#f2f6f8", 4, 12)
    b += rect(0, 600, W, 300, "#eef2f6") + tufts(2, 640, 880, 30, "#c8d4de")
    b += path("M-60 880 C400 720 900 680 1700 600 L1700 690 C1000 770 500 840 100 920 Z", "#d4dce4")
    b += tree(120, 640, 400, "#3a2a22", ("#e4ecf0", "#d4dce8", "#f0f4f6"), 2) + tree(1480, 650, 440, "#3a2a22", ("#e4ecf0", "#d4dce8", "#f0f4f6"), 3)
    b += house(800, 640, 1.9, "#c8bca0", "#6a5a50", True)
    b += ell(800, 650, 380, 40, "#f4f8fa", op(.9))
    b += hut(250, 700, 1.0, "#6a5a44", "#d8d8d4", True) + hut(1330, 720, .9, "#6a5a44", "#d8d8d4", True)
    for x in (360, 700, 930, 1200): b += ell(x, 700 + (x % 3) * 20, 90, 24, "#f4f8fa")
    b += glow(800, 520, 300, "#ffc873", .25)
    b += alexei_youth(1000, 820, 1.2, -1, coat="#4a3a30")
    b += ell(1000, 830, 60, 10, "#c8d2dc", op(.8))
    r = R(11)
    for i in range(110): b += circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 4), "#fff", op(.55))
    b += rect(0, 0, W, H, "#6a5a7a", op(.18))
    return b

# ------------------------------------------------------------ 11 the stove glowing in the dark hall
def stove():
    b = rect(0, 0, W, H, "#0e0a0c") + rect(0, 620, W, 280, "#1a1012")
    b += rect(540, 220, 520, 420, "#3a2220", 10) + path("M520 220 L1080 220 L1000 150 L600 150 Z", "#2a1a18")
    b += rect(680, 410, 240, 150, "#0a0605", 10) + glow(800, 490, 300, "#ff7a2a", .8) + rect(692, 420, 216, 130, "#d8501c", 8) + rect(710, 450, 180, 90, "#ffb04a", 8, op(.9))
    for i in range(7): b += circ(720 + i * 24, 520 + (i % 2) * 8, 10, "#ffe090", op(.8))
    b += line(820, 536, 1020, 700, "#2a2420", 10) + line(990, 690, 1040, 718, "#ff9a4a", 8)
    b += glow(800, 700, 520, "#ff6a2a", .35)
    b += ell(800, 740, 340, 40, "#ff7a2a", op(.18))
    b += rect(80, 80, 120, 520, "#1a1012") + rect(1380, 80, 120, 520, "#1a1012")
    b += g(rect(-60, 0, 120, 26, "#3a2a24") + rect(-50, 26, 12, 90, "#2a1a14") + rect(38, 26, 12, 90, "#2a1a14"), 300, 700, 1.2)
    for i in range(14):
        r = R(i); b += circ(780 + r.uniform(-140, 140), 400 - r.uniform(0, 180), r.uniform(2, 5), "#ffb04a", op(.7))
    # a door ajar with snow-light behind
    b += rect(1200, 220, 190, 400, "#2a1a1c") + rect(1210, 230, 170, 380, "#a8b8cc", op(.55))
    return b

# ------------------------------------------------------------ 12 May window, balcony voices
def may_window():
    b = vgrad(0, 0, W, 900, "#5a8ac0", "#dce8e8")
    for i in range(6): b += ell(180 + i * 280, 150 + (i % 3) * 70, 140, 50, "#fff", op(.85)) + ell(230 + i * 280, 130 + (i % 3) * 70, 90, 40, "#fff", op(.9))
    b += rect(0, 0, 1600, 900, "none")
    b += hill(560, "#5a9a48", 4, 20) + rect(0, 620, W, 280, "#4a8a3a") + tufts(4, 640, 890, 80, "#3a6a2c")
    for x in (260, 700, 1180, 1480): b += tree(x, 640, 420 + x % 3 * 20, seed=x % 7 + 1, leaf=("#5a9a44", "#6aaa50", "#4a8a38"))
    b += g(rect(-300, 0, 600, 20, "#9a7a4a") + "".join(rect(-280 + i * 52, -90, 12, 90, "#8a6a3a") for i in range(12)) + rect(-300, -100, 600, 14, "#8a6a3a"), 1250, 560, 1)
    b += woman(1380, 560, 1.4, -1, dress="#a8b8d8", hair="#4a3a2c", style="bun") if False else ""
    b += mother(1380, 560, .9, -1) + nikolai(1180, 560, .95, 1) + georgy(1280, 560, .95, -1)
    # window frame in the foreground
    b += rect(0, 0, 90, 900, "#4a3020") + rect(0, 0, W, 70, "#4a3020") + rect(1510, 0, 90, 900, "#4a3020") + rect(0, 760, W, 140, "#5a3c28")
    b += rect(250, 700, 500, 60, "#5a3c28") if False else ""
    b += g(rect(-190, -14, 380, 14, "#e8e0cc") + rect(-190, -40, 380, 26, "#c8c0a8") + rect(-186, -46, 190, 6, "#f4f0e0"), 400, 760, 1)
    b += rect(250, 700, 24, 40, "#00000000")
    b += alexei_youth(900, 900, 1.9, 1, sit=True, seat=None) if False else ""
    b += circ(760, 770, 18, "#d8a850") + rect(740, 770, 40, 20, "#d8a850")
    for i in range(10):
        r = R(i); b += circ(r.uniform(300, 1200), r.uniform(560, 700), 3, "#222", op(.6))
    return b

# ------------------------------------------------------------ 13 pond in the rain
def pond_rain():
    b = vgrad(0, 0, W, 520, "#46506a", "#8a94a8") + path("M600 0 C500 160 800 260 1100 220 C1300 180 1100 20 900 0 Z", "#f0f0f4", op(.0))
    for i in range(7): b += ell(300 + i * 160, 130 + (i % 3) * 50, 260, 100, "#f2f2f6", op(.7)) + ell(340 + i * 150, 200 + (i % 2) * 40, 200, 70, "#c4ccdc", op(.6))
    b += hill(470, "#4a6a50", 3, 18)
    b += vgrad(0, 500, W, 400, "#a8b8c8", "#6a7e90")
    for i in range(40):
        r = R(i); x, y = r.uniform(0, W), r.uniform(560, 880); b += ell(x, y, 22, 6, "none", f'stroke="#f0f4f8" stroke-width="2" opacity=".6"')
    b += rect(0, 700, 700, 200, "#3f6a38") + tufts(4, 710, 890, 35, "#2f5a2c", 700)
    b += willows([180, 520], 720, 420, 6, ("#4f8a42", "#6aa44c", "#3a6a34"))
    b += nikolai(1180, 700, .0) if False else ""
    b += alexei_youth(420, 840, 1.4, 1, sit=True, seat=None, arm=[(30, 40), (40, 70)], coat="#3a3a48") if False else ""
    b += alexei_youth(400, 840, 1.4, 1, sit=True, seat=None)
    b += rain(5, 200, .55)
    b += glow(1250, 150, 280, "#ffffff", .25)
    return b

ITEMS = [
 dict(name="e08_june_pond", fn=june_pond, part="3.IX", para=1, alt="A hot June day at the pond under bright willows, a young man in the grass, the manor beyond the water.", focus=[[0.5,0.55],[0.2,0.82],[0.8,0.6]], fx=None, fig=dict(caption="June at the pond", caption_ru="Июнь у пруда"), art_part=False),
 dict(name="e08_night_candles", fn=night_candles, part="3.IX", para=8, alt="A young man writing verses by candlelight at night, the moon and garden in the window.", focus=[[0.5,0.55],[0.3,0.7],[0.7,0.3]], fx="flicker", fig=None, art_part=False),
 dict(name="e08_laundry_dam", fn=laundry_dam, part="3.IX", para=9, alt="Village women with their skirts tucked up beat wet linen on a flat stone by the dam while a young man passes.", focus=[[0.5,0.6],[0.4,0.85],[0.8,0.85]], fx=None, fig=None, art_part=False),
 dict(name="e08_croquet", fn=croquet, part="3.IX", para=10, alt="A summer lawn with croquet hoops: a lively young woman and the youth playing before the neighbour's house.", focus=[[0.5,0.6],[0.3,0.85],[0.65,0.85]], fx=None, fig=None, art_part=False),
 dict(name="e08_mowing", fn=mowing, part="3.X", para=3, alt="Peasants in a line mow ripe rye under a blazing sky, while the young master sits and watches on the stubble.", focus=[[0.5,0.6],[0.2,0.95],[0.65,0.78]], fx=None, fig=dict(caption="The mowers", caption_ru="Косцы"), art_part=False),
 dict(name="e08_threshing", fn=threshing, part="3.X", para=9, alt="A grey September day in the threshing barn: the roaring machine, smoke, women raking straw and winnowing grain.", focus=[[0.5,0.55],[0.5,0.55],[0.75,0.9]], fx=None, fig=None, art_part=False),
 dict(name="e08_gallop", fn=gallop, part="3.XI", para=1, alt="A young rider gallops at dusk down a dark autumn road across the empty fields toward distant lights.", focus=[[0.5,0.7],[0.5,0.7],[0.88,0.58]], fx=None, fig=dict(caption="Riding to town at dusk", caption_ru="Вечером в город"), art_part=False),
 dict(name="e08_inn_night", fn=inn_night, part="3.XII", para=1, alt="A night in the inn parlour: a wall of golden icons under a red lamp, sleepers on the floor, a sleepless youth on a hard sofa.", focus=[[0.5,0.55],[0.8,0.3],[0.2,0.65]], fx="flicker", fig=None, art_part=False),
 dict(name="e08_balavin", fn=balavin, part="3.XII", para=5, alt="In a grain merchant's office the pale poet-merchant sits at his desk with sacks of sample grain before the nervous youth.", focus=[[0.5,0.6],[0.65,0.75],[0.28,0.9]], fx=None, fig=None, art_part=False),
 dict(name="e08_winter_village", fn=winter_village, part="3.XIII", para=3, alt="A snowy winter dusk in the village, the neighbour's manor with lit windows among drifts and a lone figure walking.", focus=[[0.5,0.6],[0.5,0.55],[0.62,0.9]], fx="snow", fig=dict(caption="Winter at the neighbour's manor", caption_ru="Зима в усадьбе"), art_part=False),
 dict(name="e08_stove", fn=stove, part="3.XIII", para=5, alt="A dark hall lit only by the red glow of a freshly stoked stove, a poker resting on the embers.", focus=[[0.5,0.55],[0.5,0.55],[0.7,0.8]], fx="flicker", fig=None, art_part=False),
 dict(name="e08_may_window", fn=may_window, part="3.XIV", para=7, alt="Through an open window a bright May garden and the balcony where the family sits, a school book on the sill.", focus=[[0.5,0.55],[0.78,0.6],[0.3,0.85]], fx=None, fig=None, art_part=False),
 dict(name="e08_pond_rain", fn=pond_rain, part="3.XIV", para=17, alt="A youth sits alone under willows at the pond as a spring shower strikes the silver water.", focus=[[0.5,0.6],[0.25,0.8],[0.7,0.6]], fx="rain", fig=None, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e08.json", "w"), ensure_ascii=False, indent=1)
