#!/usr/bin/env python3
"""Crime and Punishment, Part Six: 11 pictures (p6_*). Svidrigailov's last moment is shown as a restrained silhouette in mist before the fire-tower."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------------ local helpers
def facade(x, y, w, h, col, win=("#3a3640", "#ffc873"), rows=4, cols=5, lit=0.0, seed=1, cornice="#00000030"):
    r = R(seed)
    b = rect(x, y, w, h, col) + rect(x - 6, y, w + 12, 14, cornice) + rect(x, y + h - 10, w, 10, "#00000025")
    cw, rh = w / cols, (h - 50) / rows
    for i in range(rows):
        for j in range(cols):
            wx, wy = x + j * cw + cw * .25, y + 30 + i * rh + rh * .12
            on = r.random() < lit
            b += rect(wx, wy, cw * .5, rh * .62, win[1] if on else win[0]) + line(wx + cw * .25, wy, wx + cw * .25, wy + rh * .62, col, 3)
            if on: b += glow(wx + cw * .25, wy + rh * .3, cw * .9, "#ffc873", .28)
    return b

def sky(y0, y1, *cols): return vgrad(0, y0, W, y1 - y0, *cols)

def lamppost(x, y, s=1.0, on=True, o=.6):
    out = glow(x, y - 330 * s, 300 * s, "#ffd98a", o) if on else ""
    b = rect(-5, -300, 10, 300, "#1c1a20") + rect(-16, -20, 32, 20, "#1c1a20") + path("M-20 -300 L20 -300 L14 -352 L-14 -352 Z", "#ffe6a6" if on else "#3a3a40") + path("M-24 -352 L24 -352 L0 -378 Z", "#1c1a20")
    return out + g(b, x, y, s)

def back_person(x, y, s=1.0, col="#4a4038", kind="m", hat=None):
    """a person seen from behind: simple silhouette, feet at (x, y)."""
    b = ell(0, -30, 30, 12, "#00000030") if False else ""
    if kind == "w":
        b += path("M-26 0 C-18 -70 -22 -120 -16 -150 L16 -150 C22 -120 18 -70 28 0 Z", col)
        b += circ(0, -172, 17, "#6a4a3a") + path("M-19 -176 C-19 -200 19 -200 19 -176 L19 -160 L-19 -160 Z", hat or "#a8484a")
    else:
        b += path("M-24 0 C-20 -60 -26 -120 -22 -150 L22 -150 C26 -120 20 -60 24 0 Z", col)
        b += circ(0, -172, 16, "#6a4a3a") + path("M-18 -178 C-18 -196 18 -196 18 -178 Z", hat or "#2a2420") + rect(-20, -182, 40, 5, hat or "#2a2420")
    return g(b, x, y, s)

def sofa(x, y, w=300, col="#6a5238"):
    return rect(x, y - 110, w, 110, col, 10) + rect(x - 16, y - 150, 36, 150, col, 12) + rect(x + w - 20, y - 150, 36, 150, col, 12) + rect(x, y - 190, w, 70, "#5a4430", 12) + rect(x + 10, y - 20, w - 20, 22, "#00000030")

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def icon_corner(x, y, s=1.0):
    b = rect(-50, -70, 100, 140, "#6a4a22", 6) + rect(-40, -60, 80, 120, "#b8862a", 4) + circ(0, -20, 22, "#e4b89a") + path("M-30 60 C-30 20 30 20 30 60 Z", "#8a2e2a") + circ(0, -20, 34, "none", f'stroke="{GOLD}" stroke-width="3" opacity=".8"')
    b += rect(-3, 90, 6, 40, "#c79a4a") + ell(0, 134, 12, 10, "#b02a2a") + glow(0, 134, 90, "#ff6a3a", .6)
    return g(b, x, y, s)

def smoke(x, y, h, seed, col="#ddd6c8", o=.5, n=4, wdt=16):
    r = R(seed); out = ""
    for k in range(n):
        dx = r.uniform(-12, 12)
        d = f"M{x+dx} {y}" + "".join(f" Q{x+dx+r.uniform(-wdt,wdt)*(1 if i%2 else -1)} {y-h*(i+.5)/4:.0f} {x+dx+r.uniform(-8,8)*i:.0f} {y-h*(i+1)/4:.0f}" for i in range(4))
        out += path(d, "none", col, 5 - k * .6, op(f"{o-k*.07:.2f}"))
    return out

def fog(y0, y1, col="#e4e2dc", o=.55):
    i = _id()
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset=".5" stop-color="{col}" stop-opacity="{o}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>' + rect(0, y0, W, y1 - y0, f"url(#{i})")

from artlib import _id

def hat(x, y, s=1.0):
    return g(ell(0, 0, 36, 8, "#26242a") + path("M-22 0 C-22 -30 22 -30 22 0 Z", "#26242a"), x, y, s)

# ------------------------------------------------------------------ 1. fog, the garret
def pic_fog_garret():
    b = wall("#c4a650", "#b69a3e", "#4a3220", 690)
    b += rect(0, 0, W, 70, "#3a2c20")
    b += window(980, 170, 340, 330, sky=("#c8ccd0", "#e6e6e2"), rain=False, garden=False, curtain=None)
    b += fog(180, 520, "#f0eee8", .5)
    b += sofa(150, 700, 380, "#6a5238")
    b += table(1050, 560, 280, 140, "#7a5a3a") + cup(990, 556, 1.1) + plate(1110, 556, "#b8602c", .8)
    b += rect(560, 690, 360, 30, "#00000025")
    b += rodion(380, 690, 1.65, 1, sit=True, seat="#5a4430", arm=[(40, 70), (96, 116)], arm2=[(30, 60), (70, 40)], tilt=8)
    b += rect(40, 110, 80, 120, "#e8dcc0", 3) + frame(1370, 170, 120, 150, "#6a6a58")
    b += fog(0, H, "#e8e6e0", .22)
    return b

# ------------------------------------------------------------------ 2. the requiem, Sonia's room
def pic_requiem():
    b = wall("#cbb895", "#bfa982", "#5a4030", 680)
    b += rect(0, 0, W, 60, "#00000020")
    b += window(1000, 130, 330, 360, sky=("#e8dca0", "#fff2c4"), rain=False, garden=False, curtain=None)
    b += f'<polygon points="1000,490 1330,490 640,900 160,900" fill="#fff0b0" opacity=".26"/>'
    b += icon_corner(690, 220, 1.2)
    b += table(620, 560, 260, 150, "#f2ece0") + candle(560, 556, 1.2) + candle(690, 556, 1.2)
    b += rect(470, 630, 300, 12, "#00000020")
    b += g(man(0, 0, 1, 1, coat="#1c1a22", trousers="#1c1a22", hair="#7a5a3a", style="long", beard=("#7a5a3a", 52), tall=1.04, wide=1.15, arm=[(20, 50), (60, 62)]), 420, 780, 1.7)
    b += man(250, 800, 1.5, 1, coat="#2a2a30", hair="#3a2a1c", style="short", arm=[(14, 56), (40, 90)])
    for sx, so in ((560, .55), (640, .4), (700, .3)): b += smoke(sx, 440, 190, sx, "#f0e6d0", so, 3, 22)
    b += sonia(900, 790, 1.7, -1, dress="#6a6a74", arm=[(-4, 60), (14, 104)])
    b += rect(1360, 160, 190, 640, "#2a1c16") + rect(1372, 172, 166, 628, "#4a3424") + circ(1380, 500, 7, GOLD)
    b += rodion(1250, 800, 1.7, -1, arm=[(-10, 60), (-6, 112)])
    b += glow(1100, 360, 420, "#fff0b0", .25)
    return b

# ------------------------------------------------------------------ 3. Porfiry in the garret
def pic_porfiry_smoke():
    b = wall("#bda048", "#ae9238", "#40291c", 690)
    b += rect(0, 0, W, 70, "#32261c")
    b += window(1090, 150, 320, 340, sky=("#7a6a8a", "#e8a070"), rain=False, garden=False, curtain=None)
    b += sofa(100, 700, 400, "#6a5238")
    b += rodion(300, 700, 1.7, 1, sit=True, seat="#5a4430", arm=[(30, 70), (80, 110)], arm2=[(30, 60), (60, 46)], tilt=6)
    b += table(790, 570, 220, 130, "#6a4a30")
    b += g(ell(0, 0, 24, 6, "#cfd6e4"), 780, 566, 1)
    b += chair(960, 700, 1.4, "#4a2e1c", -1)
    b += porfiry(960, 700, 1.7, -1, sit=True, arm=[(20, 70), (-30, 76)], arm2=[(-8, 56), (-40, 40)])
    b += smoke(850, 570, 190, 7, "#d8d0c4", .6, 4, 24) + smoke(700, 440, 120, 9, "#d8d0c4", .35, 3, 20)
    b += rect(60, 110, 70, 100, "#e8dcc0", 3)
    b += fog(100, 560, "#d8cfc0", .22)
    b += glow(1250, 320, 440, "#ffa86a", .3)
    return b

# ------------------------------------------------------------------ 4. the tavern back room
def pic_tavern_back_room():
    b = wall("#5a3a2c", "#4a2e22", "#2c1a14", 640)
    b += rect(0, 0, W, 80, "#2a1812")
    b += window(1150, 160, 260, 280, sky=("#5a6270", "#8a8e98"), rain=False, garden=False, curtain=None)
    b += rect(100, 100, 330, 520, "#3a2218") + rect(120, 120, 290, 480, "#4a3022") + rect(250, 300, 14, 300, "#2a1810")
    b += frame(560, 170, 200, 250, "#5a4a3a") + frame(820, 190, 170, 130, "#4a5a50")
    b += table(780, 540, 520, 190, "#8a6a40")
    for x_ in (620, 700, 960): b += cup(x_, 536, 1.0)
    b += rect(910, 460, 34, 80, "#2c4a34", 5) + rect(918, 430, 18, 38, "#2c4a34", 4)
    b += lamp(1000, 540, .8, "#c8603c")
    b += g(svidrigailov(0, 0, 1, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (80, 100)], arm2=[(20, 60), (60, 40)]), 520, 760, 1.7)
    b += rodion(1130, 760, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(-20, 66), (-60, 56)], arm2=[(-6, 60), (-20, 100)])
    b += woman(1450, 820, 1.35, -1, dress="#8a3a44", hair="#2a1e1e", style="long", arm=[(10, 60), (50, 70)])
    b += glow(900, 420, 520, "#ffb060", .25)
    return b

# ------------------------------------------------------------------ 5. the bridge: Dounia and Svidrigailov
def pic_bridge_dounia():
    b = sky(0, 520, "#d6c2b8", "#f0d8b0", "#f6e6c8")
    b += facade(0, 150, 420, 400, "#d8c590", rows=5, cols=5, lit=.15, seed=3) + facade(1180, 100, 420, 450, "#c9a888", rows=5, cols=5, lit=.1, seed=5)
    b += facade(440, 260, 300, 290, "#cdd0b8", rows=4, cols=4, lit=0, seed=9)
    b += vgrad(0, 540, W, 360, "#7a8a98", "#4a5868")
    for k in range(10): b += line(60 + k * 170, 600 + (k % 3) * 40, 200 + k * 170, 600 + (k % 3) * 40, "#a8b6c4", 3, op(.35))
    b += rect(0, 520, W, 40, "#8a8478") + rect(0, 555, W, 14, "#5a5650")
    b += path("M300 640 L1300 640 L1300 600 L300 600 Z", "#00000000")
    # wooden bridge
    b += path("M-40 640 C300 520 1000 520 1640 640 L1640 700 L-40 700 Z", "#6a4a30") + path("M-40 640 C300 520 1000 520 1640 640", "none", "#3a2a1c", 12)
    for k in range(14):
        xx = 40 + k * 120; yy = 590 + abs(k - 6.5) * 6
        b += line(xx, yy, xx, yy - 80, "#3a2a1c", 8)
    b += path("M-40 560 C300 440 1000 440 1640 560", "none", "#4a3424", 10)
    b += rect(0, 700, W, 200, "#4a4a50") + "".join(line(k * 160, 700, k * 160 - 60, 900, "#3a3a40", 3, op(.5)) for k in range(12))
    # people on the bridge
    b += rodion(240, 710, 1.1, 1, arm=[(6, 60), (6, 112)])
    b += dounia(820, 700, 1.0, -1, arm=[(6, 60), (14, 104)])
    b += svidrigailov(1250, 700, 1.0, -1, arm=[(0, 64), (6, 110)])
    b += lamppost(500, 700, .8, False) + lamppost(1080, 700, .8, False)
    b += glow(800, 300, 700, "#ffd8a0", .3)
    return b

# ------------------------------------------------------------------ 6. the locked door
def pic_locked_door():
    b = wall("#a0866a", "#927858", "#3e2a1e", 670)
    b += rect(0, 0, W, 60, "#2e2018")
    b += rect(560, 130, 280, 560, "#2a1c16") + rect(580, 150, 240, 520, "#4a3424") + rect(600, 180, 200, 210, "#3e2a1e", 4) + rect(600, 420, 200, 220, "#3e2a1e", 4) + circ(800, 420, 11, GOLD) + circ(800, 450, 6, "#1c1a20")
    b += glow(700, 700, 260, "#fff0c0", .22)
    b += window(1150, 150, 300, 340, sky=("#6a5a6a", "#d8946a"), rain=False, garden=False, curtain="#5a2a34")
    b += sofa(1050, 700, 300, "#4a3a44")
    b += table(300, 560, 300, 140, "#8a6a40") + cup(260, 556, 1.1) + g(rect(-8, -50, 16, 50, "#e8e0c8") + circ(0, -50, 12, "#e8e0c8"), 360, 556, 1)
    b += dounia(630, 780, 1.75, 1, arm=[(30, 40), (70, 20)], arm2=[(20, 50), (60, 80)])
    b += svidrigailov(1130, 760, 1.5, -1, arm=[(4, 60), (14, 112)], arm2=[(4, 62), (16, 108)]) if False else ""
    b += svidrigailov(1330, 790, 1.7, 1, arm=[(6, 60), (14, 112)])
    b += rect(0, 0, W, H, "#1a0c14", 0, op(.14))
    return b

# ------------------------------------------------------------------ 7. the rainy night, the bridge
def pic_rain_bridge():
    b = sky(0, 900, "#0e1220", "#1c2236", "#2a2e42")
    b += rect(0, 380, 1600, 4, "#0a0c16", 0, op(.0))
    b += facade(0, 200, 520, 380, "#2c2a3a", win=("#14141e", "#ffc873"), rows=5, cols=5, lit=.35, seed=11, cornice="#00000050")
    b += facade(1120, 160, 480, 420, "#2e2c38", win=("#14141e", "#ffc873"), rows=5, cols=5, lit=.3, seed=14, cornice="#00000050")
    b += facade(560, 300, 520, 280, "#262634", win=("#14141e", "#ffc873"), rows=3, cols=6, lit=.2, seed=17, cornice="#00000050")
    b += vgrad(0, 580, W, 320, "#1a2236", "#0a0e18")
    for k in range(9): b += path(f"M{100+k*170} {640+(k%3)*30} q40 -6 100 0", "none", "#6a7a9a", 3, op(.3))
    b += path("M-40 700 C300 580 1000 580 1640 700 L1640 760 L-40 760 Z", "#2a2420") + path("M-40 700 C300 580 1000 580 1640 700", "none", "#14100e", 12)
    for k in range(14):
        xx = 40 + k * 120; yy = 650 + abs(k - 6.5) * 6
        b += line(xx, yy + 30, xx, yy - 50, "#14100e", 8)
    b += path("M-40 620 C300 500 1000 500 1640 620", "none", "#14100e", 8)
    b += rect(0, 760, W, 140, "#1c1a22")
    b += "".join(line(120 + k * 190, 790 + (k % 2) * 40, 170 + k * 190, 790 + (k % 2) * 40, "#8a9ab8", 3, op(.25)) for k in range(8))
    b += lamppost(360, 700, 1.0, True, .6) + lamppost(1180, 700, 1.0, True, .6)
    b += ell(360, 790, 130, 18, "#ffd98a", op(.22)) + ell(1180, 790, 130, 18, "#ffd98a", op(.22))
    b += svidrigailov(760, 740, 1.15, 1, coat="#8a8a8a", arm=[(-4, 62), (6, 110)])
    b += ell(760, 745, 70, 10, "#00000060")
    b += rain(2, 500, .5, "#c8d4ea") + rain(3, 220, .7, "#e8eef8")
    b += rect(0, 0, W, H, "#0a0c18", 0, op(.15))
    return b

# ------------------------------------------------------------------ 8. the hotel room, empty
def pic_hotel_room():
    b = rect(0, 0, W, H, "#4a4a3a") + "".join(rect(x, 0, 12, 700, "#3e3e30", 0, op(.6)) for x in range(20, W, 90))
    b += path("M0 0 L1600 0 L1600 150 L0 330 Z", "#2c2a22")
    b += rect(0, 700, W, 200, "#26201a") + "".join(line(800 + (x - 800) * .5, 700, x, H, "#000", 3, op(.3)) for x in range(-400, 2200, 150))
    b += rect(0, 660, W, 60, "#00000030")
    b += window(1150, 260, 250, 300, sky=("#1c2236", "#3a4258"), rain=True, garden=False, curtain=None, seed=8)
    b += rect(90, 480, 640, 40, "#5a432c", 6) + rect(90, 440, 70, 260, "#5a432c", 4) + rect(660, 400, 70, 300, "#5a432c", 4)
    b += rect(150, 520, 530, 100, "#8a8a7a", 8) + path("M160 520 C300 470 500 490 670 530 L670 600 L160 600 Z", "#6a6a60") + ell(300, 505, 130, 24, "#d8d8cc")
    b += path("M330 505 C380 480 440 500 470 530", "none", "#5a5a50", 5)
    b += rect(840, 480, 180, 20, "#5a432c", 4) + rect(850, 500, 14, 190, "#5a432c") + rect(996, 500, 14, 190, "#5a432c") + rect(850, 600, 160, 12, "#4a3622")
    b += candle(930, 480, 1.7)
    b += glow(930, 430, 560, "#ffc873", .38)
    b += chair(1020, 700, 1.5, "#4a3622") + path("M1000 540 C1010 520 1060 520 1070 545 L1085 680 L990 690 Z", "#8a8a8a") + path("M1020 620 L1070 620", "none", "#6a6a6a", 4)
    b += g(path("M-30 0 L30 0 L26 -40 L-26 -40 Z", "#26201a") + ell(0, -40, 26, 6, "#3a2c20"), 1250, 745, 1.8) if False else ""
    b += rect(1300, 680, 150, 26, "#14100e", 0, op(.3))
    b += f'<polygon points="90,700 330,640 520,640 400,700" fill="#00000030"/>'
    return b

# ------------------------------------------------------------------ 9. the fire-tower in mist
def pic_svidrigailov_pistol():
    b = sky(0, 900, "#c4c8c2", "#dcdcd0", "#e8e6dc")
    b += facade(0, 280, 360, 360, "#b8b09c", win=("#6a6a66", "#ffd98a"), rows=3, cols=4, lit=0, seed=2) + facade(1240, 250, 360, 380, "#b0a890", win=("#6a6a66", "#ffd98a"), rows=3, cols=4, lit=0, seed=3)
    b += fog(250, 700, "#e8e6dc", .6)
    # the fire-tower: a long yellow building with a tall wooden watch tower
    b += rect(440, 420, 720, 240, "#c4aa5c") + rect(440, 410, 720, 16, "#8a7a3a") + "".join(rect(470 + k * 110, 470, 56, 80, "#5a5444") for k in range(6))
    b += rect(740, 220, 120, 210, "#b89a4a") + rect(724, 206, 152, 20, "#7a6228") + path("M730 206 L800 150 L870 206 Z", "#6a5230") + rect(776, 238, 48, 60, "#2a2418") + rect(796, 150, 8, -60, "#3a2a1c")
    b += rect(790, 560, 90, 100, "#3a2a1c") + rect(790, 560, 90, 8, "#2a1c14")
    b += rect(680, 560, 80, 100, "#5a3a24") + path("M680 560 L720 520 L760 560 Z", "#3a2418")
    b += fog(330, 720, "#e6e4da", .42)
    # wet cobbles and a puddle
    b += vgrad(0, 640, W, 260, "#7a7a76", "#4a4a4c")
    b += "".join(line(800 + (x - 800) * .5, 660, x, H, "#3a3a3c", 3, op(.4)) for x in range(-300, 1900, 140))
    b += ell(1000, 790, 280, 34, "#b8bcc0", op(.5)) + ell(470, 840, 200, 24, "#b8bcc0", op(.4))
    b += lamppost(280, 700, 1.0, True, .35) + lamppost(1360, 700, 1.0, False)
    b += tree(150, 700, 380, "#3a2e22", ("#6a7a5c", "#788868", "#5a6a4e"), 4)
    # Achilles the watchman in the brass helmet, at the gate, startled
    b += man(1010, 760, 1.0, -1, coat="#8a8478", trousers="#4a4036", hair="#3a2a1c", arm=[(-30, 50), (-46, 30)])
    hx, hy = 1010 - 6, 760 - 302 * 1.0
    b += path(f"M{hx-24} {hy-8} C{hx-24} {hy-44} {hx+24} {hy-44} {hx+24} {hy-8} Z", "#c79a4a") + rect(hx - 27, hy - 10, 54, 7, "#a87a2a")
    # Svidrigailov in profile, revolver to the temple (silhouette in mist)
    b += svidrigailov(660, 800, 1.15, 1, arm=[(58, 8), (36, -44)], arm2=[(-8, 62), (4, 112)])
    sh = 800 - (140 * 1.03 + 122 * 1.03) * 1.15
    px, py = 660 + 22 * 1.15, sh - 36 * 1.15
    b += rect(px - 26, py - 6, 34, 9, "#1a1a1c", 2) + rect(px - 2, py - 2, 8, 20, "#1a1a1c", 2)
    b += fog(0, H, "#ece8de", .3)
    return b

# ------------------------------------------------------------------ 10. the mother's blessing
def pic_blessing():
    b = wall("#b49a76", "#a68c68", "#4e3626", 680)
    b += rect(0, 0, W, 60, "#00000025")
    b += window(160, 160, 300, 340, sky=("#e8c890", "#f6e4b8"), rain=False, garden=False, curtain="#6a4a3a")
    b += f'<polygon points="160,500 460,500 800,900 100,900" fill="#ffe8a0" opacity=".16"/>'
    b += icon_corner(1260, 270, 1.5)
    b += g(rect(-60, -120, 120, 120, "#6a4a30", 4) + rect(-70, -130, 140, 14, "#7a5a3a", 3), 1260, 700, 1.2)
    b += rug(760, 800, 380)
    b += g(table(0, 0, 220, 130, "#e8dcc0"), 520, 570, 1) + g(rect(-24, -50, 48, 50, "#6a4a30", 3) + rect(-18, -56, 36, 8, "#a8884a"), 520, 560, 1)
    b += rodion(600, 790, 1.75, 1, tilt=10, arm=[(-4, 62), (-2, 114)])
    b += pulcheria(870, 790, 1.7, -1, arm=[(-34, 40), (-56, -12)], arm2=[(-8, 58), (-14, 104)])
    b += glow(1260, 400, 460, "#ff9a5a", .3)
    b += glow(700, 420, 500, "#ffe0a0", .2)
    return b

# ------------------------------------------------------------------ 11. the Haymarket: the kneeling
def pic_haymarket_kneel():
    b = sky(0, 560, "#8a6a8a", "#e89a6a", "#f6cc90")
    b += circ(1180, 470, 90, "#ffe0a0", op(.5))
    # distant church
    b += rect(150, 200, 110, 300, "#d8d0b8") + path("M135 200 Q205 80 275 200 Z", "#3a6a5a") + circ(205, 100, 12, GOLD) + line(205, 100, 205, 60, GOLD, 5) + circ(205, 55, 8, "none", f'stroke="{GOLD}" stroke-width="4"')
    b += facade(0, 380, 360, 220, "#d4b88c", win=("#4a4450", "#ffc873"), rows=2, cols=5, lit=.2, seed=21) + facade(1210, 340, 400, 260, "#c8a888", win=("#4a4450", "#ffc873"), rows=3, cols=5, lit=.2, seed=22) + facade(700, 420, 420, 180, "#d0c8a8", win=("#4a4450", "#ffc873"), rows=2, cols=5, lit=.1, seed=23)
    b += vgrad(0, 600, W, 300, "#9a8a78", "#5a4e44")
    # stalls
    for sx in (390, 1000):
        b += rect(sx, 520, 220, 90, "#6a4a30") + path(f"M{sx-20} 520 L{sx+240} 520 L{sx+210} 470 L{sx+10} 470 Z", "#a84a3a") + "".join(rect(sx + 10 + k * 50, 470, 25, 50, "#e8dcc0", 0, op(.6)) for k in range(4))
    # cart
    b += rect(250, 640, 200, 40, "#6a4a30") + circ(300, 700, 40, "#3a2a1c") + circ(300, 700, 12, "#6a4a30") + circ(420, 700, 40, "#3a2a1c") + circ(420, 700, 12, "#6a4a30")
    # the crowd from behind, a ring round the kneeling figure
    r = R(5)
    pts = [(520, 640), (580, 660), (640, 700), (1040, 640), (1100, 668), (1180, 700), (480, 720), (680, 760), (950, 720), (1260, 740), (380, 790), (1380, 800), (1140, 780), (610, 830), (990, 820), (860, 740), (760, 700), (500, 840), (1300, 850)]
    cols = ["#5a4a3a", "#4a5a4a", "#6a3a3a", "#3a3a4a", "#7a6a4a", "#5a3a4a"]
    for k, (px, py) in enumerate(sorted(pts, key=lambda p: p[1])):
        sc = .6 + (py - 640) / 480 * .8
        kind = "w" if k % 3 == 0 else "m"
        b += back_person(px, py, sc, cols[k % 6], kind, ["#a8484a", "#c8b070", "#4a6a8a", "#8a4a6a"][k % 4] if kind == "w" else None)
    # Raskolnikov kneeling and bowed: tiny, in the middle
    kx, ky = 800, 790
    b += ell(kx, ky + 4, 78, 12, "#00000045")
    b += path(f"M{kx-60} {ky} C{kx-60} {ky-60} {kx-20} {ky-100} {kx+30} {ky-90} C{kx+60} {ky-80} {kx+70} {ky-40} {kx+70} {ky} Z", "#3a4438") + path(f"M{kx-60} {ky-6} L{kx-90} {ky-2}", "none", "#2a2a30", 20)
    b += circ(kx + 62, ky - 50, 22, "#e4b89a") + path(f"M{kx+40} {ky-60} C{kx+42} {ky-84} {kx+86} {ky-74} {kx+84} {ky-48} Z", "#3a2a22")
    b += hat(kx - 120, ky + 4, .9)
    b += glow(1180, 480, 600, "#ffb070", .22)
    b += fog(540, 700, "#f0d8b8", .25)
    return b

ITEMS = [
 dict(name="p6_fog_garret", fn=pic_fog_garret, part="6.I", para=1, alt="Raskolnikov sits hunched on the sofa of his yellow-papered garret while a grey fog presses at the window.",
      fig={"caption": "The fog of those days", "caption_ru": "Туман тех дней"}, art_part=True),
 dict(name="p6_requiem", fn=pic_requiem, part="6.I", para=4, alt="In Sonia's sunlit room a priest from behind and rising incense at the requiem; Sonia stands by, Raskolnikov waits at the door.",
      fig={"caption": "The requiem for Katerina Ivanovna", "caption_ru": "Панихида по Катерине Ивановне"}, art_part=False),
 dict(name="p6_porfiry_smoke", fn=pic_porfiry_smoke, part="6.II", para=5, alt="Porfiry sits across from Raskolnikov in the dusk-lit garret, cigarette smoke curling between them.",
      fig={"caption": "Porfiry comes to explain", "caption_ru": "Порфирий пришёл объясниться"}, art_part=False),
 dict(name="p6_tavern_back_room", fn=pic_tavern_back_room, part="6.III", para=15, alt="In a dim tavern back room Svidrigailov and Raskolnikov face each other across a table of glasses and a bottle.",
      fig={"caption": "Svidrigailov's tavern", "caption_ru": "Трактир Свидригайлова"}, art_part=False),
 dict(name="p6_bridge_dounia", fn=pic_bridge_dounia, part="6.V", para=26, alt="At dusk on a wooden canal bridge Raskolnikov walks away as Dounia meets Svidrigailov, all three small.",
      fig={"caption": "Dounia on the bridge", "caption_ru": "Дуня на мосту"}, art_part=False),
 dict(name="p6_locked_door", fn=pic_locked_door, part="6.V", para=82, alt="In Svidrigailov's rooms Dounia stands before a locked door while he waits by the dusk window.",
      fig={"caption": "The locked door", "caption_ru": "Запертая дверь"}, art_part=False),
 dict(name="p6_rain_bridge", fn=pic_rain_bridge, part="6.VI", para=16, alt="A lone man in a light coat crosses a bridge at midnight in heavy rain under two gas lamps.",
      fig={"caption": "Midnight in the rain", "caption_ru": "Полночь под дождём"}, art_part=False),
 dict(name="p6_hotel_room", fn=pic_hotel_room, part="6.VI", para=26, alt="A narrow shabby hotel room at night: a rumpled bed, a candle on a bare table, rain on the small window, nobody there.",
      fig={"caption": "The hotel room", "caption_ru": "Номер в гостинице"}, art_part=False),
 dict(name="p6_svidrigailov_pistol", fn=pic_svidrigailov_pistol, part="6.VI", para=46, alt="In foggy dawn before the yellow fire-tower, Svidrigailov raises a revolver to his temple while the watchman in a brass helmet stares.",
      fig={"caption": "The last moment", "caption_ru": "Последняя минута"}, art_part=False),
 dict(name="p6_blessing", fn=pic_blessing, part="6.VII", para=27, alt="Before the icon corner a grey-haired mother makes the sign of the cross over her bowed son.",
      fig={"caption": "A mother's blessing", "caption_ru": "Материнское благословение"}, art_part=False),
 dict(name="p6_haymarket_kneel", fn=pic_haymarket_kneel, part="6.VIII", para=26, alt="At sunset in the Haymarket a small kneeling figure bows to the earth, ringed by the backs of the crowd.",
      fig={"caption": "Kneeling in the Haymarket", "caption_ru": "На коленях на Сенной"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_p6.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")
