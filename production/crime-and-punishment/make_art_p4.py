import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ---------- local helpers
def sofa(x, y, w=380, col="#5a4030", s=1.0):
    b = rect(-w/2, -120, w, 90, col, 14) + rect(-w/2 - 14, -170, 34, 140, col, 12) + rect(w/2 - 20, -170, 34, 140, col, 12) + rect(-w/2, -190, w, 70, "#4a3226", 16)
    b += "".join(circ(-w/2 + 40 + i * 44, -118, 3, GOLD) for i in range(int(w / 44) - 1)) + rect(-w/2 + 10, -30, 16, 30, "#2a1a14") + rect(w/2 - 26, -30, 16, 30, "#2a1a14")
    return g(b, x, y, s)

def chair(x, y, col="#3a2418", flip=1):
    return g(rect(-30, -90, 70, 12, col, 4) + rect(-28, -80, 8, 80, col) + rect(28, -80, 8, 80, col) + rect(-32, -200, 10, 112, col, 4) + rect(-32, -200, 6, 10, col), x, y, 1, flip)

def door(x, y, w=150, h=360, col="#5a3a26", knob=True):
    b = rect(x - w/2 - 12, y - h - 12, w + 24, h + 12, "#2a1a14") + rect(x - w/2, y - h, w, h, col)
    b += rect(x - w/2 + 14, y - h + 18, w - 28, h * .38, "#00000022") + rect(x - w/2 + 14, y - h * .5, w - 28, h * .44, "#00000022")
    if knob: b += circ(x + w/2 - 20, y - h * .5, 7, GOLD)
    return b

def sky_gradient(*cols): return vgrad(0, 0, W, H, *cols)

def stucco_house(x, y, w, h, col, win_cols, lit=(), seed=1, roof="#4a4040"):
    r = R(seed)
    b = rect(x, y - h, w, h, col) + rect(x - 8, y - h - 14, w + 16, 16, roof) + rect(x, y - h + 6, w, 8, "#00000022")
    rows = max(2, int(h / 120)); cols_n = max(2, int(w / 100))
    for i in range(rows):
        for j in range(cols_n):
            wx, wy = x + 24 + j * (w - 48) / cols_n + 4, y - h + 44 + i * (h - 130) / max(rows - 1, 1) if rows > 1 else y - h + 60
            c = "#ffc873" if (i, j) in lit else win_cols
            b += rect(wx, wy, 40, 62, c, 2) + line(wx + 20, wy, wx + 20, wy + 62, col, 3) + line(wx, wy + 24, wx + 40, wy + 24, col, 3) + rect(wx - 4, wy - 7, 48, 7, "#00000030")
            if (i, j) in lit: b += glow(wx + 20, wy + 30, 90, "#ffc873", .45)
    b += rect(x, y - 6, w, 6, "#00000030")
    return b

# ---------- 1. the garret: Svidrigailov's visit
def pic_svid_visit():
    b = wall("#b99a45", "#a88a38", "#2e1c14", 660, 4)
    b += window(1060, 150, 220, 250, ("#c8c4b4", "#e4dcc4"), rain=False, curtain=None, garden=False)
    b += rect(1060, 340, 220, 60, "#8a7c68", 0, op(.5))   # roofs beyond
    b += path("M0 120 L330 70 L420 640 L0 660 Z", "#00000016")   # slanted ceiling shade
    b += sofa(350, 650, 440, "#5c4028")
    b += rodion(370, 630, 1.55, 1, sit=True, arm=[(30, 60), (60, 80)], arm2=[(10, 70), (40, 100)], tilt=-4)
    b += table(790, 540, 220, 150, "#6a4a34") + candle(790, 530, 1.1) + cup(740, 530, 1.1)
    b += chair(1000, 690)
    b += svidrigailov(1000, 690, 1.65, -1, sit=True, arm=[(-4, 70), (-40, 40)], arm2=[(-8, 70), (-20, 90)], tilt=2)
    b += path("M1020 360 q40 -26 80 0 l-8 14 q-32 -14 -64 0 Z", "#8a8a84")  # his hat on the wall peg area
    b += glow(1170, 280, 380, "#f5e8c0", .30)
    return b

