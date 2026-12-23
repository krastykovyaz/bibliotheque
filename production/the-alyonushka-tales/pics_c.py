"""Pictures 64-89: Cleverest of All, Milk and Porridge, Time to Sleep."""
import math
from aly_kit import *

def farm(seed, dawn=False):
    b = ("" if dawn else daysky()) + hills(600, "#a8d878", "#8cc868", "#c4e8a0") + ground(700, "#d8c080") + cottage(1330, 720, .9, roof="#c8644a") + fence(0, 1000, 700, 110) + flowers(R(seed), 14, 0, 1600, 840, 890)
    return b

# ------------------------------------------------------------------------------------------------- Cleverest of All
@pic("64_dawn", "Before sunrise the Turkey leans over his sleepy wife in the hen house and asks whether he is the cleverest", [[.4, .55], [.65, .7], [.82, .25]])
def p64():
    b = rect(0, 0, 1600, 900, "#8a6a58") + "".join(line(f"M{x} 0 V700", "#7a5a48", 8) for x in range(100, 1600, 150)) + ground(720, "#d8b060") + rect(1100, 90, 330, 300, "#4a5498", 24, 'stroke="#c8935a" stroke-width="18"') + moon(1300, 180, 44) + sparkles(R(64), 8, 1130, 1260, 120, 360, "#fff6c0", 14)
    b += turkey(560, 790, 2.1) + turkeyhen(1050, 800, 1.7, -1, "sleep") + zzz(1170, 520, 1.1, "#fff")
    return svg(b, "#8a6a58", "#8a6a58")

@pic("65_yard", "Hens, ducks, a rooster, the Gander and the Turkey crowd the yard, all calling for breakfast at once", [[.3, .65], [.7, .65], [.5, .45]])
def p65():
    b = farm(65) + turkey(720, 820, 1.7, 1, True, "open") + hen(260, 850, 1.3, 1, "#d89a58", True, "open") + hen(430, 790, 1.0, 1, "#fff0d8") + gander(1050, 840, 1.25, -1) + duck(1300, 860, 1.2, -1, beak_open=True) + duck(1460, 800, .9, -1) + hen(140, 740, .8, 1, "#c87848") + chick(930, 870, .9) + chick(560, 880, .8, -1)
    b += notes(((260, 460), (1080, 420), (1380, 560)), "#c8644a")
    return svg(b, *SUMMER)

@pic("66_hedgehog", "In a hollow by the shed lies a grey prickly ball, and the Turkey, the Rooster and the Gander peer at it from a distance", [[.5, .78], [.2, .55], [.8, .55]])
def p66():
    b = farm(66) + ell(800, 830, 170, 34, "#b89860") + g(800, 826, 1, 1, "".join(line(f"M0 -70 L{150*math.cos(a):.0f} {-70+110*math.sin(a):.0f}", "#6a6a74", 13) for a in (math.pi * (0.92 + 1.16 * i / 17) for i in range(18))) + ell(0, -62, 112, 74, "#8a8a94") + "".join(line(f"M{a} {c} l-14 -26", "#b8b8c4", 8) for a, c in ((-60, -50), (-20, -80), (30, -90), (60, -50), (10, -40))))
    b += turkey(300, 800, 1.5, 1, True, "open") + hen(500, 870, 1.0, 1, "#d89a58", True, "open") + gander(1180, 820, 1.2, -1) + hen(1400, 860, .9, -1, "#fff0d8")
    return svg(b, *SUMMER)

@pic("67_peek", "The prickles part and out peeps the Hedgehog's friendly little face with its black nose", [[.55, .65], [.2, .55], [.85, .6]])
def p67():
    b = farm(67) + ell(800, 850, 260, 36, "#b89860") + hedgehog(780, 850, 3.2) + turkeyhen(220, 830, 1.2) + chick(1250, 870, 1.2, -1) + duck(1430, 850, 1.0, -1) + sparkles(R(67), 10, 560, 1150, 400, 620, "#fff", 22)
    return svg(b, *SUMMER)

