#!/usr/bin/env python3
"""Illustrations and covers for "Kashtanka". REG: name -> (drawing function, alt text, camera focus points, fx)."""
import math, os
from kit import *

REG = {}


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


DUSK, NIGHT = ("#8a92c8", "#f4d0c0"), ("#2c3466", "#7a74ac")


# ---------------------------------------------------------------- I
@art("01_lost", "Kashtanka, a young ginger dog with a face like a fox, standing lost on a snowy evening street and looking round", [[.5, .7], [.25, .4], [.75, .45]], "snow")
def a01():
    b = street(600, seed=3) + lamp(1230, 700, 1.05) + lamp(250, 640, .75)
    b += person(130, 660, .7, "#6a5a8a", "top") + person(1480, 670, .72, "#8a6a5a", "cap", flip=-1)
    b += kash(760, 830, 1.55, "stand", "sad", tail="low")
    return svg(b + snowfall(1), *DUSK)


@art("02_workshop", "The joiner's warm workshop: Kashtanka stretching on the shavings under the workbench while her master calls her", [[.35, .75], [.75, .5], [.52, .25]])
def a02():
    b = workshop() + bench(520, 820, 680) + shavings(2, 180, 900, 740, 880, 90)
    b += kash(470, 836, 1.05, "lie", "happy") + shavings(3, 300, 640, 828, 880, 22)
    tool = rect(-46, -56, 96, 66, "#d8484a", 14) + path("M-30 -56 l-10 -26 M20 -56 l16 -24", "none", "#d8484a", 12)
    b += luka(1200, 850, 1.42, "smile", lh=(-92, -130), rh=(60, -130), hold=g(tool, 80, -130))
    return svg(b)


@art("03_walk", "Kashtanka bounding happily along the street, barking at a horse-drawn tram, with the joiner behind her", [[.4, .75], [.75, .5], [.12, .55]], "snow")
def a03():
    b = street(560, ("#bfe0ff", "#fff0e0"), 4, False)
    tram = rect(0, -250, 520, 210, "#e8a03c", 28) + rect(20, -276, 480, 34, "#c8486a", 16) + "".join(rect(34 + i * 98, -220, 74, 90, "#cfe8ff", 14) for i in range(5)) + rect(0, -104, 520, 20, "#fff0d8")
    tram += "".join(head(70 + i * 98, -158, .5, coat=c) for i, c in ((0, "#7a8ac0"), (2, "#c8687a"), (4, "#7aa880")))
    tram += circ(100, -34, 44, "#4a4060") + circ(100, -34, 16, GOLD) + circ(420, -34, 44, "#4a4060") + circ(420, -34, 16, GOLD)
    b += g(tram, 1010, 730, 1.0) + horse(840, 735, 1.0, flip=-1) + path("M930 600 Q980 640 1012 640", "none", "#6a4028", 10)
    b += luka(210, 850, 1.15, "open", lh=(-90, -130), rh=(130, -250))
    b += kash(590, 840, 1.15, "run", "bark")
    return svg(b + snowfall(2, 50), "#bfe0ff", "#fff0e0")


@art("04_grumble", "In the evening Luka Alexandrych sways along under the street lamps, talking kindly to Kashtanka", [[.45, .5], [.65, .75], [.2, .35]], "snow")
def a04():
    b = street(590, seed=7) + lamp(300, 700, 1.1) + lamp(1330, 660, .9)
    b += luka(640, 850, 1.45, "shut", lh=(-150, -230), rh=(150, -190), rot=-6)
    b += kash(1040, 850, 1.15, "sit", "smile", flip=-1)
    return svg(b + snowfall(3, 60), *DUSK)


@art("05_band", "A regiment's band marches down the street playing; the joiner salutes while Kashtanka howls", [[.7, .55], [.28, .75], [.1, .45]], "snow")
def a05():
    b = street(560, ("#a8c8f0", "#ffe8d8"), 5, False)
    for i, (x, s) in enumerate(((1490, .82), (1340, .9), (1180, .98), (990, 1.06))):
        hold = (circ(60, -190, 62, "#f4ead8", 'stroke="#c8486a" stroke-width="16"') if i == 3 else
                path("M20 -250 Q110 -270 130 -200 L170 -190 L150 -250 Z", "#f0c040", "#c99a20", 6))
        p = person(0, 0, 1.0, "#3f6a9a", "none", "open", lh=(30, -220) if i != 3 else (20, -190), rh=(90, -220))
        p += rect(-38, -378, 76, 74, "#c8486a", 14) + rect(-38, -322, 76, 16, GOLD) + circ(0, -388, 16, GOLD) + path("M-46 -190 L46 -190", "none", GOLD, 12)
        b += g(p + hold, x, 790 - (3 - i) * 22, s, -1)
    for x, y in ((880, 250), (1060, 170), (1300, 240), (1430, 150), (730, 190)):
        b += ell(x, y, 20, 15, "#4a3a6a") + path(f"M{x+18} {y} V{y-74} q26 6 30 30", "none", "#4a3a6a", 9)
    b += luka(140, 830, 1.2, "smile", lh=(-80, -110), rh=(30, -318))
    b += kash(490, 840, 1.2, "sit", "howl")
    return svg(b + snowfall(4, 40), "#a8c8f0", "#ffe8d8")


@art("06_searching", "Kashtanka sniffing the pavement for her master's scent among the hurrying legs of strangers as the lamps are lit", [[.5, .75], [.2, .4], [.8, .45]], "snow")
def a06():
    b = street(560, seed=8) + lamp(1500, 640, .9)
    b += person(180, 800, 1.5, "#6a5a8a", "top", lh=(-70, -90)) + person(1300, 800, 1.5, "#5a7a7a", "scarf", skirt=True, flip=-1)
    b += person(520, 690, .9, "#8a6a5a", "cap") + person(1050, 690, .9, "#7a5a7a", "top", flip=-1)
    b += "".join(ell(x, y, 22, 11, "#c0cce8", f'transform="rotate({r} {x} {y})"') for x, y, r in ((420, 800, -20), (500, 840, 10), (590, 795, -15), (1000, 850, 25), (1080, 815, 5)))
    b += kash(790, 860, 1.35, "stand", "cry", rot=7, tail="low")
    return svg(b + snowfall(5, 150), *NIGHT)


