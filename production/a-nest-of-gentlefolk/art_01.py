#!/usr/bin/env python3
"""art_01.py: pictures of block 01 (chapters I-VI) of A Nest of Gentlefolk. PICS = {picture name: function() -> svg body}."""
from artbase import *
import artlib, math


# ------------------------------------------------------------------ small helpers
def clip(inner, x, y, w, h):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def txt(x, y, s, size=28, fill="#3a2a1a", anchor="middle", style="italic", rot=0, e=""):
    return (f'<text x="{x}" y="{y}" font-family="Georgia, Times New Roman, serif" font-size="{size}" font-style="{style}" fill="{fill}" '
            f'text-anchor="{anchor}" transform="rotate({rot} {x} {y})" {e}>{s}</text>')


def rosy_sky(seed, h=600):
    r = R(seed)
    b = vgrad(0, 0, W, h, "#6f84be", "#f0b0a4", "#f8dcb0")
    for _ in range(9):
        cx, cy = r.uniform(0, W), r.uniform(60, h * .6)
        for _ in range(4):
            b += ell(cx + r.uniform(-70, 70), cy + r.uniform(-8, 8), r.uniform(50, 110), r.uniform(10, 20), r.choice(["#f4a4a8", "#f8c0b0", "#e890a0"]), op(".75"))
    return b


def garden_view(seed=5, time="day", fy=420):
    b = (rosy_sky(seed) if time == "rosy" else sky(time)) + hill(fy, "#6a7c5c", seed, 14) + grass(fy + 40, ("#5a7a44", "#2e4a28"), seed, 30)
    for i, x in enumerate((60, 330, 900, 1260, 1480)):
        b += tree(x, fy + 90 + (i % 2) * 40, 300 + (i % 3) * 60, seed=seed + i, leaf=("#3a5a30", "#4a6a38", "#2a4a28"))
    return b


def win_view(x, y, w, h, view, curtain="#a8506a", sill=True):
    b = rect(x - 16, y - 16, w + 32, h + 32, "#2a1a14", 4) + clip(view, x, y, w, h)
    if sill:
        b += rect(x - 30, y + h + 14, w + 60, 20, "#3a261c")
    if curtain:
        for fx, d in ((x - 14, 1), (x + w + 14, -1)):
            b += path(f"M{fx-d*34} {y-30} L{fx+d*w*.18:.0f} {y-30} C{fx+d*w*.14:.0f} {y+h*.4:.0f} {fx+d*6} {y+h*.55:.0f} {fx+d*w*.12:.0f} {y+h+90} L{fx-d*38} {y+h+90} Z", curtain)
        b += rect(x - 70, y - 48, w + 140, 18, GOLD, 6)
    return b


def door(x, y, w, h, col="#4a3024", lit=None):
    b = rect(x - 14, y - 14, w + 28, h + 14, "#2a1a14", 3)
    b += rect(x, y, w, h, lit or col)
    if lit:
        b += glow(x + w / 2, y + h * .6, w * 1.4, "#ffc873", .35)
    return b


def hat_straw(x, y, s, flip, tall=1.0):
    hx, hy = x + s * flip * 6, y + s * (-262 * tall - 40)
    return ell(hx, hy - 30 * s, 70 * s, 13 * s, "#d8c070") + path(f"M{hx-34*s:.0f} {hy-34*s:.0f} Q{hx:.0f} {hy-76*s:.0f} {hx+34*s:.0f} {hy-34*s:.0f} Z", "#d8c070") + rect(hx - 34 * s, hy - 40 * s, 68 * s, 7 * s, "#6a4a30")


def blush(x, y, s, flip, tall=1.0, o=.45):
    hx, hy = x + s * flip * 6, y + s * (-262 * tall - 40)
    return ell(hx, hy + 4 * s, 26 * s, 30 * s, "#d0302c", op(o))


def panel_room(col="#9a8e70", stripe="#8a7e60", fy=640, dark=0.0, seed=2):
    b = wall(col, stripe, "#3a251c", fy)
    if dark:
        b += rect(0, 0, W, H, "#0a0610", e=op(dark))
    return b


def sitting_marya(x, y, s=1.5, flip=1, **k):
    return marya(x, y, s, flip, sit=True, seat="#5a3a2a", **k)


def fan_cards(x, y, rot=0):
    out = ""
    for i, a in enumerate((-18, -6, 6, 18)):
        out += f'<g transform="translate({x} {y}) rotate({a+rot})">' + rect(-14, -50, 28, 50, "#f6f0e0", 3, 'stroke="#8a7a5a" stroke-width="2"') + circ(0, -30, 5, "#b02a2a" if i % 2 else INK) + "</g>"
    return out


