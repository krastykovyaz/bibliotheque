#!/usr/bin/env python3
"""The Idiot, segment 06: chapters 3.IV-3.VIII (the birthday terrace, Ippolit's Explanation, the pistol, the green bench)."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ------------------------------------------------------------------ local helpers
def bottle(x, y, s=1.0):
    return g(rect(-9, -62, 18, 62, "#1f3a2a", 5) + rect(-4, -90, 8, 32, "#1f3a2a") + rect(-5, -96, 10, 14, GOLD) + rect(-9, -34, 18, 20, "#e9dfc0"), x, y, s)

def glass(x, y, s=1.0):
    return g(path("M-9 -34 L9 -34 L5 -12 L-5 -12 Z", "#e8e4cc", e=op(.85)) + rect(-1.5, -12, 3, 12, "#d8d4c0") + ell(0, 0, 8, 2.5, "#d8d4c0"), x, y, s)

def starry(seed, n=70, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2), "#fff6dc", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def sofa(x, y, s=1.0, col="#6a3a34"):
    return g(rect(-190, -170, 380, 120, col, 24) + rect(-210, -130, 56, 100, col, 18) + rect(154, -130, 56, 100, col, 18) + rect(-190, -90, 380, 60, "#7a4640", 14)
             + rect(-186, -30, 16, 30, "#2a1a14") + rect(170, -30, 16, 30, "#2a1a14"), x, y, s)

def bench(x, y, s=1.0):
    b = rect(-120, -104, 250, 14, "#3d6a42", 3) + "".join(rect(-120, -200 + i * 24, 250, 16, "#3d6a42", 3) for i in range(3))
    b += rect(-108, -190, 10, 100, "#2a3c2c") + rect(112, -190, 10, 100, "#2a3c2c") + rect(-104, -92, 10, 92, "#2a3c2c") + rect(108, -92, 10, 92, "#2a3c2c")
    return g(b, x, y, s)

def vera(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a6a86")
    return woman(x, y, s, flip, hair="#4a3224", style="bun", **k)

def plank_floor(y0, c1="#6a4a30", c2="#2a1a14", n=14):
    b = vgrad(0, y0, W, H - y0, c1, c2)
    for i in range(1, n):
        yy = y0 + (H - y0) * (i / n) ** 1.5
        b += line(0, yy, W, yy, "#00000050", 2)
    return b

def lit_window(x, y, w, h, o=1):
    return glow(x + w / 2, y + h / 2, w * 1.5, "#ffc873", .45) + rect(x - 8, y - 8, w + 16, h + 16, "#2a1a14", 3) + rect(x, y, w, h, "#ffd48a") + \
        line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 6) + line(x, y + h * .4, x + w, y + h * .4, "#2a1a14", 5)

def paper_packet(x, y, s=1.0):
    return g(rect(-24, -16, 48, 32, "#efe6d2", 2) + circ(0, 0, 8, "#a82a2a") + line(-24, -16, 0, 4, "#c8bfa8", 2) + line(24, -16, 0, 4, "#c8bfa8", 2), x, y, s)

def pistol_free():  # nothing: the weapon is never drawn
    return ""

def mist(seed, y0, y1, n, col="#e8eee0", o=.22):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(160, 340), r.uniform(14, 34), col, op(f"{r.uniform(.4, 1) * o:.2f}")) for _ in range(n))

def lantern_string(y, seed=2):
    r = R(seed)
    b = path(f"M0 {y} Q{W/2} {y+90} {W} {y-10}", "none", "#2a1a14", 3)
    for i in range(1, 9):
        t = i / 9
        xx = W * t
        yy = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + 90) + t * t * (y - 10)
        b += glow(xx, yy + 10, 70, "#ffc873", .5) + circ(xx, yy + 10, 9, "#ffe0a0")
    return b


# ------------------------------------------------------------------ 1. the lit terrace
def terrace_party():
    b = vgrad(0, 0, W, 640, "#1c2038", "#3a3050", "#5a4048") + starry(11)
    b += hill(470, "#1c2a2a", 4, 30) + hill(540, "#14201f", 8, 24)
    for i, x in enumerate((90, 330, 1260, 1500)):
        b += tree(x, 560, 420, trunk="#1a1210", leaf=("#1c3024", "#24402c", "#16281e"), seed=20 + i)
    # house facade
    b += rect(280, 120, 1040, 540, "#c9b890") + path("M250 130 L400 20 L1200 20 L1350 130 Z", "#3a4a3e") + rect(280, 560, 1040, 100, "#00000030")
    for x in (350, 560, 1000, 1200):
        b += lit_window(x, 220, 120, 190)
    b += rect(760, 220, 90, 340, "#4a3024") + rect(770, 230, 70, 320, "#ffd48a") + glow(805, 400, 260, "#ffc873", .5)
    b += lantern_string(130)
    b += plank_floor(640, "#7a5a3a", "#2a1a14")
    b += rect(250, 640, 1100, 10, "#2a1a14")
    # arrivals, left
    b += myshkin_town(150, 860, 1.25) + rogozhin(300, 870, 1.25, flip=1)
    # guests behind the table
    b += lebedev(640, 735, 1.2, flip=1, arm=[(30, 20), (60, -30)]) + keller(900, 735, 1.2, flip=-1, arm=[(30, 20), (64, -34)])
    b += evgeny(1060, 735, 1.2, flip=-1) + ganya(520, 735, 1.15) + kolya(1180, 735, 1.1, flip=-1)
    b += sofa(1380, 790, .8)
    b += ippolit(1370, 760, 1.1, flip=-1, sit=True)
    b += table(790, 720, 560, 170, "#e9e2d0") + glow(790, 700, 300, "#ffc873", .3)
    b += bottle(640, 722, 1.1) + bottle(720, 730, 1.1) + bottle(930, 724, 1.1) + "".join(glass(x, 726 + (x % 20) // 4, 1.2) for x in (580, 680, 790, 860, 990))
    b += plate(800, 740, "#b8602c", .8)
    return b


# ------------------------------------------------------------------ 2. Lebedev holds forth
def lebedev_lecture():
    b = vgrad(0, 0, W, 660, "#1b1c30", "#34304a") + starry(5, 40, 300)
    for i, x in enumerate((60, 280, 1380, 1560)):
        b += tree(x, 640, 470, trunk="#1a1210", leaf=("#1c3024", "#24402c", "#16281e"), seed=30 + i)
    b += rect(420, 80, 760, 560, "#b9a880") + lit_window(520, 160, 150, 220) + lit_window(930, 160, 150, 220) + lantern_string(70, 3)
    b += plank_floor(640, "#6a4a30", "#241610")
    b += myshkin_town(430, 760, 1.4, flip=1) + ganya(300, 770, 1.35)
    b += lebedev(790, 770, 1.7, flip=1, arm=[(34, 10), (70, -60)], arm2=[(-10, 40), (10, 70)])
    b += keller(1060, 760, 1.4, flip=-1, sit=True, arm=[(30, 26), (60, 40)]) + evgeny(1230, 770, 1.4, flip=-1)
    b += kolya(1400, 780, 1.3, flip=-1)
    b += table(800, 770, 700, 170, "#ece4d0")
    b += lamp(800, 765, 1.15, "#c8603c")
    b += bottle(560, 772, 1.5) + bottle(1030, 774, 1.5) + glass(650, 776, 1.8) + glass(920, 778, 1.8) + glass(1110, 774, 1.8) + glass(480, 774, 1.8)
    return b


# ------------------------------------------------------------------ 3. the sealed packet
def sealed_packet():
    b = rect(0, 0, W, 660, "#2a2230") + glow(800, 330, 700, "#b87a4a", .3)
    b += rect(150, 90, 1300, 570, "#4a3a3a") + "".join(rect(x, 90, 12, 570, "#3a2a2e", 0, op(.6)) for x in range(170, 1450, 100))
    b += lit_window(180, 160, 110, 220) + lit_window(1320, 160, 110, 220)
    b += plank_floor(660, "#5a3a28", "#1c1010")
    b += rogozhin(260, 820, 1.55, flip=1) + evgeny(450, 800, 1.5, flip=1) + ganya(610, 800, 1.45, flip=1) + myshkin_town(780, 820, 1.55, flip=1)
    b += vera(930, 830, 1.5, flip=1, arm=[(30, 46), (64, 30)]) + circ(995, 806, 8, GOLD)
    b += sofa(1180, 850, 1.15, "#5a3040")
    b += ippolit(1190, 830, 1.5, flip=-1, sit=True, arm=[(-34, 48), (-70, 40)]) + paper_packet(1112, 755, 1.2)
    b += table(1000, 860, 280, 100, "#e9e2d0") + candle(960, 855, 1.3) + glass(1060, 858, 1.8)
    return b


# ------------------------------------------------------------------ 4. Meyer's wall
def meyers_wall():
    b = rect(0, 0, W, 640, "#2a2420") + "".join(rect(x, 0, 10, 640, "#1c1612", 0, op(.5)) for x in range(20, W, 90))
    wx, wy, ww, wh = 520, 90, 560, 470
    b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#1c1410", 5) + vgrad(wx, wy, ww, wh, "#6a6256", "#8a8070")
    # the blind brick wall of a neighbouring house, with one strip of sky
    b += vgrad(wx, wy, ww, 40, "#a8b0b8", "#c8c8c0") + rect(wx, wy + 40, ww, wh - 40, "#8a5a46")
    r = R(9)
    for row in range(0, 11):
        yy = wy + 40 + row * 40
        b += line(wx, yy, wx + ww, yy, "#5e3a2c", 3)
        off = 0 if row % 2 else 36
        for xx in range(wx + off, wx + ww, 72):
            b += line(xx, yy, xx, yy + 40, "#5e3a2c", 3)
            if r.random() < .25: b += rect(xx + 4, yy + 4, 64, 32, r.choice(["#7a4a38", "#9a6a52", "#6e4232"]), 0, op(.7))
    b += rect(wx, wy + wh - 20, ww, 20, "#1c1410") + line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#1c1410", 12) + line(wx, wy + 180, wx + ww, wy + 180, "#1c1410", 9)
    b += rect(wx - 40, wy + wh + 14, ww + 80, 20, "#2a1c14")
    b += plank_floor(640, "#3a2a20", "#120c0a")
    b += rect(60, 450, 330, 20, "#4a2e1c", 6) + rect(60, 330, 20, 330, "#3a2418") + rect(370, 380, 20, 280, "#3a2418") + rect(80, 470, 290, 60, "#cfc6b0", 12) + path("M80 470 L370 470 L370 440 Q220 410 80 440 Z", "#7a6a60")
    b += table(1300, 640, 300, 160, "#6a5a48") + candle(1260, 645, 1.4) + bottle(1360, 650, 1.1) + glass(1330, 650, 1.3)
    b += ippolit(300, 800, 1.7, flip=1, sit=True, seat="#4a2e1c", arm=[(30, 50), (80, 30)])
    b += glow(1280, 600, 380, "#ffc873", .3)
    return b


# ------------------------------------------------------------------ 5. the figure in the corner
def apparition():
    b = rect(0, 0, W, 900, "#1c1620") + glow(1320, 220, 700, "#c0502a", .42) + glow(1320, 200, 160, "#ff8a4a", .6)
    b += rect(0, 700, W, 200, "#100b0e") + rect(100, 60, 1400, 640, "#2a2030") + lit_window(560, 180, 130, 200) + rect(560, 180, 130, 200, "#3a4a66", 0, op(.8))
    b += rect(0, 700, W, 6, "#2a1a1a", 0, op(.7)) + line(1240, 40, 1240, 110, "#3a2a22", 3) + path("M1210 110 L1270 110 L1260 150 L1220 150 Z", "#6a2a22") + circ(1240, 128, 10, "#ffb060")
    # the dim icon corner
    b += rect(1190, 160, 100, 140, "#2a2018", 4) + rect(1200, 170, 80, 120, "#3a2c20", 2) + circ(1240, 210, 20, "#a88a4a", op(.7))
    # Rogozhin sits quietly in the corner, hardly lit
    b += rogozhin(1360, 760, 1.6, flip=-1, sit=True, coat="#26202a", trousers="#1a161e", seat="#2a2018", arm=[(-20, 70), (-90, 80)]) + rect(1150, 280, 440, 520, "#120e14", 0, op(.2))
    # the bed and Ippolit upright in it
    b += ippolit(420, 700, 1.55, flip=1, sit=True, coat="#5a5a6a")
    b += g(rect(-180, -120, 360, 34, "#3a2418", 6) + rect(-190, -190, 16, 190, "#3a2418") + rect(174, -150, 16, 150, "#3a2418") + rect(-170, -150, 340, 70, "#9a948a", 14)
           + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", "#4a3a5a"), 380, 830, 1.5)
    b += rect(100, 700, 1400, 200, "#00000040")
    return b


# ------------------------------------------------------------------ 6. on the steps at dawn
def steps_dawn():
    b = vgrad(0, 0, W, 560, "#2a3048", "#6a6a84", "#d8a890", "#f0d0a0") + starry(21, 30, 200)
    b += hill(520, "#46485e", 3, 30) + hill(580, "#2c3446", 5, 24)
    for i, x in enumerate((90, 1500, 1330)):
        b += tree(x, 640, 520, trunk="#1a1418", leaf=("#27382e", "#2f4434", "#1e2e26"), seed=40 + i)
    b += rect(300, 150, 1000, 520, "#bdb090") + path("M270 160 L420 50 L1180 50 L1330 160 Z", "#3a4a46")
    for x in (350, 1130): b += lit_window(x, 260, 120, 200)
    b += rect(700, 240, 200, 430, "#2a1c16") + rect(716, 256, 168, 414, "#ffcf84") + glow(800, 520, 400, "#ffc873", .55)
    # crowd in the lit doorway, seen small
    b += keller(740, 668, .9, flip=1) + lebedev(800, 668, .9, flip=1) + ganya(860, 668, .9, flip=-1)
    b += rect(560, 660, 480, 40, "#8a7a62") + rect(500, 700, 600, 40, "#7a6a54") + rect(440, 740, 720, 40, "#6a5a48") + rect(380, 780, 840, 120, "#4a4a3a")
    b += tufts(3, 780, 890, 30, "#2c3a2c")
    b += ippolit(960, 742, 1.55, flip=1, coat="#24222c", arm=[(10, 60), (30, 112)], arm2=[(-20, 40), (-30, 100)]) + glass(1008, 706, 1.3)
    b += myshkin_town(1180, 790, 1.7, flip=-1) + evgeny(250, 800, 1.7, flip=1)
    return b


# ------------------------------------------------------------------ 7. asleep on the green bench
def bench_sleep():
    b = vgrad(0, 0, W, 560, "#dfe0c4", "#f0e6b8", "#f8e8b0") + glow(1220, 150, 380, "#fff0b0", .7) + circ(1220, 150, 60, "#fff6d0")
    b += hill(430, "#94a67a", 6, 26) + hill(500, "#6e8a5a", 12, 22)
    for i, (x, h) in enumerate(((120, 640), (360, 560), (1260, 600), (1480, 680), (1000, 500))):
        b += tree(x, 640 if i != 4 else 600, h, leaf=("#4a6a36", "#5e7e40", "#3a5a2e"), seed=50 + i)
    b += vgrad(0, 640, W, 260, "#6e8a50", "#3a5238") + tufts(8, 650, 890, 70, "#2e4a2c")
    b += path("M-40 900 C300 760 700 700 1100 690 C1300 685 1500 690 1700 700 L1700 900 Z", "#c8b890", e=op(.85))
    b += mist(4, 560, 700, 7, "#f4f0dc", .4)
    b += bench(780, 800, 1.5)
    b += myshkin_town(730, 800, 1.5, flip=1, sit=True, tilt=30, arm2=[(-4, 70), (30, 100)], arm=[(10, 70), (36, 104)])
    return b


# ------------------------------------------------------------------ 8. Aglaya and the prince, the letters
def bench_aglaya():
    b = vgrad(0, 0, W, 520, "#bfd0d8", "#e6ead0", "#f4e8bc") + glow(300, 130, 360, "#fff0b8", .6)
    b += hill(380, "#8aa070", 7, 20) + hill(470, "#6a8a56", 3, 18)
    # the distant band stand (vauxhall) among the trees
    b += rect(1180, 340, 150, 90, "#d8cfb8") + path("M1160 344 L1255 280 L1350 344 Z", "#7a4a3a") + "".join(rect(x, 344, 8, 86, "#e8e0cc") for x in (1190, 1250, 1318))
    for i, (x, h) in enumerate(((90, 660), (420, 600), (1500, 680), (1000, 520), (1380, 560))):
        b += tree(x, 640, h, leaf=("#4a6a36", "#5e7e40", "#3a5a2e"), seed=60 + i)
    b += vgrad(0, 640, W, 260, "#6e8a50", "#3a5238") + tufts(11, 650, 890, 60, "#2e4a2c")
    b += path("M-40 900 C300 780 700 720 1100 710 C1300 706 1500 710 1700 720 L1700 900 Z", "#c8b890", e=op(.85))
    b += bench(960, 800, 1.5)
    b += myshkin_town(1010, 800, 1.5, flip=-1, sit=True, tilt=-10, arm=[(-14, 70), (-34, 104)], arm2=[(-6, 74), (-20, 112)])
    b += aglaya(480, 830, 1.7, flip=1, arm=[(26, 40), (70, 40)])
    b += path("M600 690 l30 -10 l22 18 l-30 10 Z", "#f4efe2") + g(rect(-24, -16, 48, 32, "#f4efe2", 2), 760, 855, 1) + g(rect(-24, -16, 48, 32, "#e8e0cc", 2), 800, 872, .9)
    return b


ITEMS = [
    dict(name="s06_terrace_party", fn=terrace_party, part="3.IV", para=1, alt="At night the prince and Rogozhin reach the brightly lit villa terrace, where guests drink champagne around a long table.",
         focus=[[0.5, 0.55], [0.12, 0.88], [0.78, 0.72]], fx=None, fig=dict(caption="A birthday on the terrace", caption_ru="Именины на террасе"), art_part=False),
    dict(name="s06_lebedev_lecture", fn=lebedev_lecture, part="3.IV", para=51, alt="Lebedev, glass in hand, holds forth to the amused guests around the table under a lamp.",
         focus=[[0.5, 0.6], [0.5, 0.5], [0.72, 0.62]], fx="flicker", fig=None, art_part=False),
    dict(name="s06_sealed_packet", fn=sealed_packet, part="3.V", para=21, alt="Ippolit sits on the sofa with a sealed packet, while the prince, Rogozhin and the others watch and Vera holds a coin.",
         focus=[[0.5, 0.6], [0.75, 0.62], [0.58, 0.8]], fx="flicker", fig=dict(caption="The sealed packet", caption_ru="Запечатанный пакет"), art_part=False),
    dict(name="s06_meyers_wall", fn=meyers_wall, part="3.V", para=61, alt="In a bare room Ippolit sits at the window and looks at the blind brick wall of the neighbouring house, a candle burning.",
         focus=[[0.5, 0.45], [0.7, 0.5], [0.2, 0.8]], fx="flicker", fig=dict(caption="The blind brick wall", caption_ru="Глухая стена"), art_part=False),
    dict(name="s06_dark_corner", fn=apparition, part="3.VI", para=50, alt="In a dark room Ippolit sits up in bed and stares at a dim figure seated in the corner under a red icon lamp.",
         focus=[[0.5, 0.55], [0.82, 0.55], [0.27, 0.75]], fx="flicker", fig=dict(caption="The visitor in the corner", caption_ru="Гость в углу"), art_part=False),
    dict(name="s06_steps_dawn", fn=steps_dawn, part="3.VII", para=81, alt="At dawn Ippolit stands on the villa steps with a glass, guests crowding the lit doorway, the prince and Evgeny Pavlovich watching.",
         focus=[[0.5, 0.6], [0.6, 0.82], [0.5, 0.45]], fx=None, fig=None, art_part=False),
    dict(name="s06_bench_sleep", fn=bench_sleep, part="3.VII", para=113, alt="At sunrise in the Pavlovsk park the prince sleeps on a green bench, his head drooping, mist over the grass.",
         focus=[[0.5, 0.6], [0.42, 0.78], [0.8, 0.2]], fx="leaves", fig=dict(caption="Asleep on the green bench", caption_ru="Сон на зелёной скамье"), art_part=False),
    dict(name="s06_bench_aglaya", fn=bench_aglaya, part="3.VIII", para=125, alt="Aglaya stands before the seated prince in the morning park, the letters from Nastasya Filippovna thrown down between them.",
         focus=[[0.5, 0.6], [0.3, 0.7], [0.62, 0.68]], fx=None, fig=None, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s06.json", "w"), ensure_ascii=False, indent=1)
