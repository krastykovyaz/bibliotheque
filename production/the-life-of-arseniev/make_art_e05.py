import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def stars(seed, n, y1=400, col="#f4efe2"):
    r = R(seed); return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.6), col, op(f"{r.uniform(.4,1):.2f}")) for _ in range(n))

def arch_window(x, y, w, h, sky=("#2a3a6a", "#6a5a8a")):
    return rect(x - 8, y - 8, w + 16, h + 8, "#2a2024") + path(f"M{x-8} {y} Q{x+w/2} {y-w*.7:.0f} {x+w+8} {y} Z", "#2a2024") + vgrad(x, y, w, h, *sky) + path(f"M{x} {y} Q{x+w/2} {y-w*.62:.0f} {x+w} {y} Z", sky[0]) + line(x + w / 2, y - w * .5, x + w / 2, y + h, "#2a2024", 6)

def icon(x, y, w, h, col="#b58a42"):
    return rect(x, y, w, h, "#3a2418", 4) + rect(x + 8, y + 8, w - 16, h - 16, col) + ell(x + w / 2, y + h * .34, w * .17, w * .2, "#7a4a2c") + path(f"M{x+14} {y+h-10} Q{x+w/2} {y+h*.5:.0f} {x+w-14} {y+h-10} Z", "#6a2a2a")

def lampada(x, y, s=1.0):
    return glow(x, y + 20 * s, 130 * s, "#ff9a4a", .6) + line(x, 0, x, y - 10, "#2a1a10", 3) + ell(x, y, 12 * s, 14 * s, "#c0392b") + circ(x, y - 2, 4, "#ffd27a")

def cobble(y0):
    return ""

# 1 church at vespers
def church():
    b = rect(0, 0, W, 640, "#2c2438") + vgrad(0, 0, W, 300, "#1a1626", "#2c2438")
    for x in (190, 520, 1080, 1410):
        b += arch_window(x, 200, 90, 220, ("#2c3a74", "#7a5a96"))
    b += rect(0, 640, W, 260, "#3a2a22") + vgrad(0, 640, W, 260, "#4a3326", "#1e1412")
    # iconostasis
    b += rect(520, 90, 560, 560, "#4a2e1c") + rect(530, 100, 540, 540, "#6a4220")
    for i in range(5):
        b += icon(548 + i * 104, 320, 90, 150) + icon(548 + i * 104, 130, 90, 150, "#9a7a3a") if i != 2 else ""
    b += rect(752, 300, 96, 330, "#7a1f2c") + rect(758, 306, 40, 318, "#8e2a38") + rect(802, 306, 40, 318, "#8e2a38") + circ(800, 250, 36, GOLD, op(.7))
    b += glow(800, 460, 300, "#ff9a4a", .35)
    for x, y in ((470, 560), (1130, 560), (700, 600), (900, 600)):
        b += candle(x, y, .8)
    for x in (300, 640, 960, 1300):
        b += lampada(x, 150 + (x % 3) * 20)
    # pillars
    for x in (60, 1540):
        b += rect(x - 50, 0, 100, 700, "#3a3040")
    # old women
    b += baba(250, 790, 1.5, sit=False, dress="#2a2a30", arm=[(-4, 46), (16, 60)]) + baba(1330, 800, 1.6, flip=-1, dress="#3a2e34") + baba(1420, 770, 1.3, flip=-1, dress="#2a2a30")
    b += alexei_boy(620, 840, 1.9)
    b += priest(1000, 640, 1.2, flip=-1, coat="#3a2a2a")
    b += glow(800, 500, 700, "#ff9a4a", .12)
    return b

