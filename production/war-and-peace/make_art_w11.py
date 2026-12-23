import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def fire(x, y, s=1.0, big=1.0):
    b = glow(x, y - 40 * s, 360 * s * big, "#ff9a3a", .55)
    b += ell(x, y, 54 * s, 12 * s, "#2a1a14")
    b += line(x - 50 * s, y - 2, x + 50 * s, y - 14 * s, "#4a2c1c", 9 * s) + line(x + 50 * s, y - 2, x - 46 * s, y - 14 * s, "#3a2418", 9 * s)
    b += path(f"M{x-34*s:.0f} {y-6*s:.0f} C{x-40*s:.0f} {y-60*s:.0f} {x-8*s:.0f} {y-70*s:.0f} {x-6*s:.0f} {y-110*s:.0f} C{x+20*s:.0f} {y-70*s:.0f} {x+46*s:.0f} {y-50*s:.0f} {x+34*s:.0f} {y-6*s:.0f} Z", "#e8782c")
    b += path(f"M{x-18*s:.0f} {y-6*s:.0f} C{x-20*s:.0f} {y-36*s:.0f} {x:.0f} {y-48*s:.0f} {x+2*s:.0f} {y-70*s:.0f} C{x+16*s:.0f} {y-44*s:.0f} {x+24*s:.0f} {y-30*s:.0f} {x+18*s:.0f} {y-6*s:.0f} Z", "#ffd04a")
    return b


def stars(seed, n, ymax):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, ymax), r.uniform(1, 2.4), "#f4efe2", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))


def pine(x, base, h, col="#233a30", snow=False, seed=1):
    b = rect(x - 6, base - 30, 12, 30, "#2a1e18")
    for i in range(5):
        yy = base - 20 - i * h * .18
        w = h * .26 * (1 - i * .17)
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w:.0f} {yy:.0f} Z", col)
        if snow:
            b += path(f"M{x-w*.8:.0f} {yy-4:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w*.8:.0f} {yy-4:.0f} Q{x:.0f} {yy-h*.12:.0f} {x-w*.8:.0f} {yy-4:.0f} Z", "#eef2f4", e=op(.85))
    return b


def cart(x, y, s=1.0, flip=1, load="#6a4a34", cover=None):
    b = rect(-70, -70, 140, 36, load, 4) + ell(-44, -22, 26, 26, "#2a1e18") + ell(44, -22, 26, 26, "#2a1e18") + ell(-44, -22, 16, 16, "#6a5238") + ell(44, -22, 16, 16, "#6a5238")
    if cover:
        b += path("M-64 -70 C-50 -124 50 -124 64 -70 Z", cover)
    return g(b, x, y, s, flip)


def cannon(x, y, s=1.0, flip=1):
    b = ell(-20, -26, 30, 30, "#3a2a20") + ell(-20, -26, 18, 18, "#6a5238") + path("M-30 -52 L90 -66 L92 -42 L-30 -34 Z", "#2e2c30") + ell(92, -54, 8, 13, "#1c1a1e")
    return g(b, x, y, s, flip)


def burnt_row(x0, x1, base, seed, col="#2a2430"):
    r = R(seed)
    b = ""
    x = x0
    while x < x1:
        w, h = r.uniform(50, 110), r.uniform(50, 120)
        b += rect(x, base - h, w, h, col) + rect(x + w * .6, base - h - r.uniform(20, 60), 16, 60, col)
        for _ in range(2):
            b += rect(x + r.uniform(6, w - 22), base - h + r.uniform(8, h - 30), 14, 20, "#ff9a3a" if r.random() < .15 else "#14101a")
        x += w + r.uniform(6, 30)
    return b


def smoke(x, y, h, w, col="#6a6068", o=.55, seed=1):
    r = R(seed)
    b = ""
    for i in range(10):
        t = i / 9
        b += ell(x + r.uniform(-.3, .3) * w * t + t * w * .6, y - t * h, 26 + t * 70, 20 + t * 50, col, op(f"{o*(1-t*.6):.2f}"))
    return b


