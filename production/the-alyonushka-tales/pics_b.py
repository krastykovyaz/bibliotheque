"""Pictures 32-63: Sparrow and Ruff, the last Fly, Crow and Canary."""
from aly_kit import *

def riverbg(seed, y=600):
    r = R(seed)
    return daysky() + hills(y - 20, "#a8d878", "#8cc868", "#c4e8a0") + water(y, "#8ccde0", "#5aaac8") + reeds(r, (60, 130, 1500, 1570), y + 200)

# ------------------------------------------------------------------------------------------------- Sparrow and Ruff
@pic("32_river", "Sparrow Sparrowich sits on a branch over the river and chats with Ruff Ruffovich, who looks up from the water", [[.35, .35], [.65, .8], [.5, .55]])
def p32():
    b = riverbg(32) + line("M0 380 Q300 420 700 470 M300 420 q80 -60 170 -50", "#9a6a46", 28) + "".join(ell(x, y, 34, 15, "#6cbf72") for x, y in ((420, 350), (480, 375), (180, 370), (600, 450), (720, 465))) + sparrow(540, 450, 1.2)
    b += fish(1060, 730, 1.7, -1) + "".join(circ(x, y, r_, "none", 'stroke="#fff" stroke-width="5"') for x, y, r_ in ((930, 660, 16), (950, 620, 11))) + lily(1350, 660, 1.1, True)
    return svg(b, *SUMMER)

@pic("33_chimney", "On the roof Yasha the jolly chimney sweep eats his bread while Sparrow Sparrowich picks up the crumbs", [[.4, .5], [.7, .65], [.82, .35]])
def p33():
    b = daysky(160) + rooftop(640) + chimney(1250, 640, 1.5) + sweep(620, 640, 1.6, "smile", (-80, -90), (80, -130), True) + bread(500, 495, .6) + sparrow(940, 690, .9, -1) + crumbs(33, 12, 780, 1000, 690, 730) + notes(((800, 230), (880, 300)))
    return svg(b, *SUMMER)

@pic("34_icehole", "In winter the shivering Sparrow calls down a hole in the ice, and the sleepy Ruff answers from the dark water", [[.35, .55], [.6, .78], [.8, .3]], "snow")
def p34():
    b = snowbg(34, 540) + ell(900, 760, 380, 100, "#3f6a98") + ell(900, 750, 360, 84, "#4a7cac") + fish(940, 762, 1.2, -1, "#c8b070", "sad") + zzz(1010, 620, .9, "#fff") + sparrow(450, 760, 1.4, 1, True, True)
    return svg(b, *SNOWSKY)

@pic("35_noise", "Ducks, a goose, swallows, a crow and pigeons clamour over the river while Yasha walks down whistling", [[.55, .35], [.2, .65], [.7, .75]])
def p35():
    b = riverbg(35, 620) + ground(820, "#a8d878") + sweep(240, 860, 1.35, "smile", (-60, -80), (70, -110), False) + notes(((340, 460),))
    for x, y, f in ((620, 250, 1), (1000, 170, -1), (1320, 330, -1), (820, 420, 1)):
        b += bird(x, y, 1.5, f, "#5a6a98", "#fff", "#f2a626", song=True)
    b += duck(640, 720, 1.2, 1, fly=0, beak_open=True) + goose(1040, 740, 1.2, -1) + crow(1300, 730, 1.3, -1, False) + tit(860, 600, .9) + duck(1140, 420, .8, -1, fly=1)
    return svg(b, *SUMMER)

@pic("36_angry", "Sparrow Sparrowich, with every feather on end, hops above the water and scolds Ruff Ruffovich, who is hiding a grin", [[.35, .45], [.7, .75], [.82, .35]])
def p36():
    b = riverbg(36) + stump(500, 760, 1.5) + sparrow(500, 610, 1.9, 1, True, True) + fish(1150, 730, 1.5, -1) + fish(1420, 810, .6, -1, "#a8b8c8", "open", False) + fish(900, 840, .55, -1, "#e8a860", "smile", False)
    b += path("M900 640 q30 -40 60 -6 q30 34 60 -6", "none", 'stroke="#e88a8a" stroke-width="22" stroke-linecap="round"') + line("M660 330 l60 -40 M690 400 l70 -8", "#e08a2a", 11)
    return svg(b, *SUMMER)

