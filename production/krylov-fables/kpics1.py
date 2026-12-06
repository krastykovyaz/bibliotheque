"""Pictures 01-12 of "Krylov's Fables for Children": parts I and II and the first fable of part III."""
from krylov_kit import *
import krylov_kit as K
SUMMER = ("#bfe9ff", "#fff6e6")


def spruce(x, y, h=520, col="#3f9a5e"):
    return U.pine(x, y, h, col)


@pic("01_crow_fox", "A friendly fox looks up at a crow on a spruce branch who holds a big piece of cheese in her beak, in a sunny forest clearing", [[.55, .3], [.35, .75], [.7, .6]], "leaves")
def p01():
    r = R(1)
    b = sunny(r, y=640, trees=False) + U.forest(r, 600, n=9, hmin=260, hmax=380)
    b += f'<path d="M0 700 Q800 650 1600 710 V900 H0 Z" fill="#9ad070"/>' + flowers(r, 30, 0, 1600, 740, 880)
    b += spruce(1050, 760, 640) + f'<path d="M980 330 q60 -20 130 0" stroke="#7a4a2a" stroke-width="16" fill="none" stroke-linecap="round"/>'
    b += crow(1030, 346, 1.5, -1) + cheese(1000, 262, 1.5)
    b += fox(520, 800, 2.0, 1, "smile") + sparkles(r, 6, 900, 1200, 200, 350, "#fff6c0")
    return svg(b, *SUMMER)


@pic("02_fox_grapes", "A hungry fox stands under a garden trellis and looks up at big purple grapes hanging far above her, and she shrugs with a smile", [[.5, .35], [.3, .75], [.75, .5]], "leaves")
def p02():
    r = R(2)
    b = sunny(r, y=600, trees=False) + f'<path d="M0 700 Q800 650 1600 720 V900 H0 Z" fill="#9ad070"/>'
    b += f'<rect x="300" y="160" width="26" height="560" rx="10" fill="#9a6a46"/><rect x="1280" y="160" width="26" height="560" rx="10" fill="#9a6a46"/><rect x="290" y="150" width="1030" height="26" rx="12" fill="#9a6a46"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#6cbf72"/>' for x, y, rr in ((380, 190, 60), (520, 180, 70), (700, 170, 64), (900, 180, 74), (1100, 175, 66), (1240, 190, 60)))
    b += "".join(grapes(x, 230, 1.5) for x in (520, 840, 1090))
    b += bush(250, 790, 1.2, "#4aa968") + bush(1380, 800, 1.1, "#58b36a") + flowers(r, 25, 0, 1600, 760, 880)
    b += fox(800, 820, 2.3, 1, "smile")
    return svg(b, *SUMMER)


@pic("03_frog_ox", "On a green meadow a big friendly ox grazes calmly while a small frog puffs herself up and a friend frog watches beside a little pond", [[.7, .55], [.28, .7], [.45, .8]], "leaves")
def p03():
    r = R(3)
    b = meadow(r, 620)
    b += f'<ellipse cx="420" cy="810" rx="260" ry="52" fill="#8ecfc2"/><ellipse cx="400" cy="806" rx="200" ry="30" fill="#bfe9e0" opacity=".6"/>' + lily(520, 806, .8, True)
    b += ox(1130, 800, 2.1, -1) + frog_(280, 780, 1.9, 1, 1.35) + frog_(620, 810, 1.0, -1, .9, "#8fd878")
    return svg(b, *SUMMER)


@pic("04_monkey_mirror", "A monkey points at her own face in a big golden mirror and tells a kindly bear, who gently smiles, in a cosy room with a window", [[.45, .55], [.7, .6], [.3, .75]], "flicker")
def p04():
    b = room("#ffe9c9", "#d99a5e", 700, True, 1180)
    refl = '<g transform="translate(0 -60)" opacity=".92">' + monkey(0, 0, .9, 1, "smile") + '</g>'
    b += mirror_(450, 800, 1.45, refl)
    b += bear(1130, 800, 1.9, -1) + monkey(780, 820, 1.7, -1)
    return svg(b, "#ffe9c9", "#fff0d8")


@pic("05_elephant_pug", "On a sunny town street a gentle grey elephant walks along while a little pug barks at it and a small dog and a crowd of children look on", [[.5, .55], [.2, .78], [.78, .7]], None)
def p05():
    r = R(5)
    b = cloud(300, 130, 1.1) + cloud(1200, 110, 1.0) + sun(1450, 130, 56) + f'<rect y="560" width="1600" height="340" fill="#f0d8a8"/>'
    b += U.izba(60, 560, 380, 220, .9) + U.izba(1120, 560, 420, 230, .9) + U.church(780, 560, 1.0)
    b += f'<path d="M0 720 Q800 690 1600 730 V900 H0 Z" fill="#e8c890"/>'
    b += elephant(800, 820, 1.35, 1) + pug(420, 850, 1.9, 1, "#e8c48a", bark=True) + U.dog(130, 870, 1.2, col="#d8a060", flip=1)
    b += person(1220, 860, .8, "#d8506a", skirt=True, hat="kerchief", hat_col="#fff6e6") + person(1360, 870, .6, "#4a8fd0", hat="cap", hat_col="#e0564a") + person(1470, 870, .55, "#6cbf72", skirt=True, hat="kerchief", hat_col="#ffd36b")
    return svg(b, *SUMMER)


