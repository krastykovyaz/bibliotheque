"""art_07.py: pictures of chapters XXXV-XXXVIII (Agafya, Varvara's return, Lemm, Panshin refused, Marfa and Liza)."""
from artbase import *


# ------------------------------------------------------------------ small helpers
def hat(x, y, s, hx, hy, flip=1, col="#17121a", straw=False, veil=False):
    """hat on a head centred at local (hx, hy) of a figure drawn at (x, y) with effective scale s."""
    if straw:
        b = ell(hx, hy - 36, 54, 12, "#d8c07a") + path(f"M{hx-26} {hy-38} Q{hx} {hy-84} {hx+28} {hy-38} Z", "#c8a85a") + rect(hx - 27, hy - 46, 54, 8, "#2a1c20")
        if veil:
            b += path(f"M{hx-40} {hy-34} C{hx-52} {hy+10} {hx-46} {hy+50} {hx-34} {hy+60} L{hx-10} {hy+30} Z", "#17121a", e=op(.8))
    else:
        b = ell(hx, hy - 24, 40, 9, col) + rect(hx - 22, hy - 66, 46, 44, col, 6)
    return g(b, x, y, s, flip)


def nightcap(x, y, s, hx, hy, flip=1):
    return g(path(f"M{hx-28} {hy-14} C{hx-30} {hy-62} {hx+22} {hy-62} {hx+28} {hy-16} Z", "#ece4d6") + path(f"M{hx+10} {hy-50} C{hx+40} {hy-60} {hx+52} {hy-30} {hx+46} {hy-4}", "none", "#ece4d6", 12), x, y, s, flip)


def tabletop(x, y, w, h=150, cloth="#7a5a3a"):
    return g(table(0, 0, w, h, cloth), x, y, 1.0)


def icon(x, y, s=1.0, lamp_=True):
    b = rect(-50, -130, 100, 130, "#c79a4a", 6) + rect(-40, -120, 80, 110, "#4a2a1a") + ell(0, -86, 24, 28, "#c8a050") + circ(0, -92, 14, "#d8b080") + path("M-30 -10 Q0 -64 30 -10 Z", "#7a2a2a")
    out = g(b, x, y, s)
    if lamp_:
        out += glow(x, y - 60 * s, 160 * s, "#ff9a4a", .45) + line(x, y - 190 * s, x, y - 150 * s, "#8a6a30", 3) + circ(x, y - 140 * s, 8 * s, "#ff7a3a")
    return out


def room_wall(col="#8a7a5e", stripe="#7a6a50", seed=1, fy=640):
    return wall(col, stripe, "#3a251c", fy, seed)


def door(x, y, w=170, h=470, col="#4a3024", open_=False):
    b = rect(x - 14, y - 14, w + 28, h + 14, "#2a1a14", 4)
    if open_:
        b += rect(x, y, w, h, "#120c10") + path(f"M{x} {y} L{x-60} {y+20} L{x-60} {y+h+14} L{x} {y+h} Z", col)
    else:
        b += rect(x, y, w, h, col) + rect(x + 14, y + 20, w - 28, h * .38, "#00000030", 4) + rect(x + 14, y + h * .5, w - 28, h * .42, "#00000030", 4) + circ(x + w - 22, y + h * .55, 8, GOLD)
    return b


