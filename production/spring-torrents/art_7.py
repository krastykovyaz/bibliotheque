"""Block 7 of Spring Torrents: chapters XXXVII-XL (Wiesbaden: the estate bargain, dinner, the theatre box, the carriage, Gemma's letter)."""
from make_art_base import *

MARIA_PINK = "#d98ca0"


def secretary(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#5a5a68", trousers="#3a3a44", hair="#ebdca4", style="short", wide=.78, tall=1.14), **k})


def b7_papers(x, y, rot=-8):
    return paper_sheet(x, y, 120, 150, rot)


# ------------------------------------------------------------------ places
def b7_parlour(night=False, seed=31):
    b = wallroom("#a89a78", "#988a68", lit=night, night=night, seed=seed, rugcol="#5a2a3c", curtain="#6a3040", wx=1180)
    b += g(table(0, 0, 220, 110, "#7a5a3a"), 330, 690, 1.0) + lamp(330, 684, .7, "#e0a04a", halo=night)
    return b


def b7_box(stage=True, lit_face=True):
    """Inside a theatre box: dark red wall, gilt, a window on the right to the stage."""
    b = vgrad(0, 0, W, H, "#3a1218", "#240a10")
    b += "".join(rect(x, 0, 14, 640, "#4a1a22", 0, op(.6)) for x in range(30, 1000, 90))
    b += rect(0, 640, W, 260, "#2a0c10") + rect(0, 626, W, 18, GOLD)
    # opening with stage
    b += rect(1030, 70, 560, 560, GOLD, 8) + vgrad(1050, 90, 520, 520, "#1a1018", "#2a1c20")
    if stage:
        b += rect(1050, 330, 520, 280, "#7a5a34") + rect(1050, 90, 70, 520, "#8a1c28") + rect(1500, 90, 70, 520, "#8a1c28")
        b += rect(1120, 130, 380, 200, "#6a8a7a") + rect(1120, 130, 380, 200, "#ffe9a0", e=op(.18))
        b += glow(1310, 360, 380, "#ffd890", .45)
        b += rect(1050, 560, 520, 50, "#4a1218") + "".join(circ(1070 + i * 60, 585, 5, "#ffd890") for i in range(9))
    # velvet rail beneath
    b += rect(0, 700, W, 200, "#6a1620") + rect(0, 690, W, 24, GOLD) + glow(900, 440, 700, "#ffc873", .12)
    return b


def b7_stage_actor(x, y, s=1.0):
    """Ham actor with a dagger on a lit stage (tiny, far)."""
    a = man(x, y, s, 1, coat="#6a2a6a", trousers="#e8e0d0", hair="#2a1c1c", style="short", arm=[(40, -30), (70, -86)], arm2=[(-30, 40), (-50, 90)])
    a += line(x + 70 * s, y - 330 * s, x + 90 * s, y - 380 * s, "#d8d8e0", 6)
    return a


# ------------------------------------------------------------------ scenes
def s01_estate():
    b = drawing_room(False, 3, False)
    b += g(chair(0, 0, 1.0, "#4a2e1c"), 360, 790, 1.3)
    b += sanin(405, 800, 1.35, 1, sit=True, arm=[(60, 70), (110, 100)], arm2=[(30, 70), (80, 90)])
    b += b7_papers(560, 700, 6)
    b += maria(900, 805, 1.5, -1, sit=True, arm=[(-30, 50), (-90, 20)], arm2=[(10, 60), (20, 100)])
    b += rect(0, 0, W, H, "#ffc873", e=op(.04))
    return b


def s02_bow():
    b = drawing_room(False, 3, False)
    b += rect(1340, 140, 180, 440, "#2a1a14", 8) + vgrad(1354, 154, 152, 412, "#c8d4d8", "#9ab0b8") + circ(1430, 300, 60, "#e8e0d0", e=op(.3))
    b += maria(960, 840, 1.7, -1, arm=[(-40, -20), (-90, -90)], arm2=[(-10, 60), (10, 100)], tilt=-6)
    b += sanin(480, 840, 1.6, 1, arm=[(20, 60), (22, 110)], tilt=22)
    b += rect(1250, 520, 130, 10, "#4a2e1c")
    return b


def s03_hotel():
    b = hotel_room(False, True, 24)
    b += sanin(560, 880, 1.7, 1, arm=[(40, 20), (60, -20)], arm2=[(10, 50), (30, 100)], tilt=6)
    b += g(rect(-30, -50, 60, 50, "#e6dfcf", 4), 1140, 520, 1.0) if False else ""
    b += paper_sheet(1180, 640, 150, 100, -6)
    b += glow(1150, 300, 400, "#aab4ff", .12)
    return b


def s04_secretary():
    b = b7_parlour(False, 32)
    b += secretary(430, 860, 1.7, 1, arm=[(30, 50), (50, 90)])
    b += donhof(640, 880, 1.7, 1, arm=[(30, 60), (60, 70)], tilt=4)
    b += maria(1010, 870, 1.65, -1, dress=MARIA_PINK, arm=[(-20, 60), (-60, 20)], arm2=[(0, 60), (10, 100)])
    b += sanin(1320, 880, 1.65, -1, arm=[(10, 60), (-10, 110)], tilt=-6)
    return b


def s05_sofa():
    b = b7_parlour(False, 33)
    b += sofa(640, 720, 440, "#5a2e34")
    b += maria(700, 810, 1.55, 1, sit=True, dress=MARIA_PINK, arm=[(50, 60), (100, 40)], arm2=[(10, 60), (30, 100)])
    b += sanin(560, 810, 1.4, 1, sit=True, arm=[(40, 60), (50, 100)])
    b += table(1130, 700, 230, 120, "#7a5a3a") if False else ""
    return b


def s06_news():
    b = b7_parlour(False, 34)
    b += maria(430, 880, 1.65, 1, dress=MARIA_PINK, arm=[(30, 60), (60, 40)])
    b += sanin(250, 880, 1.6, 1, arm=[(10, 60), (20, 110)], tilt=4)
    b += polozov(900, 890, 1.55, -1, arm=[(-60, 20), (-110, 0)], arm2=[(-20, 50), (-70, 10)])
    b += paper_sheet(780, 560, 130, 170, 8, "#ece6d0")
    return b


def s07_dinner():
    b = wallroom("#8a7a5a", "#7a6a4a", lit=True, night=True, win=False, seed=35, rugcol="#4a2a30")
    b += g(table(0, 0, 900, 190, "#efe8d6"), 800, 600, 1.0)
    b += samovar(560, 618, .0001) if False else ""
    b += candle(700, 600, 1.3) + candle(950, 600, 1.3)
    b += plate(520, 610, "#b8602c", 1.2) + plate(1090, 610, "#8a9a50", 1.2)
    b += circ(800, 575, 34, "#e0c040") + ell(800, 600, 40, 10, "#d8d4c8")
    b += maria(430, 870, 1.5, 1, sit=True, dress=MARIA_PINK, arm=[(50, 40), (90, -10)], arm2=[(20, 60), (60, 70)]) if False else ""
    b += g(polozov(0, 0, 1.0, -1, sit=True, seat="#4a2e1c", arm=[(-60, 40), (-100, 20)]), 1210, 890, 1.5)
    b += g(maria(0, 0, 1.0, 1, sit=True, seat="#4a2e1c", dress=MARIA_PINK, arm=[(50, 20), (90, -40)]), 380, 890, 1.5)
    b += g(sanin(0, 0, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (70, 90)]), 600, 890, 1.4)
    b += rect(0, 0, W, H, "#ffb050", e=op(.05))
    return b