# ------------------------------------------------------------------ I
def window_evening():
    b = panel_room("#a89c7c", "#988c6c", 700)
    b += win_view(420, 80, 760, 520, garden_view(101, "rosy", 400), "#a8506a")
    b += rect(0, 640, W, 22, "#00000030")
    b += g(rect(-34, -50, 68, 50, "#8a4a30", 5) + "".join(circ(dx, -70 - (dx % 3) * 4, 16, c) for dx, c in ((-20, "#d83a4a"), (0, "#e86a7a"), (22, "#d83a4a"))), 640, 612, 1.2)
    b += sitting_marya(300, 860, 1.55, 1, arm=[(20, 60), (48, 96)])
    b += marfa(1300, 860, 1.65, -1, sit=True, seat="#5a3a2a", arm=[(14, 60), (34, 100)], arm2=[(-6, 60), (26, 104)])
    # the half-knitted scarf and needles
    b += path("M1236 696 C1200 740 1210 800 1196 840 L1170 840 C1180 780 1170 730 1196 690 Z", "#7a5a8a") + line(1240, 696, 1180, 650, "#d8d0c0", 5) + line(1236, 700, 1176, 730, "#d8d0c0", 5)
    b += lamp(120, 700, .8, "#c8603c", halo=False)
    return b


def kalitin_house():
    b = vgrad(0, 0, W, 560, "#86b0dc", "#f4e4c0") + clouds(103, 4) + hill(500, "#9aa86a", 104, 20) + ryefield(500, 105, waves=True)
    # the garden running out to the fields: trees and a path
    b += grass(560, ("#6a8a48", "#3e5a30"), 106, 40) + path("M900 560 L960 560 L1300 900 L420 900 Z", "#cdbb90", e=op(".8"))
    b += house(560, 640, 1.55, "#e4d8b4", "#4a6a50", lit=False)
    for i, x in enumerate((1180, 1340, 1500, 1010)):
        b += tree(x, 600 + (i % 2) * 40, 300 + 40 * (i % 3), seed=107 + i)
    b += rect(0, 0, W, H, "#f8d880", e=op(".10"))
    b += kalitin(1000, 880, 1.45, -1, arm=[(30, 50), (70, 40)]) + marya(1180, 880, 1.45, -1, dress="#c48a9a", hair="#d8b078", arm=[(18, 60), (36, 104)])
    return b


def marya_young():
    b = panel_room("#b0a284", "#9e9070", 660)
    b += win_view(1000, 120, 340, 380, garden_view(110, "day", 330), "#a8506a")
    b += frame(150, 160, 190, 150, "#5a4a60") + rug(700, 830, 640, "#6a2a3a")
    b += sitting_marya(560, 860, 1.7, 1, arm=[(30, 60), (60, 72)], dress="#c48a9a", hair="#d8b078")
    b += g(rect(-34, -4, 68, 10, "#6a4a2a", 3) + path("M-30 -4 L0 -34 L30 -4 Z", "#f3eadb") + path("M-28 -4 L-2 -26 L-2 -4 Z", "#d8c8a8"), 640, 740, 1.2)
    b += kalitin(980, 860, 1.7, -1, arm=[(20, 60), (34, 96)], arm2=[(-6, 62), (-14, 110)])
    b += glow(300, 400, 420, "#ffe0a0", .2)
    return b


def marfa_portrait():
    b = panel_room("#8f8466", "#7e7458", 680, 0.1)
    b += win_view(760, 90, 560, 520, garden_view(111, "rosy", 400), "#8a4a5a")
    b += marfa(500, 880, 2.35, 1, sit=True, seat="#4a3020", arm=[(18, 62), (50, 98)], arm2=[(-6, 62), (36, 104)])
    b += line(560, 640, 640, 590, "#e8e0d0", 8) + line(560, 650, 650, 690, "#e8e0d0", 8)
    b += path("M520 700 C470 760 480 840 450 880 L360 880 C400 830 380 760 440 690 Z", "#8a6a9a")
    b += g(circ(0, 0, 36, "#a85a7a") + path("M-30 -10 Q0 -30 30 -10 M-30 10 Q0 -10 30 10", "none", "#d89ab0", 4), 1000 + 360, 835, 1.0)
    return b


def gedeon_street():
    view = (vgrad(0, 0, W, 520, "#7088c0", "#f2b4a4", "#f8dcb0") + clouds(112, 3, 60, 200, "#f4a4a8", .6) + rect(0, 380, W, 40, "#8a7a5a") +
            rect(0, 420, W, 200, "#b8a47a") + "".join(rect(x, 300, 240, 130, c) + path(f"M{x-14} 300 L{x+120} 230 L{x+254} 300 Z", "#7a4a3a") + rect(x + 40, 340, 40, 50, "#3a3a48") + rect(x + 150, 340, 40, 50, "#3a3a48")
                                                for x, c in ((60, "#d8c8a0"), (360, "#c8b890"), (1180, "#d4c4a0"))) + fence(700, 1100, 440))
    b = rect(0, 0, W, H, "#7a6a50") + clip(view, 0, 0, W, 680)
    b += gedeon(880, 640, 1.9, 1, arm=[(30, 60), (50, 70)], arm2=[(-14, 70), (-30, 110)])
    b += rect(0, 0, 90, 700, "#8a4a5a") + rect(W - 90, 0, 90, 700, "#8a4a5a") + rect(0, 660, W, 240, "#4a2e22") + rect(0, 650, W, 30, "#6a4a38")
    b += marfa(330, 1020, 2.5, 1, arm=[(30, 60), (100, 20)], arm2=[(-6, 60), (14, 100)]) + line(430, 560, 700, 440, "#e8e0d0", 8) + line(430, 560, 690, 500, "#e8e0d0", 8)
    b += marya(1330, 1020, 2.5, -1, arm=[(14, 60), (30, 10)], dress="#c48a9a", hair="#d8b078", arm2=[(-6, 60), (18, 100)])
    b += rect(0, 700, W, 200, "#4a2e22") + rect(0, 690, W, 20, "#6a4a38")
    return b