@pic("37_judge", "Yasha sits on the bank with his bundle of bread and holds court between the birds and the fish", [[.5, .5], [.2, .7], [.8, .75]])
def p37():
    b = riverbg(37, 600) + ground(790, "#a8d878") + stump(760, 800, 1.2) + sweep(760, 730, 1.45, "smile", (-100, -130), (100, -150), False) + rect(900, 770, 150, 22, "#c8c0b0", 10) + bread(975, 772, .8)
    b += sparrow(380, 820, 1.1, 1, True) + duck(160, 830, 1.1) + crow(560, 870, .8) + fish(1200, 700, 1.1, -1) + fish(1420, 760, .65, -1, "#a8b8c8", "open", False)
    return svg(b, *SUMMER)

@pic("38_snipe", "A little Sandpiper on thin legs steps out in front of the birds to tell the sweep the truth about the worm", [[.45, .65], [.75, .5], [.18, .65]])
def p38():
    b = riverbg(38, 600) + ground(770, "#a8d878") + snipe(660, 850, 2.2) + sweep(1150, 860, 1.45, "open", (-110, -130), (70, -90), False, 1) + duck(180, 840, 1.2) + duck(340, 800, .9) + goose(1450, 840, 1.0, -1)
    b += line("M850 810 q30 -30 60 0 t60 0", "#e8888a", 20)
    return svg(b, *SUMMER)

@pic("39_breadgone", "Sparrow Sparrowich flies off with the crust of bread, and birds hurry after him while the fish wait below", [[.7, .3], [.35, .35], [.6, .8]])
def p39():
    b = riverbg(39, 640) + sparrow(1180, 320, 1.4, 1, True) + bread(1310, 230, .9) + line("M960 330 h-70 M980 390 h-90", "#fff", 9) + duck(560, 380, 1.2, 1, fly=1) + bird(820, 250, 1.8, 1, "#5a6a98", "#fff") + bird(340, 270, 1.5, 1, "#8a8a98", "#d8d8e8") + crow(700, 540, 1.1) + tit(250, 500, 1.0)
    b += crumbs(39, 22, 900, 1350, 420, 650) + fish(1100, 760, 1.0, -1) + fish(800, 820, .7, 1, "#a8b8c8", "open", False) + fish(1380, 830, .6, -1, "#e8a860", "open", False)
    return svg(b, *SUMMER)

@pic("40_alyonushka", "Alyonushka stands on the river bank beside the laughing chimney sweep and the little Sandpiper, holding an apple", [[.35, .55], [.65, .55], [.82, .75]])
def p40():
    b = riverbg(40, 600) + ground(770, "#a8d878") + alyonushka(520, 850, 1.45, "smile", rh=(100, -130)) + circ(670, 658, 34, "#e8483a") + line("M670 626 q4 -20 18 -24", "#6a4a2a", 6) + sweep(960, 860, 1.5, "smile", (-90, -110), (70, -90), False) + snipe(1300, 860, 1.3, -1) + flowers(R(40), 30, 0, 1600, 830, 895)
    return svg(b, *SUMMER)

# ------------------------------------------------------------------------------------------------- The last Fly
def summerroom(seed):
    b = room("#fff0d0", "#d99a5e", 690, False)
    b += rect(420, 90, 760, 460, "#bfe9ff", 16) + tree(560, 560, 300, "#58b36a") + tree(1030, 560, 260, "#6cc072") + path("M420 550 Q800 480 1180 550 Z", "#a8d878") + sun(900, 180, 40)
    b += rect(420, 90, 760, 460, "none", 16, 'stroke="#c8864a" stroke-width="22"') + rect(400, 550, 800, 34, "#a8744a", 10)
    b += path("M420 90 L250 130 V590 L420 550 Z", "#dff2ff", 'opacity=".8" stroke="#c8864a" stroke-width="14"') + path("M1180 90 L1350 130 V590 L1180 550 Z", "#dff2ff", 'opacity=".8" stroke="#c8864a" stroke-width="14"')
    return b