def s08_carriage():
    b = sky("dusk") + hill(500, "#4a5a5a", 41, 20) + rect(0, 560, W, 340, "#8a7a62")
    b += rect(0, 540, W, 40, "#6a6a5a")
    b += g(rect(-300, -380, 600, 380, "#d8c8a0") + "".join(rect(-260 + i * 150, -330, 70, 100, "#ffc873") for i in range(4)) + rect(-60, -200, 120, 200, "#3a2a1c") + rect(-330, -400, 660, 40, "#8a5a3a"), 330, 640, 1.5)
    b += horse(1130, 780, .9, -1, "#5a3a2a") + horse(1360, 790, .9, -1, "#4a3020")
    b += g(rect(-120, -150, 240, 100, "#2a2a3a", 14) + rect(-100, -240, 200, 100, "#2a2a3a", 14) + carriage_wheel(-80, -40, 48) + carriage_wheel(80, -40, 48) + rect(-80, -230, 70, 70, "#ffc873", e=op(.6)), 900, 800, 1.5, -1)
    b += coachman(1020, 740, 1.2, -1, sit=True, arm=[(-40, 40), (-80, 50)]) if False else ""
    b += maria(660, 870, 1.55, 1, dress=MARIA_PINK, arm=[(30, 60), (60, 70)])
    b += sanin(540, 880, 1.5, 1, arm=[(30, 60), (60, 70)])
    b += polozov(300, 880, 1.5, 1) if False else ""
    b += lamp(185, 600, .3, "#ffc873", halo=True) if False else ""
    return b