# ------------------------------------------------------------------ 1. prisoners on the Crimean bridge
def w11_01():
    b = vgrad(0, 0, W, 520, "#7d7a86", "#c4a890", "#e6c8a0") + glow(1200, 380, 360, "#ffd8a0", .5)
    b += smoke(300, 420, 300, 120, "#5a5058", .6, 3) + smoke(900, 440, 260, 100, "#5a5058", .5, 4)
    b += burnt_row(0, 1600, 470, 7, "#3a3038")
    b += rect(0, 470, W, 70, "#54484e")
    b += vgrad(0, 540, W, 360, "#6c7c88", "#3e4e5c")
    b += path("M0 560 C400 548 900 580 1600 556", "none", "#a8bcc8", 3, op(.4))
    # the bridge deck and piers
    for px in (180, 520, 860, 1200, 1540):
        b += rect(px - 30, 600, 60, 160, "#4a3c36") + rect(px - 40, 596, 80, 12, "#5a4a42")
    b += rect(0, 560, W, 46, "#6a584a") + rect(0, 556, W, 8, "#8a7664") + rect(0, 606, W, 10, "#3a2c28")
    # carts, guns, French columns crossing
    xs = 40
    kinds = ["c", "s", "s", "g", "c", "s", "s", "c", "g", "s", "c", "s", "s", "c"]
    for i, kd in enumerate(kinds):
        x = 40 + i * 118
        if kd == "c":
            b += cart(x, 560, .62, 1, "#7a5a3c", "#c8bca0" if i % 2 else None)
        elif kd == "g":
            b += cannon(x, 562, .62)
        else:
            b += soldier_fr(x, 566, .36, 1)
    # rail in front of the bridge and the foreground
    b += rect(0, 700, W, 200, "#4a3c34") + vgrad(0, 720, W, 180, "#5a4638", "#2e241e")
    b += rect(60, 640, 520, 260, "#6a4c3c") + path("M40 640 L600 640 L600 664 L40 664 Z", "#8a6a50")
    b += rect(80, 700, 40, 200, "#3a2a24")
    # prisoners watching from a half-burned wall
    for i, (x, y) in enumerate([(220, 650), (310, 650), (410, 650)]):
        b += man(x, y, .55, 1, coat=["#5a5048", "#4a4a52", "#6a5a48"][i], trousers="#2e2a30", hair="#3a2a20")
    b += pierre(500, 646, .62, 1)
    b += rect(640, 780, 900, 120, "#3a2e28") + tufts(2, 790, 890, 20, "#5a4a3a")
    b += soldier_fr(1100, 840, 1.0, -1) + man(950, 850, 1.05, 1, coat="#5a5048", trousers="#2e2a30", hair="#3a2a20", sit=False) + man(820, 856, 1.05, 1, coat="#6a5a48", trousers="#2e2a30", hair="#5a4632", beard=("#5a4632", 30))
    return b


# ------------------------------------------------------------------ 2. opener: the empty road, burned villages, Cossacks
def w11_02():
    b = vgrad(0, 0, W, 560, "#8a909a", "#a8aab0", "#cdc8b8") + glow(300, 300, 500, "#f2e8d0", .35)
    b += hill(470, "#9a9a82", 2, 18) + hill(520, "#7c8668", 4, 22)
    # burned village on the horizon
    for i, x in enumerate((960, 1030, 1110, 1190, 1280)):
        b += rect(x, 500 - (i % 3) * 8, 50, 26, "#3a3236") + rect(x + 30, 470 - (i % 2) * 8, 10, 40, "#3a3236")
    b += smoke(1060, 480, 330, 100, "#6a6870", .55, 2) + smoke(1230, 490, 260, 80, "#6a6870", .45, 5)
    b += vgrad(0, 540, W, 360, "#7a8a58", "#4a5a38") + tufts(3, 560, 880, 60, "#3a4a2c")
    # the road
    b += path("M560 900 C640 760 900 640 1010 560 L1050 560 C960 660 860 760 1000 900 Z", "#6a5a46") + path("M700 900 C720 800 920 700 1030 566", "none", "#8a7a62", 3, op(.5))
    b += path("M640 880 C700 790 880 690 990 590", "none", "#4a3c30", 4, op(.4))
    # birches
    for i, (x, base, h) in enumerate([(120, 700, 340), (260, 760, 400), (1420, 720, 380), (1530, 780, 430), (380, 620, 220)]):
        b += rect(x - 7, base - h, 14, h, "#e4dfd4") + "".join(rect(x - 7, base - h * (.15 + .17 * k), 14, 5, "#2a2624") for k in range(5))
        b += "".join(ell(x + dx, base - h + dy, 56, 30, c, op(.9)) for dx, dy, c in ((-20, 10, "#a8924a"), (24, -14, "#c0a248"), (0, 30, "#8a7a3c")))
    # abandoned cart and Cossacks, tiny
    b += cart(820, 700, .8, 1, "#6a4a34", "#b8aa90") + horse(930, 640, .26, -1, "#3a2a22")
    for i, (x, y, s) in enumerate([(780, 612, .38), (840, 590, .32), (890, 574, .28)]):
        b += horse(x, y, s * .8, 1, "#4a3224") + cossack(x + 4, y - 46 * s, s * .62, 1)
    # a crow or two
    b += "".join(path(f"M{x} {y} q10 -12 20 0 q10 -12 20 0", "none", "#2a2428", 3) for x, y in ((500, 280), (560, 330), (440, 340)))
    b += rain(5, 90, .3)
    return b