# ---------- 2. Luzhin arrives
def pic_luzhin_arrives():
    b = wall("#8a9a86", "#7a8a76", "#3a2a22", 650, 6)
    b += window(220, 150, 240, 280, ("#9aa4ac", "#c8ccd0"), rain=False, curtain="#7a3a3a", garden=False)
    b += table(640, 520, 340, 190, "#e0d8c4") + samovar(640, 528, .9) + cup(520, 520) + cup(760, 520)
    b += lamp(850, 524, .8)
    b += sofa(420, 680, 360, "#5a3a3a")
    b += pulcheria(560, 700, 1.55, 1, sit=True, seat="#3a2418", arm=[(30, 70), (50, 70)])
    b += dounia(300, 700, 1.7, 1, arm=[(10, 70), (30, 80)], arm2=[(0, 70), (10, 100)])
    b += rodion(740, 700, 1.6, 1, sit=True, seat="#3a2418", tilt=-6)
    b += door(1300, 650, 170, 400)
    b += luzhin(1180, 710, 1.7, -1, arm=[(-14, 70), (-34, 60)], arm2=[(-4, 70), (6, 100)], tilt=2)
    return b

# ---------- 3. the family and Razumihin, evening
def pic_family_razumihin():
    b = wall("#b0885a", "#a07848", "#3a261e", 650, 8)
    b += window(1220, 160, 220, 270, ("#2a2a50", "#6a5a78"), rain=False, curtain="#6e2a34", garden=False)
    b += table(660, 520, 400, 200, "#eae0cc") + lamp(660, 524, 1.0) + samovar(520, 530, .8) + cup(820, 522) + cup(580, 526)
    b += pulcheria(380, 700, 1.6, 1, sit=True, seat="#3a2418", arm=[(30, 70), (50, 60)])
    b += dounia(900, 710, 1.75, -1, arm=[(-10, 70), (-30, 60)], arm2=[(0, 70), (-4, 100)], tilt=3)
    b += razumihin(1090, 720, 1.85, -1, arm=[(-30, 40), (-70, 20)], arm2=[(-6, 70), (4, 100)])
    b += rodion(1480, 700, 1.5, -1, tilt=8)
    b += glow(660, 380, 520, "#ffc873", .25)
    return b

# ---------- 4. the canal house, night
def pic_canal_house():
    b = sky_gradient("#141a2e", "#34405a", "#6a6a78")
    b += "".join(circ((i * 197) % W, (i * 83) % 300, 2, "#e8e8f0", op(.6)) for i in range(18))
    b += stucco_house(-40, 640, 380, 440, "#7a8070", "#25283a", [(0, 1)], 2)
    b += stucco_house(1180, 640, 480, 500, "#8a7a64", "#25283a", [(1, 0), (2, 2)], 3)
    b += stucco_house(420, 640, 640, 380, "#3f5a46", "#1a2030", [(1, 2)], 4, "#2a2a34")  # the old green house
    b += rect(570, 540, 70, 100, "#2a1a14") + glow(605, 590, 170, "#ffc873", .35)
    b += rect(0, 640, W, 40, "#4a4a52") + rect(0, 640, W, 8, "#6a6a72")      # embankment kerb
    b += vgrad(0, 680, W, 220, "#1c2438", "#0e1220")
    for i in range(14): b += line(60 + i * 118, 700 + (i % 4) * 40, 150 + i * 118, 700 + (i % 4) * 40, "#6a789a", 3, op(.35))
    b += rect(1030, 600, 14, 90, "#2a2a30") + glow(1037, 590, 160, "#ffc873", .45) + circ(1037, 588, 10, "#ffe6a0")  # lamp-post
    b += rodion(560, 678, .62, 1, arm=[(10, 70), (20, 100)])
    b += rect(0, 770, W, 14, "#2a1a14") + "".join(rect(60 + i * 160, 700, 14, 84, "#2a1a14") for i in range(10)) + rect(0, 700, W, 10, "#2a1a14")   # wooden railing in the foreground
    return b