def s09_theatre():
    b = vgrad(0, 0, W, H, "#2a0c12", "#4a1620")
    # rows of boxes on the far wall
    for row in range(3):
        for i in range(8):
            x = 80 + i * 190
            y = 80 + row * 150
            b += rect(x, y, 150, 110, "#1a0608") + rect(x - 6, y + 100, 162, 14, GOLD) + ell(x + 75, y + 70, 24, 28, "#6a4a40", op(.5)) if (i + row) % 3 == 0 else rect(x, y, 150, 110, "#1a0608") + rect(x - 6, y + 100, 162, 14, GOLD)
    b += glow(800, 320, 900, "#ffc873", .25)
    b += path("M800 130 L820 190 L780 190 Z", GOLD) + circ(800, 210, 46, "#ffd890", op(.7)) + line(800, 0, 800, 130, GOLD, 4)
    b += rect(0, 520, W, 380, "#3a1018") + "".join(rect(60 + i * 160, 600 + (i % 2) * 20, 110, 60, "#6a1620", 12) for i in range(10))
    # front: our box rail with Maria and Sanin from behind-ish
    b += rect(0, 700, W, 200, "#6a1620") + rect(0, 690, W, 24, GOLD)
    b += sofa(800, 900, 560, "#7a2a34")
    b += maria(880, 900, 1.9, 1, sit=True, arm=[(20, 70), (40, 100)], arm2=[(10, 60), (20, 100)]) if False else ""
    b += g(sanin(0, 0, 1.0, 1, sit=True, arm=[(30, 60), (50, 90)]), 640, 930, 1.5)
    b += g(maria(0, 0, 1.0, 1, sit=True, arm=[(20, 70), (40, 100)]), 960, 930, 1.5)
    b += path("M1180 700 L1230 760 L1200 800", "none", "#9a9a9a", 0)
    return b


def s10_play():
    b = b7_box(True)
    b += b7_stage_actor(1330, 600, .62)
    b += g(maria(0, 0, 1.0, 1, sit=True, arm=[(30, 70), (70, 60)]), 470, 910, 1.7)
    b += g(sanin(0, 0, 1.0, 1, sit=True, arm=[(30, 60), (40, 100)]), 250, 910, 1.6)
    return b


def s11_gaston():
    b = b7_box(True)
    b += g(maria(0, 0, 1.0, 1, sit=True, arm=[(70, 20), (160, -40)], arm2=[(30, 70), (50, 100)]), 560, 910, 1.8)
    b += g(sanin(0, 0, 1.0, 1, sit=True, arm=[(30, 60), (40, 100)], tilt=-3), 260, 910, 1.6)
    # fan
    b += g(path("M0 0 L-50 -80 Q0 -110 50 -80 Z", "#f0e4c8") + line(0, 0, 0, 30, "#8a6a3a", 5), 990, 560, 1.0)
    return b


