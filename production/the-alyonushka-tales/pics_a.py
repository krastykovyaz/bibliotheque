"""Pictures 01-31: the prelude, the brave Hare, the Little Bug, Mosquito and Bear, Vanka's name day."""
from aly_kit import *

# ------------------------------------------------------------------------------------------------- Prelude
@pic("01_lullaby", "Alyonushka lies asleep in her little bed in a blue night room, a grey cat curled on the floor and the moon smiling in the window", [[.35, .6], [.76, .27], [.72, .8]])
def p01():
    b = nightroom(1220, 1) + cot(520, 850, 1.45) + cat(1150, 850, 1.5, -1, "#a9b0bc") + dog(1420, 860, 1.2, "#c8905a", "#fff", -1) + zzz(560, 390, 1.1, "#e8ecff")
    return svg(b, *NIGHT)

@pic("02_gathering", "The friends from the tales gather round the bed: the sparrow taps at the window, a hare, a bear, a cat, a mouse and a starling wait for the story", [[.3, .62], [.75, .3], [.75, .75]])
def p02():
    b = nightroom(1250, 2) + sparrow(1330, 470, .8, -1) + cot(480, 850, 1.2, "smile") + bear(1000, 860, .85) + hare(1220, 870, 1.4, -1) + cat(1430, 870, 1.2, -1) + mouse(840, 880, 1.6) + cage(150, 330, .7, False, starling(150, 330, .0)) + starling(150, 325, .6)
    b += hen(90, 870, 1.1, 1, "#d8883a", True)
    return svg(b, *NIGHT)

# ------------------------------------------------------------------------------------------------- The brave Hare
@pic("03_scared", "A little white hare sits wide-eyed in the snowy forest as a lump of snow drops from a fir branch and a bird flutters up", [[.45, .65], [.72, .3], [.2, .45]], "snow")
def p03():
    b = snowbg(3) + pine(1150, 700, 560, "#4a8a6a", True) + circ(960, 330, 46, "#fff") + circ(990, 270, 26, "#fff") + line("M940 230 v-50 M990 200 v-44", "#9ab0c8", 7) + bird(300, 330, 1.8, -1) + line("M370 300 q30 -16 50 -2", "#9ab0c8", 6)
    b += hare(700, 810, 2.3, 1) + line("M540 520 l-40 -34 M600 470 l-14 -50 M860 520 l40 -34", "#7a90b0", 9)
    return svg(b, *SNOWSKY)

@pic("04_boast", "The Hare stands proudly on a tree stump and boasts, while other hares of all sizes giggle around him", [[.5, .45], [.22, .75], [.8, .72]])
def p04():
    b = daysky() + forest(R(4), 640, n=9) + ground(700) + flowers(R(4), 30, 0, 1600, 780, 890) + stump(800, 760, 1.6) + hare(790, 610, 2.0, 1, "#e8e0d0")
    b += hare(290, 800, 1.5, 1, "#c8b8a8") + hare(500, 870, 1.0, 1, "#e0d4c4") + hare(1130, 820, 1.5, -1, "#d8c8b4") + hare(1380, 870, 1.2, -1, "#bcaca0") + notes(((1000, 400), (560, 430)))
    return svg(b, *SUMMER)

@pic("05_wolf", "The grey Wolf peeps from behind a bush and a tree while the hares play, not noticing him", [[.2, .6], [.65, .7], [.85, .65]])
def p05():
    b = daysky() + forest(R(5), 640, n=9) + ground(700) + tree(150, 760, 520, "#3f9a5e") + wolf(330, 800, 1.7) + bush(250, 830, 2.4, "#4aa968") + flowers(R(5), 28, 500, 1600, 780, 890)
    b += stump(1080, 790, 1.0) + hare(1080, 690, 1.3, -1, "#e8e0d0") + hare(800, 850, 1.1, 1, "#c8b8a8") + hare(1390, 830, 1.3, -1, "#d8c8b4")
    return svg(b, *SUMMER)

