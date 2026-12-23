import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky_day(c=("#9cc4e0", "#f2e6c8")): return vgrad(0, 0, W, H, *c)

def hall_couch():
    b = wall("#d8c9a4", "#c9b98e", floor="#5a3a28", fy=640)
    b += rect(560, 120, 480, 420, "#2a1a14", 4) + vgrad(574, 134, 452, 392, "#bcd6e6", "#7fa070") + tree(700, 520, 300, seed=3) + tree(900, 520, 260, seed=5) + line(800, 134, 800, 526, "#2a1a14", 10)
    # fireplace
    b += rect(150, 300, 260, 340, "#8a7a6a") + rect(190, 410, 180, 230, "#1a1210") + rect(130, 280, 300, 30, "#a89888")
    # flower stands
    for x in (470, 1110, 1200):
        b += rect(x - 6, 400, 12, 240, "#4a2e1c")
        for i in range(7): b += circ(x + (i - 3) * 12, 380 - (i % 3) * 14, 18, ("#c8506a", "#e8c85a", "#f0ece0")[i % 3])
        b += ell(x, 410, 34, 14, "#3f5a34")
    b += rug(800, 800, 520)
    b += table(850, 700, 300, 150, cloth="#b08a5a")
    b += ell(850, 690, 40, 12, "#f0ece0")
    b += g(rect(-190, -110, 380, 40, "#7a2e34", 14) + rect(-200, -190, 60, 130, "#7a2e34", 14) + rect(-210, -150, 40, 60, "#6a2428", 10), 1220, 770, 1.0)
    b += lizaveta(1240, 770, 1.4, flip=-1, sit=True, arm=[(14, 66), (30, 40)], tilt=-6)
    b += alexandra(620, 800, 1.55, flip=1) + adelaida(730, 790, 1.5, flip=1)
    b += myshkin_town(330, 860, 1.8, flip=1)
    return b

def lebedev_morning():
    b = wall("#cdbb94", "#bfae82", floor="#6a4a30", fy=620)
    b += window(150, 130, 420, 330, sky=("#a9d0e8", "#f6ecc8"), rain=False, curtain="#c9a87a")
    b += glow(360, 300, 420, "#fff0c0", .45)
    b += g(path("M-210 -60 L210 -60 L210 0 L-210 0 Z", "#6e3a34") + rect(-210, -150, 40, 100, "#6e3a34", 12) + rect(-220, -100, 440, 54, "#8a4a40", 16) + ell(-80, -110, 70, 22, "#e8e0cc"), 440, 760, 1.2)
    b += myshkin_town(440, 760, 1.5, sit=True, flip=1, arm=[(18, 60), (40, 100)], tilt=8)
    b += lebedev(860, 840, 1.9, flip=-1, arm=[(30, 40), (60, 20)], arm2=[(-20, 50), (-30, 30)], tilt=-8)
    b += kolya(1450, 820, 1.7, flip=-1)
    b += table(1180, 540, 220, 140, cloth="#a88a62") + samovar(1150, 530, .7) + cup(1240, 524)
    b += rect(1180, 250, 300, 12, "#4a2e1c") + "".join(rect(1190 + i * 40, 205, 30, 45, c) for i, c in enumerate(("#7a4a3a", "#4a5a6a", "#8a7a4a", "#5a3a4a", "#6a6a4a", "#7a3a3a", "#4a6a5a")))
    return b

def letters():
    b = wall("#2c2230", "#241a28", floor="#1e1414", fy=640)
    b += window(1050, 120, 360, 340, sky=("#0e1224", "#2a2a4a"), rain=False, curtain="#4a1c2a", garden=True)
    b += table(620, 560, 760, 200, cloth="#5a2c34")
    for i in range(3):
        b += rect(470 + i * 130, 505 + i * 8, 120, 86, "#efe6d2", 2, f'transform="rotate({-8 + i * 7} {530 + i * 130} 550)"')
        for k in range(4): b += line(484 + i * 130, 525 + k * 14 + i * 8, 568 + i * 130, 523 + k * 14 + i * 8, "#6a5a52", 2, op(.6))
    b += candle(930, 560, 1.4)
    b += myshkin_town(260, 840, 1.9, sit=True, seat="#3a2420", flip=1, arm=[(10, 70), (60, 100)], tilt=10) if False else ""
    b += myshkin_town(300, 800, 1.9, sit=True, seat="#3a2420", flip=1, arm=[(30, 70), (130, 95)], tilt=14)
    b += glow(930, 500, 520, "#ffc873", .5)
    return b