# ---------- 5. Sonia's room
def pic_sonias_room():
    b = wall("#8a9a58", "#7a8a48", "#3a2a1e", 640, 9)
    b += path("M0 0 L1600 0 L1600 70 L0 150 Z", "#00000030")   # low ceiling
    b += window(160, 210, 190, 220, ("#1a2038", "#3a4060"), rain=False, curtain=None, garden=False)
    b += rect(0, 520, 190, 120, "#7a5a3a", 0) 
    b += rect(380, 440, 220, 160, "#4a3220", 6) + rect(380, 440, 220, 14, "#6a4a30", 4) + rect(386, 600, 10, 40, "#2a1a14") + rect(584, 600, 10, 40, "#2a1a14")  # chest of drawers
    b += rect(400, 470, 80, 56, "#6a5a40", 2) + rect(400, 400, 18, 40, "#3a2a1e", 0)  # a book on it
    b += door(1380, 650, 170, 400, "#6a4a30")   # the closed door to the Kapernaumovs
    b += rect(930, 560, 240, 100, "#e8e0cc", 0)  # bed-bundle blanket? simple
    b += rect(930, 520, 240, 40, "#c8c0a8", 10)
    b += table(740, 560, 200, 130, "#6a4a30") + candle(740, 552, 1.2) + glow(740, 480, 480, "#ffc873", .28)
    b += chair(1000, 740)
    b += rodion(1000, 740, 1.6, -1, sit=True, arm=[(-20, 70), (-50, 80)], arm2=[(-4, 70), (-30, 60)], tilt=-8)
    b += sonia(540, 730, 1.55, 1, tilt=6, arm=[(-4, 70), (6, 100)], arm2=[(-4, 70), (6, 100)])
    return b

# ---------- 6. the reading of Lazarus: candle and book
def pic_lazarus_reading():
    b = rect(0, 0, W, H, "#1a1214") + glow(800, 520, 900, "#ffb85a", .30)
    b += wall("#4a3a2a", "#42321f", "#241410", 620, 10) + rect(0, 0, W, 620, "#000", 0, op(.35))
    b += rect(1100, 120, 160, 230, "#2a1a14", 4) + rect(1112, 132, 136, 206, "#6a5028", 2) + rect(1176, 160, 8, 150, "#d8b050") + rect(1140, 210, 80, 8, "#d8b050")  # a dim icon/cross
    b += glow(1180, 235, 150, "#ffc873", .2)
    b += table(800, 540, 640, 220, "#6a4a30")
    b += rect(650, 505, 300, 30, "#e8e0c8", 3) + path("M650 505 L800 480 L950 505 L800 520 Z", "#f6efd8") + line(800, 480, 800, 520, "#8a7a5a", 3)   # open book
    b += "".join(line(670 + k % 2 * 20, 504 + k * 0 , 790, 497 + k * 0, "#8a7a5a", 1) for k in range(0))
    b += candle(800, 490, 2.0)
    b += chair(580, 770, "#2e1a12")
    b += sonia(580, 770, 1.7, 1, sit=True, arm=[(30, 60), (70, 40)], arm2=[(10, 60), (40, 40)], tilt=-10)
    b += chair(1020, 770, "#2e1a12", -1)
    b += rodion(1020, 770, 1.7, -1, sit=True, arm=[(-30, 60), (-60, 20)], arm2=[(-20, 60), (-50, 20)], tilt=-4)
    b += glow(800, 400, 260, "#ffd27a", .25)
    return b