@pic("06_jump", "The frightened Hare leaps high in the air right over the head of the astonished Wolf", [[.5, .35], [.5, .75], [.2, .7]])
def p06():
    b = daysky() + forest(R(6), 650, n=9) + ground(720) + flowers(R(6), 28, 0, 1600, 790, 890) + wolf(700, 830, 2.0, 1, "open")
    b += g(900, 300, 1, 1, hare(0, 60, 1.7, 1, "#e8e0d0"), -24) + line("M640 380 q80 -150 200 -140 M1040 220 q110 10 150 140", "#fff", 9, 'stroke-dasharray="26 22"')
    b += stump(250, 820, .9) + hare(1450, 860, .9, 1, "#c8b8a8")
    return svg(b, *SUMMER)

@pic("07_hero", "The hares find the brave Hare under a bush and cheer him, and he sits up proudly again", [[.5, .65], [.2, .72], [.82, .72]])
def p07():
    b = daysky() + forest(R(7), 640, n=9) + ground(700) + bush(800, 720, 3.2, "#4aa968", "#ff8fa8") + ell(800, 800, 190, 46, "#7a9a50") + hare(790, 800, 2.0, 1, "#e8e0d0")
    b += hare(330, 840, 1.5, 1, "#c8b8a8") + hare(1250, 840, 1.5, -1, "#d8c8b4") + hare(150, 880, 1.0, 1, "#bcaca0") + hare(1460, 880, 1.0, -1, "#e0d4c4") + flowers(R(7), 30, 0, 1600, 820, 895) + sparkles(R(7), 14, 560, 1040, 260, 520, "#ffd84a", 24)
    return svg(b, *SUMMER)

# ------------------------------------------------------------------------------------------------- The Little Bug
@pic("08_born", "On a sunny spring day the tiny green Little Bug stands on a leaf and looks round at the bright sky and flowers", [[.45, .55], [.85, .2], [.2, .75]])
def p08():
    b = daysky() + meadow(640, 8, 60) + line("M560 900 Q620 720 700 620", "#4a9a52", 18) + ell(780, 610, 190, 56, "#6cbf72", 'transform="rotate(-8 780 610)"') + midge(790, 530, 2.0) + flowerface(240, 880, "daisy", 1.3) + flowerface(1330, 890, "forget", 1.2)
    return svg(b, *SUMMER)

@pic("09_flower", "The Little Bug sits beside a little scarlet flower that smiles and invites her to taste its sweet juice", [[.6, .55], [.4, .4], [.2, .7]])
def p09():
    b = daysky() + meadow(640, 9, 56) + flowerface(900, 900, "rose", 2.5) + midge(600, 360, 1.9) + line("M300 300 q90 -60 160 30 t110 20", "#fff", 7, 'stroke-dasharray="20 20"') + butterfly(1350, 400, 1.6)
    return svg(b, *SUMMER)

@pic("10_bumblebee", "A big shaggy Bumblebee buzzes up to the flower, and the surprised Little Bug flies away", [[.35, .4], [.75, .45], [.5, .75]])
def p10():
    b = daysky() + meadow(640, 10, 56) + flowerface(600, 900, "rose", 2.2, "sad") + bumblebee(560, 300, 1.5, 1) + midge(1220, 360, 1.7, -1, "open") + line("M900 380 q90 -40 190 -10", "#fff", 7, 'stroke-dasharray="18 20"') + caterpillar(1300, 850, 1.2, -1)
    return svg(b, *SUMMER)

@pic("11_swarm", "Many little green bugs dance in a cheerful cloud over a pond with reeds and lilies", [[.5, .35], [.2, .7], [.8, .65]])
def p11():
    r = R(11); b = daysky() + hills(600, "#a8d878", "#8cc868", "#c4e8a0") + water(620) + reeds(r, (80, 150, 1450, 1530), 800) + lily(450, 760, 1.4, True) + lily(1100, 820, 1.2) + frog(1100, 810, 1.0)
    for x, y, s, f in ((560, 300, 1.0, 1), (760, 200, .9, -1), (940, 330, 1.2, -1), (720, 430, 1.4, 1), (1120, 230, .8, 1), (380, 240, .8, 1), (1200, 450, 1.0, -1)):
        b += midge(x, y, s, f, bow=(x == 720))
    return svg(b, *SUMMER)

