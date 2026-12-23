from leskov_common import *
import math

# Block 10, no-people pictures: korolkov_verkh, storm_gathers, felled_oak_raven, after_the_storm, estate_mordokonaki.
# Each function returns the svg body only (1600 x 900).


# ---------------------------------------------------------------- local helpers
def _kibitka(x, y, s=1.0, flip=1, sack=False):
    """Covered travelling cart, ground line at y=0, dark brown hood."""
    b = carriage_wheel(-80, -44, 44) + carriage_wheel(74, -44, 44)
    b += rect(-120, -112, 222, 52, "#6a4a30", 6)
    b += path("M-132 -110 C-142 -196 -30 -232 36 -214 C104 -196 124 -150 124 -108 Z", "#4e3222")
    b += path("M-112 -112 C-110 -170 -20 -190 40 -182 C92 -174 102 -140 104 -112 Z", "#2a1a10", e=op(".6"))
    b += line(-132, -74, -236, -40, "#4a3020", 10)
    b += rect(-136, -118, 46, 10, "#3a2818", 4)
    if sack:
        b += ell(-108, -128, 24, 17, "#d8c49a") + ell(-96, -124, 6, 4, "#8a7050") + ell(-118, -122, 5, 3, "#8a7050")
    return g(b, x, y, s, flip)


def _sparrow(x, y, s=1.0):
    return g(ell(0, 0, 9, 6, "#8a6a40") + circ(7, -5, 5, "#8a6a40") + circ(9, -6, 1.2, INK) + path("M-8 -1 L-16 2 L-8 3 Z", "#6a4a2a"), x, y, s)


def _dove(x, y, s=1.0, flip=1, wing=True):
    b = ell(0, 0, 26, 16, "#8a8478") + circ(20, -12, 10, "#8a8478") + path("M24 -14 L36 -12 L26 -8 Z", "#c8a050")
    if wing:
        b += path("M-6 -6 Q-34 -46 -6 -54 Q4 -24 8 -6 Z", "#7a7468")
    b += path("M-4 2 L-12 16 L0 6 Z", "#6a6458")
    return g(b, x, y, s, flip)


def _pavilion(x, y, s=1.0):
    b = rect(-64, -70, 128, 70, "#f6f2ea") + path("M-86 -68 L0 -120 L86 -68 Z", "#4a6a58") + rect(-80, -4, 160, 10, "#d8d0c0")
    b += line(-40, -68, -40, -4, "#c8c0b0", 6) + line(40, -68, 40, -4, "#c8c0b0", 6)
    return g(b, x, y, s)


def _estate(x, y, s=1.0):
    """Two-storey pale-yellow manor, white portico, green iron roof, glass belvedere."""
    b = rect(-300, -170, 600, 170, "#f2e6b8") + rect(-300, -170, 600, 12, "#e0d29a")
    b += path("M-320 -166 L-240 -240 L240 -240 L320 -166 Z", "#4a7a5e")
    for dx in (-250, -190, -130, 130, 190, 250):
        lit = dx in (-190, 190)
        b += rect(dx - 17, -150, 34, 56, "#ffc873" if lit else "#7a8a8a") + line(dx, -150, dx, -94, "#f2e6b8", 3)
        b += rect(dx - 17, -78, 34, 50, "#ffc873" if dx in (130, -130) else "#6a7a7a")
    b += rect(-96, -164, 192, 14, "#fffaf0") + path("M-110 -164 L0 -226 L110 -164 Z", "#fffaf0")
    for dx in (-72, -24, 24, 72):
        b += rect(dx - 7, -150, 14, 150, "#fffaf0")
    b += rect(-26, -70, 52, 70, "#5a4030")
    b += rect(-56, -300, 112, 60, "#f2e6b8") + rect(-40, -292, 80, 44, "#9ad0e0") + line(0, -292, 0, -248, "#f2e6b8", 3)
    b += path("M-70 -300 L0 -352 L70 -300 Z", "#4a7a5e") + line(0, -352, 0, -374, "#4a7a5e", 4)
    b += rect(-90, 0, 180, 12, "#e8e0d0") + rect(-110, 12, 220, 10, "#d8d0c0")
    return g(b, x, y, s)