# ---------- 7. Porfiry's study
def pic_porfiry_study():
    b = wall("#c8b88a", "#b8a878", "#4a3428", 660, 11)
    b += window(1180, 150, 260, 290, ("#bcc6d0", "#e4e8ea"), rain=False, curtain=None, garden=False)
    b += rect(80, 180, 300, 470, "#5a3a26", 6) + rect(94, 194, 272, 210, "#3a2418") + "".join(rect(104 + (i % 5) * 52, 210 + (i // 5) * 90, 40, 70, ["#7a3a3a", "#3a5a6a", "#8a7a4a"][i % 3], 2) for i in range(10))  # bureau/cabinet
    b += sofa(1050, 700, 360, "#5a3a2a")
    b += rect(560, 450, 380, 40, "#3a2418", 4) + rect(580, 490, 340, 170, "#5a3a26", 2) + rect(600, 410, 100, 40, "#e8e0c8") + rect(760, 420, 60, 30, "#6a3a3a") + line(880, 445, 910, 400, "#2a1a14", 3)  # large writing desk
    b += porfiry(1250, 640, 0, 1) if False else ""
    b += rodion(1030, 700, 1.55, -1, sit=True, arm=[(-20, 70), (-50, 60)], arm2=[(-6, 70), (-20, 100)], tilt=-6)
    b += porfiry(620, 700, 1.65, 1, arm=[(30, 40), (70, 20)], arm2=[(10, 70), (30, 80)], tilt=-3)
    return b

# ---------- 8. Nikolay's confession
def pic_nikolay():
    b = wall("#c0b080", "#b0a070", "#4a3428", 660, 12)
    b += window(1230, 150, 240, 280, ("#aab4be", "#d8dcde"), rain=False, curtain=None, garden=False)
    b += rect(520, 470, 420, 40, "#3a2418", 4) + rect(540, 510, 380, 170, "#5a3a26", 2) + rect(600, 430, 110, 40, "#e8e0c8")
    b += door(190, 660, 170, 420, "#6a4a30")
    b += sofa(1130, 700, 340, "#5a3a2a") + rodion(1130, 700, 1.5, -1, sit=True, arm=[(-20, 70), (-50, 60)], arm2=[(-6, 70), (-20, 100)], tilt=-10)
    b += man(400, 720, 1.7, 1, coat="#8a3a34", trousers="#2a2a30", hair="#6a4a30", style="short", wide=.85, tilt=14, arm=[(4, 70), (6, 100)], arm2=[(4, 70), (6, 100)])
    b += porfiry(770, 720, 1.65, -1, arm=[(-30, 50), (-60, 30)], arm2=[(-6, 70), (0, 100)])
    b += officer(220, 700, 1.6, 1)
    return b

ITEMS = [
 dict(name="p4_svidrigailov_visit", fn=pic_svid_visit, part="4.I", para=1, alt="In the yellow garret Raskolnikov sits on the sofa and the well-dressed Svidrigailov sits opposite by a small table with a candle.",
      fig={"caption": "Svidrigailov in the garret", "caption_ru": "Свидригайлов в каморке"}, art_part=True),
 dict(name="p4_luzhin_arrives", fn=pic_luzhin_arrives, part="4.II", para=21, alt="Luzhin, hat in hand, stands in the doorway of the family's rooms, facing Pulcheria, Dounia and Raskolnikov at the samovar.",
      fig={"caption": "Luzhin at the door", "caption_ru": "Лужин у двери"}, art_part=False),
 dict(name="p4_family_razumihin", fn=pic_family_razumihin, part="4.III", para=7, alt="By lamplight the mother, Dounia and Razumihin talk warmly over tea while Raskolnikov stands apart near the window.",
      fig={"caption": "Evening with the family", "caption_ru": "Вечер с семьёй"}, art_part=False),
 dict(name="p4_sonia_canal_house", fn=pic_canal_house, part="4.IV", para=1, alt="At night a lone man in a worn coat walks along the canal embankment towards the old green house with one lit window.",
      fig={"caption": "The house on the canal", "caption_ru": "Дом на канале"}, art_part=False),
 dict(name="p4_sonias_room", fn=pic_sonias_room, part="4.IV", para=8, alt="In Sonia's low, large room a candle burns on the table; Sonia stands in her shawl, Raskolnikov sits, and a closed door leads next door.",
      fig={"caption": "Sonia's room", "caption_ru": "Комната Сони"}, art_part=False),
 dict(name="p4_lazarus_reading", fn=pic_lazarus_reading, part="4.IV", para=146, alt="By a single candle Sonia reads the Gospel aloud from an open book while Raskolnikov listens with his elbows on the table.",
      fig={"caption": "The raising of Lazarus", "caption_ru": "О воскрешении Лазаря"}, art_part=False),
 dict(name="p4_porfiry_study", fn=pic_porfiry_study, part="4.V", para=2, alt="In Porfiry's study, a large desk and cabinet behind him, the magistrate stands facing Raskolnikov, who sits tensely on the sofa.",
      fig={"caption": "Porfiry's study", "caption_ru": "Кабинет Порфирия"}, art_part=False),
 dict(name="p4_nikolay_confesses", fn=pic_nikolay, part="4.VI", para=15, alt="A young workman in a red shirt stands with bowed head before Porfiry, while Raskolnikov watches from the sofa and an officer waits at the door.",
      fig={"caption": "Nikolay confesses", "caption_ru": "Николай признаётся"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_p4.json", "w"), ensure_ascii=False, indent=1)