@pic("12_night", "A calm night: the moon and stars shine in the water, and the little bugs rest among the reeds", [[.75, .25], [.3, .62], [.7, .8]])
def p12():
    r = R(12); b = stars(r, 60) + moon(1200, 200, 90) + water(580, "#3a5a8a", "#2a4674") + ell(1200, 740, 74, 26, "#fff3b0", 'opacity=".8"') + sparkles(r, 16, 700, 1500, 640, 880, "#fff6c0", 12)
    b += reeds(r, (90, 190, 300, 420, 520), 820, 260, 420, "#4a7a5a") + midge(330, 540, 1.7, 1) + midge(620, 700, .9, -1, "smile", "#8ab8d0", False)
    return svg(b, *NIGHT)

@pic("13_friend", "The Little Bug meets a new friend with furry feelers on a big leaf", [[.35, .55], [.65, .55], [.5, .8]])
def p13():
    b = daysky() + meadow(640, 13, 50) + ell(800, 700, 480, 90, "#6cbf72") + line("M330 700 H1270", "#4a9a52", 9) + midge(600, 590, 2.1, 1) + midge(1020, 590, 2.1, -1, "smile", "#8ab0e0", True, False)
    b += path("M800 330 q-60 -80 -90 -30 q-10 50 90 110 q100 -60 90 -110 q-30 -50 -90 30 Z", "#ff8fa8")
    return svg(b, *SUMMER)

@pic("14_wintersleep", "Autumn leaves fall; the two little bugs sleep snugly in the thick dry grass beside their tiny eggs", [[.4, .7], [.65, .7], [.5, .3]], "leaves")
def p14():
    r = R(14); b = cloud(300, 150, 1.4, "#e8e4ec") + cloud(1100, 130, 1.2, "#e8e4ec") + hills(640, "#e0c878", "#c8a860", "#ecd890")
    b += ell(800, 790, 520, 100, "#c89a50") + midge(640, 720, 1.8, 1, "sleep") + midge(980, 740, 1.5, -1, "sleep", "#8ab0e0", True, False) + "".join(ell(x, y, 14, 18, "#fff8e0") for x, y in ((790, 800), (820, 820), (760, 822), (840, 795)))
    b += reeds(r, (240, 330, 1250, 1360), 880, 200, 300, "#b89040") + "".join(ell(r.randint(0, 1600), r.randint(60, 880), 18, 10, r.choice(("#f0a040", "#e0683a", "#e8c040")), f'transform="rotate({r.randint(0,170)})"' if False else "") for _ in range(36)) + zzz(900, 520, 1.2)
    return svg(b, "#d8d0e4", "#fbe8d0")

# ------------------------------------------------------------------------------------------------- Mosquito and Bear
@pic("15_komar_sleep", "Mosquito Mosquitovich dozes under a broad leaf in the sunny marsh", [[.45, .55], [.85, .2], [.2, .75]])
def p15():
    r = R(15); b = sun(1360, 150, 80) + hills(640, "#9ac870", "#80b860", "#b8dc90") + water(680, "#8ac8a8", "#68a888") + reeds(r, (80, 180, 1350, 1460, 1540), 820)
    b += line("M900 900 Q940 560 800 380", "#4a9a52", 20) + path("M380 440 Q600 200 1060 340 Q880 470 380 440 Z", "#5ab060") + line("M400 436 Q700 350 1040 342", "#3f8a4a", 8)
    b += ell(700, 700, 200, 44, "#5aa85a") + mosquito(690, 630, 2.3, 1, "sleep", True) + zzz(850, 540, 1.1)
    return svg(b, *SUMMER)

@pic("16_bear_marsh", "A huge shaggy bear sleeps in the thick marsh grass while worried little mosquitoes fly around him", [[.42, .65], [.7, .3], [.2, .3]])
def p16():
    r = R(16); b = daysky() + hills(640, "#9ac870", "#80b860", "#b8dc90") + water(700, "#8ac8a8", "#68a888") + ell(740, 810, 520, 90, "#80b860") + bear(700, 820, 1.8, 1, "sleep", "lie") + reeds(r, (90, 190, 270, 1380, 1480), 890) + zzz(1100, 420, 1.3)
    b += swarm(16, 11, 120, 1500, 110, 330, .8, "open")
    return svg(b, *SUMMER)

