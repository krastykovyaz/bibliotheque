# Picture author 5: chapters XII (the Zakhlebinin dacha) and XIII (the drive home, "pokvitaemtes").
from characters import *
from picreg import pic, scene

GIRL = [("#c8a0b8", "#8a5a3a"), ("#9ab8d0", "#5a3a22"), ("#d0b890", "#c08a4a"), ("#a8c0a0", "#3a2a1c"), ("#d8a8a0", "#d8b070"), ("#b0a8d0", "#6a4a30")]


def n5_girl(x, y, s=1.0, flip=1, k=0, **kw):
    d, h = GIRL[k % len(GIRL)]
    return woman(x, y, s * .96, flip, **{**dict(dress=d, hair=h, style="bun" if k % 2 else "short"), **kw})


def n5_dacha(x, y, s=1.0, lit=False, doors=True):
    """Big wooden dacha of odd taste with a glazed balcony; (x, y) = ground under its middle."""
    b = rect(-380, -300, 760, 300, "#d9c58a") + "".join(rect(-380 + i * 38, -300, 3, 300, "#b8a468") for i in range(20))
    b += rect(-470, -230, 120, 230, "#cdb87a") + path("M-490 -226 L-410 -310 L-330 -226 Z", "#6a3a2a") + rect(300, -380, 150, 380, "#d2be84") + path("M285 -376 L375 -470 L465 -376 Z", "#6a3a2a")
    b += path("M-400 -296 L-300 -400 L300 -400 L400 -296 Z", "#7a4230") + rect(-150, -440, 70, 50, "#d9c58a") + path("M-160 -436 L-115 -490 L-70 -436 Z", "#6a3a2a")
    for dx in (-330, -250, 190, 330, 380):
        b += rect(dx, -250, 44, 70, "#ffc873" if lit else "#56606e") + line(dx + 22, -250, dx + 22, -180, "#d9c58a", 4)
    b += rect(-190, -150, 380, 14, "#8a6a44") + rect(-190, -150, 380, 150, "#b09a62", e=op(.35))
    for dx in range(-180, 190, 36):
        b += rect(dx, -142, 8, 142, "#e8dcc0")
    if doors:
        b += "".join(rect(-140 + i * 84, -250, 62, 100, "#ffc873" if lit else "#7f8a98") + line(-109 + i * 84, -250, -109 + i * 84, -150, "#e8dcc0", 4) for i in range(4))
    b += rect(-200, -255, 400, 10, "#e8dcc0") + rect(-190, -12, 380, 12, "#cfc6b0") + "".join(rect(-196 + i * 80, -255, 9, 110, "#e8dcc0") for i in range(6))
    return g(b, x, y, s)


def n5_bench(x, y, w=300, col="#6a4a2c", h=62):
    return rect(x - w / 2, y - h, w, 14, col) + rect(x - w / 2, y - h - 60, w, 10, col) + rect(x - w / 2 + 12, y - h - 60, 10, h + 60, col) + rect(x + w / 2 - 22, y - h - 60, 10, h + 60, col)


def n5_hedge(y0=380, seed=3):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), y0 + r.uniform(0, 160), r.uniform(70, 140), r.uniform(50, 90), r.choice(["#34502c", "#3c5a30", "#2c4626"])) for _ in range(40))


def n5_box(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-28, -18, 56, 36, "#3a2a5a", 6) + rect(-24, -14, 48, 6, "#5a4a7a") + circ(0, 4, 8, GOLD) + circ(0, 4, 4, "#fff0b0") + "</g>"


def n5_garden(seed=6, time="day"):
    return garden_alley(time, seed, False) 


@pic("12_01_dacha_arrival")
def p():
    b = sky("day") + hill(500, "#7a8a6a", 5, 20) + grass(560, seed=5) + tree(120, 640, 460, seed=2) + tree(1500, 650, 440, seed=3) + n5_dacha(800, 640, 1.25)
    b += path("M760 650 L840 650 L1100 900 L440 900 Z", "#cdbb90") + rect(700, 640, 200, 20, "#9a8a64") + rect(560, 640, 560, 12, "#b8a880", e=op(.0))
    b += zakhlebinin(960, 730, 1.15, -1, arm=[(30, 60), (70, 78)]) + velchaninov(640, 800, 1.2, arm=[(30, 60), (80, 80)]) + pavel(480, 820, 1.1, hat=True)
    return b