@art("07_doorway", "Cold and hungry, Kashtanka huddles in a doorway in the falling snow", [[.5, .68], [.72, .35], [.2, .35]], "snow")
def a07():
    b = rect(0, 0, 1600, 900, "#6a5a84")
    b += "".join(rect(x + (y // 70 % 2) * 60, y, 112, 62, "#76668e", 8) for x in range(-120, 1600, 120) for y in range(0, 700, 70))
    b += path("M480 720 V260 Q800 40 1120 260 V720 Z", "#e8d8c0") + path("M530 720 V280 Q800 100 1070 280 V720 Z", "#7a5a48") + path("M800 190 V720", "none", "#5a4034", 12)
    b += rect(570, 340, 180, 150, "#8a6a56", 14) + rect(850, 340, 180, 150, "#8a6a56", 14) + circ(760, 540, 16, GOLD) + circ(840, 540, 16, GOLD)
    b += window(110, 210, 230, 280, "#ffd878", False) + window(1260, 210, 230, 280, "#ffd878", False)
    b += rect(430, 718, 740, 40, "#c8c0d8", 10) + rect(390, 756, 820, 40, "#d8d0e8", 10) + snow_ground(800) + ell(800, 722, 360, 18, "#fff")
    b += kash(780, 728, 1.4, "lie", "cry")
    b += "".join(ell(x, y, rx, 13, "#fff") for x, y, rx in ((690, 630, 40), (840, 572, 22), (760, 668, 30)))
    return svg(b + snowfall(6, 150))


# ---------------------------------------------------------------- II
@art("08_stranger", "The door opens: a short stout man in a top hat and fur coat bends kindly over the snowy little dog", [[.42, .55], [.68, .75], [.2, .4]], "snow")
def a08():
    b = rect(0, 0, 1600, 900, "#5a527c") + "".join(rect(x + (y // 70 % 2) * 60, y, 112, 62, "#665e88", 8) for x in range(-120, 1600, 120) for y in range(0, 700, 70))
    b += path("M180 760 V260 Q420 70 660 260 V760 Z", "#e8d8c0") + path("M220 760 V272 Q420 120 620 272 V760 Z", "#ffe0a0") + glow(420, 500, 380, .9)
    b += path("M220 760 V272 L110 330 V800 Z", "#7a5a48") + circ(132, 560, 14, GOLD) + window(1250, 220, 220, 270, "#2c3a6e", True, True)
    b += snow_ground(770)
    b += g(stranger(0, 0, 1.5, "coat", "smile", lh=(-90, -120), rh=(150, -120)), 530, 840, rot=12)
    b += kash(1010, 850, 1.4, "sit", "sad", flip=-1)
    return svg(b + snowfall(7, 90))


@art("09_dinner", "In a bright room the stranger sits at his dinner table and tosses a bit of pie to the hungry dog", [[.7, .55], [.28, .7], [.5, .35]])
def a09():
    b = bright_room() + floor_lamp(1480, 700)
    b += armchair(1170, 760, 1.0) + stranger(1170, 780, 1.2, "vest", "smile", lh=(-190, -200), rh=(60, -150))
    b += rect(930, 660, 40, 180, "#8a5a34", 10) + rect(1310, 660, 40, 180, "#8a5a34", 10) + rect(880, 620, 520, 60, "#fffaf0", 16) + ell(1140, 620, 260, 24, "#fffaf0")
    b += ell(1060, 612, 90, 22, "#d8e4f4") + ell(1048, 598, 42, 18, "#c98a4a") + ell(1258, 610, 66, 18, "#d8e4f4") + path("M1220 604 Q1258 550 1296 604 Z", "#e8b060") + rect(1150, 530, 40, 84, "#8ab0d8", 14)
    b += path("M760 470 q60 -46 130 -26", "none", "#fff", 8, 'stroke-dasharray="6 26"') + g(path("M-34 14 Q0 -36 34 14 Z", "#e8a858", "#b87830", 5), 730, 505)
    b += kash(450, 850, 1.45, "sit", "happy")
    return svg(b)


@art("50_comfort", "After dinner Kashtanka stretches out on the rug, while her new master rests in his armchair and she thinks of the joiner's workshop", [[.33, .75], [.78, .6], [.38, .25]])
def a50():
    b = bright_room() + floor_lamp(1500, 700) + armchair(1230, 790, 1.2, "#6a9a80") + stranger(1230, 820, 1.15, "vest", "shut", lh=(-100, -130), rh=(100, -130))
    tiny = bench(0, 90, 360) + shavings(8, -190, 190, 70, 110, 24) + path("M-120 -90 h90 l14 50 h-118 Z", "#c8ccd8") + rect(-136, -96, 24, 56, "#c9604a", 8) + rect(30, -110, 28, 80, "#c99a30", 8) + rect(10, -40, 70, 28, "#8a8a9a", 8)
    b += bubble(g(tiny, 600, 255, .62), 600, 225, 240, 120, ((690, 430), (700, 510)))
    b += kash(520, 840, 1.45, "lie", "happy")
    return svg(b)


@art("10_mattress", "Kashtanka lies on a little mattress in the dark room, awake in the moonlight", [[.45, .72], [.75, .3], [.2, .55]])
def a10():
    b = night_room() + window(1060, 120, 300, 340, "#2c3a6e", True, True) + moonbeam(1220, 330) + sofa(1180, 760, .95, "#7a5a82") + ell(660, 800, 480, 80, "#7a5a80")
    b += mattress(600, 810, 1.45) + kash(590, 792, 1.5, "lie", "sad")
    return svg(b)


@art("11_memory", "Kashtanka remembers the joiner's home: Fedyushka playing with her by the workbench on a winter evening", [[.62, .35], [.25, .75], [.8, .45]], "flicker")
def a11():
    b = night_room() + window(80, 110, 230, 280, "#2c3a6e", True, False)
    tiny = rect(-420, 190, 840, 40, "#c89264", 14) + bench(-210, 210, 300) + luka(-210, 205, .62, "smile", lh=(-40, -150), rh=(60, -150), hold=path("M-60 -150 h120", "none", "#f4ead8", 40))
    tiny += candle(-60, -50, 1.3) + fedya(110, 210, 1.05, "smile", lh=(-60, -170), rh=(60, -180)) + kash(300, 210, .82, "beg", "happy", flip=-1) + shavings(9, -380, 60, 195, 222, 20)
    b += bubble(g(tiny, 1030, 290, .93), 1040, 300, 440, 240)
    b += mattress(400, 830, 1.1) + kash(390, 815, 1.15, "lie", "sad")
    return svg(b)


@art("12_dream", "Kashtanka's dream: she and a shaggy old poodle sniff noses and run off, with Fedyushka laughing, through a soft starry sky", [[.5, .6], [.2, .35], [.8, .4]])
def a12():
    b = sparkles(12, 40, y1=520) + circ(1380, 150, 70, "#fff3b0") + "".join(cloud(x, y, s, c) for x, y, s, c in ((250, 760, 2.4, "#e8e0fa"), (800, 820, 3.0, "#f6f0ff"), (1360, 770, 2.4, "#e8e0fa")))
    poodle = ell(0, -110, 100, 62, "#e8e4ee") + "".join(rect(i, -76, 30, 72, "#e8e4ee", 14) + circ(i + 15, -12, 24, "#fff") for i in (-70, -20, 40))
    poodle += circ(-108, -160, 30, "#fff") + path("M-90 -130 L-108 -158", "none", "#e8e4ee", 16) + circ(96, -176, 62, "#fff") + ell(56, -160, 28, 56, "#e8e4ee") + ell(150, -158, 46, 32, "#e8e4ee") + ell(186, -166, 16, 13, INK)
    poodle += "".join(circ(x, y, 22, "#fff") for x, y in ((70, -232), (100, -244), (130, -228), (-40, -158), (0, -170), (40, -160), (160, -132), (140, -124)))
    poodle += circ(112, -188, 11, INK) + circ(115, -192, 4, "#fff") + circ(146, -192, 13, "#f4f8ff", 'stroke="#a8b8d8" stroke-width="4"') + path("M140 -140 q16 8 30 -2", "none", INK, 5)
    b += g(poodle, 1030, 700, 1.35, -1) + kash(560, 700, 1.45, "run", "happy")
    b += fedya(260, 650, 1.0, "open", lh=(-110, -190), rh=(100, -200))
    return svg(b, "#5a5aa8", "#d8b8e8")


# ---------------------------------------------------------------- III
@art("13_morning", "Morning: Kashtanka peeps round the door and sees the stranger still asleep under his flannel blanket", [[.65, .6], [.2, .7], [.45, .3]])
def a13():
    b = room("#cfe4f4", "#c89264", 650, "#bfd8ee") + window(620, 100, 320, 330, "#ffe8b0", False) + glow(780, 230, 320, .6)
    wood = "#b57a4a"
    b += rect(760, 420, 40, 370, wood, 16) + rect(1500, 520, 40, 270, wood, 16) + circ(780, 414, 30, wood) + rect(780, 660, 750, 40, wood, 12) + rect(786, 610, 740, 60, "#fffdf6", 24) + ell(890, 590, 100, 42, "#fff", 'stroke="#d8d2e4" stroke-width="4"')
    sleeper = circ(0, 0, 58, SKIN) + path("M-58 0 Q-64 -70 6 -64 Q62 -62 58 -4 Q30 -40 0 -36 Q-36 -36 -58 0 Z", "#7a5236") + face(0, 4, 52, "sleep")
    b += g(sleeper, 900, 552, rot=-12) + path("M950 590 Q1240 470 1500 600 L1504 690 Q1200 730 950 670 Z", "#d8687a") + "".join(path(f"M{x} {y} v80", "none", "#f4c8c0", 10) for x, y in ((1080, 548), (1200, 540), (1320, 552), (1420, 580)))
    b += ell(1160, 830, 46, 18, "#4a3428") + rect(1130, 730, 54, 100, "#4a3428", 20) + ell(1260, 838, 46, 18, "#4a3428") + rect(1232, 742, 54, 98, "#4a3428", 20)
    b += rect(40, 140, 300, 660, "#8a5a3a", 12) + kash(250, 800, 1.2, "stand", "smile", tail="up") + path("M40 140 L190 175 V770 L40 805 Z", "#a8744a") + circ(160, 490, 14, GOLD)
    return svg(b)


@art("14_hiss", "In the little room with the dirty wallpaper a gander and a white tom-cat hiss at the surprised Kashtanka", [[.62, .65], [.25, .7], [.82, .55]])
def a14():
    b = dirty_room() + trough(1450, 790, .7)
    b += mattress(1330, 810, .85, "#c89a6a") + cat(1330, 790, 1.5, "hiss")
    b += gander(960, 830, 1.6, "hiss", flip=-1)
    b += kash(290, 830, 1.35, "stand", "bark", tail="low")
    return svg(b)


@art("15_peace", "The master in his dressing gown comes in and tells everyone to go to their places", [[.5, .4], [.18, .75], [.8, .75]])
def a15():
    b = dirty_room() + mattress(1310, 810, 1.0, "#c89a6a") + cat(1310, 790, 1.35, "calm")
    b += stranger(780, 840, 1.55, "robe", "open", lh=(-160, -240), rh=(160, -130))
    b += kash(300, 830, 1.2, "sit", "sad") + gander(1060, 850, 1.15, "talk", flip=-1)
    return svg(b)


@art("16_auntie", "The master strokes the dog and gives her a new name: Auntie", [[.4, .65], [.8, .6], [.55, .3]])
def a16():
    b = dirty_room() + mattress(1360, 800, .9, "#c89a6a") + cat(1360, 782, 1.2, "calm")
    b += g(stranger(0, 0, 1.45, "robe", "smile", lh=(-90, -110), rh=(158, -92)), 520, 850, rot=10)
    b += kash(900, 840, 1.45, "sit", "happy", flip=-1)
    b += gander(1170, 830, 1.0, "talk", flip=-1)
    return svg(b)


@art("17_trough", "Kashtanka and the gander share the peas and crusts in the little trough", [[.5, .7], [.2, .6], [.82, .6]])
def a17():
    b = dirty_room() + mattress(1340, 790, .85, "#c89a6a") + cat(1340, 774, 1.2, "calm")
    b += kash(520, 810, 1.55, "stand", "happy", rot=8)
    b += gander(1010, 815, 1.6, "stand", flip=-1)
    b += trough(790, 860, 1.45)
    return svg(b)


# ---------------------------------------------------------------- IV
@art("18_bell", "Ivan Ivanych pulls the string with his beak and rings the bell on the wooden frame while his teacher claps", [[.45, .45], [.8, .6], [.18, .75]])
def a18():
    b = dirty_room() + gallows_p(720, 810, 1.1, ring=True)
    b += gander(490, 830, 1.35, "stand") + path("M612 555 L596 468", "none", "#8a5a3a", 8)
    b += stranger(1260, 850, 1.35, "robe", "open", lh=(-50, -170), rh=(30, -165))
    b += kash(180, 840, .95, "sit", "smile")
    return svg(b)


@art("19_bang", "Bang! The gander pulls the other string, the toy pistol goes off in a burst of sparks, and the delighted dog barks and runs round", [[.62, .45], [.22, .72], [.8, .75]])
def a19():
    b = dirty_room() + gallows_p(740, 810, 1.1, bang=True)
    b += gander(1100, 830, 1.35, "stand", flip=-1) + path("M968 558 L836 462", "none", "#8a5a3a", 8)
    b += kash(330, 830, 1.35, "run", "bark")
    b += stranger(1420, 850, 1.15, "robe", "smile", lh=(-120, -260), rh=(80, -100))
    return svg(b)


@art("20_hoop", "The gander flies through a striped hoop held by his teacher, while Auntie watches in delight", [[.48, .45], [.2, .72], [.8, .55]])
def a20():
    b = dirty_room() + stranger(1190, 850, 1.45, "robe", "smile", lh=(-190, -200), rh=(120, -260))
    b += path("M1360 470 Q1480 300 1380 200 Q1290 130 1200 230", "none", "#8a5a3a", 8)
    b += hoop(780, 450, 190) + gander(750, 540, 1.35, "fly") + hoop(780, 450, 190, True) + path("M866 452 L915 575", "none", "#e8506a", 16)
    b += rect(430, 740, 50, 80, "#e8506a", 10) + rect(980, 740, 50, 80, "#e8506a", 10) + path("M455 760 H1005", "none", "#ffd36b", 18)
    b += kash(240, 840, 1.15, "sit", "howl")
    return svg(b)


@art("21_pig", "Khavronya Ivanovna, a cheerful black pig, trots into the room and gives the old cat a friendly nudge", [[.5, .65], [.2, .55], [.8, .6]])
def a21():
    b = dirty_room() + rect(40, 150, 300, 500, "#e8d8b0", 14) + rect(66, 176, 250, 474, "#6a4a3a", 8)
    b += person(190, 650, 1.15, "#8a7a9a", "scarf", skirt=True, lh=(-60, -110), rh=(60, -110))
    b += pig(640, 830, 1.55) + cat(1030, 824, 1.45, "open", flip=-1) + gander(1280, 830, 1.15, "talk", flip=-1)
    b += kash(1500, 850, .95, "sit", "smile", flip=-1)
    return svg(b)


@art("22_pyramid", "The Egyptian pyramid: the cat stands on the gander, and the gander stands on the pig's back", [[.45, .4], [.45, .72], [.8, .65]])
def a22():
    b = dirty_room() + pig(640, 850, 1.5) + gander(610, 590, 1.3, "stand")
    standing = cat(0, 0, 1.15, "calm")
    b += g(standing, 560, 468)
    b += stranger(1200, 850, 1.4, "robe", "smile", lh=(-190, -270), rh=(120, -250))
    b += kash(1450, 850, .95, "sit", "happy", flip=-1)
    return svg(b)


@art("53_tumble", "The old cat yawns, loses his balance and the whole pyramid tumbles down", [[.45, .5], [.2, .7], [.8, .6]])
def a53():
    b = dirty_room() + pig(700, 850, 1.45)
    b += gander(380, 600, 1.2, "fly", flip=-1, rot=24) + cat(990, 470, 1.25, "yawn", rot=48)
    b += "".join(star(x, y, k, "#fff6c0") for x, y, k in ((620, 330, 34), (760, 240, 24), (1150, 330, 28), (300, 330, 22)))
    b += stranger(1330, 850, 1.3, "robe", "open", lh=(-130, -310), rh=(130, -310))
    return svg(b)


@art("23_night", "Evening in the little room: Auntie, the cat and the gander settle down together to sleep", [[.3, .75], [.55, .7], [.78, .7]])
def a23():
    b = dirty_room(True) + window(660, 120, 280, 300, "#2c3a6e", True, False) + moonbeam(800, 320)
    b += mattress(330, 810, 1.1) + kash(330, 795, 1.2, "sleep")
    b += gander(810, 830, 1.2, "sit", "shut") + mattress(1260, 810, .95, "#c89a6a") + cat(1260, 794, 1.35, "calm") + trough(1490, 860, .6)
    return svg(b)


# ---------------------------------------------------------------- V
@art("24_speech", "Morning: Ivan Ivanych holds his head high and makes a long speech, while Auntie and the cat try to sleep", [[.5, .55], [.2, .75], [.8, .7]])
def a24():
    b = dirty_room() + window(640, 100, 300, 300, "#cfe8ff", False) + glow(790, 220, 330, .5)
    b += mattress(300, 810, 1.1) + kash(290, 794, 1.15, "lie", "shut")
    b += gander(740, 830, 1.8, "talk")
    for x, y, s in ((1000, 320, 1.0), (1090, 230, .75), (1170, 350, .6)):
        b += g(path("M-60 0 Q-70 -60 0 -60 Q70 -60 60 0 Q50 40 0 36 L-34 60 L-24 32 Q-58 26 -60 0 Z", "#fff", "#a8a0b8", 5) + path("M-34 -22 q16 -14 32 0 t32 0 M-28 6 q12 -10 24 0 t24 0", "none", "#8a82a0", 6), x, y, s)
    b += mattress(1320, 810, .95, "#c89a6a") + cat(1320, 794, 1.35, "calm")
    return svg(b)


@art("25_cat", "Fyodor Timofeyich, the old white cat, dozes on his mattress and looks as if nothing in the world could interest him", [[.5, .6], [.15, .75], [.82, .7]])
def a25():
    b = dirty_room() + window(120, 120, 260, 280, "#cfe8ff", False)
    b += mattress(800, 800, 2.0, "#c89a6a") + cat(800, 766, 2.4, "calm")
    b += trough(1330, 850, 1.0) + g(path("M-60 -18 H60 L44 6 H-44 Z", "#8ab0d8") + ell(0, -18, 60, 12, "#fff") + ell(0, -26, 34, 14, "#c98a4a"), 300, 850, 1.3)
    return svg(b)


@art("26_evening", "Alone in the evening, Auntie dreams of two dim, dear figures that smell of glue and shavings", [[.65, .35], [.3, .75], [.85, .6]])
def a26():
    b = dirty_room(True) + window(90, 120, 250, 280, "#2c3a6e", True, True)
    figs = luka(-110, 190, .98, "smile", lh=(-70, -110), rh=(70, -110)) + fedya(150, 190, .98, "smile")
    b += bubble(f'<g opacity=".62">{g(figs, 1040, 270)}</g>', 1050, 290, 380, 230, ((720, 520), (650, 590)))
    b += mattress(450, 830, 1.15) + kash(440, 815, 1.25, "lie", "sad")
    return svg(b)


@art("27_sugar", "Auntie stands up on her hind legs to catch a lump of sugar that her teacher holds high", [[.45, .5], [.75, .45], [.3, .75]])
def a27():
    b = dirty_room() + stranger(1060, 850, 1.55, "robe", "smile", lh=(-168, -304), rh=(90, -110))
    b += sugar(800, 366)
    b += kash(600, 840, 1.55, "beg", "happy")
    b += mattress(1430, 810, .7, "#c89a6a") + cat(1430, 796, .95, "open") + gander(190, 830, 1.1, "talk")
    return svg(b)


@art("28_talent", "Talent! Auntie leaps through the hoop and her teacher cannot hide his joy", [[.45, .45], [.8, .55], [.2, .7]])
def a28():
    b = dirty_room() + stranger(1190, 850, 1.45, "robe", "open", lh=(-190, -200), rh=(130, -300))
    b += hoop(760, 440, 220) + kash(750, 540, 1.3, "run", "happy") + hoop(760, 440, 220, True) + path("M860 445 L915 575", "none", "#e8506a", 16)
    b += sparkles(28, 16, 120, 1050, 90, 330, "#ffd84a", 32)
    b += gander(260, 840, 1.1, "talk") + cat(480, 846, .9, "open")
    return svg(b)


# ---------------------------------------------------------------- VI
@art("29_restless", "In the dark and stuffy night Auntie sits up on her mattress as the gander gives a strange cry", [[.3, .7], [.7, .65], [.52, .25]])
def a29():
    b = dirty_room(True) + window(660, 110, 250, 260, "#222a56", True, False)
    b += mattress(430, 815, 1.2) + kash(430, 800, 1.3, "sit", "sad")
    b += gander(1120, 830, 1.4, "sit", "tired", flip=-1)
    b += path("M950 520 q-30 -20 -20 -52 M915 560 q-52 -12 -66 -52 M960 478 q4 -30 26 -44", "none", "#fff6c0", 9)
    b += cat(1440, 836, .95, "night")
    return svg(b)


@art("30_dreamtub", "Auntie's dream: two big shaggy black dogs stand by a steaming tub of food and will not share it", [[.55, .65], [.2, .7], [.82, .4]])
def a30():
    b = cloud(300, 180, 1.4, "#e8dcf6") + cloud(1250, 140, 1.1, "#e8dcf6") + houses(600, 12, True, ("#9a8ab8", "#a89ac0", "#8a82b0")) + rect(0, 596, 1600, 304, "#d8d0ec")
    def bigdog(x, flip):
        c, d = "#4a4460", "#5c5676"
        k = path("M-96 -120 q-60 -10 -50 -80", "none", c, 30) + "".join(rect(i, -80, 36, 78, c, 14) for i in (-80, -34, 40)) + ell(-12, -110, 112, 66, c)
        k += "".join(circ(i, j, 16, d) for i, j in ((-90, -140), (-62, -156), (-36, -130), (30, -150)))
        k += circ(84, -170, 62, c) + path("M40 -200 Q10 -150 44 -120 Q62 -160 66 -208 Z", d) + ell(134, -150, 44, 32, d) + ell(170, -158, 14, 12, "#2a2438")
        k += circ(100, -184, 12, "#fff") + circ(104, -183, 7, INK) + path("M78 -208 l36 10", "none", "#d8d0ec", 7) + path("M112 -128 q26 -12 52 2", "none", "#d8d0ec", 6)
        return g(k, x, 780, 1.25, flip)
    tub = path("M-170 -140 L170 -140 L130 0 L-130 0 Z", "#a8744a") + path("M-156 -90 H156 M-138 -36 H138", "none", "#7a4a30", 12) + ell(0, -140, 170, 28, "#e8c888")
    tub += path("M-70 -170 q-34 -46 0 -86 t0 -92 M10 -180 q34 -50 0 -92 t0 -96 M90 -168 q-30 -40 0 -80 t0 -86", "none", "#fff", 18, 'opacity=".8"')
    b += bigdog(620, 1) + bigdog(1290, -1) + g(tub, 955, 840)
    b += kash(210, 850, 1.1, "sit", "sad")
    return svg(b, "#8a78c0", "#e8c8e0")


@art("31_candle", "The master comes in with a candle in his dressing gown to see what is wrong with the gander", [[.4, .5], [.68, .75], [.15, .7]], "flicker")
def a31():
    b = dirty_room(True) + glow(640, 440, 520, .55) + stranger(520, 850, 1.45, "robe", "sad", lh=(-90, -110), rh=(130, -230))
    b += candle(722, 520, 2.0, "#e8b030")
    b += gander(1010, 830, 1.35, "sit", "tired", flip=-1)
    b += mattress(1380, 810, .8, "#c89a6a") + cat(1380, 796, 1.1, "open") + kash(190, 840, 1.0, "sit", "sad")
    return svg(b)


@art("32_greeneyes", "In the darkness the old cat comes up to Auntie for the first time, his green eyes shining, and she licks his paw", [[.5, .65], [.25, .4], [.8, .75]])
def a32():
    b = dirty_room(True) + window(150, 130, 260, 270, "#222a56", True, True) + moonbeam(290, 320)
    b += mattress(560, 820, 1.4) + kash(520, 800, 1.45, "lie", "sad") + cat(1000, 830, 1.65, "night", flip=-1)
    b += gander(1390, 830, .9, "sit", "shut", flip=-1)
    return svg(b)


@art("33_saucer", "The master sits on the floor and tenderly sets a saucer of water before his old friend the gander", [[.5, .65], [.2, .55], [.82, .7]], "flicker")
def a33():
    b = dirty_room(True) + glow(640, 560, 520, .5)
    b += ell(500, 840, 190, 52, "#55506a") + ell(650, 848, 60, 20, "#2f2a3a")
    b += g(stranger(0, 0, 1.4, "robe", "sad", lh=(-100, -120), rh=(165, -78)), 480, 906)
    b += candle(190, 850, 2.0, "#e8b030")
    b += gander(970, 830, 1.35, "sit", "shut", flip=-1) + ell(780, 842, 78, 20, "#d8e4f4") + ell(780, 838, 56, 12, "#8ac0e8")
    b += cat(1250, 840, 1.0, "open", flip=-1) + kash(1450, 850, .95, "sit", "cry", flip=-1)
    return svg(b)


@art("51_bedroom", "The troubled master sits on his bed, and Auntie and the old cat press close to his feet to comfort him", [[.5, .5], [.3, .75], [.72, .75]], "flicker")
def a51():
    b = night_room() + window(110, 130, 250, 280, "#2c3a6e", True, True)
    wood = "#a87048"
    b += rect(520, 430, 36, 340, wood, 14) + rect(1280, 520, 36, 250, wood, 14) + rect(540, 650, 760, 100, "#8a6aa0", 28) + ell(650, 624, 100, 44, "#fffdf6")
    b += glow(1440, 480, 240, .7) + rect(1380, 640, 130, 170, wood, 12) + candle(1445, 640, 2.0, "#e8b030")
    b += stranger(880, 800, 1.3, "robe", "sad", lh=(-60, -110), rh=(60, -110))
    b += kash(560, 850, 1.1, "sit", "sad") + cat(1130, 850, 1.1, "open", flip=-1)
    return svg(b)


@art("34_dawn", "Dawn comes to the little room; the gander's mattress place is empty, and a white feather drifts in the first light", [[.5, .35], [.45, .75], [.8, .7]])
def a34():
    b = dirty_room() + window(560, 90, 480, 400, "#ffd8b0", False) + circ(800, 400, 90, "#fff3b0") + glow(800, 340, 460, .8)
    b += path("M600 490 Q700 400 800 450 T1000 440 V490 Z", "#c8a8d0")
    b += gander(690, 250, .48, "fly") + sparkles(34, 8, 600, 1000, 120, 300, "#fff", 18)
    b += path("M780 800 Q840 740 900 770 Q860 800 790 804 Z", "#eef0f6", "#c7ccd8", 4) + path("M770 806 L880 772", "none", "#a4abbd", 5)
    b += mattress(300, 810, 1.0) + kash(300, 794, 1.1, "lie", "sad") + mattress(1310, 810, .95, "#c89a6a") + cat(1310, 794, 1.3, "calm")
    return svg(b)


@art("35_undersofa", "Auntie sits sadly under the sofa in the drawing room and whines in a thin little voice", [[.5, .75], [.18, .6], [.8, .6]])
def a35():
    b = bright_room("#e8dcc8", "#b88a60") + rect(1330, 160, 220, 560, "#8a5a3a", 14) + rect(1346, 180, 188, 250, "#a8744a", 8) + circ(1360, 450, 10, GOLD)
    b += path("M1240 760 q20 -30 50 -10 M1280 730 l-8 46", "none", "#f4e4c8", 14) + path("M1230 640 l90 0 M1232 640 q48 70 92 0 M1275 640 v70", "none", "#c8c0b8", 3)
    sofa_ = rect(-360, -520, 720, 190, "#b86a80", 70) + rect(-360, -390, 720, 100, "#cc8294", 30) + rect(-420, -460, 100, 190, "#b86a80", 40) + rect(320, -460, 100, 190, "#b86a80", 40)
    sofa_ += rect(-340, -300, 680, 26, "#8a4a5a", 10) + rect(-340, -280, 40, 280, "#7a4a30", 10) + rect(300, -280, 40, 280, "#7a4a30", 10)
    b += rect(450, 540, 700, 280, "#6a5260", 20, 'opacity=".28"') + g(sofa_, 800, 830)
    b += kash(740, 830, 1.0, "lie", "cry")
    return svg(b)


# ---------------------------------------------------------------- VII
@art("36_ready", "The master, in fur coat and top hat, tucks the sleepy cat inside his coat and calls Auntie to come along", [[.45, .45], [.7, .75], [.2, .6]])
def a36():
    b = dirty_room() + rect(120, 150, 300, 490, "#e8d8b0", 14) + rect(146, 176, 250, 464, "#8a5a3a", 8) + circ(370, 420, 14, GOLD)
    b += stranger(720, 850, 1.55, "coat", "smile", lh=(-30, -140), rh=(40, -120), hold=g(cat(0, 0, .55, "calm"), 10, -90) + path("M-40 -96 Q10 -70 60 -96", "none", "#c99a70", 26))
    b += kash(1100, 840, 1.35, "stand", "happy", flip=-1, tail="wag")
    return svg(b)


@art("37_sleigh", "A sledge drives through the snowy evening: the anxious master, with Auntie at his feet", [[.45, .6], [.75, .55], [.15, .4]], "snow")
def a37():
    b = street(520, ("#3c4478", "#a890b8"), 9) + lamp(180, 640, .85) + lamp(1470, 620, .8)
    b += stranger(520, 700, 1.0, "coat", "sad", lh=(-40, -130), rh=(40, -130))
    b += kash(710, 702, .72, "sit", "smile")
    b += path("M340 640 Q360 600 420 640 H800 Q850 640 860 590 L880 600 Q870 730 760 730 H400 Q340 720 340 640 Z", "#c8486a") + path("M340 780 H880 Q950 776 940 716 M420 728 V780 M760 728 V780", "none", "#5a4a60", 20)
    b += path("M870 640 Q960 660 1030 620", "none", "#6a4028", 12) + horse(1130, 790, 1.2)
    return svg(b + snowfall(8, 130), "#3c4478", "#a890b8")


@art("38_circus", "The circus: a big round building like a soup tureen turned upside down, with three bright glass doors and a dozen lamps", [[.5, .55], [.22, .75], [.5, .2]], "snow")
def a38():
    b = path("M260 520 Q280 130 800 130 Q1320 130 1340 520 Z", "#e8708a") + "".join(path(f"M800 132 Q{800+(x-800)*1.05:.0f} 220 {x} 520", "none", "#fff0d8", 26) for x in (400, 590, 800, 1010, 1200))
    b += ell(800, 128, 80, 26, "#ffd36b") + circ(800, 90, 30, "#ffd36b") + rect(230, 510, 1140, 240, "#ffe0b0", 12) + rect(210, 500, 1180, 40, "#d8486a", 16)
    for x in (470, 800, 1130):
        b += glow(x, 660, 180, .85) + path(f"M{x-100} 750 V620 Q{x} 540 {x+100} 620 V750 Z", "#c89a40") + path(f"M{x-82} 750 V626 Q{x} 562 {x+82} 626 V750 Z", "#fff2b8") + path(f"M{x} 580 V750", "none", "#c89a40", 8)
    b += "".join(glow(x, 530, 46, 1) + circ(x, 530, 17, "#fff6c0") for x in range(290, 1330, 92))
    b += snow_ground(750)
    b += person(120, 860, .85, "#6a5a8a", "top") + person(330, 850, .8, "#c8687a", "scarf", skirt=True) + person(1240, 850, .8, "#5a7a9a", "cap", flip=-1) + horse(1460, 830, .7, flip=-1)
    b += fedya(1070, 850, .65, "open", lh=(-70, -80), rh=(-70, -170))
    return svg(b + snowfall(9, 90), "#2c3466", "#8a7ab8")


@art("39_menagerie", "Behind the scenes: from their stalls a horse, a cow, a donkey and an enormous elephant look out, while Auntie peeps from the fur coat", [[.7, .45], [.25, .4], [.48, .7]])
def a39():
    b = rect(0, 0, 1600, 900, "#7a6078") + "".join(path(f"M{x} 0 V700", "none", "#6c546c", 8) for x in range(80, 1600, 110)) + glow(800, 120, 500, .45)
    b += elephant(1190, 720, 1.05, -1) + horse(260, 700, 1.15, "#e8e0d0", "#a89a88")
    cow = ell(0, 0, 74, 88, "#f4ece0") + ell(-30, -34, 32, 28, "#a8603c") + ell(0, 54, 62, 40, "#f0b8b0") + circ(-20, 56, 8, INK) + circ(20, 56, 8, INK) + path("M-52 -66 Q-96 -90 -86 -134 M52 -66 Q96 -90 86 -134", "none", "#e8d8a8", 22) + ell(-96, -34, 38, 20, "#f4ece0") + ell(96, -34, 38, 20, "#f4ece0") + circ(-28, -14, 11, INK) + circ(28, -14, 11, INK)
    b += g(cow, 600, 470)
    b += rect(0, 600, 1600, 40, "#c89264", 12) + "".join(rect(x, 560, 36, 260, "#a8744a", 12) for x in (40, 420, 780, 1560)) + rect(0, 690, 1600, 34, "#b88050", 12) + rect(0, 790, 1600, 110, "#d8b878")
    coat_ = stranger(0, 0, 1.2, "coat", "smile", lh=(-80, -110), rh=(30, -140), hold=g(_peek(), -6, -150, .55))
    b += g(coat_, 640, 880)
    return svg(b)


def _peek():
    from kit import _doghead
    return _doghead("open") + path("M-60 40 Q20 90 90 50", "none", "#c99a70", 44)


def dressing_room(flame=True):
    b = rect(0, 0, 1600, 900, "#a8a8bc") + "".join(path(f"M{x} 0 V680", "none", "#9494aa", 8) for x in range(60, 1600, 120)) + rect(0, 680, 1600, 220, "#b08a68")
    if flame:
        b += glow(1450, 230, 260, 1) + rect(1500, 280, 100, 22, "#7a7a90", 8) + rect(1440, 270, 70, 20, "#7a7a90", 8) + path("M1450 280 Q1360 230 1380 170 Q1410 200 1420 150 Q1450 190 1468 140 Q1490 190 1520 170 Q1530 240 1450 280 Z", "#ffc84a") + path("M1450 268 Q1416 230 1436 196 Q1450 220 1466 190 Q1494 230 1450 268 Z", "#fff4b0")
    b += rect(40, 120, 220, 26, "#8a5a3a", 10) + path("M80 140 Q60 320 100 420 Q160 330 130 140 Z", "#c8486a") + path("M160 140 Q150 300 200 360 Q250 280 220 140 Z", "#5aa8a8")
    return b


def stool(x, y):
    return rect(x - 70, y - 120, 140, 30, "#a8744a", 12) + path(f"M{x-52} {y-92} L{x-70} {y} M{x+52} {y-92} L{x+70} {y}", "none", "#8a5a34", 20)


@art("40_dressing", "Sitting before the looking-glass in his dressing room, the master puts on the white face, the tufted wig and the baggy costume of a clown", [[.4, .45], [.72, .4], [.65, .8]], "flicker")
def a40():
    b = dressing_room() + rect(850, 130, 400, 420, "#c99a30", 40) + rect(874, 154, 352, 372, "#cfe8f4", 24)
    refl = clown(0, 0, 1.0)
    b += '<clipPath id="m"><rect x="874" y="154" width="352" height="372" rx="24"/></clipPath>' + f'<g clip-path="url(#m)">{g(refl, 1050, 700, 1.05)}</g>'
    b += rect(820, 590, 460, 36, "#a8744a", 10) + rect(850, 620, 30, 220, "#8a5a34", 8) + rect(1220, 620, 30, 220, "#8a5a34", 8)
    b += circ(900, 568, 24, "#fff") + rect(950, 545, 40, 46, "#e8506a", 8) + rect(1160, 536, 34, 56, "#6a8fc8", 8)
    b += stool(480, 850) + clown(480, 836, 1.2, "smile", lh=(-120, -120), rh=(80, -290), hold=path("M80 -290 l40 -40", "none", "#e8404a", 14))
    b += cat(1060, 850, .75, "calm") + kash(180, 850, .95, "sit", "sad")
    return svg(b)


@art("41_clown", "The clown in his enormous flowery trousers, one leg brown and one yellow, with a zigzag collar and green shoes; Auntie can hardly believe it is her master", [[.45, .35], [.45, .75], [.8, .7]], "flicker")
def a41():
    b = dressing_room() + clown(660, 850, 1.85, "smile", lh=(-140, -150), rh=(140, -250))
    b += kash(1160, 850, 1.35, "stand", "bark", flip=-1, tail="low") + stool(1450, 850) + cat(1450, 856, .6, "calm")
    return svg(b)


@art("42_suitcase", "The nervous clown opens a small suitcase and kisses Auntie on the head before she climbs in beside the cat", [[.5, .6], [.75, .75], [.25, .45]], "flicker")
def a42():
    b = dressing_room() + suitcase(1120, 850, 1.5, True) + cat(1180, 716, .9, "open")
    b += g(clown(0, 0, 1.4, "shut", lh=(-80, -110), rh=(155, -110)), 450, 860, rot=11)
    b += kash(830, 850, 1.15, "sit", "smile", flip=-1)
    return svg(b)


@art("43_ring", "And here I am! In the bright circus ring the suitcase flies open and out springs Auntie, running round the clown", [[.45, .65], [.75, .65], [.5, .25]])
def a43():
    b = ring(5)
    b += clown(430, 860, 1.3, "open", lh=(-140, -300), rh=(140, -300))
    b += suitcase(900, 850, 1.1, True) + cat(930, 750, .8, "open")
    b += kash(1260, 720, 1.2, "run", "bark")
    return svg(b)


@art("52_hug", "The clown flops down on the sand and hugs the cat and Auntie, his dear uncle and auntie", [[.5, .65], [.2, .3], [.8, .3]])
def a52():
    b = ring(6)
    b += ell(800, 840, 380, 70, "#d8b068")
    b += g(clown(0, 0, 1.45, "smile", lh=(-190, -190), rh=(190, -190)), 800, 900)
    b += kash(1030, 860, 1.05, "sit", "happy", flip=-1) + cat(560, 860, 1.15, "calm")
    b += path("M672 642 Q540 660 530 778 M930 645 Q1060 660 1085 778", "none", "#c8486a", 40) + circ(530, 780, 26, SKIN) + circ(1085, 780, 26, SKIN)
    return svg(b)


@art("44_chair", "Auntie sits up on a chair in the ring while the cat dances the kamarinsky, looking bored", [[.4, .6], [.75, .65], [.55, .25]])
def a44():
    chair = rect(-80, -190, 160, 28, "#c8486a", 10) + rect(-74, -170, 20, 170, "#ffd36b", 8) + rect(54, -170, 20, 170, "#ffd36b", 8) + rect(-92, -390, 22, 230, "#ffd36b", 8) + rect(-92, -390, 70, 40, "#c8486a", 14)
    b = ring(7) + g(chair, 500, 850) + kash(500, 662, 1.1, "sit", "howl")
    b += cat(930, 840, 1.45, "calm", rot=-8) + path("M830 590 q-20 -20 -10 -46 M1040 600 q24 -18 20 -48", "none", "#fff", 9)
    b += clown(1280, 860, 1.25, "open", lh=(-150, -200), rh=(140, -290))
    return svg(b)


@art("45_flute", "The clown plays his little pipe and Auntie howls along from her chair while the audience applauds", [[.45, .55], [.75, .55], [.5, .2]])
def a45():
    chair = rect(-80, -190, 160, 28, "#c8486a", 10) + rect(-74, -170, 20, 170, "#ffd36b", 8) + rect(54, -170, 20, 170, "#ffd36b", 8) + rect(-92, -390, 22, 230, "#ffd36b", 8) + rect(-92, -390, 70, 40, "#c8486a", 14)
    b = ring(8) + g(chair, 520, 860) + kash(520, 672, 1.2, "sit", "howl")
    b += clown(1090, 860, 1.4, "shut", lh=(-70, -260), rh=(-150, -262), hold=path("M-4 -272 L-205 -256", "none", "#a8603c", 18) + "".join(circ(-60 - i * 34, -268 + i * 3, 4, INK) for i in range(4)))
    for x, y in ((760, 330), (850, 240), (940, 350), (350, 250)):
        b += ell(x, y, 22, 16, "#fff6c0") + path(f"M{x+20} {y} V{y-80} q28 6 32 32", "none", "#fff6c0", 10)
    b += cat(1430, 860, .9, "yawn")
    return svg(b)


@art("46_gallery", "High up in the gallery Fedyushka and Luka Alexandrych lean over the rail and shout: Kashtanka!", [[.5, .45], [.2, .65], [.82, .65]])
def a46():
    r = R(46)
    b = rect(0, 0, 1600, 900, "#7a3a58") + glow(800, 360, 520, .6)
    for y in (250, 790):
        for i in range(0, 1600, 150):
            if y == 790 or i < 400 or i > 1100:
                b += head(i + 75, y, 1.45, r.choice(("#6a4030", "#c9862f", "#3a2a2a", "#d8c8b0")), r.choice(("#7a8ac0", "#c8687a", "#7aa880", "#c9a050")), r.choice(("smile", "open")), r.choice((None, "top", "scarf")))
    b += luka(980, 800, 1.4, "open", lh=(-70, -330), rh=(140, -320)) + fedya(640, 760, 1.5, "open", lh=(-120, -260), rh=(110, -250))
    b += rect(0, 590, 1600, 44, "#e8b850", 14) + "".join(rect(x, 630, 26, 90, "#c89a40", 8) for x in range(40, 1600, 110)) + rect(0, 710, 1600, 30, "#e8b850", 10)
    b += "".join(path(f"M{x} {y} l{dx} {dy}", "none", "#fff6c0", 14) for x, y, dx, dy in ((430, 190, -60, -40), (410, 270, -70, 0), (1180, 170, 60, -40), (1200, 260, 70, 0)))
    return svg(b)


@art("47_leap", "Kashtanka leaps over the barrier and is passed from hand to hand, higher and higher, up to the gallery", [[.45, .55], [.78, .25], [.2, .75]])
def a47():
    r = R(47)
    b = rect(0, 0, 1600, 900, "#7a3a58")
    rows = ((250, 1020, "#6a3050"), (450, 640, "#7a3a58"), (650, 260, "#8a4460"))
    for y, x0, col in rows:
        b += rect(0, y + 40, 1600, 160, col) + rect(0, y + 100, 1600, 22, "#e8b850")
        for i in range(0, 1600, 160):
            b += head(i + 80, y + 36, 1.15, r.choice(("#6a4030", "#c9862f", "#3a2a2a", "#d8c8b0")), r.choice(("#7a8ac0", "#c8687a", "#7aa880", "#c9a050", "#9a7ab8")), r.choice(("smile", "open")), r.choice((None, None, "top", "scarf")))
    b += "".join(arm(sx, sy, hx, hy, c, 28) for sx, sy, hx, hy, c in ((400, 700, 520, 590, "#7a8ac0"), (720, 720, 690, 590, "#c8687a"), (880, 500, 960, 400, "#7aa880"), (640, 500, 740, 440, "#c9a050")))
    b += fedya(1330, 300, .95, "open", lh=(-150, -140), rh=(60, -170)) + luka(1500, 320, .9, "smile", lh=(-80, -150), rh=(60, -100)) + rect(1160, 286, 440, 26, "#e8b850", 10)
    b += glow(760, 470, 300, .55) + kash(760, 560, 1.35, "run", "happy", rot=-20)
    b += path("M330 800 Q460 760 520 660", "none", "#fff", 10, 'stroke-dasharray="4 30"')
    return svg(b)


@art("48_home", "Home again: Kashtanka walks along the snowy street behind Luka Alexandrych and Fedyushka, who wears his father's cap", [[.55, .6], [.25, .75], [.8, .3]], "snow")
def a48():
    b = street(580, ("#2c3466", "#8a7ab8"), 11) + lamp(1290, 660, 1.05) + lamp(260, 640, .8)
    b += luka(850, 830, 1.35, "shut", lh=(-100, -130), rh=(100, -110), cap=False, rot=5) + fedya(1100, 845, 1.2, "smile", cap=True)
    b += kash(480, 850, 1.3, "stand", "happy", tail="wag")
    return svg(b + snowfall(10, 110), "#2c3466", "#8a7ab8")


@art("49_walkhome", "Kashtanka trots after her two masters, and the circus, the gander and the old cat float away behind her like a long dream", [[.65, .7], [.3, .3], [.15, .7]], "snow")
def a49():
    b = street(620, ("#2c3466", "#9a86c0"), 13)
    dream = gander(-190, 90, .9, "talk") + cat(40, 90, .85, "calm") + clown(230, 100, .6, "smile")
    b += bubble(f'<g opacity=".6">{g(dream, 420, 250)}</g>', 440, 250, 330, 170, ((640, 520), (700, 600)))
    b += luka(1190, 820, 1.05, "smile", cap=False) + fedya(1380, 830, 1.0, "smile", cap=True) + kash(820, 850, 1.25, "stand", "happy", tail="wag")
    return svg(b + snowfall(11, 80), "#2c3466", "#9a86c0")


# ---------------------------------------------------------------- covers
def cover(ru=False):
    b = glow(1500, 1750, 1300, .6) + circ(2520, 1120, 130, "#fff3b0") + glow(2520, 1120, 330, .6)
    b += g(houses(620, 6), 0, 1220, 1.875)
    b += path("M0 2350 Q700 2260 1500 2340 T3000 2300 V3000 H0 Z", "#eef4ff") + path("M0 2700 Q900 2600 1700 2720 T3000 2640 V3000 H0 Z", "#d8e4fa")
    b += lamp(520, 2560, 2.5) + kash(1450, 2640, 4.2, "sit", "happy")
    b += g(gander(0, 0, 1.0, "stand", flip=-1), 2520, 2620, 2.0) + cat(2090, 2700, 1.7, "open")
    r = R(77)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 2900), r.uniform(7, 17), "#fff", 'opacity=".9"') for _ in range(190))
    author, title, size = ("АНТОН ЧЕХОВ", "КАШТАНКА", 370) if ru else ("ANTON CHEKHOV", "KASHTANKA", 355)
    font = "Lora, 'Times New Roman', Georgia, serif"
    t = f'<text x="1500" y="330" text-anchor="middle" font-family="{font}" font-size="130" letter-spacing="30" fill="#ffe39a">{author}</text>'
    t += path("M1180 430 H1820", "none", "#ffd36b", 9)
    t += f'<text x="1500" y="830" text-anchor="middle" font-family="{font}" font-size="{size}" font-weight="700" fill="#fff8e4" textLength="2400" lengthAdjust="spacingAndGlyphs">{title}</text>'
    return svg(b + t, "#232a5c", "#8c7cba", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in FILES.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    print(len(FILES), "svg files")