@pic("41_summer", "The windows stand wide open to the summer garden, and the happy little Fly sails in with other flies", [[.5, .35], [.2, .55], [.8, .6]])
def p41():
    b = summerroom(41) + fly(800, 380, 1.9, 1, bow=True) + fly(330, 300, .8) + fly(1390, 250, .9, -1) + fly(1050, 220, .6, -1) + fly(520, 190, .55) + flowerface(260, 880, "tulip", 1.2) + notes(((960, 300),))
    return svg(b, "#fff0d0", "#fff6e6")

@pic("42_garden", "In the garden the little Fly admires the lilac while the red-nosed gardener waters the flower beds", [[.3, .35], [.65, .55], [.45, .8]])
def p42():
    b = daysky() + meadow(620, 42, 40) + fence(0, 1600, 640, 90) + "".join(circ(200 + a, 360 + c, 34, "#c890e8") for a, c in ((0, 0), (44, -30), (-40, -20), (20, 40), (-22, 30), (6, -60))) + line("M210 420 V700", "#6a8a4a", 22) + ell(150, 560, 80, 36, "#58b36a") + ell(280, 600, 80, 36, "#58b36a")
    b += person(1100, 840, 1.55, "#6a9a58", hat="cap", hat_col="#e8c86a", beard="#b08a60", mood="smile", lh=(-110, -90), rh=(70, -80)) + circ(1100, 520, 17, "#e8685a")
    b += g(930, 700, 1, -1, rect(-60, -70, 120, 100, "#8ab0d0", 16) + line("M-50 -70 q50 -60 100 0", "#6a90b0", 12) + line("M60 -20 L140 -70", "#8ab0d0", 20)) + "".join(circ(x, y, 7, "#7ac0ee") for x, y in ((760, 650), (740, 700), (790, 710), (750, 760)))
    b += "".join(flowerface(x, 880, k, .75) for x, k in ((420, "tulip"), (540, "daisy"), (680, "pink"), (1440, "tulip"))) + fly(640, 290, 1.5, 1, bow=True)
    return svg(b, *SUMMER)

@pic("43_breakfast", "Alyonushka drinks milk and eats a bun at the table, leaving drops and crumbs for the delighted Fly", [[.35, .5], [.65, .65], [.78, .3]])
def p43():
    b = kitchen(43) + alyonushka(500, 800, 1.7, "smile", rh=(100, -110)) + table(850, 890, 1.45, False) + bread(850, 610, 1.1) + g(660, 612, 1, 1, rect(-34, -90, 68, 90, "#fff", 14, 'stroke="#9ab0e0" stroke-width="6"')) + crumbs(43, 16, 920, 1160, 600, 612) + ell(1220, 610, 40, 10, "#fff") + fly(1140, 540, .9, -1, bow=True) + fly(1250, 330, .8, -1)
    return svg(b, "#fff0d0", "#fff6e6")

@pic("44_jam", "Aunt Olya stirs a big pan of berry jam, jars shine on the shelf, and flies gather round hopefully", [[.45, .55], [.2, .2], [.75, .6]])
def p44():
    b = kitchen(44) + cook(440, 850, 1.7, "smile", (-70, -100), (120, -130)) + table(960, 890, 1.35, False) + g(960, 636, 1, 1, path("M-170 -80 Q-150 20 0 20 Q150 20 170 -80 Z", "#d8a050") + ell(0, -80, 170, 40, "#c83a5a") + "".join(circ(a, c, 16, "#e0486a") for a, c in ((-80, -84), (-20, -96), (50, -76), (100, -90), (10, -70))) + line("M170 -70 L270 -100", "#8a5a3a", 20))
    b += line("M645 628 L860 540", "#a8744a", 16) + fly(1000, 400, 1.2, 1, bow=True) + fly(1290, 440, .8, -1) + fly(820, 300, .6) + jar(1440, 870, 1.2)
    return svg(b, "#fff0d0", "#fff6e6")