scene("XII", 1, "12_01_dacha_arrival", "Velchaninov and Pavel Pavlovich arrive at the big wooden Zakhlebinin dacha, where the stately old councillor greets Velchaninov warmly.")


@pic("12_02_the_many_girls")
def p():
    b = drawing_room() + lady(560, 790, 1.15, 1, dress="#7a6a7a", wide=1.5, hair="#8a7a6a") + velchaninov(380, 870, 1.35, arm=[(26, 56), (50, 94)])
    b += katerina(790, 770, 1.0, -1) + alexandra(1010, 790, 1.05, -1) + nadya(1200, 830, 1.2, -1) + n5_girl(1340, 790, 1, -1, 1) + marya_n(900, 860, 1.1, -1) + n5_girl(1470, 830, 1.1, -1, 2) + n5_girl(660, 760, .95, 1, 3) + n5_girl(1130, 760, .9, -1, 4)
    return b


scene("XII", 4, "12_02_the_many_girls", "In the drawing room Velchaninov is presented to the stout, sleepy Madame Zakhlebinina while ten or twelve girls drift in and out around him.")


@pic("12_03_the_bracelet")
def p():
    b = wallroom("#8e8462", "#80765a", lit=True, seed=4) + zakhlebinin(1330, 880, 1.5, -1, arm=[(20, 70), (10, 110)]) + nadya(930, 880, 1.7, -1, arm=[(10, 70), (-4, 110)], arm2=[(-4, 66), (6, 110)]) + pavel(520, 880, 1.65, hat=False, arm=[(50, 60), (120, 40)])
    b += n5_box(718, 560, 1.7) + glow(718, 560, 90, "#fff0b0", .3)
    return b


scene("XII", 5, "12_03_the_bracelet", "Pavel Pavlovich grins as he holds out a jeweller's case to the unwilling young Nadya, while her father looks on sternly.")


@pic("12_04_velchaninov_talks")
def p():
    b = drawing_room(seed=5) + zakhlebinin(1240, 870, 1.3, -1, sit=True, seat="#4a2e1c") + lady(380, 790, 1.2, 1, dress="#7a6a7a", wide=1.5, hair="#8a7a6a")
    b += velchaninov(760, 880, 1.55, arm=[(40, 20), (100, -40)], arm2=[(-20, 60), (10, 100)]) + katerina(1000, 800, 1.1, -1) + nadya(1130, 850, 1.3, -1) + n5_girl(540, 800, 1, 1, 2) + alexandra(580, 860, 1.2, 1)
    return b


scene("XII", 9, "12_04_velchaninov_talks", "Velchaninov takes the whole drawing room with a lively tale while the old councillor and the girls listen.")


@pic("12_05_the_piano")
def p():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, seed=6) + g(piano(0, 0, 1.0), 720, 700, 1.6) + katerina(430, 800, 1.2, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (120, 80)])
    b += velchaninov(1160, 880, 1.5, -1, arm=[(10, 70), (-10, 110)]) + nadya(1380, 880, 1.5, -1, arm=[(-10, 60), (-20, 80)], arm2=[(-10, 60), (-20, 80)])
    return b


scene("XII", 11, "12_05_the_piano", "Katerina Fedoseyevna plays the piano in the hall while Velchaninov listens and the small dark Nadya stands scowling beside him.")


@pic("12_06_garden_stroll")
def p():
    b = garden_alley("day", 7) + n5_dacha(1330, 560, .55) + woman(1260, 470, .42, 1, dress="#7a6a7a", wide=1.4, sit=True) 
    b += velchaninov(760, 840, 1.5, arm=[(30, 60), (60, 90)]) + n5_girl(540, 800, 1.2, 1, 1) + marya_n(1010, 800, 1.2, -1) + nadya(1190, 880, 1.3, -1) + n5_girl(330, 880, 1.2, 1, 4)
    b += predposylov(220, 760, .95, 1, coat="#3a3a4a") + specs(220, 760, .95)
    return b


