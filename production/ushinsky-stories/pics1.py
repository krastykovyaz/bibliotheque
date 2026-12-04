"""Pictures 01-17 of "The Stories of Ushinsky": the farmyard (part I) and the tales and fables (part II)."""
from ush_kit import *
from make_art_the_scarlet_flower import room, table, palace, house, crown

SUMMER = ("#bfe9ff", "#fff6e6")


def swim(b, x, y, w=100):   # hides the lower part of a bird sitting on the water and adds a ripple
    return b + f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="17" fill="#6cc0c4" opacity=".92"/><path d="M{x-w} {y+4} q{w/2} 14 {w} 0 t{w} 0" stroke="#fff" stroke-width="4" fill="none" opacity=".6"/>'


def pond_bg(y=560, tint=("#8ecfc2", "#5ab0b0")):
    return cloud(300, 140, 1.2) + cloud(1200, 110, 1.0) + sun(1450, 130, 60) + hills(y - 20, "#a8d878", "#8cc868", "#c4e8a0") + water(y, *tint)


# -------------------------------------------------------------------------------------------------------------------- part I
@pic("01_vaska", "A cosy room: a round grey cat sits and purrs on the floor beside a ball of yarn, while a tiny mouse peeks out of a hole in the wall at the right",
     [[.45, .6], [.28, .7], [.8, .8]])
def p01():
    b = room("#ffe9c9", "#d99a5e", 690, True, 1160)
    b += f'<ellipse cx="1330" cy="690" rx="60" ry="40" fill="#5a3a2a"/><ellipse cx="1330" cy="700" rx="48" ry="28" fill="#2a1a12"/><circle cx="1010" cy="770" r="52" fill="#ff9c8c"/><path d="M968 760 q40 -30 80 6 M966 784 q44 -26 84 4 M990 730 q30 20 46 56" stroke="#e0646c" stroke-width="5" fill="none"/>'
    b += cat(620, 800, 2.1, 1, "#a9b0bc") + mouse(1330, 730, 1.7, -1) + lbl(560, 250, "purr, purr...", 62, "#9a6a4a")
    return svg(b, "#ffe9c9", "#fff0d8")


@pic("02_korovka", "On a sunny farm a big white cow with brown patches and a bell calls the farmer's wife, who comes with her pail and a white towel",
     [[.35, .55], [.7, .65], [.3, .75]])
def p02():
    b = yard_bg(R(2)) + fence(700, 1560, 640, 80) + izba(1250, 600, 380, 200, .9)
    b += f'<path d="M0 760 Q800 700 1600 770 V900 H0 Z" fill="#9ad070"/>' + flowers(R(2), 30, 0, 1600, 780, 880)
    b += cow(560, 800, 2.1, 1) + person(1180, 840, 1.0, "#d8506a", skirt=True, hat="kerchief", hat_col="#fff6e6", hold="")
    b += f'<g transform="translate(1075 745)"><path d="M-30 0 H30 L24 44 H-24 Z" fill="#c0c8d0"/><ellipse cx="0" cy="0" rx="30" ry="8" fill="#fff"/><path d="M-30 0 Q0 -46 30 0" stroke="#8a9098" stroke-width="5" fill="none"/></g>'
    b += f'<rect x="1210" y="740" width="64" height="130" rx="10" fill="#fff" transform="rotate(-10 1210 740)"/>' + lbl(520, 300, "Moo-oo!", 70, "#8a6a3a")
    return svg(b, *SUMMER)


@pic("03_kozel", "In a garden a shaggy bearded billy goat walks along waving his horns, while the little kids have climbed on the fence and are playfully butting heads",
     [[.35, .6], [.75, .45], [.55, .7]])