@pic("68_peace", "The Turkey spreads his tail and speaks grandly to the Hedgehog while the other birds listen", [[.35, .5], [.7, .75], [.85, .5]])
def p68():
    b = farm(68) + turkey(560, 830, 2.2) + hedgehog(1080, 850, 1.8, -1) + hen(1340, 790, .9, -1, "#d89a58", True) + duck(1480, 870, .9, -1) + hen(170, 870, .9, 1, "#fff0d8")
    return svg(b, *SUMMER)

@pic("69_merry", "Everyone in the yard is merry: the birds dance round the Hedgehog and the Turkey beams", [[.5, .65], [.2, .55], [.8, .55]])
def p69():
    b = farm(69) + turkey(800, 700, 1.5) + hedgehog(800, 870, 1.6) + hen(380, 840, 1.2, 1, "#d89a58", True, "open") + turkeyhen(180, 760, 1.0) + gander(1230, 850, 1.1, -1) + duck(1440, 780, 1.0, -1) + chick(580, 880, 1.0) + chick(1040, 880, 1.0, -1) + notes(((330, 460), (1150, 420), (1330, 560), (560, 360))) + bunting(60) 
    return svg(b, *SUMMER)

@pic("70_secret", "The Turkey bends his head and whispers his great secret into the Hedgehog's ear", [[.45, .55], [.65, .75], [.8, .25]])
def p70():
    b = daysky() + hills(640, "#a8d878", "#8cc868", "#c4e8a0") + ground(780, "#9ad070") + tree(1380, 790, 480, "#58b36a") + turkey(560, 840, 2.4, 1, False) + hedgehog(990, 850, 2.2, -1) + flowers(R(70), 26, 0, 1600, 830, 890)
    b += "".join(line(d, "#c8644a", 8) for d in ("M770 420 q34 24 4 62", "M806 390 q62 48 8 124"))
    return svg(b, *SUMMER)

# ------------------------------------------------------------------------------------------------- Milk and Porridge
@pic("71_pots", "On the stove the little pot of Milk and the saucepan of Porridge glare at each other and argue", [[.33, .45], [.67, .45], [.5, .7]])
def p71():
    b = stove(600) + milkpot(540, 584, 1.7, "cross") + porridgepan(1080, 584, 1.6, "cross", False, True) + line("M730 270 l50 40 l-30 20 l56 46", "#ff7a3a", 12)
    return svg(b, "#ffe9c9", "#ffe9c9")

@pic("72_murka", "Murka the cat follows the cook round the kitchen, gazing up hopefully for a bit of liver", [[.35, .75], [.62, .55], [.2, .25]])
def p72():
    b = kitchen(72) + cook(1000, 850, 1.8, "smile", (-90, -90), (80, -110)) + cat(500, 860, 2.4, 1, "#e8a050", "open") + g(836, 690, 1, 1, ell(0, 0, 70, 18, "#fff", 'stroke="#9ab0e0" stroke-width="6"') + ell(0, -14, 40, 20, "#a85a58")) + notes(((690, 520),))
    return svg(b, "#fff0d0", "#fff6e6")

@pic("73_starling", "Murka sits quite still and watches the Starling singing in his cage", [[.65, .35], [.3, .7], [.5, .55]])
def p73():
    b = kitchen(73, 180) + cage(1080, 640, 1.6, False, starling(0, -40, 1.0, -1)) + line("M1080 0 V140", "#c89a30", 10) + cat(520, 870, 2.8, 1, "#e8a050") + notes(((820, 240), (900, 330)))
    return svg(b, "#fff0d0", "#fff6e6")