scene("XII", 21, "12_06_garden_stroll", "The whole party strolls through the garden before dinner, Velchaninov among the girls and the neighbouring students, while the mother dozes on the balcony.")


@pic("12_07_nadya_and_velchaninov")
def p():
    b = garden_alley("day", 8) + tree(140, 700, 520, seed=9) + velchaninov(780, 880, 1.7, arm=[(20, 70), (40, 110)]) + nadya(1080, 880, 1.8, -1, arm=[(10, 60), (-30, 40)])
    b += pavel(210, 760, 1.0, 1, hat=False, tilt=6) + circ(1200, 190, 10, "#fff", op(0))
    return b


scene("XII", 30, "12_07_nadya_and_velchaninov", "In the garden Velchaninov chats with the quick little Nadya, while Pavel Pavlovich hovers uneasily among the trees behind them.")


@pic("12_08_dinner")
def p():
    b = wall("#8e8462", "#80765a", "#3a251c", 560) + window(1220, 60, 260, 300, ("#aebcc8", "#dce0dc"), rain=False, seed=3) + frame(200, 100, 220, 160, "#5a4a60")
    b += zakhlebinin(1340, 840, 1.35, -1, sit=True, seat="#4a2e1c") + n5_girl(660, 840, 1.3, 1, 1, sit=True, seat="#4a2e1c") + katerina(870, 840, 1.3, 1, sit=True, seat="#4a2e1c") + lady(420, 840, 1.3, 1, sit=True, seat="#4a2e1c", dress="#7a6a7a", wide=1.4, hair="#8a7a6a")
    b += pavel(1090, 840, 1.45, 1, sit=True, seat="#4a2e1c", tilt=10) + marya_n(1010, 840, 1.6, 1, arm=[(30, -50), (50, -80)]) + g(table(0, 0, 1400, 230, "#e9e2d0"), 800, 640, 1.0)
    b += plate(480, 665, s=1) + plate(760, 675, s=1) + plate(1040, 668, s=1) + plate(1290, 676, s=1) + cup(640, 650) + cup(900, 652) + samovar(870, 646, .8)
    return b


scene("XII", 33, "12_08_dinner", "At the festive dinner Pavel Pavlovich chokes on his wine and the quick Marya Nikitishna raises her hand to thump him on the back.")


@pic("12_09_sleeve")
def p():
    b = n5_garden(9) + n5_hedge(300, 4) + velchaninov(640, 890, 1.9, arm=[(30, 60), (60, 100)]) + pavel(1020, 890, 1.9, -1, arm=[(50, 60), (130, 36)], tilt=-4)
    return b


scene("XII", 46, "12_09_sleeve", "On a quiet side path Pavel Pavlovich seizes Velchaninov by the sleeve and whispers furiously.")


@pic("12_10_proverbs_game")
def p():
    b = garden_alley("day", 10) + n5_bench(400, 800, 380, h=116) + n5_bench(1130, 800, 380, h=116)
    b += n5_girl(330, 800, 1.2, 1, 1, sit=True) + n5_girl(480, 800, 1.2, 1, 0, sit=True) + n5_girl(1050, 800, 1.2, -1, 5, sit=True) + nadya(1220, 800, 1.3, -1, sit=True)
    b += velchaninov(760, 880, 1.45, -1, arm=[(10, 70), (-10, 110)]) + marya_n(930, 590, .6, 1) + predposylov(180, 880, 1.25, 1, coat="#3a3a4a") + specs(180, 880, 1.25)
    return b


scene("XII", 57, "12_10_proverbs_game", "The party sits on garden benches for the proverb game while Marya Nikitishna walks far off to be sent out of earshot.")