def p03():
    b = cloud(240, 130, 1.1) + sun(1430, 130, 58) + hills(600, "#a8d878", "#8cc868", "#c4e8a0")
    b += tree(180, 640, 380, "#58b36a", fruit="#e0364a") + tree(1480, 650, 340, "#6cc072", fruit="#ffd36b") + fence(760, 1560, 650, 90)
    b += f'<path d="M0 740 Q800 690 1600 750 V900 H0 Z" fill="#9ad070"/>' + flowers(R(3), 36, 0, 1600, 770, 880)
    b += goat(520, 800, 2.0, 1, "#f2e8d4") + goat(1030, 590, 1.1, -1, "#fffaf0", kid=False) + goat(1260, 600, 1.1, 1, "#f2e8d4") + goat(1450, 600, .9, -1, "#fffaf0")
    b += bush(950, 790, 1.0, "#4aa968", "#ff8fa8") + goat(820, 800, 1.0, 1, "#fffaf0", kid=True)
    b += lbl(1150, 360, "knock, knock!", 56, "#8a6a3a")
    return svg(b, *SUMMER)


@pic("04_bishka", "A boy holds out an open book to a friendly brown dog, who sniffs it and does not care about reading",
     [[.4, .6], [.62, .7], [.78, .55]])
def p04():
    b = yard_bg(R(4)) + f'<path d="M0 760 Q800 700 1600 770 V900 H0 Z" fill="#9ad070"/>' + flowers(R(4), 30, 0, 1600, 790, 880) + izba(300, 600, 340, 190, .9)
    b += person(520, 840, 1.15, "#4a8fd0", hat="cap", hat_col="#c8864a", hair="#b0804a", lh=(-62, -60), rh=(80, -130))
    b += f'<g transform="translate(675 705) rotate(-8)"><rect x="-60" y="-44" width="120" height="84" rx="8" fill="#e0364a"/><rect x="-52" y="-38" width="48" height="72" fill="#fffaf0"/><rect x="4" y="-38" width="48" height="72" fill="#fffaf0"/><path d="M-44 -22 h32 M-44 -6 h32 M-44 10 h24 M12 -22 h32 M12 -6 h32 M12 10 h22" stroke="#9a8a7a" stroke-width="4"/></g>'
    b += dog(1000, 850, 1.7, "#d8a060", "#fff", -1, "happy") + lbl(1180, 330, "sniff, sniff", 56, "#8a6a3a")
    return svg(b, *SUMMER)


@pic("05_loshadka", "A fine horse with a flowing mane, a red saddle and golden stirrups prances in a meadow, with a fairy-tale castle on a faraway hill, and a boy ready to ride",
     [[.45, .5], [.75, .75], [.2, .6]])
def p05():
    b = cloud(300, 130, 1.2) + sun(1400, 130, 60) + hills(600, "#a8d878", "#8cc868", "#c4e8a0") + palace(1250, 540, .6, True) + road(740, "#ead29a")
    b += flowers(R(5), 40, 0, 1600, 760, 880) + horse(640, 800, 1.9, 1, "#b8b8c8", "#e8e8f4", True) + person(1100, 830, 1.0, "#e0364a", hat="cap", hat_col="#6cbf72", lh=(-62, -130), rh=(62, -80))
    b += f'<path d="M160 780 h-80 M180 830 h-100 M210 880 h-90" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".6"/>' + lbl(1200, 380, "Off we go!", 60, "#c0364a")
    return svg(b, *SUMMER)


@pic("06_petushok", "Peter the rooster with a red comb and a splendid tail crows on the fence, while speckled and black-and-white hens and their chicks crowd around in the farmyard",
     [[.5, .35], [.25, .75], [.8, .72]])
def p06():
    b = yard_bg(R(6)) + izba(1280, 590, 380, 200, .9) + fence(0, 1000, 640, 100)
    b += f'<path d="M0 760 Q800 700 1600 770 V900 H0 Z" fill="#d8c07a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#f2c84a"/>' for x, y in ((620, 800), (700, 830), (900, 790), (980, 850), (480, 840), (560, 870)))
    b += hen(560, 640, 1.9, 1, "#d8883a", True) + hen(260, 840, 1.2, 1, "#b87a4a") + hen(820, 830, 1.2, -1, "#f0e0c0") + hen(1060, 850, 1.1, -1, "#3a3a48") + hen(1380, 850, 1.2, -1, "#d89a58")
    b += chick(400, 880, 1.5) + chick(480, 860, 1.2, -1) + chick(930, 880, 1.4) + chick(1180, 890, 1.3, -1) + chick(1500, 880, 1.2)
    b += lbl(900, 270, "Cock-a-doodle-doo!", 76, "#c0642a")
    return svg(b, *SUMMER)


