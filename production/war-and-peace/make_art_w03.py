import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def bare_tree(x, base, h, seed=1, snow=True):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-3} {base-h} L{x+4} {base-h} L{x+9} {base} Z", "#2e2420")
    for _ in range(9):
        yy = base - h * r.uniform(.35, .95); d = r.choice([-1, 1]); L = r.uniform(.14, .3) * h
        b += path(f"M{x} {yy:.0f} q{d*L*.5:.0f} {-L*.3:.0f} {d*L:.0f} {-L*.6:.0f}", "none", "#2e2420", 5)
        if snow: b += path(f"M{x} {yy-3:.0f} q{d*L*.5:.0f} {-L*.3-3:.0f} {d*L:.0f} {-L*.6-3:.0f}", "none", "#f2f4f8", 2, op(.8))
    return b


def snowflakes(seed, n, col="#f4f6fa"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 3.5), col, op(f"{r.uniform(.3, .8):.2f}")) for _ in range(n))


def sleigh(x, y, s=1.0, flip=1, body="#5a2e2e"):
    b = path("M-120 -20 C-150 -20 -150 -60 -128 -60", "none", "#2a2020", 8) + path("M-120 -20 L120 -20", "none", "#2a2020", 8)
    b += path("M-110 -28 L-100 -92 C-60 -80 40 -84 110 -100 L96 -28 Z", body) + path("M-110 -92 C-60 -80 40 -84 110 -100", "none", "#c79a4a", 4)
    b += path("M-80 -20 L-80 -30 M60 -20 L60 -30", "none", "#2a2020", 6)
    return g(b, x, y, s, flip)


def sky_clouds(seed, n, y0, y1, col, o=.5):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(120, 300), r.uniform(14, 36), col, op(o)) for _ in range(n))


# ---------------------------------------------------------------- 1. Bald Hills, the guests arrive
def w03_01():
    b = vgrad(0, 0, W, 560, "#59627a", "#aeaab4", "#e4c8a4") + glow(300, 520, 500, "#ffd9a0", .35) + sky_clouds(3, 6, 60, 360, "#d8d4d8", .35)
    b += hill(520, "#dfe3ee", 4, 22) + hill(570, "#eef1f7", 6, 20)
    b += house(1210, 600, 1.15, "#d9c9a4", "#5a6a62", lit=True) + glow(1210, 520, 330, "#ffd28a", .4)
    b += rect(0, 600, W, 300, "#eceff6") + vgrad(0, 640, W, 260, "#e4e8f1", "#bfc7d8")
    b += path("M-40 900 C300 800 700 720 1060 640 L1160 640 C800 760 500 840 380 900 Z", "#cfd6e6") + path("M180 900 C420 830 760 740 1060 656", "none", "#a9b2c8", 3, op(.6))
    for i, (xx, yy, h) in enumerate([(930, 650, 150), (820, 690, 190), (690, 740, 240), (520, 810, 290)]):
        b += bare_tree(xx, yy, h, 20 + i)
    for i, (xx, yy, h) in enumerate([(1180, 700, 150), (1130, 745, 190), (1060, 810, 240), (980, 880, 290)]):
        b += bare_tree(xx - 120 + 40 * i, yy, h, 30 + i)
    # two sleighs coming down the avenue
    for k, (xx, yy, s) in enumerate([(840, 740, .9), (520, 820, 1.15)]):
        b += horse(xx + 260 * s, yy, .55 * s, 1, "#4a3224") + sleigh(xx + 40 * s, yy, s) + (prince_vasili(xx - 10 * s, yy - 30 * s, .55 * s, sit=True, arm=[(20, 50), (30, 70)]) if k == 0 else anatole(xx - 10 * s, yy - 30 * s, .6 * s, sit=True, arm=[(20, 50), (30, 70)]))
    b += peasant(1120, 760, .5, -1) + peasant(1220, 790, .5, -1) + peasant(300, 880, .6) + peasant(380, 850, .55)
    b += snowflakes(5, 70) + rect(0, 0, W, H, "#1a1630", 0, op(.12))
    return b


