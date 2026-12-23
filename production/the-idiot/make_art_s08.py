import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def bench(x, y, s=1.0, col="#4f6a3e"):
    b = rect(-170, -104, 340, 16, col, 4) + rect(-170, -210, 340, 14, col, 4) + rect(-170, -170, 340, 12, col, 4)
    b += rect(-150, -90, 14, 90, "#2a2a22") + rect(136, -90, 14, 90, "#2a2a22") + rect(-156, -210, 12, 120, "#2a2a22") + rect(144, -210, 12, 120, "#2a2a22")
    return g(b, x, y, s)

def vase(x, y, s=1.0, rot=0):
    b = ell(0, -6, 74, 14, "#00000040")
    b += path("M-34 0 L34 0 L50 -60 C112 -130 80 -230 30 -272 L30 -304 L-30 -304 L-30 -272 C-80 -230 -112 -130 -50 -60 Z", "#e8eef0")
    b += path("M-34 -30 C-70 -100 -60 -200 -22 -250 M34 -30 C70 -100 60 -200 22 -250", "none", "#3a5f9a", 8)
    b += rect(-40, -312, 80, 14, "#3a5f9a", 5) + rect(-42, -52, 84, 12, "#3a5f9a", 4)
    b += "".join(circ(cx, cy, 11, "#3a5f9a") for cx, cy in ((0, -190), (-34, -140), (34, -140), (0, -100)))
    return f'<g transform="translate({x} {y}) rotate({rot} 0 0) scale({s})">{b}</g>'

def hedgehog(x, y, s=1.0):
    b = ell(0, 0, 50, 28, "#6a4a30") + ell(46, 8, 20, 14, "#c8a888") + circ(58, 4, 3, INK)
    for i in range(-5, 6): b += line(i * 8, -20, i * 11 - 4, -42, "#3a281c", 3)
    b += "".join(rect(dx, 24, 8, 12, "#c8a888") for dx in (-26, 18))
    return g(b, x, y, s)

def veranda_post(x, top, bot, col="#d8cdb4"): return rect(x - 16, top, 32, bot - top, col) + rect(x - 24, top, 48, 14, "#bfb294")

# 1 ------------------------------------------------------------
def epanchin_veranda():
    b = vgrad(0, 0, W, 560, "#7a7aa0", "#e0a888", "#f2c890")
    b += hill(520, "#4a5a5e", 3, 18) + hill(560, "#3a4c48", 7, 20)
    b += tree(180, 600, 380, seed=2) + tree(1450, 620, 420, seed=5) + tree(1330, 600, 300, seed=8)
    b += rect(0, 560, W, 80, "#3a4c3a") + tufts(4, 570, 630, 30, "#2c3c2c")
    b += rect(0, 150, W, 22, "#cdbf9e") + "".join(veranda_post(x, 160, 650) for x in (100, 600, 1000, 1500))
    b += vgrad(0, 640, W, 260, "#8a6240", "#4a2e20")
    for x in range(-600, 2300, 150): b += line(800 + (x - 800) * .5, 640, x, 900, "#2a160e", 3, op(.3))
    b += rect(720, 640, 620, 20, "#00000020")
    b += table(800, 640, 380, 130) + samovar(880, 636, .8) + cup(720, 640, .8) + cup(780, 642, .8) + plate(980, 646, "#b8602c", .7)
    b += lamp(1130, 640, .8, halo=False) + glow(1130, 540, 300, "#ffc873", .4)
    b += lizaveta(300, 800, 2.0, arm=[(40, 60), (60, 20)], arm2=[(30, 70), (40, 40)])
    b += epanchin(1280, 830, 1.7, sit=True, seat="#4a2e1c", flip=-1)
    b += alexandra(560, 830, 1.8, sit=True, seat="#4a2e1c")
    b += adelaida(1130, 850, 1.7, sit=True, seat="#4a2e1c", flip=-1)
    return b

# 2 ------------------------------------------------------------
def hedgehog_scene():
    b = wall("#8a6a4a", "#7a5a3c", "#4a2c20", 640)
    b += window(1130, 130, 260, 340, sky=("#5a5e80", "#d8a888"), rain=False, curtain="#6e2a34")
    b += frame(120, 160, 190, 250) + frame(380, 180, 120, 160, "#5a4a50")
    b += rug(700, 780, 600, "#6e2a2c")
    b += table(780, 560, 420, 140, "#e9e2d0") + lamp(900, 556, .8) + hedgehog(660, 548, .9) + cup(800, 556, .8)
    b += lizaveta(1000, 800, 1.9, sit=True, seat="#4a2e1c", flip=-1)
    b += epanchin(340, 800, 1.8, sit=True, seat="#4a2e1c")
    b += alexandra(150, 760, 1.5, sit=True, seat="#4a2e1c")
    b += aglaya(1220, 820, 1.9, flip=-1, arm=[(10, 56), (-30, 80)], arm2=[(-10, 58), (-30, 60)])
    b += myshkin_town(520, 830, 1.9, arm2=[(-4, 62), (0, 100)], tilt=-4)
    b += adelaida(1450, 800, 1.6, sit=True, seat="#4a2e1c", flip=-1)
    return b