# ------------------------------------------------------------------ II
def drawing_wall(night=False, seed=3, rugcol="#5a2a3c"):
    return wallroom("#9a8e70", "#8a7e60", lit=night, night=night, seed=seed, rugcol=rugcol, wx=1160)


def gedeonovsky_visit():
    b = panel_room("#a49878", "#948868", 650)
    b += win_view(1100, 110, 300, 360, garden_view(120, "rosy", 340), "#a8506a")
    b += frame(150, 140, 210, 160, "#5a4a60") + frame(430, 160, 150, 120, "#4a5a50") + rug(780, 840, 760, "#5a2a3c")
    b += sofa(900, 760, 380, "#6a2e44") + marya(880, 770, 1.55, -1, sit=True, arm=[(20, 60), (52, 70)], dress="#c48a9a", hair="#d8b078")
    b += gedeon(480, 860, 1.7, 1, arm=[(40, 70), (88, 60)], arm2=[(-8, 70), (-10, 112)])
    b += chair(1360, 840, 1.5, "#4a2e1c", -1) + marfa(1380, 850, 1.5, -1, sit=True, arm=[(14, 60), (34, 100)])
    b += line(1300, 700, 1250, 650, "#e8e0d0", 4) + g(table(0, 0, 200, 110, "#7a5a3a"), 1100, 800, 1.0)
    return b


def marfa_stocking():
    b = panel_room("#a49878", "#948868", 650)
    b += door(150, 170, 220, 480, "#3a281c") + rug(800, 850, 760, "#5a2a3c") + frame(520, 140, 180, 140, "#4a5a50")
    b += marfa(430, 870, 1.8, -1, arm=[(30, 60), (70, 90)], arm2=[(-10, 60), (-20, 100)]) + path("M380 600 C350 660 360 730 340 790 L316 790 C326 740 316 670 336 596 Z", "#7a5a8a")
    b += gedeon(960, 880, 1.7, -1, arm=[(30, 70), (50, 90)]) + sofa(1340, 780, 340, "#6a2e44") + marya(1340, 800, 1.5, -1, sit=True, dress="#c48a9a", hair="#d8b078", arm=[(16, 60), (30, 70)])
    return b


def gedeonovsky_whisper():
    b = panel_room("#8a7e64", "#7a6e54", 640, 0.12)
    b += win_view(1160, 100, 240, 320, garden_view(121, "dusk", 300), "#6a3a4a") + rug(760, 850, 700, "#5a2a3c")
    b += chair(400, 840, 1.6, "#4a2e1c") + marya(440, 850, 1.8, 1, sit=True, seat="#5a3a2a", dress="#c48a9a", hair="#d8b078", arm=[(24, 60), (44, 80)])
    b += chair(1160, 860, 1.6, "#4a2e1c", -1) + gedeon(1100, 870, 1.8, -1, sit=True, seat="#5a3a2a", arm=[(40, 20), (50, -34)], arm2=[(-4, 60), (10, 104)])
    # blue checked handkerchief at his eye
    hx, hy = 1100 - 1.8 * 50, 870 + 1.8 * (-222 * 1.1 - 34)
    b += g(rect(-22, -22, 44, 44, "#7a9ad0", 3) + "".join(rect(-22 + i * 11, -22, 5.5, 44, "#2a4a8a", 0, op(".6")) + rect(-22, -22 + i * 11, 44, 5.5, "#2a4a8a", 0, op(".6")) for i in range(4)), hx, hy, 1, 1, 'transform-origin="0 0"')
    b += glow(780, 520, 460, "#ffd49a", .18)
    return b


def orlando_window():
    outside = garden_view(122, "day", 380) + rect(0, 520, W, 200, "#c8b890") + g(horse(0, 0, 1.0, 1, "#7a4a2a"), 700, 640, .5) + panshin(690, 610, .5, 1, sit=True)
    b = panel_room("#9a8e70", "#8a7e60", 700)
    b += win_view(480, 90, 640, 520, outside, "#a8506a") + rug(800, 860, 800, "#5a2a3c")
    b += kid(560, 860, 1.5, 1) + marya(800, 880, 1.55, 1, arm=[(30, 50), (60, 20)], dress="#c48a9a", hair="#d8b078")
    b += g(rect(-40, -50, 80, 50, "#5a3a2a", 4), 560, 860, 1.5) + gedeon(1260, 880, 1.7, -1, arm=[(30, 70), (40, 100)], arm2=[(-10, 70), (-10, 112)])
    return b