def night_park():
    b = vgrad(0, 0, W, H, "#0e1530", "#2a3050", "#4a4058")
    b += circ(1250, 160, 60, "#f0e8c8", op(.85)) + glow(1250, 160, 300, "#f0e8c8", .3)
    b += hill(560, "#1a2a28", 4, 30)
    for x, h in ((100, 520), (330, 600), (1180, 560), (1450, 620), (700, 440)): b += tree(x, 640, h, leaf=("#1c3028", "#24382c", "#162622"), seed=int(x))
    b += rect(0, 660, W, 240, "#2e2a38") + path("M0 700 C500 680 1100 720 1600 690 L1600 790 C1100 820 500 780 0 800 Z", "#4a4450")
    # lamp post
    b += rect(1030, 330, 10, 380, "#1a1418") + rect(1012, 300, 46, 40, "#ffd890") + glow(1035, 320, 360, "#ffc873", .5)
    # carriage far
    b += rect(1300, 590, 110, 60, "#1a1418", 8) + circ(1320, 655, 20, "#2a2428") + circ(1390, 655, 20, "#2a2428") + horse(1470, 664, .45, flip=-1, col="#1c1418")
    b += rogozhin(1180, 720, 1.1, flip=-1)
    # kneeling Nastasya
    x0, y0 = 540, 840
    b += path(f"M{x0-130} {y0} C{x0-120} {y0-90} {x0-60} {y0-120} {x0} {y0-130} C{x0+70} {y0-120} {x0+130} {y0-80} {x0+150} {y0} Z", "#4a1c2e")
    b += path(f"M{x0-40} {y0-110} C{x0-50} {y0-230} {x0-20} {y0-290} {x0+10} {y0-300} C{x0+40} {y0-290} {x0+60} {y0-220} {x0+50} {y0-120} Z", "#5a2236")
    b += circ(x0 + 14, y0 - 350, 36, SKIN) + path(f"M{x0-24} {y0-350} C{x0-30} {y0-410} {x0+50} {y0-420} {x0+54} {y0-350} C{x0+40} {y0-380} {x0} {y0-380} {x0-24} {y0-350} Z", "#14101a") + circ(x0 + 14, y0 - 392, 24, "#14101a")
    b += path(f"M{x0+30} {y0-270} L{x0+120} {y0-300} L{x0+190} {y0-270}", "none", "#5a2236", 22) + circ(x0 + 196, y0 - 268, 11, SKIN)
    b += myshkin_town(880, 850, 1.8, flip=-1, arm=[(30, 60), (-30, 100)], tilt=-6)
    return b

def morning_street():
    b = sky_day(("#8fc2e4", "#f6efd2"))
    b += hill(470, "#7ea06a", 6, 20) + rect(0, 560, W, 340, "#d2bf92") + path("M0 640 C500 620 1100 660 1600 630 L1600 900 L0 900 Z", "#c4ae7e")
    b += house(330, 580, 1.25, wall_="#e8d49a", roof="#7a3a34", lit=False) + house(1160, 560, 1.1, wall_="#cbd8c0", roof="#4a6a5a")
    b += rect(0, 590, W, 12, "#6a4a30") + "".join(rect(x, 560, 8, 56, "#7a5a3c") for x in range(0, W, 60))
    b += tree(660, 620, 420, seed=2) + tree(900, 610, 480, seed=8) + tree(1500, 640, 400, seed=9) + tree(70, 650, 380, seed=11)
    b += tufts(3, 640, 880, 40, "#6a8a44")
    b += varya(840, 780, 1.6, flip=1, arm=[(14, 66), (30, 90)])
    b += gentleman(500, 720, .9, flip=1) + lady(1310, 760, 1.0, flip=-1)
    return b

def ivolgin_row():
    b = wall("#d6c4a0", "#c4b088", floor="#5a3a28", fy=640)
    b += window(1180, 130, 300, 300, sky=("#a9c8d8", "#e8e0c8"), rain=False, curtain="#6e4a3a")
    b += table(1000, 590, 340, 140, cloth="#e9e2d0") + samovar(1000, 580, .9)
    b += rug(700, 790, 560, "#5a2a30")
    b += ivolgin(690, 860, 2.0, flip=-1, arm=[(30, 20), (70, -20)], arm2=[(-10, 60), (-20, 100)])
    b += gentleman(300, 860, 1.8, flip=1, arm=[(18, 40), (60, 60)])
    b += ganya(470, 840, 1.7, flip=1, arm=[(20, 20), (50, 0)])
    b += nina(940, 850, 1.6, flip=-1)
    b += kolya(520, 780, 1.1, flip=1)
    b += ippolit(1370, 800, 1.6, flip=-1)
    return b

