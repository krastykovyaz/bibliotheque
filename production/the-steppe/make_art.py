#!/usr/bin/env python3
"""The illustrations of The Steppe: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures; the same people look the same everywhere (see steplib.py).
No violence is drawn: the grass snake, the murdered merchants and the robbers' knives are only hinted at. Run in this folder: it writes art/*.svg (render.py makes the PNGs).
  make_art.py [name ...] [covers]"""
import math, os, sys
import artlib
from artlib import *
from steplib import *


def cat(*a): return "".join(a)


def day(kind="day", c1="#c8ac62", c2="#8a7840", seed=1, far="#a99cba", sunpos=None, cl=3, hy=HY):
    b = sky(kind, hy + 60)
    if sunpos:
        b += sun(*sunpos)
    if cl:
        b += clouds(seed + 40, cl, 40, 260)
    return b + steppe(hy, c1, c2, far, seed)


def night(seed=2, moonpos=(1250, 170, 54), hy=HY, red=False, ground=("#2a2a3a", "#10101c")):
    b = sky("night", hy + 60) + stars(seed, 110) + moon(*moonpos, red=red)
    return b + hill(hy - 8, "#1c2040", seed, 20) + vgrad(0, hy + 6, W, H - hy - 6, *ground) + tufts(seed + 3, hy + 40, H - 20, 40, "#2e3050")


def deck(*objs): return cat(*objs)


# ------------------------------------------------------------------ the britchka
def ride(x, y, s=1.0, flip=1, pax=("k", "c", "d", "e")):
    b = path("M-150 -120 L150 -120 L130 -60 L-130 -60 Z", "#4a3a2e") + rect(-150, -150, 300, 30, "#5a4636", 4) + rect(-70, -210, 12, 64, "#6a5240") + rect(-70, -214, 120, 12, "#3a2c22", 4)
    b += wheel(-90, -52, 52) + wheel(98, -52, 52, "#4a3424") + rect(-170, -130, 24, 40, "#8a8a90", 4)
    seat = {"c": (christopher, -108, -52, 1), "k": (kuzmichov, -30, -52, 1), "d": (deniska, 76, -52, 1), "e": (yegor, 138, -100, 1)}
    for p in pax:
        f, px, py, _ = seat[p]
        b += f(px, py, 1, 1, sit=True) if p != "e" else yegor(px, py, 1, 1, sit=True)
    b += path("M150 -100 L300 -84", "none", "#4a3424", 9) + path("M150 -90 L300 -74", "none", "#4a3424", 9)
    return g(b, x, y, s, flip) + g(bay_pair(0, 0, 1, 1), x + 300 * s * flip, y, s, flip)


# ------------------------------------------------------------------ chapter I
def britchka_departs():
    return cat(day("day", seed=1, sunpos=(1250, 170, 54)), hill(560, "#7a8a5a", 5, 20), tree(250, 560, 190, leaf=("#4a6a3a", "#5a7a44")), tree(420, 580, 150, leaf=("#4a6a3a", "#5a7a44")),
               road(520, 560, 680), ride(560, 880, 1.15, 1), cloud(380, 150, 1.2))


def town_edge_cemetery():
    b = day("day", c1="#bba76a", c2="#8a7a4a", seed=2, sunpos=(1300, 190, 50))
    b += rect(80, 410, 420, 150, "#ece4d4") + path("M70 410 L290 350 L510 410 Z", "#8a5a46") + rect(260, 330, 14, 60, "#d9b050") + rect(250, 344, 34, 8, "#d9b050")
    for i in range(6):
        b += rect(110 + i * 66, 470, 22, 38, "#4a4044")
    for i in range(10):
        b += rect(620 + i * 54, 520, 20, 56, "#f1ece0") + rect(612 + i * 54, 534, 36, 8, "#f1ece0")
    b += "".join(tree(640 + i * 150, 560, 110, leaf=("#c04a5a", "#d8607a", "#b83a4a"), seed=i) for i in range(4))
    b += rect(1150, 360, 380, 40, "#4a4442", 0, op(.8)) + "".join(rect(1160 + i * 90, 340, 28, 100, "#3a3234", 0, op(.85)) for i in range(4))
    b += road(520, 700, 700) + ride(500, 880, 1.0, -1) if False else road(520, 700, 700) + ride(1060, 880, 1.1, -1)
    b += g(path("M-40 0 q20 -70 -10 -150", "none", "#4a4442", 40, op(.35)), 1260, 440, 1.0)
    return b


def steppe_dawn():
    b = day("sunrise", "#e6c070", "#9a8240", seed=3, sunpos=(430, 480, 44), cl=2)
    b += mill(1250, 540, .5) + kurgan(1050, 540, .5) + kurgan(1360, 536, .4) + hill(520, "#c8b070", 4, 8)
    b += road(520, 800, 640) + g(ride(0, 0, 1, 1), 880, 860, 1.0)
    b += "".join(path(f"M{x} 560 L{x + 400} 520 L{x + 440} 540 L{x + 40} 590 Z", "#fff0a0", e=op(.18)) for x in (120, 520, 900))
    b += "".join(circ(x, 640 + (x % 7) * 30, 3, "#ffffff", op(.8)) for x in range(40, 1600, 60))
    return b


def steppe_noon_heat():
    b = day("noon", "#cdb06a", "#8a7a44", seed=4, sunpos=(800, 120, 74, "#fffbe0", .7), cl=0)
    b += "".join(path(f"M0 {y} Q400 {y - 12} 800 {y} T1600 {y}", "none", "#fffbe0", 3, op(.25)) for y in (500, 530, 560))
    b += bird(1000, 280, 1.6) + bird(430, 230, 1.0) + stone_baba(300, 650, 1.0) + kurgan(1250, 560, .6)
    b += road(520, 800, 640) + ride(800, 870, .85, 1) + tufts(14, 560, 880, 40, "#7a6a34")
    return b


def haycart_poplar():
    b = day("day", "#d6b868", "#8a7840", seed=5, sunpos=(1300, 170, 52))
    b += poplar(300, 560, 1.2) + "".join(rect(700 + i * 60, 440, 12, 120, "#e0b84a") + path(f"M{696 + i * 60} 440 l8 -40 l8 40 Z", "#e8c860") for i in range(6))
    b += rect(0, 560, W, 60, "#e8c058", 0, op(.6)) + road(520, 900, 700)
    b += g(wagon(0, 0, 1, -1, 3), 400, 880, 1.15) + g(horse(0, 0, 1, -1, "#6a3c24"), 160, 880, .85)
    b += g(woman(0, 0, 1, 1, dress="#c84a4a", hair="#6a4a2a", style="scarf", sit=True), 380, 560, .55)
    b += ride(1180, 880, .9, 1) + gun(0, 0, 0) if False else ride(1180, 880, .95, 1)
    return b


def sheepdogs():
    b = day("noon", seed=6, c1="#c8aa60", c2="#86743c", sunpos=(1250, 150, 52))
    b += road(520, 800, 600) + "".join(sheep(300 + i * 90 + (i % 2) * 40, 600 + (i % 3) * 36, .8, 1) for i in range(8))
    b += shepherd(250, 640, .8, 1)
    b += ride(1000, 860, 1.0, -1, ("k", "c", "d", "e"))
    b += dog(560, 800, 1.1, 1) + dog(700, 840, 1.0, 1) + dog(480, 860, .9, 1)
    return b


def windmill_wing():
    b = day("noon", seed=7, c1="#cdb06a", c2="#8a7840", sunpos=(1300, 140, 48))
    b += mill(900, 600, 1.7, 1, 30) + poplar(250, 600, .8) + road(520, 600, 600)
    b += g(ride(0, 0, 1, 1), 380, 880, .95) + hut(1380, 620, .8)
    return b


# ------------------------------------------------------------------ chapter II
def spring_halt():
    b = day("noon", "#c8b070", "#80703c", seed=8, sunpos=(1350, 130, 48))
    b += path("M300 600 C340 380 700 340 900 420 C1080 480 1150 600 1180 640 Z", "#8a8478") + "".join(ell(420 + i * 80, 480 + (i % 3) * 30, 70, 40, shade("#8a8478", .85 + (i % 3) * .1)) for i in range(6))
    b += rect(560, 470, 8, 120, "#5a6a40") + path("M564 560 Q600 640 640 700", "none", "#bfe4f0", 7) + ell(700, 720, 150, 24, "#a8d0e0") + "".join(path(f"M{820 + i * 30} 720 l-6 -60 M{826 + i * 30} 720 l4 -50", "none", "#3a6a3a", 5) for i in range(14))
    b += ride(240, 800, .75, 1, ()) + g(bay_pair(0, 0, 1, 1), 530, 810, .6)
    b += g(rect(-80, 0, 160, 10, "#4a5a8a", 0, op(.9)), 700, 800, 1.0)
    return b


def fr_christopher_latin():
    b = day("noon", "#c8b070", "#80703c", seed=9, sunpos=(1350, 130, 48), cl=2) + kurgan(1250, 580, .5)
    b += g(rect(-190, 0, 380, 14, "#c04a4a", 0, op(.9)), 780, 780, 1.0) + g(path("M-120 0 L120 0 L100 -40 L-100 -40 Z", "#a85a3a") + ell(-60, -46, 26, 14, "#f4f0e0") + ell(40, -46, 24, 14, "#e8d8a0") + rect(-10, -66, 30, 20, "#c8b890", 4), 800, 790, 1.0)
    b += christopher(560, 800, 1.7, 1, hat=True, sit=False, arm=[(40, 30), (90, 10)]) + kuzmichov(1020, 800, 1.6, -1) + yegor(790, 790, 1.4, 1)
    b += g(ell(0, 0, 50, 14, "#2a2a30", op(.25)), 800, 800, 1.0)
    return b


def sleepers_robinson():
    b = day("noon", "#c8b070", "#80703c", seed=10, sunpos=(1300, 120, 46), cl=1)
    b += ride(800, 700, 1.9, 1, ()) if False else ""
    b += britchka(780, 640, 1.9, 1) + rect(0, 780, W, 120, "#3a2e1c", 0, op(.35))
    b += g(rect(-180, 0, 440, 60, "#cfc6a4", 0, op(.85)), 640, 760, 1.0)
    b += g(man(0, 0, 1, 1, coat="#8a8a88", trousers="#8a7a56", hair="#d8d8d0", style="long", beard=("#ecece4", 46), wide=.82), 0, 0, 0) if False else ""
    b += g(christopher(0, 0, 1, 1, hat=False), 0, 0, 0)
    b += g(path("M-160 0 L160 0 L170 36 L-150 36 Z", "#8a7a56") + ell(-120, -16, 34, 30, "#e4b89a") + path("M-150 -22 Q-120 -56 -90 -22 Z", "#d8d8d0") + path("M-100 -12 L-70 -12 L-40 0 L-100 0 Z", "#ecece4"), 600, 810, 1.1)
    b += g(path("M-150 0 L150 0 L156 34 L-146 34 Z", "#4a4a52") + ell(130, -16, 30, 28, "#e4b89a") + path("M100 -22 Q130 -52 160 -22 Z", "#5a4a3a") + circ(132, -18, 10, "none", 'stroke="#c8c8d0" stroke-width="3"'), 960, 810, 1.1)
    b += g(path("M0 0 L100 0 L100 30 L0 30 Z", "#5a6a8a") + ell(90, -12, 26, 24, "#e4b89a"), 1280, 830, 1.0)
    b += g(horse(0, 0, 1, -1), 1380, 640, .8) + g(horse(0, 0, 1, -1, "#6a3c24"), 1180, 620, .6)
    b += christopher(300, 760, 1.2, 1, hat=False, coat="#c8b890", trousers="#8a7a56") if False else yegor(250, 700, 1.7, 1)
    b += g(path("M-30 0 L30 0 L24 -60 L-24 -60 Z", "#cfc6a4"), 250, 580, .8) if False else ""
    return b