def orlando_street():
    b = vgrad(0, 0, W, 520, "#86b0dc", "#f4e4c0") + clouds(123, 3) + hill(500, "#9aa86a", 124, 18) + rect(0, 560, W, 340, "#c8b890") + rect(0, 540, W, 24, "#8a7a5a")
    b += tree(120, 640, 520, seed=125) + rect(900, 60, 700, 700, "#e4d8b0") + rect(890, 40, 720, 30, "#7a4a3a") + rect(900, 700, 700, 60, "#a89870")
    b += rect(940, 230, 350, 330, "#2a1a14") + rect(960, 250, 310, 290, "#4a3a32")
    b += marya(1190, 640, 1.4, -1, arm=[(30, 60), (60, 40)], dress="#c48a9a", hair="#d8b078") + lenochka(1050, 640, 1.0, -1, arm=[(30, 50), (92, 44)])
    b += rect(920, 560, 400, 22, "#d8ccb0") + rect(920, 582, 400, 120, "#e4d8b0")
    rear = g(horse(0, 0, 1.0, 1, "#7a4a2a") + panshin(40, -190 * .94 + 100 * 1.0, 1.05, 1, sit=True, arm=[(30, 40), (70, 20)], arm2=[(-10, 60), (10, 80)]), 600, 850, 1.7, 1)
    b += ell(600, 866, 340, 26, "#00000030") + f'<g transform="rotate(-6 560 850)">{rear}</g>'
    return b


def panshin_enters():
    b = panel_room("#9a8e70", "#8a7e60", 650)
    b += door(120, 160, 230, 490, "#3a281c", lit="#e8c890") + door(1250, 160, 230, 490, "#e0b878", lit="#e8c890") + rug(800, 850, 760, "#5a2a3c")
    b += frame(640, 160, 220, 160, "#5a4a60")
    b += liza(1340, 650, 1.35, -1, arm=[(10, 60), (14, 100)])
    b += panshin(430, 880, 1.7, 1, arm=[(40, 20), (90, -52)], arm2=[(-6, 70), (4, 110)]) + line(560, 780 - 300, 640, 450, "#3a2a1a", 6) + line(640, 450, 680, 390, "#c8a050", 6)
    b += marya(900, 880, 1.5, 1, dress="#c48a9a", hair="#d8b078", arm=[(20, 60), (50, 50)]) + lenochka(1060, 870, 1.0, -1)
    return b


# ------------------------------------------------------------------ IV
def panshin_father():
    b = rect(0, 0, W, H, "#1a1218") + wall("#3a2a2a", "#2a1c20", "#241018", 560)
    b += rect(0, 0, W, H, "#0a0610", e=op(".35"))
    b += glow(800, 470, 700, "#ffc873", .38)
    # green baize card table
    b += path("M360 600 L1240 600 L1340 780 L260 780 Z", "#2a5a3a") + ell(800, 600, 440, 38, "#3a7a4a") + rect(300, 780, 1000, 30, "#2a1a14")
    b += "".join(candle(x, 590, 1.1) for x in (560, 1060))
    b += fan_cards(800, 610, 12) + fan_cards(720, 640, -22)
    b += peter_andreich(1230, 790, 1.65, -1, coat="#4a3a5a", moust=None, chain=True, sit=True, seat="#3a2418", arm=[(30, 40), (70, 60)], arm2=[(-6, 70), (4, 110)])
    b += man(370, 800, 1.6, 1, coat="#1e2a3e", hair="#6a5a40", moust="#6a5a40", sit=True, seat="#3a2418", arm=[(40, 60), (110, 70)], arm2=[(-6, 70), (10, 110)])
    b += kid(560, 800, 1.1, 1, col="#2a3a5a")
    return b


def panshin_society():
    b = panel_room("#c8b484", "#b8a474", 600)
    b += rect(0, 0, W, 90, "#d8c690") + "".join(rect(x, 90, 36, 520, "#e8dcb8") for x in (80, 460, 840, 1220, 1500))
    b += glow(800, 120, 700, "#ffe6a0", .45) + line(800, 0, 800, 90, "#6a5a30", 6) + "".join(circ(800 + dx, 100 - abs(dx) * .05, 8, "#fff4c0") for dx in (-120, -60, 0, 60, 120)) + ell(800, 100, 130, 14, GOLD)
    b += rug(800, 860, 900, "#7a2a38")
    crowd = (("#3a2a3a", 220), ("#1e2a3e", 380), ("#4a3a28", 1060), ("#2a3a3a", 1240), ("#5a2a2a", 1400))
    for c, x in crowd:
        b += man(x, 700, .85, -1 if x > 800 else 1, coat=c, hair="#bdb9b2", chain=(x % 3 == 0), moust="#bdb9b2")
    for dress, x in (("#6a8ab8", 300), ("#c48a9a", 520), ("#7a5aa0", 1130), ("#d8b878", 1330)):
        b += woman(x, 720, .9, -1 if x > 800 else 1, dress=dress, hair="#7a5030")
    b += man(1180, 820, 1.4, -1, coat="#2a2a3a", hair="#bdb9b2", beard=None, chain=True, moust="#bdb9b2", arm=[(20, 60), (40, 70)])
    b += panshin(780, 880, 1.8, 1, arm=[(30, 60), (60, 90)], arm2=[(-8, 70), (-10, 112)], tilt=6)
    return b