@pic("74_boil", "Milk and Porridge have boiled over together all across the hot stove", [[.33, .45], [.67, .5], [.5, .7]])
def p74():
    b = stove(600) + path("M360 590 Q500 560 700 590 Q760 600 760 660 Q720 700 690 640 Q620 610 540 620 Q420 640 360 590 Z", "#fff") + path("M900 590 Q1100 560 1300 590 Q1320 690 1280 690 Q1250 610 1150 620 Q1000 640 900 590 Z", "#f2d890")
    b += milkpot(540, 584, 1.7, "open", True) + porridgepan(1080, 584, 1.6, "open", True) + "".join(cloud(x, y, s, "#e8ecf4") for x, y, s in ((760, 180, 1.0), (880, 100, .7), (400, 120, .6)))
    return svg(b, "#ffe9c9", "#ffe9c9")

@pic("75_lap", "Judge Murka sits by the empty milk pot licking his whiskers, with a white drop on his nose", [[.4, .55], [.68, .65], [.5, .8]])
def p75():
    b = kitchen(75) + table(800, 892, 1.9, False) + cat(560, 516, 2.5, 1, "#e8a050", "sleep") + milkpot(1080, 520, 1.3, "sad") + porridgepan(1420, 880, .9, "open") + ell(470, 500, 40, 10, "#fff") + circ(650, 330, 10, "#fff") + sparkles(R(75), 7, 640, 820, 200, 340, "#ffd84a", 18)
    return svg(b, "#fff0d0", "#fff6e6")

# ------------------------------------------------------------------------------------------------- Time to Sleep
@pic("76_sleepy", "In the moonlit nursery sleepy Alyonushka lies in her bed dreaming of a golden crown", [[.35, .7], [.7, .3], [.3, .3]])
def p76():
    crown = path("M-80 0 L-90 -90 L-44 -44 L0 -110 L44 -44 L90 -90 L80 0 Z", "#ffd030") + circ(-90, -94, 12, "#e0364a") + circ(0, -114, 12, "#6a9ad8") + circ(90, -94, 12, "#e0364a")
    b = nightroom(1220, 76) + cot(640, 860, 1.5, "sleep") + cloud(500, 260, 1.8, "#e8e4fa") + g(500, 300, 1, 1, crown) + circ(380, 420, 24, "#e8e4fa") + circ(350, 480, 14, "#e8e4fa")
    return svg(b, *NIGHT)

def dreamroom(seed):
    return nightroom(1300, seed) + glow(700, 600, 620, .7) + sparkles(R(seed), 22, 60, 1540, 60, 420, "#fff6c0", 18)

@pic("77_flowers", "Smiling flowers of every kind crowd round Alyonushka's little bed in her dream", [[.5, .7], [.2, .6], [.8, .6]])
def p77():
    b = dreamroom(77) + "".join(flowerface(x, y, k, s) for x, y, k, s in ((120, 800, "rose", 1.5), (300, 700, "bell", 1.2), (1200, 720, "tulip", 1.4), (1420, 810, "daisy", 1.6), (560, 560, "hyacinth", 1.0), (820, 540, "lily", 1.1), (1050, 580, "dandelion", 1.0))) + cot(760, 880, 1.1, "smile") + "".join(flowerface(x, 905, k, .85) for x, k in ((330, "violet"), (1120, "forget"), (1270, "pink"), (210, "cornflower")))
    return svg(b, *NIGHT)

@pic("78_talk", "The modest field flowers on one side and the grand hothouse flowers on the other argue comically", [[.25, .65], [.75, .6], [.5, .35]])
def p78():
    b = daysky(800) + hills(660, "#a8d878", "#8cc868", "#c4e8a0") + ground(800, "#9ad070")
    b += "".join(flowerface(x, y, k, s, m) for x, y, k, s, m in ((130, 870, "valley", 1.4, "smile"), (290, 860, "violet", 1.5, "open"), (450, 890, "forget", 1.3, "smile"), (590, 860, "bell", 1.4, "open"), (370, 690, "daisy", 1.2, "open")))
    b += "".join(flowerface(x, y, k, s, m) for x, y, k, s, m in ((1010, 870, "rose", 1.8, "open"), (1190, 860, "lily", 1.7, "smile"), (1370, 880, "hyacinth", 1.7, "open"), (1500, 840, "narcissus", 1.4, "smile"), (1130, 660, "tulip", 1.2, "cross")))
    return svg(b, *SUMMER)