def n5_fence_big(y=560):
    return "".join(rect(x, y - 190, 34, 190, "#7a6040") + path(f"M{x} {y-190} L{x+17} {y-208} L{x+34} {y-190} Z", "#7a6040") for x in range(-10, W, 40)) + rect(0, y - 150, W, 12, "#5a4430") + rect(0, y - 60, W, 12, "#5a4430")


def n5_arbor(x, y, s=1.0):
    b = rect(-170, -300, 340, 16, "#6a4a2c") + path("M-200 -296 L0 -400 L200 -296 Z", "#7a4a34") + rect(-170, -300, 14, 300, "#6a4a2c") + rect(156, -300, 14, 300, "#6a4a2c")
    b += "".join(line(-160 + i * 40, -284, -120 + i * 40, -130, "#8a6a44", 5) for i in range(9)) + rect(-156, -130, 312, 12, "#6a4a2c") + rect(-150, -68, 300, 14, "#5a3c24")
    return g(b, x, y, s)


@pic("12_11_pavel_at_the_fence")
def p():
    b = garden_alley("day", 12) + n5_hedge(380, 6) + rect(0, 380, W, 250, "#2e4626", e=op(.0)) + n5_fence_big(600) + vgrad(0, 600, W, 300, "#5a7a44", "#2e4a28") + tufts(13, 620, 900, 30, "#8aaa5a")
    b += pavel(1200, 800, 1.5, -1, hat=False, arm=[(0, 70), (0, 110)]) + n5_arbor(420, 740, .8) + n5_girl(470, 700, .7, 1, 4, hair="#c0602a") + n5_girl(330, 700, .7, 1, 1) + marya_n(600, 720, .8, 1) + nadya(760, 760, .9, 1)
    return b


scene("XII", 65, "12_11_pavel_at_the_fence", "Pavel Pavlovich stands stiffly with his face to the garden fence as he was told, while the red-haired Nastya watches him from the arbor and the girls whisper.")


@pic("12_12_by_the_pond")
def p():
    b = pond_bg("day", 14) + katerina(520, 880, 1.7, 1, arm=[(30, 60), (70, 40)]) + nadya(900, 880, 1.6, -1, arm=[(20, 60), (50, 20)]) + marya_n(1120, 860, 1.4, -1) + n5_girl(1300, 830, 1.25, -1, 4, hair="#c0602a", arm=[(10, -40), (-10, -80)]) + n5_girl(1450, 800, 1.1, -1, 2)
    return b


scene("XII", 69, "12_12_by_the_pond", "At the far end of the garden by the pond the gentle Katerina scolds the girls for their cruel game, and Nadya kisses her to coax her back.")


@pic("12_13_pavel_pale")
def p():
    b = n5_garden(15) + n5_hedge(300, 7) + velchaninov(540, 1200, 2.4, arm=[(30, 60), (80, 90)]) + pavel(1060, 1160, 2.5, -1, arm=[(50, 60), (120, 30)], tilt=-4)
    return b


scene("XII", 73, "12_13_pavel_pale", "Pavel Pavlovich, white with anger and chattering his teeth, draws Velchaninov aside again, blaming him for the humiliation at the fence.")


@pic("12_14_face_at_the_window")
def p():
    b = sky("day") + hill(500, "#7a8a6a", 6, 20) + grass(600, seed=6) + n5_dacha(900, 650, 1.5, doors=False) + rect(1180, 230, 170, 190, "#e8dcc0", 6) + rect(1196, 246, 138, 158, "#3a424e")
    b += rect(1218, 376, 94, 28, "#1c1c22") + circ(1265, 338, 32, "#e8d6c6") + path("M1236 326 Q1265 304 1294 326", "none", "#b9a888", 6) + path("M1250 352 Q1265 366 1282 350", "none", "#7a3a3a", 4) + circ(1276, 330, 3, INK) + line(1196, 325, 1334, 325, "#e8dcc0", 6) + line(1265, 246, 1265, 404, "#e8dcc0", 6)
    b += lady(560, 880, 1.5, 1, wide=1.5, dress="#7a6a7a", hair="#8a7a6a", arm=[(30, -20), (60, -70)]) + n5_girl(820, 860, 1.4, 1, 1, arm=[(30, -10), (70, -60)]) + marya_n(980, 800, 1.2, 1) + nadya(400, 890, 1.3, 1)
    return b


