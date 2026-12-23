#!/usr/bin/env python3
"""Yama, segment 06 (3.IV - 3.IX): the pictures. Run: python3 make_art_s06.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def sky(top, mid, bot, y1=560):
    return vgrad(0, 0, W, y1, top, mid, bot) + rect(0, y1 - 2, W, H - y1 + 2, bot)

def shadow(x, y, rx, o=.35):
    return ell(x, y, rx, rx * .12, "#000", op(o))

def hat(x, y, s=1.0, col="#d8c48a", band="#1c1a1c"):
    """straw round hat; (x,y)= top of the head."""
    return g(ell(0, 0, 46, 10, col) + path("M-26 0 C-26 -26 26 -26 26 0 Z", col) + rect(-26, -8, 52, 7, band), x, y, s)

def melon(x, y, r, col, s=0):
    b = ell(x, y, r * 1.25, r, col)
    b += path(f"M{x-r*.9:.0f} {y} Q{x:.0f} {y-r*.9:.0f} {x+r*.9:.0f} {y}", "none", "#00000030", 3) if s % 2 == 0 else ""
    return b

def melon_pile(seed, x0, x1, ytop, ybot, r=26):
    rr = R(seed)
    b = ""
    for _ in range(int((x1 - x0) * (ybot - ytop) / (r * r * 3.2))):
        b += melon(rr.uniform(x0, x1), rr.uniform(ytop, ybot), r * rr.uniform(.85, 1.1), rr.choice(["#3f6a3a", "#4e7c44", "#d9e0c4", "#2f5232", "#8cae6a"]), rr.randint(0, 3))
    return b

def chair(x, y, s=1.0, col="#5a3a22", flip=1):
    return g(rect(-36, -86, 72, 12, col, 5) + rect(-34, -74, 9, 74, col) + rect(25, -74, 9, 74, col) + rect(-38, -190, 10, 110, col, 4), x, y, s, flip)

def bottle(x, y, s=1.0, col="#6a4a2a"):
    return g(rect(-12, -70, 24, 70, col, 6) + rect(-5, -96, 10, 28, col) + rect(-6, -100, 12, 6, "#e8d8b0"), x, y, s)

def jug(x, y, s=1.0):
    return g(path("M-24 0 C-34 -40 -30 -80 -16 -90 L16 -90 C30 -80 34 -40 24 0 Z", "#7a5a38") + ell(0, -90, 16, 5, "#3a2a1a") + path("M26 -70 q26 2 4 40", "none", "#7a5a38", 7), x, y, s)

def lantern(x, y, s=1.0):
    return glow(x, y, 120 * s, "#ff6a40", .45) + g(rect(-18, -26, 36, 52, "#c8302a", 6) + rect(-20, -30, 40, 8, "#3a1a18") + rect(-20, 22, 40, 8, "#3a1a18") + ell(0, 0, 8, 20, "#ff9a60", op(.7)), x, y, s)

def parquet(fy, c1="#8a5a34", c2="#3a2216"):
    b = vgrad(0, fy, W, H - fy, c1, c2)
    for i in range(1, 9):
        y = fy + (H - fy) * (i / 9) ** 1.6
        b += line(0, y, W, y, "#00000050", 3)
    for x in range(-800, 2400, 150):
        b += line(800 + (x - 800) * .5, fy, x, H, "#00000030", 2)
    return b

# ============================================================ 1. 3.IV para 1: the watermelon barge in the drizzle
def melon_barge():
    b = sky("#8a9a9a", "#aab4ae", "#c6c8bc", 360)
    b += hill(300, "#6a7a6c", 3, 22) + hill(340, "#566a5c", 4, 16)
    # river
    b += vgrad(0, 360, W, 250, "#8a9a98", "#6c7e7c")
    r = R(8)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(380, 600)
        b += line(x, y, x + r.uniform(40, 110), y, "#c6cfc8", 3, op(.35))
    # steamer, far, small
    b += rect(1180, 392, 190, 28, "#3a3a44", 4) + rect(1230, 366, 90, 26, "#d8d4c8", 3) + rect(1270, 332, 18, 34, "#2c2c34") + line(1250, 392, 1250, 420, "#222", 2)
    b += ell(1275, 322, 40, 14, "#c8ccc4", op(.6))
    # barge
    b += path("M60 500 L820 500 L790 600 L100 600 Z", "#3a2a22") + rect(60, 494, 760, 12, "#5a4030") + rect(100, 560, 690, 6, "#6a5038", 0, e=op(.5))
    b += melon_pile(5, 110, 780, 440, 500, 26)
    b += path("M60 500 L820 500", "none", "#2a1c16", 6)
    # quay
    b += rect(0, 600, W, 300, "#7a7466") + rect(0, 600, W, 22, "#a39c8a")
    b += vgrad(0, 622, W, 280, "#6a6458", "#3e3a34")
    rr = R(12)
    for _ in range(90):
        x, y = rr.uniform(0, W), rr.uniform(640, 890)
        b += ell(x, y, rr.uniform(18, 40), rr.uniform(5, 10), "#00000030")
    b += rect(0, 608, W, 5, "#3a362e")
    # chain of stevedores: 1 in the barge, 2 on the gunwale (Platonov), 3, 4 on the quay, 5 on the cart
    cap = lambda c: dict(coat=c, trousers="#3a3a3a")
    b += man(210, 520, .62, hair="#2c2018", coat="#6a5a4a", trousers="#3a3630", arm=[(30, 52), (56, 22)], arm2=[(10, 56), (36, 26)])
    b += platonov(380, 508, .78, arm=[(34, 58), (62, 30)], arm2=[(16, 60), (50, 34)], style="short")
    b += man(560, 640, .84, hair="#4a3018", coat="#7a6a56", trousers="#3a3630", flip=1, arm=[(34, 40), (66, 10)], arm2=[(10, 50), (40, 24)])
    b += man(760, 700, .9, hair="#1c1418", coat="#4a5a62", trousers="#2c2c30", arm=[(30, 40), (62, 12)], arm2=[(10, 50), (40, 22)])
    # cart with melons
    cx = 1050
    b += shadow(cx + 120, 872, 400, .35)
    b += horse(cx + 330, 850, .62, -1, "#5a3a24")
    b += rect(cx - 180, 740, 420, 22, "#5a3a22", 4) + melon_pile(9, cx - 170, cx + 230, 690, 748, 24)
    b += rect(cx - 190, 700, 14, 50, "#5a3a22") + rect(cx + 230, 700, 14, 50, "#5a3a22")
    for wx in (cx - 100, cx + 150):
        b += circ(wx, 820, 52, "#2a1c16") + circ(wx, 820, 40, "none", 'stroke="#7a5a38" stroke-width="5"') + circ(wx, 820, 7, "#7a5a38")
    b += man(cx - 20, 748, .82, hair="#5a3a24", coat="#8a7a62", trousers="#3a3630", arm=[(30, 20), (50, -14)], arm2=[(10, 36), (30, 0)])
    # melons in the air
    for x, y in ((300, 440), (470, 470), (660, 600), (880, 640)):
        b += melon(x, y, 20, "#3f6a3a", 1)
    b += rect(1380, 560, 14, 40, "#3a2a20") + circ(1387, 556, 9, "#5a4a3a")
    b += rain(31, 220, .45)
    b += rect(0, 0, W, H, "#8a9a9a", e=op(.08))
    return b

# ============================================================ 2. 3.IV para 58: the cheap tavern; Platonov and Zhenka
def tavern_talk():
    b = wall("#8a7a5a", "#7a6a4a", "#5a3e28", 600)
    b += window(1050, 150, 330, 300, ("#7d8794", "#a9b0b8"), True, 7, None, False)
    # shelf with bottles and a hanging lamp
    b += rect(150, 270, 520, 14, "#4a3220") + "".join(bottle(190 + i * 62, 270, .7, c) for i, c in enumerate(["#4a6a3a", "#6a4a2a", "#4a6a3a", "#5a5a6a", "#6a4a2a", "#4a6a3a", "#6a4a2a"]))
    b += line(800, 0, 800, 150, "#1c1418", 4) + glow(800, 180, 360, "#ffc873", .5) + path("M770 150 L830 150 L850 200 L750 200 Z", "#c8603c") + ell(800, 202, 36, 6, "#fff0c0")
    # table
    b += table(800, 560, 640, 250, "#cdb98f")
    b += jug(700, 560, 1.0) + cup(780, 566, 1.2) + plate(940, 566, "#d9a860", 1.0) + cup(1000, 570, 1.1) + plate(860, 590, "#b8602c", .8)
    # Platonov (left), Zhenka (right, facing left)
    b += chair(420, 850, 1.55)
    b += platonov(430, 850, 1.55, sit=True, arm=[(30, 70), (86, 66)])
    b += chair(1180, 850, 1.55, flip=-1)
    b += zhenka(1170, 850, 1.55, flip=-1, sit=True, dress="#8a8890", arm=[(14, 58), (-14, 70)])
    b += hat(1170 - 6 * 1.55 * 1, 850 - 258 * 1.55 - 20, 1.55)
    b += glow(800, 520, 420, "#ffc873", .3)
    return b

# ============================================================ 3. 3.VI para 9: the hall at dusk, the girls sit in a row, the housekeeper in black
def hall_gathered():
    b = wall("#5a2c34", "#6c3640", "#7a5030", 600)
    b += parquet(600)
    # window with red lantern glow
    b += window(1240, 120, 220, 300, ("#2a2a46", "#5a3a50"), False, 3, "#4a1a24", False)
    b += lantern(1350, 470, .8)
    # chandelier
    b += line(800, 0, 800, 90, "#1c1418", 5) + glow(800, 160, 520, "#ffc873", .55)
    b += path("M730 90 L870 90 L890 130 L710 130 Z", "#c79a4a") + "".join(candle(x, 140, .35) for x in (730, 780, 830, 880))
    # piano closed at right
    b += piano(1180, 620, .9)
    # chairs along the left & back wall with girls
    cols = ["#4f6f9c", "#7a4a6a", "#8a6a4a", "#5a7a6a", "#7a7a8a", "#6a4a3a"]
    xs = [140, 300, 460, 620]
    for i, x in enumerate(xs):
        b += chair(x, 700, 1.15, "#3a2216")
        b += girl(x + 6, 700, 1.15, sit=True, dress=cols[i], hair=["#4a3020", "#2c2018", "#d0a850", "#5a3a24"][i], tilt=[8, 12, 6, 10][i])
    b += chair(1110, 830, 1.3, "#3a2216", -1)
    b += girl(1116, 830, 1.3, flip=-1, sit=True, dress=cols[4], hair="#2c2018", tilt=8)
    b += chair(1330, 800, 1.2, "#3a2216", -1)
    b += girl(1334, 800, 1.2, flip=-1, sit=True, dress=cols[5], hair="#d0a850", tilt=10)
    b += tamara(930, 800, 1.35, flip=-1)
    # Emma Eduardovna: stout, in black silk, gold chain, centre
    b += shadow(760, 850, 150, .4)
    b += woman(760, 850, 1.5, flip=1, dress="#1c1a22", hair="#7a6a5a", style="bun", wide=1.9, arm=[(20, 56), (40, 40)])
    b += path("M742 538 Q770 640 800 540", "none", "#d9a850", 7)
    b += circ(770, 640, 12, "#d9a850")
    b += glow(800, 560, 480, "#ffc873", .2)
    return b

# ============================================================ 4. 3.VII para 13: the singer on her ottoman; Tamara comes to ask
def singer_divan():
    b = wall("#5a6a7a", "#667684", "#6a4a38", 620)
    b += rug(760, 800, 620, "#6e2a3c")
    b += window(1160, 110, 300, 340, ("#8a96a6", "#c0c6cc"), False, 4, "#7a5a68", False)
    # palm / flowers
    b += rect(1500, 560, 40, 90, "#6a4a38", 4)
    for a in range(-3, 4):
        b += path(f"M1520 560 Q{1520+a*60} {460-abs(a)*10} {1520+a*90} {500+abs(a)*30}", "none", "#3f6a3a", 14)
    # ottoman with Tekin carpet
    b += rect(220, 600, 820, 130, "#3a2236", 14) + rect(220, 720, 820, 30, "#2a1626")
    b += rect(236, 560, 790, 66, "#9a2a34", 12)
    for i in range(10):
        xx = 260 + i * 78
        b += path(f"M{xx} 566 l24 28 l-24 28 l-24 -28 Z", "#e8d4a0", e=op(.85)) + circ(xx, 594, 5, "#3a2a50")
    b += rect(236, 560, 790, 8, "#f0e0b0", 0, e=op(.6)) + rect(236, 618, 790, 8, "#f0e0b0", 0, e=op(.6))
    # cushions
    for x, y, c in ((900, 520, "#c8903c"), (960, 560, "#6a4a7a"), (850, 540, "#7a8a5a"), (1000, 505, "#a84a44")):
        b += ell(x, y, 62, 36, c) + ell(x, y, 40, 22, "#ffffff", op(.12))
    # the singer propped on cushions, fur over her legs
    b += woman(900, 735, 1.55, flip=-1, sit=True, dress="#7a6a8a", hair="#2a1a20", style="bun", tilt=-10, arm=[(10, 44), (-10, 20)], arm2=[(-6, 58), (20, 70)])
    b += path("M330 610 C340 560 620 548 860 585 L870 700 L330 706 Z", "#d4d6dc") + path("M360 600 q100 -30 200 -6", "none", "#f4f4f8", 6, op(.7))
    for i in range(5):
        b += circ(850 - i * 8, 600 + i * 4, 5, "#2a9a6a")
    # Tamara on a chair (left, small)
    b += chair(210, 860, 1.4)
    b += tamara(220, 860, 1.4, sit=True, arm=[(20, 60), (60, 50)], arm2=[(0, 60), (30, 90)])
    # little table with a vase and a cup
    b += table(1130, 760, 200, 120, "#d8c8a8") + cup(1090, 770, .9) + g(path("M-18 0 C-30 -30 -20 -50 -8 -60 L8 -60 C20 -50 30 -30 18 0 Z", "#7a9ab0") + "".join(circ(a, -80 - abs(a) * .5, 12, c) for a, c in ((-14, "#e8e0f0"), (4, "#e8b8c8"), (16, "#f0f0e0"))), 1170, 760, 1.1)
    b += glow(800, 300, 600, "#f0e8d0", .25)
    return b

# ============================================================ 5. 3.VIII para 69: the funeral goes by the road; cold bright sun, last leaves
def funeral_road():
    b = sky("#5a88b8", "#98bcd8", "#dcd8c0", 480)
    b += glow(250, 400, 520, "#fff0c0", .5)
    # cemetery hill with crosses and bare/gold trees
    b += hill(430, "#8a8a62", 5, 24) + hill(470, "#9a8a58", 6, 18)
    for i, x in enumerate((700, 760, 820, 880, 940, 1000)):
        b += rect(x, 392 + (i % 2) * 14, 5, 40, "#3a2e26") + rect(x - 10, 402 + (i % 2) * 14, 25, 5, "#3a2e26")
    b += rect(660, 442, 400, 6, "#5a4a3a")
    for x, bs, h, sd, cols in ((1100, 500, 240, 1, ("#d9a030", "#c8702c")), (1560, 500, 260, 2, ("#c8702c", "#d9a030")), (120, 500, 200, 3, ("#d9a030", "#e0b048", "#b86030"))):
        b += tree(x, bs, h, "#3a2a1c", cols + ("#a84a38",), seed=sd)
    # ground and road
    b += rect(0, 480, W, 420, "#9aa062") + tufts(4, 500, 880, 70, "#6a8a44")
    b += path("M0 640 C500 600 1100 610 1600 580 L1600 700 C1100 720 500 730 0 770 Z", "#b2a27c") + path("M0 700 C500 660 1100 670 1600 650 L1600 665 C1100 685 500 690 0 730 Z", "#8a7a5a", e=op(.35))
    # crossing street with houses (the Yamskaya mouth) on the right, doors with small figures
    for x, wc, rc in ((1230, "#c9b890", "#7a3a30"), (1450, "#b8a880", "#5a4a40")):
        b += house(x, 620, .65, wc, rc)
    for x, y in ((1175, 625), (1215, 628), (1260, 626), (1330, 630), (1380, 628)):
        b += girl(x, y, .42, flip=-1, dress=["#6a6a7a", "#7a5a5a", "#5a7a6a", "#8a8a6a", "#6a5a7a"][int(x) % 5], hair="#3a2a20")
    b += lantern(1500, 520, .45)
    # the procession, going left to right: priest, singers, hearse, girls
    px = 540
    b += shadow(px + 120, 700, 300, .3)
    b += horse(px + 340, 696, .46, 1, "#1e1a1e") + horse(px + 255, 698, .46, 1, "#1e1a1e")
    b += rect(px - 40, 590, 220, 66, "#16141c", 6) + path(f"M{px-48} 590 L{px+188} 590 L{px+176} 570 L{px-36} 570 Z", "#1e1a24")
    b += rect(px - 30, 560, 200, 34, "#f0ece0", 4) + rect(px - 22, 548, 184, 14, "#fffaf0", 4)
    for dx in (-40, 70, 180):
        b += path(f"M{px+dx} 566 q6 -34 14 -6 q8 -26 12 8 Z", "#f4f0e4")
    for wx in (px, px + 140):
        b += circ(wx, 672, 26, "#14121a") + circ(wx, 672, 20, "none", 'stroke="#c79a4a" stroke-width="3"') + circ(wx, 672, 4, GOLD)
    # pallbearers at the hearse
    for dx in (-72, -104):
        b += man(px + dx, 712, .5, coat="#23232c", trousers="#1c1a22", hair="#2c2018", arm=[(14, 50), (24, 40)])
    # priest and choir ahead? (hearse goes right: the priest walks in front, to the right)
    b += man(px + 470, 704, .5, coat="#e8e2d0", trousers="#bfb8a4", hair="#b8b0a0", beard=("#c0b8a8", 36), arm=[(14, 50), (24, 36)])
    b += man(px + 520, 706, .5, coat="#4a4a52", trousers="#2a2a30", hair="#3a2a20")
    b += man(px + 570, 706, .5, coat="#5a5648", trousers="#2a2a30", hair="#4a3a28")
    # girls following (behind, left), plain dark clothes, kerchiefs
    for i, x in enumerate((180, 240, 300, 360, 420)):
        b += woman(x, 720 + (i % 2) * 8, .56, dress=["#3a3a4a", "#4a3a3a", "#2e3a3a", "#4a4a50", "#3a2e3a"][i], hair=["#2a1a20", "#3a2a20", "#5a3a24", "#2a2024", "#4a3020"][i], style="scarf")
    # fallen leaves in the foreground
    r = R(21)
    for _ in range(60):
        x, y = r.uniform(0, W), r.uniform(740, 890)
        b += ell(x, y, r.uniform(8, 14), r.uniform(4, 7), r.choice(["#d9a030", "#c8702c", "#a84a38", "#e0b048"]), op(.85))
    b += path("M0 900 L0 820 Q300 780 700 840 L900 900 Z", "#3a3a24", e=op(.18))
    return b

ITEMS = [
 dict(name="s06_melon_barge", fn=melon_barge, part="3.IV", para=1, alt="In a grey drizzle, stevedores pass watermelons from a barge up the quay to a loaded cart; Platonov works among them as the second man.",
      focus=[[0.5, 0.6], [0.3, 0.6], [0.7, 0.8]], fx="rain", fig=dict(caption="Watermelons on the quay", caption_ru="Арбузы на пристани"), art_part=False),
 dict(name="s06_tavern_zhenka", fn=tavern_talk, part="3.IV", para=58, alt="In a cheap tavern over kvass and plates, Platonov listens to Zhenka in a plain grey dress and straw hat as she tells him about herself.",
      focus=[[0.5, 0.6], [0.3, 0.55], [0.73, 0.55]], fx="flicker", fig=dict(caption="Zhenka tells her trouble", caption_ru="Женька рассказывает"), art_part=False),
 dict(name="s06_hall_gathered", fn=hall_gathered, part="3.VI", para=9, alt="In the dim dance hall the girls sit silent on chairs along the wall while the housekeeper in black silk stands at the centre, after Zhenka's death.",
      focus=[[0.5, 0.6], [0.2, 0.7], [0.5, 0.65]], fx="flicker", fig=dict(caption="The hall after Zhenka", caption_ru="Зал после Женьки"), art_part=False),
 dict(name="s06_singer_divan", fn=singer_divan, part="3.VII", para=13, alt="The famous singer lies tired on an ottoman under a Tekin carpet while Tamara, in green, sits at a distance and asks for her help.",
      focus=[[0.5, 0.6], [0.58, 0.55], [0.14, 0.78]], fx=None, fig=dict(caption="Tamara asks the singer", caption_ru="Тамара у певицы"), art_part=False),
 dict(name="s06_funeral_road", fn=funeral_road, part="3.VIII", para=69, alt="In cold bright sunshine a small funeral passes the mouth of the Yamskaya street toward the cemetery hill; women watch from the doorways.",
      focus=[[0.5, 0.6], [0.42, 0.7], [0.8, 0.62]], fx="leaves", fig=dict(caption="The road to the cemetery", caption_ru="Дорога на кладбище"), art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s06.json", "w"), ensure_ascii=False, indent=1)