@pic("79_ladybird", "A red Ladybird with black spots crawls up to Alyonushka among the flowers and invites her to fly", [[.65, .65], [.3, .55], [.5, .3]])
def p79():
    b = daysky() + hills(660, "#a8d878", "#8cc868", "#c4e8a0") + ground(790, "#9ad070") + alyonushka(450, 850, 1.7, "open", rh=(110, -110)) + ladybird(1050, 790, 1.7, -1) + flowerface(1400, 880, "rose", 1.5) + flowerface(150, 870, "daisy", 1.2) + flowers(R(79), 30, 0, 1600, 830, 890)
    return svg(b, *SUMMER)

def below(seed):
    r = R(seed); b = path("M0 620 Q400 560 800 620 T1600 600 V900 H0 Z", "#8cc868") + path("M0 760 Q500 700 900 780 T1600 760 V900 H0 Z", "#a8d878") + path("M0 700 C300 640 420 860 760 780 S1200 640 1600 720", "none", 'stroke="#7ac0ee" stroke-width="38"')
    b += "".join(tree(x, y, h, "#58b36a") for x, y, h in ((90, 720, 90), (170, 750, 80), (1000, 690, 90), (1070, 700, 100), (600, 870, 100), (690, 890, 90)))
    for x, y in ((320, 700), (390, 690), (460, 710), (1280, 850), (1350, 830), (1420, 860)):
        b += cottage(x, y, .22, roof=r.choice(("#c8644a", "#6a8ac0", "#d89a30")))
    return b

def rider(x, y, s=1.0, flip=1):
    return ladybird(x, y, s, flip, True) + alyonushka(x - 30 * s * flip, y - 82 * s, s * .62, "smile", flip=flip, rh=(100, -150))

@pic("80_flight", "Alyonushka, tiny, rides on the Ladybird high above villages, woods and a winding river", [[.5, .35], [.25, .78], [.75, .75]])
def p80():
    b = cloud(240, 160, 1.6) + cloud(1300, 240, 1.4) + sun(1420, 110, 60) + below(80) + rider(760, 460, 1.7) + line("M260 400 h150 M200 480 h190 M290 560 h110", "#fff", 11)
    return svg(b, *SUMMER)

@pic("81_roses", "Alyonushka, her own size again in a rose garden, holds an enormous armful of roses", [[.5, .5], [.2, .65], [.8, .65]])
def p81():
    r = R(81); b = daysky() + hills(640, "#a8d878", "#8cc868", "#c4e8a0") + ground(760, "#9ad070") + bush(220, 800, 3.0, "#58b36a", "#ff8fa8") + bush(1360, 810, 3.2, "#58b36a", "#e0486a") + alyonushka(800, 870, 2.0, "smile", lh=(-40, -110), rh=(46, -116))
    for a, c, col in ((-90, 640, "#e0486a"), (-40, 610, "#ff8fa8"), (14, 636, "#e0486a"), (70, 606, "#ffb0c0"), (110, 650, "#e0486a"), (-60, 680, "#ffb0c0"), (40, 686, "#ff8fa8")):
        b += line(f"M{800+a} {c} L810 760", "#4a9a52", 9) + circ(800 + a, c, 36, col) + circ(800 + a - 4, c - 4, 18, "#ffd0da", 'opacity=".7"') + circ(800 + a + 3, c + 3, 9, col)
    b += ladybird(1090, 870, .5) + butterfly(520, 330, 1.2) + butterfly(1120, 260, .9)
    return svg(b, *SUMMER)

def seabg(y=520):
    return water(y, "#4aa8e0", "#2a80c0")

def ship(x, y, s=1.0):
    return g(x, y, s, 1, path("M-130 -50 H130 L90 10 H-90 Z", "#a8684a") + line("M0 -50 V-260", "#7a4a30", 11) + path("M10 -250 Q130 -180 100 -80 H10 Z", "#fff") + path("M-10 -230 Q-110 -170 -90 -90 H-10 Z", "#fff6e0") + path("M0 -262 l50 14 l-50 16 Z", "#e0364a"))