# ---------------------------------------------------------------- 1006 noon heat at Korolkov Verkh
def korolkov_verkh():
    r = R(1)
    b = vgrad(0, 0, W, 470, "#9ec6e6", "#eef0e0", "#f8ecc8")
    b += glow(230, 120, 260, "#fff4c4", .9) + circ(230, 120, 46, "#fff6cc", op(".95"))
    b += clouds(3, n=4, y0=70, y1=230, col="#ffffff", o=.55)
    # distant town with tiny gold domes on the horizon
    for x, w, h in ((640, 40, 34), (686, 56, 46), (752, 36, 28), (800, 60, 52), (870, 44, 30), (924, 30, 22)):
        b += rect(x, 466 - h, w, h, "#f6f2ea") + circ(x + w / 2, 466 - h, w * .3, "#e8b430")
    b += line(828, 414, 828, 380, "#e8b430", 4)
    # hazy rye slope falling away to the horizon
    b += vgrad(0, 462, W, 438, "#dcb456", "#a8782a")
    for _ in range(18):
        x0, y0, w = r.uniform(-100, 1000), r.uniform(480, 800), r.uniform(120, 320)
        b += path(f"M{x0:.0f} {y0:.0f} L{x0 + w:.0f} {y0 - 6:.0f} L{x0 + w * 1.2:.0f} {y0 + 28:.0f} L{x0 + w * .1:.0f} {y0 + 34:.0f} Z",
                  r.choice(["#9aa04a", "#c8a040", "#e6c670"]), e=op(".55"))
    b += rect(0, 470, 1100, 40, "#f4ecd0", 0, op(".28"))
    # dark old forest wall on the right with young blue-green undergrowth
    b += path("M1010 300 L1600 300 L1600 760 C1500 700 1380 760 1290 690 C1200 620 1120 690 1050 640 C1020 610 1000 560 1010 500 Z", "#2e4a2c")
    for i, x in enumerate((1080, 1200, 1320, 1450, 1560)):
        b += tree(x, 640 + (i % 2) * 30, 420 + (i * 37) % 120, trunk="#2a1c12", leaf=("#2e4a2c", "#3a5a34", "#263e26"), seed=i + 10)
    for x in range(1000, 1600, 70):
        b += ell(x + (x % 3) * 10, 770, 70, 36, "#4a7a6a", op(".9"))
    # the dusty cart road from lower right, curving left
    b += path("M1000 900 C1080 820 960 770 860 720 C800 690 748 670 700 660 L726 650 C780 652 830 672 884 700 C990 752 1120 820 1180 900 Z", "#c9a676")
    b += line(960, 900, 920, 820, "#a8844e", 4, op(".6")) + line(1040, 900, 1000, 830, "#a8844e", 4, op(".6"))
    # the unharnessed ponies, sacks and ladles
    b += horse(620, 790, .46, 1, "#7a4a2a") + horse(700, 800, .44, 1, "#8a5a34")
    b += ell(560, 820, 26, 18, "#d8c49a") + ell(590, 826, 22, 15, "#c8b080") + line(610, 836, 650, 850, "#6a4a2a", 6)
    # the kibitka on the road
    b += _kibitka(900, 800, 1.1, 1)
    # tripod with a hanging cauldron over a dead campfire
    b += line(460, 600, 400, 790, "#5a3a22", 10) + line(460, 600, 520, 790, "#5a3a22", 10) + line(460, 600, 460, 800, "#5a3a22", 10)
    b += line(460, 600, 460, 628, "#3a3a3a", 3) + path("M432 628 Q460 672 488 628 Z", "#2a2a2a")
    b += ell(460, 806, 44, 10, "#3a2a1a") + "".join(circ(460 + dx, 804 + dy, 6, "#8a8078") for dx, dy in ((-20, 2), (0, -2), (20, 2)))
    # dry grass in front and heat shimmer
    b += vgrad(0, 780, W, 120, "#b8964a", "#8a6a30") + tufts(5, 790, 900, 80, "#8a6a30")
    b += "".join(path(f"M{x} {y} q30 -6 60 0 t60 0", "none", "#fff8e0", 3, op(".35")) for x, y in ((120, 430), (420, 448), (980, 440), (1300, 452)))
    return b