# 3 ------------------------------------------------------------
def park_dusk():
    b = vgrad(0, 0, W, 640, "#4a4a78", "#d88a78", "#f4c488")
    b += glow(1000, 480, 500, "#ffd090", .6)
    b += hill(520, "#4a4a62", 2, 14) + hill(580, "#33404a", 5, 16)
    for i, x in enumerate((60, 330, 1250, 1500, 1560)): b += tree(x, 700, 520 - 60 * (i % 3), seed=i + 10, leaf=("#2f4a34", "#3e5a3a", "#27402c"))
    b += rect(0, 680, W, 220, "#3a4a34") + vgrad(0, 700, W, 200, "#4a5a3c", "#2a3426") + tufts(6, 720, 880, 50, "#2a3c28")
    b += path("M500 900 C600 780 800 740 1100 700 L1180 700 C900 760 760 820 760 900 Z", "#8a7860")
    b += bench(790, 800, 1.5)
    b += aglaya(640, 800, 1.5, sit=True, flip=1)
    b += myshkin_town(960, 800, 1.5, sit=True, flip=-1, arm=[(10, 60), (-6, 100)])
    return b

# 4 ------------------------------------------------------------
def fever_night():
    b = wall("#3a3040", "#32283a", "#241812", 650)
    b += window(1050, 130, 280, 380, sky=("#101830", "#2a3a60"), rain=False, curtain="#3a2038", garden=True)
    b += glow(1190, 260, 260, "#b8c8f0", .25) + circ(1260, 220, 34, "#e8eef8")
    b += rect(80, 480, 380, 180, "#4a3a40", 8) + rect(80, 470, 380, 40, "#8a8294", 10) + rect(100, 440, 120, 40, "#a8a0b0", 14)
    b += rug(700, 780, 480, "#3a2030")
    b += table(760, 570, 280, 150, "#8a7a68") + candle(760, 566, 1.1) + glow(760, 480, 380, "#ffc873", .45)
    b += myshkin_town(900, 820, 1.9, sit=True, seat="#3a2418", flip=-1, arm=[(-10, 60), (-30, 100)], tilt=-8)
    b += rect(1360, 280, 160, 380, "#2a2024") + rect(1372, 292, 136, 368, "#1a1216")
    b += lebedev(1440, 810, 1.8, flip=-1, arm=[(20, 60), (50, 90)], arm2=[(10, 60), (30, 80)], tilt=6)
    b += rect(0, 0, W, H, "#0a0a20", e=op(.22))
    return b

# 5 ------------------------------------------------------------
def vase_scene():
    b = wall("#9a7a54", "#8a6a48", "#4a2c20", 650)
    b += window(1180, 140, 300, 360, sky=("#6a6a8a", "#e0b090"), rain=False, curtain="#6e2a34")
    b += frame(120, 170, 220, 280) + frame(430, 190, 160, 200, "#5a4a50")
    b += rug(760, 800, 760, "#6e2a2c")
    b += rect(570, 540, 150, 24, "#3a2418", 4) + rect(600, 560, 20, 100, "#3a2418")
    b += vase(670, 538, .85, 20)
    b += glow(1100, 330, 300, "#ffc873", .2)
    for dx, dy in ((-60, 8), (-20, 20), (30, 4), (70, 18), (-100, 26)): b += path(f"M{780+dx} {800+dy} l16 -10 l10 14 z", "#e8eef0")
    b += path("M742 800 l14 -10 l8 12 z", "#3a5f9a")
    b += myshkin_town(900, 830, 1.9, arm=[(34, 40), (70, -10)], arm2=[(-30, 40), (-60, 20)], tilt=-5)
    b += lizaveta(1180, 830, 1.9, flip=-1, arm=[(10, 60), (-20, 20)])
    b += aglaya(330, 820, 1.8, arm2=[(-10, 60), (-10, 100)])
    b += epanchin(1420, 830, 1.8, flip=-1)
    b += gentleman(180, 810, 1.7, coat="#3a3a48", arm=[(20, 50), (50, 60)])
    b += lady(1470, 700, 1.1, flip=-1)
    b += evgeny(470, 810, 1.8)
    return b