@pic("17_bear_talk", "Brave little Mosquito Mosquitovich shouts at the nose of the big bear, who opens one sleepy eye", [[.65, .6], [.28, .35], [.5, .8]])
def p17():
    r = R(17); b = daysky() + hills(640, "#9ac870", "#80b860", "#b8dc90") + water(700, "#8ac8a8", "#68a888") + ell(940, 820, 560, 90, "#80b860") + bear(1020, 830, 2.0, -1, "smile", "lie") + reeds(r, (90, 190, 1500), 890)
    b += mosquito(390, 380, 2.2, 1, "cross", True) + line("M500 270 q30 -30 20 -70 M545 300 q50 -20 66 -60", "#e08a2a", 9)
    return svg(b, *SUMMER)

@pic("18_army", "The whole mosquito army flies in a long column behind Mosquito Mosquitovich over the marsh", [[.75, .35], [.35, .4], [.5, .8]])
def p18():
    r = R(18); b = daysky(220) + hills(640, "#9ac870", "#80b860", "#b8dc90") + water(700, "#8ac8a8", "#68a888") + reeds(r, (70, 150, 1470, 1540), 890)
    b += swarm(18, 24, 90, 980, 150, 600, .85, "smile", 1) + mosquito(1260, 360, 2.2, 1, "cross", True) + lily(600, 800, 1.4, True) + frog(600, 795, 1.1)
    return svg(b, *SUMMER)

@pic("19_birch", "The bear waves a whole birch tree, but the little mosquitoes dodge it easily", [[.45, .55], [.8, .3], [.2, .25]])
def p19():
    r = R(19); b = daysky() + hills(640, "#9ac870", "#80b860", "#b8dc90") + ground(740, "#80b860") + reeds(r, (90, 190, 1450, 1540), 890)
    b += bear(640, 850, 1.45, 1, "cross") + g(780, 640, 1, 1, birch(0, 0, 480) + "".join(line(f"M0 0 q{a*.4} 20 {a} 56", "#8a5a3a", 12) for a in (-60, -20, 24, 64)), 52) + swarm(19, 12, 130, 1500, 90, 300, .8) + mosquito(1250, 430, 1.7, -1, "smile", True) + bush(1250, 860, 1.6)
    return svg(b, *SUMMER)

@pic("20_bear_tree", "The bear has climbed up a tree like an acrobat and sits on a thick branch while the mosquitoes circle below and above", [[.45, .4], [.75, .3], [.25, .75]])
def p20():
    r = R(20); b = daysky() + hills(660, "#9ac870", "#80b860", "#b8dc90") + ground(790, "#80b860") + reeds(r, (90, 190, 1450, 1540), 890)
    b += rect(640, 160, 120, 700, "#9a6a46", 40) + circ(700, 130, 230, "#58b36a") + circ(470, 180, 140, "#6cc072") + circ(930, 190, 150, "#4aa968") + rect(560, 500, 520, 54, "#9a6a46", 27)
    b += bear(900, 520, .9, 1, "cross") + swarm(20, 15, 140, 1480, 380, 760, .75) + mosquito(1270, 270, 1.6, -1, "smile", True)
    return svg(b, *SUMMER)

@pic("21_frog", "A wise green frog sits on a tussock and talks to the tired bear", [[.3, .65], [.65, .55], [.5, .25]])
def p21():
    r = R(21); b = daysky() + hills(640, "#9ac870", "#80b860", "#b8dc90") + water(720, "#8ac8a8", "#68a888") + ell(430, 800, 200, 60, "#80b860") + frog(430, 790, 2.4) + ell(1060, 830, 330, 60, "#80b860") + bear(1060, 830, 1.35, -1, "smile") + reeds(r, (80, 170, 1470, 1540), 890) + swarm(21, 6, 300, 1450, 90, 300, .6)
    return svg(b, *SUMMER)