scene("XII", 79, "12_14_face_at_the_window", "Locked into the mezzanine by the girls, Pavel Pavlovich peers out of an upper window with a face twisted by rage while the mother and the girls look up from the garden.")


@pic("12_15_in_the_arbor")
def p():
    b = n5_garden(16) + n5_arbor(800, 800, 2.0) + velchaninov(620, 890, 1.75, arm=[(40, -20), (50, -80)], arm2=[(30, -20), (50, -80)]) + nadya(1000, 890, 1.85, -1, arm=[(20, 60), (60, 40)])
    return b


scene("XII", 85, "12_15_in_the_arbor", "In the garden arbor Nadya declares excitedly that she will never marry Pavel Pavlovich, and Velchaninov waves his hands in dismay.")


@pic("12_16_the_blue_spectacles")
def p():
    b = n5_garden(17) + n5_hedge(280, 8) + ell(1280, 780, 260, 140, "#2c4626") + velchaninov(470, 890, 1.7, 1, arm=[(10, 70), (30, 110)]) + predposylov(1020, 890, 1.85, -1, coat="#3a3a4a", arm=[(40, -30), (70, -60)]) + specs(1020, 890, 1.85, -1) + nadya(1340, 890, 1.6, -1, arm=[(-30, 40), (-90, 30)])
    return b


scene("XII", 91, "12_16_the_blue_spectacles", "A shaggy student in blue spectacles bursts from the bushes to demand the bracelet, and Nadya hauls him off by the sleeve.")


def n5_piano_room(seed=3):
    return drawing_room(night=True, seed=seed)


@pic("12_17_nadya_sings")
def p():
    b = wallroom("#8a7c60", "#7c7054", lit=True, night=True, seed=3, rugcol="#5a2a3c", wx=1200) + g(piano(0, 0, 1.0), 640, 700, 1.6) + katerina(340, 810, 1.25, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (120, 80)])
    b += lamp(1000, 700, .9, "#e0a04a") + nadya(900, 880, 1.7, 1, arm=[(30, 40), (70, 20)], arm2=[(20, 40), (50, 10)]) + velchaninov(1260, 880, 1.5, -1, sit=True, seat="#4a2e1c") + pavel(1500, 870, 1.1, -1, tilt=6)
    return b


scene("XII", 101, "12_17_nadya_sings", "After dinner over tea Nadya sings two simple romances at the piano, while Velchaninov listens and Pavel Pavlovich hovers by the door.")


@pic("12_18_the_glinka_romance")
def p():
    b = wallroom("#8a7c60", "#7c7054", lit=True, night=True, seed=9, rugcol="#5a2a3c", wx=1200) + lamp(1330, 700, .9, "#e0a04a") + g(piano(0, 0, 1.0), 560, 700, 1.5) + katerina(240, 810, 1.25, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (120, 80)])
    b += velchaninov(780, 880, 1.75, 1, arm=[(30, 20), (60, -10)]) + nadya(960, 880, 1.7, -1, arm=[(10, 60), (-10, 80)]) + n5_girl(1150, 840, 1.2, -1, 2) + n5_girl(1260, 880, 1.3, -1, 5) + lady(1440, 880, 1.2, -1, dress="#7a6a7a", wide=1.5, hair="#8a7a6a")
    return b


scene("XII", 104, "12_18_the_glinka_romance", "Velchaninov sings an old Glinka romance, addressing it to Nadya alone at his elbow, while the girls crowd round the piano.")


@pic("12_19_pavel_bursts_out")
def p():
    b = drawing_room(night=True, seed=11) + zakhlebinin(1180, 870, 1.45, -1, arm=[(10, 70), (0, 110)]) + lady(1450, 870, 1.25, -1, dress="#7a6a7a", wide=1.5, hair="#8a7a6a") + nadya(300, 880, 1.5, 1, arm=[(10, 60), (0, 80)])
    b += pavel(780, 890, 1.8, -1, arm=[(50, -30), (90, -90)], arm2=[(40, -20), (70, -80)], tilt=-6) + velchaninov(520, 890, 1.6, 1, arm=[(40, 40), (90, 50)])
    return b