# 2 thaw
def thaw():
    b = vgrad(0, 0, W, 460, "#8a8f94", "#b4b3ac") + hill(430, "#9a9a98", 4, 12)
    for x, w, h, c in ((100, 280, 200, "#6a5a4e"), (470, 320, 250, "#7a6a58"), (880, 260, 190, "#5e5448"), (1180, 330, 230, "#6e5e50")):
        b += rect(x, 560 - h, w, h, c) + path(f"M{x-20} {560-h} L{x+w/2} {560-h-70} L{x+w+20} {560-h} Z", "#4a423c") + "".join(rect(x + 30 + i * 90, 560 - h + 50, 40, 50, "#2a2a34") for i in range(max(2, int(w // 90))))
    b += rect(0, 540, W, 360, "#5a4a3a") + vgrad(0, 540, W, 360, "#6a5a48", "#2e2418")
    r = R(6)
    for _ in range(14): b += ell(r.uniform(0, W), r.uniform(600, 880), r.uniform(60, 190), r.uniform(8, 22), "#8a96a0", op(.55))
    for _ in range(10): b += ell(r.uniform(0, W), r.uniform(580, 860), r.uniform(50, 130), r.uniform(10, 24), "#d8d8d4", op(.7))
    b += tree(1450, 590, 330, leaf=("#4a4a40", "#5a5a4c", "#3c3c34")) + rain(8, 60, .25, "#d0d8e0")
    b += alexei_boy(620, 800, 1.5, flip=-1, arm=[(10, 40), (14, 70)]) + peasant(1000, 760, 1.2, coat="#4a4238") + horse(1230, 770, .8, flip=-1, col="#5a4030")
    return b

# 3 frost night
def frost():
    b = vgrad(0, 0, W, 520, "#05060e", "#12183a") + stars(2, 160, 460)
    for dx, dy in ((0, 0), (90, -30), (180, 10), (30, 60), (130, 75), (60, 110)):
        b += circ(1000 + dx, 110 + dy, 5, "#fff", op(.95)) + glow(1000 + dx, 110 + dy, 24, "#cfe0ff", .6)
    b += rect(560, 60, 0, 0, "none")
    b += hill(500, "#1a2038", 2, 10) + rect(0, 520, W, 380, "#c9d4e4") + vgrad(0, 520, W, 380, "#aebbd4", "#6a7a9e")
    r = R(9)
    for i in range(7):
        x = 90 + i * 230 + r.uniform(-30, 30); w = r.uniform(150, 210); h = r.uniform(110, 160); y = 570 + r.uniform(0, 40)
        b += rect(x, y - h, w, h, "#2a2a42") + path(f"M{x-10} {y-h} Q{x+w/2} {y-h-60} {x+w+10} {y-h} Z", "#e6edf6") + rect(x + w * .3, y - h * .6, 34, 34, "#ffb050") + glow(x + w * .3 + 17, y - h * .6 + 17, 60, "#ffb050", .5)
        b += rect(x + w * .7, y - h - 30, 22, 40, "#3a3048")
        for k in range(5): b += ell(x + w * .7 + 11 + k * 3 + r.uniform(-8, 8), y - h - 60 - k * 38, 18 + k * 5, 24 + k * 4, "#c8483a", op(f"{.5-k*.07:.2f}"))
        b += ell(x + w / 2, y + 6, w * .6, 14, "#eef3fa")
    b += rect(0, 770, W, 130, "#8a9aba") + path("M0 800 Q800 760 1600 800 L1600 900 L0 900 Z", "#7a8aaa")
    b += peasant(380, 860, 0.95, flip=1, coat="#3a3030") + nurse(1250, 870, 0.9, flip=-1, dress="#2a2230")
    return b

# 4 pink street with gymnasium girls
def pink_street():
    b = vgrad(0, 0, W, 500, "#f1b6a0", "#f8dcc0") + circ(240, 340, 70, "#ffe9a8", op(.8)) + glow(240, 340, 380, "#ffd6a0", .5)
    b += rect(0, 470, W, 430, "#f0c8b8") + vgrad(0, 470, W, 430, "#f6d4c6", "#d8a8a8")
    for x, w, h, c in ((780, 380, 260, "#e8c0a8"), (1200, 420, 300, "#e0b6a0")):
        b += rect(x, 520 - h + 40, w, h, c) + rect(x - 14, 520 - h + 26, w + 28, 46, "#f4e6e4") + "".join(rect(x + 30 + i * 90, 520 - h + 120, 46, 70, "#ffd890") for i in range(int(w // 90)))
    b += rect(0, 470, 700, 200, "#e6b8a8") + rect(0, 470, 700, 40, "#f4e6e4")
    for i in range(5):
        x = 20 + i * 130
        b += rect(x, 520, 80, 90, "#ffd890") + line(x + 40, 520, x + 40, 610, "#d8a8a0", 3)
    # firs in snowdrifts
    for x in (640, 760, 880, 1000):
        b += path(f"M{x} 700 L{x-60} 700 L{x-30} 640 L{x-50} 640 L{x} 540 L{x+50} 640 L{x+30} 640 L{x+60} 700 Z", "#27472f") + ell(x, 706, 70, 14, "#fff5f0")
    b += ell(800, 790, 1000, 70, "#fff0ea", op(.6))
    # girls from the left, boys from behind
    for x, dr, fl in ((320, "#5a3a4a", -1), (440, "#3a4a6a", -1), (560, "#6a3a3a", -1)):
        b += child(x, 830, 1.5, fl, dr, "#6a4a30")
    b += alexei_boy(1150, 860, 1.9, flip=-1, arm=[(10, 40), (18, 72)]) + alexei_boy(1300, 860, 1.9, flip=-1)
    b += tufts(3, 760, 880, 24, "#fff5f0")
    return b

# 5 Greek lesson
def greek():
    b = rect(0, 0, W, 660, "#7a8a6a") + rect(0, 560, W, 100, "#5a6a4a") + rect(0, 0, W, 40, "#4a5a3c")
    b += rect(0, 660, W, 240, "#6a4a30") + vgrad(0, 660, W, 240, "#7a5a3a", "#2e1c10")
    b += rect(300, 100, 760, 360, "#1e2a24") + rect(290, 90, 780, 380, "#5a3a24", 0, 'fill-opacity=".0"') + rect(300, 455, 760, 18, "#6a4a2c")
    for i, l in enumerate((560, 420, 640, 360)):
        b += line(360, 170 + i * 56, 360 + l, 168 + i * 56 + (i % 2) * 6, "#d8e0d4", 5, op(.7))
    b += window(1180, 130, 300, 340, ("#c8d4de", "#e6ecee"), rain=False, curtain=None, garden=False)
    for k in range(3):
        y = 640 + k * 90; xs = 150 + k * 120
        for j in range(3):
            x = xs + j * 380
            b += rect(x, y, 260, 18, "#8a5a30") + rect(x + 10, y + 18, 12, 60, "#3a2418") + rect(x + 238, y + 18, 12, 60, "#3a2418")
    b += gentleman(640, 668, 1.3, coat="#3a3a30", arm=[(30, 20), (70, -10)])
    b += alexei_boy(1000, 800, 2.0, flip=-1, arm=[(0, 50), (6, 90)])
    b += alexei_boy(300, 780, 1.6) + alexei_boy(1380, 780, 1.6, flip=-1)
    b += glow(1330, 300, 420, "#fff4d0", .3)
    return b

# 6 Lopukhin
def lopukhin():
    b = wall("#8a8a74", "#7a7a64", "#6a4a30", 620)
    b += rect(0, 0, W, 60, "#5a5a48")
    for x in (260, 780, 1300):
        b += arch_window(x, 190, 160, 280, ("#b8c8d8", "#e8ecee"))
    b += glow(800, 330, 700, "#fff2d0", .2)
    b += rect(0, 880, W, 20, "#3a281c")
    b += alexei_boy(520, 800, 1.9, arm=[(8, 40), (0, 76)])
    b += man(900, 810, 2.0, flip=-1, coat="#3a4048", trousers="#2a2e34", hair="#d4bc7c", style="short", moust="#d4bc7c", wide=1.0, tall=1.0, arm=[(30, 30), (60, 56)])
    b += alexei_boy(1230, 820, 1.7, flip=-1) + alexei_boy(150, 790, 1.5)
    return b

# 7 family evening room
def newspaper_room():
    b = wall("#6a5a44", "#5e4e3c", "#3a251c", 640)
    b += frame(180, 150, 220, 160, "#4a5a50") + icon(1260, 120, 120, 180)
    b += lampada(1320, 330)
    b += rug(800, 800, 520)
    b += table(800, 520, 560, 200, "#8a2a2e")
    b += lamp(800, 520, 1.5)
    b += rect(560, 440, 150, 80, "#f0ead8", 0, 'transform="rotate(-6 635 480)"') + line(580, 460, 690, 450, "#aaa", 3)
    b += father(1130, 820, 1.7, flip=-1, sit=True, arm=[(30, 30), (10, 70)]) + mother(450, 830, 1.6, sit=True, arm=[(24, 36), (40, 80)])
    b += rect(1080, 700, 120, 20, "#3a281c") + rect(1090, 720, 12, 100, "#3a281c") + rect(1180, 720, 12, 100, "#3a281c")
    b += alexei_boy(250, 860, 1.8) + glow(800, 400, 620, "#ffc873", .25)
    return b

# 8 Baturino garden with felled maple
def maple():
    b = vgrad(0, 0, W, 560, "#9fc8e0", "#f0e8c8") + glow(1100, 100, 700, "#fff2b0", .5)
    b += hill(520, "#6a7a54", 5, 16) + rect(0, 560, W, 340, "#6a5a30") + vgrad(0, 560, W, 340, "#7a6a34", "#3a2c18")
    r = R(11)
    for i in range(7):
        x = 80 + i * 250 + r.uniform(-40, 40)
        b += path(f"M{x-16} 620 L{x-8} 250 L{x+10} 250 L{x+18} 620 Z", "#2a1e18") + "".join(path(f"M{x} {300+k*50} L{x+r.uniform(-120,120):.0f} {200+k*30:.0f}", "none", "#2a1e18", 6) for k in range(4))
        for _ in range(22): b += ell(x + r.uniform(-110, 110), 250 + r.uniform(-60, 120), r.uniform(10, 26), r.uniform(8, 18), r.choice(["#c8962a", "#b8402a", "#d8b040", "#8a5a2a"]), op(".85"))
    # pillar of light
    b += path("M980 80 L1100 80 L900 620 L760 620 Z", "#fff2b0", e=op(.22))
    # felled maple lying across the avenue
    b += rect(250, 700, 900, 54, "#4a3424", 20) + ell(1150, 727, 26, 28, "#c8a070") + ell(1150, 727, 12, 14, "#a07a50")
    for k in range(10): b += ell(300 + k * 30, 690 - k % 3 * 10, 60, 30, ["#c8962a", "#b8402a", "#8a5a2a"][k % 3], op(.8))
    b += ell(600, 790, 600, 40, "#3a2c18", op(.4))
    b += peasant(1250, 840, 1.1, flip=-1) + peasant(1360, 850, 1.1, flip=-1, coat="#5a5040") + tufts(5, 780, 880, 18, "#a08a40")
    return b

# 9 station platform at night
def station():
    b = vgrad(0, 0, W, 600, "#0e1224", "#2a2a46") + stars(3, 60, 300)
    b += rect(0, 120, W, 40, "#2a2430") + rect(0, 150, W, 14, "#4a3a3a")
    for x in (100, 500, 900, 1300): b += rect(x, 160, 24, 560, "#2a2430")
    b += rect(0, 700, W, 200, "#2e2a30") + vgrad(0, 700, W, 200, "#3a3438", "#161216")
    # train
    b += rect(0, 380, W, 250, "#2a3a34") + rect(0, 380, W, 20, "#1a2420") + rect(0, 560, W, 14, "#1a1818")
    for i in range(7): b += rect(40 + i * 230, 420, 130, 110, "#ffc873") + rect(40 + i * 230, 420, 130, 110, "none", 0, 'stroke="#1a2420" stroke-width="8"') + glow(105 + i * 230, 475, 140, "#ffc873", .3)
    b += rect(0, 630, W, 40, "#161216") + "".join(circ(80 + i * 230, 660, 30, "#1a1818") for i in range(7))
    for x in (360, 1080):
        b += lamp(x, 720, .8, "#e8d8a0")
    b += glow(300, 500, 500, "#ffc873", .15)
    b += mother(480, 840, 1.9, flip=-1, sit=True, arm=[(20, 40), (44, 24)], seat=None) if False else mother(560, 850, 1.65, flip=-1, arm=[(10, 50), (30, 24)])
    b += nikolai(690, 850, 1.65, arm=[(8, 50), (6, 90)]) + gendarme(830, 850, 1.65, flip=-1)
    b += father(1230, 850, 1.7, flip=-1) + alexei_boy(430, 860, 1.6)
    return b

def gendarme(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#2a4a6a", trousers="#1e2a3a", hair="#3a2a20", style="short", moust="#3a2a20", wide=1.02, **k)

# 10 tarantass leaving
def tarantass_scene():
    b = vgrad(0, 0, W, 500, "#7ab8c8", "#d8ecdc") + circ(1200, 130, 60, "#fff6d0", op(.9))
    r = R(3)
    for i in range(6): b += ell(r.uniform(0, W), r.uniform(60, 300), r.uniform(120, 260), r.uniform(26, 50), "#f4f6f4", op(.85))
    b += hill(470, "#8a8a58", 2, 20) + hill(520, "#6a7040", 7, 14) + rect(0, 560, W, 340, "#5a5a34")
    b += path("M0 700 L1600 560 L1600 640 L0 840 Z", "#6a6460") + tufts(4, 600, 880, 30, "#8a8a50")
    # wall of monastery and prison
    b += rect(0, 380, 330, 190, "#e8e4d4") + rect(0, 370, 330, 18, "#7a3a2a") + path("M120 380 L170 290 L220 380 Z", "#3a6a5a") + circ(170, 270, 14, GOLD)
    b += rect(1360, 420, 240, 160, "#b8aa90") + rect(1360, 410, 240, 14, "#4a3a30") + rect(1400, 460, 26, 36, "#2a2a30") + rect(1480, 460, 26, 36, "#2a2a30")
    # tarantass
    tx = 430
    b += g(horse(0, 0, .8, col="#5a3a24") , tx + 560, 700, 1.0, 1)
    b += g(horse(0, 0, .72, col="#6a3c24"), tx + 700, 680, 1.0, 1)
    b += rect(tx - 10, 560, 300, 70, "#2a2a30", 12) + path(f"M{tx+20} 560 Q{tx+130} 470 {tx+260} 560 Z", "#1e1e24") + circ(tx + 60, 650, 44, "none", 'stroke="#3a2a20" stroke-width="10"') + circ(tx + 250, 650, 54, "none", 'stroke="#3a2a20" stroke-width="10"')
    b += father(tx + 120, 600, 1.0, sit=True, coat="#5a4a3a") if False else ""
    b += ell(tx + 150, 530, 22, 24, SKIN2) + ell(tx + 150, 560, 48, 40, "#5a4a38") + ell(tx + 210, 540, 20, 22, SKIN2) + ell(tx + 210, 566, 40, 36, "#7a6a86")
    b += alexei_boy(160, 850, 1.9, flip=1, arm=[(10, 40), (12, 70)])
    b += path("M1500 300 L1100 450", "none", "#fff", 0)
    b += tufts(9, 620, 700, 8, "#c8c070")
    return b

# 11 cliff above the town
def cliff():
    b = vgrad(0, 0, W, 500, "#9cd0e6", "#f4f0d0") + glow(1180, 160, 600, "#fff4c0", .6)
    r = R(5)
    for i in range(4): b += ell(r.uniform(100, W), r.uniform(70, 250), r.uniform(150, 280), r.uniform(26, 44), "#fcfcf8", op(.85))
    b += hill(430, "#7a8a5a", 3, 24) + rect(0, 480, W, 420, "#6a5a40")
    # roofs of the lower town below
    for i in range(14):
        x = 40 + i * 116 + r.uniform(-20, 20); y = 520 + (i % 4) * 28
        b += path(f"M{x-60} {y+60} L{x-30} {y} L{x+36} {y} L{x+66} {y+60} Z", r.choice(["#5a4a3a", "#6a5a44", "#4a4038", "#74604a"])) + rect(x - 40, y + 60, 90, 50, "#8a7a62")
    b += path("M0 520 Q800 440 1600 520", "none", "#6a8aa0", 18, op(.7))
    # monastery wall with gate and a nun
    b += rect(900, 280, 640, 290, "#f6f2e6") + rect(880, 270, 680, 22, "#8a3a2a") + path("M1090 290 L1200 160 L1310 290 Z", "#3a6a5a") + circ(1200, 140, 16, GOLD) + rect(1170, 400, 60, 170, "#4a3024") + path("M1170 400 Q1200 350 1230 400 Z", "#4a3024")
    b += rect(0, 700, W, 200, "#4a3c2a") + vgrad(0, 700, W, 200, "#5a4a30", "#2a2018") + rect(0, 690, W, 16, "#7a6a3c")
    b += woman(1000, 705, 1.25, dress="#1e1e24", hair="#2a2a30", style="scarf", wide=.9)
    b += alexei_boy(520, 820, 2.1, flip=1, arm=[(6, 46), (0, 80)])
    b += tufts(8, 740, 880, 20, "#a08a50")
    return b

ITEMS = [
 dict(name="e05_vespers", fn=church, part="2.IX", para=1, alt="Dim little church at vespers: old women kneeling, candles and lamps by the iconostasis, a gymnasium boy waiting.", focus=[[0.5,0.5],[0.5,0.45],[0.4,0.88]], fx="flicker", fig={"caption": "Vespers at the Exaltation church", "caption_ru": "Всенощная в церкви Воздвиженья"}, art_part=False),
 dict(name="e05_thaw", fn=thaw, part="2.X", para=1, alt="A grey winter thaw in the provincial town: wet roofs, muddy puddles, a boy walking under drizzle.", focus=[[0.5,0.55],[0.4,0.8],[0.72,0.85]], fx="rain", fig=None, art_part=False),
 dict(name="e05_epiphany_frost", fn=frost, part="2.X", para=2, alt="Epiphany frost at night: Orion over the snowed-in town, red smoke rising from chimneys, lit windows.", focus=[[0.5,0.5],[0.65,0.2],[0.3,0.7]], fx="snow", fig={"caption": "Orion over the frozen town", "caption_ru": "Орион над морозным городом"}, art_part=False),
 dict(name="e05_pink_street", fn=pink_street, part="2.X", para=3, alt="Frosty sunset street turned pink; schoolgirls pass two boys, firs planted in snow at the girls' gymnasium.", focus=[[0.5,0.55],[0.3,0.9],[0.78,0.9]], fx=None, fig=None, art_part=False),
 dict(name="e05_greek_lesson", fn=greek, part="2.XI", para=1, alt="Greek lesson: the teacher at the blackboard, a pale gymnasium boy standing up from his desk.", focus=[[0.5,0.5],[0.4,0.4],[0.63,0.88]], fx=None, fig=None, art_part=False),
 dict(name="e05_lopukhin", fn=lopukhin, part="2.XI", para=6, alt="In the gymnasium corridor the tall fair Lopukhin speaks to Alexei, other pupils standing aside.", focus=[[0.5,0.55],[0.33,0.9],[0.56,0.9]], fx=None, fig=None, art_part=False),
 dict(name="e05_newspaper_evening", fn=newspaper_room, part="2.XII", para=1, alt="Evening in the lamp-lit room: father with a newspaper, mother silent, the family stunned by the news about the brother.", focus=[[0.5,0.55],[0.7,0.6],[0.28,0.65]], fx="flicker", fig=None, art_part=False),
 dict(name="e05_batur_maple", fn=maple, part="2.XIII", para=2, alt="Autumn garden at Baturino in bright morning light; a felled century-old maple lies across the avenue.", focus=[[0.5,0.5],[0.5,0.8],[0.62,0.3]], fx="leaves", fig={"caption": "The garden at Baturino", "caption_ru": "Сад в Батурине"}, art_part=False),
 dict(name="e05_station", fn=station, part="2.XIII", para=6, alt="Night railway platform: a lit train, the mother, father and Alexei seeing off the brother with a gendarme.", focus=[[0.5,0.6],[0.38,0.9],[0.6,0.9]], fx=None, fig=None, art_part=False),
 dict(name="e05_tarantass_leaves", fn=tarantass_scene, part="2.XIV", para=2, alt="A cold bright October morning: the parents' tarantass drives off between monastery and prison, Alexei watching.", focus=[[0.5,0.6],[0.55,0.7],[0.3,0.9]], fx=None, fig=None, art_part=False),
 dict(name="e05_cliff_town", fn=cliff, part="2.XIV", para=8, alt="Alexei on the bluff above the lower town in autumn sun, the white monastery wall and a young nun at its gate.", focus=[[0.5,0.5],[0.32,0.92],[0.64,0.75]], fx=None, fig={"caption": "Alone above the town", "caption_ru": "Один над городом"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w", encoding="utf-8").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e05.json", "w"), ensure_ascii=False, indent=1)