def panshin_greets():
    b = drawing_wall(False, 130)
    b += g(piano(0, 0, 1.0), 240, 680, 1.2) + liza(520, 880, 1.45, 1, arm=[(20, 60), (40, 100)]) + lenochka(720, 880, 1.0, 1)
    b += panshin(900, 880, 1.75, 1, arm=[(50, 50), (110, 60)], arm2=[(-8, 70), (-4, 110)], tilt=5)
    b += marya(1180, 800, 1.5, -1, dress="#c48a9a", hair="#d8b078", arm=[(30, 50), (70, 60)], sit=True) + sofa(1180, 780, 340, "#5a2e34")
    b += marya(1180, 800, 1.5, -1, dress="#c48a9a", hair="#d8b078", arm=[(30, 50), (70, 60)], sit=True)
    b += gedeon(1470, 890, 1.7, -1, arm=[(30, 60), (60, 70)], arm2=[(-8, 70), (-10, 112)])
    return b


def panshin_gedeon():
    b = panel_room("#9a8e70", "#8a7e60", 640)
    b += win_view(1160, 110, 260, 330, garden_view(131, "day", 320), "#a8506a") + rug(780, 850, 700, "#5a2a3c")
    b += chair(1000, 860, 1.7, "#4a2e1c", -1) + panshin(960, 880, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(40, 70), (90, 50)], arm2=[(-6, 70), (-20, 110)], tilt=-4)
    b += g(table(0, 0, 220, 120, "#7a5a3a"), 640, 740, 1.0) + fan_cards(640, 744, 0)
    b += gedeon(380, 880, 1.85, 1, arm=[(30, 40), (46, 20)], arm2=[(-8, 70), (-4, 114)], tilt=10)
    b += sofa(250, 770, 300, "#5a2e34") + marya(1400, 840, 1.45, -1, sit=True, seat="#5a3a2a", dress="#c48a9a", hair="#d8b078")
    return b


def panshin_romance():
    b = wallroom("#8a7e60", "#7a6e50", lit=True, night=True, seed=4, rugcol="#5a2a3c", wx=1170)
    b += g(piano(0, 0, 1.0), 560, 780, 1.5) + panshin(230, 870, 1.5, 1, sit=True, seat="#2a1c1e", arm=[(40, 70), (78, 56)], arm2=[(-6, 70), (0, 100)], tilt=4)
    b += candle(500, 440, 1.3) + sofa(1060, 790, 380, "#5a2e34")
    b += marya(1000, 800, 1.4, -1, sit=True, dress="#c48a9a", hair="#d8b078", arm=[(16, 60), (26, 100)])
    b += liza(1230, 870, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(10, 60), (18, 100)])
    b += gedeon(1440, 890, 1.7, -1, arm=[(30, 50), (40, 30)])
    b += lenochka(780, 880, 1.0, 1, arm=[(10, 50), (20, 90)])
    b += glow(800, 400, 600, "#ffc873", .25)
    return b


def lemm_doorway():
    b = rect(0, 0, W, H, "#1c1418") + wall("#3a3228", "#2e2820", "#1e1414", 680)
    b += rect(0, 0, W, H, "#0a0610", e=op(".35"))
    # lit opening onto the drawing-room
    b += rect(840, 100, 480, 580, "#2a1a14") + rect(860, 120, 440, 560, "#d8b070") + glow(1080, 400, 560, "#ffc873", .5)
    b += g(piano(0, 0, 1.0), 1060, 650, .6) + panshin(960, 670, .62, 1, sit=True, seat="#2a1c1e", arm=[(40, 70), (78, 56)], arm2=[(-6, 70), (0, 100)])
    b += liza(1220, 660, .62, -1) + marya(1240, 660, .55, -1, dress="#c48a9a", hair="#d8b078")
    b += rect(840, 100, 90, 580, "#3a281c") + path("M840 100 L930 130 L930 660 L840 680 Z", "#4a3024")
    b += lemm(430, 880, 1.9, 1, tilt=10, arm=[(20, 90), (40, 190)], arm2=[(-8, 60), (0, 100)])
    b += g(rect(-5, -48, 40, 24, "#d8d0c0", 3), 430 + 1.7 * 44, 880 + 1.7 * (-250 + 190) + 30, 1.4)
    b += rect(0, 840, W, 60, "#140c0c", e=op(".6"))
    return b