def song_of_the_grass():
    b = day("noon", "#c4a860", "#8a7440", seed=11, sunpos=(1300, 110, 50), cl=0)
    b += path("M900 600 C1000 480 1200 440 1400 480 L1600 520 L1600 620 Z", "#a8987a") + hut(1180, 560, .7) + hut(1350, 548, .6) + hut(1000, 580, .55)
    b += woman(1040, 650, .8, 1, dress="#d8d0c0", hair="#7a5a3a", style="scarf", arm=[(30, 60), (60, 40)], arm2=[(30, 70), (70, 30)]) + g(ell(0, 0, 36, 7, "#c8c8c0"), 1100, 560, 1.0)
    b += "".join(path(f"M{60 + i * 38} 700 q{(i % 3) * 8 - 8} -60 {(i % 5) * 6 - 12} -120", "none", "#b8a050" if i % 2 else "#a89440", 5) for i in range(40))
    b += "".join(path(f"M{40 + k * 90} {330 + k * 8} q40 -24 80 0 t80 0", "none", "#ffffff", 3, op(.4)) for k in range(7))
    b += yegor(300, 830, 2.3, 1, arm=[(20, 50), (30, 90)]) + bird(700, 200, 1.0)
    return b


def tit_on_stone():
    b = day("noon", "#c8b070", "#80703c", seed=12, sunpos=(1300, 110, 50), cl=1)
    b += path("M200 700 C260 400 600 360 800 460 C1000 380 1300 500 1400 700 Z", "#8a8478") + "".join(ell(300 + i * 120, 520 + (i % 3) * 40, 88, 52, shade("#8a8478", .8 + (i % 4) * .08)) for i in range(7))
    b += tit(820, 456, 1.3, 1) + yegor(560, 800, 2.0, 1, arm=[(20, 50), (40, 90)]) + britchka(1250, 830, .8, -1)
    return b


def deniska_grasshopper():
    b = day("noon", "#cdb06a", "#8a7840", seed=13, sunpos=(1300, 110, 50), cl=1)
    b += g(path("M-30 0 Q0 -40 30 0", "none", "#7a9a4a", 5), 500, 700, 1.0) + "".join(path(f"M{60 + i * 38} 760 q{(i % 3) * 8 - 8} -60 {(i % 5) * 6 - 12} -120", "none", "#a89440", 5) for i in range(40))
    b += deniska(700, 860, 1.9, 1, arm=[(50, 70), (100, 90)], arm2=[(40, 80), (90, 110)]) + yegor(1000, 860, 1.9, -1, arm=[(-20, 50), (-60, 70)])
    b += g(ell(0, 0, 30, 10, "#7ab040") + circ(34, -4, 7, "#5a9a30") + line(-30, 2, -60, -14, "#5a9a30", 3) + line(-30, 6, -64, 6, "#5a9a30", 3), 860, 640, 1.8)
    b += britchka(300, 590, .6, 1)
    return b


def psalter_east():
    b = day("sunrise", "#e6c070", "#9a8240", seed=14, sunpos=(1250, 420, 70), cl=1)
    b += christopher(520, 860, 2.0, 1, hat=False, arm=[(40, 40), (70, 0)], arm2=[(30, 50), (60, 20)])
    b += g(rect(-12, -6, 24, 32, "#3a2a1e", 3) + rect(-8, -2, 16, 22, "#d8c898"), 640, 560, 1.0) if False else ""
    b += kuzmichov(1050, 860, 1.8, -1, arm=[(-30, 60), (-60, 50)], arm2=[(-10, 80), (-20, 100)]) + deniska(1350, 860, 1.5, -1) + ride(800, 600, .35, 1, ()) if False else ""
    b += kuzmichov(1050, 860, 1.8, -1, arm=[(-30, 60), (-60, 50)]) + britchka(300, 700, .8, 1) + bay_pair(1450, 700, .55, -1)
    return b


def whirlwind_steppe():
    b = sky("grey", HY + 60) + path("M300 100 C400 40 700 60 760 150 C820 60 1080 80 1100 190 C1000 200 400 200 300 100 Z", "#9a9aa6") + steppe(HY, "#bda566", "#7a6a3c", "#7a748a", 15)
    b += "".join(path(f"M{x} {y} C{x - 40} {y - 160} {x + 60} {y - 260} {x} {y - 400}", "none", "#9a8660", 90 - (y % 3) * 10, op(.5)) for x, y in ((420, 660), (1100, 620)))
    b += g(path("M0 0 C-120 -260 120 -300 -60 -520 L100 -520 C-40 -300 160 -260 70 0 Z", "#7a6a48", op(.55)), 1000, 640, 1.0)
    b += "".join(tumbleweed(300 + i * 190, 600 + (i * 53) % 200, 1.1) for i in range(6)) + bustard(1300, 700, .9, -1)
    b += ride(560, 800, 1.0, 1) + road(520, 640, 520) if False else road(520, 640, 560) + ride(560, 800, 1.0, 1)
    return b


# ------------------------------------------------------------------ chapter III (the inn)
def inn_dusk():
    b = sky("dusk", HY + 60) + stars(16, 20, 200) + steppe(HY, "#5a5238", "#2e2a1c", "#4a4060", 16, "#3a3624") + moon(1300, 180, 36)
    b += rect(280, 340, 740, 190, "#a8a28e") + path("M250 344 L420 270 L880 270 L1050 344 Z", "#7a4a34") + rect(430, 300, 40, 50, "#5a5a60")
    b += "".join(rect(310 + i * 170, 400, 56, 62, "#1a1a22") for i in range(4)) + rect(520, 440, 56, 90, "#3a2a1c")
    b += "".join(ell(1120 + i * 70, 500, 34, 14, "#3a4a2a") + circ(1120 + i * 70, 470, 22, "#c89a3a") for i in range(4))
    b += g(rect(-4, -60, 8, 60, "#5a4a34") + rect(-40, -66, 80, 10, "#5a4a34"), 1250, 560, 1.0) + road(520, 780, 700)
    b += britchka(740, 880, 1.0, 1) + bay_pair(1120, 880, .85, -1) if False else ride(840, 880, .9, 1)
    b += moisei(380, 700, 1.2, 1, arm=[(30, 60), (60, 20)], arm2=[(-20, 60), (-50, 20)])
    return b


def inn_room_gloom():
    b = room("#8a8672", ("#5a4a3a", "#1e140e"), stripe="#7a7662", dark=True) + rect(160, 130, 360, 240, "#4a4040", 4) + rect(176, 146, 328, 208, "#6e6a5e") + g(path("M0 0 q40 -40 80 0 M40 -30 l0 50", "none", "#8a8070", 5), 340, 260, 2.0)
    b += rect(1140, 150, 280, 180, "#52483c", 4) + rect(1154, 164, 252, 152, "#7a6e5c") + sofa(1200, 700, 1.5, "#6a5a4a")
    b += table2(700, 560, 560, 160) + stool(500, 760, 1.4) + stool(900, 760, 1.4) + g(path("M-40 0 L40 0 L60 -90 L-60 -90 Z", "#6a5a3c") + path("M-60 -90 q-20 -60 20 -60 l80 0 q40 0 20 60 Z", "#6a5a3c"), 1000, 760, 1.2)
    b += lamp(700, 560, 1.1, "#c8603c") + moisei(1050, 780, 1.5, -1, arm=[(-50, 60), (-80, 30)])
    return b


def solomon_tray():
    b = room("#7a7662", ("#5a4a3a", "#1e140e"), stripe="#6a6652", lit=True, dark=True) + glow(700, 400, 700, "#ffc873", .3)
    b += table2(520, 620, 520, 160, cloth="#d8d0b8") + lamp(520, 620, 1.1, "#c8603c") + samovar(780, 700, .9)
    b += solomon(1050, 880, 1.7, -1, arm=[(-20, 60), (-90, 70)], arm2=[(20, 70), (-60, 80)]) + kuzmichov(310, 880, 1.6, 1) + christopher(520, 880, 1.5, 1)
    return b


def moisei_tea_talk():
    b = room("#7a7662", ("#5a4a3a", "#1e140e"), stripe="#6a6652", dark=True) + glow(700, 420, 800, "#ffc873", .3)
    b += table2(800, 620, 700, 170, cloth="#d8d0b8") + lamp(800, 620, 1.1, "#c8603c") + samovar(1060, 660, .8) + "".join(cup(x, 628, 1.0) for x in (620, 700, 900))
    b += kuzmichov(540, 880, 1.7, 1) + christopher(300, 880, 1.6, 1) + yegor(700, 800, 1.4, 1, sit=False) + moisei(1330, 880, 1.7, -1, arm=[(-30, 50), (-80, 30)], arm2=[(10, 70), (-30, 100)])
    return b


def compressed_air():
    b = room("#7a7662", ("#5a4a3a", "#1e140e"), stripe="#6a6652", dark=True) + glow(800, 420, 800, "#ffc873", .3)
    b += table2(800, 640, 640, 150, cloth="#d8d0b8") + lamp(800, 640, 1.0, "#c8603c")
    b += christopher(560, 880, 1.9, 1, arm=[(70, 60), (120, 20)], arm2=[(60, 80), (100, 40)], tilt=-8) + moisei(1100, 880, 1.8, -1, arm=[(-60, 40), (-90, 40)], arm2=[(-40, 60), (-60, 90)], tilt=10) + solomon(1480, 880, 1.2, -1)
    b += "".join(path(f"M{x} {y} q10 -16 20 0", "none", "#f4d890", 4, op(.8)) for x, y in ((640, 380), (700, 340), (1010, 370), (1060, 330)))
    return b


