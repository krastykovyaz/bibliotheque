#!/usr/bin/env python3
"""Illustrations (1600x900) and covers (3000x3000) of Evenings on a Farm near Dikanka, as SVG. The drawing helpers are those of The Night Before Christmas
(../night-before-christmas/make_art_nbc.py), so that the two Dikanka books look like one world. Original scenes, no copies of paintings.
Run in this folder with PYTHONDONTWRITEBYTECODE=1: writes art/*.svg."""
import os, sys, random, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "night-before-christmas"))
from make_art_nbc import (svg, sky, stars, win, moon, glow, flakes, ground, hut, fir, witch, devil, sack, cossack, woman, stove, icon_corner, room, bench,
                          church, table, candle, person, SNOW, SNOW2, MOON, INK, GOLD, RED, PAPER, WOOD, DWOOD, LEAF)
R = random.Random


def E(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {e}/>'
def C(x, y, r, f, e=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def B(x, y, w, h, f, e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'
def P(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'


def land(y, col, amp=30): return P(f"M0 {y} Q400 {y-amp} 800 {y} T1600 {y} L1600 900 L0 900 Z", col)
def cloud(x, y, s=1.0, col="#f6f2e8"): return f'<g transform="translate({x} {y}) scale({s})" opacity=".85">' + E(0, 0, 90, 28, col) + E(-30, -18, 50, 30, col) + E(34, -14, 40, 24, col) + "</g>"


def sunflower(x, y, h=200):
    s = P(f"M{x} {y} q-6 -{h//2} 0 -{h}", s="#4a6a2a", w=9) + E(x - 24, y - h * .45, 26, 12, "#5c7a34") + E(x + 24, y - h * .65, 24, 11, "#5c7a34")
    s += "".join(E(x + 30 * math.cos(a), y - h + 30 * math.sin(a), 15, 9, "#f0c02c", f'transform="rotate({math.degrees(a):.0f} {x+30*math.cos(a):.0f} {y-h+30*math.sin(a):.0f})"') for a in [k * math.pi / 6 for k in range(12)])
    return s + C(x, y - h, 22, "#5a3a1a")


def tree(x, y, h=300, col="#2f5236"):
    return B(x - 14, y - h * .5, 28, h * .5, "#4a3022") + "".join(C(x + dx * h, y - h * .62 + dy * h, h * rr, col) for dx, dy, rr in ((-.18, .04, .2), (.18, .06, .2), (0, -.14, .25), (0, .08, .22)))


def willow(x, y, h=420, col="#1f3a34"):
    s = P(f"M{x} {y} q-30 -{h*.4:.0f} 10 -{h*.75:.0f}", s="#241a18", w=36)
    s += E(x + 10, y - h * .8, h * .34, h * .2, col)
    for k in range(-7, 8): s += P(f"M{x+k*h*.045:.0f} {y-h*.82:.0f} q{k*6} {h*.1:.0f} {k*9} {h*(.5+.02*(k%3)):.0f}", s=col, w=9)
    return s


def ox(x, y, s=1.0, col="#b9a58a"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + E(0, -80, 105, 55, col) + "".join(B(dx, -45, 20, 45, col) for dx in (-85, -45, 35, 70))
            + E(120, -100, 38, 34, col) + E(146, -86, 18, 14, "#8a7660") + C(128, -108, 5, INK) + P("M108 -128 q-20 -36 8 -50 M134 -130 q30 -26 14 -52", s="#efe7d6", w=9) + P("M-104 -96 q-30 20 -24 70", s=col, w=8) + "</g>")


def wheel(x, y, r=60):
    return C(x, y, r, "none", 'stroke="#4a3022" stroke-width="14"') + "".join(P(f"M{x} {y} L{x+r*math.cos(k*math.pi/4):.0f} {y+r*math.sin(k*math.pi/4):.0f}", s="#4a3022", w=7) for k in range(8)) + C(x, y, 12, "#2a1c14")


def cart(x, y):
    return (P(f"M{x-170} {y-170} L{x+170} {y-170} L{x+140} {y-80} L{x-140} {y-80} Z", "#7a5232") + "".join(B(x - 140 + k * 56, y - 168, 8, 86, "#5a3a22") for k in range(6))
            + P(f"M{x+150} {y-90} L{x+330} {y-80}", s="#5a3a22", w=12) + wheel(x - 100, y - 58) + wheel(x + 100, y - 58))


def pot(x, y, r=34, col="#a8603a"): return E(x, y - r, r, r * .9, col) + B(x - r * .55, y - r * 2.05, r * 1.1, r * .3, "#8a4a2a") + P(f"M{x-r*.8} {y-r} q{r*.8} {r*.3} {r*1.6} 0", s="#e8c890", w=4)
def melon(x, y, r=34): return E(x, y - r * .7, r, r * .75, "#3f6a30") + "".join(P(f"M{x+k*r*.4:.0f} {y-r*1.4:.0f} q{k*6} {r*.7:.0f} 0 {r*1.4:.0f}", s="#8fb050", w=4) for k in (-1, 0, 1))


def horse(x, y, s=1.0, flip=1, col="#2a2024", rider=None):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + E(0, -110, 90, 42, col)
    g += "".join(P(f"M{a} -90 L{b} -45 L{c} 0", s=col, w=15) for a, b, c in ((-60, -82, -70), (-35, -20, -38), (45, 70, 52), (68, 100, 104)))
    g += P("M62 -130 L112 -200 L146 -186 L150 -168 L120 -168 L92 -100 Z", col) + P("M112 -200 l4 -22 l14 20 Z", col) + P("M110 -196 Q80 -170 60 -130", s=INK, w=16) + P("M-84 -125 q-60 0 -76 62", s=col, w=18)
    if rider: g += P("M-20 -140 L-16 -220 Q4 -240 24 -220 L28 -140 Z", rider) + C(6, -256, 24, "#d9b49a") + E(6, -276, 27, 15, "#1a1410") + P("M-4 -146 L40 -100 L30 -60", s="#2a1c14", w=20)
    return g + "</g>"


def water(y, col="#1c3a5c", shine=MOON, x=800, seed=3):
    r = R(seed)
    return B(0, y, 1600, 900 - y, col) + "".join(B(x - 90 + r.randint(-60, 60), y + 16 + k * 26, r.randint(60, 180), 5, shine, 'opacity=".4"') for k in range((900 - y) // 26))


def mermaid(x, y, s=1.0, a=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{a}">' + P("M-30 -120 Q-70 -60 -54 10 L54 10 Q60 -60 30 -120 Z", "#dfe8f4") + C(0, -146, 26, "#eef2f8")
            + P("M-28 -152 Q0 -196 28 -152 Q46 -100 40 -60 Q22 -110 18 -142 Q0 -160 -18 -142 Q-22 -100 -42 -56 Q-48 -110 -28 -152 Z", "#3a4a44") + E(0, -176, 30, 8, "#6a9a7a") + "</g>")


def pig(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + P("M-66 -30 L-78 -100 L-24 -62 Z M66 -30 L78 -100 L24 -62 Z", "#a86a70") + C(0, 0, 68, "#c8848a")
            + E(0, 22, 38, 28, "#d89aa0") + E(-13, 22, 7, 11, "#5a2a30") + E(13, 22, 7, 11, "#5a2a30") + C(-28, -18, 10, "#f6d34a") + C(28, -18, 10, "#f6d34a") + C(-28, -18, 4, INK) + C(28, -18, 4, INK) + "</g>")


def fiddler(x, y, s=1.0, col="#1a1418"):
    return cossack(x, y, s, col) + f'<g transform="translate({x} {y}) scale({s}) rotate(-20 26 -82)">' + E(30, -82, 24, 13, "#a8622a") + B(48, -86, 40, 7, "#5a3a22") + P("M10 -104 L56 -60", s=PAPER, w=3) + "</g>"


def dancer(x, y, s=1.0, col="#8a2a2a"):
    g = f'<g transform="translate({x} {y}) scale({s})">' + P("M-6 -34 L-56 4 M6 -34 L50 -10 L62 -42", s="#2a3a6a", w=17) + P("M-22 -104 Q0 -116 22 -104 L22 -30 L-22 -30 Z", col)
    g += P("M-16 -96 L-54 -70 L-34 -40 M16 -96 L56 -122 L70 -154", s=col, w=12) + C(0, -126, 16, "#d9b49a") + E(0, -144, 21, 12, "#1a1410") + B(-24, -40, 48, 9, GOLD)
    return g + "</g>"


def day(top="#8ec0e8", low="#f4e6b8"): return sky(top, low)


# ------------------------------------------------------------ Preface I
def beekeeper_evening():
    d, b = room("#2a1c14", "#44301e")
    b += win(140, 150, 240, 290, False) + moon(220, 220, 30, False) + icon_corner(1350, 130) + stove(1060, 660, 330, 300, True) + glow(720, 480, 620, .3)
    for x, c in ((430, "#3a2a50"), (650, "#1a1418"), (880, "#4a2a22")): b += cossack(x, 690, 2.0, c)
    b += woman(1180, 720, 2.1, "#2a3a4a", RED) + table(640, 280, 1020) + candle(760, 640, 90) + pot(540, 640, 40) + melon(900, 640, 44) + melon(980, 640, 32) + pot(640, 640, 28, "#8a6a3a")
    return svg(b, d)


# ------------------------------------------------------------ The Fair at Sorotchintsy
def fair_road():
    d, b = day(); b += C(1300, 170, 80, "#fff0b0") + glow(1300, 170, 340, .2) + cloud(400, 180, 1.3) + cloud(900, 130, .8)
    b += land(520, "#a8b860") + land(640, "#c8a860", 16) + P("M0 760 Q700 700 1600 800 L1600 900 L0 900 Z", "#b8946a")
    b += tree(150, 640, 300) + tree(1480, 600, 260, "#3a6a3a") + "".join(sunflower(x, 740, h) for x, h in ((1330, 190), (1400, 240), (60, 200)))
    b += ox(930, 790, 1.35) + cart(520, 790) + woman(500, 600, 1.7, "#2a6a5a", RED, True) + pot(380, 622, 36) + pot(640, 622, 30) + cossack(250, 790, 1.8, "#e8e0d0", hat="#4a3a2a")
    return svg(b, d)


def fair_booths():
    d, b = day("#90bce0", "#f6dca8"); b += cloud(800, 120) + land(600, "#c0a070", 14)
    for x, c in ((120, "#b8402e"), (560, "#e8d8a8"), (1000, "#3a6a8a")):
        b += B(x + 20, 370, 14, 320, "#5a3a22") + B(x + 366, 370, 14, 320, "#5a3a22") + P(f"M{x} 390 L{x+200} 250 L{x+400} 390 Z", c) + B(x, 388, 400, 22, "#7a5232") + B(x + 10, 610, 380, 24, WOOD)
    b += "".join(pot(x, 610, r) for x, r in ((200, 40), (290, 28), (370, 34))) + "".join(melon(x, 610, r) for x, r in ((640, 44), (730, 36), (830, 48))) + "".join(P(f"M{x} 420 q20 60 0 120", s=c, w=12) for x, c in ((1080, RED), (1120, GOLD), (1160, "#3a6a3a"), (1200, RED), (1240, GOLD)))
    b += cossack(440, 800, 2.0, "#e8e0d0") + woman(1010, 800, 2.0, "#6a2a3a", GOLD, True) + cossack(1420, 790, 1.8, "#2a3a6a") + ox(160, 870, .9, "#8a6a4a") + horse(1240, 860, .85, -1, "#6a4a32")
    return svg(b, d)


def red_jacket():
    d, b = room("#1c120e", "#3a2418")
    b += B(960, 140, 420, 340, "#0c1230") + moon(1290, 210, 30, False) + B(960, 140, 420, 340, "none", 'stroke="#5a3a22" stroke-width="18"') + pig(1140, 320, 1.6)
    b += glow(560, 500, 520, .3) + cossack(300, 700, 2.1, "#2a2024") + woman(520, 720, 2.0, "#4a2a3a", RED) + cossack(700, 690, 1.9, "#e8e0d0")
    b += P("M760 560 q60 -30 130 0 l30 130 q-90 30 -190 0 Z", "#c42e1e") + table(660, 200, 920) + candle(440, 660, 80) + pot(620, 660, 32)
    return svg(b, d)


def wedding_dance():
    d, b = sky("#3a3a6a", "#e8a060"); b += C(1330, 560, 90, "#f6d98a") + land(640, "#4a5a30") + hut(60, 690, 420, 190, True) + hut(1140, 700, 380, 170, True) + tree(580, 660, 280) + glow(800, 640, 560, .22)
    b += fiddler(330, 800, 2.0) + dancer(650, 790, 2.2) + woman(920, 790, 2.2, "#2a4a6a", RED, True) + dancer(1180, 800, 1.9, "#2a5a3a") + "".join(sunflower(x, 860, 220) for x in (80, 160, 1500))
    return svg(b, d)


# ------------------------------------------------------------ St John's Eve
def pidorka():
    r = R(31); d, b = sky("#141c3c", "#4a5a8a"); b += stars(r, 70, 1600, 340) + moon(1340, 150, 44) + ground(640) + hut(880, 720, 500, 220, True, smoke=True) + fir(1500, 730, 320) + church(330, 660, .8, False)
    b += woman(620, 790, 2.4, "#6a2a3a", RED, True) + cossack(780, 790, 2.5, "#1a1418") + flakes(r, 60, op=.6)
    return svg(b, d)


def fern_flower():
    r = R(32); d, b = sky("#03050f", "#0c1a1c"); b += stars(r, 20, 1600, 200)
    b += "".join(fir(x, 720 + r.randint(-30, 40), r.randint(360, 620)) for x in (40, 190, 330, 1230, 1380, 1530)) + B(0, 720, 1600, 180, "#0a120c")
    for k in range(-5, 6): b += P(f"M800 760 q{k*40} -{220-abs(k)*14} {k*95} -{150-abs(k)*16}", s="#2f5a30", w=14)
    b += glow(800, 520, 420, .34, "#ff6a30") + P("M800 760 q-10 -130 0 -230", s="#4a6a2a", w=10) + "".join(E(800 + 36 * math.cos(a), 520 + 36 * math.sin(a), 34, 18, "#e83a1e", f'transform="rotate({math.degrees(a):.0f} {800+36*math.cos(a):.0f} {520+36*math.sin(a):.0f})"') for a in [k * math.pi / 3 for k in range(6)]) + C(800, 520, 18, "#ffd84a")
    b += cossack(500, 820, 2.3, "#2a2430") + "".join(C(x, y, 6, "#f6d34a") + C(x + 24, y, 6, "#f6d34a") for x, y in ((150, 430), (1330, 380), (1180, 620), (320, 650)))
    return svg(b, d)


# ------------------------------------------------------------ A May Night
def serenade():
    r = R(41); d, b = sky("#0c1436", "#34508a"); b += stars(r, 110, 1600, 420) + moon(1260, 160, 62) + land(650, "#14242a") + hut(820, 740, 560, 240, True, door=False, snow=False) + willow(1480, 760, 440)
    b += "".join(tree(x, 720, h, "#c8dcc8") for x, h in ((170, 320), (380, 250))) + "".join(C(r.randint(60, 480), r.randint(440, 620), 6, "#fff") for _ in range(60))
    b += cossack(620, 800, 2.3, "#14121c") + f'<g transform="translate(690 620) rotate(-25)">' + E(0, 0, 56, 40, "#a8622a") + B(40, -8, 120, 14, "#5a3a22") + C(0, 0, 13, "#3a2418") + "</g>"
    b += woman(1010, 760, 2.0, "#8a2a3a", RED, True)
    return svg(b, d)


def head_hut():
    d, b = room("#241a12", "#40301e")
    b += win(150, 150, 240, 290, False) + icon_corner(1330, 140) + stove(60, 660, 0, 0, False) + glow(800, 470, 640, .32) + bench(1060, 420, 690)
    b += cossack(560, 690, 2.4, "#2a2430") + cossack(830, 690, 2.0, "#4a2a22") + cossack(1080, 690, 2.0, "#e8e0d0") + woman(1350, 730, 2.0, "#2a4a3a", "#e8e0d0")
    b += table(630, 360, 1240) + candle(700, 630, 90) + pot(930, 630, 46) + "".join(E(x, 620, 30, 12, "#e8d8b0") for x in (500, 570, 1060, 1130))
    return svg(b, d)


def mermaid_pond():
    r = R(43); d, b = sky("#0a1234", "#2a4478"); b += stars(r, 90, 1600, 360) + moon(820, 150, 58) + land(520, "#10222c", 46)
    b += B(1040, 340, 300, 190, "#dfe4ee") + P("M1020 340 L1190 250 L1360 340 Z", "#2a2a3a") + "".join(win(1070 + k * 90, 390, 44, 70, k == 1) for k in range(3))
    b += water(560, x=820) + willow(130, 720, 520) + mermaid(560, 720, 1.5) + mermaid(1120, 680, .9, .75) + mermaid(1340, 710, .8, .55) + cossack(300, 800, 2.1, "#14121c")
    return svg(b, d)


# ------------------------------------------------------------ The Lost Letter
def night_tavern():
    r = R(51); d, b = sky("#080c20", "#242c50"); b += stars(r, 50, 1600, 300) + land(640, "#171c22") + hut(900, 720, 520, 210, True, snow=False) + tree(1500, 700, 340, "#14241c") + tree(80, 700, 420, "#14241c")
    b += cart(330, 790) + horse(720, 810, 1.2, 1, "#5a3a28") + cossack(560, 800, 2.1, "#8a2a2a") + glow(1040, 640, 320, .26)
    return svg(b, d)


def cards_in_hell():
    d, b = sky("#1a0606", "#7a2410")
    b += "".join(P(f"M{x} 900 q-60 -180 20 -300 q-10 110 50 140 q10 -110 70 -170 q-20 130 50 190 q40 60 0 140 Z", c, e='opacity=".75"') for x, c in ((40, "#e8742e"), (1330, "#e8742e"), (240, "#c43a1e"), (1180, "#c43a1e")))
    b += glow(800, 520, 620, .26) + devil(420, 560, 1.7, 1) + devil(1180, 560, 1.7, -1) + pig(820, 260, .9) + cossack(800, 700, 2.4, "#2a3a6a")
    b += table(640, 440, 1160) + "".join(B(x, 596, 40, 56, PAPER, f'rx="5" transform="rotate({a} {x+20} {624})"') + C(x + 20, 624, 9, c, f'transform="rotate({a} {x+20} {624})"') for x, a, c in ((600, -18, RED), (680, -6, INK), (760, 4, RED), (840, 14, INK), (920, 24, RED)))
    return svg(b, d)


# ------------------------------------------------------------ Preface II
def apiary_winter():
    r = R(61); d, b = sky("#4a5a84", "#e0c8b8"); b += C(1280, 520, 70, "#f6d98a") + ground(640) + hut(860, 720, 460, 200, True, smoke=True) + fir(1450, 730, 360) + tree(240, 690, 330, "#dfe6f4")
    b += "".join(P(f"M{x} {y} q6 -100 50 -100 q44 0 50 100 Z", "#c89a4a") + P(f"M{x+14} {y-72} h72 M{x+6} {y-42} h88", s="#8a6a2a", w=6) + E(x + 50, y - 100, 40, 12, SNOW) for x, y in ((110, 780), (260, 800), (420, 780)))
    b += cossack(680, 790, 2.3, "#6a4a32", hat="#3a2a1c") + flakes(r, 70, op=.7)
    return svg(b, d)


# ------------------------------------------------------------ A Terrible Revenge
def dnieper():
    r = R(71); d, b = sky("#0c1030", "#46486e"); b += stars(r, 80, 1600, 300) + moon(1150, 170, 56)
    b += P("M0 520 L180 250 L360 470 L520 320 L760 540 L1000 420 L1220 540 L1400 280 L1600 500 L1600 620 L0 620 Z", "#14182a") + water(580, "#203a5c", x=1100)
    b += P("M360 700 Q640 790 930 700 L870 750 Q640 800 430 750 Z", "#2a1c14")
    for x, c in ((500, "#8a2a2a"), (780, "#1a1418")): b += cossack(x, 722, 1.0, c)
    b += woman(640, 716, 1.05, "#5a3a6a", "#e8e0d0") + P("M500 650 L420 790 M780 650 L880 790", s="#5a3a22", w=9)
    return svg(b, d)


def wedding_icons():
    d, b = room("#3a2418", "#6a4228", 640)
    b += icon_corner(745, 90) + glow(800, 380, 640, .3) + church(1330, 640, .0001) + win(150, 160, 220, 270, True) + win(1230, 160, 220, 270, True)
    b += cossack(800, 740, 2.4, "#2a3a6a") + B(726, 470, 44, 62, "#c8a24a", 'stroke="#3a2a22" stroke-width="6"') + B(832, 470, 44, 62, "#c8a24a", 'stroke="#3a2a22" stroke-width="6"')
    b += cossack(520, 760, 2.2, "#8a2a2a") + woman(630, 770, 2.1, "#e8e0d0", RED, True) + fiddler(260, 780, 2.0) + woman(1120, 770, 2.1, "#2a5a4a", RED, True)
    g = f'<g transform="translate(1390 790) scale(2.2)">' + P("M-24 -100 Q0 -116 24 -100 L30 14 L-30 14 Z", "#14101a") + C(0, -122, 16, "#9aa078") + P("M4 -122 q30 6 34 22 q-22 -4 -36 -10 Z", "#7a805a") + P("M-22 -126 Q0 -170 26 -126 Z", "#14101a") + C(7, -126, 3, "#f6d34a") + "</g>"
    return svg(b + g, d)


def wizard_castle():
    d, b = sky("#10101e", "#3a2a4a"); b += moon(230, 160, 40) + land(660, "#141018")
    b += P("M860 660 L860 260 L930 200 L1000 260 L1000 420 L1180 420 L1180 160 L1250 90 L1320 160 L1320 660 Z", "#1c1826") + "".join(B(x, y, 34, 56, "#9adcb0", 'rx="16"') for x, y in ((912, 300), (1233, 230), (1060, 500), (1233, 400)))
    b += glow(560, 500, 460, .3, "#9adcb0") + P("M500 820 L520 520 Q560 480 600 520 L640 820 Z", "#2a1c3a") + C(560, 470, 40, "#c8c8a0") + P("M520 446 L560 300 L604 446 Z", "#1a1428") + P("M540 486 q20 70 40 0", "#dcdcd0") + P("M600 560 L700 470", s="#2a1c3a", w=30)
    b += E(730, 460, 46, 16, "#5a5048") + mermaid(760, 450, 1.0, .5) + willow(130, 800, 400, "#14201c")
    return svg(b, d)


def carpathian_rider():
    d, b = sky("#232046", "#d8906a")
    b += P("M0 640 L220 340 L420 560 L640 260 L800 420 L800 900 L0 900 Z", "#3a3458") + P("M560 900 L800 420 L1040 190 L1180 360 L1360 300 L1600 560 L1600 900 Z", "#1c1830")
    b += P("M960 268 L1040 190 L1110 276 L1060 260 L1030 292 Z", SNOW) + P("M170 408 L220 340 L278 408 L236 394 L214 424 Z", SNOW) + glow(1040, 120, 320, .2)
    b += horse(1030, 200, .82, 1, "#0c0a14", rider="#0c0a14") + P("M0 780 Q400 720 800 790 T1600 760 L1600 900 L0 900 Z", "#0e0c18")
    return svg(b, d)


# ------------------------------------------------------------ Shponka
def road_home():
    d, b = day("#a0c4e4", "#f0e4c0"); b += cloud(300, 160) + cloud(1100, 200, 1.2) + land(560, "#b0a860") + land(690, "#c8b070", 10) + tree(160, 600, 240) + "".join(B(x, 560, 5, 60, "#8a8040") for x in range(20, 1600, 46))
    b += P("M560 480 q170 -90 340 0 l-10 90 l-320 0 Z", "#3a4a3a") + B(540, 560, 380, 110, "#5a3a2a", 'rx="24"') + cossack(720, 600, 1.3, "#4a5a3a") + wheel(600, 700, 66) + wheel(880, 700, 66) + P("M920 620 L1100 640", s="#4a3022", w=10)
    b += horse(1190, 770, 1.15, 1, "#6a4a32") + cossack(495, 610, 1.1, "#2a2a3a")
    return svg(b, d)


def dinner():
    d, b = room("#4a4a34", "#6a6448", 650)
    b += win(170, 150, 240, 290, True) + win(1190, 150, 240, 290, True) + B(720, 170, 170, 210, "#8a6a3a") + B(736, 186, 138, 178, "#3a4a3a") + glow(800, 500, 640, .2)
    b += woman(390, 700, 2.2, "#3a3a4a", "#e8e0d0") + woman(640, 700, 1.9, "#7a9ab8", "#e2b45c") + cossack(900, 700, 2.5, "#4a2a22") + cossack(1180, 700, 2.1, "#2a3a5a") + B(180, 620, 1240, 34, "#efe9dc") + B(200, 654, 1200, 120, "#e0d8c8")
    b += E(800, 600, 110, 36, "#b8743a") + P("M880 586 q50 -20 40 -50", s="#b8743a", w=16) + pot(520, 620, 34, "#8a9ab0") + melon(1070, 620, 38) + "".join(E(x, 614, 44, 9, "#f4efe4") for x in (330, 660, 960, 1270))
    return svg(b, d)


def wife_dream():
    d, b = sky("#2a2250", "#8a6a9a"); b += stars(R(83), 60, 1600, 500) + moon(1360, 140, 40)
    for x, y, s in ((420, 420, 1.6), (900, 300, 1.0), (1260, 500, 1.2), (700, 640, .9)):
        b += glow(x, y - 100 * s, 200 * s, .12) + woman(x, y, s, "#4a3a6a", "#e8e0d0") + P(f"M{x+10*s} {y-124*s} l{34*s} {6*s} l-{34*s} {8*s} Z", "#e8922e")
    b += cossack(330, 830, 2.4, "#e8e0d0", hat="#d8d0c0") + P("M420 560 q80 -40 90 -120 M1130 760 q90 -30 100 -140", s=PAPER, w=5, e='opacity=".4" stroke-dasharray="4 16"') + B(1010, 690, 380, 140, "#6a3a4a", 'rx="20"') + B(1020, 670, 120, 50, PAPER, 'rx="20"')
    return svg(b, d)


# ------------------------------------------------------------ A Place Bewitched
def melon_field():
    d, b = day("#8cc0e4", "#f8e4ac"); b += C(1330, 160, 70, "#fff0b0") + cloud(500, 150) + land(540, "#a8a850") + land(640, "#8a9a48", 18)
    b += P("M1040 660 L1180 450 L1340 660 Z", "#c8a250") + P("M1140 660 L1180 520 L1230 660 Z", "#5a3a22") + cart(280, 620)
    r = R(91); b += "".join(melon(r.randint(40, 1560), r.randint(720, 880), r.randint(26, 46)) for _ in range(34)) + dancer(760, 790, 2.5, "#e8e0d0") + cossack(530, 700, 1.3, "#2a3a6a") + cossack(940, 700, 1.3, "#8a2a2a")
    return svg(b, d)


def cauldron():
    r = R(92); d, b = sky("#05060f", "#1a2030"); b += stars(r, 26, 1600, 220) + moon(1380, 120, 26) + land(660, "#141a14", 50)
    b += tree(160, 700, 420, "#0c1410") + P("M1180 700 q20 -130 90 -150 q70 20 90 150 Z", "#2a2c34") + glow(820, 720, 340, .34, "#e8c050")
    b += P("M660 700 q10 130 160 130 q150 0 160 -130 Z", "#3a3438") + E(820, 700, 164, 30, "#5a5258") + "".join(C(r.randint(690, 950), r.randint(672, 708), 16, "#f0c030") for _ in range(26))
    b += cossack(520, 820, 2.3, "#4a3a32") + P("M560 640 L660 800", s="#8a6a3a", w=12) + pig(1220, 340, .9) + devil(280, 380, .9, 1) + P("M1000 260 q50 -50 100 0 q-30 -6 -50 14 q-20 -20 -50 -14 Z", INK)
    return svg(b, d)


# ------------------------------------------------------------ covers
def cover(ru=False):
    r = R(8); d, b = sky("#0a0f2e", "#33406e", 3000, 3000)
    b += stars(r, 220, 3000, 1900) + moon(2400, 1330, 170) + P("M0 2330 Q700 2200 1500 2300 T3000 2260 L3000 3000 L0 3000 Z", "#12242c")
    b += hut(280, 2560, 760, 330, True, snow=False) + hut(1700, 2480, 860, 370, True, snow=False) + f'<g transform="translate(1380 1700) scale(2.9)">{witch(0, 0, 1, -14)}</g>'
    b += willow(2780, 2760, 900) + "".join(sunflower(x, y, h) for x, y, h in ((160, 2900, 420), (330, 2950, 360), (1200, 2860, 420), (1380, 2920, 330), (2500, 2900, 300)))
    b += cossack(1600, 2860, 2.8, "#14121c") + woman(1860, 2860, 2.7, "#8a2a3a", RED, True)
    author = "НИКОЛАЙ ГОГОЛЬ" if ru else "NIKOLAI GOGOL"
    lines = ("Вечера", "на хуторе", "близ Диканьки") if ru else ("Evenings", "on a Farm", "near Dikanka")
    b += f'<g text-anchor="middle" font-family="Georgia, serif"><text x="1500" y="290" font-size="92" letter-spacing="30" fill="#e3c27a">{author}</text>'
    b += "".join(f'<text x="1500" y="{600+k*270}" font-weight="bold" font-size="250" fill="{PAPER}">{t}</text>' for k, t in enumerate(lines))
    b += B(1200, 1240, 600, 8, "#e3c27a") + B(1330, 1270, 340, 5, "#e3c27a") + "</g>"
    return svg(b, d, 3000, 3000)


NAMES = """beekeeper_evening fair_road fair_booths red_jacket wedding_dance pidorka fern_flower serenade head_hut mermaid_pond night_tavern cards_in_hell
apiary_winter dnieper wedding_icons wizard_castle carpathian_rider road_home dinner wife_dream melon_field cauldron""".split()

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for i, n in enumerate(NAMES, 1):
        open(f"art/{i:02d}_{n}.svg", "w", encoding="utf-8").write(globals()[n]())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
    print(len(NAMES), "pictures + covers")