# ---------------------------------------------------------------- 2. the countess and the letter
def w03_02():
    b = wall("#8a4a4a", "#7a3a3e", "#4a2e24", 640) + window(1240, 140, 190, 280, ("#2c3350", "#5a5878"), rain=False, curtain="#6e2a34", garden=False)
    b += frame(160, 150, 160, 200, "#5a3a3a") + rug(760, 790, 460)
    b += rect(60, 400, 240, 24, "#3a2418") + rect(80, 424, 20, 220, "#3a2418") + rect(260, 424, 20, 220, "#3a2418")
    b += rect(1320, 500, 200, 20, "#3a2418") + rect(1330, 520, 18, 130, "#3a2418") + rect(1490, 520, 18, 130, "#3a2418")
    b += candle(1410, 500, 1.2) + glow(1410, 440, 220, "#ffc873", .6) + candle(180, 400, 1.1) + glow(180, 340, 180, "#ffc873", .45)
    # an icon corner with a little lamp
    b += rect(1020, 150, 130, 170, "#c79a4a", 6) + rect(1034, 164, 102, 142, "#5a3a24", 4) + circ(1085, 220, 24, "#d8b078") + glow(1085, 340, 90, "#ffb060", .55) + circ(1085, 346, 8, "#ffb060")
    b += countess_rostov(700, 820, 2.0, 1, sit=True, seat="#6a4a38", arm=[(30, 50), (62, 82)], arm2=[(30, 56), (68, 86)], tilt=6)
    b += rect(720, 640, 58, 36, "#3a2a1e", 6) + rect(728, 646, 42, 14, "#e8d8a8", 4)  # snuffbox with miniature
    b += woman(1130, 880, 1.7, -1, dress="#5a6a52", hair="#4a3a2a", style="bun", arm=[(-20, 60), (-50, 92)])
    b += rect(1010, 650, 40, 28, "#efe9dc", 3) + line(1018, 662, 1042, 662, "#bdb5a0", 3)  # the letter in her hand
    b += glow(800, 520, 520, "#ffc873", .25) + rect(0, 0, W, H, "#201020", 0, op(.12))
    return b


# ---------------------------------------------------------------- 3. the imperial review at Olmutz
def w03_03():
    b = vgrad(0, 0, W, 560, "#8da6c4", "#cfd8dc", "#efe8d0") + sky_clouds(7, 7, 80, 330, "#f4f2ec", .55)
    b += hill(430, "#a7b098", 2, 12) + hill(470, "#8fa17c", 8, 14)
    b += rect(0, 470, W, 430, "#97a67e") + vgrad(0, 470, W, 430, "#a5b58a", "#74865a")
    # lines of troops: rows of tiny green figures, a gap between like a street
    rows = [(520, .34), (560, .38), (680, .5), (730, .55)]
    for ri, (yy, sc) in enumerate(rows):
        for i in range(-2, 40):
            xx = 40 + i * (46 * sc / .34 * .48) if True else 0
            if 700 < xx < 960 and ri in (0, 1, 2, 3): continue   # the street between lines
            b += soldier_ru(xx, yy, sc) if (ri + i) % 6 else soldier_ru(xx, yy, sc)
    # banners
    for i, xx in enumerate((220, 520, 1130, 1420)):
        b += line(xx, 420 - 4 * i, xx, 540, "#4a3a2a", 4) + path(f"M{xx} {420-4*i} l60 12 l-6 28 l-54 -10 Z", ["#efe6d0", "#c79a4a", "#efe6d0", "#c79a4a"][i])
    # hussars on the right flank, drawn larger
    for i, xx in enumerate((1180, 1300, 1420, 1540)):
        b += horse(xx, 640 + i * 6, .5, -1, ["#6a3c24", "#2a2420", "#8a5a34", "#4a3224"][i]) + hussar(xx - 6, 560 + i * 6, .55, -1)
    # the Emperors' suite approaching through the middle
    b += glow(830, 620, 300, "#fff0c0", .25)
    for i, (xx, yy, s) in enumerate([(790, 790, .85), (880, 805, .9)]):
        b += horse(xx, yy, .5 * s, 1, ["#f0eee8", "#6a3c24"][i]) + (alexander if i == 0 else cossack)(xx - 8, yy - 100 * s, .6 * s)
    b += horse(700, 720, .38, 1, "#2a2420") + horse(960, 730, .38, 1, "#8a5a34") + man(700, 640, .4, 1, coat="#41593a") + man(960, 650, .4, 1, coat="#e8e0cc")
    # Rostov (foreground left), from behind-ish, on a bay horse
    b += horse(260, 880, .85, 1, "#6a3c24") + nikolai(250, 760, .95, 1)
    return b