@pic("07_utochki", "A boy sits on the bank and calls the ducks home; white-and-brown ducks tumble about in the pond, hiding their broad bills in the water and drying their yellow feet",
     [[.3, .6], [.62, .7], [.85, .6]])
def p07():
    b = pond_bg(540) + reeds(R(7), (1420, 1520), 640, 140, 240, "#7aa84e") + lily(1060, 800, 1.0, True)
    b += f'<path d="M0 620 Q300 560 520 640 Q420 760 0 780 Z" fill="#a8d878"/><path d="M0 700 Q300 650 460 720 Q360 860 0 900 Z" fill="#8cc868"/>'
    for x, y, s, f_, bo in ((700, 700, .8, 1, False), (900, 800, 1.0, -1, True), (1180, 720, .75, -1, False), (1300, 840, .9, 1, True), (820, 640, .55, 1, False)):
        b += swim(duck(x, y - 4, s, f_, "smile", 0, bo), x, y + 6, 70 * s * 1.3)
    b += person(250, 800, 1.1, "#e8a020", hat="cap", hat_col="#c8864a", lh=(-62, -80), rh=(78, -150))
    b += bubble(520, 250, 440, 160, (-160, 140)) + f'<text x="520" y="268" text-anchor="middle" font-family="Georgia, serif" font-size="50" fill="#8a6a3a">Duck, duck, ducklings!</text>'
    return svg(b, *SUMMER)


@pic("08_yaichko1", "Inside a snug henhouse a speckled hen sits proudly on a basket of thirteen eggs in the soft hay, and old Darya smiles at her; the rooster peeks in at the door",
     [[.45, .65], [.72, .6], [.15, .8]])
def p08():
    b = f'<rect width="1600" height="900" fill="#d8a868"/>' + "".join(f'<rect x="{x}" y="0" width="4" height="900" fill="#b8824a" opacity=".5"/>' for x in range(0, 1600, 110))
    b += f'<rect y="740" width="1600" height="160" fill="#e8c860"/>' + "".join(f'<path d="M{x} 800 l50 -26 M{x+20} 850 l60 20" stroke="#c89a30" stroke-width="5" stroke-linecap="round"/>' for x in range(0, 1600, 130))
    b += window(1100, 120, 260, 260, "#e8f4ff") + glow(1230, 250, 400, .5) + f'<rect x="60" y="260" width="200" height="480" rx="12" fill="#8a5a3a"/><rect x="84" y="284" width="152" height="432" rx="8" fill="#bfe9ff"/>'
    b += hen(170, 740, 1.2, -1, "#d8883a", True) if False else ""
    b += f'<path d="M520 700 Q530 780 600 790 H860 Q930 780 940 700 Z" fill="#c89a58"/><path d="M520 700 H940" stroke="#a8783a" stroke-width="10"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="32" fill="{c}"/>' for x, y, c in ((560, 690, "#f6ecd8"), (610, 700, "#f6ecd8"), (800, 700, "#f6ecd8"), (870, 690, "#f6ecd8"), (905, 692, "#cde8c0")))
    b += hen(730, 700, 2.2, 1, "#c8844a") + person(1260, 850, 1.15, "#8a5aa8", skirt=True, hat="kerchief", hat_col="#e8d8c0", mood="smile")
    b += hen(160, 800, 1.4, 1, "#d8883a", True) + lbl(700, 330, "keep warm, little eggs...", 50, "#7a5a3a")
    return svg(b, "#d8a868", "#e8c880")


@pic("09_yaichko2", "At the edge of the pond a worried hen flaps her wings while her round yellow duckling paddles happily on the water and the little chicks run about and peep",
     [[.65, .68], [.3, .65], [.9, .55]])