@pic("45_kitchen", "The kitchen is full of busy flies, and the cook throws up her hands at them", [[.5, .5], [.2, .3], [.8, .4]])
def p45():
    r = R(45); b = kitchen(45) + cook(760, 860, 1.75, "open", (-130, -210), (130, -210)) + table(1250, 890, 1.0, True)
    for _ in range(26):
        x, y = r.randint(60, 1540), r.randint(70, 620)
        if not (580 < x < 940 and y > 320):
            b += fly(x, y, r.uniform(.4, .75), r.choice((1, -1)))
    return svg(b, "#fff0d0", "#fff6e6")

@pic("46_saucers", "The cook sets out little saucers of sweet paper, and our Fly looks at them doubtfully from the side", [[.55, .75], [.25, .4], [.8, .5]])
def p46():
    b = kitchen(46) + cook(1250, 840, 1.55, "smile", (-130, -110), (60, -90)) + table(640, 890, 1.7, False) + saucer(340, 556, 1.1) + saucer(640, 556, 1.1) + saucer(920, 556, 1.1) + fly(320, 330, 1.6, 1, "sad", bow=True) + fly(660, 510, .65, -1) + fly(900, 508, .65)
    return svg(b, "#fff0d0", "#fff6e6")

@pic("47_glasstraps", "Three shining glass domes stand on saucers on the table, and the wary Fly keeps far away from them", [[.55, .65], [.2, .3], [.8, .65]])
def p47():
    b = kitchen(47, 200) + table(900, 890, 1.7, False) + glassdome(600, 550) + glassdome(900, 550) + glassdome(1200, 550) + fly(300, 330, 1.8, 1, "cross", bow=True)
    return svg(b, "#fff0d0", "#fff6e6")

@pic("48_autumnwindow", "Rain runs down the closed window and yellow leaves fly past, while the Fly sits inside looking out", [[.5, .4], [.35, .65], [.75, .7]], "rain")
def p48():
    r = R(48); b = room("#e8d8d0", "#b8845a", 690, False) + rect(400, 80, 800, 500, "#a8b8cc", 16) + tree(620, 590, 340, "#e8a840") + tree(1050, 590, 300, "#d8783a")
    b += "".join(line(f"M{r.randint(410,1190)} {r.randint(90,520)} l-14 42", "#e8f0fa", 5) for _ in range(70)) + "".join(ell(r.randint(430, 1170), r.randint(110, 540), 17, 10, r.choice(("#f0a040", "#e0683a", "#e8c040"))) for _ in range(14))
    b += rect(400, 80, 800, 500, "none", 16, 'stroke="#c8864a" stroke-width="24"') + line("M800 80 V580 M400 300 H1200", "#c8864a", 16) + rect(370, 580, 860, 40, "#a8744a", 10) + fly(560, 530, 1.4, 1, "sad", bow=True) + fly(1100, 550, .7, -1, "sad")
    return svg(b, "#e8d8d0", "#f4ece0")

@pic("49_snow", "The Fly presses to the window and gazes at the first snow covering the whole garden in white", [[.5, .4], [.33, .6], [.8, .75]], "snow")
def p49():
    r = R(49); b = room("#ffe0c8", "#c8905a", 690, False) + rect(360, 70, 880, 520, "#c4dcf2", 16) + path("M360 480 Q800 400 1240 480 V590 H360 Z", "#fff") + pine(560, 540, 300, "#5a9a7a", True) + pine(1100, 540, 340, "#4a8a6a", True) + "".join(circ(r.randint(380, 1220), r.randint(90, 520), r.randint(5, 10), "#fff") for _ in range(80))
    b += rect(360, 70, 880, 520, "none", 16, 'stroke="#c8864a" stroke-width="24"') + rect(330, 590, 940, 40, "#a8744a", 10) + fly(640, 520, 1.8, 1, "open", bow=True) + jar(1420, 880, 1.1)
    return svg(b, "#ffe0c8", "#fff0e0")