# 6 ------------------------------------------------------------
def ippolit_bench():
    b = vgrad(0, 0, W, 520, "#a8c8d8", "#d8e8e0", "#f0f0dc")
    b += glow(300, 200, 400, "#fff4c0", .5)
    b += hill(480, "#9ab88a", 3, 14) + hill(540, "#7a9c6e", 6, 16)
    b += house(1320, 560, .9, "#e8dcc0", "#6a7a5a")
    b += rect(0, 560, W, 340, "#6e9058") + vgrad(0, 560, W, 340, "#78a060", "#4a6a3a") + tufts(3, 600, 880, 70, "#3a5a2c")
    b += path("M1000 900 C1000 780 800 700 400 640 L440 620 C860 680 1120 780 1180 900 Z", "#c8b890")
    for i, x in enumerate((120, 330, 1480, 960)): b += tree(x, 640 + (i % 2) * 40, 440, seed=i + 20, leaf=("#6a9a50", "#7aa85a", "#58863f"))
    b += bench(660, 790, 1.6)
    b += ippolit(500, 790, 1.55, sit=True, flip=1, arm=[(10, 60), (20, 100)])
    b += myshkin_town(840, 790, 1.55, sit=True, flip=-1, arm=[(10, 60), (-10, 100)])
    b += tree(1500, 880, 300, seed=30, leaf=("#7aa85a", "#6a9a50", "#58863f"))
    return b

# 7 ------------------------------------------------------------
def meeting():
    b = wall("#b09a78", "#a08a68", "#5a3a28", 650)
    b += window(660, 120, 300, 380, sky=("#a8b8c8", "#e8e4d0"), rain=False, curtain="#4a6a5a")
    b += rect(1180, 300, 80, 360, "#6a4a30") + frame(1100, 130, 190, 150, "#5a4a50") + frame(160, 150, 190, 240)
    b += rug(800, 790, 700, "#4a3a58")
    b += rect(600, 640, 400, 20, "#00000025")
    b += aglaya(420, 830, 2.1, arm=[(30, 40), (70, 8)], arm2=[(-10, 60), (-12, 100)], tilt=4)
    b += nastasya(1180, 830, 2.1, flip=-1, arm=[(30, 40), (70, 12)], arm2=[(-10, 60), (-12, 100)])
    b += myshkin_town(800, 830, 1.8, arm=[(14, 50), (30, 100)], arm2=[(-4, 62), (0, 100)], tilt=-6)
    b += rogozhin(1450, 780, 1.6, sit=True, seat="#4a2e1c", flip=-1, arm=[(10, 70), (-20, 60)], arm2=[(10, 60), (-30, 70)])
    return b

ITEMS = [
 dict(name="s08_epanchin_veranda", fn=epanchin_veranda, part="4.V", para=3, alt="At dusk on the Epanchins' Pavlovsk veranda the family sits anxious round the samovar while Lizaveta Prokofyevna paces and frets.",
      focus=[[0.5,0.55],[0.2,0.62],[0.62,0.45]], fx=None, fig=dict(caption="The family waits and worries", caption_ru="Семья тревожно ждёт"), art_part=False),
 dict(name="s08_hedgehog", fn=hedgehog_scene, part="4.V", para=16, alt="Aglaya, standing firm before the whole family, demands that Prince Myshkin say what he made of her gift, a hedgehog on the table.",
      focus=[[0.5,0.55],[0.78,0.6],[0.42,0.62]], fx="flicker", fig=dict(caption="Aglaya and the hedgehog", caption_ru="Ёж Аглаи"), art_part=False),
 dict(name="s08_park_dusk", fn=park_dusk, part="4.VI", para=11, alt="At sunset in the Pavlovsk park Aglaya and the prince sit close on a green bench and talk about tomorrow's party.",
      focus=[[0.5,0.55],[0.44,0.8],[0.62,0.45]], fx=None, fig=dict(caption="The bench at dusk", caption_ru="Скамья на закате"), art_part=False),
 dict(name="s08_fever_night", fn=fever_night, part="4.VI", para=38, alt="Feverish in the night, the prince sits by a candle under the moonlit window while Lebedev lingers in the doorway.",
      focus=[[0.5,0.55],[0.55,0.7],[0.88,0.7]], fx="flicker", fig=None, art_part=False),
 dict(name="s08_chinese_vase", fn=vase_scene, part="4.VII", para=46, alt="In the Epanchins' drawing room the prince flings out his arm and the great Chinese vase tips over, while the guests stare in horror.",
      focus=[[0.5,0.55],[0.42,0.6],[0.6,0.7]], fx=None, fig=dict(caption="The Chinese vase falls", caption_ru="Падает китайская ваза"), art_part=False),
 dict(name="s08_ippolit_bench", fn=ippolit_bench, part="4.VIII", para=37, alt="On a bright morning in the Pavlovsk park Ippolit talks bitterly to the prince on the green bench beneath young trees.",
      focus=[[0.5,0.55],[0.4,0.85],[0.82,0.55]], fx="leaves", fig=dict(caption="Ippolit on the green bench", caption_ru="Ипполит на скамье"), art_part=False),
 dict(name="s08_two_women", fn=meeting, part="4.VIII", para=67, alt="Aglaya and Nastasya Filippovna face each other in the room with hostile gestures, the prince between them and Rogozhin silent at the side.",
      focus=[[0.5,0.55],[0.27,0.58],[0.74,0.58]], fx=None, fig=dict(caption="Two women face to face", caption_ru="Две женщины лицом к лицу"), art_part=False),
]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s08.json", "w"), ensure_ascii=False, indent=1)