def porch_street():
    b = sky_day(("#b8c4cc", "#efe6d2"))
    b += hill(440, "#6e8a62", 12, 18)
    b += rect(0, 560, W, 340, "#bba982") + path("M0 700 C500 680 1100 720 1600 690 L1600 900 L0 900 Z", "#a89870")
    b += house(1150, 590, 1.2, wall_="#c9b890", roof="#5a4a3a") + rect(1020, 640, 260, 20, "#6a4a30") + rect(1040, 660, 220, 100, "#7a5a3c") + rect(1040, 660, 220, 6, "#8a6a4a")
    b += rect(0, 590, 900, 12, "#6a4a30") + "".join(rect(x, 560, 8, 56, "#7a5a3c") for x in range(0, 900, 55))
    b += tree(200, 620, 420, seed=4) + tree(760, 620, 380, seed=7) + tree(1500, 600, 440, seed=10)
    b += ivolgin(1190, 760, 1.2, flip=-1, sit=True, seat=None, arm=[(10, 70), (30, 60)], tilt=14)
    b += kolya(1000, 800, 1.25, flip=1, arm=[(30, 40), (60, 60)])
    b += nina(380, 830, .8, flip=1) + myshkin_town(560, 800, .9, flip=1)
    return b

ITEMS = [
 dict(name="s07_hall_couch", fn=hall_couch, part="3.IX", para=1, alt="Lizaveta Prokofyevna collapses on a sofa in the villa hall while her daughters and Prince Myshkin stand before her.",
      focus=[[0.5, 0.6], [0.78, 0.7], [0.2, 0.75]], fx=None, fig=dict(caption="Lizaveta Prokofyevna comes home", caption_ru="Лизавета Прокофьевна дома"), art_part=False),
 dict(name="s07_lebedev_morning", fn=lebedev_morning, part="3.IX", para=43, alt="Lebedev bows and fusses before the sleepy prince in the morning light, with Kolya standing by.",
      focus=[[0.5, 0.6], [0.62, 0.72], [0.3, 0.7]], fx=None, fig=None, art_part=False),
 dict(name="s07_three_letters", fn=letters, part="3.X", para=1, alt="By a single candle at night the prince sits over three letters spread on a table.",
      focus=[[0.5, 0.6], [0.6, 0.6], [0.25, 0.6]], fx="flicker", fig=dict(caption="The three letters", caption_ru="Три письма"), art_part=False),
 dict(name="s07_night_park_kneeling", fn=night_park, part="3.X", para=25, alt="At night in the park Nastasya Filippovna kneels before the prince while Rogozhin waits under a lamp.",
      focus=[[0.5, 0.6], [0.45, 0.65], [0.72, 0.7]], fx=None, fig=dict(caption="Night meeting in the park", caption_ru="Ночная встреча в парке"), art_part=False),
 dict(name="s07_part4_morning_street", fn=morning_street, part="4.I", para=1, alt="A bright summer morning on a Pavlovsk street: Varvara Ardalionovna hurries home past villas and trees.",
      focus=[[0.5, 0.6], [0.52, 0.85], [0.2, 0.55]], fx=None, fig=None, art_part=True),
 dict(name="s07_general_uproar", fn=ivolgin_row, part="4.II", para=7, alt="General Ivolgin rages in the family room while Ganya, Nina and Kolya look on and Ippolit smirks by the door.",
      focus=[[0.5, 0.6], [0.43, 0.6], [0.85, 0.6]], fx=None, fig=dict(caption="The general's uproar", caption_ru="Генеральская ссора"), art_part=False),
 dict(name="s07_general_porch", fn=porch_street, part="4.IV", para=73, alt="On a summer street the old general sinks onto a stranger's porch step while Kolya bends over him.",
      focus=[[0.5, 0.6], [0.72, 0.7], [0.3, 0.8]], fx=None, fig=dict(caption="The general on the porch", caption_ru="Генерал на крыльце"), art_part=False),
]
if __name__ == "__main__":
    meta = []
    os.makedirs("art", exist_ok=True)
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s07.json", "w"), ensure_ascii=False, indent=1)
