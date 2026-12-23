#!/usr/bin/env python3
"""The Precipice, segment 04: chapters 2.XVII - 3.V."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def old_house(x, y, s=1.0, lit=True, col="#8a7a5c", roof="#4a3a30"):
    b = rect(-230, -190, 460, 190, col)
    for k in range(-230, 230, 18): b += line(k, -190, k, 0, "#00000014", 2)
    b += path("M-262 -186 L-170 -290 L170 -290 L262 -186 Z", roof) + rect(-262, -192, 524, 12, "#2e2018")
    for i, dx in enumerate((-180, -60, 90)):
        on = lit and i == 1
        b += rect(dx - 8, -150, 76, 90, "#2a1a14") + rect(dx, -142, 60, 74, "#ffc873" if on else "#3a4256") + line(dx + 30, -142, dx + 30, -68, "#2a1a14", 4) + line(dx, -105, dx + 60, -105, "#2a1a14", 4)
        if on: b += glow(dx + 30, -105, 150, "#ffc873", .5)
    b += rect(176, -90, 40, 90, "#3a2418")
    return g(b, x, y, s)

def bench(x, y, s=1.0, w=240):
    b = rect(-w / 2, -60, w, 14, "#5a4030", 3) + rect(-w / 2, -120, w, 12, "#5a4030", 3) + rect(-w / 2, -100, w, 10, "#4a3226", 3)
    b += rect(-w / 2 + 14, -46, 12, 46, "#3a2418") + rect(w / 2 - 26, -46, 12, 46, "#3a2418") + rect(-w / 2 + 14, -130, 10, 70, "#3a2418") + rect(w / 2 - 24, -130, 10, 70, "#3a2418")
    return g(b, x, y, s)

def telega(x, y, s=1.0, flip=1):
    b = path("M-150 -70 L150 -70 L130 -20 L-130 -20 Z", "#6a4a2c") + rect(-150, -80, 300, 14, "#4a3220", 4)
    for cx in (-90, 90): b += circ(cx, -26, 44, "#3a2616") + circ(cx, -26, 30, "#8a6a40") + circ(cx, -26, 8, "#2a1a10") + line(cx, -66, cx, 14, "#3a2616", 4) + line(cx - 38, -26, cx + 38, -26, "#3a2616", 4)
    b += path("M-150 -78 C-120 -160 120 -160 150 -78 Z", "#a89868") + path("M-140 -80 C-110 -140 110 -140 140 -80", "none", "#7a6a48", 4)
    return g(b, x, y, s, flip)

def hut(x, y, s=1.0, lean=0, col="#7a6648"):
    b = rect(-120, -120, 240, 120, col)
    for k in range(-120, 120, 16): b += line(k, -120, k, 0, "#00000018", 2)
    b += path("M-146 -116 L0 -196 L146 -116 Z", "#b89a58") + rect(-30, -80, 52, 52, "#2a2a34") + rect(-20, -70, 32, 32, "#6a7288") + rect(60, -90, 36, 90, "#3a2a1e")
    return g(b, x, y, s, 1, f'transform-origin="0 0"') if not lean else f'<g transform="translate({x:.0f} {y:.0f}) rotate({lean}) scale({s:.3f})">{b}</g>'

def fence(x0, x1, y, col="#6a5238"):
    b = line(x0, y - 50, x1, y - 50, col, 6) + line(x0, y - 20, x1, y - 20, col, 6)
    for xx in range(int(x0), int(x1), 60): b += line(xx, y, xx, y - 70, col, 8)
    return b

def volga(y0, y1, c1="#7a9cb4", c2="#4c6e8e"):
    b = vgrad(0, y0, W, y1 - y0, c1, c2)
    for k in range(14): b += line(100 + k * 110, y0 + 24 + (k % 5) * 26, 160 + k * 110, y0 + 24 + (k % 5) * 26, "#ffffff", 3, op(.25))
    return b

def sailboat(x, y, s=1.0):
    return g(path("M-60 0 L60 0 L40 22 L-40 22 Z", "#3a2a22") + path("M0 -4 L0 -110 L46 -12 Z", "#f0e8d4") + path("M-4 -4 L-4 -90 L-40 -12 Z", "#d8ccb0") + line(0, -112, 0, 0, "#2a1a14", 3), x, y, s)

def mantel_bookcase(x, y, w=300, h=420):
    b = rect(x, y, w, h, "#3a2418", 4)
    for r_ in range(4):
        yy = y + 14 + r_ * (h - 28) / 4
        b += rect(x + 10, yy + (h - 28) / 4 - 10, w - 20, 8, "#2a1a10")
        xx = x + 16
        rr = R(r_ + 3)
        while xx < x + w - 34:
            bw = rr.uniform(14, 26); bh = rr.uniform(50, 84)
            b += rect(xx, yy + (h - 28) / 4 - 10 - bh, bw, bh, rr.choice(["#6a2a2c", "#2c4a3c", "#8a6a30", "#3a3c5a", "#5a3a28"]), 2)
            xx += bw + 3
    return b

# ------------------------------------------------------------ 1. 2.XVII: the lit window of the old house
def old_window():
    b = vgrad(0, 0, W, 560, "#3a3a6a", "#e0a070") + glow(300, 520, 520, "#ffb870", .5)
    b += hill(520, "#4a4a62", 2, 18) + hill(580, "#34423c", 3, 14)
    b += rect(0, 600, W, 300, "#3c5a34") + vgrad(0, 640, W, 260, "#3c5a34", "#1e3220")
    b += tufts(5, 640, 880, 60, "#27402a")
    b += path("M0 880 C300 760 560 700 760 690", "none", "#a89468", 70, op(.8))
    b += tree(110, 700, 520, seed=11) + tree(380, 640, 360, seed=12) + tree(1500, 720, 560, seed=13)
    b += old_house(1130, 690, 1.45, lit=True)
    b += raisky(560, 840, 1.9, -1, arm=[(10, 70), (26, 118)])
    b += raisky(0, 0, 0.01) if False else ""
    b += glow(1130, 560, 360, "#ffc873", .25)
    return b

# ------------------------------------------------------------ 2. 2.XVIII: Vikentyev bursts in
def vikentev_enters():
    b = wall("#d8c8a0", "#c8b88a", "#7a5a3a", 640)
    b += window(1100, 110, 300, 340, sky=("#9ec6e6", "#dce8f0"), rain=False, seed=7, curtain="#c87a7a")
    b += frame(260, 140, 170, 220, "#7a8a68") + frame(480, 160, 130, 170, "#6a7a8a")
    b += piano(260, 700, 1.15)
    b += rug(760, 800, 620, "#a8505a")
    b += table(1000, 560, 380, 190, "#f1ead8") + cup(920, 560) + cup(1020, 566) + plate(1100, 556, "#d8a050", .8)
    b += tatiana(1250, 800, 1.7, -1, sit=True, seat="#5a3a28")
    b += marfinka(700, 840, 1.85, 1, arm=[(40, 20), (84, -20)], arm2=[(10, 60), (26, 100)])
    b += vikentev(450, 850, 1.8, 1, arm=[(46, 10), (90, -60)], arm2=[(-20, 60), (-20, 110)])
    b += glow(900, 300, 700, "#fff0c0", .2)
    return b

# ------------------------------------------------------------ 3. 2.XIX: Opyonkin late at night
def opyonkin_night():
    b = wall("#3a2c3c", "#4a3848", "#2a1a14", 650)
    b += window(130, 130, 220, 300, sky=("#0e1428", "#1a2440"), rain=False, garden=False, curtain="#5a2430")
    b += frame(1260, 150, 170, 220, "#3a4a50")
    b += rug(800, 820, 640, "#4a2430")
    b += table(780, 540, 600, 220, "#e9e2d0")
    b += samovar(560, 540, 1.1) + lamp(1020, 540, 1.1)
    b += cup(760, 546) + cup(860, 550) + plate(660, 548, "#b8602c", .8)
    b += g(rect(-9, -64, 18, 64, "#2d4a30", 4) + rect(-4, -84, 8, 22, "#2d4a30"), 950, 556)
    b += openkin(1180, 830, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(-30, 50), (-80, 10)])
    b += tatiana(380, 840, 1.85, 1, arm=[(30, 40), (70, 0)])
    b += yakob(1450, 830, 1.5, -1)
    b += glow(900, 420, 560, "#ffc873", .25)
    return b

# ------------------------------------------------------------ 4. 2.XX: Mark in the suburb
def mark_yard():
    b = vgrad(0, 0, W, 520, "#a8cde4", "#f0e8d0") + hill(500, "#8aa478", 4, 20) + hill(560, "#6a8a58", 5, 16)
    b += rect(0, 600, W, 300, "#7a8c52") + vgrad(0, 640, W, 260, "#7a8c52", "#4a5a30") + tufts(8, 650, 880, 80, "#4a6a30")
    b += hut(250, 640, 1.5, -2) + hut(1330, 620, 1.2, 3, "#8a7452")
    b += fence(480, 1100, 720)
    b += path("M600 900 C720 800 800 740 800 700", "none", "#b0986a", 80, op(.7))
    b += tree(1000, 640, 300, seed=21, leaf=("#6a8a3a", "#7a9a44", "#587a30"))
    b += telega(820, 800, 1.6, 1)
    b += mark(850, 800, 1.5, 1, sit=True, seat="#6a4a2c", arm=[(30, 40), (80, 20)]) if False else ""
    b += mark(1060, 860, 1.9, -1, arm=[(40, 50), (70, 10)])
    b += raisky(420, 870, 1.9, 1, arm=[(30, 60), (56, 100)])
    b += glow(800, 300, 600, "#fff4c0", .2)
    return b

# ------------------------------------------------------------ 5. 2.XXI: Vera asks for freedom
def vera_freedom():
    b = vgrad(0, 0, W, 520, "#d89a6a", "#f6dca0") + glow(1100, 420, 520, "#ffe0a0", .5)
    b += hill(480, "#7a7a62", 2, 16) + rect(0, 560, W, 340, "#52703a") + vgrad(0, 600, W, 300, "#52703a", "#26401e")
    b += path("M800 640 L520 900 L1080 900 Z", "#c0a874", None, 0, op(.85)) + path("M800 640 L690 900 L910 900 Z", "#d0b884", None, 0, op(.5))
    for k, (xx, hh) in enumerate(((120, 700), (330, 600), (1260, 600), (1480, 700), (560, 480), (1040, 480))):
        b += tree(xx, 660 + (hh - 480) * .2 + (0 if hh < 650 else 120), hh, seed=30 + k, leaf=("#4a6a2c", "#5c7a34", "#3c5a24"))
    b += vera(1000, 850, 2.1, -1, arm=[(10, 70), (-10, 124)])
    b += raisky(600, 850, 2.1, 1, arm=[(40, 20), (84, -40)])
    b += glow(800, 520, 800, "#ffc873", .15)
    return b

# ------------------------------------------------------------ 6. 3.I: opener of Part Three: the Volga from the cliff
def part3_opener():
    b = vgrad(0, 0, W, 420, "#6aa0d0", "#f4ecd8") + ell(1180, 140, 120, 36, "#fff", op(.7)) + ell(1260, 120, 190, 32, "#fff", op(.6)) + ell(380, 200, 150, 28, "#fff", op(.6))
    b += hill(400, "#8aa4a0", 6, 14) + volga(410, 640)
    b += hill(660, "#5a7a4a", 7, 20)
    b += rect(0, 640, W, 260, "#5c7a40") + vgrad(0, 700, W, 200, "#5c7a40", "#2e4a26") + tufts(3, 700, 880, 70, "#3a5a2a")
    b += sailboat(520, 520, .9) + sailboat(1100, 470, .6)
    b += path("M1500 900 C1400 780 1200 760 900 760", "none", "#a89468", 60, op(.7))
    b += tree(1400, 760, 640, seed=41) + tree(1530, 800, 520, seed=42)
    b += tree(60, 800, 480, seed=43)
    b += raisky(820, 790, 1.3, -1)
    b += glow(800, 360, 800, "#fff4d0", .18)
    return b

# ------------------------------------------------------------ 7. 3.II: Sunday in the great parlour
def sunday_parlour():
    b = wall("#d8c8a8", "#c4b090", "#7a5a38", 660)
    b += window(110, 110, 280, 360, sky=("#a8d0ee", "#e8f0f0"), rain=False, seed=9, curtain="#8a3a4a")
    b += window(1210, 110, 280, 360, sky=("#a8d0ee", "#e8f0f0"), rain=False, seed=10, curtain="#8a3a4a")
    b += frame(560, 120, 190, 250, "#5a6a7a") + frame(840, 130, 170, 230, "#6a5a4a")
    b += rug(800, 820, 740, "#7a2a34")
    b += table(800, 560, 420, 180, "#f4eedc") + plate(740, 562, "#d8a050", .9) + cup(860, 566) + cup(920, 570) + samovar(660, 560, .8)
    b += nil(480, 850, 1.9, 1, sit=True, seat="#5a3a28", arm=[(40, 40), (70, 0)])
    b += tatiana(1000, 850, 1.85, -1, sit=True, seat="#5a3a28")
    b += raisky(1230, 860, 1.8, -1)
    b += polina(1420, 860, 1.7, -1, arm=[(-20, 50), (-60, 10)])
    b += lady(300, 830, 1.55, 1, sit=True, seat="#5a3a28")
    b += glow(800, 300, 800, "#fff0c0", .22)
    return b

# ------------------------------------------------------------ 8. 3.III: friendship on the garden bench
def garden_bench():
    b = vgrad(0, 0, W, 460, "#2a3a6a", "#e8a070") + glow(1200, 400, 480, "#ffc080", .5)
    b += hill(430, "#3a4a5a", 5, 14) + volga(440, 560, "#c88a78", "#6a5a78") + rect(0, 560, W, 340, "#46603a") + vgrad(0, 600, W, 300, "#46603a", "#1c3020") + tufts(7, 620, 880, 70, "#2a4a2a")
    b += tree(180, 780, 700, seed=51) + tree(1480, 800, 640, seed=52) + tree(1280, 700, 400, seed=53, leaf=("#4a6a3a", "#5a7a44", "#3c5a2e"))
    b += bench(780, 820, 2.0, 280)
    b += vera(720, 810, 1.9, 1, sit=True, seat="#5a4030")
    b += raisky(880, 810, 1.9, -1, sit=True, seat="#5a4030", arm=[(30, 30), (60, 20)])
    b += glow(800, 560, 700, "#ffc873", .15)
    return b

# ------------------------------------------------------------ 9. 3.V: the grandmother reads Polina's letter
def letter_study():
    b = wall("#4a3a30", "#54443a", "#2e1c12", 660)
    b += mantel_bookcase(80, 120, 340, 460)
    b += window(1180, 130, 250, 320, sky=("#1c2646", "#34406a"), rain=False, garden=False, curtain="#5a3030")
    b += rug(760, 830, 640, "#5a2a2c")
    b += table(760, 560, 560, 200, "#6a3a24")
    b += g(rect(-70, -26, 140, 28, "#3a2a1e", 3) + rect(-60, -40, 120, 18, "#8a2a2a", 3) + rect(-64, -54, 128, 16, "#2c4a3c", 3), 600, 560)
    for k in range(3): b += circ(960 + k * 22, 548 + k * 3, 9, "#c79a4a") + line(960 + k * 22, 548, 960 + k * 22, 560, "#c79a4a", 3)
    b += path("M880 548 L940 540 L952 560 L890 566 Z", "#f4efe2")
    b += lamp(780, 560, 1.3)
    b += tatiana(1010, 860, 1.9, -1, sit=True, seat="#4a2e1c", arm=[(-30, 50), (-70, 10)])
    b += raisky(400, 860, 1.95, 1, arm=[(30, 60), (46, 110)])
    b += glow(780, 440, 600, "#ffc873", .25)
    return b

ITEMS = [
  dict(name="s04_old_house_window", fn=old_window, part="2.XVII", para=15, alt="At dusk Raisky stands in the garden path, glancing back at the old house where a single upstairs window glows.",
       fig={"caption": "The lit window of the old house", "caption_ru": "Освещённое окно старого дома"}, art_part=False),
  dict(name="s04_vikentev_enters", fn=vikentev_enters, part="2.XVIII", para=1, alt="Cheerful young Vikentyev bursts into the sunny sitting room, where Marfenka and her grandmother are sitting.",
       fig={"caption": "Vikentyev bursts in", "caption_ru": "Викентьев влетает в комнату"}, art_part=False),
  dict(name="s04_opyonkin_night", fn=opyonkin_night, part="2.XIX", para=50, alt="Late at night in the dining room a shabby drunken old landowner sprawls at the table while the grandmother stands wearily by.",
       fig={"caption": "Opyonkin stays too late", "caption_ru": "Опенкин засиделся"}, art_part=False),
  dict(name="s04_mark_yard", fn=mark_yard, part="2.XX", para=85, alt="In a shabby suburban yard Raisky meets Mark, who lives in a cart-shed beside a leaning hut.",
       fig={"caption": "Raisky visits Mark", "caption_ru": "Райский у Марка"}, art_part=False),
  dict(name="s04_vera_freedom", fn=vera_freedom, part="2.XXI", para=85, alt="At sunset in a lime alley Vera and Raisky face each other as she tells him she wants freedom.",
       fig={"caption": "Vera asks for freedom", "caption_ru": "Вера просит свободы"}, art_part=False),
  dict(name="s04_part3_volga", fn=part3_opener, part="3.I", para=1, alt="Raisky stands alone on the green slope above the broad Volga, with sails on the water.",
       fig=None, art_part=True),
  dict(name="s04_sunday_parlour", fn=sunday_parlour, part="3.II", para=17, alt="On Sunday the grand parlour is full of guests: old Tychkov, the grandmother, Raisky and the faded coquette Polina.",
       fig={"caption": "Sunday guests in the parlour", "caption_ru": "Воскресные гости в гостиной"}, art_part=False),
  dict(name="s04_garden_bench", fn=garden_bench, part="3.III", para=57, alt="At sunset Vera and Raisky sit side by side on a garden bench above the Volga, talking of friendship.",
       fig={"caption": "Friendship on the garden bench", "caption_ru": "Дружба на садовой скамье"}, art_part=False),
  dict(name="s04_letter_study", fn=letter_study, part="3.V", para=41, alt="In her study by lamplight the grandmother holds a letter while Raisky stands waiting beside her desk with keys.",
       fig={"caption": "The grandmother reads the letter", "caption_ru": "Бабушка читает письмо"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s04.json", "w"), ensure_ascii=False, indent=1)