# ------------------------------------------------------------------ 3. Petya and Denisov at the watchhouse, dusk
def w11_03():
    b = vgrad(0, 0, W, 560, "#2c3a58", "#5a5a78", "#9a7a78") + stars(2, 40, 260)
    b += hill(520, "#2a3438", 3, 20) + hill(580, "#1e282c", 6, 26)
    for i, x in enumerate((60, 220, 400, 1180, 1340, 1500, 1600)):
        b += pine(x, 640 + (i % 3) * 20, 300 + (i % 4) * 40, "#1c2e28", seed=i)
    b += rect(0, 640, W, 260, "#2a2e22") + vgrad(0, 640, W, 260, "#3a3828", "#1e1c16") + tufts(3, 660, 880, 40, "#2c3420")
    # the watchhouse
    hx = 780
    b += rect(hx - 190, 440, 380, 220, "#6a4a30") + path(f"M{hx-220} 444 L{hx-120} 340 L{hx+120} 340 L{hx+220} 444 Z", "#3a3226")
    for k in range(7): b += line(hx - 190, 470 + k * 30, hx + 190, 470 + k * 30, "#4a3220", 3)
    b += rect(hx - 120, 500, 70, 60, "#ffc873") + line(hx - 85, 500, hx - 85, 560, "#4a3220", 4) + glow(hx - 85, 530, 260, "#ffc873", .5)
    b += rect(hx + 40, 520, 70, 140, "#ffc873") + glow(hx + 75, 590, 200, "#ffc873", .4) + rect(hx + 40, 520, 70, 140, "none")
    # fires in the hollow and men
    b += fire(1100, 770, .8) + fire(420, 790, .7)
    for x, y, fl in [(1030, 800, 1), (1180, 806, -1), (1130, 760, -1)]:
        b += cossack(x, y, .62, fl)
    for x, y in [(330, 810), (500, 816)]:
        b += hussar(x, y, .62, 1 if x < 420 else -1)
    # saddled horses
    for x in (1360, 1450, 250, 180):
        b += horse(x, 700, .42, 1 if x > 800 else -1, "#4a3224")
    # Denisov and Petya at the door
    b += denisov(hx + 180, 700, .9, -1) + petya(hx + 250, 700, .9, -1, sit=False)
    b += rain(8, 40, .2)
    return b