def p09():
    b = pond_bg(560) + izba(240, 600, 340, 190, .8) + reeds(R(9), (1500, 1560), 640, 140, 220)
    b += f'<path d="M0 640 Q500 600 820 660 Q700 800 0 900 Z" fill="#a8d878"/><path d="M0 780 Q420 730 700 790 Q560 900 0 900 Z" fill="#8cc868"/>'
    b += swim(chick(1080, 700, 3.0, 1, "#ffe27a", True), 1080, 714, 110) + lily(1360, 760, 1.0) + swim(duck(1300, 700, .5, -1), 1300, 706, 40)
    b += hen(560, 790, 2.1, 1, "#c8844a") + chick(260, 860, 1.7) + chick(380, 880, 1.5, -1) + chick(150, 880, 1.4) + chick(720, 870, 1.5, -1) + chick(450, 820, 1.3)
    b += bubble(380, 230, 330, 130, (120, 150)) + f'<text x="380" y="247" text-anchor="middle" font-family="Georgia, serif" font-size="46" fill="#8a6a3a">Come back, dear!</text>' + f'<text x="1160" y="420" font-family="Georgia, serif" font-size="46" font-style="italic" fill="#4a8a9a">splash!</text>'
    return svg(b, *SUMMER)


# -------------------------------------------------------------------------------------------------------------------- part II
@pic("10_lisa", "Mistress Fox, in a blue waistcoat and white necktie with a fluffy golden tail, strolls politely at the edge of the wood near the doorway of her burrow",
     [[.45, .5], [.75, .65], [.3, .8]])
def p10():
    b = cloud(300, 130, 1.1) + sun(1420, 130, 58) + hills(620, "#a8d878", "#8cc868", "#c4e8a0") + forest(R(10), 560, ("#3f9a5e", "#4aa968", "#2f8a52"), 9, 300, 420)
    b += f'<path d="M1200 700 Q1200 560 1330 560 Q1460 560 1460 700 Z" fill="#8a5a3a"/><path d="M1240 700 Q1240 600 1330 600 Q1420 600 1420 700 Z" fill="#3a2418"/>' + flowers(R(10), 40, 0, 1600, 760, 880)
    b += f'<path d="M0 740 Q800 700 1600 760 V900 H0 Z" fill="#9ad070" opacity=".8"/>' + fox(640, 810, 2.2, 1, "smile", True)
    return svg(b, *SUMMER)


@pic("11_fox_porridge", "The fox serves porridge smeared flat on a plate to the crane, who taps at it with his long beak and cannot pick up a bite",
     [[.5, .6], [.3, .7], [.7, .4]])
def p11():
    b = room("#ffe9c9", "#d99a5e", 690, True, 1170)
    b += f'<rect x="520" y="620" width="620" height="32" rx="10" fill="#c8864a"/><rect x="560" y="650" width="30" height="170" fill="#a8683a"/><rect x="1070" y="650" width="30" height="170" fill="#a8683a"/>'
    b += f'<ellipse cx="820" cy="614" rx="150" ry="22" fill="#fffaf0"/><ellipse cx="820" cy="606" rx="120" ry="12" fill="#f6dc9a"/>' + fox(380, 830, 1.8, 1, "smile", True) + crane(1010, 830, 1.15, -1)
    b += lbl(560, 520, "tap, tap, tap!", 56, "#9a6a4a")
    return svg(b, "#ffe9c9", "#fff0d8")


@pic("12_crane_jug", "The crane eats cold soup from a tall jug with a narrow neck using his long beak, while the fox walks round and round the jug, puzzled",
     [[.52, .4], [.3, .7], [.72, .5]])