def lemm_blushes():
    b = drawing_wall(True, 140)
    b += glow(900, 460, 600, "#ffc873", .3) + g(piano(0, 0, 1.0), 1400, 740, 1.1)
    b += lemm(330, 890, 2.0, 1, arm=[(10, 70), (20, 110)]) + blush(330, 890, 2.0 * .9, 1, .95, .5)
    b += liza(760, 890, 1.65, -1, arm=[(10, 60), (14, 100)]) + panshin(1100, 890, 1.7, -1, arm=[(50, 50), (110, 40)], arm2=[(-8, 70), (-4, 110)], tilt=-5)
    return b


# ------------------------------------------------------------------ V
def lemm_wanderer():
    b = sky("day") + clouds(150, 4) + hill(470, "#8a9a68", 151, 18) + grass(520, ("#7a9a50", "#4a6a38"), 152, 50)
    b += thatch_hut(260, 600, 1.2) + thatch_hut(1340, 580, 1.0, -1) + tree(780, 600, 480, seed=153)
    b += "".join(rect(x, 540, 6, 40, "#e8e0d0") for x in ()) + path("M200 250 Q780 190 1360 250", "none", "#c8a050", 3)
    for i, x in enumerate((430, 560, 1020, 1160)):
        b += path(f"M{x} 250 l0 40", "none", ["#d84a4a", "#e8d84a", "#4a8ad8", "#d84a4a"][i], 8)
    # wedding dancers
    b += peasantwoman(560, 760, 1.2, 1, dress="#c04a4a", arm=[(30, 40), (60, 20)]) + oldman(700, 780, 1.3, -1, coat="#6a5a48", arm=[(30, 40), (50, 20)])
    b += peasantwoman(1120, 760, 1.2, -1, dress="#4a6aa8", arm=[(20, 40), (50, 10)]) + man(960, 780, 1.3, 1, coat="#8a3a3a", hair="#7a5a38", arm=[(30, 40), (60, 20)])
    # father with horn, boy with fiddle
    b += man(300, 890, 1.6, 1, coat="#5a4a38", hair="#4a3a28", arm=[(30, 20), (70, -26)], arm2=[(-10, 60), (10, 90)])
    b += path("M440 560 C500 540 520 620 470 640 C440 650 420 620 440 600", "none", "#d8a830", 14)
    f = child(820, 900, 1.9 * 1.3, 1, col="#6a5a8a", hair="#c8a060", arm=[(30, 40), (70, 20)])
    b += f + ell(878, 700, 34, 20, "#8a4a20", 'transform="rotate(-20 878 700)"') + line(850, 710, 920, 668, "#4a2a14", 6) + line(900, 640, 840, 760, "#e8e0c8", 3)
    return b


def lemm_portrait():
    b = rect(0, 0, W, H, "#1c1418") + wall("#4a3a2a", "#3e3022", "#2a1a14", 680)
    b += rect(0, 0, W, H, "#0a0610", e=op(".3")) + glow(700, 520, 640, "#ffc873", .42)
    b += win_view(1150, 120, 260, 330, starsky(160, 40, 330), None)
    b += rect(80, 200, 340, 22, "#3a2616") + books(110, 200, 6) + books(240, 200, 4) + rect(80, 330, 340, 22, "#3a2616") + books(110, 330, 5)
    b += g(table(0, 0, 440, 130, "#6a5a42"), 700, 640, 1.2)
    b += lemm(400, 880, 1.9, 1, sit=True, seat="#3a2418", arm=[(40, 60), (110, 70)], arm2=[(-4, 60), (14, 100)], tilt=10)
    b += g(rect(-60, -8, 60, 8, "#e8dcc0") + rect(0, -8, 60, 8, "#d8ccb0") + rect(-60, -14, 120, 6, "#2a1a14"), 720, 636, 1.2) + candle(910, 632, 1.4)
    b += maid(1140, 800, 1.4, -1, dress="#5a4a4a", arm=[(10, 60), (30, 70)]) + g(rect(-50, -90, 100, 90, "#2a2420", 8) + ell(0, -90, 50, 12, "#4a3a30"), 1340, 800, 1.2)
    return b