@pic("06_monkey_glasses", "A monkey in a tree tries on a pair of glasses upside down, sniffs another pair and has more glasses scattered around her", [[.45, .45], [.65, .75], [.3, .8]], "leaves")
def p06():
    r = R(6)
    b = meadow(r, 660) + tree(600, 760, 700, "#58b36a")
    b += f'<path d="M560 520 q220 -40 440 10" stroke="#9a6a46" stroke-width="30" fill="none" stroke-linecap="round"/>'
    b += monkey(800, 540, 1.9, 1, "smile") + glasses(850, 330, 1.5, 12)
    b += glasses(1100, 810, 1.0, 20) + glasses(1250, 840, .9, -15) + glasses(1000, 860, .8, 5) + U.butterfly(1300, 400, 1.6)
    return svg(b, *SUMMER)


@pic("07_dragonfly_ant", "A little green dragonfly in a warm scarf knocks at the door of a cosy anthill where a friendly ant stands with a lantern, in soft winter snow", [[.55, .6], [.3, .45], [.78, .75]], "snow")
def p07():
    r = R(7)
    b = f'<rect width="1600" height="900" fill="#d8e8f4"/>' + U.snowfall_ground(640) + U.pine(140, 700, 520, "#3f9a5e", True) + U.pine(1500, 700, 440, "#4aa968", True)
    b += f'<path d="M780 760 Q800 520 1020 520 Q1240 520 1250 760 Z" fill="#a8683a"/><path d="M820 740 Q850 590 1020 580 Q1190 590 1210 740 Z" fill="#c8864a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#8a5a2a"/>' for x, y in ((900, 640), (1100, 620), (1160, 700), (880, 710)))
    b += f'<path d="M950 780 Q950 650 1020 650 Q1090 650 1090 780 Z" fill="#fff0c8"/><circle cx="1020" cy="740" r="60" fill="#ffd36b" opacity=".5"/>' + ant(1040, 800, 2.4, -1)
    b += f'<g transform="translate(1160 640)"><rect x="-14" y="0" width="28" height="40" rx="6" fill="#e0a020"/><circle cx="0" cy="20" r="26" fill="#ffd36b" opacity=".5"/></g>'
    b += dragonfly(480, 700, 2.4, 1) + f''
    return svg(b, "#d8e8f4", "#f4f8fc")


@pic("08_quartet", "Under a linden tree a monkey, a donkey, a goat and a bear sit on the grass with fiddles and a double bass, while a nightingale on a branch listens", [[.5, .6], [.2, .6], [.8, .6]], "leaves")
def p08():
    r = R(8)
    b = meadow(r, 640) + tree(800, 640, 780, "#58b36a")
    b += f'<path d="M820 360 q140 -30 260 -6" stroke="#9a6a46" stroke-width="22" fill="none" stroke-linecap="round"/>' + nightingale(1010, 354, 1.3, -1)
    b += notes_(r, 9, 300, 1300, 300, 560)
    def fiddle(x, y, rot=-30): return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse cx="0" cy="0" rx="26" ry="38" fill="#c8864a"/><rect x="-5" y="-84" width="10" height="60" fill="#6a4a2a"/><path d="M-70 -10 L70 -52" stroke="#e8c890" stroke-width="5"/></g>'
    b += monkey(250, 830, 1.8, 1) + fiddle(330, 690) + donkey(640, 830, 1.4, 1) + fiddle(740, 700)
    b += bear(1010, 850, 1.5, -1) + f'<g transform="translate(920 790) rotate(8)"><ellipse cx="0" cy="-40" rx="46" ry="70" fill="#a8683a"/><rect x="-6" y="-190" width="12" height="100" fill="#6a4a2a"/></g>'
    b += U.goat(1400, 840, 1.9, -1) + fiddle(1320, 700, 30)
    return svg(b, *SUMMER)


@pic("09_swan_pike_crab", "A swan flaps up toward the clouds, a crab scuttles backward and a pike pulls toward the pond, while the three of them are harnessed to one little cart", [[.5, .6], [.3, .35], [.8, .7]], None)
def p09():
    r = R(9)
    b = sunny(r, y=620)
    b += f'<path d="M0 700 Q800 670 1600 720 V900 H0 Z" fill="#e8c890"/><ellipse cx="1360" cy="800" rx="300" ry="70" fill="#8ecfc2"/><path d="M1130 790 q40 -14 80 0 t80 0" stroke="#fff" stroke-width="5" fill="none" opacity=".5"/>'
    b += wagon(700, 850, 1.5) + f'<path d="M475 800 L330 560" stroke="#c8864a" stroke-width="7" stroke-dasharray="14 10"/><path d="M925 800 L1010 830" stroke="#c8864a" stroke-width="7" stroke-dasharray="14 10"/><path d="M925 780 L1250 800" stroke="#c8864a" stroke-width="7" stroke-dasharray="14 10"/>'
    b += swan_(300, 470, 1.5, 1) + U.crab(1040, 860, 1.5, -1) + pike(1380, 810, 1.0, -1)
    return svg(b, *SUMMER)