def p12():
    b = room("#fff0d4", "#c8a070", 690, True, 160)
    b += f'<rect x="640" y="700" width="300" height="30" rx="10" fill="#c8864a"/><rect x="670" y="728" width="26" height="110" fill="#a8683a"/><rect x="880" y="728" width="26" height="110" fill="#a8683a"/>'
    b += f'<path d="M730 700 Q690 600 740 540 L750 430 H830 L840 540 Q890 600 850 700 Z" fill="#4a9ac8"/><ellipse cx="790" cy="430" rx="48" ry="12" fill="#2f78a8"/><path d="M740 600 H840" stroke="#fff" stroke-width="6" opacity=".6"/><path d="M850 520 Q900 560 850 610" stroke="#4a9ac8" stroke-width="16" fill="none"/>'
    b += crane(1040, 840, 1.15, -1) + fox(400, 840, 1.9, 1, "cross") + lbl(420, 500, "hmm...", 60, "#9a6a4a")
    return svg(b, "#fff0d4", "#f4e0b8")


@pic("13_gus", "A proud white goose with a little golden crown swims on the pond boasting, while a tall grey crane on the bank shakes his head and tells her to be wiser",
     [[.35, .6], [.75, .6], [.5, .3]])
def p13():
    b = pond_bg(520) + reeds(R(13), (60, 150, 1500), 660, 150, 260) + lily(900, 800, 1.0, True)
    b += f'<path d="M1050 640 Q1300 600 1600 650 V900 H1000 Z" fill="#a8d878"/><path d="M1100 760 Q1350 710 1600 770 V900 H1060 Z" fill="#8cc868"/>'
    b += swim(goose(560, 700, 1.9, 1, "#fffdf6", "smile", True), 560, 712, 150) + crown(600 + 110, 470, .9) + crane(1300, 840, 1.15, -1)
    b += lbl(500, 250, "I am the queen of all birds!", 58, "#8a6a3a")
    return svg(b, *SUMMER)


@pic("14_rak", "A black crow on a willow branch over the lake holds a little red crab, who tells her flattering tales while she keeps her beak shut",
     [[.5, .45], [.3, .8], [.72, .4]])
def p14():
    b = cloud(300, 130, 1.2) + hills(560, "#a8d878", "#8cc868", "#c4e8a0") + water(600, "#8ecfc2", "#5ab0b0") + reeds(R(14), (80, 200, 1480), 720, 150, 260)
    b += f'<path d="M1180 900 Q1160 620 1100 420" stroke="#6a4a2a" stroke-width="52" fill="none" stroke-linecap="round"/><path d="M1120 450 Q800 380 330 470" stroke="#7a5a3a" stroke-width="34" fill="none" stroke-linecap="round"/>'
    for x in range(380, 1100, 60): b += f'<path d="M{x} {450 + (x%7)*3} Q{x-20} 600 {x+10} 720" stroke="#8cc868" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/><path d="M{x+24} {430} Q{x+4} 560 {x+30} 660" stroke="#a8d878" stroke-width="10" fill="none" stroke-linecap="round"/>'
    b += crow(740, 440, 2.3, 1, True) + crab(960, 436, 1.5, -1) + f'<ellipse cx="500" cy="840" rx="80" ry="14" fill="none" stroke="#fff" stroke-width="4" opacity=".6"/>'
    b += bubble(310, 190, 480, 130, (260, 170)) + f'<text x="310" y="206" text-anchor="middle" font-family="Georgia, serif" font-size="40" fill="#8a6a3a">I knew your mother!</text>'
    return svg(b, *SUMMER)


@pic("15_kozliki", "Two stubborn little goats meet nose to nose on a narrow wet log across a stream, horns locked, about to slip into the water with a splash",
     [[.5, .55], [.3, .55], [.7, .55]])