def counting_money():
    b = room("#7a7662", ("#5a4a3a", "#1e140e"), stripe="#6a6652", dark=True) + glow(800, 520, 800, "#ffc873", .3)
    b += table2(760, 620, 760, 160, cloth="#d8d0b8") + lamp(900, 620, 1.1, "#c8603c") + samovar(1180, 680, .8)
    b += "".join(rect(540 + (i % 5) * 60 + (i // 5) * 20, 584 - (i // 5) * 12, 56, 30, "#cfd8b0" if i % 2 else "#d8c8a0", 2, 'stroke="#8a8a6a" stroke-width="1"') for i in range(12))
    b += kuzmichov(400, 880, 1.8, 1, arm=[(50, 70), (110, 30)]) + christopher(1040, 880, 1.7, -1, arm=[(-50, 70), (-110, 30)]) + yegor(740, 880, 1.3, 1, sit=False, tilt=14) + solomon(1450, 880, 1.2, -1)
    return b


def moisei_wife_bedroom():
    b = room("#8a6e5a", ("#4a3828", "#1a100a"), stripe="#7a5e4a", dark=True) + glow(1000, 400, 600, "#ffc873", .3)
    b += bed(540, 760, 1.9, "#6a4a30", "#8a5a46") + "".join(g(circ(0, 0, 30, "#e4b89a") + path("M-26 -10 q10 -34 38 -22 q16 16 -2 22 Z", "#1c1418") + circ(8, -2, 3, INK), 380 + i * 90, 560 + (i % 2) * 12, 1.0) for i in range(4))
    b += rect(1020, 480, 440, 300, "#5a3e2a", 4) + rect(1040, 500, 400, 140, "#6e4c34") + g(rect(-6, -30, 12, 30, "#f0e8d0") + path("M0 -48 C8 -38 4 -32 0 -30 C-4 -32 -8 -40 0 -48 Z", "#ffd04a"), 1240, 480, 1.4) + glow(1240, 440, 220, "#ffd27a", .6)
    b += rosa(900, 880, 1.8, -1, arm=[(-50, 60), (-110, 20)], arm2=[(-10, 70), (-30, 90)]) + moisei(1450, 880, 1.6, -1, arm=[(-40, 50), (-70, 30)]) + yegor(1180, 880, 1.8, -1)
    return b


def solomon_speaks():
    b = room("#7a7662", ("#5a4a3a", "#1e140e"), stripe="#6a6652", dark=True) + glow(800, 420, 800, "#ffc873", .28)
    b += table2(760, 640, 560, 150, cloth="#d8d0b8") + lamp(700, 640, 1.0, "#c8603c")
    b += solomon(1150, 880, 2.3, -1, arm=[(-50, 60), (-130, 40)], arm2=[(10, 70), (-60, 100)]) + christopher(420, 880, 1.7, 1, arm=[(50, 70), (90, 40)]) + kuzmichov(700, 880, 1.6, 1)
    return b


def moisei_apology():
    b = room("#7a7662", ("#5a4a3a", "#1e140e"), stripe="#6a6652", dark=True) + glow(800, 420, 800, "#ffc873", .28)
    b += table2(760, 640, 560, 150, cloth="#d8d0b8") + lamp(900, 640, 1.0, "#c8603c")
    b += moisei(520, 880, 2.0, 1, arm=[(30, 50), (60, 10)], arm2=[(30, 60), (70, 20)]) + kuzmichov(1150, 880, 1.8, -1) + christopher(1400, 880, 1.6, -1) + yegor(900, 840, 1.1, -1)
    b += g(path("M-70 0 L70 0 L50 -40 L-50 -40 Z", "#7a5a46"), 330, 330, 0)
    return b


def countess_enters():
    b = room("#7a7662", ("#5a4a3a", "#1e140e"), stripe="#6a6652", dark=True) + glow(800, 420, 900, "#ffc873", .3) + rect(180, 150, 300, 380, "#3a2a1c", 4) + rect(194, 164, 272, 352, "#1a1a22")
    b += table2(1100, 640, 460, 150, cloth="#d8d0b8") + lamp(1100, 640, 1.0, "#c8603c")
    b += countess(760, 880, 2.1, 1, arm=[(30, 60), (60, 40)]) + moisei(450, 880, 1.8, 1, tilt=18, arm=[(40, 40), (60, 10)]) + christopher(1230, 880, 1.5, -1, tilt=-6) + kuzmichov(1450, 880, 1.5, -1) + solomon(160, 880, 1.2, 1)
    b += g(path("M-30 0 C-60 -80 -20 -150 60 -120 C60 -60 40 -20 30 0 Z", "#9a9aa6", op(.0)), 0, 0, 1)
    return b


def countess_carriage():
    b = night(17, (1250, 160, 40)) + rect(100, 360, 700, 180, "#a8a28e") + path("M80 364 L300 280 L620 280 L820 364 Z", "#7a4a34") + rect(180, 410, 70, 70, "#ffcf7e") + rect(560, 410, 70, 70, "#ffcf7e") + rect(380, 440, 60, 100, "#3a2a1c") + glow(215, 445, 200, "#ffcf7e", .4)
    b += road(520, 900, 800)
    b += g(path("M-140 -120 L140 -120 L130 -50 L-130 -50 Z", "#1a1a22") + rect(-120, -200, 240, 90, "#222230", 18) + rect(-100, -190, 80, 70, "#9a9aaa", 6) + wheel(-80, -40, 50, "#2a2a30") + wheel(86, -40, 50, "#2a2a30") + rect(-150, -110, 300, 12, "#c8a050"), 900, 880, 1.7)
    b += g(horse(0, 0, 1, 1, "#17141c") + horse(70, -30, .94, 1, "#1a1620"), 1180, 870, 1.0)
    b += g(man(0, 0, 1, 1, coat="#6a2a30", hair="#2a2a30", style="short", sit=True, wide=.9), 1140, 560, 1.0) if False else ""
    b += solomon(300, 880, 1.7, 1, arm=[(30, 70), (70, 60)]) + christopher(620, 760, 1.2, 1, hat=True) + kuzmichov(740, 770, 1.15, 1)
    b += lamp_icon(215, 440, 1.0) if False else ""
    return b


# ------------------------------------------------------------------ chapter IV
def night_ride_box():
    b = sky("dusk", HY + 60) + stars(18, 40, 260) + g(glow(0, 0, 300, "#d8503c", .4), 300, 480, 2.4) + steppe(HY, "#4a4430", "#25221a", "#3a3458", 18, "#2e2a1a") + hill(HY - 20, "#1f1c34", 3, 40)
    b += road(520, 800, 600) + britchka(760, 880, 2.2, 1) if False else road(520, 800, 640)
    b += g(path("M0 0 L260 0 L260 40 L0 40 Z", "#3a2e24") + rect(30, -200, 120, 40, "#4a3a2c", 6), 400, 900, 1.0) if False else ""
    b += deniska(560, 900, 2.6, 1, sit=False, arm=[(40, 70), (100, 90)]) + yegor(900, 900, 3.0, 1, tilt=10, arm=[(10, 50), (-40, 80)])
    b += g(horse(0, 0, 1, 1, "#4a2a18"), 1200, 760, .8) + g(horse(0, 0, 1, 1, "#3a2216"), 1400, 780, .7)
    b += glow(1200, 150, 220, "#f4a060", .5)
    return b


def moonlit_steppe():
    b = night(19, (1100, 200, 66)) + g(path("M0 0 C-30 -40 -20 -90 0 -120 C20 -90 30 -40 0 0 Z", "#0a0a14", op(.9)), 400, 640, 1.8) + "".join(bird(300 + i * 240, 250 + (i % 3) * 40, .9, "#c8c8d8") for i in range(3))
    b += road(520, 800, 640) + britchka(520, 900, 1.2, 1) if False else road(520, 800, 640) + ride(520, 880, 1.0, 1, ("k", "c", "d", "e"))
    b += g(path("M-14 0 L14 0 L10 -110 Q0 -140 -10 -110 Z", "#0a0a12") + circ(0, -130, 16, "#0a0a12"), 1150, 620, 1.4) + g(path("M-14 0 L14 0 L10 -90 Q0 -110 -10 -90 Z", "#0a0a12") + circ(0, -110, 14, "#0a0a12"), 1380, 580, 1.0)
    return b


def moon_rises_figures():
    b = night(20, (1250, 260, 80)) + glow(1250, 260, 500, "#f0e4b0", .25)
    b += "".join(g(path("M-16 0 L16 0 L12 -120 Q0 -150 -12 -120 Z", "#08080e") + circ(0, -142, 17, "#08080e"), x, y, s) for x, y, s in ((300, 660, 1.4), (620, 590, .8), (980, 620, 1.0), (1450, 640, 1.3)))
    b += kurgan(1000, 560, 1.0, "#14162a") + kurgan(200, 540, 1.2, "#14162a") + stone_baba(780, 590, 1.0) + "".join(path(f"M{x} 700 l-6 -50 M{x + 6} 700 l6 -60", "none", "#2e3050", 4) for x in range(40, 1600, 50))
    b += road(520, 800, 640) + ride(700, 880, 1.0, 1)
    return b


def wagon_train_night():
    b = night(21, (1300, 190, 54)) + road(520, 800, 800)
    b += "".join(wagon(300 + i * 520, 840 - i * 8, .95 - i * .05, 1, 3) for i in range(3))
    b += ride(1100, 900, .85, 1, ("k", "c", "d", "e")) if False else ""
    b += panteley(560, 880, 1.7, 1, arm=[(30, 60), (60, 80)]) + kuzmichov(1180, 880, 1.7, -1, arm=[(-40, 60), (-70, 30)]) + deniska(1450, 880, 1.6, -1)
    b += g(britchka(0, 0, 1, -1), 1380, 900, .0)
    return b


def wide_road_sunrise():
    b = day("sunrise", "#d0b46c", "#8a7840", seed=22, sunpos=(1250, 420, 66), cl=2) + road(520, 800, 1400, "#cdb682")
    b += "".join(pole(520 + i * 110 - i * i * 6, 520 + i * 18, .4 + i * .14) for i in range(7))
    b += "".join(path(f"M{520 + i * 110 - i * i * 6} {300 + i * 8} Q{600 + i * 110} {340 + i * 16} {630 + i * 110 - (i + 1) * (i + 1) * 6} {310 + i * 8}", "none", "#2a2a30", 2) for i in range(6)) if False else ""
    b += "".join(bird(560 + i * 90, 560 + i * 14, .6, "#2a2a30") for i in range(5)) if False else ""
    b += wagon(1100, 640, .5, -1, 3) + wagon(900, 620, .42, -1, 3) + "".join(rect(250 + i * 60, 480, 40, 40, "#c8c0a0") + path(f"M{244 + i * 60} 480 L{270 + i * 60} 456 L{296 + i * 60} 480 Z", "#8a5a46") for i in range(5)) + church(200, 500, .5)
    b += g(wagon(0, 0, 1, 1, 3), 500, 900, 1.5) + yegor(420, 480, 1.9, 1, tilt=-8, sit=True) if False else ""
    b += wagon(560, 900, 1.4, 1, 3) + yegor(520, 560, 1.7, 1, sit=True, arm=[(30, 40), (50, 70)])
    return b


def panteley_barefoot():
    b = day("sunrise", "#d0b46c", "#8a7840", seed=23, sunpos=(1300, 400, 60), cl=1) + road(520, 800, 900, "#cdb682")
    b += wagon(900, 840, 1.9, 1, 3) + panteley(520, 860, 2.4, 1, arm=[(30, 60), (60, 90)]) + yegor(1000, 410, 2.2, -1, sit=True, arm=[(-20, 60), (-50, 90)])
    return b


def panteley_three_wits():
    b = day("sunrise", "#d0b46c", "#8a7840", seed=24, sunpos=(1300, 360, 60), cl=1) + road(520, 800, 900, "#cdb682")
    b += g(wagon(0, 0, 1, 1, 3), 1020, 900, 1.9) + panteley(500, 880, 2.6, 1, arm=[(50, 40), (70, 0)], arm2=[(30, 60), (50, 90)]) + yegor(1120, 440, 2.0, -1, sit=True, arm=[(-30, 60), (-40, 90)])
    b += g(path("M0 0 q20 -26 40 0 q20 26 40 0", "none", "#f4e8c0", 5) + path("M0 -30 q20 -26 40 0 q20 26 40 0", "none", "#f4e8c0", 5), 660, 320, 1.0, 1, op(".0"))
    return b


def dymov_snake():
    b = day("noon", "#cdb06a", "#8a7840", seed=25, sunpos=(1300, 130, 52), cl=1) + road(520, 800, 900, "#cdb682")
    b += dymov(640, 840, 2.2, 1, arm=[(60, 40), (120, 70)], arm2=[(50, 30), (90, 10)]) + kiryukha(1000, 860, 1.9, 1, tilt=-8)
    b += grass_snake(1140, 860, 1.0) + vasya(1440, 880, 2.2, -1, arm=[(-30, 70), (-30, 110)], arm2=[(-20, 80), (-10, 110)])
    b += wagon(250, 650, .6, 1) + panteley(1300, 600, .9, -1)
    return b


def carters_trio():
    b = day("noon", "#cdb06a", "#8a7840", seed=26, sunpos=(1300, 130, 52), cl=1) + road(520, 800, 900, "#cdb682")
    b += wagon(1250, 640, .6, -1, 3) + panteley(330, 880, 2.2, 1, arm=[(30, 60), (50, 90)]) + emelyan(780, 880, 2.2, 1, arm=[(50, 20), (90, -30)], arm2=[(-30, 80), (-40, 110)]) + vasya(1180, 880, 2.2, -1)
    b += "".join(path(f"M{820 + i * 50} {470 + i * 6} l0 -26 q10 -10 10 8", "none", "#fff2c0", 4) for i in range(0)) + g(path("M0 0 q10 -30 22 -4 M26 0 q8 -36 22 -6", "none", "#f4e8c0", 4), 940, 300, 1.4)
    return b


def well_with_crane():
    b = day("noon", "#cdb06a", "#8a7840", seed=27, sunpos=(1300, 130, 52), cl=1) + road(520, 800, 900, "#cdb682") + church(200, 560, .8) + "".join(hut(500 + i * 120, 560 - i * 4, .4 + .0) for i in range(4))
    b += well(900, 760, 1.8) + kiryukha(1100, 900, 1.9, -1, tilt=40, arm=[(-30, 60), (-70, 70)]) + dymov(520, 900, 2.0, 1, arm=[(50, 70), (100, 90)]) + yegor(1380, 900, 1.9, -1)
    b += wagon(1450, 640, .5, -1, 2)
    return b


def vasya_sees_fox():
    b = day("noon", "#cdb06a", "#8a7840", seed=28, sunpos=(1250, 130, 52), cl=1) + road(520, 800, 900, "#cdb682")
    b += vasya(520, 900, 2.4, 1, arm=[(50, 40), (90, 10)]) + g(ell(0, -30, 44, 22, "#d4682c") + circ(48, -40, 16, "#d4682c") + path("M58 -50 L66 -66 L72 -46 Z", "#d4682c") + path("M-44 -34 q-40 -20 -50 -2 q20 8 50 6 Z", "#f4f0e8") + "".join(rect(a, -20, 6, 20, "#3a2418") for a in (-20, -4, 18, 30)), 1100, 600, 1.0)
    b += panteley(900, 780, 1.1, -1) + kiryukha(760, 780, 1.0, -1) + wagon(1380, 700, .8, -1, 3)
    return b


# ------------------------------------------------------------------ chapter V
def river_scene(sk="noon"):
    b = sky(sk, HY - 40) + clouds(30, 2, 40, 200) + rect(0, HY - 40, W, 40, "#8a7a4a") + vgrad(0, HY - 10, W, 200, "#5a98c0", "#3a78a0") + vgrad(0, HY + 190, W, H - HY - 190, "#bba76a", "#8a7440") + tufts(31, 740, 880, 30, "#7a6a34")
    b += "".join(path(f"M{x} {HY + 30 + (x % 5) * 30} q40 -8 80 0", "none", "#d8ecf4", 3, op(.7)) for x in range(40, 1600, 120)) + willow(240, 700, 1.6) + willow(1380, 690, 1.3)
    return b


def bathing_river():
    b = river_scene() + "".join(path(f"M{1000 + i * 60} {HY + 120} l-4 -90 M{1010 + i * 60} {HY + 120} l4 -80", "none", "#7a9a4a", 6) + ell(1005 + i * 60, HY + 24, 8, 22, "#c8a050") for i in range(8))
    b += wagon(430, 810, 1.1, 1, 3) + g(circ(0, 0, 26, "#e4b89a") + path("M-24 -6 q14 -34 44 -10 q-24 -4 -44 10 Z", "#d8b062") + path("M-40 36 q40 -30 80 0", "none", "#ece4d2", 18), 800, HY + 70, 1.5) + g(circ(0, 0, 26, "#e4b89a") + path("M-24 -6 q14 -34 44 -10 Z", "#18141a"), 1020, HY + 110, 1.4)
    b += g(circ(0, 0, 18, "#e4b89a") + path("M-18 -4 q10 -24 32 -8 Z", "#7a5a3a"), 600, HY + 130, 1.4) + g(man(0, 0, 1, 1, coat="#e8d8b8"), 0, 0, 0)
    b += yegor(1250, HY + 90, 1.6, -1, coat="#e4b89a", trousers="#e4b89a", tilt=-20, arm=[(-30, 50), (-60, 40)]) + g(path("M-60 0 q30 -60 60 0 q30 60 60 0", "none", "#fff", 5, op(.5)), 1230, HY + 100, 1.0)
    return b


def fishing_seine():
    b = river_scene("noon") + "".join(path(f"M{300 + i * 220} {HY + 60} q-40 70 0 90 M{300 + i * 220} {HY + 60} q40 70 0 90", "none", "#8a7a5a", 3) for i in range(0))
    b += g(path("M0 0 Q200 90 400 0", "none", "#5a4a30", 6) + "".join(line(20 + i * 20, 8 + math.sin(i / 3) * 44, 20 + i * 20, 70 + math.sin(i / 3) * 44, "#8a7a5a", 2, op(.8)) for i in range(0, 20)), 820, HY + 120, 1.3)
    b += dymov(760, HY + 150, 1.7, 1, tilt=-20, arm=[(50, 70), (90, 100)]) + kiryukha(1050, HY + 190, 1.6, -1, tilt=20, arm=[(-40, 60), (-70, 90)]) + stepka(1320, HY + 130, 1.5, -1, arm=[(-30, 60), (-30, 80)])
    b += panteley(280, 840, 1.7, 1, sit=True, hat=None) if False else panteley(260, 860, 1.5, 1) + vasya(520, 860, 1.5, 1) + emelyan(1450, HY + 120, 1.0, -1, tilt=14)
    return b


def bucket_of_fish():
    b = day("noon", "#cdb06a", "#8a7840", seed=33, sunpos=(1300, 130, 52), cl=1) + willow(1300, 700, 1.5)
    b += g(path("M-90 0 L90 0 L70 -150 L-70 -150 Z", "#6a6a74") + ell(0, -150, 70, 18, "#3a5a6a") + ell(-20, -158, 36, 8, "#a8b8c0") + ell(30, -156, 20, 7, "#c8a050") + path("M40 -150 q30 -20 52 -2 q-20 14 -52 2 Z", "#d4682c"), 760, 800, 2.2)
    b += stepka(380, 900, 2.1, 1, arm=[(50, 70), (100, 90)], arm2=[(40, 80), (110, 100)]) + vasya(1180, 900, 2.3, -1, arm=[(-40, 60), (-70, 30)]) + yegor(1450, 900, 1.9, -1)
    return b


def village_church():
    b = room("#a8987a", ("#6a5a3c", "#2a2010"), fy=700) + glow(800, 360, 800, "#ffd890", .4)
    b += rect(520, 60, 560, 600, "#3a2a1c", 6) + rect(540, 80, 520, 560, "#c8a050") + "".join(rect(560 + i * 125, 100 + (i % 2) * 20, 100, 200, "#e8c070", 4, 'stroke="#8a6a30" stroke-width="3"') + circ(610 + i * 125, 170 + (i % 2) * 20, 28, "#d8b060") for i in range(4)) + rect(540, 420, 520, 100, "#8a6a30", 0, op(.5))
    b += "".join(g(rect(-3, -60, 6, 60, "#f4e8c0") + path("M0 -78 C8 -66 4 -62 0 -60 C-4 -62 -8 -68 0 -78 Z", "#ffd04a"), 580 + i * 110, 640, 1.0) for i in range(5)) + "".join(glow(580 + i * 110, 590, 100, "#ffc873", .5) for i in range(5))
    b += "".join(man(x, 900, s, 1, coat=c, hair="#4a3a2a", style="short") for x, s, c in ((150, 2.0, "#8a7a62"), (330, 1.8, "#6a7a8a"), (1250, 2.0, "#7a6a52"), (1450, 1.9, "#9a8a6a")))
    b += emelyan(900, 900, 1.9, -1, tilt=0) + yegor(730, 900, 1.6, 1)
    return b


def village_shop():
    b = room("#9a8460", ("#5a4630", "#20140c"), fy=620, stripe="#8a7450", dark=True) + glow(800, 500, 800, "#ffc873", .2)
    b += rect(150, 440, 1300, 30, "#4a3424") + rect(150, 440, 1300, 300, "#6a4a30", 0, op(.9)) + "".join(rect(190 + i * 130, 340, 100, 90, ["#c8a050", "#a8483a", "#6a8a5a", "#d8c8a0"][i % 4], 6) for i in range(9))
    b += "".join(g(rect(-40, -60, 80, 60, "#5a3a28", 6) + line(-40, -30, 40, -30, "#3a2418", 4), 220 + i * 190, 600, 1.0) for i in range(1)) + "".join(path(f"M{1120 + i * 40} 240 q-8 60 8 110", "none", "#6a4a30", 10) for i in range(5))
    b += g(circ(0, 0, 8, "#c8a050") + rect(-1, 0, 2, 40, "#8a6a30"), 540, 330, 0)
    b += g(table2(0, 0, 600, 100, "#4a3424") + samovar(0, 0, 0) + path("M-50 0 L50 0 L40 -70 L-40 -70 Z", "#b8483a") + ell(0, -70, 40, 8, "#8a3a2a") + circ(-76, -44, 26, "#e8dcc0") + circ(76, -44, 26, "#d8c8a0"), 900, 560, 0)
    b += table2(960, 580, 600, 200, "#4a3424") + g(path("M-40 0 L40 0 L36 -66 L-36 -66 Z", "#b8483a") + ell(0, -66, 38, 8, "#8a3a2a") + rect(40, -56, 36, 18, "#d8d0c0"), 1100, 580, 1.2)
    b += g(man(0, 0, 1, 1, coat="#7a5a46", hair="#4a2a1a", style="short", beard=("#4a2a1a", 56), wide=1.35, tall=.98, apron=True), 1260, 900, 1.9) + yegor(480, 900, 1.9, 1, arm=[(30, 50), (60, 60)])
    return b


def fish_porridge():
    b = night(34, (1350, 160, 48), red=False, ground=("#3a3220", "#16120a")) + glow(800, 700, 700, "#ff9a3a", .35) + road(520, 800, 800, "#4a4230")
    b += fire(800, 790, 2.0) + kettle(800, 770, 1.9) + stepka(640, 860, 1.7, 1, arm=[(40, 60), (90, 40)]) + dymov(1010, 880, 1.8, -1) + kiryukha(1230, 900, 1.6, -1, sit=False) + vasya(440, 900, 1.8, 1) + emelyan(1450, 900, 1.5, -1)
    b += panteley(200, 880, 1.5, 1) + yegor(900, 900, 1.2, -1)
    return b


def past_splendour_talk():
    b = night(35, (1350, 160, 48)) + glow(800, 740, 700, "#ff9a3a", .35) + road(520, 800, 800, "#4a4230")
    b += fire(800, 810, 1.7) + kettle(800, 790, 1.5) + panteley(380, 900, 2.3, 1, arm=[(50, 40), (90, 10)]) + emelyan(1180, 900, 2.0, -1, arm=[(-30, 60), (-60, 20)]) + yegor(880, 900, 1.5, 1)
    b += wagon(1350, 700, .7, -1, 3) + vasya(1500, 900, 1.5, -1) + dymov(640, 900, 1.7, 1)
    return b


# ------------------------------------------------------------------ chapter VI
def cart_sunset_stars():
    b = sky("dusk", HY + 60) + stars(36, 90, 330) + glow(800, 520, 900, "#f09860", .35) + steppe(HY, "#4a4430", "#25221a", "#5a4a68", 36, "#2e2a1a") + road(520, 800, 640, "#6a5a40")
    b += wagon(800, 880, 1.8, 1, 3) + yegor(760, 440, 2.0, 1, sit=True, tilt=-10, arm=[(20, 50), (40, 70)]) + panteley(380, 880, 1.8, 1)
    b += g(path("M0 0 L80 -20 L160 0 L80 -10 Z", "#ffb878", op(.6)), 1200, 200, 2.0, 1, op(".0"))
    b += path("M1100 240 C1180 200 1280 200 1360 260 C1280 230 1180 240 1100 240 Z", "#e8a060", e=op(.7))
    return b


def night_fire_cross():
    b = night(37, (1250, 160, 52)) + road(520, 800, 800, "#4a4230") + glow(500, 700, 700, "#ff9a3a", .35)
    b += cross(1250, 640, 1.6, 8) + cross(240, 600, 1.0, -6) + fire(560, 790, 1.8) + kettle(560, 770, 1.6) + stepka(400, 880, 1.7, 1) + dymov(760, 900, 1.8, -1, sit=False, tilt=0)
    b += panteley(930, 900, 1.7, -1) + emelyan(1100, 900, 1.6, -1) + yegor(660, 900, 1.2, 1) + wagon(1400, 800, .7, -1, 3)
    return b


def lonely_grave():
    b = night(38, (1100, 180, 60)) + road(520, 800, 800, "#4a4230") + cross(800, 640, 2.8, 6) + glow(800, 520, 500, "#e8e0c0", .12) + glow(420, 780, 600, "#ff9a3a", .3)
    b += fire(430, 830, 1.5) + dymov(250, 900, 1.9, 1, sit=False, tilt=0) + panteley(1050, 900, 1.9, -1) + kiryukha(1240, 900, 1.6, -1) + yegor(640, 900, 1.3, 1)
    return b


def robbers_cellar():
    b = vgrad(0, 0, W, H, "#0c0a14", "#2a1a1a") + rect(0, 560, W, 340, "#1a1210") + "".join(line(0, 560 + i * 30, W, 560 + i * 30, "#2a1c18", 3) for i in range(12))
    b += g(rect(-300, -240, 600, 240, "#1c1814") + rect(-270, -220, 540, 200, "#2a2220") + "".join(line(-270 + i * 60, -220, -270 + i * 60, -20, "#0a0a0c", 8) for i in range(10)), 800, 460, 1.5)
    b += glow(800, 560, 500, "#ffb04a", .45) + g(rect(-30, -80, 60, 80, "#5a3a24", 6) + rect(-8, -126, 16, 46, "#c8a050") + path("M0 -150 C10 -136 6 -128 0 -126 C-6 -128 -12 -138 0 -150 Z", "#ffd04a"), 800, 780, 1.6)
    b += "".join(g(man(0, 0, 1, 1, coat="#b8302c", trousers="#2a2a34", hair="#18141a", style="short", moust="#18141a", arm=[(20, 40), (60, 20)]) + line(60, -250, 120, -330, "#c8c8d0", 6), x, 900, s) for x, s in ((260, 1.5), (520, 1.7), (1080, 1.7), (1330, 1.5)))
    b += g(rect(-4, -40, 8, 50, "#3a2a1c"), 100, 100, 0) + panteley(800, 340, .9, 1) if False else ""
    return b


def knives_in_cellar():
    b = vgrad(0, 0, W, H, "#0c0a14", "#2a1a1a") + glow(800, 600, 700, "#ffb04a", .4)
    b += g(path("M-300 0 C-300 -280 300 -280 300 0 Z", "#1a1410") + "".join(line(-200 + i * 80, -10, -200 + i * 80, -170, "#2a2018", 6) for i in range(6)), 800, 360, 1.4, 1, op(".0"))
    b += "".join(g(man(0, 0, 1, 1, coat="#b8302c", trousers="#2a2a34", hair="#18141a", style="short", moust="#18141a", arm=[(30, 50), (60, 20)], arm2=[(20, 60), (50, 30)]) + path("M60 -240 L130 -300 L136 -290 L70 -226 Z", "#c8c8d0"), x, y, s) for x, y, s in ((300, 900, 2.0), (800, 880, 2.2), (1280, 900, 2.0)))
    b += g(ell(0, 0, 60, 16, "#2a1a10") + rect(-40, -90, 80, 90, "#6a4a2c", 6) + rect(-40, -60, 80, 8, "#3a2a1c"), 800, 900, 0.0)
    return b


def cook_woman_warns():
    b = night(39, (1300, 150, 44)) + rect(300, 300, 1000, 270, "#5a4a3c") + path("M270 304 L460 220 L1140 220 L1330 304 Z", "#3a2a22") + rect(380, 380, 90, 100, "#ffcf7e") + glow(425, 430, 260, "#ffcf7e", .4) + rect(980, 380, 90, 100, "#1a1620") + rect(700, 420, 100, 150, "#2a1c14")
    b += g(rect(0, 0, 360, 40, "#3a2a1c") + rect(20, -120, 320, 120, "#4a3a2c") + rect(150, -90, 100, 90, "#2a1c14") + path("M0 -120 L180 -190 L360 -120 Z", "#2a1c14"), 160, 740, 1.2)
    b += g(woman(0, 0, 1, 1, dress="#e8e0d0", hair="#4a3a2a", style="scarf", arm=[(30, 40), (50, 10)], arm2=[(10, 60), (20, 40)]), 940, 900, 1.9) + g(path("M0 0 q18 -34 36 0", "none", "#f4e8c0", 4), 880, 480, 0)
    b += panteley(1280, 900, 1.9, -1, arm=[(-30, 60), (-60, 40)]) + g(path("M-70 0 L70 0 L60 -80 L-60 -80 Z", "#6a4a34") + rect(-80, -90, 160, 16, "#4a3424", 4), 500, 780, 1.4)
    return b


def silence_at_fire():
    b = night(40, (1350, 150, 46)) + road(520, 800, 800, "#4a4230") + glow(800, 760, 700, "#ff9a3a", .3)
    b += fire(800, 830, 1.5) + cross(1380, 600, 1.1, 8) + cross(200, 580, .9, -6) + dymov(520, 900, 1.9, 1, sit=False) + panteley(1090, 900, 1.9, -1, arm=[(-20, 70), (-30, 100)]) + stepka(660, 900, 1.5, 1) + vasya(1320, 900, 1.7, -1) + kiryukha(420, 900, 1.5, 1)
    return b


def vasya_hears_steps():
    b = night(41, (1250, 180, 50)) + road(520, 800, 800, "#4a4230") + glow(500, 800, 700, "#ff9a3a", .28)
    b += fire(480, 840, 1.4) + vasya(760, 900, 2.5, 1, arm=[(30, 60), (40, 100)], tilt=0) + panteley(300, 900, 1.8, 1) + dymov(1030, 900, 1.8, -1) + yegor(660, 760, 1.0, 1)
    b += g(path("M-14 0 L14 0 L10 -100 Q0 -126 -10 -100 Z", "#d8d8e0", op(.55)) + circ(0, -122, 16, "#d8d8e0", op(.55)), 1380, 610, 1.1)
    return b


def konstantin_appears():
    b = night(42, (1300, 150, 46)) + road(520, 800, 800, "#4a4230") + glow(520, 780, 700, "#ff9a3a", .3)
    b += fire(520, 850, 1.5) + konstantin(1020, 900, 2.5, -1, arm=[(-30, 60), (-50, 90)], arm2=[(-10, 80), (-30, 110)]) + g(bustard(0, 0, 1.2, 1), 1180, 880, 1.0, 1, op(".0"))
    b += g(circ(1020, 468, 0, "#fff"), 0, 0, 1) + g(path("M-70 0 Q0 28 70 0", "none", "#f8f2d8", 7), 1038, 568, 1.0, 1, op(".0"))
    b += panteley(330, 900, 1.8, 1) + dymov(660, 900, 1.8, 1) + kiryukha(240, 900, 1.5, 1) + vasya(1450, 900, 1.5, -1)
    b += g(bustard(0, 0, 1, 1), 780, 890, 1.2) + gun(1100, 640, 1.2, -1)
    return b


def konstantin_in_love():
    b = night(43, (1250, 160, 50)) + road(520, 800, 800, "#4a4230") + glow(780, 780, 700, "#ff9a3a", .3)
    b += fire(780, 850, 1.5) + konstantin(560, 900, 2.5, 1, arm=[(50, 30), (110, -10)], arm2=[(20, 80), (30, 110)]) + panteley(1000, 900, 1.8, -1) + dymov(1180, 900, 1.9, -1, sit=False) + kiryukha(1380, 900, 1.6, -1) + vasya(240, 900, 1.5, 1)
    b += g(path("M0 0 C-30 -30 -60 -10 0 40 C60 -10 30 -30 0 0 Z", "#e8486a", op(.9)), 560, 330, 1.0)
    return b


def konstantin_courtship():
    b = day("evening", "#b8b868", "#7a8a48", seed=44, sunpos=(1250, 420, 60), cl=2) + river_scene("evening")[0:0]
    b += vgrad(0, HY + 100, W, 140, "#6a98b8", "#4a7898") + "".join(path(f"M{x} {HY + 150 + (x % 4) * 14} q30 -6 60 0", "none", "#d8ecf4", 3, op(.7)) for x in range(40, 1600, 110)) + willow(1380, 760, 1.4)
    b += konstantin(520, 900, 2.5, 1, arm=[(60, 40), (130, 10)], arm2=[(30, 70), (70, 80)]) + woman(980, 900, 2.0, -1, dress="#c04a5a", hair="#3a2a1c", style="bun", arm=[(-20, 60), (-50, 70)])
    b += woman(1250, 860, 1.3, -1, dress="#e8e0d0", hair="#6a4a2a", style="scarf") + man(1480, 860, 1.4, -1, coat="#e8e0d0", hair="#4a3a2a", style="short")
    b += g(path("M0 0 C-14 -14 -30 -4 0 22 C30 -4 14 -14 0 0 Z", "#e8486a"), 760, 380, 1.4)
    return b


def emelyan_cannot_sing():
    b = night(45, (1250, 160, 50)) + road(520, 800, 800, "#4a4230") + glow(800, 800, 600, "#ff9a3a", .25)
    b += g(path("M-4 0 Q0 -3 4 0 Z", "none"), 0, 0, 0) + fire(800, 860, 1.2) + emelyan(560, 900, 2.9, 1, arm=[(60, 20), (110, -40)], arm2=[(-40, 20), (-90, -30)], tilt=-6) + konstantin(1080, 900, 1.9, -1) + panteley(1280, 900, 1.6, -1) + dymov(260, 900, 1.6, 1) + kiryukha(1460, 900, 1.5, -1)
    b += cross(1500, 600, 1.0, 8)
    return b


def yegorushka_dreams_countess():
    b = night(46, (1300, 150, 46)) + g(rect(0, 0, 700, 60, "#6a5a3a") + wagon(0, 0, 0, 1, 3), 0, 0, 0)
    b += wagon(560, 900, 2.2, 1, 3) + yegor(520, 340, 2.2, 1, sit=True, tilt=0, arm=[(30, 40), (50, 20)])
    b += glow(1150, 340, 420, "#ffd8a0", .3) + countess(1150, 700, 2.4, -1, arm=[(-30, 60), (-60, 50)]) + g(ell(0, 0, 30, 30, "#ffd8a0", op(.0)), 0, 0, 1)
    b += g(circ(0, 0, 90, "none", 'stroke="#f4d890" stroke-width="4"') + path("M0 -60 L0 0 L40 28", "none", "#f4d890", 5) + path("M-26 -90 q26 -40 52 0", "none", "#f4d890", 6), 1480, 360, 1.0, 1, op(".6"))
    return b


def dawn_armenian_farms():
    b = day("dawn", "#c8aa60", "#8a7840", seed=47, sunpos=(1300, 500, 60), cl=2)
    b += "".join(rect(280 + i * 150, 470, 120, 56, "#e8dcc4") + path(f"M{270 + i * 150} 470 L{340 + i * 150} 436 L{410 + i * 150} 470 Z", "#b8583a") for i in range(4)) + rect(280, 480, 560, 40, "#d8ccb0", 0, op(.0))
    b += road(520, 600, 600) + varlamov(1000, 840, 1.7, -1, arm=[(-20, 60), (-40, 90)]) + panteley(500, 880, 1.7, 1) + wagon(250, 640, .6, 1, 3) + wagon(150, 620, .5, 1, 3)
    b += g(horse(0, 0, 1, -1, "#8a6a40"), 1100, 800, 1.0)
    b += varlamov(1000, 640, 1.2, -1, sit=True) if False else ""
    return b


def varlamov_rides_past():
    b = day("sunrise", "#d0b46c", "#8a7840", seed=48, sunpos=(1300, 420, 62), cl=1) + road(520, 800, 900, "#cdb682")
    b += g(horse(0, 0, 1, -1, "#6a3a22") + g(varlamov(0, 0, 1, 1, sit=True, tilt=0), 20, -150, .95), 640, 860, 1.8, 1) + g(path("M0 0 q30 -20 70 -10", "none", "#3a2a1c", 6), 900, 500, 0) + wagon(1250, 620, .6, 1, 3) + wagon(1100, 604, .5, 1, 3)
    b += panteley(1360, 900, 1.9, 1) + yegor(1000, 440, 1.2, -1, sit=True)
    return b


# ------------------------------------------------------------------ chapter VII (the storm)
def camp_sultry():
    b = sky("dusk", HY + 60) + stars(49, 40, 260) + moon(1100, 250, 70, red=True) + steppe(HY, "#4a3e30", "#25201a", "#5a4650", 49, "#2e2a1a") + road(520, 800, 640, "#5a4a38")
    b += glow(500, 800, 600, "#ff9a3a", .28) + fire(500, 850, 1.3) + dymov(300, 900, 1.8, 1, sit=False, tilt=0) + panteley(740, 900, 1.8, -1) + emelyan(1010, 900, 1.8, -1) + vasya(1220, 900, 1.8, -1) + yegor(620, 900, 1.2, 1)
    b += g(path("M0 0 q40 -8 80 0", "none", "#d8c8a0", 3, op(.4)), 1200, 300, 1.0)
    return b


def dymov_throws_spoon():
    b = night(50, (1300, 150, 50)) + road(520, 800, 800, "#4a4230") + glow(780, 800, 600, "#ff9a3a", .3)
    b += fire(780, 860, 1.3) + dymov(520, 900, 2.5, 1, arm=[(70, 20), (140, -40)], arm2=[(30, 50), (50, 70)]) + emelyan(1090, 900, 2.3, -1, arm=[(-20, 60), (-30, 90)], tilt=6) + panteley(1380, 900, 1.7, -1) + vasya(260, 900, 1.6, 1)
    b += g(path("M0 0 L40 -10 L56 0 L40 6 Z", "#c8a050") + circ(60, -2, 8, "#c8a050"), 700, 300, 1.2) + g(path("M0 0 q40 -60 100 -50", "none", "#fff4c0", 3, op(.4)), 640, 380, 1.0)
    return b


def yegorushka_cries_beat_him():
    b = night(51, (1300, 150, 50)) + road(520, 800, 800, "#4a4230") + glow(520, 800, 600, "#ff9a3a", .3) + fire(520, 860, 1.2)
    b += yegor(1000, 900, 2.9, -1, tilt=-6, arm=[(-30, 40), (-70, 20)], arm2=[(10, 50), (30, 20)]) + dymov(560, 900, 2.4, 1, sit=False, arm=[(20, 70), (30, 100)])
    b += g(path("M0 0 l6 14 l-12 0 Z", "#9ac8f0"), 880, 420, 1.2, 1, op(".9")) + g(path("M0 0 l5 12 l-10 0 Z", "#9ac8f0"), 940, 380, 1.0, 1, op(".9")) + lightning(1400, 60, 1.2)
    return b


def dymov_skushno():
    b = night(52, (1300, 150, 50)) + dark_clouds(52, 3, 0, 160) + road(520, 800, 800, "#4a4230")
    b += wagon(800, 880, 1.9, 1, 3) + yegor(760, 440, 2.0, 1, sit=True, arm=[(20, 50), (40, 70)]) + dymov(1130, 900, 2.4, -1, arm=[(-30, 60), (-60, 90)]) + lightning(1400, 100, 1.0)
    return b


def storm_gathers():
    b = sky("storm", HY + 60) + dark_clouds(53, 7, 0, 330) + steppe(HY, "#4a4430", "#25221a", "#3a3448", 53, "#2e2a1a") + road(520, 800, 640, "#5a4a38")
    b += lightning(1100, 150, 1.5) + lightning(380, 200, 1.0, "#d8e0ff") + moon(250, 140, 40, red=True)
    b += wagon(360, 900, 1.7, 1, 3) + wagon(950, 860, 1.4, 1, 3) + panteley(1180, 900, 1.8, -1) + emelyan(1380, 900, 1.7, -1, tilt=0)
    b += "".join(tumbleweed(200 + i * 300, 640 + (i * 41) % 120, 1.0) for i in range(5))
    return b


def lightning_road():
    b = sky("dark", HY + 60) + dark_clouds(54, 8, 0, 360) + steppe(HY, "#403a2c", "#1c1a14", "#2a2a40", 54, "#28261a") + road(520, 800, 640, "#4a4034")
    b += lightning(900, 60, 2.2) + g(rect(-1000, -1000, 3000, 3000, "#e8f0ff", 0, op(.08)), 0, 0, 1)
    b += wagon(560, 900, 2.0, 1, 3) + yegor(520, 440, 2.0, 1, sit=True, tilt=0, coat="#c8342c", arm=[(20, 40), (40, 20)]) + g(path("M-60 0 Q0 -50 60 0 Z", "#6a5a3c"), 520, 470, 1.6)
    b += panteley(1100, 900, 1.8, -1, tilt=0)
    return b


def thunder_crash():
    b = sky("dark", HY + 60) + dark_clouds(55, 9, 0, 400) + steppe(HY, "#403a2c", "#1c1a14", "#2a2a40", 55, "#28261a") + road(520, 800, 640, "#4a4034")
    b += lightning(500, 20, 2.6) + lightning(1250, 120, 1.7, "#d8e0ff") + glow(800, 400, 900, "#d8e4ff", .18)
    b += wagon(900, 900, 2.0, 1, 3) + g(yegor(0, 0, 1, 1, sit=True, tilt=0) + path("M-90 0 Q0 -70 90 0 Z", "#6a5a3c"), 860, 480, 2.0, 1)
    return b


def three_giants():
    b = sky("dark", HY + 60) + dark_clouds(56, 8, 0, 360) + steppe(HY, "#403a2c", "#1c1a14", "#2a2a40", 56, "#28261a") + road(520, 800, 640, "#4a4034") + lightning(300, 60, 1.6)
    b += "".join(g(path("M-70 0 L70 0 L50 -300 Q0 -380 -50 -300 Z", "#0a0a12") + circ(0, -380, 40, "#0a0a12") + line(90, -100, 160, -560, "#8a8a98", 7) + path("M150 -540 L172 -620 L184 -540 Z", "#cfd4e0"), x, y, s) for x, y, s in ((1000, 880, 1.2), (1250, 840, 1.0), (1450, 800, .85)))
    b += wagon(480, 900, 1.9, 1, 3) + g(path("M-30 0 L30 0 L26 -100 Q0 -130 -26 -100 Z", "#9a8a6a") + circ(0, -126, 16, "#e4b89a"), 760, 520, 1.6)
    b += yegor(460, 480, 1.6, 1, sit=True, tilt=0)
    return b


def hut_old_woman():
    b = room("#6a5a46", ("#4a3828", "#1a100a"), fy=660, stripe="#5a4a38", dark=True) + glow(1150, 500, 700, "#ffc873", .35)
    b += rect(150, 140, 190, 190, "#2a2420", 4) + rect(160, 150, 170, 170, "#1a2036") + lightning(250, 150, .5) + rect(244, 150, 8, 170, "#2a2420") + rect(160, 230, 170, 8, "#2a2420")
    b += g(rect(-280, -190, 560, 190, "#d8d0b8", 0) + rect(-280, -190, 560, 40, "#c8b890"), 1160, 660, 1.1, 1, op(".0")) + rect(1020, 520, 440, 20, "#6a4a30", 4) + rect(1040, 540, 14, 120, "#5a3a24") + rect(1420, 540, 14, 120, "#5a3a24")
    b += g(rect(-3, -60, 6, 60, "#f4e8c0") + path("M0 -78 C8 -66 4 -62 0 -60 C-4 -62 -8 -68 0 -78 Z", "#ffd04a"), 1240, 520, 1.1) + glow(1240, 450, 160, "#ffd27a", .6)
    b += g(path("M-150 0 L150 0 L140 -50 L-140 -50 Z", "#8a7a5a") + path("M-140 -50 Q-60 -90 0 -60 Q60 -80 140 -50 Z", "#a89a78"), 560, 830, 1.5) if False else ""
    b += granny(480, 900, 2.2, 1, arm=[(40, 70), (80, 80)], arm2=[(30, 70), (60, 100)]) + yegor(850, 900, 2.0, 1, tilt=-6, coat="#cfa890", arm=[(10, 60), (20, 90)]) + panteley(1330, 880, 1.7, -1)
    return b


def melon_and_knife():
    b = room("#6a5a46", ("#4a3828", "#1a100a"), fy=680, stripe="#5a4a38", dark=True) + glow(800, 500, 700, "#ffc873", .35)
    b += table2(800, 600, 760, 200, "#6a4a30") + g(ell(0, -40, 90, 50, "#5a8a3a") + path("M-70 -60 q70 -50 140 0", "none", "#2a5a2a", 6) + path("M-30 -86 q30 20 60 0", "none", "#2a5a2a", 5), 560, 590, 1.2) + g(ell(0, -30, 70, 44, "#e8c050") + path("M-50 -50 q50 -30 100 0", "none", "#c89a30", 4), 740, 600, 1.2)
    b += g(path("M0 0 L180 -16 L190 -2 L10 14 Z", "#d8d8e0") + rect(-50, -8, 54, 18, "#3a2a1c", 4), 960, 590, 1.0) + lamp(1250, 620, 1.0, "#c8603c")
    b += granny(300, 900, 2.2, 1, arm=[(50, 60), (100, 60)], arm2=[(30, 70), (60, 100)]) + yegor(1180, 900, 1.9, -1, sit=False, tilt=4, arm=[(-20, 60), (-40, 90)]) + g(ell(0, 0, 160, 30, "#8a7a5a") + rect(-150, -26, 300, 30, "#6a5a3a", 14) + circ(-100, -34, 18, "#e4b89a"), 1250, 800, 0.0)
    return b


def fever_dreams():
    b = vgrad(0, 0, W, H, "#1a1030", "#4a2a3a") + glow(800, 500, 900, "#ff8a5a", .2)
    b += mill(1000, 800, 2.8, 1, 10) + tit(560, 760, 2.4, 1) + g(christopher(0, 0, 1, 1, hat=False, coat="#d8b848", arm=[(60, 30), (110, 0)]), 330, 820, 1.9) + g(path("M0 0 q20 -14 40 0 q20 14 40 0", "none", "#8ac8f0", 5), 420, 440, 1.0)
    b += bed(1330, 880, 1.2, "#6a4a30", "#8a5a46") if False else ""
    b += yegor(1330, 900, 1.6, -1, tilt=60, coat="#c8342c") + "".join(circ(200 + i * 150, 120 + (i * 77) % 200, 4 + i % 3, "#f4e0a0", op(.7)) for i in range(10))
    return b


def cowshed_dog():
    b = rect(0, 0, W, H, "#4a3c2c") + "".join(rect(x, 0, 14, H, "#3a2e20", 0, op(.7)) for x in range(0, W, 110)) + glow(1200, 340, 600, "#d8e0c0", .25)
    b += rect(1020, 140, 340, 560, "#c8d0b0", 0, op(.35)) + rect(0, 700, W, 200, "#3a2c1c") + "".join(path(f"M{x} 720 q{(x % 3) * 10 - 10} -30 {(x % 5) * 6 - 12} -50", "none", "#7a6a40", 4) for x in range(20, 1600, 40))
    b += g(ell(0, 0, 160, 40, "#4a3a28") + ell(-30, -30, 90, 40, "#5a4630"), 340, 800, 1.6) + yegor(380, 760, 2.4, 1, sit=True, tilt=8, arm=[(30, 60), (40, 90)])
    b += dog(1020, 880, 2.5, -1) + g(path("M0 0 q10 -26 20 0", "none", "#8a6a44", 5), 620, 560, 0)
    return b


def bridge_steamer_city():
    b = sky("evening", HY + 60) + clouds(57, 3, 40, 240) + vgrad(0, 440, W, 460, "#7a96b0", "#4a6a8a")
    b += path("M900 620 L1500 330 L1600 330 L1600 620 Z", "#8a7a64") + "".join(rect(1020 + (i % 6) * 90, 330 + (i // 6) * 40, 64, 56, ["#e8dcc4", "#d8c8a4", "#c8b890"][i % 3]) + path(f"M{1014 + (i % 6) * 90} {330 + (i // 6) * 40} l38 -22 l38 22 Z", "#a8583a") for i in range(12)) + church(1200, 330, .9) + church(1440, 380, .7)
    b += g(path("M-120 0 L120 0 L100 -40 L-100 -40 Z", "#2a2a34") + rect(-60, -100, 60, 60, "#e8e0d0") + rect(20, -150, 24, 110, "#2a2a34") + path("M0 -170 q30 -50 -10 -100 q50 -30 40 -80", "none", "#c8c8d0", 36, op(.6)), 420, 620, 1.5)
    b += rect(0, 700, W, 40, "#3a3a44") + "".join(rect(60 + i * 180, 740, 30, 160, "#2a2a30") for i in range(9)) + rect(0, 760, W, 24, "#5a4a3a")
    b += wagon(820, 760, 1.2, 1, 3) + yegor(780, 480, 1.6, 1, sit=True, tilt=40) + panteley(1180, 890, 1.6, -1)
    return b


# ------------------------------------------------------------------ chapter VIII (the town)
def merchants_yard_arrival():
    b = vgrad(0, 0, W, 500, "#9ab0c8", "#f0e0bc") + rect(0, 400, W, 500, "#a89a78") + rect(0, 680, W, 220, "#8a7a5a")
    b += rect(80, 180, 560, 300, "#c8b898") + rect(1000, 160, 520, 320, "#b8a888") + "".join(rect(120 + i * 120, 240, 70, 90, "#4a5a7a") + rect(120 + i * 120, 380, 70, 90, "#4a5a7a") for i in range(4)) + "".join(rect(1040 + i * 120, 230, 70, 90, "#4a5a7a") for i in range(4))
    b += rect(660, 150, 340, 340, "#8a7a5a") + rect(700, 190, 260, 300, "#2a2018")
    b += wagon(360, 880, 1.6, 1, 3) + wagon(1080, 860, 1.4, 1, 3) + deniska(700, 900, 2.6, 1, arm=[(50, 50), (110, 40)], arm2=[(30, 70), (60, 100)]) + yegor(1000, 900, 2.0, -1, tilt=0, arm=[(-20, 60), (-40, 80)])
    b += britchka(1400, 740, .6, -1)
    return b


def hotel_room_tea():
    b = room("#9a8a68", ("#6a4a34", "#2a1a12"), fy=640, stripe="#8a7a58") + window2(1180, 130, 240, 280) + glow(1300, 270, 500, "#fff0c0", .25)
    b += rect(220, 180, 150, 210, "#3a2a1c", 4) + rect(232, 194, 126, 180, "#c8a050") + circ(295, 270, 34, "#e4c080") + lamp_icon(295, 410, 1.0)
    b += table2(700, 590, 640, 180, cloth="#e8e0d0") + samovar(900, 620, .85) + "".join(cup(x, 598, 1.1) for x in (520, 640, 780)) + sofa(1180, 780, 1.1, "#5a4a3c")
    b += christopher(430, 900, 1.9, 1, hat=False, arm=[(70, 60), (120, 30)]) + kuzmichov(980, 900, 1.8, -1) + yegor(1350, 770, 1.3, -1, sit=True, tilt=14, arm=[(-20, 50), (-40, 80)])
    return b


def oil_and_vinegar():
    b = room("#6a5a46", ("#4a3828", "#1a100a"), fy=660, stripe="#5a4a38", dark=True) + glow(300, 330, 600, "#ff9a4a", .3) + rect(240, 130, 150, 210, "#2a1a10", 4) + rect(252, 144, 126, 180, "#c8a050") + lamp_icon(315, 400, 1.2)
    b += sofa(800, 790, 1.7, "#5a4a3c") + g(rect(-6, -20, 12, 40, "#fff") if False else path("M-60 0 L60 0 L60 -16 L-60 -16 Z", "#8a7a5a"), 0, 0, 0)
    b += yegor(860, 700, 2.2, 1, sit=True, tilt=0, coat="#ece4d2", arm=[(20, 50), (40, 70)]) + christopher(1180, 900, 2.0, -1, hat=False, coat="#ece4d2", trousers="#8a7a56", arm=[(-60, 60), (-110, 70)], arm2=[(-20, 70), (-60, 100)])
    b += g(ell(0, 0, 36, 8, "#e8e0d0") + path("M-30 0 Q0 24 30 0 Z", "#e8e0d0") + ell(0, -2, 30, 6, "#d8b030"), 1000, 760, 1.0, 1, op(".0")) + g(path("M-20 0 L20 0 L16 -30 L-16 -30 Z", "#e8e0d0") + ell(0, -30, 16, 4, "#c89a30"), 1020, 640, 1.5)
    b += kuzmichov(340, 900, 1.5, 1, sit=False, tilt=0, coat="#4a4a52") if False else ""
    b += g(path("M0 0 L240 0 L240 60 L0 60 Z", "#3a3a48", op(.0)), 0, 0, 1)
    return b


def morning_caviar():
    b = room("#a89a76", ("#6a4a34", "#2a1a12"), fy=640, stripe="#98886a") + window2(1100, 110, 260, 300, sky_=("#a8c8e8", "#f4e8c0")) + path("M1000 540 L1300 150 L1450 150 L1450 540 Z", "#fff0b0", e=op(.18))
    b += table2(640, 590, 640, 180, cloth="#f0e8d8") + samovar(870, 620, .85) + g(rect(-30, -22, 60, 22, "#c8c8d0", 4) + ell(0, -22, 26, 6, "#3a3a44") + rect(60, -12, 70, 12, "#d8886a", 4) + path("M150 0 q20 -26 100 -16 L260 0 Z", "#e8d4a0"), 540, 600, 1.2)
    b += christopher(300, 900, 2.0, 1, hat=False, coat="#7a4a2a", arm=[(80, 50), (130, 30)], arm2=[(60, 80), (100, 60)]) + yegor(1000, 900, 2.1, -1, arm=[(-30, 50), (-60, 70)])
    return b


def study_advice():
    b = room("#a89a76", ("#6a4a34", "#2a1a12"), fy=640, stripe="#98886a") + window2(1100, 110, 260, 300, sky_=("#a8c8e8", "#f4e8c0")) + path("M1000 540 L1300 150 L1450 150 L1450 540 Z", "#fff0b0", e=op(.18))
    b += table2(640, 590, 700, 180, cloth="#f0e8d8") + samovar(900, 620, .85) + g(path("M-30 0 L30 0 L26 -44 L-26 -44 Z", "#e8d4a0") + rect(-24, -60, 48, 14, "#d8886a", 4), 560, 600, 1.2)
    b += g(rect(-34, -24, 68, 24, "#4a3a2c", 3) + rect(-30, -34, 60, 12, "#3a2a1c", 3) + rect(-26, -44, 52, 12, "#5a4a3c", 3), 1000, 620, 1.0, 1, op(".0"))
    b += christopher(340, 900, 2.5, 1, hat=False, coat="#7a4a2a", arm=[(90, 30), (130, -20)], arm2=[(60, 80), (100, 60)], tilt=-4) + yegor(1000, 900, 2.0, -1, arm=[(-30, 50), (-60, 70)])
    b += g(path("M0 0 l20 -20 l20 20 l-20 14 Z", "#f4d870", op(.9)), 640, 260, 1.4, 1, op(".0")) + g(path("M-60 0 Q0 -30 60 0 M-50 -14 Q0 -40 50 -14", "none", "#f4e8c0", 5, op(.0)), 600, 200, 1.0)
    return b


def city_hill_boulevard():
    b = day("day", "#c8bca0", "#8a8068", seed=66, sunpos=(1300, 150, 50), cl=3, far="#b0a8c0") + rect(0, 520, W, 380, "#c8b890")
    b += "".join(tree(160 + i * 280, 640 + (i % 2) * 20, 240, leaf=("#4a6a3a", "#5a7a44", "#3a5a30"), seed=i) for i in range(6)) + path("M0 760 L1600 640 L1600 900 L0 900 Z", "#b8a880")
    b += "".join(rect(780 + i * 140, 360, 100, 150, ["#e8dcc4", "#d8c8a4", "#f0e8d4"][i % 3]) + path(f"M{770 + i * 140} 360 l60 -40 l60 40 Z", "#a8583a") + rect(810 + i * 140, 400, 36, 50, "#4a5a7a") for i in range(5)) + church(1120, 380, .8)
    b += kuzmichov(500, 900, 2.0, 1, tilt=-4, arm=[(40, 60), (80, 80)], arm2=[(-10, 80), (-20, 110)]) + yegor(760, 900, 1.9, 1, arm=[(-10, 60), (-20, 90)])
    return b


def asking_directions():
    b = day("day", "#c8bca0", "#8a8068", seed=67, sunpos=(1300, 150, 50), cl=2) + rect(0, 440, W, 460, "#bba884") + rect(0, 700, W, 200, "#a89870")
    b += "".join(rect(60 + i * 330, 340, 260, 190, ["#d8c8a4", "#e8dcc4", "#c8b48c"][i % 3]) + path(f"M{40 + i * 330} 344 l150 -90 l150 90 Z", ["#7a4a34", "#4a6a4a", "#8a5a3a"][i % 3]) + rect(100 + i * 330, 400, 60, 70, "#4a5a7a") + rect(200 + i * 330, 400, 60, 70, "#4a5a7a") for i in range(5))
    b += g(rect(-120, 0, 240, 22, "#6a4a30", 4) + rect(-110, 22, 16, 66, "#5a3a24") + rect(94, 22, 16, 66, "#5a3a24"), 1180, 760, 1.3) + man(1180, 760, 1.5, -1, coat="#8a8a82", hair="#e8e8e0", style="short", beard=("#f0f0e8", 40), wide=.8, sit=True, tilt=0)
    b += kuzmichov(470, 900, 2.3, 1, arm=[(60, 40), (110, 20)]) + yegor(740, 900, 1.9, 1) + g(path("M0 0 L20 -80 L40 0 Z", "#d8c8a0") + circ(20, -90, 10, "#d8c8a0"), 1440, 880, 0)
    return b


def gate_hens_dog():
    b = day("day", "#9aa860", "#6a7a40", seed=68, sunpos=(1300, 150, 50), cl=2) + rect(0, 460, W, 440, "#8a9a54", 0, op(.0))
    b += "".join(path(f"M{x} 760 q{(x % 5) * 6 - 12} -90 {(x % 7) * 6 - 18} -170", "none", "#4a6a30", 8) for x in range(30, 1600, 44)) + "".join(g(ell(0, -60, 16, 60, "#8a3a5a") + circ(0, -130, 18, "#a85a7a"), 30 + i * 270, 700, 1.1, 1, op(".0")) for i in range(2))
    b += hut(1230, 640, 1.5, "#b8483a", "#e8dcc4") + rect(50, 380, 14, 400, "#7a6a54") + rect(50, 480, 600, 20, "#7a6a54") + rect(140, 380, 14, 400, "#7a6a54") + rect(320, 380, 14, 400, "#7a6a54") + rect(500, 380, 14, 400, "#7a6a54")
    b += nastasya(780, 900, 2.2, 1, arm=[(50, 70), (100, 80)], arm2=[(30, 70), (70, 90)]) + "".join(hen(900 + i * 70, 880 + (i % 2) * 14, 1.3, 1 if i % 2 else -1) for i in range(5)) + dog(520, 880, 1.6, -1, "#c8683a")
    b += kuzmichov(250, 900, 1.9, 1, arm=[(60, 50), (110, 20)]) + yegor(480, 900, 1.6, 1)
    return b


def katka_sewing_room():
    b = room("#b8a478", ("#6a4a34", "#2a1a12"), fy=640, stripe="#a89468", lit=True) + window2(1100, 150, 260, 260, sky_=("#a8c8e8", "#f4e8c0")) + g(rect(-24, 0, 48, 30, "#8a7a54", 3) + ell(0, 0, 24, 14, "#6a5a3a") + circ(-6, -10, 10, "#2a2a30") + path("M8 -10 L28 -14 L8 -4 Z", "#d9b050"), 1230, 420, 1.2)
    b += "".join(g(rect(0, 0, 80, 110, "#c8a050", 3) + rect(8, 8, 64, 94, "#e8c870") + circ(40, 40, 18, "#d8b060"), 150 + i * 120, 150 + (i % 2) * 30, 1.0) for i in range(4))
    b += g(rect(-100, 0, 200, 30, "#4a3424", 3) + rect(-80, -90, 160, 90, "#3a2a1e", 4) + circ(-20, -50, 26, "#8a8a90") + rect(-4, -130, 8, 56, "#8a8a90") + rect(20, 30, 14, 150, "#4a3424") + rect(-34, 30, 14, 150, "#4a3424"), 640, 700, 1.5)
    b += "".join(g(ell(0, 0, 22, 34, c) + circ(0, -46, 20, "#e4b89a"), x, 440, 1.0, 1, op(".0")) for x, c in ((100, "#c04a4a"),))
    b += katya(430, 900, 4.0, 1, arm=[(10, 60), (20, 90)]) + yegor(950, 900, 2.5, -1, arm=[(-20, 50), (-30, 80)])
    return b


def evening_nastasya_lamp():
    b = room("#6a5a46", ("#4a3828", "#1a100a"), fy=660, stripe="#5a4a38", dark=True) + glow(800, 480, 800, "#ffc873", .38)
    b += table2(800, 600, 640, 180, cloth="#d8c8a8") + lamp(800, 600, 1.4, "#c8603c") + g(rect(-60, -10, 120, 10, "#8a8a90", 3) + circ(20, -20, 14, "#c8c8d0"), 1000, 610, 1.0)
    b += nastasya(330, 900, 2.3, 1, arm=[(50, 70), (90, 80)], arm2=[(30, 80), (60, 100)]) + yegor(1150, 900, 2.1, -1, tilt=8, arm=[(-20, 60), (-30, 90)]) + g(circ(0, 0, 22, "#e4b89a") + path("M-22 -6 q10 -30 40 -12 Z", "#6a4a2c"), 1010, 790, 1.6, 1, op(".0"))
    b += rect(1260, 180, 220, 310, "#3a2a1c", 4) + rect(1274, 194, 192, 282, "#c8a050") + lamp_icon(1370, 520, 1.0)
    return b


def farewell_morning():
    b = room("#a89a76", ("#6a4a34", "#2a1a12"), fy=640, stripe="#98886a") + window2(1160, 120, 240, 280, sky_=("#a8c8e8", "#f4e8c0")) + path("M1000 540 L1300 150 L1450 150 L1450 540 Z", "#fff0b0", e=op(.14))
    b += rect(200, 140, 150, 210, "#3a2a1c", 4) + rect(212, 154, 126, 180, "#c8a050") + lamp_icon(275, 400, 1.0)
    b += kuzmichov(440, 900, 2.1, 1, arm=[(70, 60), (110, 100)], arm2=[(30, 80), (70, 110)]) + christopher(740, 900, 2.0, 1, hat=True, arm=[(70, 40), (120, 0)]) + nastasya(1160, 900, 2.0, -1, arm=[(-50, 60), (-90, 40)]) + yegor(930, 900, 1.9, 1, arm=[(10, 60), (20, 90)])
    return b


def bench_new_life():
    b = day("day", "#a8a868", "#7a8a48", seed=72, sunpos=(1350, 140, 50), cl=3) + rect(0, 520, W, 380, "#b8a878") + "".join(path(f"M{x} 780 q{(x % 5) * 6 - 12} -90 {(x % 7) * 6 - 18} -170", "none", "#5a7a38", 8) for x in range(30, 1600, 60))
    b += rect(0, 460, 900, 20, "#7a6a54") + "".join(rect(40 + i * 160, 350, 14, 330, "#7a6a54") for i in range(6)) + road(520, 1100, 760, "#cdb682") + "".join(g(path("M0 0 L30 0 L24 -200 Q0 -240 -24 -200 Z", "#3a3a44") + circ(0, -232, 24, "#3a3a44"), 0, 0, 0) for i in range(1))
    b += g(rect(-120, -50, 240, 20, "#6a4a30", 4) + rect(-110, -30, 16, 30, "#5a3a24") + rect(94, -30, 16, 30, "#5a3a24") + rect(-120, -110, 240, 14, "#6a4a30", 4), 500, 880, 1.6)
    b += yegor(480, 840, 2.4, 1, sit=True, tilt=16, arm=[(20, 60), (10, 90)], arm2=[(10, 70), (0, 90)])
    b += kuzmichov(1230, 520, .5, 1) + christopher(1330, 520, .5, 1) + g(path("M0 0 L60 -20 L120 0", "none", "#f4e8c0", 3, op(.0)), 0, 0, 1)
    return b


# ---------------------------------------------------------------- covers
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#2a2a44"/>' + vgrad(0, 0, S, 2000, "#2a3a6a", "#8a7aa8", "#f2b070") + circ(1500, 1750, 380, "#fff0b8") + glow(1500, 1750, 1400, "#ffd890", .55)
    r = R(61)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 900), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(70))
    b += path("M0 1900 C500 1830 1000 1900 1500 1850 C2000 1800 2500 1880 3000 1840 L3000 3000 L0 3000 Z", "#8a7a56") + vgrad(0, 1950, S, 1050, "#b49a58", "#4a3a1e")
    b += "".join(path(f"M{x} {2100 + (x * 7) % 700} q{(x % 5) * 8 - 16} -110 {(x % 7) * 10 - 30} -220", "none", "#8a7a3a", 9) for x in range(0, S, 40))
    b += path("M1300 2050 L1700 2050 L2900 3000 L100 3000 Z", "#d4b878", e=op(.55))
    b += g(wagon(0, 0, 1, 1, 3), 1500, 2800, 3.6) + g(yegor(0, 0, 1, 1, sit=True, arm=[(30, 40), (50, 70)]), 1480, 1980, 4.4)
    b += g(mill(0, 0, 1, 1, 30), 2450, 2000, 2.6) + g(poplar(0, 0, 1.0), 520, 2000, 2.6) + "".join(bird(600 + i * 420, 700 + (i % 3) * 120, 3.0, "#1a1a2a") for i in range(4))
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("Степь", 520)], ["ИСТОРИЯ ОДНОЙ ПОЕЗДКИ · 1888"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("The Steppe", 440)], ["THE STORY OF A JOURNEY · 1888"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="110" letter-spacing="34" fill="{GOLD}">{a}</text>'
    y = 600
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="#fff6dc">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y - 120}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y - 20 + k * 120}" font-size="76" letter-spacing="12" fill="#fff6dc" opacity=".92">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_britchka_departs": britchka_departs, "02_town_edge_cemetery": town_edge_cemetery, "03_steppe_dawn": steppe_dawn, "04_steppe_noon_heat": steppe_noon_heat,
         "05_haycart_poplar": haycart_poplar, "06_sheepdogs": sheepdogs, "07_windmill_wing": windmill_wing, "08_spring_halt": spring_halt, "08a_fr_christopher_latin": fr_christopher_latin,
         "08b_sleepers_robinson": sleepers_robinson, "09_song_of_the_grass": song_of_the_grass, "09b_tit_on_stone": tit_on_stone, "10_deniska_grasshopper": deniska_grasshopper,
         "10b_psalter_east": psalter_east, "11_whirlwind_steppe": whirlwind_steppe, "15_inn_dusk": inn_dusk, "16_inn_room_gloom": inn_room_gloom, "17_solomon_tray": solomon_tray,
         "17b_moisei_tea_talk": moisei_tea_talk, "18_compressed_air": compressed_air, "19_counting_money": counting_money, "20_moisei_wife_bedroom": moisei_wife_bedroom,
         "21_solomon_speaks": solomon_speaks, "21b_moisei_apology": moisei_apology, "22_countess_enters": countess_enters, "23_countess_carriage": countess_carriage,
         "24_night_ride_box": night_ride_box, "25_moonlit_steppe": moonlit_steppe, "25b_moon_rises_figures": moon_rises_figures, "26_wagon_train_night": wagon_train_night,
         "27_wide_road_sunrise": wide_road_sunrise, "28_panteley_barefoot": panteley_barefoot, "28b_panteley_three_wits": panteley_three_wits, "29_dymov_snake": dymov_snake,
         "30_carters_trio": carters_trio, "31_well_with_crane": well_with_crane, "32_vasya_sees_fox": vasya_sees_fox, "33_bathing_river": bathing_river, "34_fishing_seine": fishing_seine,
         "35_bucket_of_fish": bucket_of_fish, "36_village_church": village_church, "37_village_shop": village_shop, "38_fish_porridge": fish_porridge,
         "38b_past_splendour_talk": past_splendour_talk, "40_cart_sunset_stars": cart_sunset_stars, "42_night_fire_cross": night_fire_cross, "42b_lonely_grave": lonely_grave,
         "43_robbers_cellar": robbers_cellar, "43b_knives_in_cellar": knives_in_cellar, "44_cook_woman_warns": cook_woman_warns, "44b_silence_at_fire": silence_at_fire,
         "44c_vasya_hears_steps": vasya_hears_steps, "45_konstantin_appears": konstantin_appears, "46_konstantin_in_love": konstantin_in_love, "46b_konstantin_courtship": konstantin_courtship,
         "47_emelyan_cannot_sing": emelyan_cannot_sing, "48_yegorushka_dreams_countess": yegorushka_dreams_countess, "49_dawn_armenian_farms": dawn_armenian_farms,
         "50_varlamov_rides_past": varlamov_rides_past, "51_camp_sultry": camp_sultry, "52_dymov_throws_spoon": dymov_throws_spoon, "53_yegorushka_cries_beat_him": yegorushka_cries_beat_him,
         "54_dymov_skushno": dymov_skushno, "55_storm_gathers": storm_gathers, "56_lightning_road": lightning_road, "56b_thunder_crash": thunder_crash, "57_three_giants": three_giants,
         "58_hut_old_woman": hut_old_woman, "58b_melon_and_knife": melon_and_knife, "59_fever_dreams": fever_dreams, "60_cowshed_dog": cowshed_dog,
         "61_bridge_steamer_city": bridge_steamer_city, "62_merchants_yard_arrival": merchants_yard_arrival, "63_hotel_room_tea": hotel_room_tea, "64_oil_and_vinegar": oil_and_vinegar,
         "65_morning_caviar": morning_caviar, "65b_study_advice": study_advice, "66_city_hill_boulevard": city_hill_boulevard, "67_asking_directions": asking_directions,
         "68_gate_hens_dog": gate_hens_dog, "69_katka_sewing_room": katka_sewing_room, "70_evening_nastasya_lamp": evening_nastasya_lamp, "71_farewell_morning": farewell_morning,
         "72_bench_new_life": bench_new_life}

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    only = [a for a in sys.argv[1:] if a != "covers"]
    for n, fn in NAMES.items():
        if only and n not in only:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if not only or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")