def s12_critic():
    b = b7_box(False)
    d = ""
    d += rect(900, 160, 150, 470, "#2a1210", 4) + rect(912, 172, 126, 446, "#4a1a20")
    # the door ajar with a head peeking
    d += path("M900 160 L840 190 L840 640 L900 630 Z", "#3a1216")
    d += g(circ(0, 0, 44, "#e8c8a8") + path("M-40 -10 C-46 -60 40 -64 40 -10 Z", "#7a6a50") + circ(14, -4, 4, INK) + path("M-14 22 Q4 34 20 20", "none", INK, 4) + ell(-46, 8, 10, 14, "#d8b898"), 980, 270, 1.3)
    d += rect(940, 320, 90, 120, "#1e1e24", 6) + path("M960 320 L985 380 L1010 320 Z", "#fff")
    b += '<g transform="translate(-130 0)">' + d + "</g>"
    b += g(maria(0, 0, 1.0, 1, sit=True, arm=[(110, -10), (170, -80)], arm2=[(30, 70), (50, 100)]), 470, 910, 1.7)
    b += g(sanin(0, 0, 1.0, 1, sit=True, arm=[(30, 60), (40, 100)]), 200, 910, 1.55)
    b += path("M640 660 q60 -40 110 -90 l30 20 l-100 90 Z", "#ffffff", e=op(.9)) if False else ""
    return b


def s13_hands():
    b = b7_box(True)
    b += glow(500, 520, 500, "#ffb890", .2)
    b += g(maria(0, 0, 1.0, 1, sit=True, arm=[(40, 70), (100, 90)], arm2=[(30, 70), (10, 100)], tilt=-4), 480, 910, 1.9)
    b += g(sanin(0, 0, 1.0, -1, sit=True, arm=[(-30, 70), (-80, 90)], tilt=4), 880, 910, 1.8)
    b += circ(520, 640, 12, SKIN)
    return b


def s14_shawl():
    b = b7_box(False)
    b += rect(0, 0, W, H, "#ffc873", e=op(.06))
    b += maria(640, 900, 1.9, 1, arm=[(10, 70), (-10, 100)], arm2=[(0, 60), (10, 100)], tilt=-4)
    b += path("M560 560 C640 520 780 540 820 640 L840 800 C760 820 640 820 580 790 Z", "#c8a050", e=op(.9))
    b += sanin(480, 900, 1.75, 1, arm=[(50, -20), (110, -80)], arm2=[(40, -10), (90, -40)])
    b += donhof(1280, 890, 1.7, -1, arm=[(0, 70), (-4, 100)], tilt=-3) + g(rect(-14, -330, 28, 30, "#c03030", 14), 1280, 890, 1.7) if False else ""
    b += donhof(1300, 890, 1.7, -1, arm=[(-30, 70), (-30, 100)], tilt=-5)
    b += man(1100, 890, 1.6, 1, coat="#1e1e24", hair="#9a8a70", style="short", wide=.8, tall=.9, tilt=8, arm=[(20, 60), (40, 80)]) if False else ""
    return b


def s15_ride():
    b = vgrad(0, 0, W, H, "#10142a", "#1a1a38") + glow(1300, 250, 500, "#ffc873", .15)
    # carriage interior
    b += rect(0, 0, W, H, "#2a1c24") + rect(160, 80, 1280, 760, "#4a2a34", 40) + rect(220, 140, 1160, 80, "#1a1e30")
    b += rect(400, 200, 320, 260, "#101830") + "".join(circ(450 + i * 120, 260 + (i % 2) * 60, 3, "#ffffff") for i in range(5)) + glow(1200, 300, 300, "#ffd890", .25)
    b += rect(240, 640, 1120, 160, "#6a3a46", 24) + rect(300, 520, 1000, 160, "#5a2e3a", 30)
    b += g(maria(0, 0, 1.0, -1, sit=True, dress=MARIA_PINK, arm=[(-40, 60), (-90, 60)], tilt=-6), 1050, 880, 1.8)
    b += g(sanin(0, 0, 1.0, 1, sit=True, arm=[(30, 60), (40, 100)]), 580, 880, 1.7)
    b += glow(800, 400, 700, "#ffc873", .08)
    return b


