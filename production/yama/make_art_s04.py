#!/usr/bin/env python3
"""Yama, segment 04: chapters 2.XI - 2.XV (the hotel corridor at dawn, the morning tea, the cabinet at the Sparrows, the shuttered hall on Yamskaya)."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def heart(x, y, s=1.0, col="#f2f6ff"):
    return g(path("M0 18 C-26 -4 -16 -26 0 -12 C16 -26 26 -4 0 18 Z", col), x, y, s)

def chair(x, y, s=1.0, col="#6a3a2a"):
    return g(rect(-26, -50, 52, 10, col, 3) + rect(-24, -40, 8, 40, col) + rect(16, -40, 8, 40, col) + rect(-26, -110, 8, 62, col) + rect(-26, -112, 52, 8, col, 3), x, y, s)

# ---------------------------------------------------- 1. the dim hotel corridor, a skylight, a dying lamp
def corridor():
    vx, vy = 800, 430
    b = rect(0, 0, W, H, "#2a2024")
    b += path(f"M0 0 L{vx-190} {vy-150} L{vx+190} {vy-150} L{W} 0 Z", "#3a2e30")      # ceiling
    b += rect(vx - 190, vy - 150, 380, 330, "#1e1618")                                    # far end
    b += path(f"M0 {H} L{vx-190} {vy+180} L{vx+190} {vy+180} L{W} {H} Z", "#4a3426")      # floor
    b += path(f"M0 0 L{vx-190} {vy-150} L{vx-190} {vy+180} L0 {H} Z", "#4e4038")          # left wall
    b += path(f"M{W} 0 L{vx+190} {vy-150} L{vx+190} {vy+180} L{W} {H} Z", "#463a34")      # right wall
    for k, (a, c) in enumerate(((60, 310), (390, 560), (610, 700))):
        t0, t1 = a / 800, c / 800
        def lw(t): return t * (vx - 190)
    # doors on the left wall (skewed quads), numbers omitted
    for xa, xb in ((30, 170), (250, 350), (440, 500)):
        def ytop(x): return 120 + (x / (vx - 190)) * (vy - 150 - 120) - (1 - x / (vx - 190)) * 20 * 0
        def ytop_(x): return 0 + (x / (vx - 190)) * (vy - 150) + (1 - x / (vx - 190)) * 150
        def ybot(x): return H - (x / (vx - 190)) * (H - vy - 180) - (1 - x / (vx - 190)) * 120
        b += path(f"M{xa} {ytop_(xa):.0f} L{xb} {ytop_(xb):.0f} L{xb} {ybot(xb):.0f} L{xa} {ybot(xa):.0f} Z", "#2a1a14")
        b += path(f"M{xa+8} {ytop_(xa)+30:.0f} L{xb-6} {ytop_(xb)+18:.0f} L{xb-6} {ybot(xb)-20:.0f} L{xa+8} {ybot(xa)-30:.0f} Z", "#3a261c")
    for xa, xb in ((1430, 1570), (1250, 1350), (1100, 1160)):
        def ytop_(x): return 0 + ((W - x) / (vx - 190)) * (vy - 150) + (1 - (W - x) / (vx - 190)) * 150
        def ybot(x): return H - ((W - x) / (vx - 190)) * (H - vy - 180) - (1 - (W - x) / (vx - 190)) * 120
        b += path(f"M{xa} {ytop_(xa):.0f} L{xb} {ytop_(xb):.0f} L{xb} {ybot(xb):.0f} L{xa} {ybot(xa):.0f} Z", "#2a1a14")
        b += path(f"M{xa+6} {ytop_(xa)+18:.0f} L{xb-8} {ytop_(xb)+30:.0f} L{xb-8} {ybot(xb)-20:.0f} L{xa+6} {ybot(xa)-30:.0f} Z", "#3a261c")
    # a runner on the floor
    b += path(f"M{vx-90} {vy+180} L{vx+90} {vy+180} L{vx+330} {H} L{vx-330} {H} Z", "#5a2a2c", None, 0, op(.8))
    # two small skylights letting thin daylight in
    for sx in (560, 960):
        b += path(f"M{sx} 6 L{sx+150} 6 L{sx+120} 40 L{sx+30} 40 Z", "#c9d4dc")
        b += path(f"M{sx+20} 40 L{sx+130} 40 L{sx+240} {H-110} L{sx-90} {H-110} Z", "#dbe4ea", None, 0, op(.12))
    # the dying tin lamp on the right wall and its haze
    b += glow(1300, 330, 330, "#ffb560", .45)
    b += rect(1290, 300, 20, 8, "#7a6a50") + rect(1274, 308, 52, 40, "#8a7a5a", 4) + path("M1290 304 C1296 270 1304 270 1310 304 Z", "#ffcc66") + line(1300, 348, 1300, 372, "#5a4a3a", 6)
    b += g(ell(0, 0, 90, 14, "#000", op(.35)), 800, 872)
    # Lichonin leans on the wall by his door, tired and quiet
    b += lichonin(300, 880, 1.7, 1, arm=[(10, 70), (20, 100)])
    b += glow(300, 520, 360, "#ffd9a0", .14)
    return b

# ---------------------------------------------------- 2. the morning tea in the room
def tea_room():
    b = wall("#8a7a58", "#7a6a4c", "#6a4a30", 640)
    b += rect(0, 0, W, 10, "#4a3a28")
    b += window(1200, 90, 250, 330, sky=("#8fc0e8", "#e8dca0"), rain=False, garden=False, curtain=None)
    b += glow(1325, 250, 560, "#fff0b0", .35)
    b += frame(220, 140, 150, 190, "#556458") + frame(470, 170, 110, 140, "#6a5a48")
    # a divan with a folded blanket, a washstand
    b += rect(60, 480, 420, 120, "#6a4030", 14) + rect(60, 430, 420, 70, "#7a4a38", 14) + rect(90, 600, 18, 60, "#2a1a14") + rect(430, 600, 18, 60, "#2a1a14")
    b += rect(80, 500, 130, 40, "#e8e0cc", 8)
    b += rect(1080, 520, 120, 140, "#4a3226", 4) + ell(1140, 520, 40, 10, "#e8e8e0") + path("M1110 520 L1120 480 L1160 480 L1170 520 Z", "#dfe6ee")
    b += rug(800, 800, 640, "#5a3a3a")
    b += table(800, 570, 440, 190, "#efe8d6")
    b += samovar(700, 570, 1.25)
    b += cup(880, 584, 1.2) + cup(950, 590, 1.2) + plate(800, 592, "#c89048", .8) + g(rect(-40, -8, 80, 18, "#c9ac70", 8) + rect(-30, -14, 60, 10, "#ddc488", 5), 780, 594)
    # steam
    b += path("M700 330 C690 300 720 285 706 255", "none", "#fff", 8, op(.35))
    # Lichonin fusses behind the table, Lyubka sits and watches
    b += lichonin(500, 830, 1.8, 1, arm=[(30, 40), (110, 70)])
    b += lyuba(1010, 830, 1.65, -1, sit=True, seat="#5a3a28", arm=[(10, 60), (-30, 90)], dress="#b49a8a")
    return b

# ---------------------------------------------------- 3. the narrow private cabinet at the Sparrows
def sparrows_cabinet():
    b = rect(0, 0, W, 640, "#6a4a38") + "".join(rect(x, 0, 6, 640, "#00000022") for x in range(0, W, 64))
    b += vgrad(0, 640, W, 260, "#3a2418", "#1a0e0a")
    b += rect(0, 590, W, 60, "#00000028")
    # the low cut-off window high on the wall: only boots, umbrellas and canes pass by
    b += rect(560, 70, 480, 120, "#2a1a14", 4) + rect(572, 82, 456, 96, "#9aa6b0")
    for px, col in ((620, "#2a2a30"), (720, "#3a2a22"), (850, "#1c1c22"), (930, "#4a3a30")):
        b += path(f"M{px} 178 L{px+8} 128 L{px+34} 128 L{px+40} 178 Z", col) + ell(px + 22, 178, 30, 8, "#151515")
    b += line(790, 178, 810, 100, "#3a2a22", 5) + path("M770 110 Q840 70 900 110 Z", "#42425a")
    # gas lamps on the wall, burning all day
    for gx in (300, 1300):
        b += glow(gx, 300, 360, "#ffe8a0", .5) + rect(gx - 6, 240, 12, 40, "#8a7a4a") + path(f"M{gx} 240 C{gx+12} 210 {gx+8} 200 {gx} 190 C{gx-8} 200 {gx-12} 210 {gx} 240 Z", "#ffe27a") + path(f"M{gx-26} 282 L{gx+26} 282 L{gx+16} 250 L{gx-16} 250 Z", "#cfe0e8", None, 0, op(.7))
    b += rect(220, 150, 150, 190, "#a8883a", 4) + rect(232, 162, 126, 166, "#5a6a5c")
    b += rect(1240, 150, 150, 190, "#a8883a", 4) + rect(1252, 162, 126, 166, "#6a5a4a")
    # people behind the long table
    seat = "#4a2a20"
    b += simanovsky(400, 850, 1.5, 1, sit=True, seat=seat, arm=[(14, 70), (60, 100)])
    b += soloviev(640, 850, 1.5, 1, sit=True, seat=seat, arm=[(20, 60), (60, 70)])
    b += nizheradze(1100, 850, 1.5, -1, sit=True, seat=seat, arm=[(14, 70), (50, 100)])
    b += lichonin(1330, 850, 1.5, -1, sit=True, seat=seat, arm=[(14, 70), (30, 100)])
    b += lyuba(870, 850, 1.45, 1, sit=True, seat=seat, arm=[(10, 70), (30, 100)], tilt=6, dress="#b49a8a")
    b += table(800, 610, 1120, 200, "#efe8d6")
    for x in (420, 600, 780, 960, 1140):
        b += plate(x, 640, "#b8602c" if x % 360 else "#c89048", .85)
    b += g(rect(-9, -64, 18, 64, "#2d4a30", 4) + rect(-4, -84, 8, 22, "#2d4a30"), 700, 650) + g(rect(-9, -64, 18, 64, "#2d4a30", 4) + rect(-4, -84, 8, 22, "#2d4a30"), 1010, 654)
    b += cup(560, 640, .9) + cup(1220, 650, .9)
    return b

def simanovsky(x, y, s=1.0, flip=1, **k):   # shaved, long hair, pince-nez, proud; a dark frock coat
    inner = man(0, 0, 1, 1, **{**dict(coat="#3a3a40", trousers="#202026", hair="#1c1418", style="long", wide=.95), **k})
    inner += circ(18, -271 * (k.get("tall", 1)) if False else -268, 6, "none", 'stroke="#c8c8d0" stroke-width="2"') if False else ""
    return g(inner, x, y, s, flip)

def nizheradze(x, y, s=1.0, flip=1, **k):   # the Georgian prince: dark, moustache, a cap-less dark coat
    return man(x, y, s, flip, **{**dict(coat="#4a3226", trousers="#241a16", hair="#14100e", style="short", moust="#14100e"), **k})

# ---------------------------------------------------- 4. the shuttered hall on Yamskaya in the morning
def shuttered_hall():
    b = rect(0, 0, W, 640, "#6a5a5a") + "".join(rect(x, 0, 10, 640, "#00000018") for x in range(0, W, 80))
    b += vgrad(0, 640, W, 260, "#4a3a30", "#1a1210")
    b += rect(0, 560, W, 80, "#00000028") + rect(0, 0, W, 90, "#00000030")
    # the closed shutters with cut-out hearts; blue dusty shafts of light slant down
    for wx in (260, 800, 1340):
        b += rect(wx - 150, 110, 300, 360, "#3a2a22", 4) + rect(wx - 138, 122, 276, 336, "#4a3a2e") + line(wx, 122, wx, 458, "#2a1a14", 6)
        for hx in (wx - 70, wx + 70):
            b += heart(hx, 250, 1.1, "#eef4ff") + glow(hx, 250, 80, "#dce8ff", .5)
            b += path(f"M{hx-20} 260 L{hx+20} 260 L{hx+180} 700 L{hx+30} 700 Z", "#cfdcf6", None, 0, op(.2))
    # oleographs (sweet pictures) and painted furniture
    for fx, fy in ((470, 200), (1000, 200), (1495, 200)):
        b += rect(fx, fy, 90, 120, GOLD, 4) + rect(fx + 8, fy + 8, 74, 104, "#b4887a") + ell(fx + 45, fy + 52, 22, 28, "#e4c0a8") + rect(fx + 8, fy + 80, 74, 32, "#6a7a6a")
    b += rect(60, 520, 380, 110, "#7a2a34", 12) + rect(60, 450, 380, 90, "#8a3440", 14)
    b += rect(1160, 520, 380, 110, "#7a2a34", 12) + rect(1160, 450, 380, 90, "#8a3440", 14)
    for cx in (520, 620, 980, 1080):
        b += chair(cx, 640, 1.0, "#a8784a")
    b += rug(800, 780, 540, "#3a2428")
    b += g(rect(-60, -130, 120, 130, "#2a1c1a", 4) + rect(-50, -120, 100, 40, "#d9d0bc"), 1480, 790, .0 + 1.0) if False else ""
    # one small figure, waiting in the middle of the dim hall
    b += lichonin(800, 840, 1.7, 1, arm=[(10, 70), (16, 106)], arm2=[(-4, 60), (6, 104)])
    b += g(ell(0, 0, 80, 12, "#000", op(.35)), 800, 842)
    b += glow(800, 500, 540, "#dce8ff", .12)
    return b

ITEMS = [
    dict(name="s04_hotel_corridor", fn=corridor, part="2.XI", para=1, alt="In a dim hotel corridor lit by a dying tin lamp and two skylights, the student Lichonin leans against the wall by his door in the grey early morning.",
         focus=[[0.5, 0.55], [0.2, 0.65], [0.82, 0.4]], fx="flicker", fig={"caption": "A sleepless morning in the corridor", "caption_ru": "Бессонное утро в коридоре"}, art_part=False),
    dict(name="s04_morning_tea", fn=tea_room, part="2.XIII", para=1, alt="In a sunny room Lichonin fusses with the samovar and rolls on the table while Lyubka sits and watches him quietly.",
         focus=[[0.5, 0.6], [0.35, 0.8], [0.64, 0.8]], fx=None, fig={"caption": "Tea with Lyubka", "caption_ru": "Чай с Любкой"}, art_part=False),
    dict(name="s04_sparrows_cabinet", fn=sparrows_cabinet, part="2.XIV", para=5, alt="In a small private room of the restaurant lit by gas, four students and Lyubka sit round a table; the high window shows only boots and umbrellas passing.",
         focus=[[0.5, 0.6], [0.5, 0.15], [0.55, 0.62]], fx="flicker", fig={"caption": "The students decide Lyubka's fate", "caption_ru": "Студенты решают судьбу Любки"}, art_part=False),
    dict(name="s04_shuttered_hall", fn=shuttered_hall, part="2.XV", para=17, alt="In the dim, shuttered hall of the house on Yamskaya a lone student waits among painted furniture while dusty blue shafts of light fall through heart-shaped holes.",
         focus=[[0.5, 0.55], [0.5, 0.3], [0.5, 0.88]], fx=None, fig={"caption": "The shuttered hall by day", "caption_ru": "Дом с закрытыми ставнями"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s04.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(meta))