# ------------------------------------------------------------------ 4. quiet dawn at the gate, a riderless horse
def w11_04():
    b = vgrad(0, 0, W, 560, "#6a7a90", "#c4a8a0", "#f0d4a8") + glow(500, 520, 520, "#fff0c8", .6)
    b += hill(500, "#8a8a86", 3, 18) + hill(560, "#6a7466", 8, 22)
    b += rect(0, 590, W, 310, "#5a6850") + vgrad(0, 590, W, 310, "#6a7860", "#3e4a36") + tufts(5, 620, 880, 50, "#4a5a3c")
    # mist
    b += ell(800, 600, 900, 40, "#e8e4dc", op(.45)) + ell(400, 640, 600, 26, "#e8e4dc", op(.35))
    # a ruined manor and gate
    b += rect(980, 400, 460, 200, "#a8947c") + path("M960 404 L1040 330 L1380 330 L1460 404 Z", "#5a4638") + rect(1020, 460, 50, 70, "#2a2428") + rect(1150, 460, 50, 70, "#2a2428") + rect(1290, 460, 50, 70, "#3a2a2c")
    b += rect(1190, 300, 24, 60, "#8a7a68") + smoke(1202, 300, 160, 40, "#cfc8c0", .5, 3)
    b += rect(880, 440, 22, 190, "#6a5240") + rect(1480, 440, 22, 190, "#6a5240") + rect(880, 440, 622, 12, "#6a5240")
    for x in (940, 1000, 1060, 1360, 1420):
        b += line(x, 452, x, 600, "#4a3a2c", 6)
    # birches, bare-ish autumn
    for i, (x, base, h) in enumerate([(150, 700, 380), (280, 740, 340), (1560, 720, 360)]):
        b += rect(x - 7, base - h, 14, h, "#e4dfd4") + "".join(rect(x - 7, base - h * (.12 + .16 * k), 14, 5, "#2a2624") for k in range(5))
        b += "".join(ell(x + dx, base - h + dy, 52, 28, c, op(.85)) for dx, dy, c in ((-20, 10, "#b8a050"), (24, -10, "#d0b058")))
    # the riderless horse, saddled, reins hanging, and a fur cap on the ground
    b += horse(700, 780, .95, 1, "#5a3624")
    b += path("M800 640 q20 70 -10 130", "none", "#3a2a20", 4)
    b += ell(560, 800, 34, 12, "#2a2428") + ell(560, 794, 28, 16, "#4a3a34")
    # tiny hussars far at the fence
    for x in (1100, 1180, 1260):
        b += horse(x, 640, .22, -1, "#3a2a22") + hussar(x + 2, 600, .28, -1)
    return b


# ------------------------------------------------------------------ 5. Pierre and Karataev by the fire
def w11_05():
    b = vgrad(0, 0, W, 900, "#14182a", "#22283c", "#2e2c34") + stars(4, 70, 420)
    b += hill(560, "#1c2030", 6, 20) + rect(0, 620, W, 280, "#2a2a20") + tufts(4, 640, 880, 40, "#3a3a28")
    for x, h in ((100, 360), (300, 300), (1450, 380), (1560, 300)):
        b += pine(x, 700, h, "#10202a", seed=x)
    # dim figures asleep in the back, a sentry
    b += glow(800, 700, 600, "#ff9a3a", .35)
    for x, y in ((220, 700), (420, 720), (1200, 690), (1300, 720)):
        b += ell(x, y - 18, 56, 24, "#3a3438") + circ(x + 40, y - 22, 14, "#d8b898")
    b += soldier_fr(1520, 700, .52, -1) + line(1546, 560, 1546, 690, "#3a3438", 4)
    b += rect(560, 790, 520, 20, "#2a1e18", 8)  # log
    b += fire(820, 760, 1.5, 1.3)
    b += rect(600, 800, 260, 18, "#3a2a1e", 6)
    # Karataev sits at the left of fire, talking; Pierre listens
    b += karataev(560, 792, 1.3, 1, sit=True) + pierre(1120, 796, 1.18, -1, sit=True)
    # the grey dog
    b += ell(1000, 830, 44, 20, "#6a7480") + circ(1050, 812, 20, "#6a7480") + path("M1062 796 l10 -16 l8 20 Z", "#6a7480")
    return b