@pic("50_lonely", "In the warm lamp-lit room the last Fly sits all alone on the table, looking lonely", [[.45, .65], [.7, .3], [.2, .4]])
def p50():
    b = room("#7a6a98", "#8a5a48", 690, False) + glow(1050, 340, 430, .9) + table(800, 890, 1.7, False) + g(1050, 564, 1, 1, rect(-60, -50, 120, 50, "#d8a050", 14) + line("M0 -50 V-130", "#d8a050", 16) + path("M-110 -120 Q-80 -240 0 -246 Q80 -240 110 -120 Z", "#ffd878"))
    b += fly(560, 512, 1.7, 1, "sad", bow=True) + rect(130, 110, 280, 320, "#27326a", 20, 'stroke="#c8864a" stroke-width="14"') + moon(270, 220, 40) + "".join(circ(x, y, 6, "#fff") for x, y in ((170, 320), (240, 380), (330, 300), (360, 390), (200, 160)))
    return svg(b, *NIGHT)

@pic("51_spider", "A friendly-looking spider in his silvery web invites the Fly, who keeps her distance and shakes her head", [[.7, .4], [.28, .55], [.5, .3]])
def p51():
    b = room("#d8c8e8", "#a8745a", 760, False) + web(1220, 260, 330) + spider(1180, 340, 1.8) + fly(430, 520, 2.1, 1, "cross", bow=True)
    return svg(b, "#d8c8e8", "#f0e4f4")

@pic("52_spring", "Spring has come: a brand new young fly buzzes in and the old Fly greets her with joy", [[.5, .45], [.25, .5], [.75, .5]])
def p52():
    b = summerroom(52) + fly(600, 400, 1.9, 1, bow=True) + fly(1020, 380, 1.4, -1, col="#8ab0d8") + path("M820 240 q-50 -70 -76 -26 q-8 42 76 96 q84 -54 76 -96 q-26 -44 -76 26 Z", "#ff8fa8") + sparkles(R(52), 18, 300, 1300, 120, 560, "#ffd84a", 22)
    return svg(b, "#fff0d0", "#fff6e6")

@pic("53_open", "Aunt Olya has opened the windows again, Alyonushka looks out, and the Fly flies off into the summer garden", [[.55, .3], [.25, .65], [.85, .6]])
def p53():
    b = summerroom(53) + alyonushka(300, 850, 1.45, "open", lh=(-70, -90), rh=(100, -190)) + cook(1420, 850, 1.3) + fly(820, 290, 1.5, 1, bow=True) + fly(660, 380, .8, 1, col="#8ab0d8") + line("M560 480 q80 -40 150 -140", "#fff", 8, 'stroke-dasharray="20 20"') + butterfly(1000, 400, 1.3)
    return svg(b, "#fff0d0", "#fff6e6")

# ------------------------------------------------------------------------------------------------- Crow and Canary
def yard(seed, snow=False):
    if snow:
        return snowbg(seed, 660)
    return daysky() + hills(620, "#a8d878", "#8cc868", "#c4e8a0") + ground(780, "#9ad070") + flowers(R(seed), 22, 0, 1600, 810, 890)

def bigbranch(y=470, leaves="#8ccc6a", seed=1, snow=False):
    r = R(seed)
    b = rect(40, 0, 150, 900, "#f6f2e8", 50) + "".join(rect(40, k, 80, 18, "#4a4036", 6) for k in (90, 250, 600, 760)) + line(f"M180 {y+30} Q600 {y} 1100 {y+10}", "#e8e0d0", 40)
    if snow:
        b += line(f"M180 {y+8} Q600 {y-22} 1100 {y-8}", "#fff", 16)
    else:
        b += "".join(ell(r.randint(0, 560), r.randint(0, 200), 56, 30, leaves) for _ in range(30))
    return b