@pic("22_victory", "The bear trots home to the forest while the happy mosquitoes dance over their marsh", [[.8, .6], [.3, .35], [.3, .8]])
def p22():
    r = R(22); b = daysky(180) + hills(620, "#9ac870", "#80b860", "#b8dc90") + "".join(pine(x, 690, h) for x, h in ((1250, 340), (1390, 420), (1530, 360))) + water(720, "#8ac8a8", "#68a888") + reeds(r, (80, 170, 260, 700), 890)
    b += ground(800, "#80b860") + bear(1150, 820, .95, 1, "smile") + line("M960 800 h-60 M980 740 h-80", "#fff", 8) + swarm(22, 16, 120, 780, 150, 560, .85) + mosquito(520, 330, 1.9, 1, "smile", True) + notes(((300, 260), (760, 190)))
    return svg(b, *SUMMER)

# ------------------------------------------------------------------------------------------------- Vanka's name day
@pic("23_drum", "Vanka, a toy boy in a red shirt, welcomes everyone to his name day beside a drum and trumpets", [[.45, .55], [.75, .7], [.2, .7]])
def p23():
    b = toyroom(23) + bunting() + vanka(700, 830, 1.8, "smile", (-100, -170), (100, -170)) + drum(1120, 830, 1.5) + trumpet(240, 520, 1.5) + trumpet(300, 700, 1.2) + notes(((420, 330), (980, 380), (1360, 520), (180, 380)))
    return svg(b, "#fde2ea", "#fff6e6")

@pic("24_dolls", "Two dolls, blue-eyed Anya and black-eyed Katya, sit on the toy sofa while a one-legged clown and the spinning top join them", [[.35, .55], [.7, .6], [.85, .65]])
def p24():
    b = toyroom(24) + bunting() + sofa(520, 830, 1.5) + doll(370, 700, 1.3, "#6a9ad8", "#3f7fd0", "#f2c860", "smile", True, nose=True) + doll(680, 700, 1.3, "#e87a9a", "#2a2028", "#6a3f24", "smile", False) + clown(1080, 830, 1.35) + top(1380, 800, 1.2)
    return svg(b, "#fde2ea", "#fff6e6")

@pic("25_guests", "Petrushka arrives with his wife, the doctor, the big-nosed puppet and the toy animals", [[.25, .6], [.55, .6], [.82, .75]])
def p25():
    b = toyroom(25) + bunting() + petrushka(260, 820, 1.35, "smile", (-90, -170), (80, -90)) + matryona(500, 830, 1.2) + doctor(720, 830, 1.25) + gypsy(940, 820, 1.25)
    b += bear(1180, 840, .5) + hare(1330, 860, 1.0, -1) + goat(1460, 860, .9, -1, "#c8c8d0") + duck(1060, 880, .8)
    return svg(b, "#fde2ea", "#fff6e6")

@pic("26_dance", "Everybody dances at the party: the bear with the little broom, the spinning top with the silver spoon, and the clown turns somersaults", [[.25, .6], [.55, .65], [.8, .45]])
def p26():
    b = toyroom(26) + bunting() + bear(300, 830, .95) + broom(490, 830, 1.35) + top(800, 810, 1.25, "smile", -12) + spoon(1010, 830, 1.35) + g(1300, 340, 1.1, 1, clown(0, 160, 1.0), 150) + shoe(1300, 850, 1.0, -1) + notes(((130, 330), (680, 340), (920, 250), (1480, 560)))
    return svg(b, "#fde2ea", "#fff6e6")

@pic("27_feast", "The toys sit round a long table laid with their pretend feast", [[.5, .6], [.2, .5], [.8, .5]])
def p27():
    b = toyroom(27) + bunting() + vanka(800, 700, 1.25) + doll(330, 720, 1.05) + petrushka(530, 710, 1.05) + matryona(1070, 710, 1.05) + doctor(1280, 720, 1.05) + hare(130, 790, 1.2) + clown(1480, 800, 1.0)
    b += table(800, 890, 1.35) + spoon(1080, 640, .45)
    return svg(b, "#fde2ea", "#fff6e6")