# ------------------------------------------------------------------ 6. opener: the snowy retreat
def w11_06():
    b = vgrad(0, 0, W, 560, "#8a96a8", "#c8c0c4", "#f0dccc") + glow(1100, 470, 420, "#fff0d8", .55)
    b += hill(470, "#c8ccd4", 3, 14) + hill(510, "#dfe2e8", 6, 12)
    for x, h in ((60, 240), (190, 300), (320, 220), (1280, 200), (1400, 270), (1520, 330), (1180, 160), (1050, 140)):
        b += pine(x, 560 + (x % 40), h, "#2c4038", snow=True, seed=x)
    b += vgrad(0, 540, W, 360, "#e8ecf0", "#c4cdd8")
    # road with ruts
    b += path("M-40 860 C300 760 640 700 900 640 C1100 596 1300 570 1400 566 L1420 576 C1260 600 1100 650 920 720 C700 800 420 860 300 900 L-40 900 Z", "#b8b4b8")
    b += path("M60 880 C340 790 660 730 900 672 C1080 630 1260 596 1380 580", "none", "#8a8890", 3, op(.7))
    b += path("M200 890 C420 810 700 760 920 700 C1100 652 1240 620 1380 590", "none", "#8a8890", 3, op(.7))
    # straggling French column: bundled figures
    r = R(11)
    cols = ["#6a6a70", "#58585e", "#7a6c64", "#4a4a56", "#6a5a50"]
    pts = [(1300, 580, .22), (1250, 596, .24), (1190, 616, .27), (1100, 640, .3), (1010, 668, .34), (900, 704, .38), (780, 744, .44), (640, 792, .5), (480, 840, .58)]
    for i, (x, y, s) in enumerate(pts):
        b += soldier_fr(x, y, s, 1, coat=cols[i % 5], trousers="#8a8a90")
        b += path(f"M{x-14*s*2:.0f} {y-250*s:.0f} q{26*s:.0f} {-34*s:.0f} {58*s:.0f} {-2*s:.0f} L{x+28*s:.0f} {y-170*s:.0f} L{x-24*s:.0f} {y-170*s:.0f} Z", "#8a6a6a", e=op(.8))
    # abandoned cart and a gun half-buried, a fallen horse silhouette is avoided
    b += cart(1000, 720, 1.1, -1, "#4a3a30", "#8a8a90") + cannon(290, 800, .9, 1)
    b += path("M130 840 q100 -30 210 -4", "none", "#f4f6f8", 14, op(.8))
    # snowfall
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.4, 3.6), "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(150))
    return b


# ------------------------------------------------------------------ 7. the Russian bivouac, two Frenchmen at the fire
def w11_07():
    b = vgrad(0, 0, W, 900, "#0c1224", "#16203a", "#202a44") + stars(6, 110, 420)
    r = R(9)
    # frosted forest edge
    for x, h in ((60, 460), (220, 380), (420, 520), (1180, 500), (1340, 420), (1500, 540), (700, 300), (960, 320)):
        b += pine(x, 640 + (x % 30), h, "#16283a", snow=True, seed=x)
    b += glow(800, 700, 700, "#ff9a3a", .45)
    b += vgrad(0, 640, W, 260, "#c8d4e4", "#8a96aa") + path("M0 700 C500 680 1100 700 1600 690", "none", "#e8f0f8", 4, op(.5))
    b += fire(800, 800, 1.6, 1.4)
    # ring of Russian soldiers
    ring = [(430, 830, 1), (560, 850, 1), (1070, 850, -1), (1210, 830, -1), (660, 760, 1), (980, 764, -1)]
    for i, (x, y, fl) in enumerate(ring):
        b += soldier_ru(x, y, 1.0 if y > 800 else .7, fl, coat=["#4a5e3a", "#58503a", "#4a5646"][i % 3])
    # the exhausted Frenchman Rambal (left) held by two soldiers, Morel with a woman's cloak sitting by the fire
    b += soldier_fr(300, 860, 1.05, 1, coat="#3a4064", trousers="#8a8a90")
    b += man(1360, 860, 1.0, -1, coat="#9a6a78", trousers="#5a5a62", hair="#3a2c22", moust="#3a2c22")
    b += glow(800, 780, 300, "#ffd27a", .25)
    b += "".join(circ(r.uniform(0, W), r.uniform(560, 900), r.uniform(1, 2), "#ffd27a", op(f"{r.uniform(.3,.8):.2f}")) for _ in range(30))
    return b