# ---------------------------------------------------------------- 4. the council of war
def w03_04():
    b = wall("#6b5a40", "#5a4a34", "#3a2a1c", 640) + window(1250, 150, 170, 260, ("#10142a", "#202848"), rain=False, curtain="#4a3a28", garden=False)
    # big table with an enormous map
    b += table(800, 640, 900, 160, "#d8cba4") + rect(380, 600, 840, 60, "#e8dcb4", 4) + path("M420 620 C600 600 700 650 900 620 C1040 600 1120 640 1180 620", "none", "#9a7a48", 3) + path("M520 640 L640 612 M760 640 L860 618", "none", "#a04a3a", 3)
    b += candle(500, 600, 1.3) + candle(1100, 604, 1.3) + glow(500, 540, 260, "#ffc873", .5) + glow(1100, 540, 260, "#ffc873", .5) + glow(800, 400, 700, "#ffc873", .22)
    # Kutuzov dozing in his chair
    b += kutuzov(1230, 860, 1.9, -1, sit=True, seat="#5a3a2a", arm=[(10, 70), (30, 100)], tilt=10)
    # Weyrother standing at the map with a paper
    b += man(520, 770, 1.7, 1, coat="#3a4a6a", trousers="#e8e4d8", hair="#cfc9c0", arm=[(30, 40), (70, 70)], arm2=[(40, 20), (90, 50)])
    # generals around: Langeron, Dokhtyrov etc.
    b += man(250, 800, 1.6, 1, coat="#e8e4d8", trousers="#e8e4d8", hair="#3a2a20", arm=[(14, 70), (24, 110)]) + man(760, 800, 1.65, -1, coat="#41593a", trousers="#e8e4d8", hair="#6a4a30", arm=[(14, 70), (24, 110)])
    b += man(1010, 780, 1.6, -1, coat="#41593a", trousers="#e8e4d8", hair="#2a2018", arm=[(14, 70), (24, 110)])
    b += rect(0, 0, W, H, "#120a10", 0, op(.18))
    return b


# ---------------------------------------------------------------- 5. Napoleon above the sea of mist
def w03_05():
    b = vgrad(0, 0, W, 620, "#4a78b4", "#a8c4d8", "#f2dcc0") + circ(1180, 470, 74, "#d8503a", op(.9)) + glow(1180, 470, 420, "#ffb070", .55)
    b += hill(470, "#7a8aa0", 9, 16) + hill(520, "#6a7c8c", 5, 14)
    # the sea of fog
    for i in range(7):
        b += ell(200 + i * 230, 560 + (i % 2) * 24, 330, 44, "#f4ece4", op(.9 if i % 2 else .8))
    b += rect(0, 580, W, 70, "#f2ece6") + vgrad(0, 600, W, 60, "#f2ece6", "#d8dce4")
    b += ell(640, 520, 240, 22, "#dfe3ec", op(.8)) + ell(1000, 540, 220, 20, "#fff8f0", op(.8))
    # the height with Napoleon and his marshals
    b += path("M-60 900 L-60 700 C200 690 380 650 560 700 C820 740 1100 800 1700 760 L1700 900 Z", "#7c8a54") + tufts(5, 720, 890, 40, "#5a6c3a")
    b += path("M-60 900 L-60 740 C300 730 700 760 1000 830 C1200 870 1400 880 1700 880 L1700 900 Z", "#667a46")
    b += horse(520, 800, .9, -1, "#e8e4dc") + napoleon(498, 700, 1.0, -1)
    for i, xx in enumerate((690, 780, 880)):
        b += horse(xx, 835 + i * 6, .72, -1, ["#6a3c24", "#2a2420", "#4a3224"][i]) + man(xx - 14, 750 + i * 6, .85, -1, coat="#2b3a68", trousers="#e8e4d8", hair="#2a2018")
    return b


# ---------------------------------------------------------------- 6. Prince Andrei under the sky of Austerlitz
def w03_06():
    b = vgrad(0, 0, W, 700, "#7e8590", "#a9aeb4", "#c8c4bc") + sky_clouds(11, 11, 50, 520, "#8a8e98", .6) + sky_clouds(12, 6, 120, 460, "#d4d2cc", .5) + glow(1150, 220, 420, "#f0e6d0", .35)
    b += hill(660, "#7a7a5a", 3, 14) + vgrad(0, 680, W, 220, "#6b6b4a", "#3e4030") + tufts(4, 700, 890, 70, "#4e5438")
    # far lines, tiny soldiers and smoke
    b += ell(260, 650, 220, 40, "#b8b4b0", op(.55)) + ell(1240, 640, 240, 36, "#b8b4b0", op(.5))
    for i in range(7):
        b += soldier_fr(180 + i * 38, 675, .28) + soldier_fr(1160 + i * 36, 668, .26, -1)
    # the standard lying beside him
    b += line(560, 862, 1120, 846, "#4a3a2a", 7) + path("M560 862 l-8 -50 l70 20 Z", "#efe6d0")
    # Andrei lying on his back (figure rotated), face to the sky
    b += f'<g transform="translate(760 850) rotate(-92)">{andrei(0, 0, 1.15, 1, arm=[(10, 40), (12, 90)], arm2=[(-4, 40), (-10, 90)])}</g>'
    b += ell(760, 868, 190, 14, "#00000040")
    return b