@pic("54_crow", "The big Crow sits on a birch branch cawing, while Vaska the cat almost tumbles off the fence", [[.35, .4], [.78, .65], [.55, .5]])
def p54():
    b = yard(54) + fence(900, 1600, 740, 150) + bigbranch(470, seed=54) + crow(560, 480, 2.2, 1, False) + g(1260, 560, 1, 1, cat(0, 40, 1.5, -1, "#c8a070", "open"), -14) + notes(((780, 240), (860, 320)), "#4a4a58")
    return svg(b, *SUMMER)

@pic("55_chase", "A flock of sparrows chases a little yellow bird through the garden, with the Crow flying after them", [[.75, .4], [.45, .4], [.2, .35]])
def p55():
    b = yard(55) + bush(1350, 830, 2.4, "#58b36a", "#c890e8") + canary(1250, 340, 1.4)
    for x, y, s in ((880, 300, .6), (730, 440, .7), (620, 250, .55), (950, 500, .55), (520, 400, .6), (800, 170, .5)):
        b += sparrow(x, y, s, 1, True, True)
    b += crow(250, 360, 1.7, 1, False) + path("M200 290 Q80 160 20 190 Q90 250 190 330 Z", "#2a2a38") + line("M1100 330 h-70 M1130 390 h-60", "#fff", 9)
    return svg(b, *SUMMER)

@pic("56_canary", "Under a lilac bush the Crow tilts her head and questions the small yellow Canary", [[.6, .65], [.3, .55], [.8, .45]])
def p56():
    b = yard(56) + bush(1100, 800, 3.6, "#58b36a", "#c890e8") + crow(520, 840, 2.8) + canary(1080, 830, 1.9, -1)
    return svg(b, *SUMMER)

@pic("57_nest", "The Crow and the Canary sit side by side in one big nest high in the birch", [[.5, .5], [.7, .4], [.2, .3]])
def p57():
    b = daysky() + bigbranch(640, seed=57) + crow(650, 600, 2.2) + canary(950, 600, 1.8, -1, True)
    b += path("M420 540 Q440 700 800 700 Q1160 700 1180 540 Q800 620 420 540 Z", "#a8783a") + "".join(line(f"M{430+i*52} {560+(i%3)*34} q70 30 150 -6", "#c8985a" if i % 2 else "#7a5428", 9) for i in range(12))
    b += notes(((1100, 350), (1180, 290)))
    return svg(b, *SUMMER)

@pic("58_snatch", "The Crow swoops past the sparrows and snatches a crust of bread, while the Canary looks on from the fence", [[.55, .4], [.5, .8], [.83, .45]])
def p58():
    b = yard(58) + fence(1050, 1600, 740, 150) + canary(1320, 590, 1.4, -1) + crow(620, 440, 2.3) + path("M540 340 Q420 190 360 230 Q430 300 530 380 Z", "#2a2a38") + bread(790, 270, .9)
    b += sparrow(420, 850, .9, 1, True, True) + sparrow(700, 870, .8, -1, True, True) + sparrow(900, 840, .75, -1, True) + crumbs(58, 14, 460, 800, 840, 880)
    return svg(b, *SUMMER)

@pic("59_rain", "Autumn rain pours down; the wet little Canary shivers on the branch beside the unbothered Crow", [[.6, .45], [.35, .4], [.5, .8]], "rain")
def p59():
    r = R(59); b = cloud(300, 100, 2.2, "#b8bccc") + cloud(900, 80, 2.4, "#a8aec0") + cloud(1400, 120, 2.0, "#b8bccc") + hills(660, "#c8b870", "#b0a060", "#d8c880") + bigbranch(520, "#e8a840", 59)
    b += crow(560, 530, 2.2) + canary(900, 530, 1.7, -1) + line("M952 380 q14 14 0 28 M830 400 q-14 14 0 28", "#6a7ab0", 7) + "".join(line(f"M{r.randint(0,1600)} {r.randint(150,860)} l-16 48", "#e8f0fa", 5) for _ in range(110))
    return svg(b, "#9aa4bc", "#dcdce4")