# ---------------------------------------------------------------- 1009 storm gathers
def storm_gathers():
    r = R(9)
    b = vgrad(0, 0, W, 560, "#e0cc80", "#9aa0aa")
    # pale sun breaking through on the left
    for a in (-34, -14, 6, 26):
        ex, ey = 170 + 900 * math.cos(math.radians(a)), 110 + 900 * math.sin(math.radians(a))
        b += path(f"M170 110 L{ex:.0f} {ey:.0f} L{ex + 30 * math.sin(math.radians(a)):.0f} {ey - 30 * math.cos(math.radians(a)):.0f} Z", "#fff0b0", e=op(".35"))
    b += glow(170, 110, 170, "#fff0b0", .8) + circ(170, 110, 60, "#fff4c8", op(".9"))
    # the black-blue-violet thundercloud mass, eastern half
    b += path("M680 0 L1600 0 L1600 540 C1560 470 1500 500 1440 440 C1380 380 1330 430 1270 370 C1210 310 1140 360 1080 300 C1020 240 960 280 900 220 C850 170 800 200 760 150 C730 110 700 60 680 0 Z", "#2a2c48")
    b += path("M1100 0 L1600 0 L1600 360 C1540 300 1460 330 1400 270 C1340 220 1260 260 1200 200 C1160 160 1130 120 1100 0 Z", "#1c1a34")
    for _ in range(14):
        x, y = r.uniform(800, 1600), r.uniform(330, 430)
        b += ell(x, y, r.uniform(50, 110), r.uniform(30, 56), "#3a3c5c", op(".85"))
    b += glow(1330, 300, 120, "#fff4c0", .45)
    b += path("M1380 90 L1340 190 L1372 196 L1320 320 L1352 330 L1300 430", "none", "#fff6c8", 6)
    # the lone tall oak and the dark wood on the left
    b += path("M0 470 C80 430 150 460 210 500 L230 600 L0 600 Z", "#2a3a28")
    for x, h in ((40, 320), (120, 280), (190, 300)):
        b += tree(x, 600, h, trunk="#2a1c12", leaf=("#2a3a28", "#33432e", "#243222"), seed=x)
    b += tree(280, 600, 430, trunk="#3a2818", leaf=("#2e3e26", "#3a4a2e", "#26341e"), seed=21)
    # raven circling above the oak
    b += path("M240 240 Q262 214 282 236 Q300 216 320 236 Q340 214 362 240 Q340 232 320 246 Q300 236 282 248 Q262 232 240 240 Z", INK)
    # rye field in the lower half, bent by the wind
    b += vgrad(0, 520, W, 380, "#d4a844", "#8c6428")
    b += path("M60 900 L340 900 C420 790 560 700 820 630 L826 642 C600 712 480 800 430 900 Z", "#b89a6a")
    for _ in range(50):
        x, y = r.uniform(0, W), r.uniform(540, 900)
        b += path(f"M{x:.0f} {y:.0f} q90 -14 180 0", "none", "#f6f0d8", 4, op(f"{r.uniform(.3, .55):.2f}"))
    # right middle distance: the kibitka with two ponies
    b += horse(1120, 640, .24, 1, "#6a3c24") + horse(1168, 650, .22, 1, "#7a4a2a")
    b += _kibitka(1300, 640, .5, 1)
    # hares crouching in the rye, bees as dark dots
    for x, y in ((560, 820), (640, 862), (470, 850)):
        b += ell(x, y, 22, 12, "#8a7050") + circ(x + 18, y - 10, 8, "#8a7050") + line(x + 20, y - 16, x + 22, y - 30, "#8a7050", 4)
    b += "".join(circ(r.uniform(400, 1500), r.uniform(560, 760), 3, INK, op(".7")) for _ in range(7))
    # wind streaks across the sky
    b += "".join(line(x, y, x + 120, y - 6, "#e8ecf0", 3, op(".5")) for x, y in ((600, 240), (760, 300), (900, 180), (560, 380)))
    return b