def s16_stairs():
    b = rect(0, 0, W, H, "#2a2018") + "".join(rect(x, 0, 14, 700, "#3a2e22", 0, op(.6)) for x in range(20, W, 100))
    b += rect(0, 640, W, 260, "#4a2018") + "".join(rect(300 + i * 40, 560 - i * 32, 900 - i * 80, 28, "#6a3a30") for i in range(8))
    b += rect(1180, 150, 260, 460, "#2a1c14", 6) + rect(1190, 160, 240, 440, "#9a7a40", e=op(.35))
    b += glow(1000, 480, 600, "#ffc873", .5)
    # waiter-ish candelabrum bearer
    b += g(rect(-3, -190, 6, 180, GOLD) + rect(-40, -202, 80, 10, GOLD) + "".join(rect(dx - 5, -240, 10, 40, "#f4efe2") + path(f"M{dx} -272 C{dx+10} -254 {dx+6} -246 {dx} -244 C{dx-6} -246 {dx-8} -256 {dx} -272 Z", "#ffd04a") for dx in (-36, -12, 12, 36)), 1250, 780, 1.4)
    b += servant(1380, 900, 1.7, -1, arm=[(-60, 20), (-90, -70)], coat="#4a3a2a") if False else ""
    b += g(man(0, 0, 1.0, -1, coat="#5a3a2a", hair="#d8b070", style="short", wide=.95, arm=[(-60, 20), (-80, -80)], tilt=0, shirt="#ffffff", apron=False), 1380, 900, 1.6)
    b += maria(780, 870, 1.8, 1, arm=[(30, 60), (70, 40)], tilt=-5)
    b += sanin(470, 900, 1.65, 1, arm=[(30, 60), (40, 100)])
    return b


def s17_letter():
    b = hotel_room(False, True, 25)
    b += glow(800, 560, 700, "#ffc873", .25)
    b += g(sanin(0, 0, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(80, 70), (120, 20)], arm2=[(40, 70), (100, 40)], tilt=6), 560, 880, 1.7)
    b += paper_sheet(780, 590, 110, 150, -10, "#f6f0e0") if False else ""
    return b


def s18_bed():
    b = wall("#6a5a44", "#5a4a34", "#2e1c14", 640) + window(1160, 120, 240, 320, ("#0e1230", "#2a2c58"), rain=False, seed=26, curtain="#3a2a30", garden=False)
    b += glow(320, 560, 500, "#ffc873", .3) + bed(620, 780, 1.6, "#6a2c34")
    b += g(rect(-4, 0, 8, 100, "#4a2e1c"), 1000, 760, 1.0)
    b += g(sanin(0, 0, 1.0, 1, sit=True, arm=[(20, 70), (30, 90)]), 420, 800, 0.001) if False else ""
    b += ell(600, 664, 60, 24, "#f4efe2") + circ(520, 640, 40, SKIN) + path("M480 630 C480 590 560 590 570 640 C540 620 510 620 490 650 Z", "#7a5232")
    b += candle(1080, 640, 1.0) if False else ""
    b += rect(990, 620, 160, 14, "#4a2e1c") + candle(1070, 620, 1.1)
    b += rect(0, 0, W, H, "#10142a", e=op(.18))
    return b


