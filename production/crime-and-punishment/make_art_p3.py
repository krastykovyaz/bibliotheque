#!/usr/bin/env python3
"""Crime and Punishment, Part Three (3.I - 3.VI): 9 pictures. Run: python3 make_art_p3.py -> art/p3_*.svg and art_meta_p3.json."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ---------------------------------------------------------------- local helpers
def sofa_(x, y, w=380, col="#5a3a2c", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e4a38", 14)
             + rect(-w / 2 + 30, -140, w - 60, 8, "#00000030"), x, y, 1, flip)

def chair_(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def shawl(x, y, s=1.0, flip=1, col="#3f7a4a"):
    return g(path("M-34 -246 C-10 -272 28 -270 40 -240 C52 -200 44 -150 30 -112 L-6 -112 C-30 -150 -44 -200 -34 -246 Z", col, None, 0, op(.95))
             + path("M-34 -246 C-10 -230 28 -230 40 -240", "none", "#2d5a36", 4), x, y, s * .9, flip)

def roundhat(x, y, s=1.0, flip=1):
    return g(ell(0, 0, 36, 8, "#2a2a30") + path("M-26 0 C-24 -30 24 -30 26 0 Z", "#2a2a30"), x, y, s, flip)

def ceiling(col="#2a1c16", drop=120):
    return path(f"M0 0 L{W} 0 L{W} {drop} L0 {drop+40} Z", col) + path(f"M0 {drop+40} L{W} {drop} L{W} {drop+16} L0 {drop+56} Z", "#00000040")

def garret(wall_col="#b39a52", stripe="#8f7a3a", fy=700, win=True, wx=1100, light=("#9aa4ae", "#c6c8c4")):
    b = wall(wall_col, stripe, "#4a3022", fy)
    b += ceiling()
    if win:
        b += window(wx, 190, 230, 300, light, False, curtain=None, garden=False)
    return b

def street_sky(top, bot, h=520):
    return vgrad(0, 0, W, h, top, bot)

def facade(x, y, w, h, col, win_col="#4a4450", lit=None, rows=4, cols=3, seed=1, roofcol="#4a4058"):
    r = R(seed)
    b = rect(x, y, w, h, col) + rect(x - 8, y - 14, w + 16, 22, roofcol) + rect(x, y + h - 40, w, 40, "#00000022")
    cw, ch = w / (cols * 1.6 + .6), h * .6 / rows
    for i in range(rows):
        for j in range(cols):
            wx, wy = x + cw * .5 + j * (w - cw) / max(cols - 1, 1) * 1 - cw * 0 if cols > 1 else x + w / 2 - cw / 2, y + 36 + i * (h - 120) / rows
            wx = x + (j + .5) * w / cols - cw / 2
            on = lit and r.random() < lit
            b += rect(wx, wy, cw, ch * .9, "#ffc873" if on else win_col, 2) + rect(wx + cw / 2 - 2, wy, 4, ch * .9, col) + rect(wx - 6, wy + ch * .9, cw + 12, 8, "#00000030")
    return b

def lamppost(x, y, s=1.0, on=True):
    return (glow(x, y - 330 * s, 260 * s, "#ffc873", .6) if on else "") + g(rect(-5, -300, 10, 300, "#1e1a22") + rect(-16, -10, 32, 10, "#1e1a22") + path("M-18 -300 L18 -300 L26 -352 L-26 -352 Z", "#1e1a22") + rect(-14, -346, 28, 42, "#ffe3a0" if on else "#8a8a80") + path("M-30 -352 L0 -376 L30 -352 Z", "#1e1a22"), x, y, s)

def cobbles(y0, seed=4, col="#3a3640", dark="#1a181e"):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, col, dark)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(y0 + 10, H - 6)
        k = (y - y0) / (H - y0) + .2
        b += ell(x, y, 26 * k, 7 * k, "#000", op(f"{r.uniform(.08, .2):.2f}"))
    return b

def paper_bars(x, y, w, n, col="#8a7a62", gap=22, seed=2):
    r = R(seed)
    return "".join(line(x, y + i * gap, x + w * (r.uniform(.6, 1) if i < n - 1 else .45), y + i * gap, col, 4, op(.8)) for i in range(n))

def tea_glass(x, y, s=1.0):
    return g(path("M-12 -34 L12 -34 L9 0 L-9 0 Z", "#d8b070", None, 0, op(.85)) + path("M-12 -34 L12 -34 L9 0 L-9 0 Z", "none", "#e8dcc0", 2) + path("M12 -26 q14 4 0 18", "none", "#b0b0b0", 3), x, y, s)


# ---------------------------------------------------------------- pictures
def garret_arrival():
    b = garret(wx=1130)
    b += glow(1245, 340, 380, "#dfe6ee", .35)
    b += rug(560, 790, 420, "#4a2a2e")
    b += sofa_(1130, 790, 420, "#5e4632")
    b += table(560, 560, 230, 190, "#d9ceb0") + tea_glass(520, 560, 1.4) + tea_glass(600, 566, 1.4)
    b += chair_(1450, 790, 1.5)
    b += rodion(1130, 790, 1.6, -1, sit=True, arm=[(14, 66), (-60, 96)], arm2=[(-4, 60), (-8, 106)])
    b += pulcheria(790, 800, 1.55, 1, arm=[(20, 60), (96, 70)], tilt=-4)
    b += dounia(640, 820, 1.55, 1, arm=[(16, 62), (50, 100)])
    b += razumihin(380, 820, 1.7, 1)
    b += lamp(1450, 590, 0.0, halo=False)
    return b

def night_street():
    b = street_sky("#141a3a", "#3a3a5e", 560)
    b += facade(-30, 120, 640, 640, "#6a6046", "#2a2838", .45, 5, 4, 3) + facade(1010, 90, 640, 670, "#5a5a56", "#2a2838", .4, 5, 4, 5)
    b += rect(560, 300, 120, 500, "#232338") + rect(640, 220, 420, 560, "#2a2a42") + facade(660, 240, 380, 540, "#33344c", "#16162a", .3, 4, 3, 7)
    b += cobbles(760, 5, "#2e2c3a", "#12111a")
    b += lamppost(820, 780, 1.5) + lamppost(1320, 800, 1.2)
    b += ell(820, 800, 300, 40, "#ffc873", op(.18)) + ell(1330, 810, 220, 28, "#ffc873", op(.15))
    b += razumihin(560, 870, 1.8, 1, arm=[(26, 40), (96, -20)], arm2=[(30, 56), (84, 20)])
    b += zosimov(960, 860, 1.7, -1, arm=[(10, 62), (-20, 100)])
    b += roundhat(960, 395, 1.0) if False else ""
    return b

def razumihin_morning():
    b = wall("#c8b484", "#a89460", "#5a3c28", 700) + ceiling("#4a3424", 80)
    b += window(240, 150, 260, 340, ("#f2d9a0", "#fff1cc"), False, curtain=None, garden=False) + glow(370, 320, 520, "#ffe4a0", .45)
    b += rect(1150, 360, 300, 440, "#6a4a30", 6) + rect(1170, 380, 260, 120, "#5a3c28", 4) + frame(1180, 380, 240, 110, "#8a9a96")
    b += rect(780, 600, 24, 200, "#4a3020") + rect(1000, 600, 24, 200, "#4a3020") + rect(760, 576, 284, 28, "#6a4a30", 6)
    b += ell(900, 572, 100, 22, "#e9e2d0") + ell(900, 568, 78, 14, "#9ab0c0") + path("M1000 560 C1010 500 1060 500 1050 560 Z", "#dfe3ea") + rect(1010, 546, 30, 12, "#c8ccd4", 4)
    b += rect(800, 540, 40, 24, "#e9e2d0", 6)
    b += chair_(1120, 790, 1.5) + path("M1050 560 L1180 560 L1190 700 L1060 700 Z", "#5a4a3a", None, 0, op(.0))
    b += g(path("M-60 -10 C-60 -70 60 -70 60 -10 L60 20 L-60 20 Z", "#5a4a3a") + path("M-60 -10 C-20 -40 20 -40 60 -10", "none", "#3e3226", 6), 1120, 505, 1.2)
    b += razumihin(600, 800, 1.9, 1, coat="#e4ddcc", arm=[(40, 60), (130, 70)], arm2=[(-10, 60), (20, 112)], tilt=-6)
    b += rug(600, 790, 260, "#6a3a30")
    return b

def garret_crowd():
    b = garret("#a89048", "#86722f", 700, True, 220, ("#aab4bc", "#d6d6d0"))
    b += glow(340, 340, 460, "#e6ecf2", .35)
    b += sofa_(980, 790, 560, "#5e4632")
    b += rodion(1180, 790, 1.55, -1, sit=True, arm=[(8, 60), (-30, 112)], arm2=[(-8, 62), (-4, 112)])
    b += zosimov(830, 790, 1.55, 1, sit=True, arm=[(14, 60), (60, 70)])
    b += chair_(540, 800, 1.55, flip=-1) + chair_(300, 810, 1.55)
    b += pulcheria(540, 800, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(10, 62), (-40, 90)]) if False else ""
    b += pulcheria(520, 800, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(14, 62), (74, 80)])
    b += dounia(300, 810, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(14, 62), (60, 90)])
    b += razumihin(1440, 830, 1.7, -1, arm=[(10, 62), (-30, 110)])
    b += nastasya(1330, 840, 1.45, -1, arm=[(18, 50), (50, 20)])
    b += tea_glass(1250, 700, 1.6)
    return b

def letter_study():
    b = rect(0, 0, W, H, "#241a14") + wall("#8a7840", "#6a5a2c", "#2e2018", 560)
    b = rect(0, 0, W, H, "#1a120e") + "".join(rect(x, 0, 14, 420, "#6a5a2c", 0, op(.5)) for x in range(30, W, 96)) + rect(0, 0, W, 420, "#8a7840", 0, op(.55))
    b += vgrad(0, 400, W, 500, "#4a2e1e", "#2a1810") + "".join(line(0, 460 + i * 60, W, 450 + i * 64, "#00000040", 3) for i in range(8))
    b += glow(800, 480, 760, "#ffc873", .5)
    b += g(rect(-300, -200, 600, 380, "#f1e7cc", 4) + rect(-300, 160, 600, 20, "#00000020") + paper_bars(-250, -150, 500, 11, "#7a6a52", 30, 3) + rect(-250, -176, 120, 10, "#7a6a52", 2), 780, 540, 1.0, 1, 'transform="rotate(-6)"') if False else ""
    b += f'<g transform="translate(780 520) rotate(-5)">' + rect(-320, -210, 640, 400, "#f1e7cc", 4) + rect(-320, 170, 640, 20, "#00000022") + paper_bars(-260, -150, 520, 10, "#7a6a52", 30, 3) + rect(-260, -176, 120, 10, "#7a6a52", 2) + circ(240, 120, 36, "#9a2c2c") + circ(240, 120, 22, "#b83a34") + '</g>'
    b += g(rect(-120, -90, 240, 160, "#e6d9b8", 4) + path("M-120 -90 L0 0 L120 -90", "none", "#b8a880", 4), 1280, 700, 1.0, 1, 'transform-origin="0 0"') if False else ""
    b += f'<g transform="translate(1290 690) rotate(14)">' + rect(-130, -80, 260, 160, "#e6d9b8", 4) + path("M-130 -80 L0 10 L130 -80", "none", "#b8a880", 4) + '</g>'
    b += candle(260, 640, 2.2)
    b += tea_glass(420, 700, 2.0)
    # two hands: a woman's sleeve (Dounia) and an older one (the mother) holding the sheet
    b += path("M80 900 L240 760 L420 720", "none", "#3f4a66", 70) + circ(450, 716, 38, SKIN) + path("M432 700 q40 -10 56 4 M434 730 q40 6 54 -6", "none", SKIN2, 8)
    b += path("M1560 880 L1400 760 L1180 680", "none", "#4a4a52", 66) + circ(1150, 672, 36, SKIN) + path("M1130 656 q-40 -10 -52 6", "none", SKIN2, 8)
    return b

def sonia_doorway():
    b = garret("#b39a52", "#8f7a3a", 700, True, 1250, ("#8e98a4", "#bcc0bc"))
    b += rect(150, 190, 300, 520, "#2a1a14") + rect(166, 206, 268, 504, "#6a625c") + vgrad(166, 206, 268, 504, "#8c8a84", "#5a564f")
    b += rug(900, 790, 360, "#4a2a2e")
    b += sofa_(1130, 790, 380, "#5e4632")
    b += pulcheria(1060, 800, 1.5, -1, sit=True, arm=[(8, 60), (-30, 100)]) + dounia(1220, 800, 1.5, -1, sit=True, arm=[(10, 62), (-22, 100)])
    b += rodion(700, 800, 1.65, -1, arm=[(20, 60), (-70, 40)])
    b += sonia(300, 800, 1.5, 1, arm2=[(-6, 56), (10, 100)]) + shawl(300, 800, 1.5)
    b += g(ell(0, 0, 40, 10, "#d6c690") + path("M-26 0 C-24 -26 24 -26 26 0 Z", "#d6c690") + path("M-8 -22 q10 -34 24 -34", "none", "#c04a4a", 5), 300, 330, 1.2) if False else ""
    b += chair_(520, 800, 1.5)
    return b

def canal_following():
    b = street_sky("#b9cbd8", "#efe6d2", 460)
    b += cloudy()
    b += rect(0, 300, W, 150, "#c9b88a") + facade(40, 190, 520, 300, "#d8c68e", "#5a5a68", 0, 3, 5, 2, "#7a5a50") + facade(600, 230, 460, 260, "#c8a878", "#5a5a68", 0, 3, 4, 3, "#6a5a58") + facade(1110, 170, 520, 320, "#c9c4a8", "#5a5a68", 0, 3, 5, 4, "#5a5a60")
    b += vgrad(0, 490, W, 150, "#6e8896", "#3e5a6a") + "".join(line(100 + i * 190, 520 + (i % 4) * 28, 200 + i * 190, 520 + (i % 4) * 28, "#cfe0e8", 3, op(.5)) for i in range(9))
    b += g(rect(-300, -26, 600, 22, "#4a3a2c") + "".join(rect(-280 + i * 100, -4, 14, 70, "#3a2c20") for i in range(7)) + path("M-300 -26 Q0 -110 300 -26", "none", "#4a3a2c", 12), 1000, 560, 1.0)
    b += rect(0, 620, W, 40, "#8a8678") + rect(0, 650, W, 250, "#a49c88") + "".join(line(i * 180 - 40, 660, i * 180 - 100, 900, "#00000030", 3) for i in range(14)) + vgrad(0, 640, W, 14, "#5a564c", "#8a8678")
    b += "".join(rect(60 + i * 260, 560, 22, 72, "#4a4a50", 4) + rect(40 + i * 260, 556, 62, 12, "#3a3a40", 4) for i in range(7)) + line(0, 574, W, 574, "#2f2f35", 8)
    b += lamppost(760, 700, 1.0, False) if False else ""
    b += svidrigailov(560, 860, 1.7, 1, arm=[(14, 66), (30, 116)], arm2=[(-8, 62), (6, 112)])
    b += line(668, 880, 704, 676, "#2a2018", 6) if False else ""
    b += sonia(1000, 860, 1.5, 1)+ shawl(1000, 860, 1.5)
    return b

def cloudy():
    b = ""
    for x, y, s in ((250, 120, 1.4), (900, 80, 1.1), (1380, 150, 1.5)):
        b += g(ell(0, 0, 150, 30, "#fffaf0") + ell(-60, -22, 80, 34, "#fffaf0") + ell(30, -34, 90, 40, "#fffaf0"), x, y, s, 1, op(.8))
    return b

def porfiry_office():
    b = wall("#8f9a84", "#78846c", "#4a3a2a", 700) + ceiling("#3e463a", 60)
    b += window(1150, 140, 260, 360, ("#c4ccd0", "#e4e4dc"), False, curtain="#5a6a58", garden=False)
    b += g(rect(-170, -400, 340, 400, "#4a3626") + "".join(rect(-150 + (i % 2) * 150, -380 + (i // 2) * 120, 130, 100, "#6a5238", 4) for i in range(6)) + "".join(rect(-140 + (i % 2) * 150 + 12 * (i % 3), -366 + (i // 2) * 120, 20, 60, c) for i, c in enumerate(["#8a5a3a", "#5a6a7a", "#7a4a4a", "#9a8a5a", "#4a5a4a", "#6a4a6a"])), 220, 720, 1.0)
    b += rect(560, 540, 520, 24, "#5a3a24", 4) + rect(580, 564, 22, 160, "#4a2e1c") + rect(1040, 564, 22, 160, "#4a2e1c") + rect(600, 520, 160, 20, "#efe9dc", 2) + rect(780, 516, 120, 24, "#d8cfae", 2)
    b += sofa_(1280, 790, 300, "#4a3a2a") if False else ""
    b += chair_(1330, 790, 1.5, "#4a2e1c", -1)
    # the broken tea glass and the little round table overturned
    b += ell(720, 790, 80, 14, "#00000040") + path("M690 780 l14 -12 l8 16 Z M730 790 l20 -8 l6 12 Z M760 774 l12 -14 l10 14 Z", "#e8eef0", None, 0, op(.85)) + circ(1000, 790, 0, "#000")
    b += g(ell(0, 0, 70, 12, "#5a3a24") + rect(-6, -80, 12, 80, "#4a2e1c") + ell(0, -80, 70, 10, "#6a4a30"), 440, 810, 1.0, 1, 'transform="rotate(0)"') if False else ""
    b += porfiry(820, 810, 1.7, 1, arm=[(14, 62), (70, 70)], arm2=[(0, 70), (60, 52)])
    b += rodion(1070, 810, 1.7, -1, arm=[(20, 20), (-12, -50)], arm2=[(-8, 62), (4, 112)], tilt=5)
    b += razumihin(430, 840, 1.75, 1, arm=[(30, 10), (140, -40)], arm2=[(14, 60), (60, 70)])
    return b

def gateway():
    b = street_sky("#cfd6d8", "#efe9d8", 560)
    b += rect(0, 0, W, H, "#e4dfce") + vgrad(560, 160, 480, 700, "#d6dad6", "#c3b99c")
    b += facade(1020, 120, 600, 520, "#cdbd8a", "#6a6a74", 0, 2, 4, 6, "#6a5a50") + rect(1000, 90, 40, 700, "#bfae78")
    b += cobbles(700, 8, "#a49c8a", "#6c6658")
    # the dark archway frame with the yard behind us
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z M300 900 L300 360 C300 120 1300 120 1300 360 L1300 900 Z", "#3a322a", None, 0, 'fill-rule="evenodd"')
    b += path("M300 900 L300 360 C300 120 1300 120 1300 360 L1300 900", "none", "#7a5a3c", 10)
    b += rect(0, 860, W, 40, "#2a2218") + rect(0, 0, W, 60, "#2a2218", 0, op(.4))
    # the porter's little door on the left inside the arch
    b += rect(30, 340, 230, 520, "#4a3626") + rect(52, 370, 186, 440, "#2a2018") + rect(70, 390, 150, 180, "#6a5a3c") + glow(145, 480, 160, "#ffc873", .4)
    b += peasant(210, 870, 1.7, 1, arm=[(30, 20), (130, -60)], arm2=[(0, 60), (10, 108)])
    b += rodion(700, 880, 1.8, 1, arm=[(10, 62), (14, 112)], arm2=[(-8, 62), (4, 112)], tilt=4)
    b += man(1130, 760, 1.15, 1, coat="#5a5248", trousers="#2a2622", hair="#3a2a20", style="short", wide=1.5, tall=.8, arm=[(10, 60), (14, 106)], arm2=[(-6, 62), (0, 108)])
    return b


ITEMS = [
    dict(name="p3_garret_arrival", fn=garret_arrival, part="3.I", para=1, alt="In the yellow-papered garret Raskolnikov sits on the sofa, holding his mother's hand, while Dounia and Razumihin stand close by.",
         fig={"caption": "The mother and sister arrive", "caption_ru": "Мать и сестра приехали"}, art_part=True),
    dict(name="p3_night_street", fn=night_street, part="3.I", para=72, alt="At night under street lamps the big, excited Razumihin and the fair young doctor Zossimov walk away from the house, arguing.",
         fig={"caption": "Night, after the visit", "caption_ru": "Ночью, после визита"}),
    dict(name="p3_razumihin_morning", fn=razumihin_morning, part="3.II", para=1, alt="In the morning light Razumihin stands in shirt sleeves in his small room by the wash-stand, ashamed of the day before.",
         fig={"caption": "Razumihin wakes ashamed", "caption_ru": "Разумихин проснулся пристыженный"}),
    dict(name="p3_garret_crowd", fn=garret_crowd, part="3.III", para=1, alt="The crowded garret by day: Raskolnikov washed and combed on the sofa, Zossimov, the mother and Dounia seated, Razumihin and Nastasya at the door.",
         fig={"caption": "A crowded little room", "caption_ru": "Тесная каморка"}),
    dict(name="p3_letter", fn=letter_study, part="3.III", para=114, alt="By candlelight a sheet of Luzhin's letter lies on the table, a ring-sealed envelope beside it, two women's hands reaching for it.",
         fig={"caption": "Luzhin's letter", "caption_ru": "Письмо Лужина"}),
    dict(name="p3_sonia_doorway", fn=sonia_doorway, part="3.IV", para=1, alt="Timid Sonia in her green shawl stands in the open doorway of the garret while Raskolnikov rises and his mother and sister sit on the sofa.",
         fig={"caption": "Sonia at the door", "caption_ru": "Соня на пороге"}),
    dict(name="p3_canal_following", fn=canal_following, part="3.IV", para=88, alt="On a bright canal embankment Sonia walks lost in thought, and a well-dressed gentleman with a cane follows a few steps behind her.",
         fig={"caption": "Someone follows Sonia", "caption_ru": "За Соней кто-то идёт"}),
    dict(name="p3_porfiry_office", fn=porfiry_office, part="3.V", para=1, alt="In Porfiry's pale green study Porfiry stands in the middle, Raskolnikov laughs, and the crimson Razumihin has knocked a tea-glass to the floor.",
         fig={"caption": "At Porfiry Petrovitch's", "caption_ru": "У Порфирия Петровича"}),
    dict(name="p3_gateway", fn=gateway, part="3.VI", para=31, alt="Raskolnikov stands under the dark archway while the porter points him out to a stooped man in a long coat, who walks silently away into the street.",
         fig={"caption": "The man at the gate", "caption_ru": "Человек у ворот"}),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
        print("wrote", it["name"])
    json.dump(meta, open("art_meta_p3.json", "w"), ensure_ascii=False, indent=1)