# ---------------------------------------------------------------- 7. (Part opener) Nicholas comes home, Moscow, winter night
def w03_07():
    b = vgrad(0, 0, W, 560, "#1e2442", "#3a4268", "#6a5a70") + glow(1200, 120, 140, "#f0ecd8", .5) + circ(1200, 120, 38, "#f2eed8")
    r = R(2)
    for _ in range(40): b += circ(r.uniform(0, W), r.uniform(0, 260), r.uniform(1, 2.2), "#f4f0e0", op(f"{r.uniform(.3, .8):.2f}"))
    b += rect(0, 560, W, 340, "#d6dbe8") + vgrad(0, 600, W, 300, "#c4cadc", "#8a92ac")
    # the Rostovs' house, windows lit
    b += house(1010, 600, 1.7, "#e4d8bc", "#5a6a5a", lit=True) + glow(1010, 520, 560, "#ffc873", .38)
    b += rect(560, 596, 900, 28, "#f4f6fa", 14) + path("M-60 900 C300 780 700 740 1000 700", "none", "#aab2cc", 3, op(.6))
    # a street lamp and bare trees
    b += rect(342, 380, 8, 340, "#2a2430") + rect(326, 360, 40, 30, "#ffd488", 6) + glow(346, 376, 220, "#ffc873", .6)
    b += bare_tree(120, 760, 330, 41) + bare_tree(1530, 740, 300, 42)
    # the sleigh with Nicholas leaning forward and Denisov asleep in the bottom, the horses steaming
    b += horse(330, 830, .85, 1, "#3a2a22") + horse(500, 842, .85, 1, "#6a3c24") + sleigh(840, 860, 1.5, 1, "#3e4a6a")
    b += nikolai(780, 790, 1.2, 1, sit=True, arm=[(30, 40), (60, 60)])
    b += g(denisov(0, 0, 1.0, 1, sit=True), 700, 805, 1.15)
    # Prokofy running out of the door, and the family at the window
    b += peasant(1010, 740, .7, -1, arm=[(-20, 40), (-40, 80)]) + natasha(1130, 760, .8, -1, girl=True) + rect(0, 0, W, H, "#0a0a1e", 0, op(.08))
    b += snowflakes(8, 40)
    return b


ITEMS = [
    dict(name="w03_01", fn=w03_01, part="1.3.III", en=40, alt="Two sleighs with Prince Vasili and Anatole drive down the snowy avenue to the lit house at Bald Hills at dusk.",
         fig={"caption": "Guests arrive at Bald Hills", "caption_ru": "Гости в Лысых Горах"}, art_part=False),
    dict(name="w03_02", fn=w03_02, part="1.3.VI", en=52, alt="In a warm room the countess sits with a miniature of her son while Anna Mikhailovna brings his letter.",
         fig={"caption": "Nikolai's letter", "caption_ru": "Письмо Николеньки"}, art_part=False),
    dict(name="w03_03", fn=w03_03, part="1.3.VIII", en=4, alt="Russian and Austrian troops stand in long lines on a field as the Emperors ride toward them for the review at Olmutz.",
         fig={"caption": "The review at Olmütz", "caption_ru": "Смотр под Ольмюцем"}, art_part=False),
    dict(name="w03_04", fn=w03_04, part="1.3.XII", en=0, alt="By candlelight the generals gather round a huge map while the old Kutuzov dozes in his chair.",
         fig={"caption": "The council of war", "caption_ru": "Военный совет"}, art_part=False),
    dict(name="w03_05", fn=w03_05, part="1.3.XIV", en=24, alt="Napoleon and his marshals on a height look over a sea of morning mist with a red sun rising.",
         fig={"caption": "Napoleon above the mist", "caption_ru": "Наполеон над туманом"}, art_part=False),
    dict(name="w03_06", fn=w03_06, part="1.3.XVI", en=24, alt="Wounded Prince Andrei lies on his back on the field, looking up at the lofty grey sky, the standard beside him.",
         fig={"caption": "The lofty sky", "caption_ru": "Высокое небо"}, art_part=False),
    dict(name="w03_07", fn=w03_07, part="2.1.I", en=0, alt="On a moonlit winter night a sleigh brings Nikolai Rostov home to the lit house in Moscow, where servants run out to greet him.",
         fig={"caption": "Home to Moscow", "caption_ru": "Домой, в Москву"}, art_part=True),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w03.json", "w"), ensure_ascii=False, indent=1)