# ---------------------------------------------------------------- 1011 the felled oak and the raven
def felled_oak_raven():
    r = R(12)
    b = vgrad(0, 0, W, 560, "#4e5c68", "#b8d8cc", "#c8e4d4")
    # storm cloud retreating to the upper left
    b += path("M0 0 L760 0 C700 50 620 70 520 56 C400 40 300 110 180 96 C90 88 40 130 0 150 Z", "#4a4458")
    b += path("M0 150 C40 130 90 88 180 96 C300 110 400 40 520 56", "none", "#8a84a0", 3)
    b += line(120, 20, 150, 110, "#c8c0e8", 3, op(".7"))
    # pink band near the horizon on the right
    b += rect(900, 440, 700, 26, "#f0b4c4", 0, op(".7"))
    # the wood on the back edge of the rye
    for i, x in enumerate(range(0, 1600, 110)):
        b += tree(x, 560, 230 + (i * 53) % 90, trunk="#2a2018", leaf=("#34502e", "#42603a", "#2a4226"), seed=40 + i)
    # the rye field, wet and shining
    b += vgrad(0, 560, W, 340, "#c8a448", "#7e5e28")
    b += ell(900, 660, 260, 50, "#b89038", op(".7"))
    # the spring in a green hollow, with a fine mist
    b += ell(220, 760, 110, 30, "#3a5a3a") + ell(220, 752, 88, 22, "#8ccad8") + ell(220, 700, 70, 26, "#ffffff", op(".25"))
    b += "".join(circ(220 + dx, 712 - dy, 2.2, "#ffffff", op(".7")) for dx, dy in ((-30, 14), (-10, 30), (14, 26), (34, 12), (-40, 4)))
    # the kibitka in the mid-distance with two ponies
    b += horse(380, 700, .2, 1, "#6a3c24") + horse(420, 706, .22, 1, "#7a4a2a")
    b += _kibitka(560, 700, .42, 1)
    # the crown of the fallen oak, a heap of dark leafy branches
    for _ in range(30):
        cx, cy = r.uniform(640, 930), r.uniform(600, 690)
        b += ell(cx, cy, r.uniform(46, 96), r.uniform(28, 44), r.choice(["#2e4a26", "#3a5a30", "#244020"]))
    for _ in range(10):
        b += ell(r.uniform(680, 900), r.uniform(610, 670), r.uniform(20, 40), r.uniform(10, 18), "#5a8040", op(".6"))
    b += line(900, 650, 1002, 700, "#4a3420", 12) + line(860, 680, 800, 740, "#4a3420", 8) + line(940, 690, 990, 760, "#4a3420", 6)
    # the sheared stump with fresh pale wood and a thin thread of smoke
    b += path("M964 760 L966 620 L1042 616 L1044 760 Z", "#5a4030") + ell(1003, 618, 40, 12, "#f0d8b0")
    b += ell(1003, 618, 22, 6, "none", 'stroke="#c8a070" stroke-width="2"')
    b += path("M1003 606 C996 560 1016 530 1004 490 C994 456 1012 420 1002 386", "none", "#d8d8d8", 5, op(".7"))
    b += "".join(line(x, y, x + dx, y + dy, "#f0e0c0", 3) for x, y, dx, dy in ((1040, 640, 26, -8), (1010, 700, 12, 20), (980, 610, -14, -10)))
    # the raven pinned under the branch, red beak
    b += path("M742 796 Q706 770 690 782 Q716 790 738 808 Z", "#26262e") + path("M768 800 Q800 780 830 792 Q800 808 770 812 Z", "#26262e")
    b += ell(760, 790, 28, 15, INK) + circ(786, 786, 11, INK) + path("M794 782 L812 790 L794 794 Z", "#c8403a") + circ(792, 782, 2, "#ffffff")
    b += line(748, 804, 740, 830, INK, 3) + line(772, 804, 780, 830, INK, 3)
    # glitter drops and wet grass
    b += "".join(circ(r.uniform(0, W), r.uniform(580, 900), 2.2, "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(60))
    b += tufts(7, 800, 900, 50, "#8a6a2a")
    return b


# ---------------------------------------------------------------- 1012 after the storm
def after_the_storm():
    r = R(13)
    b = vgrad(0, 0, W, 540, "#4f9ad6", "#a8d8ee", "#d8f0f4")
    b += glow(820, 150, 300, "#ffffff", .55)
    # the last black cloud moving off to the far upper right
    b += ell(1420, 70, 230, 58, "#4a4e62", op(".75")) + ell(1300, 40, 160, 36, "#585c70", op(".7")) + ell(1560, 20, 140, 40, "#4a4e62", op(".6"))
    b += clouds(5, n=4, y0=120, y1=220, col="#ffffff", o=.6)
    # the single bright pink-rose band along the horizon
    b += rect(0, 470, W, 26, "#f4a6b8", 0, op(".75"))
    # far wet golden rye and haze
    b += vgrad(0, 492, W, 120, "#e6c46a", "#c49a3e") + rect(0, 492, W, 40, "#f6eedb", 0, op(".35"))
    # the wet oak wood on the left with steam rising
    for i, x in enumerate((-20, 90, 200, 320, 420)):
        b += tree(x, 520 + (i % 2) * 20, 360 + (i * 41) % 80, trunk="#2e2216", leaf=("#3a6a3a", "#4a7a44", "#2e5a30"), seed=70 + i)
    b += ell(120, 380, 60, 18, "#a8e0b0", op(".4"))
    b += path("M240 470 q20 -30 0 -60 q-20 -30 0 -60", "none", "#ffffff", 4, op(".35"))
    b += path("M300 480 q-20 -28 0 -56 q20 -28 0 -56", "none", "#ffffff", 4, op(".3"))
    # the green verge with wild clover and wormwood
    b += vgrad(0, 600, W, 300, "#9ab860", "#5a8040") + rect(0, 650, W, 22, "#6a9048")
    b += "".join(circ(r.uniform(0, W), r.uniform(640, 900), 3, "#c8609a") for _ in range(70))
    b += tufts(8, 760, 900, 30, "#a8c0a0")
    # the wet track with puddles that mirror the sky
    b += path("M420 900 C560 800 680 720 780 650 L820 650 C930 730 1060 820 1180 900 Z", "#b09468")
    b += ell(600, 800, 70, 12, "#9ccbe6") + ell(930, 840, 90, 14, "#9ccbe6") + ell(730, 700, 36, 6, "#b8ddf0")
    b += line(570, 796, 630, 796, "#ffffff", 2, op(".7")) + line(880, 836, 970, 836, "#ffffff", 2, op(".7"))
    # the empty kibitka on the left with the wet sack of oats, and the sparrows
    b += _kibitka(260, 740, 1.05, 1, sack=True)
    b += "".join(_sparrow(x, y) for x, y in ((40, 696), (70, 706), (200, 866), (226, 880), (250, 868), (300, 888)))
    # two steppe pigeons courting on the right
    b += _dove(1300, 830, 1.0, 1, wing=True) + _dove(1360, 838, .9, -1, wing=False)
    # dew glitter
    b += "".join(circ(r.uniform(0, W), r.uniform(560, 900), 2, "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(50))
    return b


# ---------------------------------------------------------------- 1022 the summer estate
def estate_mordokonaki():
    r = R(22)
    b = vgrad(0, 0, W, 600, "#9aa6d4", "#f0b8a0", "#fbe2a8")
    b += glow(1200, 470, 300, "#ffe6a8", .8) + circ(1200, 480, 58, "#fff2c4", op(".95"))
    b += clouds(21, n=4, y0=90, y1=280, col="#fff0e0", o=.5)
    # swallows in the warm haze
    b += "".join(path(f"M{x} {y} q14 -10 22 4 q8 -14 22 -4", "none", INK, 3) for x, y in ((440, 200), (520, 240), (640, 180)))
    # far hills (the sun sits just behind them)
    b += hill(520, "#9aa888", 31, 18)
    # the birch and linden grove on the left, long soft shadows
    for i, (x, base, h) in enumerate(((60, 640, 470), (170, 628, 520), (290, 650, 430), (390, 610, 360))):
        b += tree(x, base, h, trunk="#e8e4d8", leaf=("#a8c490", "#8ab078", "#9ec488"), seed=30 + i)
    b += path("M0 760 L240 640 L300 650 L60 790 Z", "#2e4a2a", e=op(".22"))
    b += path("M300 720 L520 650 L560 668 L340 740 Z", "#2e4a2a", e=op(".18"))
    # the clipped lime alley on the right
    for i, x in enumerate((1250, 1320, 1390, 1460, 1530)):
        b += tree(x, 620 - i * 4, 360 - i * 18, trunk="#4a3a2a", leaf=("#4a7a48", "#5a8a52", "#3e6a3e"), seed=50 + i)
    # the lawn
    b += ell(760, 770, 520, 120, "#86b070")
    # the gravel drive from the steps to the lower left
    b += path("M780 660 C640 700 420 780 180 900 L300 900 C470 800 660 720 830 670 Z", "#e8dcc4")
    # the house with its portico, and the lawn in front
    b += _estate(800, 650, 1.05)
    # the pond with the pavilion on the far bank
    b += ell(1400, 800, 230, 44, "#6a9ab4") + ell(1400, 800, 230, 44, "none", 'stroke="#b8d4de" stroke-width="3"')
    b += "".join(line(1260 + i * 60, 800 + (i % 2) * 14, 1310 + i * 60, 800 + (i % 2) * 14, "#c8e0ea", 3, op(".5")) for i in range(4))
    b += _pavilion(1370, 700, 1.0)
    # the flowerbed ring of red and pink roses, the white urn in the middle
    b += ell(800, 722, 262, 50, "#4a6a3a")
    for i in range(28):
        a = 2 * math.pi * i / 28
        b += circ(800 + 262 * math.cos(a), 722 + 50 * math.sin(a), 7, ("#c83a5a", "#e87a9a", "#d84a6a")[i % 3])
    b += rect(788, 700, 24, 30, "#f4f0e8") + ell(800, 696, 18, 14, "#f4f0e8") + rect(792, 682, 16, 6, "#f4f0e8")
    # the closed dark-blue coach by the steps, no horses
    b += g(rect(-90, -120, 180, 60, "#24406a", 12) + path("M-100 -120 L-70 -170 L70 -170 L100 -120 Z", "#1c3256") + rect(-60, -160, 120, 30, "#9ac0d8", 4)
           + carriage_wheel(-60, -30, 30) + carriage_wheel(60, -30, 30), 1040, 800, .9)
    # the lawn border, the tufts and a few fallen blossoms
    b += tufts(9, 830, 900, 40, "#c8e090") + "".join(circ(r.uniform(0, W), r.uniform(840, 900), 3, "#f0c0d0") for _ in range(30))
    return b