def cantata_title():
    b = rect(0, 0, W, H, "#1a1214") + vgrad(0, 0, W, H, "#241a18", "#3a2a1e") + glow(660, 450, 780, "#ffc873", .5)
    b += rect(0, 700, W, 200, "#4a3220") + "".join(line(0, 720 + i * 40, W, 724 + i * 40, "#3a2616", 3, op(".6")) for i in range(5))
    b += f'<g transform="translate(640 430) rotate(-4)">' + rect(-340, -330, 680, 660, "#f1e8d0", 4, 'stroke="#c8b890" stroke-width="3"') + rect(-310, -300, 620, 600, "none", 0, 'stroke="#8a6a3a" stroke-width="2"')
    for i in range(18):
        a = i * 20 * math.pi / 180
        b += line(0, -150, 260 * math.cos(a), -150 + 120 * math.sin(a), "#d8a830", 3, op(".7"))
    b += txt(0, -215, "Only the righteous are right", 30, "#2a1a14") + txt(0, -150, "A sacred cantata", 34, "#3a2a1a") + txt(0, -80, "Composed and dedicated to", 22, "#4a3a2a") + txt(0, -48, "Miss Elizaveta Kalitina, my dear pupil,", 22, "#4a3a2a") + txt(0, -16, "by her teacher, C. T. G. Lemm", 22, "#4a3a2a") + txt(0, 240, "For you alone, für Sie allein", 26, "#2a1a14") + "</g>"
    b += g(rect(-4, -150, 8, 150, "#e8e0d0") + path("M-4 -150 L0 -190 L4 -150 Z", "#e8e0d0"), 1060, 760, 1.0, 1, 'transform-origin="0 0"')
    b += candle(1200, 720, 1.8)
    # the old man's hard hand resting beside it
    b += path("M1380 880 C1340 800 1240 780 1130 800 L1100 760 L1130 746 L1096 702 L1128 690 L1150 730 L1170 676 L1202 684 L1190 742 L1230 706 L1260 722 L1230 770 C1300 790 1360 820 1420 880 Z", SKIN2)
    b += path("M1380 880 C1380 820 1420 800 1500 790 L1600 800 L1600 900 Z", "#5a4630")
    return b


# ------------------------------------------------------------------ VI
def piano_sonata():
    b = drawing_wall(True, 170) + rect(0, 0, W, H, "#1a1030", e=op(".25"))
    b += g(piano(0, 0, 1.0), 930, 780, 1.6) + panshin(380, 880, 1.65, 1, sit=True, seat="#2a1c1e", arm=[(40, 70), (82, 60)], arm2=[(-6, 70), (0, 100)], tilt=2)
    b += liza(590, 880, 1.55, -1, arm=[(10, 60), (14, 100)])
    b += glow(700, 560, 340, "#ffc873", .3) + lamp(1420, 740, .9, "#e0a04a")
    return b


def piano_hands():
    b = rect(0, 0, W, H, "#1a1218") + wall("#4a4258", "#3e364c", "#1e1418", 640) + rect(0, 0, W, H, "#0a0610", e=op(".3")) + glow(800, 520, 700, "#ffc873", .3)
    b += liza(420, 1120, 2.8, 1, arm=[(14, 60), (20, 110)])
    b += panshin(1180, 1120, 2.8, -1, arm=[(50, 110), (110, 190)], arm2=[(-6, 70), (-10, 110)], tilt=6)
    b += rect(0, 700, W, 40, "#241a1e") + rect(0, 740, W, 160, "#f4efe2") + "".join(rect(i * 60, 740, 4, 160, "#a8a090") for i in range(27)) + "".join(rect(i * 60 + 38, 740, 40, 100, INK) for i in range(27) if i % 7 not in (2, 6))
    b += path("M860 760 L820 780 L760 770 L740 792 L790 810 L850 806 Z", SKIN) + "".join(path(f"M{860-i*22} 770 L{850-i*22} 840", "none", SKIN, 16) for i in range(4))
    return b


def adagio_closed():
    b = drawing_wall(True, 180) + rect(0, 0, W, H, "#1a1030", e=op(".3"))
    b += g(piano(0, 0, 1.0), 800, 780, 1.55) + liza(650, 880, 1.5, 1, arm=[(30, 40), (90, 66)])
    b += panshin(1280, 890, 1.75, -1, arm=[(30, 0), (40, -70)], arm2=[(10, 20), (0, -60)], tilt=-6)
    b += glow(300, 600, 360, "#ffc873", .2)
    return b


def album_drawing():
    b = panel_room("#9a8e70", "#8a7e60", 660)
    b += win_view(560, 90, 520, 480, garden_view(190, "dusk", 360), "#8a4a5a")
    b += g(table(0, 0, 360, 130, "#7a5a3a"), 1180, 760, 1.1)
    b += rect(1010, 700, 300, 18, "#f1ead6", 2) + path("M1020 700 L1060 650 L1100 690 L1150 640 L1190 690 L1230 650 L1290 700 Z", "none", "#3a2a1a", 3)
    b += panshin(1080, 880, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(50, 70), (96, 86)], arm2=[(10, 70), (60, 106)], tilt=8)
    b += liza(760, 880, 1.7, 1, arm=[(14, 60), (30, 100)]) + lamp(330, 700, .9, "#c8603c", halo=False)
    return b


def lemm_leaves():
    b = panel_room("#9a8e70", "#8a7e60", 650)
    b += door(1180, 150, 260, 500, "#2a1c14", lit="#6a7a5a") + rug(700, 860, 800, "#5a2a3c")
    b += lemm(1000, 880, 1.8, -1, arm=[(10, 60), (20, 100)], arm2=[(-4, 70), (-8, 110)], tilt=6) + g(rect(-34, -14, 68, 14, "#3a3228") + rect(-22, -44, 44, 34, "#3a3228"), 1000 - 1.8 * .9 * 4, 880 - 1.8 * .9 * 250 - 6, 1)
    b += panshin(640, 890, 1.8, 1, arm=[(40, 70), (96, 130)], arm2=[(-6, 70), (4, 110)], tilt=-3)
    b += liza(260, 880, 1.2, 1, arm=[(14, 60), (30, 100)]) + frame(130, 160, 210, 160, "#5a4a60")
    return b