@pic("82_sea", "The Ladybird carries Alyonushka over the blue sea, past a rocky shore, with white-sailed ships below", [[.5, .3], [.35, .75], [.85, .7]])
def p82():
    b = cloud(260, 150, 1.5) + sun(1430, 130, 60) + seabg(560) + path("M1230 900 L1290 600 L1370 620 L1430 480 L1520 540 L1600 500 V900 Z", "#b89878") + path("M1430 480 L1520 540 L1600 500 V560 L1520 590 Z", "#8cc868") + ship(330, 740, 1.0) + ship(800, 660, .6) + rider(780, 360, 1.4) + bird(300, 380, 1.1, 1, "#fff", "#e8f0fa")
    return svg(b, *SUMMER)

def storklike(x, y, s=1.0, flip=1):
    b = line("M-20 -10 V110 M24 -10 V110 M-20 110 h26 M24 110 h26", "#f08a2a", 9) + ell(0, -40, 80, 48, "#fff") + path("M-70 -60 Q-140 -40 -130 0 Q-90 -20 -40 -24 Z", "#3a3a46") + line("M50 -60 Q110 -100 84 -170", "#fff", 30) + circ(90, -180, 30, "#fff") + line("M114 -182 L196 -156", "#f08a2a", 13) + eye(94, -186, 7) + cheek(84, -168, 6)
    return g(x, y, s, flip, b)

@pic("83_nile", "By a broad warm river with palm trees and pyramids Alyonushka chats with tall white birds", [[.4, .6], [.75, .55], [.8, .25]])
def p83():
    b = sun(300, 150, 70) + pyramid(1000, 560, 1.4) + pyramid(1250, 570, 1.0) + path("M0 560 H1600 V900 H0 Z", "#f2d890") + water(640, "#6cc4d8", "#3a9ab8") + path("M0 800 Q400 750 900 810 T1600 790 V900 H0 Z", "#e8c878") + palm(140, 830, 520) + palm(1480, 800, 460)
    b += alyonushka(480, 860, 1.5, "smile", rh=(100, -130)) + storklike(860, 760, 1.4, -1) + storklike(1170, 760, 1.2, -1) + lily(1300, 700, 1.2, True) + lily(300, 680, .9, True)
    return svg(b, "#ffd8a0", "#fff4d0")

@pic("84_jungle", "In a thick green forest monkeys swing, bright birds perch and orchids bloom", [[.3, .35], [.7, .55], [.5, .8]])
def p84():
    r = R(84); b = "".join(ell(r.randint(0, 1600), r.randint(0, 700), r.randint(100, 190), r.randint(60, 110), r.choice(("#3a9a5a", "#4aae68", "#2e8a50", "#5cbe72"))) for _ in range(60)) + ground(820, "#58b36a")
    b += line("M0 190 Q400 300 760 150 Q1150 40 1600 230", "#8a5a38", 30) + monkey(420, 350, 1.5) + monkey(1180, 220, 1.2, -1) + bird(760, 150, 1.6, 1, "#e0364a", "#ffd030", "#f2a626") + bird(1450, 410, 1.6, -1, "#3a7ae0", "#ffe870") + bird(120, 520, 1.3, 1, "#f08a2a", "#fff0a0")
    b += "".join(flowerface(x, y, k, s) for x, y, k, s in ((180, 880, "lily", 1.2), (1420, 880, "violet", 1.3), (1250, 900, "lily", 1.0))) + rider(800, 620, 1.2)
    return svg(b, "#2e8a50", "#4aae68")

@pic("85_firtree", "At last snowy fields appear, and Alyonushka greets the first little fir tree", [[.4, .6], [.68, .65], [.5, .25]], "snow")
def p85():
    b = snowbg(85, 640) + pine(1020, 840, 420, "#2e8a6a", True) + alyonushka(560, 860, 1.6, "smile", "#e06a80", rh=(110, -150)) + ladybird(240, 850, .9) + sparkles(R(85), 14, 780, 1260, 380, 700, "#ffd84a", 18)
    return svg(b, *SNOWSKY)