SCENES = [
    ("XXXVII", 1, "b7_01_estate_bargain", s01_estate),
    ("XXXVII", 5, "b7_02_two_days_bow", s02_bow),
    ("XXXVIII", 1, "b7_03_sanin_hotel", s03_hotel),
    ("XXXVIII", 4, "b7_04_secretary_dohnhof", s04_secretary),
    ("XXXVIII", 12, "b7_05_pink_sofa", s05_sofa),
    ("XXXVIII", 17, "b7_06_polozov_news", s06_news),
    ("XXXVIII", 25, "b7_07_dinner", s07_dinner),
    ("XXXVIII", 37, "b7_08_carriage_door", s08_carriage),
    ("XXXIX", 1, "b7_09_theatre_hall", s09_theatre),
    ("XXXIX", 5, "b7_10_german_play", s10_play),
    ("XXXIX", 11, "b7_11_monsieur_gaston", s11_gaston),
    ("XXXIX", 42, "b7_12_critic_at_door", s12_critic),
    ("XXXIX", 52, "b7_13_freedom_hands", s13_hands),
    ("XL", 5, "b7_14_shawl_dohnhof", s14_shawl),
    ("XL", 10, "b7_15_night_carriage", s15_ride),
    ("XL", 27, "b7_16_candelabrum_stairs", s16_stairs),
    ("XL", 28, "b7_17_gemma_letter", s17_letter),
    ("XL", 29, "b7_18_sanin_in_bed", s18_bed),
]

ALT = {
    "b7_01_estate_bargain": "In a Wiesbaden drawing room Sanin, papers in hand, describes his estate to Maria Nikolaevna, who sits on the sofa and listens.",
    "b7_02_two_days_bow": "Maria Nikolaevna laughs and raises a hand while Sanin, flustered, bows to take his leave; a tall mirror reflects the room.",
    "b7_03_sanin_hotel": "Alone in his hotel room Sanin stands thinking, a hand to his brow, uneasy about Gemma and the strange day.",
    "b7_04_secretary_dohnhof": "Sanin arrives at Maria's rooms and meets a tall fair embassy secretary and the officer Dönhof, who greets him with a smirk.",
    "b7_05_pink_sofa": "Maria Nikolaevna in a pink silk dress sits close to Sanin on a sofa and talks to him about Paris.",
    "b7_06_polozov_news": "Polozov comes in holding a newspaper to tell of Prince Gromoboy's death, while Maria and Sanin look at him.",
    "b7_07_dinner": "At a candlelit dinner Maria tells stories while Polozov eats attentively and Sanin listens, a pineapple on the table.",
    "b7_08_carriage_door": "At dusk before the hotel Maria Nikolaevna and Sanin go out to the waiting carriage with its horses.",
    "b7_09_theatre_hall": "In the shabby Wiesbaden theatre Sanin and Maria sit in a box, with tiers of boxes and a hanging chandelier beyond.",
    "b7_10_german_play": "From their dim box Maria and Sanin watch a ranting actor with a dagger on the stage during a dull German play.",
    "b7_11_monsieur_gaston": "Maria, with a fan in hand, tells Sanin of her tutor Monsieur Gaston and the Latin she learned from him.",
    "b7_12_critic_at_door": "A critic's head pokes through the box door; Maria waves him away with a handkerchief while Sanin looks on.",
    "b7_13_freedom_hands": "In the dark box Maria lays her hand on Sanin's and speaks earnestly of freedom as the play goes on below.",
    "b7_14_shawl_dohnhof": "After the play Sanin drapes a shawl over Maria's shoulders while the angry officer Dönhof watches from the side.",
    "b7_15_night_carriage": "Maria and Sanin ride home in a dark carriage; she laughs and asks him to ride out with her tomorrow.",
    "b7_16_candelabrum_stairs": "On the lit hotel staircase Maria whispers until tomorrow to Sanin as a servant holds a four-candle candelabrum.",
    "b7_17_gemma_letter": "In his hotel room by the lamp Sanin reads Gemma's letter, frightened and relieved at once.",
    "b7_18_sanin_in_bed": "By a candle at night Sanin lies in bed, hurrying to sleep so he will not have to think of Gemma.",
}
FX = {"b7_07_dinner": "flicker", "b7_16_candelabrum_stairs": "flicker", "b7_17_gemma_letter": "flicker", "b7_18_sanin_in_bed": "flicker", "b7_03_sanin_hotel": "flicker"}