def lying_man(x, y, s=1.0, **k):
    """a man lying on his back, head to the left; (x, y) = his feet, centre line."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90) scale({s} {s})">' + man(0, 0, 1.0, 1, **k) + "</g>"


# ------------------------------------------------------------------ 1. Liza's childhood house
def liza_childhood_house():
    b = wallroom("#8a8264", "#7a7258", lit=True, night=False, seed=71, wx=1180, rugcol="#4a2a38", curtain="#5a3040")
    b += tabletop(560, 690, 380, 150, "#e9e2d0")
    b += "".join(g(rect(-14, -20, 28, 40, "#f6f0e0", 3) + circ(-5, -6, 4, "#b02a2a"), 440 + i * 56, 698 + (i % 2) * 6, 1.0, 1, f'transform="rotate({i*14-30})"') if False else
                 f'<g transform="translate({430+i*52} {700+(i%2)*8}) rotate({i*16-30})">' + rect(-14, -20, 28, 40, "#f6f0e0", 3) + circ(-5, -6, 4, "#b02a2a") + "</g>" for i in range(5))
    b += lamp(760, 690, .6, "#d8a050", halo=False)
    b += woman(330, 880, .8, 1, dress="#6a5a78", hair="#a8a8a4", style="bun", sit=True, seat="#4a2e1c", tilt=10, arm=[(20, 50), (40, 90)])
    b += marya(930, 890, 1.5, 1, arm=[(50, 50), (96, 78)]) + child(1075, 880, 1.65, 1, col="#e8d0d8", hair="#2e1c12", arm=[(14, 60), (30, 90)])
    b += sofa(1330, 800, 300, "#5a2e34")
    return b


# ------------------------------------------------------------------ 2. Agafya young
def agafya_young():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, seed=72, wx=1100, rugcol="#5a2a3c", curtain="#7a3a3a")
    b += glow(1240, 300, 500, "#fff0c0", .22)
    b += tabletop(840, 690, 520, 160, "#f0e8d8") + samovar(960, 690, 1.35) + cup(800, 686, 1.1) + cup(700, 690, 1.1) + cup(1100, 690, 1.1)
    b += woman(560, 890, 1.65, 1, dress="#8a2a4a", hair="#4a2a1a", style="bun", arm=[(50, 40), (112, 78)], arm2=[(10, 60), (36, 100)])
    b += man(1370, 890, 1.45, -1, coat="#5a4a3a", hair="#8a8a86", style="short", moust="#8a8a86", sit=True, seat="#4a2e1c", arm=[(-20, 40), (-50, 70)])
    return b


# ------------------------------------------------------------------ 3. cattle-yard
def agafya_cattleyard():
    b = sky("day") + clouds(72, 4) + hill(470, "#8a9a68", 73, 20) + grass(520, seed=74)
    b += g(rect(-190, -170, 380, 170, "#8a6a44") + path("M-210 -166 L0 -280 L210 -166 Z", "#6a4a2c") + rect(-50, -120, 100, 120, "#3a2a1c") + "".join(rect(x, -150, 12, 150, "#6a4a2c") for x in (-170, 150)), 1260, 600, 1.0)
    b += fence(60, 760, 610) + tree(100, 560, 400, seed=75)
    b += g(ell(0, -70, 70, 38, "#f2ece0") + ell(-20, -80, 26, 20, "#7a4a2a") + ell(60, -92, 28, 22, "#f2ece0") + "".join(rect(x, -40, 10, 40, "#e0d8c8") for x in (-46, -20, 28, 52)) + circ(76, -98, 4, INK), 1060, 700, 1.1, -1)
    b += tarantass(480, 800, 1.0, 1) + horse(150, 800, .7, 1, col="#5a3a28")
    b += woman(820, 890, 1.55, -1, dress="#6a4a5a", hair="#cfcbc4", style="bun", arm=[(30, 50), (70, 80)])
    b += woman(520, 890, 1.55, 1, dress="#9a6a5a", hair="#3a2418", style="scarf", collar="#ffffff", arm=[(30, 40), (80, 56)])
    b += g(ell(0, 0, 38, 10, "#f4f0e6") + path("M-38 0 C-34 36 34 36 38 0 Z", "#f4f0e6"), 520 + 80 * 1.55 * .9, 890 - (252 - 56) * 1.55 * .9 - 6, 1.0)
    return b


# ------------------------------------------------------------------ 4. devout
def agafya_devout():
    b = room_wall("#4a3a2a", "#3e2e1e", 76) + rect(0, 0, W, H, "#0a0508", e=op(.25))
    b += glow(700, 320, 560, "#ff9a4a", .35) + icon(700, 560, 1.7) + rect(560, 590, 300, 20, "#4a2e1c")
    b += candle(620, 590, 1.3) + candle(800, 590, 1.1)
    b += rect(1000, 640, 340, 20, "#4a2e1c") + rect(1020, 660, 14, 190, "#4a2e1c") + rect(1306, 660, 14, 190, "#4a2e1c") + g(ell(0, 0, 54, 20, "#f4f0e6") + path("M-54 0 Q0 -50 54 0 Z", "#ece8dc"), 1160, 640, 1.0)
    b += agafya(450, 890, 1.8, 1, tilt=10, arm=[(30, 60), (70, 38)], arm2=[(0, 64), (56, 30)])
    return b


# ------------------------------------------------------------------ 5. Agafya and Liza
def agafya_and_liza():
    b = wallroom("#6a5a44", "#5a4a36", lit=True, night=True, seed=77, wx=1180, rugcol="#4a2a30", curtain="#4a3040")
    b += icon(300, 640, 1.5) + rect(230, 640, 140, 14, "#4a2e1c")
    b += tabletop(820, 700, 300, 150, "#8a6a44") + lamp(820, 696, .85, "#d89a40")
    b += circ(1000, 686, 22, "#8a2a2a")
    b += agafya(1030, 890, 1.75, -1, sit=True, seat="#3a261c", arm=[(-30, 40), (-60, 70)], arm2=[(-10, 54), (-50, 80)])
    b += line(1000, 660, 960, 700, "#cfc8bc", 4) + line(1020, 668, 970, 706, "#cfc8bc", 4)
    b += rect(520, 770, 100, 14, "#6a4a2c") + rect(530, 784, 10, 80, "#6a4a2c") + rect(600, 784, 10, 80, "#6a4a2c")
    b += g(woman(0, 0, 1, 1, "#9a98b0", "#2e1c12", "short", sit=True, arm=[(14, 60), (30, 100)], tilt=-8), 570, 770 + 108 * .78, .78)
    b += glow(800, 560, 480, "#ffc873", .28)
    return b


# ------------------------------------------------------------------ 6. Liza grown, at church at dawn
def liza_grown():
    b = sky("dawn") + clouds(78, 5, 80, 220, "#fff4e0", .6) + hill(520, "#8a9a78", 79, 18)
    b += grass(620, ("#7a9a60", "#4a6a38"), 80, 40)
    b += rect(420, 200, 760, 520, "#ece0c4") + path("M380 210 L800 90 L1220 210 Z", "#cdbf98") + rect(740, 20, 120, 80, "#ece0c4") + path("M730 24 L800 -30 L870 24 Z", "#5a7a5a") + rect(796, -50, 8, 50, GOLD)
    b += rect(430, 640, 740, 80, "#cfc6b0") + rect(400, 710, 800, 30, "#b8ae98") + rect(380, 738, 840, 30, "#a89e88")
    b += rect(660, 330, 280, 310, "#2a1a14", 4) + path("M660 440 Q800 270 940 440 L940 640 L660 640 Z", "#3a2418") + path("M690 440 Q800 320 910 440 L910 640 L690 640 Z", "#c89a4a", e=op(.85)) + glow(800, 520, 260, "#ffd890", .5)
    b += rect(470, 380, 60, 120, "#4a5060") + rect(1070, 380, 60, 120, "#4a5060") + rect(470, 380, 60, 12, "#cdbf98")
    b += tree(190, 700, 520, seed=81, leaf=("#4a6a38", "#5a7a44", "#3a5a30")) + tree(1430, 720, 540, seed=82, leaf=("#4a6a38", "#5a7a44", "#3a5a30"))
    b += liza(800, 880, 1.7, 1, dress="#9a98b0", arm=[(10, 60), (30, 96)], arm2=[(0, 64), (24, 92)])
    b += peasantwoman(1180, 870, 1.15, -1, dress="#5a4a3a") + peasantwoman(1300, 880, 1.2, -1, dress="#6a5a5a")
    return b


# ------------------------------------------------------------------ 7. Vasilyevskoye
def vasilyevskoye_anton():
    b = sky("dusk") + hill(500, "#4a5a48", 83, 16) + grass(560, ("#4a6a3a", "#2a3e26"), 84, 40)
    b += manor(1000, 680, 1.5, False, wall_="#bcb094") + rect(850, 520, 300, 18, "#8a7a64")
    b += rect(720, 600, 560, 40, "#8a7a64") + rect(700, 640, 600, 30, "#6a5a48")
    b += glow(920, 480, 120, "#ffc873", .3)
    b += tree(160, 700, 520, seed=85, leaf=("#2e4a2a", "#3a5a30", "#264022")) + tree(1500, 720, 440, seed=86, leaf=("#2e4a2a", "#3a5a30", "#264022"))
    b += rect(0, 0, W, H, "#201840", e=op(.18))
    b += lavretsky(420, 890, 1.6, 1, arm=[(10, 60), (30, 100)]) + anton(760, 890, 1.5, -1, tilt=-7, arm=[(-18, 62), (-44, 92)])
    return b


# ------------------------------------------------------------------ 8. Varvara kneels
def kneeling_varvara(x, y, s, flip=1):
    inner = woman(0, 0, 1, 1, dress="#17151c", hair="#5a3018", style="bun", sit=True, tilt=-10, arm=[(60, 70), (126, 80)], arm2=[(40, 54), (100, 70)])
    return f'<g transform="translate({x} {y}) rotate({8*flip}) scale({s*flip} {s*.8})">{inner}</g>'


def drawing_room_varvara():
    b = wallroom("#9a8e70", "#8a8060", lit=True, night=True, seed=88, wx=560, rugcol="#5a2a3c")
    b += door(1250, 190, 230, 450, open_=True)
    b += rect(1262, 560, 200, 80, "#6a4a2a") + rect(1300, 500, 150, 62, "#4a3220") + rect(1270, 460, 120, 50, "#7a5a34") + g(rect(0, 0, 40, 6, GOLD), 1262, 584, 1.0)
    b += tabletop(300, 690, 300, 130, "#7a5a3a") + lamp(300, 686, .8, "#e0a04a")
    b += kneeling_varvara(780, 880, 1.8)
    b += lavretsky(1080, 890, 1.65, -1, arm=[(-4, 66), (-8, 110)], arm2=[(-8, 62), (-4, 110)])
    return b


# ------------------------------------------------------------------ 9. confession, medium close
def varvara_confession():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=True, seed=89, wx=1210, rugcol="#5a2a3c")
    b += glow(800, 460, 700, "#ffc873", .3)
    b += tabletop(830, 740, 240, 120, "#7a5a3a") + lamp(830, 734, 1.0, "#e0a04a")
    b += varvara(480, 900, 1.85, 1, sit=True, seat="#5a3a4a", dress="#17151c", tilt=-8, arm=[(40, 66), (90, 40)], arm2=[(30, 66), (80, 56)])
    b += path("M560 585 q22 -14 44 0 q-10 20 -44 0", "#f6f0e6")
    b += lavretsky(1180, 900, 1.8, -1, arm=[(-4, 70), (-8, 112)], arm2=[(-8, 62), (-6, 110)])
    return b


# ------------------------------------------------------------------ 10. at the door
def lavretsky_at_door():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=True, seed=90, wx=360, rugcol="#5a2a3c")
    b += door(1160, 190, 230, 450, open_=False)
    b += chair(500, 800, 1.5, "#5a3a4a", -1)
    b += varvara(620, 890, 1.75, 1, dress="#17151c", tilt=6, arm=[(60, 30), (120, 10)], arm2=[(30, 60), (60, 80)])
    b += lavretsky(1000, 890, 1.7, 1, arm=[(40, 20), (90, -60)], arm2=[(-8, 66), (-6, 110)])
    return b


# ------------------------------------------------------------------ 11. Ada shown
def ada_shown():
    b = wallroom("#8a8264", "#7a7258", lit=True, night=True, seed=91, wx=1280, rugcol="#5a2a3c")
    b += tabletop(300, 700, 300, 130, "#7a5a3a") + candle(300, 696, 1.5)
    b += glow(560, 500, 520, "#ffc873", .3)
    b += varvara(680, 890, 1.75, 1, dress="#17151c", arm=[(34, 80), (86, 50)], arm2=[(26, 90), (60, 70)])
    b += ada(745, 800, 1.5, 1, arm=[(10, 50), (50, 20)])
    b += lavretsky(1180, 890, 1.7, 1, arm=[(30, 30), (44, -40)], arm2=[(-8, 62), (-4, 108)])
    return b


# ------------------------------------------------------------------ 12. bedchamber
def varvara_bedchamber():
    b = wallroom("#8a6a74", "#7a5a64", lit=True, night=True, seed=92, wx=1260, rugcol="#4a2a3c", curtain="#4a2a3a")
    b += bed(1230, 820, 1.35, quilt="#7a3a5a") + tabletop(300, 690, 300, 130, "#6a4a30") + lamp(300, 686, .9, "#d89a40")
    b += g(ell(0, 0, 90, 130, "#8a7a8a") + ell(0, 0, 76, 116, "#bcc4cc"), 300, 400, 1.0)
    b += justine(500, 890, 1.7, 1, arm=[(30, 54), (84, 34)], arm2=[(12, 60), (60, 60)])
    b += varvara(690, 890, 1.75, 1, dress="#e8dcd8", arm=[(20, 70), (50, 100)], arm2=[(-6, 60), (14, 100)])
    b += glow(420, 520, 460, "#ffc873", .25)
    return b


# ------------------------------------------------------------------ 13. night streets
def night_streets():
    b = starsky(93, 80, 560, "#0a0d28", "#252a50") + moon(1300, 140, 44)
    b += hill(480, "#14182c", 94, 14)
    b += g(rect(-30, -300, 60, 300, "#1a1e34") + path("M-40 -300 L0 -400 L40 -300 Z", "#1a1e34") + circ(0, -420, 8, GOLD), 800, 520, 1.0)
    # street receding
    b += vgrad(0, 520, W, 380, "#30343e", "#14161e") + path("M720 520 L880 520 L1500 900 L100 900 Z", "#3a3e48") + "".join(path(f"M{800+d*20} 520 L{800+d*140} 900", "none", "#242830", 3) for d in range(-6, 7, 3))
    for side in (-1, 1):
        for i, (xw, h, c) in enumerate(((120, 380, "#2a2c3c"), (160, 300, "#32344a"), (190, 240, "#2a2c3c"))):
            x0 = 700 - i * 230 if side < 0 else 900 + i * 230
            b += rect(x0 if side > 0 else x0 - xw, 520 - h, xw, h + 30, c)
            for k in range(2):
                b += rect((x0 if side > 0 else x0 - xw) + 18 + k * (xw / 2 - 6), 520 - h + 50 + (i % 2) * 20, 28, 40, "#ffc873" if (i + k) % 3 == 0 else "#3a3e56")
    b += g(rect(-5, -300, 10, 300, "#2a2a30") + rect(-18, -330, 36, 38, "#ffd890") + path("M-26 -330 L0 -356 L26 -330 Z", "#2a2a30"), 1180, 780, 1.1) + glow(1180, 450, 260, "#ffc873", .5)
    b += lavretsky(760, 890, 1.55, 1, coat="#34402f", tilt=6, arm=[(10, 60), (22, 100)], arm2=[(-8, 62), (-10, 104)])
    b += hat(760, 890, 1.55 * 1.04, 6, -302, 1, col="#17121a")
    b += rect(0, 0, W, H, "#050818", e=op(.25))
    return b


# ------------------------------------------------------------------ 14. Lemm at the window
def lemm_window():
    b = sky("dawn") + rect(0, 0, W, 700, "#202848", e=op(.3)) + hill(420, "#4a4a5a", 95, 14)
    b += vgrad(0, 700, W, 200, "#4a4e58", "#24262e")
    sx, sy, sw, sh_ = 760, 190, 280, 250
    b += rect(380, 80, 1040, 640, "#8a7a64") + path("M340 90 L900 -50 L1460 90 Z", "#5a3a2a") + "".join(rect(380 + k * 40, 80, 8, 640, "#7a6a54", e=op(.5)) for k in range(26))
    b += rect(sx - 14, sy - 14, sw + 28, sh_ + 14, "#2a1a14", 4) + rect(sx, sy, sw, sh_, "#1c1218") + glow(sx + sw / 2, sy + 120, 240, "#ffc873", .5)
    b += lemm(sx + 170, sy + 360, 1.5, -1, tilt=-4, arm=[(-30, 66), (-70, 120)])
    b += nightcap(sx + 170 - 6 * 1.35, sy + 360, 1.35, 0, -289 * 0 - (262 * .95 + 40) + 2 + 0, -1)
    b += rect(sx - 30, sy + sh_, sw + 60, 120, "#8a7a64") + rect(sx - 40, sy + sh_ - 4, sw + 80, 16, "#5a4a3a")
    b += rect(1180, 220, 130, 150, "#2a2230") + glow(1245, 300, 90, "#ffc873", .1) + rect(520, 260, 120, 140, "#2a2230")
    b += lavretsky(540, 890, 1.35, 1, tilt=3, arm=[(10, 60), (22, 100)], arm2=[(-8, 62), (-10, 104)])
    return b


# ------------------------------------------------------------------ 15. Lemm's room
def lemm_room():
    b = room_wall("#5a4a38", "#4e3e2c", 96)
    b += rect(1160, 130, 200, 260, "#10142c") + rect(1150, 120, 220, 12, "#2a1a14") + line(1260, 130, 1260, 390, "#2a1a14", 8) + line(1160, 250, 1360, 250, "#2a1a14", 8)
    b += g(ell(0, 0, 36, 56, "#8a5a2a") + rect(-8, -130, 16, 80, "#8a5a2a") + line(-18, -20, 18, 20, "#c8a060", 2), 300, 380, 1.0)
    b += rect(150, 140, 190, 130, "#3a2a1c", 4) + rect(160, 150, 170, 110, "#6a5a42") + "".join(line(170, 168 + i * 16, 320, 168 + i * 16, "#2a1c10", 2) for i in range(6))
    b += g(rect(-30, 0, 340, 22, "#4a3420") + rect(-20, 22, 14, 150, "#4a3420") + rect(266, 22, 14, 150, "#4a3420"), 140, 560, 1.0)
    b += tabletop(800, 720, 260, 120, "#6a5a42") + candle(800, 716, 1.5) + glow(800, 520, 520, "#ffc873", .3)
    b += lavretsky(520, 900, 1.65, 1, sit=True, seat="#4a2e1c", tilt=-10, arm=[(30, 56), (70, 100)], arm2=[(10, 70), (40, 100)])
    b += lemm(1060, 900, 1.75, -1, coat="#8a6a5a", trousers="#4a3a2a", tilt=5, arm=[(-30, 60), (-24, 108)], arm2=[(-10, 70), (-50, 98)])
    return b


# ------------------------------------------------------------------ 16. writing the note
def lavretsky_writes_note():
    b = room_wall("#5a4a38", "#4e3e2c", 97)
    b += bed(1230, 830, 1.5, quilt="#5a4a3a", sheet="#cfc8b8") + g(head(0, 0, "#9a9a96", "long", tilt=-8), 1130, 640, .95)
    b += tabletop(560, 690, 360, 150, "#6a5a42") + candle(450, 686, 1.5) + paper_sheet(620, 664, 130, 80, -4) + glow(520, 540, 520, "#ffc873", .35)
    b += lavretsky(300, 880, 1.6, 1, sit=True, seat="#4a2e1c", tilt=14, arm=[(40, 90), (120, 130)], arm2=[(10, 80), (50, 120)])
    b += line(640, 680, 666, 660, "#17121a", 4)
    return b


# ------------------------------------------------------------------ 17. Lemm returns with the note
def lemm_returns():
    b = room_wall("#6a5c46", "#5a4c38", 98)
    b += window(220, 120, 280, 340, ("#aab4c0", "#e6e8e2"), rain=False, seed=99, curtain=None, garden=False) + glow(360, 300, 520, "#fff0d0", .25)
    b += g(rect(-210, -110, 420, 80, "#4a3a2a", 22) + rect(-232, -150, 40, 120, "#4a3a2a", 16) + rect(192, -150, 40, 120, "#4a3a2a", 16) + rect(-190, -134, 380, 34, "#6a5a42", 12), 700, 780, 1.0)
    b += lying_man(900, 690, 1.0, coat="#44503f", arm=[(14, 66), (22, 116)], arm2=[(-8, 62), (4, 112)])
    b += tabletop(1000, 720, 220, 110, "#6a5a42") + cup(940, 716, 1.0) + cup(1050, 718, 1.0)
    b += lemm(1330, 900, 1.7, -1, tilt=4, arm=[(-40, 54), (-84, 70)])
    b += paper_sheet(1330 - 84 * 1.53 + 4, 900 - (249 - 70) * 1.53 - 14, 50, 36, -10)
    b += hat(1330, 900, 1.53, -6, -(262 * .95 + 40), -1, col="#2a2018")
    return b


# ------------------------------------------------------------------ 18. study confrontation
def study_confrontation():
    b = study(False, 100) + chair(500, 800, 1.5, "#5a3a2a")
    b += varvara(520, 850, 1.65, 1, sit=True, seat="#5a3a2a", dress="#8a8c94", arm=[(30, 70), (70, 96)], arm2=[(20, 76), (62, 100)], tilt=-8)
    b += lavretsky(1000, 910, 1.8, -1, arm=[(-20, 70), (-60, 56)], arm2=[(-8, 64), (20, 96)], tilt=3)
    b += g(circ(0, 0, 8, GOLD) + rect(-2, 0, 4, 18, GOLD), 1500, 480, 1.0)
    return b


# ------------------------------------------------------------------ 19. offer of Lavriki
def lavriki_offer():
    b = wall("#4a5a4a", "#3e4e3e", "#2e2018", 640)
    b += door(1180, 190, 230, 450) + frame(240, 150, 240, 180, "#5a5a6a") + frame(560, 190, 170, 130, "#4a5a50")
    b += g(rect(-100, -160, 200, 160, "#4a3220") + rect(-90, -150, 180, 40, "#5a4230"), 330, 800, 1.2)
    b += chair(600, 840, 1.5, "#5a3a2a", 1)
    b += varvara(640, 890, 1.75, 1, dress="#8a8c94", tilt=-6, arm=[(26, 50), (34, -30)], arm2=[(10, 64), (30, 96)])
    b += lavretsky(1020, 900, 1.8, 1, arm=[(30, 30), (74, -8)], arm2=[(-8, 62), (-4, 108)], coat="#44503f")
    b += path("M690 400 q18 -12 36 0 q-6 18 -36 0", "#f6f0e6")
    return b


# ------------------------------------------------------------------ 20. marked journal
def feuilleton_marked():
    b = study(False, 101)
    b += tabletop(800, 640, 380, 170, "#5a4030")
    b += paper_sheet(780, 626, 250, 100, -4, "#f2ecd8") + line(700, 640, 840, 636, "#c0222a", 5) + line(690, 620, 760, 616, "#8a7a5a", 3)
    b += lavretsky(380, 900, 1.9, 1, tilt=8, arm=[(10, 70), (22, 112)], arm2=[(-8, 62), (-6, 108)])
    b += varvara(1260, 900, 1.9, -1, dress="#8a8c94", tilt=-10, arm=[(70, 50), (125, 112)], arm2=[(10, 64), (24, 100)])
    return b


# ------------------------------------------------------------------ 21. departure
def varvara_departs():
    b = sky("day") + clouds(102, 5) + hill(430, "#8a9a68", 103, 18) + grass(560, ("#7a9a60", "#4a6a38"), 104, 30)
    b += house(450, 620, 1.8, wall_="#d6c8a8", roof="#6a4a3a") + rect(0, 700, W, 200, "#bba982") + path("M0 700 L1600 700", "none", "#9a8a68", 6)
    b += tree(1500, 640, 440, seed=105) + rect(250, 660, 220, 28, "#a89a78")
    b += tarantass(1020, 820, 1.25, 1) + horse(1470, 820, .8, 1, col="#4a3022")
    b += varvara(770, 900, 1.65, 1, dress="#7a2a4a", arm=[(30, 40), (70, 30)], arm2=[(10, 64), (30, 96)])
    b += hat(770, 900, 1.65, 5, -290, 1, straw=True, veil=True)
    b += justine(260, 900, 1.5, 1, arm=[(14, 60), (40, 90)]) + ada(380, 900, 1.95, 1, arm=[(10, 40), (36, -30)])
    return b


# ------------------------------------------------------------------ 22. garden, Panshin refused
def garden_panshin():
    b = garden_alley("day", 106, bench=True) + rect(0, 0, W, H, "#fff0c8", e=op(.07))
    b += horse(1440, 760, .7, -1, col="#3a2a20") + line(1290, 640, 1190, 650, "#2a1a10", 4)
    b += liza(500, 890, 1.75, 1, arm=[(14, 60), (40, 96)], arm2=[(0, 62), (26, 92)], dress="#8c8aa0")
    b += panshin(1000, 890, 1.75, -1, arm=[(18, 28), (24, -44)], arm2=[(-8, 62), (-4, 108)])
    b += hat(1000, 890, 1.75 * .98, 6, -(262 * 1.04 + 40), -1, col="#17121a")
    return b


# ------------------------------------------------------------------ 23. Marya Dmitrievna in tears
def marya_dmitrievna_tears():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, seed=107, wx=1200, rugcol="#5a2a3c")
    b += sofa(560, 760, 460, "#5a2e34") + g(piano(0, 0, 1.0), 130, 660, 1.0) + lamp(1000, 650, .8, "#e0a04a", halo=False) + g(table(0, 0, 220, 120, "#7a5a3a"), 1000, 690, 1.0)
    b += marya(560, 810, 1.7, 1, sit=True, tilt=-6, arm=[(18, 40), (30, -34)], arm2=[(0, 70), (40, 96)])
    b += path("M610 428 q22 -16 48 0 q-8 24 -48 0", "#f6f0e6")
    b += liza(1160, 900, 1.7, -1, arm=[(14, 60), (34, 96)], arm2=[(0, 62), (20, 92)])
    return b


# ------------------------------------------------------------------ 24. Marfa storms in
def marfa_confronts_liza():
    b = room_wall("#8a8070", "#7a7060", 108)
    b += bed(250, 800, 1.2, quilt="#8a8aa0") + window(560, 160, 200, 260, ("#aebcc8", "#dce0dc"), rain=False, seed=109, curtain="#8a8aa0") + icon(880, 360, .9)
    b += door(1300, 200, 190, 440, open_=False)
    b += liza(640, 890, 1.65, 1, arm=[(20, 60), (60, 70)], arm2=[(0, 62), (20, 92)])
    b += rect(726, 566, 20, 30, "#cfe4f0", e=op(.9)) + rect(726, 580, 20, 16, "#8ab8d8", e=op(.7))
    b += marfa(1060, 890, 2.1, -1, tilt=-8, arm=[(50, 30), (96, 6)], arm2=[(20, 60), (50, 30)])
    return b


# ------------------------------------------------------------------ 25. cap snatched off
def marfa_cap_off():
    b = room_wall("#8a8070", "#7a7060", 110)
    b += window(1160, 150, 220, 280, ("#9aa4ac", "#c8ccc8"), rain=False, seed=111, curtain=None, garden=False) + icon(560, 340, 1.1)
    b += rect(60, 520, 300, 18, "#5a3a24") + rect(80, 538, 16, 160, "#5a3a24") + rect(320, 538, 16, 160, "#5a3a24")
    b += marfa(480, 900, 2.3, 1, tilt=6, arm=[(40, 20), (52, -72)], arm2=[(24, 50), (64, 24)])
    b += g(ell(0, 0, 40, 18, "#f4f0e8") + path("M-40 0 Q0 -50 40 0 Z", "#ece8dc"), 480 + 52 * 1.98, 900 - (262 + 72) * 1.98 - 14, 1.0)
    b += liza(1080, 900, 1.9, -1, arm=[(0, 62), (14, 100)], arm2=[(-6, 60), (10, 98)], tilt=2)
    return b


# ------------------------------------------------------------------ 26. Liza weeps
def liza_weeps():
    b = room_wall("#7a7a80", "#6a6a72", 112)
    b += window(900, 130, 260, 320, ("#8a909a", "#c4c8cc"), rain=False, seed=113, curtain="#7a7a90", garden=False) + glow(1030, 300, 560, "#e8eef6", .2)
    b += bed(1380, 830, 1.3, quilt="#8a8aa0", sheet="#d8d4cc") + frame(300, 150, 160, 130, "#5a6a60")
    b += liza(560, 900, 2.1, 1, sit=True, seat="#4a2e1c", tilt=14, arm=[(30, 40), (46, -34)], arm2=[(18, 50), (36, -20)])
    b += path("M560 460 q22 14 8 40", "none", "#bcd8ec", 4, op(.7))
    return b


PICS = {n: globals()[n] for n in (
    "liza_childhood_house", "agafya_young", "agafya_cattleyard", "agafya_devout", "agafya_and_liza", "liza_grown", "vasilyevskoye_anton", "drawing_room_varvara",
    "varvara_confession", "lavretsky_at_door", "ada_shown", "varvara_bedchamber", "night_streets", "lemm_window", "lemm_room", "lavretsky_writes_note", "lemm_returns",
    "study_confrontation", "lavriki_offer", "feuilleton_marked", "varvara_departs", "garden_panshin", "marya_dmitrievna_tears", "marfa_confronts_liza", "marfa_cap_off", "liza_weeps")}
PICS = {"07_" + k: v for k, v in PICS.items()}