scene("XII", 113, "12_19_pavel_bursts_out", "Old Zakhlebinin is taken aback by the romance, and Pavel Pavlovich leaps forward like a madman until Velchaninov draws him aside.")


@pic("12_20_departure")
def p():
    b = sky("dusk") + hill(520, "#4a5a54", 5, 20) + grass(620, ("#4e6a44", "#26402a"), 5) + tree(100, 680, 440, seed=4) + n5_dacha(520, 680, .95, lit=True)
    b += "".join(n5_girl(380 + i * 70, 505, .42, 1, i + 2, arm=[(10, -30), (20, -60)]) for i in range(4))
    b += path("M300 700 L1600 760 L1600 900 L200 900 Z", "#8a7a5a", e=op(.8)) + horse(1490, 800, 1.1, 1) + tarantass(1000, 860, 1.4, 1)
    b += velchaninov(990, 800, .95, 1, sit=True) + pavel(1100, 800, .95, 1, sit=True, hat=True, tilt=4) + rect(870, 740, 330, 70, "#4a3a2a", 8)
    return b


scene("XII", 120, "12_20_departure", "At the evening's end Velchaninov and Pavel Pavlovich drive away in a carriage while the girls call from the balcony for him to come again.")


def n5_street_dusk(seed=2):
    r = R(seed)
    b = vgrad(0, 0, W, 600, "#2e3446", "#6a6e7c", "#a89a86") + clouds(seed, 6, 40, 260, "#3a3e4c", .8)
    for i in range(9):
        x, h, c = i * 190 - 40, r.uniform(300, 440), r.choice(["#3e3a40", "#4a4440", "#383a44"])
        b += rect(x, 640 - h, 180, h, c) + "".join(rect(x + 22 + (j % 3) * 52, 640 - h + 30 + (j // 3) * 70, 30, 44, "#e8c070" if r.random() < .3 else "#262a34") for j in range(int(h / 70) * 3 - 3))
    b += vgrad(0, 640, W, 260, "#4a463e", "#26221e") + rect(0, 636, W, 10, "#5a564a")
    return b


def n5_bolt(x, y):
    return path(f"M{x} {y} L{x-30} {y+120} L{x+4} {y+120} L{x-50} {y+280}", "none", "#f6f0d0", 6, op(.9)) + glow(x - 20, y + 140, 260, "#e8e8ff", .25)


@pic("13_01_the_drive_home")
def p():
    b = n5_street_dusk(3) + n5_bolt(1250, 40) + horse(1290, 800, 1.35, 1) + droshky(900, 830, 1.9, 1)
    b += velchaninov(790, 790, 1.15, 1, sit=True, arm=[(20, 70), (40, 100)]) + pavel(980, 790, 1.15, 1, sit=True, hat=False, tilt=3, arm=[(20, 60), (10, 20)]) + rect(660, 640, 410, 40, "#3a2a1c", 8)
    return b


scene("XIII", 1, "13_01_the_drive_home", "Velchaninov, sour with regret, rides home through the dusk beside the silent Pavel Pavlovich as distant lightning flickers over the city.", fx="rain")


def n5_flat(seed=5, rain_=True):
    return wallroom("#7a7054", "#6c6248", lit=True, night=True, seed=seed, rugcol="#4a2a30", curtain="#4a3438", wx=1250, rain_=rain_)


@pic("13_02_candles_and_armchair")
def p():
    b = n5_flat(5) + g(table(0, 0, 360, 150, "#6a4a30"), 880, 700, 1.0) + candle(830, 700, 1.1) + candle(950, 706, .9) + chair(420, 840, 1.5, "#5a3a2a")
    b += pavel(470, 830, 1.5, 1, sit=True, hat=False, arm=[(30, 40), (70, 60)]) + velchaninov(1150, 890, 1.7, -1, arm=[(0, 60), (-20, 80)], arm2=[(0, 50), (-30, 70)]) + glow(880, 520, 520, "#ffc873", .25)
    return b


scene("XIII", 15, "13_02_candles_and_armchair", "In Velchaninov's rooms he lights the candles; Pavel Pavlovich sinks straight into an armchair while Velchaninov stands before him, frowning.", fx="flicker")


@pic("13_03_pokvitaemtes")
def p():
    b = n5_flat(6) + g(table(0, 0, 420, 150, "#6a4a30"), 800, 760, 1.0) + candle(700, 760, 1.2) + glow(800, 560, 480, "#ffc873", .25)
    b += pavel(430, 1060, 2.4, 1, arm=[(26, 70), (52, 104)], arm2=[(10, 60), (46, 98)]) + velchaninov(1200, 1100, 2.3, -1, arm=[(0, 60), (-20, 90)], arm2=[(10, 60), (0, 90)])
    b += rect(960, 700, 26, 60, "#2a3a2a", 4) + rect(966, 672, 14, 34, "#2a3a2a") + rect(1010, 724, 26, 36, "#cfd6e4", 4) + rect(1050, 724, 26, 36, "#cfd6e4", 4)
    return b


scene("XIII", 24, "13_03_pokvitaemtes", "Pavel Pavlovich, hands clasped and shining with relief, admits that he is only an eternal husband, and Mavra brings in a bottle of champagne with two glasses.", fx="flicker")


@pic("13_04_the_bracelet_case")
def p():
    b = study(night=True, seed=7) + chair(980, 800, 1.5, "#5a3a2a") + pavel(1010, 790, 1.55, -1, sit=True, arm=[(40, 40), (90, 60)]) + cup(1010, 560, .6)
    b += velchaninov(480, 890, 1.75, 1, arm=[(10, 70), (30, 120)], arm2=[(20, 40), (60, 90)]) + n5_box(560, 700, 1.3, 8)
    return b


scene("XIII", 39, "13_04_the_bracelet_case", "Pavel Pavlovich hopefully explains that he must marry and has only been testing his effect on the girls, while Velchaninov feels the bracelet case in his coat pocket.", fx="flicker")


@pic("13_05_i_loved_you")
def p():
    b = vgrad(0, 0, W, H, "#2a2220", "#120e10") + glow(800, 420, 800, "#ffc873", .22) + pavel(560, 1100, 2.7, 1, arm=[(40, 70), (80, 120)], arm2=[(30, 60), (70, 110)], tilt=-3) + velchaninov(1180, 1150, 2.5, 1, arm=[(0, 70), (10, 110)])
    b += candle(860, 600, 1.0)
    return b


scene("XIII", 63, "13_05_i_loved_you", "Pavel Pavlovich, chin trembling, confesses in a hurried whisper that he loved Velchaninov all that year in T., while Velchaninov, flushed and angry, turns his face away.", fx="flicker")


@pic("13_06_the_little_grave")
def p():
    b = n5_flat(8, rain_=False) + rect(0, 0, W, H, "#0a0814", e=op(.35)) + pavel(520, 890, 1.8, 1, arm=[(10, 70), (30, 110)], tilt=-5) + velchaninov(1000, 890, 1.8, -1, arm=[(0, 60), (-10, 80)])
    b += rect(1360, 300, 150, 420, "#2a2230", 6) + rect(1376, 316, 118, 388, "#1a1620") + path("M1400 700 L1400 420 L1470 420 L1470 700 Z", "#0d0b12", e=op(.5)) + glow(1435, 380, 200, "#fff0c0", .3)
    b += circ(300, 200, 130, "#1a1c2a", e=op(.8)) + ell(300, 260, 100, 28, "#3a4a36") + rect(296, 150, 8, 100, "#c8c0b0") + rect(272, 172, 56, 8, "#c8c0b0") + candle(800, 700, 1.0)
    return b


scene("XIII", 67, "13_06_the_little_grave", "Pavel Pavlovich asks, white-faced, whether Velchaninov knows what a little grave means to him, and then an unexpected ring sounds at the door.", fx="flicker")