@pic("28_cubes", "Black-eyed Katya whispers to Anya while the wooden building blocks tumble in to join the party", [[.35, .55], [.75, .7], [.5, .3]])
def p28():
    b = toyroom(28) + bunting() + doll(420, 830, 1.5, "#e87a9a", "#2a2028", "#6a3f24", "smile", False) + doll(680, 830, 1.5, "#6a9ad8", "#3f7fd0", "#f2c860", "open", nose=True)
    b += block(1060, 840, 1.4, "#ff9c5a", "o", -8) + block(1220, 840, 1.4, "#6cbf72", "t", 6) + block(1140, 712, 1.4, "#8fb4f0", "s", -4) + block(1400, 840, 1.2, "#c78cff", "o", 12) + ell(550, 340, 70, 50, "#fff") + notes(((530, 355),))
    return svg(b, "#fde2ea", "#fff6e6")

@pic("29_scuffle", "A great muddle at the party: pillows and blocks fly and the toys tumble about, more funny than fierce", [[.3, .55], [.65, .55], [.5, .8]])
def p29():
    r = R(29); b = toyroom(29) + bunting() + g(360, 650, 1, 1, petrushka(0, 150, 1.25, "open", (-100, -200), (100, -180)), -22) + g(720, 660, 1, 1, doctor(0, 150, 1.25, "open", (-100, -190), (100, -200)), 18) + g(1100, 440, 1, 1, clown(0, 160, 1.0, "open"), 120) + vanka(1370, 840, 1.25, "open", (-100, -200), (100, -190))
    b += "".join(g(x, y, 1, 1, path("M-96 -60 Q0 -36 96 -60 Q72 0 96 60 Q0 36 -96 60 Q-72 0 -96 -60 Z", col, 'stroke="#fff" stroke-width="10" stroke-linejoin="round"') + line("M-50 -16 Q0 -4 50 -16", "#fff", 6), a) for x, y, a, col in ((560, 270, -20, "#8fb4f0"), (900, 210, 16, "#c8a0e0"), (200, 340, 30, "#8ccf9a"))) + block(920, 620, .9, "#ff9c5a", "o", 30) + block(560, 830, .9, "#6cbf72", "t", -24) + top(900, 830, .8, "open", 34) + sparkles(r, 22, 100, 1500, 150, 700, "#ffd84a", 24)
    return svg(b, "#fde2ea", "#fff6e6")

@pic("30_underbed", "The old Shoe and the little toy Hare hide safely under the sofa and peep out", [[.45, .75], [.65, .7], [.5, .35]])
def p30():
    b = toyroom(30) + rect(120, 250, 1360, 220, "#6cbf9a", 80) + rect(80, 420, 1440, 130, "#5aa886", 50) + rect(100, 550, 1400, 160, "#7a5a6a", 0, 'opacity=".35"') + rect(150, 540, 50, 220, "#8a5a3a", 10) + rect(1400, 540, 50, 220, "#8a5a3a", 10)
    b += hare(660, 760, 1.35, 1, "#e8e0d0") + shoe(720, 820, 2.0, 1) + line("M600 640 l-30 -26", "#fff", 7)
    return svg(b, "#fde2ea", "#fff6e6")

@pic("31_friends", "The guests are friends again and Vanka calls for music; everyone smiles under the bunting", [[.5, .55], [.2, .65], [.8, .65]])
def p31():
    b = toyroom(31) + bunting() + doll(170, 830, 1.05) + matryona(350, 840, 1.1) + doctor(540, 840, 1.1) + vanka(800, 840, 1.45, "smile", (-110, -200), (110, -200)) + petrushka(1060, 840, 1.15, "smile", (-80, -90), (100, -180)) + doll(1260, 830, 1.05, "#e87a9a", "#2a2028", "#6a3f24") + clown(1450, 840, 1.0) + drum(620, 890, .7) + notes(((400, 300), (1000, 280), (1300, 400), (200, 440)))
    return svg(b, "#fde2ea", "#fff6e6")
