#!/usr/bin/env python3
"""Episode 04 of The Life of Arseniev: parts 2.I - 2.VIII (the Chernavsky road, the toll gate, the Rostovtsevs, the gymnasium, the town, the Dvoryanskaya, the circus)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def rostovtsev(x, y, s=1.0, flip=1, **k):     # the landlord: sturdy, short brown beard, a light grey podyovka
    k.setdefault("coat", "#8a8a84")
    return man(x, y, s, flip, hair="#4a3426", style="short", beard=("#4a3426", 58), wide=1.12, **k)
def glebochka(x, y, s=1.0, flip=1, **k):      # the younger boy, a schoolmate
    k.setdefault("coat", "#2a3f78"); k.setdefault("trousers", "#2a2e34")
    return man(x, y, s * .6, flip, hair="#c8a45c", style="short", wide=.8, tall=.9, **k)
def schoolboy(x, y, s=1.0, flip=1, **k):      # Alexei in the blue gymnasium uniform
    k.setdefault("coat", "#2a3f78"); k.setdefault("trousers", "#2a2e34")
    return man(x, y, s * .72, flip, hair="#6a4a2c", style="short", wide=.8, tall=.9, **k)
def lady_of_house(x, y, s=1.0, flip=1, **k):  # Lyubov Andreyevna
    k.setdefault("dress", "#5a4a58")
    return woman(x, y, s, flip, hair="#4a3a30", style="scarf", wide=1.1, **k)

def sky(*cols): return vgrad(0, 0, W, H, *cols)
def wheel(x, y, r, col="#3a2a20"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="7"') + circ(x, y, 7, col)
    for i in range(8):
        a = i * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 3)
    return b
def crowd(seed, x0, x1, y, n, s=.34, cols=("#3a3a48", "#5a3a3a", "#3a4a44", "#6a5a4a", "#2c2c38")):
    r = R(seed); out = ""
    for _ in range(n):
        out += man(r.uniform(x0, x1), y + r.uniform(-8, 8), s * r.uniform(.9, 1.1), r.choice((1, -1)), coat=r.choice(cols))
    return out
def dome(x, y, r, col="#c8a84a", cross=True):
    b = path(f"M{x-r} {y} C{x-r*1.3:.0f} {y-r*1.2:.0f} {x-r*.2:.0f} {y-r*1.5:.0f} {x} {y-r*2:.0f} C{x+r*.2:.0f} {y-r*1.5:.0f} {x+r*1.3:.0f} {y-r*1.2:.0f} {x+r} {y} Z", col)
    if cross: b += line(x, y - r * 2, x, y - r * 2.6, GOLD, 4) + line(x - r * .2, y - r * 2.4, x + r * .2, y - r * 2.4, GOLD, 4)
    return b
def church(x, y, s=1.0, wall_="#e8e0cc", dc="#3f6a6a"):
    b = rect(-70, -150, 140, 150, wall_) + rect(-16, -110, 32, 60, "#3a3036", 14) + rect(-24, -230, 48, 80, wall_) + dome(0, -230, 30, dc) + dome(-60, -150, 18, dc) + dome(60, -150, 18, dc)
    return g(b, x, y, s)
def hut(x, y, s=1.0, wall_="#b89a6a", roof="#8a7a4a", lit=False):
    b = rect(-90, -80, 180, 80, wall_) + path("M-110 -78 L-60 -130 L60 -130 L110 -78 Z", roof) + rect(-50, -58, 30, 28, "#ffc873" if lit else "#3a3036") + rect(24, -58, 30, 28, "#3a3036")
    return g(b, x, y, s)
def willow(x, base, h, seed=2, col="#5a6a3a", dead=False):
    r = R(seed)
    b = path(f"M{x-24} {base} C{x-20} {base-h*.5:.0f} {x-30} {base-h*.8:.0f} {x-16} {base-h:.0f} L{x+14} {base-h:.0f} C{x+20} {base-h*.7:.0f} {x+14} {base-h*.4:.0f} {x+26} {base} Z", "#2e2420")
    for i in range(7):
        d = r.choice((-1, 1)); y0 = base - h + r.uniform(0, h * .3)
        b += path(f"M{x} {y0:.0f} q{d*60} {-r.uniform(20, 60):.0f} {d*r.uniform(70, 140):.0f} {-r.uniform(30, 80):.0f}", "none", "#2e2420", r.uniform(8, 14))
        if not dead:
            for _ in range(5): b += ell(x + d * r.uniform(40, 130), y0 - r.uniform(20, 90), r.uniform(26, 44), r.uniform(14, 24), col, op(.9))
    return b
def raven(x, y, s=1.0):
    return g(ell(0, 0, 22, 12, INK) + circ(20, -8, 8, INK) + path("M26 -10 l16 4 l-16 4 Z", INK) + path("M-18 0 l-26 14 l22 -2 Z", INK), x, y, s)
def tarantass(x, y, s=1.0, flip=1, who=True):
    b = ""
    if who:
        b += father(-8, -40, .9, 1, sit=True) + alexei_child(-80, -60, .9, 1, arm=[(10, 40), (20, 70)])
    b += path("M-150 -70 L150 -70 L160 -150 L-140 -150 Z", "#3a3a2c") + rect(-150, -75, 300, 22, "#23201c", 4) + path("M-130 -150 C-110 -200 100 -200 130 -150 Z", "#4a4034") if False else ""
    b += path("M-150 -60 L150 -60 L165 -130 L-145 -130 Z", "#4a3a2a") + rect(-150, -66, 300, 14, "#1e1812", 4) + path("M150 -70 L210 -100 L210 -86 L156 -56 Z", "#3a2e22")
    b += wheel(-90, -20, 42) + wheel(100, -20, 52)
    return g(b, x, y, s, flip)
def window_frame(x, y, w, h, sky_cols, frames=True):
    b = rect(x - 16, y - 16, w + 32, h + 32, "#3a261c", 4) + vgrad(x, y, w, h, *sky_cols)
    b += rect(x + w / 2 - 5, y, 10, h, "#4a3024") + rect(x, y + h * .4, w, 8, "#4a3024")
    if frames:
        b += rect(x + 10, y + 10, w - 20, h - 20, "none", 0, 'stroke="#d8d0c0" stroke-width="5" opacity=".6"')
    b += rect(x - 26, y + h + 16, w + 52, 16, "#4a3426", 3)
    return b
def stripe_post(x, y, w, h):
    b = rect(x, y, w, h, "#e8e4da")
    for i in range(-4, int(h / 24) + 2):
        yy = y + i * 40
        b += path(f"M{x} {yy} L{x+w} {yy+30} L{x+w} {yy+50} L{x} {yy+20} Z", "#1c1c20")
    return b
def clip(inner, x, y, w, h):
    i = artlib._id()
    return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})">{inner}</g>'

# ---------------------------------------------------------------- 1. the old Chernavsky road
def chernava_road():
    b = sky("#9db0b8", "#e8d8b0", "#f0c888")
    b += glow(1150, 330, 300, "#ffd890", .6)
    b += hill(520, "#9aa070", 11, 20) + hill(580, "#8a9660", 12, 24)
    b += rect(0, 610, W, 300, "#8a9250")
    b += path("M700 610 L900 610 L1500 900 L-100 900 Z", "#b89a68") + path("M790 610 L810 610 L560 900 L300 900 Z", "#7a8a48") + path("M860 610 L880 610 L1180 900 L1000 900 Z", "#7a8a48")
    b += tufts(14, 640, 880, 60, "#6a7a3a")
    b += willow(1250, 640, 380, 3, dead=True) + raven(1240, 270, 1.5)
    b += willow(330, 640, 250, 4) + willow(220, 620, 200, 7)
    b += tarantass(760, 800, .85, 1) + horse(960, 800, .8, 1, "#5a3a24")
    b += "".join(ell(300 + i * 90, 280 - (i % 3) * 20, 4, 2, INK) for i in range(0))
    return b

# ---------------------------------------------------------------- 2. the little train
def train_sunset():
    b = sky("#5a6a8c", "#d89870", "#f4c070")
    b += glow(220, 560, 420, "#ffd070", .7) + circ(220, 560, 60, "#ffe8a0")
    b += hill(560, "#6a6a58", 21, 24) + rect(0, 600, W, 320, "#7a7a44")
    b += tufts(22, 640, 880, 70, "#a09a50")
    # embankment and train going right
    b += rect(0, 590, W, 14, "#3a2e28") + line(0, 604, W, 604, "#2a2220", 4)
    cols = ["#3e7a4a", "#d8b040", "#3a5a9a"]
    x = 1050
    b += rect(x - 10, 520, 110, 70, "#2a2a30", 6) + rect(x + 30, 480, 36, 44, "#2a2a30") + path(f"M{x+36} 480 C{x+10} 430 {x-30} 400 {x-60} 380", "none", "#d8d0cc", 40, op(.6))
    b += path(f"M{x+30} 480 L{x+24} 450 L{x+72} 450 L{x+66} 480 Z", "#2a2a30") + wheel(x + 20, 590, 16, "#d8b050") + wheel(x + 70, 590, 16, "#d8b050")
    for i, c in enumerate(cols):
        xx = 930 - i * 140
        b += rect(xx - 120, 520, 120, 66, c, 4) + rect(xx - 100, 534, 24, 24, "#ffd890") + rect(xx - 60, 534, 24, 24, "#ffd890") + rect(xx - 22, 534, 24, 24, "#ffd890") + wheel(xx - 90, 592, 14, "#2a2a30") + wheel(xx - 30, 592, 14, "#2a2a30")
    # the road in the foreground with the tarantass
    b += path("M-100 760 C400 700 1000 720 1700 800 L1700 900 L-100 900 Z", "#b0905a")
    b += tarantass(1180, 842, .72, -1) + horse(980, 842, .7, -1, "#5a3a24")
    b += willow(120, 780, 300, 5, col="#8a8a40")
    return b

# ---------------------------------------------------------------- 3. the Stanovaya hollow at dusk
def stanovaya_hollow():
    b = sky("#2a2a4a", "#6a4a68", "#c88a70")
    b += circ(1250, 200, 54, "#f0e4c0") + glow(1250, 200, 260, "#e8e0c0", .3)
    b += hill(420, "#3a3450", 31, 30)
    # the village up on the left ridge
    b += path("M-100 560 C100 470 380 440 560 520 L560 900 L-100 900 Z", "#2a2a38")
    b += hut(130, 520, .9, "#6a5a48", "#4a4036", True) + hut(300, 500, .8, "#5a4c3c", "#3e362c") + hut(450, 530, .7, "#5a4c3c", "#3e362c", True)
    b += glow(130, 480, 120, "#ffc873", .4)
    b += path("M1100 500 C1300 460 1500 480 1700 520 L1700 900 L1100 900 Z", "#2a2a38")
    # the deep hollow
    b += path("M500 540 C700 760 900 800 1100 540 L1180 900 L420 900 Z", "#1c1a28")
    b += path("M560 900 C700 760 820 700 900 620 C980 560 1030 540 1100 540 L1140 560 C1040 600 1000 700 960 780 C930 860 940 880 960 900 Z", "#6a5a48")
    b += "".join(path(f"M{x} {y} q10 -50 -6 -90 M{x} {y} q-18 -40 -34 -70", "none", "#1c1a28", 4) for x, y in ((560, 540), (660, 560), (1020, 560), (1090, 540)))
    b += willow(1300, 560, 260, 8, "#2a3a3a", dead=True) + willow(520, 580, 220, 9, "#2a3a3a", dead=True)
    b += tarantass(840, 735, .42, 1) + horse(940, 735, .4, 1, "#3a2a20")
    b += rect(0, 0, W, H, "#10102a", 0, op(.12))
    return b

# ---------------------------------------------------------------- 4. the toll gate and the city
def toll_gate():
    b = sky("#8ab0d0", "#d8e4ea", "#f0ead8")
    b += hill(470, "#9aa878", 41, 14)
    # the old city on the horizon
    b += church(1250, 520, 1.1, "#e8e0cc", "#3f6a8a") + church(1040, 520, .8, "#f0e8d8", "#c8a84a") + rect(1360, 450, 220, 70, "#d8cfb8") + rect(1380, 420, 24, 34, "#d8cfb8") + dome(1392, 420, 22, "#3f6a6a")
    b += rect(420, 480, 340, 44, "#a8a090") + "".join(rect(440 + i * 56, 490, 14, 22, "#2a2a30") for i in range(5))
    b += rect(0, 520, W, 380, "#9a8a60") + path("M0 700 L1600 640 L1600 720 L0 790 Z", "#b0a078")
    b += path("M-100 900 L500 600 L760 600 L1000 900 Z", "#b8a678")
    # the striped booth and the barrier
    b += stripe_post(1130, 470, 120, 210) + path("M1114 470 L1190 420 L1266 470 Z", "#2a2a30") + rect(1170, 590, 36, 90, "#4a3a2a")
    b += rect(250, 590, 18, 120, "#1c1c20") + stripe_post(250, 570, 18, 4)
    # the raised barrier pole: rising to the right, striped
    pole = ""
    for i in range(10):
        pole += path(f"M{300+i*80} {600-i*24} l40 -12 l0 -20 l-40 12 Z", "#e8e4da" if i % 2 else "#1c1c20")
    b += path("M300 604 L1110 392 L1110 420 L300 636 Z", "#e8e4da") + "".join(path(f"M{300+i*160} {604-i*53} L{300+i*160+80} {583-i*53} L{300+i*160+80} {611-i*53} L{300+i*160} {632-i*53} Z", "#1c1c20") for i in range(5))
    b += rect(234, 540, 34, 190, "#e8e4da") 
    b += man(1020, 700, .8, -1, coat="#6a6a68", trousers="#3a3a3a", moust="#6a5a4a", hair="#6a5a4a", arm2=[(-10, 40), (-30, 60)])
    b += rect(1052, 504, 20, 30, "#2a2a30", 4) if False else ""
    b += tarantass(540, 880, .72, 1) + horse(760, 880, .68, 1, "#5a3a24")
    return b

# ---------------------------------------------------------------- 5. the first evening
def first_evening():
    b = wall("#6a5c48", "#5a4c3a", "#2e1e18", 650)
    b += rect(60, 90, 220, 160, "#2a1e18", 4) + rect(76, 106, 188, 128, "#3a2a20") + rect(150, 130, 40, 80, "#c8a040") + circ(170, 150, 26, "#e0c070")   # icon corner
    b += glow(170, 190, 180, "#ffb050", .35) + candle(170, 250, .7)
    b += rect(1200, 300, 200, 360, "#2a1e18") + rect(1212, 312, 176, 336, "#1a1210") + path("M1200 300 L1400 300 L1400 330 L1200 330 Z", "#3a2a20")   # the dark door of the kitchen
    b += glow(1300, 470, 140, "#ffb050", .16)
    b += rug(760, 800, 380, "#5a3a30")
    b += table(780, 540, 560, 170, "#a89870")
    b += schoolboy(560, 770, 1.9, 1, sit=True, seat="#4a3426", arm=[(34, 50), (70, 58)])
    b += lamp(820, 540, .9, "#9a5a34")
    b += lady_of_house(1130, 760, 1.6, -1)
    b += cup(930, 548, 1.0)
    b += rect(0, 0, W, H, "#10080a", 0, op(.25))
    return b

# ---------------------------------------------------------------- 6. the first supper
def supper():
    b = wall("#7a6a50", "#6a5a40", "#3a2a1e", 640)
    b += window_frame(1180, 140, 220, 280, ("#2a3248", "#4a4a60"), True) + line(1180, 560, 1400, 560, "#3a261c", 0)
    b += frame(160, 150, 150, 180, "#4a5a50") + rect(1420, 200, 90, 14, "#3a261c")
    # people behind the table
    b += rostovtsev(800, 740, 1.7, 1, sit=True, seat="#4a3426", arm=[(40, 50), (70, 40)])
    b += lady_of_house(560, 750, 1.55, 1, sit=True, seat="#4a3426") + glebochka(1000, 760, 2.7, -1, sit=True, seat="#4a3426")
    b += schoolboy(1215, 770, 1.9, -1, sit=True, seat="#4a3426", arm=[(30, 50), (50, 66)])
    b += table(850, 560, 800, 190, "#d8d0b8")
    # wooden platter, bowls, bread
    b += ell(860, 570, 100, 22, "#8a5a30") + ell(860, 564, 80, 15, "#a87240") + ell(840, 556, 36, 14, "#c0a070") + ell(890, 556, 30, 12, "#a05830")
    b += ell(660, 574, 56, 14, "#dfe3ea") + ell(660, 570, 40, 9, "#8a6a30") + ell(1060, 574, 56, 14, "#dfe3ea") + ell(1060, 570, 40, 9, "#8a6a30")
    b += ell(760, 590, 44, 12, "#c8a060") + path("M730 586 q30 -26 60 0", "#b88a48")
    b += lamp(1000, 540, .8, "#b8603c") + glow(850, 520, 600, "#ffc873", .15)
    b += rect(0, 0, W, H, "#10080a", 0, op(.2))
    return b

# ---------------------------------------------------------------- 7. the chalk marks on the door-post
def chalk_door():
    b = wall("#6e6048", "#5e5038", "#3a2a1e", 660)
    # big door frame with chalk tallies on the jamb
    b += rect(130, 120, 330, 560, "#2a1c14") + rect(160, 150, 270, 530, "#150e0c") + rect(110, 100, 370, 54, "#5a4030") + rect(110, 100, 370, 12, "#6a4c38")
    b += glow(300, 400, 230, "#ffb868", .18)
    r = R(7)
    for i in range(14):
        yy = 160 + i * 38
        b += line(116, yy, 150, yy + r.uniform(-4, 4), "#f4f0e4", 3, op(.85))
        if i % 3 == 0: b += line(120, yy + 10, 144, yy + 10, "#f4f0e4", 3, op(.7)) + line(130, yy - 6, 134, yy + 26, "#f4f0e4", 3, op(.7))
    for i in range(10): b += line(160 + i * 26, 118, 168 + i * 26, 138, "#f4f0e4", 3, op(.7))
    b += rug(900, 800, 500, "#5a3a30")
    b += rostovtsev(600, 770, 1.9, 1, arm=[(50, 20), (100, -20)])
    b += table(1050, 560, 520, 170, "#a89870") + lamp(1100, 560, .85, "#9a5a34")
    b += glebochka(930, 760, 2.0, 1, sit=True, seat="#4a3426", arm=[(30, 50), (50, 66)]) + schoolboy(1230, 770, 1.9, -1, sit=True, seat="#4a3426", arm=[(30, 50), (50, 66)])
    b += rect(1020, 534, 120, 14, "#8a2a2a", 2) + rect(1030, 522, 100, 12, "#2a4a6a", 2)
    b += rect(0, 0, W, H, "#10080a", 0, op(.2))
    return b

# ---------------------------------------------------------------- 8. the first morning at the gymnasium
def gymnasium_morning():
    b = sky("#9ac0e0", "#d8ecf4", "#f4ecd0")
    b += rect(0, 600, W, 300, "#b0a07a") + rect(0, 560, W, 50, "#8a9a5a")
    # the gymnasium building
    b += rect(380, 250, 840, 330, "#e0cf96") + rect(380, 250, 840, 18, "#c8b680") + path("M340 252 L800 140 L1260 252 Z", "#6a6a60")
    b += rect(700, 270, 200, 310, "#ecdca6") + path("M690 270 L800 190 L910 270 Z", "#d8c890")
    b += "".join(rect(730 + i * 50, 285, 18, 295, "#f4ecd0") for i in range(4))
    for i in range(6):
        for xx in (420, 1010):
            b += rect(xx + i * 0, 0, 0, 0, "#000") if False else ""
    for xx in (420, 480, 540, 600, 1010, 1070, 1130, 1190):
        b += rect(xx, 320, 38, 70, "#5a6a80") + rect(xx, 440, 38, 70, "#5a6a80") + line(xx + 19, 320, xx + 19, 390, "#e0cf96", 3) + line(xx + 19, 440, xx + 19, 510, "#e0cf96", 3)
    b += rect(760, 440, 80, 140, "#4a3024")
    b += tree(150, 640, 330, "#3a2a20", ("#c8a040", "#d8b050", "#a88030"), 5) + tree(1450, 650, 360, "#3a2a20", ("#c8a040", "#b88838", "#d8b050"), 6)
    b += path("M600 900 L760 580 L840 580 L1100 900 Z", "#c8b88a")
    b += crowd(5, 900, 1250, 640, 7, .5, ("#2a3f78",)) + crowd(6, 360, 560, 650, 4, .5, ("#2a3f78",))
    b += schoolboy(600, 870, 1.3, 1, arm=[(14, 60), (20, 100)]) + glebochka(700, 870, 1.5, 1)
    return b

# ---------------------------------------------------------------- 9. September evening, the lone schoolboy in the bazaar
def september_bazaar():
    b = sky("#5a6a8a", "#d8a078", "#f4c878")
    b += glow(1300, 480, 400, "#ffd890", .45)
    b += rect(0, 540, W, 360, "#8a7a5a") + path("M0 700 L1600 640 L1600 900 L0 900 Z", "#9a8a68")
    b += church(300, 540, 1.6, "#e8e0cc", "#3f6a8a") + church(1320, 540, 1.3, "#f0e8d8", "#c8a84a")
    # shop row with canopies
    for i in range(7):
        xx = 560 + i * 150
        b += rect(xx, 440, 130, 110, ("#7a5a3a", "#6a4a34", "#8a6a44")[i % 3]) + path(f"M{xx-10} 450 L{xx+140} 450 L{xx+130} 410 L{xx} 410 Z", ("#a04a38", "#4a6a8a", "#8a7a30")[i % 3])
        b += "".join(ell(xx + 22 + j * 28, 536, 12, 10, ("#c8782c", "#b84a30", "#8aa040", "#d8b050")[j % 4]) for j in range(4))
    b += crowd(8, 520, 1500, 640, 12, .5) + crowd(9, 120, 1500, 720, 8, .62)
    b += g(rect(-80, -40, 160, 40, "#6a4a30", 4) + wheel(-50, 0, 30) + wheel(50, 0, 30) + ell(0, -60, 70, 36, "#d8a030") + ell(-30, -76, 28, 22, "#8aa040") + ell(34, -70, 30, 24, "#c8782c"), 1380, 790, 1.0)
    b += schoolboy(780, 880, 2.0, 1, arm=[(10, 70), (16, 100)]) if False else ""
    b += schoolboy(420, 880, 1.5, -1)
    return b

# ---------------------------------------------------------------- 10. the illuminations in the city garden
def illumination():
    b = sky("#0e0e24", "#2a1a3a", "#4a2a3a")
    b += rect(0, 620, W, 280, "#1e1620")
    # the shell with the military band
    b += path("M520 640 L520 330 C520 190 1080 190 1080 330 L1080 640 Z", "#d8a048") + path("M560 640 L560 340 C560 230 1040 230 1040 340 L1040 640 Z", "#ffd88a") + glow(800, 480, 480, "#ffc060", .5)
    b += "".join(circ(560 + i * 40, 280 + abs(8 - i) * 6 - 70 + abs(i - 6.5) * 4, 7, ("#e84a3a", "#4aa84a", "#4a78d8", "#f0d040")[i % 4]) for i in range(13))
    b += rect(520, 640, 560, 24, "#6a4a30")
    b += "".join(man(580 + i * 62, 640, .55, 1, coat="#3a4a78" if i % 2 else "#78303a", arm=[(30, 40), (50, 20)]) for i in range(8))
    b += "".join(ell(600 + i * 62, 600, 16, 11, "#f0c860") for i in range(8))
    # strings of coloured lanterns
    r = R(3)
    for k, y0 in enumerate((120, 200, 300)):
        b += path(f"M-20 {y0} Q800 {y0+120} 1620 {y0}", "none", "#2a2020", 2)
        for i in range(30):
            t = i / 29; xx = -20 + 1640 * t; yy = y0 + 2 * 60 * (1 - (2 * t - 1) ** 2) * 1.0 + 0
            yy = y0 + 120 * 2 * t * (1 - t)
            c = ("#ff5a3a", "#5aff7a", "#5a9aff", "#ffd84a", "#ff7ad8")[(i + k) % 5]
            b += glow(xx, yy + 8, 36, c, .65) + circ(xx, yy + 8, 8, c)
    b += tree(120, 700, 500, "#1a1216", ("#1a2a22", "#223428", "#162420"), 4) + tree(1500, 700, 520, "#1a1216", ("#1a2a22", "#223428", "#162420"), 5)
    # crowd in the alley
    b += crowd(11, 80, 1500, 740, 16, .7, ("#1c1c28", "#2a2030", "#201a24", "#2c2430")) + crowd(12, 100, 1500, 820, 10, .9, ("#1c1c28", "#2a2030", "#201a24", "#3a2a30"))
    b += schoolboy(560, 890, 1.9, 1) + glebochka(660, 890, 1.9, 1) + schoolboy(450, 890, 1.9, 1, coat="#2e4a8a") if False else ""
    b += schoolboy(520, 892, 1.5, 1, coat="#1c2a58", trousers="#16161e") + glebochka(610, 892, 1.6, 1, coat="#1c2a58")
    return b

# ---------------------------------------------------------------- 11. late autumn at the Rostovtsevs
def late_autumn_room():
    b = wall("#6a5a44", "#5a4a36", "#3a2a1e", 650)
    b += window_frame(180, 110, 380, 360, ("#6a7078", "#8e9498", "#a8aaa6"), True)
    # geese in the leaden sky
    r = R(4)
    for i in range(9):
        xx = 240 + i * 28 + (i % 2) * 6; yy = 180 + abs(i - 4) * 22
        b += path(f"M{xx} {yy} q10 -10 22 0 q-10 -2 -22 0 M{xx+22} {yy} q10 -10 22 0", "none", "#2a2a30", 3)
    b += path("M180 470 L560 470 L560 440 C500 410 240 410 180 440 Z", "#7a8088", None, 0, op(.5))
    b += rect(640, 330, 280, 330, "#7a4a2a", 6) + rect(650, 340, 260, 140, "#8a5a34") + rect(660, 500, 240, 140, "#8a5a34")    # chest of drawers
    b += rect(640, 322, 280, 18, "#c8c0a8") + circ(700, 296, 28, "#c8b070") + circ(700, 296, 20, "#f4efe2") + line(700, 296, 700, 282, INK, 3) + line(700, 296, 710, 300, INK, 3) + circ(700, 262, 8, "#c8b070")  # alarm clock
    b += rug(900, 800, 420, "#5a3a30")
    b += table(1120, 590, 420, 160, "#a89870") + lamp(1120, 590, .75, "#9a5a34") + rect(1190, 566, 80, 12, "#4a6a4a", 2) + rect(1196, 554, 70, 12, "#8a2a2a", 2)
    b += schoolboy(1000, 780, 1.9, 1, sit=True, seat="#4a3426", arm=[(34, 54), (60, 60)])
    # Manya and Ksyusha at their lace pillows by the window
    b += baba(290, 790, 1.4, 1, sit=True, seat="#4a3426", dress="#6a4a4a") + baba(470, 790, 1.4, -1, sit=True, seat="#4a3426", dress="#5a6a5a")
    b += ell(320, 640, 56, 28, "#b0486a") + ell(440, 640, 56, 28, "#4a6a9a") + "".join(line(300 + i * 10, 630, 290 + i * 12, 700, "#f0e8d8", 1.5) for i in range(6))
    b += glow(1120, 480, 320, "#ffc873", .3)
    b += rect(0, 0, W, H, "#10080a", 0, op(.18))
    return b

# ---------------------------------------------------------------- 12. the Dvoryanskaya hotel
def dvoryanskaya():
    b = sky("#8a8ea0", "#c8b8a0", "#e8c890")
    b += rect(0, 640, W, 260, "#8a7a64") + path("M0 700 L1600 660 L1600 720 L0 770 Z", "#a09070")
    b += rect(60, 200, 340, 480, "#b8a888") + rect(1280, 160, 300, 520, "#a89878") + "".join(rect(90 + (i % 2) * 130, 240 + (i // 2) * 130, 70, 90, "#3a3a48") for i in range(6))
    # the hotel
    b += rect(470, 150, 800, 540, "#d8c898") + rect(470, 150, 800, 24, "#b8a878") + rect(470, 330, 800, 12, "#b8a878")
    b += "".join(rect(510 + i * 120, 200 + j * 160 if False else 200, 66, 96, "#ffc873" if i % 2 == 0 else "#4a5060") for i in range(6))
    b += "".join(rect(510 + i * 120, 380, 66, 96, "#ffc873" if i in (1, 3, 5) else "#4a5060") for i in range(6))
    for i in range(6):
        b += line(543 + i * 120, 200, 543 + i * 120, 296, "#d8c898", 4) + line(543 + i * 120, 380, 543 + i * 120, 476, "#d8c898", 4)
    # basement kitchen windows with steam and cooks
    b += "".join(rect(520 + i * 150, 610, 90, 54, "#ffd890") + ell(565 + i * 150, 632, 14, 14, "#f4efe2") + path(f"M{545+i*150} 610 q-8 -20 6 -34", "none", "#f4efe2", 4, op(.5)) for i in range(5))
    # glass door with the red-carpet stair
    b += rect(780, 470, 180, 200, "#3a2a20") + rect(796, 486, 148, 184, "#ffd890") + glow(870, 580, 260, "#ffc873", .5)
    b += path("M810 670 L850 486 L890 486 L930 670 Z", "#a8302c") + "".join(line(820 + i * 2, 640 - i * 40, 920 - i * 2, 640 - i * 40, "#e8d0a0", 2) for i in range(4))
    b += rect(740, 440, 260, 30, "#6a4a2a", 4) + rect(760, 676, 220, 14, "#8a7a5a")
    # droshkies and cabmen
    for i, (xx, fl) in enumerate(((220, 1), (1250, -1), (1480, -1))):
        b += tarantass(xx, 850, .62, fl, who=False) + horse(xx + fl * 190, 850, .62, fl, ("#5a3a24", "#2a2420", "#7a5a3a")[i])
    b += peasant(640, 800, .85, 1, coat="#2a3a5a", arm2=[(20, 20), (40, -50)]) + peasant(560, 806, .85, 1, coat="#3a4a3a", arm=[(30, 20), (50, -40)])
    b += father(860, 790, .95, 1, coat="#4a3a30", arm=[(26, 40), (40, 70)]) + mother(940, 790, .88, 1, dress="#5a5a78") + schoolboy(1010, 792, 1.15, 1, coat="#2a3f78")
    return b

# ---------------------------------------------------------------- 13. the Trucci brothers' circus
def circus():
    b = vgrad(0, 0, W, H, "#1a2438", "#3a4a68", "#2a2438")
    # the ice-cold tent: canvas folds in blue-grey
    for i in range(-2, 9): b += path(f"M800 -40 L{i*220-200} 560 L{i*220} 560 Z", ("#4a5a7a", "#3a4a68")[i % 2], None, 0, op(.8))
    b += circ(800, 20, 28, "#d8c070") + "".join(line(800, 20, 800 + math.cos(a) * 300, 20 + math.sin(a) * 300, "#d8c070", 2, op(.25)) for a in (.5, 1.0, 1.57, 2.1, 2.6)) if False else ""
    b += glow(800, 50, 600, "#ffd890", .35)
    for xx in (320, 560, 800, 1040, 1280): b += line(xx, 0, xx, 70, "#2a2a30", 3) + circ(xx, 78, 12, "#ffe8a0") + glow(xx, 80, 80, "#ffd070", .6)
    # tiers of spectators
    for k in range(4):
        b += rect(0, 360 + k * 30, W, 40, ("#3a2a32", "#4a323a", "#5a3a40", "#6a4048")[k])
        b += crowd(20 + k, 40, 1560, 400 + k * 30, 22 - k, .3 + k * .05, ("#2c2c38", "#6a3a40", "#3a4a58", "#4a4040"))
    # the sawdust ring
    b += ell(800, 760, 760, 150, "#6a2a2a") + ell(800, 760, 730, 134, "#c8a468") + ell(800, 760, 700, 120, "#d8b478")
    # the old white horse and the rider in pink
    b += horse(900, 770, 1.0, -1, "#ece8e0")
    b += woman(900, 560, .72, 1, dress="#e89aa8", hair="#6a4a30", style="bun", arm=[(30, 30), (60, 0)], arm2=[(-30, 30), (-60, 0)]) if False else ""
    b += g(woman(0, 0, 1, 1, "#e89aa8", "#6a4a30", "bun", arm=[(60, -20), (110, -60)], arm2=[(-40, -10), (-90, -50)]), 880, 588, .72)
    b += "".join(circ(850 + i * 28, 520 + (i % 3) * 36, 3, "#ffe890") for i in range(6))
    # a clown tumbling
    b += g(circ(0, -90, 24, "#f4f0e8") + circ(0, -118, 20, "#f08030") + path("M-40 -60 C-60 -10 -50 0 0 0 C50 0 60 -10 40 -60 Z", "#d86a8a") + path("M-30 0 L-60 20 M30 0 L60 22", "none", "#d86a8a", 18) + ell(-64, 24, 18, 8, INK) + ell(64, 26, 18, 8, INK), 300, 790, 1.4)
    # the band
    b += rect(1180, 270, 360, 80, "#3a2a2a") + "".join(man(1210 + i * 70, 350, .5, -1, coat="#78303a", arm=[(30, 40), (50, 20)]) for i in range(5)) + "".join(ell(1236 + i * 70, 314, 14, 10, "#f0c860") for i in range(5))
    # the family, from behind, in the front row
    b += father(600, 930, 1.3, 1, coat="#3c4a34") + mother(710, 930, 1.2, 1) + schoolboy(490, 930, 1.6, 1, coat="#2a3f78") + rect(0, 810, W, 100, "#5a2226") + rect(0, 800, W, 16, "#8a3a38")
    return b

ITEMS = [
 dict(name="e04_old_road_willow", fn=chernava_road, part="2.I", para=1, alt="A tarantass with a father and a small boy rolls along the grassy old Chernava road past a hollow, lightning-split willow with a raven on it.",
      focus=[[0.5, 0.58], [0.78, 0.4], [0.5, 0.9]], fx=None, fig={"caption": "The forgotten old road", "caption_ru": "Забытая большая дорога"}, art_part=True),
 dict(name="e04_little_train", fn=train_sunset, part="2.I", para=2, alt="At sunset a tiny green, yellow and blue train with a smoking engine races past a tarantass on the road toward the town.",
      focus=[[0.5, 0.6], [0.62, 0.62], [0.14, 0.62]], fx=None, fig=None, art_part=False),
 dict(name="e04_stanovaya_hollow", fn=stanovaya_hollow, part="2.II", para=2, alt="At dusk a lone tarantass descends into the deep, dark hollow beneath the village of Stanovaya, where robbers were once said to live.",
      focus=[[0.5, 0.6], [0.53, 0.82], [0.14, 0.58]], fx=None, fig=None, art_part=False),
 dict(name="e04_toll_gate", fn=toll_gate, part="2.II", para=3, alt="A soldier at a striped sentry box lifts the striped barrier pole for a waiting tarantass; the old town with its domes and monastery lies ahead.",
      focus=[[0.5, 0.55], [0.74, 0.62], [0.78, 0.4]], fx=None, fig={"caption": "The toll gate to the old town", "caption_ru": "Застава у древнего города"}, art_part=False),
 dict(name="e04_first_evening", fn=first_evening, part="2.III", para=2, alt="A lonely boy sits at a table in a poor townsman's dim room under a small lamp, while the landlady stands by the dark kitchen door.",
      focus=[[0.5, 0.6], [0.36, 0.78], [0.1, 0.25]], fx="flicker", fig=None, art_part=False),
 dict(name="e04_first_supper", fn=supper, part="2.III", para=4, alt="The Rostovtsev family and two schoolboys sit at supper around a plain table under a lamp, with a wooden platter in the middle.",
      focus=[[0.5, 0.6], [0.52, 0.45], [0.64, 0.5]], fx="flicker", fig=None, art_part=False),
 dict(name="e04_chalk_marks", fn=chalk_door, part="2.IV", para=3, alt="Rostovtsev in a grey coat points at the white chalk tallies on the door-post while two schoolboys sit at their lessons under a lamp.",
      focus=[[0.5, 0.55], [0.15, 0.4], [0.7, 0.62]], fx="flicker", fig=None, art_part=False),
 dict(name="e04_gymnasium_morning", fn=gymnasium_morning, part="2.V", para=1, alt="On a sunny morning two small boys in new blue uniforms walk toward the yellow columned gymnasium where other schoolboys gather.",
      focus=[[0.5, 0.5], [0.42, 0.88], [0.5, 0.35]], fx=None, fig=None, art_part=False),
 dict(name="e04_september_bazaar", fn=september_bazaar, part="2.VI", para=1, alt="In a golden September evening a lone schoolboy wanders past the bazaar stalls and crowds, with churches rising over the rooftops.",
      focus=[[0.5, 0.55], [0.26, 0.9], [0.62, 0.55]], fx=None, fig=None, art_part=False),
 dict(name="e04_illumination", fn=illumination, part="2.VI", para=3, alt="At night in the city garden a great crowd gathers under strings of coloured lanterns before the glowing bandshell of the military orchestra.",
      focus=[[0.5, 0.5], [0.5, 0.4], [0.33, 0.93]], fx=None, fig={"caption": "Holiday lights in the garden", "caption_ru": "Праздничная иллюминация"}, art_part=False),
 dict(name="e04_late_autumn_room", fn=late_autumn_room, part="2.VII", para=1, alt="In late autumn a boy reads by a lamp while two girls make lace by a window with geese flying in the grey sky and an alarm clock ticking.",
      focus=[[0.5, 0.55], [0.2, 0.3], [0.7, 0.7]], fx="flicker", fig={"caption": "Late autumn, a lamp and a book", "caption_ru": "Поздняя осень, лампа и книга"}, art_part=False),
 dict(name="e04_dvoryanskaya", fn=dvoryanskaya, part="2.VIII", para=1, alt="Outside the Dvoryanskaya hotel cabmen shout from their waiting carriages as a father, mother and schoolboy arrive at the lit glass door.",
      focus=[[0.5, 0.6], [0.54, 0.7], [0.2, 0.9]], fx=None, fig=None, art_part=False),
 dict(name="e04_circus", fn=circus, part="2.VIII", para=11, alt="In the huge cold circus tent a woman in pink rides a white horse around the sawdust ring while a clown tumbles and the family watches.",
      focus=[[0.5, 0.65], [0.55, 0.7], [0.19, 0.88]], fx=None, fig=None, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e04.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")