@pic("10_leaves_roots", "A big leafy tree shows the sunny leaves above and, in a cut-away of the ground, the smiling roots that feed it below", [[.5, .3], [.5, .75], [.78, .55]], "leaves")
def p10():
    r = R(10)
    b = cloud(260, 120, 1.1) + sun(1440, 120, 56) + hills(560, "#a8d878", "#8cc868", "#c4e8a0")
    b += f'<rect y="620" width="1600" height="280" fill="#a8683a"/><rect y="620" width="1600" height="16" fill="#6cbf72"/>'
    b += f'<rect x="760" y="360" width="80" height="270" rx="30" fill="#9a6a46"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{c}"/>' for x, y, rr, c in ((800, 250, 150, "#58b36a"), (650, 320, 110, "#6cc072"), (950, 320, 110, "#6cc072"), (800, 340, 100, "#4aa968")))
    for x, y in ((640, 270), (740, 190), (880, 210), (980, 280), (800, 330), (700, 350)):
        b += f'<g transform="translate({x} {y}) scale(2)"><path d="M0 0 q20 -34 44 0 q-20 34 -44 0Z" fill="#8fd878" stroke="#3f9a5e" stroke-width="3"/>' + eye(22, -2, 4.5) + smile(22, 6, 6, 2) + '</g>'
    for x, d in ((700, -1), (800, 0), (900, 1)):
        b += f'<path d="M800 630 Q{x} 720 {x + d*160} 820" stroke="#c8864a" stroke-width="30" fill="none" stroke-linecap="round"/>' + f'<circle cx="{x+d*160}" cy="824" r="32" fill="#e8b078"/>' + eye(x + d * 160 - 11, 818, 7) + eye(x + d * 160 + 11, 818, 7) + smile(x + d * 160, 832, 10, 3)
    b += U.butterfly(1200, 400, 1.6) + U.bird(300, 600, 1.4, 1, song=True)
    return svg(b, *SUMMER)


@pic("11_pig_oak", "A round pink pig naps and digs under a huge old oak full of acorns, while a raven on a branch calls down to warn her", [[.5, .5], [.3, .78], [.7, .3]], "leaves")
def p11():
    r = R(11)
    b = sunny(r, y=650, trees=False) + f'<path d="M0 720 Q800 680 1600 730 V900 H0 Z" fill="#9ad070"/>'
    b += f'<path d="M700 800 Q720 450 760 300 L860 300 Q900 450 920 800 Z" fill="#8a5a3a"/><path d="M780 800 q-60 20 -150 40 M840 800 q60 20 150 40" stroke="#8a5a3a" stroke-width="28" fill="none" stroke-linecap="round"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{c}"/>' for x, y, rr, c in ((810, 230, 190, "#5fae6a"), (620, 320, 140, "#6cc072"), (1000, 320, 150, "#58b36a"), (810, 330, 150, "#4a9e5a")))
    b += acorns(650, 340, 3, 1.3) + acorns(940, 280, 3, 1.3) + acorns(900, 790, 4, 1.4) + crow(1050, 440, 1.1, -1)
    b += f'<path d="M930 450 q80 -10 130 10" stroke="#7a4a2a" stroke-width="16" fill="none" stroke-linecap="round"/>'
    b += pig(470, 850, 1.8, 1) + flowers(r, 20, 0, 1600, 800, 890)
    return svg(b, *SUMMER)


@pic("12_wolf_lamb", "A white lamb drinks from a clear brook while a grey wolf on the bank talks with him, and the lamb looks up politely", [[.35, .65], [.7, .6], [.5, .85]], "leaves")
def p12():
    r = R(12)
    b = sunny(r, y=600) + f'<path d="M0 640 Q800 600 1600 650 V900 H0 Z" fill="#9ad070"/>'
    b += f'<path d="M-50 780 Q400 700 800 770 T1700 740 V880 Q1200 920 800 880 T-50 900 Z" fill="#8ed0f0"/><path d="M60 800 q60 -16 120 0 t120 0 M700 820 q60 -16 120 0 t120 0 M1180 790 q60 -16 120 0 t120 0" stroke="#fff" stroke-width="6" fill="none" opacity=".6"/>'
    b += flowers(r, 25, 0, 1600, 650, 740) + bush(1450, 700, 1.3) + lamb(430, 800, 1.9, 1) + wolf(1020, 700, 1.9, -1)
    return svg(b, *SUMMER)