@pic("60_window", "The cold Canary flies to the window of her old home, where two new canaries sit in the warm cage", [[.65, .5], [.28, .45], [.5, .75]], "leaves")
def p60():
    r = R(60); b = rect(0, 0, 1600, 900, "#d89a58") + "".join(line(f"M0 {y} H1600", "#b87a42", 8) for y in range(80, 900, 110)) + rect(720, 140, 660, 560, "#ffe8a8", 20, 'stroke="#fff" stroke-width="28"')
    b += cage(1050, 640, 1.25, False, canary(1010 - 1050, -40, .7) + canary(1100 - 1050, -40, .7, -1)) + line("M720 400 h-0 M1050 140 V250", "#fff", 14) + rect(690, 700, 720, 44, "#fff", 10) + canary(450, 460, 1.9, 1) + "".join(ell(r.randint(0, 660), r.randint(40, 860), 20, 11, r.choice(("#f0a040", "#e0683a", "#e8c040"))) for _ in range(20))
    return svg(b, "#d89a58", "#d89a58")

@pic("61_net", "The schoolboys have spread a net with linseed on the ground, and the hungry Canary looks at it while the Crow warns her", [[.65, .7], [.3, .4], [.85, .4]], "snow")
def p61():
    b = yard(61, True) + bigbranch(420, seed=61, snow=True) + rowan(420, 440, 1.2) + rowan(760, 450, 1.1) + crow(600, 430, 1.8, 1, False) + canary(880, 840, 1.6)
    b += net(1220, 850, 440, 70) + crumbs(61, 26, 1050, 1370, 820, 860, "#a8743a") + person(1470, 690, .65, "#4a8fd0", hat="fur", hat_col="#8a5a3a", mood="smile")
    return svg(b, *SNOWSKY)

@pic("62_rescue", "The brave Crow tugs the net open with her beak and the Canary flies free", [[.45, .65], [.65, .3], [.85, .65]], "snow")
def p62():
    b = yard(62, True) + net(620, 840, 520, 130) + crow(430, 800, 2.4, 1, False) + canary(1000, 380, 1.8) + line("M820 600 q40 -130 130 -180", "#7a90b0", 9, 'stroke-dasharray="22 22"') + sparkles(R(62), 12, 850, 1180, 200, 460, "#ffd84a", 22)
    b += person(1250, 850, .95, "#4a8fd0", hat="fur", hat_col="#8a5a3a", mood="open", lh=(-100, -180), rh=(60, -80)) + person(1450, 840, .9, "#6a9a58", hat="cap", hat_col="#c8864a", mood="open", rh=(100, -180))
    return svg(b, *SNOWSKY)

@pic("63_snownest", "A quiet winter evening: the Crow tilts her head beside her snowy nest in the birch, under a pale moon", [[.45, .45], [.8, .22], [.6, .75]], "snow")
def p63():
    r = R(63); b = moon(1280, 200, 70) + snowfall_ground(760) + bigbranch(560, seed=63, snow=True) + crow(520, 570, 2.4)
    b += path("M720 520 Q740 640 930 640 Q1120 640 1140 520 Q930 580 720 520 Z", "#a8783a") + path("M730 526 Q930 470 1130 526 Q930 566 730 526 Z", "#fff") + canary(1300, 520, .0)
    b += "".join(circ(r.randint(0, 1600), r.randint(0, 880), r.randint(4, 9), "#fff") for _ in range(90))
    return svg(b, "#7a8ac0", "#d8dcf0")