def p15():
    b = cloud(300, 140, 1.2) + sun(1440, 130, 58) + hills(520, "#a8d878", "#8cc868", "#c4e8a0") + water(640, "#8ecfc2", "#5ab0b0", 900)
    b += f'<path d="M0 600 Q300 560 470 640 L470 900 H0 Z" fill="#9ad070"/><path d="M1600 600 Q1300 560 1130 640 L1130 900 H1600 Z" fill="#9ad070"/>' + flowers(R(15), 16, 0, 420, 660, 860) + flowers(R(15), 16, 1180, 1600, 660, 860)
    b += f'<rect x="330" y="590" width="940" height="56" rx="28" fill="#a8723a"/><path d="M350 604 H1250" stroke="#c89050" stroke-width="6"/><ellipse cx="1262" cy="618" rx="14" ry="26" fill="#c89050"/>'
    b += goat(640, 592, 1.5, 1, "#fffaf0") + goat(960, 592, 1.5, -1, "#e8d8c0") + "".join(f'<path d="M{x} {y} q-8 28 0 40 q8 -14 0 -40 Z" fill="#9ad4ee"/>' for x, y in ((780, 520), (830, 480), (860, 540)))
    b += lbl(800, 250, "No, you step back!", 60, "#8a6a3a")
    return svg(b, *SUMMER)


@pic("16_ezh", "In a meadow a small hedgehog in his prickly brown coat stands beside a smooth white hare, who looks at his own pretty coat and sighs",
     [[.35, .65], [.7, .6], [.5, .75]])
def p16():
    b = yard_bg(R(16)) + f'<path d="M0 740 Q800 690 1600 760 V900 H0 Z" fill="#9ad070"/>' + flowers(R(16), 40, 0, 1600, 770, 880) + bush(1300, 760, 1.2, "#4aa968", "#ff8fa8")
    b += hedgehog(560, 830, 1.9, 1) + hare(1000, 840, 1.9, -1) + lbl(800, 330, "prickles keep me safe", 52, "#8a6a3a")
    return svg(b, *SUMMER)


@pic("17_repka", "A huge purple-and-white turnip in a garden bed, and a long chain pulls it: Grandfather, Grandmother, the girl, the dog Zhuchka, the cat and a tiny mouse at the end",
     [[.3, .6], [.62, .6], [.88, .68]])
def p17():
    b = yard_bg(R(17)) + f'<path d="M0 740 Q800 690 1600 760 V900 H0 Z" fill="#b08a5a"/>' + "".join(f'<path d="M{x} 780 q40 -20 80 0" stroke="#8a6a3a" stroke-width="6" fill="none"/>' for x in range(30, 1600, 190))
    b += f'<g transform="translate(330 790)"><path d="M-60 -250 Q-120 -360 -150 -330 Q-100 -290 -60 -250 Z M0 -260 Q10 -400 40 -380 Q40 -320 10 -260 Z M40 -250 Q110 -350 150 -310 Q100 -280 48 -240 Z" fill="#5aa84e"/><ellipse cx="0" cy="-130" rx="150" ry="140" fill="#f4eef2"/><path d="M-150 -170 Q0 -260 150 -170 Q150 -130 0 -120 Q-150 -130 -150 -170 Z" fill="#b87acb"/><path d="M0 -10 L10 40 L-10 40 Z" fill="#e8dce0"/></g>'
    for x, fn in ((680, lambda x: person(x, 840, 1.0, "#6a8a5a", hat="fur", hat_col="#8a5a3a", beard="#d8d2c4", lh=(-90, -150), rh=(90, -120))),
                  (840, lambda x: person(x, 840, .95, "#c0648a", skirt=True, hat="kerchief", hat_col="#e8d8c0", lh=(-90, -150), rh=(90, -120))),
                  (980, lambda x: person(x, 840, .75, "#e0364a", skirt=True, hat="kerchief", hat_col="#ffd36b", lh=(-90, -150), rh=(90, -120)))):
        b += f'<g transform="rotate(10 {x} 840)">{fn(x)}</g>'
    b += f'<g transform="rotate(8 1130 840)">{dog(1140, 850, 1.0, "#d8a060", "#fff", -1)}</g><g transform="rotate(8 1290 850)">{cat(1290, 850, .85, -1, "#a9b0bc")}</g><g transform="rotate(8 1450 850)">{mouse(1450, 850, 1.4, -1)}</g>'
    b += lbl(900, 270, "Heave-ho! Heave-ho!", 64, "#8a6a3a")
    return svg(b, *SUMMER)