def courtyard():
    b = vgrad(0, 0, W, 520, "#8aa0c8", "#f4c8a8", "#f8e0b8") + clouds(200, 3, 60, 220, "#f4c0b0", .5) + hill(480, "#7a8a6a", 201, 14) + grass(520, ("#6a9a48", "#3e6a30"), 202, 80)
    b += g(rect(-200, -150, 400, 150, "#d8cdb0") + path("M-224 -146 L-150 -226 L150 -226 L224 -146 Z", "#7a4a3a") + "".join(rect(dx, -112, 40, 62, "#4a4450") for dx in (-150, -60, 40, 130)), 260, 600, 1.0)
    b += rect(1200, 380, 36, 270, "#6a4a30") + rect(1520, 380, 36, 270, "#6a4a30") + fence(0, 1200, 640, "#7a5a3a") + fence(1556, 1600, 640, "#7a5a3a") + path("M1236 560 L1520 560", "none", "#4a3220", 10)
    b += path("M1236 650 L1520 650 L1600 900 L1150 900 Z", "#b8a478", e=op(".85")) + tree(780, 640, 380, seed=203)
    b += lemm(1050, 780, 1.3, 1, tilt=10, arm=[(-4, 70), (-8, 100)], arm2=[(-4, 70), (-8, 104)]) + g(rect(-34, -10, 68, 12, "#3a3228") + rect(-22, -40, 44, 32, "#3a3228"), 1050 + 7, 780 - 1.3 * .9 * 250 - 14, 1)
    b += liza(560, 880, 1.65, 1, arm=[(40, 40), (90, 66)], arm2=[(-4, 70), (-8, 110)])
    return b


def stranger_gate():
    b = vgrad(0, 0, W, 520, "#8aa0c8", "#f4c8a8", "#f8e0b8") + clouds(210, 3, 60, 220, "#f4c0b0", .5) + hill(470, "#7a8a6a", 211, 14) + grass(510, ("#6a9a48", "#3e6a30"), 212, 80)
    b += g(rect(-200, -150, 400, 150, "#d8cdb0") + path("M-224 -146 L-150 -226 L150 -226 L224 -146 Z", "#7a4a3a") + "".join(rect(dx, -112, 40, 62, "#4a4450") for dx in (-150, -60, 40, 130)), 360, 620, .9)
    b += fence(0, 1000, 650, "#7a5a3a") + rect(1000, 330, 40, 330, "#6a4a30") + rect(1440, 330, 40, 330, "#6a4a30") + line(1040, 345, 1440, 345, "#4a3220", 10)
    b += path("M1040 660 L1440 660 L1560 900 L900 900 Z", "#b8a478", e=op(".85"))
    b += liza(330, 760, 1.15, 1, arm=[(14, 60), (30, 100)])
    b += man(1180, 880, 1.65, -1, coat="#8a8a90", hair="#8a6a48", trousers="#5a5a64", arm=[(30, 60), (50, 80)], arm2=[(-4, 70), (-8, 110)], wide=1.0) + hat_straw(1180, 880, 1.65, -1)
    b += lemm(1400, 890, 1.5, 1, tilt=16, arm=[(10, 70), (16, 110)], arm2=[(-4, 70), (-8, 106)])
    return b


PICS = {
    "01_window_evening": window_evening, "01_kalitin_house": kalitin_house, "01_marya_young": marya_young, "01_marfa_portrait": marfa_portrait,
    "01_gedeon_street": gedeon_street, "01_gedeonovsky_visit": gedeonovsky_visit, "01_marfa_stocking": marfa_stocking,
    "01_gedeonovsky_whisper": gedeonovsky_whisper, "01_orlando_window": orlando_window, "01_orlando_street": orlando_street,
    "01_panshin_enters": panshin_enters, "01_panshin_father": panshin_father, "01_panshin_society": panshin_society,
    "01_panshin_greets": panshin_greets, "01_panshin_gedeon": panshin_gedeon, "01_panshin_romance": panshin_romance,
    "01_lemm_doorway": lemm_doorway, "01_lemm_blushes": lemm_blushes, "01_lemm_wanderer": lemm_wanderer, "01_lemm_portrait": lemm_portrait,
    "01_cantata_title": cantata_title, "01_piano_sonata": piano_sonata, "01_piano_hands": piano_hands, "01_adagio_closed": adagio_closed,
    "01_album_drawing": album_drawing, "01_lemm_leaves": lemm_leaves, "01_courtyard_gate": courtyard, "01_stranger_gate": stranger_gate,
}