@pic("86_frost", "A kind white-bearded old man in a red fur coat gently takes little Alyonushka in his arms", [[.5, .45], [.2, .6], [.8, .6]], "snow")
def p86():
    b = snowbg(86, 640) + frost(760, 870, 2.2, "smile", lh=(-60, -90), rh=(96, -112)) + alyonushka(984, 690, 1.0, "smile", "#8fb4f0", lh=(-70, -110)) + ell(970, 686, 90, 28, "#d84a50") + circ(1060, 680, 22, "#ffe0c8") + pine(180, 800, 380, "#3a8a6a", True) + pine(1440, 790, 440, "#2e7a5e", True)
    return svg(b, *SNOWSKY)

@pic("87_sheaf", "The old man raises a golden sheaf of oats on a pole over a snowy cottage roof, and happy birds flock to it", [[.45, .25], [.3, .65], [.75, .65]], "snow")
def p87():
    def sheaf(x, y):
        return "".join(line(f"M{x} {y} q{a*.5} -90 {a} -170", "#e8b840", 9) + ell(x + a, y - 172, 11, 26, "#f2cc50", f'transform="rotate({a*.35:.0f} {x+a} {y-172})"') for a in range(-120, 121, 24)) + "".join(line(f"M{x} {y} l{a} 80", "#d8a830", 9) for a in range(-46, 47, 18)) + rect(x - 42, y - 14, 84, 24, "#e0364a", 10)
    b = snowbg(87, 660) + cottage(1050, 850, 1.6, snow=True) + line("M700 830 L760 260", "#8a5a38", 18) + sheaf(762, 300) + frost(560, 860, 1.5, "smile", lh=(60, -130), rh=(104, -110))
    b += sparrow(520, 230, .7) + sparrow(1020, 190, .75, -1, False, True) + tit(940, 320, .9) + sparrow(580, 380, .6) + alyonushka(250, 860, 1.2, "open", "#8fb4f0", rh=(90, -170)) + notes(((1100, 120), (450, 120)))
    return svg(b, *SNOWSKY)

@pic("88_allfriends", "The Hare, the Bear, the Mosquito, Vanka, the Sparrow, the Fly, the Canary, the Turkey, the Hedgehog and Murka gather round Alyonushka's bed", [[.5, .7], [.18, .65], [.82, .65]])
def p88():
    b = nightroom(800, 88) + bear(190, 790, .95, 1, "smile") + turkey(1420, 780, 1.2, -1) + vanka(380, 740, 1.0) + cage(1180, 560, .7, True, "") + canary(1180, 540, .8, -1)
    b += cot(800, 830, 1.15, "smile") + hare(290, 890, 1.3) + sparrow(560, 480, .7) + mosquito(450, 270, 1.0) + fly(1060, 300, 1.0, -1, bow=True) + hedgehog(1300, 890, 1.2, -1) + cat(1100, 895, 1.1, -1, "#e8a050") + milkpot(520, 890, .55) + porridgepan(680, 895, .5)
    return svg(b, *NIGHT)

@pic("89_asleep", "Alyonushka sleeps soundly under the stars while spring grass and flowers grow round her little bed", [[.35, .65], [.7, .3], [.75, .75]])
def p89():
    b = nightroom(1200, 89) + glow(640, 640, 560, .55) + cot(700, 840, 1.45, "sleep") + zzz(600, 420, 1.3, "#fff")
    b += "".join(path(f"M{x} 900 q-6 -50 -22 -70 q34 14 36 60 q8 -40 30 -56 q-10 30 -8 66 Z", "#6cc072") for x in range(30, 1600, 62)) + "".join(flowerface(x, 905, k, s, "sleep") for x, k, s in ((90, "daisy", .9), (190, "violet", .7), (1180, "bell", .9), (1320, "tulip", 1.1), (1480, "forget", .9)))
    return svg(b, *NIGHT)