# ------------------------------------------------------------------ 8. Pierre with Princess Marya and Natasha
def w11_08():
    b = wall("#6a4a46", "#7a5a52", "#3a251c", 700, 4)
    b += rect(0, 0, W, 700, "#4a3430", e=op(.35))
    b += frame(160, 140, 220, 280, "#4a4a56") + frame(1240, 160, 200, 260, "#4a5a50")
    b += table(780, 690, 360, 150, "#e9e2d0")
    b += candle(900, 560, 1.7) + glow(800, 500, 560, "#ffc873", .45)
    b += rect(0, 690, W, 210, "#2e1e18") + vgrad(0, 690, W, 210, "#3a251c", "#1c120e")
    b += rug(800, 800, 520, "#4a2a2c")
    # Marya (grey dress) sits left, Natasha in black wool at right, Pierre stands bending to listen
    b += marya(540, 770, 1.55, 1, sit=True, seat="#5a3a30", dress="#3c4054")
    b += natasha(1120, 780, 1.5, -1, sit=True, seat="#5a3a30", dress="#2a2630")
    b += pierre(760, 800, 1.5, 1)
    b += glow(900, 420, 160, "#ffe8b0", .15)
    return b


ITEMS = [
    dict(name="w11_01_bridge", fn=w11_01, part="4.2.XIV", en=2,
         alt="Prisoners, among them Pierre, watch the endless French column of carts, guns and soldiers cross a bridge by burned Moscow at dusk.",
         fig={"caption": "Prisoners watch the army leave Moscow", "caption_ru": "Пленные смотрят на уход армии"}, art_part=False),
    dict(name="w11_02_road", fn=w11_02, part="4.3.I", en=0,
         alt="A muddy autumn road across an empty plain, a burned village smoking on the horizon, a few Cossack riders tiny in the distance.",
         fig={"caption": "The road of the flight", "caption_ru": "Дорога бегства"}, art_part=True),
    dict(name="w11_03_watchhouse", fn=w11_03, part="4.3.VII", en=2,
         alt="At dusk Denisov and young Petya arrive at a forest watchhouse where Cossacks and hussars kindle fires and saddled horses wait.",
         fig={"caption": "Petya in the partisan camp", "caption_ru": "Петя в партизанском лагере"}, art_part=False),
    dict(name="w11_04_dawn", fn=w11_04, part="4.3.XI", en=17,
         alt="Quiet dawn mist at the gate of a ruined manor; a saddled horse stands riderless, a cap lies on the ground, hussars far away.",
         fig={"caption": "Dawn at the manor gate", "caption_ru": "Рассвет у ворот усадьбы"}, art_part=False),
    dict(name="w11_05_karataev", fn=w11_05, part="4.3.XIII", en=10,
         alt="By a night bivouac fire Platon Karataev tells a story to Pierre, while other prisoners sleep and a French sentry stands far off.",
         fig={"caption": "Karataev tells his story", "caption_ru": "Каратаев рассказывает"}, art_part=False),
    dict(name="w11_06_snow", fn=w11_06, part="4.4.I", en=0,
         alt="A frozen white plain under a pale sky; a ragged column of bundled French soldiers straggles along a snowy road past a deserted cart and gun.",
         fig={"caption": "The French retreat in snow", "caption_ru": "Отступление французов по снегу"}, art_part=True),
    dict(name="w11_07_bivouac", fn=w11_07, part="4.4.IX", en=3,
         alt="Russian soldiers around a huge campfire at a frosty forest edge at night welcome two half-frozen Frenchmen who came out of the woods.",
         fig={"caption": "Two Frenchmen at the Russian fire", "caption_ru": "Двое французов у русского костра"}, art_part=False),
    dict(name="w11_08_candle", fn=w11_08, part="4.4.XV", en=9,
         alt="In a low room lit by one candle, Princess Marya and Natasha in black sit together while Pierre, just arrived, stands before them.",
         fig={"caption": "Pierre visits Princess Marya", "caption_ru": "Пьер у княжны Марьи"}, art_part=False),
]

if __name__ == "__main__":
    meta = []
    os.makedirs("art", exist_ok=True)
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w11.json", "w"), ensure_ascii=False, indent=1)
