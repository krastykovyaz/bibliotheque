"""Block 6 (chapters XXXII-XXXVI): the farewell, the journey to Wiesbaden, the Polozovs."""
from make_art_base import *


# ---------------------------------------------------------------- helpers
def b6_clip(inner, x, y, w, h, cid):
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'


def b6_fez(x, y, s=1.0, flip=1, sit=False, tall=.95):
    """A crimson fez on Polozov's head (same x, y, s, flip as the man)."""
    hy = (-100 if sit else -140 * tall) - 122 * tall - 40
    return g(path(f"M-14 {hy-24:.0f} L26 {hy-24:.0f} L22 {hy-52:.0f} L-8 {hy-52:.0f} Z", "#b02a3a") + path(f"M8 {hy-52:.0f} q-6 14 -22 20", "none", "#e0b040", 4), x + 0, y, s, flip)


def b6_polozov(x, y, s=1.0, flip=1, fez=True, sit=False, robe=True, **k):
    kw = dict(coat="#9a3a48" if robe else "#7a3a3c")
    kw.update(k)
    out = polozov(x, y, s, flip, sit=sit, **kw)
    if fez:
        out += b6_fez(x, y, s, flip, sit)
    return out


def b6_maria_white(x, y, s=1.0, flip=1, **k):
    return maria(x, y, s, flip, **{**dict(dress="#f4f0e8", collar="#2a2a30"), **k})


def b6_ruler(x, y, ln=170, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, -5, ln, 10, "#d8a850", 2) + "".join(line(i * 34, -5, i * 34, 5, "#6a4a1a", 2) for i in range(1, 5)) + "</g>"


def b6_counter(x, y, w=460):
    b = rect(x, y - 190, w, 190, "#6a4a2c", 6) + rect(x + 10, y - 260, w - 20, 70, "#e8f0f0", 6, op(.55)) + rect(x, y - 270, w, 14, "#4a2e1c", 4)
    for i in range(5):
        cx = x + 50 + i * (w - 100) / 4
        b += ell(cx, y - 215, 30, 14, ["#e8b878", "#c87a60", "#f0d890", "#a86a4a", "#f0c0c8"][i]) + circ(cx, y - 232, 7, "#b8283a")
    return b


def b6_shelf(x, y, w=300):
    b = rect(x, y, w, 12, "#4a2e1c") + rect(x, y + 120, w, 12, "#4a2e1c") + rect(x, y - 130, w, 12, "#4a2e1c")
    for j, yy in enumerate((y, y + 120, y - 130)):
        for i in range(5):
            b += rect(x + 12 + i * 56, yy - 54, 44, 54, ["#e8d8b0", "#b87a4a", "#d8a0a8", "#c8b878", "#8a6a4a"][(i + j) % 5], 6) + rect(x + 22 + i * 56, yy - 64, 24, 10, "#f4efe2", 3)
    return b


def b6_bench(x, y, s=1.0):
    return g(rect(-110, -60, 220, 14, "#5a3a22", 4) + rect(-110, -112, 220, 12, "#5a3a22", 4) + rect(-110, -88, 220, 10, "#5a3a22", 4) + rect(-96, -112, 12, 112, "#3a2416") + rect(84, -112, 12, 112, "#3a2416"), x, y, s)


def b6_parasol(x, y, s=1.0, flip=1, rot=0, col="#7a9a8a"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip:.2f} {s})">' + line(0, 0, 0, -150, "#4a3a2a", 6) + path("M-120 -150 C-100 -230 100 -230 120 -150 Q60 -170 0 -150 Q-60 -170 -120 -150 Z", col) + circ(0, -226, 6, "#4a3a2a") + "</g>"


def b6_chandelier(x, y):
    b = line(x, 0, x, y, "#8a6a30", 4) + ell(x, y, 80, 12, GOLD) + path(f"M{x-80} {y} Q{x} {y+90} {x+80} {y}", "none", GOLD, 5)
    for dx in (-70, -35, 0, 35, 70):
        b += rect(x + dx - 4, y - 26, 8, 26, "#f4efe2") + path(f"M{x+dx} {y-44} q7 12 0 18 q-7 -6 0 -18 Z", "#ffd04a")
    return b + glow(x, y, 240, "#ffc873", .3)


def b6_salon(night=False, seed=12):
    b = wall("#8a2e3c", "#7a2634", "#4a3028", 640) + rect(0, 0, W, 90, "#e8d8b0", e=op(.18))
    b += window(190, 130, 280, 380, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#d8b060", garden=not night)
    b += frame(560, 150, 220, 170, "#5a4a60") + rug(800, 800, 760, "#3a2a5a") + b6_chandelier(800, 90)
    if night:
        b += glow(800, 400, 700, "#ffc873", .25)
    return b


def b6_armchair(x, y, s=1.0, flip=1, col="#7a1e34"):
    return g(rect(-90, -150, 180, 100, col, 24) + rect(-110, -130, 40, 130, col, 16) + rect(70, -130, 40, 130, col, 16) + rect(-80, -230, 160, 120, col, 30) + rect(-70, -60, 140, 50, "#9a2e46", 14)
             + rect(-100, 0, 14, 20, "#3a2416") + rect(86, 0, 14, 20, "#3a2416"), x, y, s, flip)


def b6_street(seed=3):
    b = sky("day") + hill(430, "#8a9a7a", seed, 18)
    for x, w, h, c, rf in ((0, 520, 560, "#e0c898", "#9a4a3a"), (1060, 560, 620, "#c8d4b8", "#8a5a4a")):
        b += rect(x, 640 - h, w, h, c) + path(f"M{x-30} {640-h} L{x+w/2} {640-h-110} L{x+w+30} {640-h} Z", rf)
        for i in range(3):
            for j in range(3):
                b += rect(x + 50 + i * 150, 640 - h + 60 + j * 150, 70, 90, "#5a6070") + line(x + 85 + i * 150, 640 - h + 60 + j * 150, x + 85 + i * 150, 640 - h + 150 + j * 150, c, 4)
    b += rect(0, 640, W, 260, "#a89c88") + "".join(rect(x, 650 + (x * 5) % 200, 60, 12, "#8a7e6a", 4) for x in range(-20, W, 120)) + "".join(rect(x + 60, 700 + (x * 3) % 160, 60, 12, "#b8ac98", 4) for x in range(-20, W, 120))
    return b


def b6_hotel_facade(grand=True):
    b = sky("day") + hill(440, "#7a8a6a", 5, 16) + tree(120, 640, 500, seed=3) + tree(1500, 650, 520, seed=4)
    b += rect(260, 140, 1080, 500, "#efe4cc") + rect(220, 120, 1160, 34, "#c8b890") + rect(380, 60, 840, 70, "#e0d2b0") + path("M700 62 L800 -4 L900 62 Z", "#c8b890")
    for i in range(7):
        for r in range(2):
            b += rect(310 + i * 150, 190 + r * 190, 70, 120, "#4a5878") + rect(300 + i * 150, 180 + r * 190, 90, 12, "#c8b890")
    b += "".join(rect(x, 140, 24, 500, "#f8f2e0") for x in (600, 700, 880, 980)) + rect(560, 130, 460, 26, "#d8c8a0")
    b += rect(700, 420, 200, 220, "#3a2a20") + rect(710, 430, 85, 210, "#d8a850", 0, op(.5)) + rect(805, 430, 85, 210, "#d8a850", 0, op(.5))
    b += rect(0, 640, W, 260, "#c8bca4") + path("M640 640 L960 640 L1100 900 L500 900 Z", "#a82a34") + rect(560, 640, 480, 14, "#e8dcc0")
    return b


def b6_coach(x, y, s=1.0, flip=1):
    b = line(150, -90, 330, -96, "#17121a", 10) + line(150, -70, 330, -72, "#17121a", 6)
    b += path("M-210 -92 C-222 -230 -160 -300 -70 -310 L100 -310 C190 -302 230 -230 222 -92 Z", "#2a3a5a") + rect(-230, -104, 470, 22, "#1c2438", 8)
    b += path("M-150 -150 C-156 -230 -120 -280 -70 -282 L-14 -282 L-14 -150 Z", "#a8c0d0") + path("M14 -150 L14 -282 L70 -282 C120 -280 160 -230 156 -150 Z", "#a8c0d0")
    b += path("M-190 -310 C-120 -350 150 -350 200 -310 Z", "#4a3a2a") + rect(-80, -372, 160, 36, "#7a4a2a", 8) + rect(-80, -344, 160, 8, "#3a2416")
    b += rect(-60, -130, 120, 8, GOLD, 3) + rect(220, -170, 80, 14, "#3a2a1c", 5) + rect(236, -190, 60, 24, "#6a4a2a", 6)
    b += carriage_wheel(-120, -80, 80, "#c8a040") + carriage_wheel(130, -56, 56, "#c8a040")
    return g(b, x, y, s, flip)


def b6_trunk(x, y, s=1.0, col="#7a4a2a"):
    return g(rect(-60, -70, 120, 70, col, 8) + rect(-60, -40, 120, 8, "#3a2416") + rect(-8, -50, 16, 18, GOLD, 3), x, y, s)


def b6_letter(x, y, rot=-4, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-80, -52, 160, 104, "#f4efe0", 4) + "".join(line(-64, -34 + i * 14, 62 - (i % 3) * 18, -34 + i * 14, "#4a3a5a", 3) for i in range(6)) + "</g>"


def b6_waiter_tray(x, y, s=1.0, flip=1, tilt=0):
    return waiter(x, y, s, flip, arm=[(40, 40), (70, 20)], tilt=tilt) + g(ell(0, 0, 80, 10, "#c8c8d0") + rect(-50, -50, 24, 50, "#e8e8f0") + rect(10, -34, 50, 34, "#f4efe0"), x + 70 * s * flip, y - 160 * s, 1)


# ---------------------------------------------------------------- scenes
def sc_shop():
    b = wallroom("#d8c8a0", "#c8b890", lit=False, win=True, seed=2, rugcol="#8a5a3a", curtain="#c85a5a", wx=1120)
    b += b6_counter(40, 700, 440) + b6_shelf(560, 300, 300)
    b += lenore(1030, 880, 1.6, arm=[(50, 10), (120, 0)]) + b6_ruler(1030 + 120 * 1.6 * .95, 880 - 1.6 * 262 + 6, 110)
    b += gemma(780, 890, 1.7, -1, arm=[(30, 40), (60, 20)]) + sanin(380, 890, 1.7, 1, arm=[(30, 50), (60, 20)])
    return b


def sc_tell():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, seed=3, rugcol="#5a2a3c", wx=1140)
    b += sofa(600, 830, 520, "#5a2e34")
    b += lenore(520, 870, 1.55, 1, sit=True, arm=[(30, 40), (60, 70)]) + gemma(770, 870, 1.55, 1, sit=True, arm=[(20, 40), (50, 60)])
    b += sanin(1130, 890, 1.8, -1, arm=[(40, -10), (60, -80)], arm2=[(-10, -10), (-30, -90)])
    return b


def sc_gemma_room():
    b = wall("#d4c4b0", "#c4b4a0", "#5a3a2a", 640) + window(1100, 120, 260, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=4, curtain="#e8d8e0", garden=True)
    b += bed(330, 700, 1.3, "#c87a8a", "#f4efe2") + embroidery_frame(640, 330) + frame(520, 150, 150, 120, "#8a9a7a") + rug(900, 840, 560, "#a8586a")
    b += rect(1180, 540, 160, 14, "#6a4a2a") + rect(1200, 554, 14, 90, "#6a4a2a") + rect(1308, 554, 14, 90, "#6a4a2a") + rect(1236, 490, 30, 50, "#c8d0e8", 6) + circ(1250, 480, 26, "#d86a7a") + glow(800, 420, 560, "#ffd8a0", .22)
    b += sanin(840, 890, 1.85, 1, arm=[(34, 50), (70, 20)]) + gemma(940, 890, 1.75, -1, arm=[(30, 40), (50, -10)])
    return b


def sc_street_run():
    b = b6_street()
    b += rect(1140, 330, 330, 310, "#c89868") + rect(1140, 330, 330, 40, "#8a4a3a") + rect(1180, 300, 250, 34, "#f0e6d0", 4) + rect(1190, 420, 120, 220, "#6a4a30") + rect(1330, 400, 100, 120, "#e8c070")
    b += ell(1260, 520, 40, 10, "#f4d890")
    b += sanin(480, 880, 1.7, -1, arm=[(-30, 20), (-70, 70)], arm2=[(30, 20), (-20, 80)])
    b += pantaleone(1160, 890, 1.9, -1, arm=[(-30, -20), (-40, -110)], arm2=[(-5, 50), (10, 100)], tilt=-6)
    b += line(820, 800, 700, 800, "#fff", 3, op(.4)) + line(790, 830, 650, 830, "#fff", 3, op(.3))
    return b


def sc_load_carriage():
    b = b6_hotel_facade()
    b += b6_coach(620, 850, 1.3, 1) + horse(1100, 820, .85, 1, "#4a3020") + horse(1160, 870, .9, 1, "#8a5a34") + horse(1400, 820, .85, 1, "#3a2a20") + horse(1450, 872, .9, 1, "#6a3c24")
    b += b6_trunk(350, 880, 1.2) + b6_trunk(450, 890, 1.0, "#5a3a22")
    b += waiter(560, 900, 1.6, 1, arm=[(30, 20), (60, 0)], arm2=[(30, 40), (60, 20)]) + b6_trunk(615, 800, .7, "#8a5a34")
    b += b6_polozov(300, 900, 1.6, 1, fez=False, robe=False, arm=[(40, 20), (80, 10)]) + rect(255, 480, 90, 14, "#2a2a30", 4)
    b += sanin(110, 900, 1.6, 1, arm=[(30, 50), (50, 90)])
    return b


def sc_carriage_inside():
    land = sky("day") + hill(300, "#8aaa6a", 8, 20) + ryefield(330, 6) + tree(240, 380, 200, seed=5) + tree(700, 360, 150, seed=6) + "".join(line(100 + k * 140, 340 + (k * 37) % 120, 40 + k * 140, 340 + (k * 37) % 120, "#fff", 4, op(.35)) for k in range(10))
    b = rect(0, 0, W, H, "#5a3a28") + "".join(path(f"M{x} 0 L{x+100} 450 L{x} 900 L{x-100} 450 Z", "none", "#4a2e1e", 4) for x in range(0, W + 100, 200))
    b += rect(490, 100, 620, 380, "#2a1a14", 6) + b6_clip(g(land, 0, 0, 1.0), 510, 120, 580, 340, "b6w1") + line(800, 120, 800, 460, "#2a1a14", 12)
    b += rect(0, 700, W, 200, "#7a4a30") + rect(120, 620, 1360, 100, "#8a5a3a", 30)
    b += sanin(480, 790, 1.7, 1, sit=True, arm=[(30, 60), (60, 70)]) + b6_polozov(1050, 810, 1.45, 1, fez=False, robe=False, sit=True, arm=[(30, 40), (50, 10)], arm2=[(30, 40), (60, 20)])
    b += ell(1118, 640, 30, 22, "#f0a030") + ell(1130, 700, 24, 12, "#e08020", op(.9))
    b += rect(1300, 560, 120, 90, "#8a6a3a", 8) + rect(250, 600, 90, 70, "#e8d8b0", 10) + rect(1250, 640, 200, 60, "#b8506a", 30)
    return b


def sc_wiesbaden():
    b = b6_hotel_facade()
    b += b6_coach(440, 900, 1.3, -1) + horse(130, 870, .9, -1, "#4a3020")
    b += rect(780, 540, 430, 20, "#a82a34") + path("M780 560 L1210 560 L1250 900 L720 900 Z", "#c43a40", e=op(.9))
    b += waiter(300, 740, 1.3, 1, arm=[(40, -10), (70, 10)])
    b += b6_polozov(900, 760, 1.45, 1, fez=False, robe=False, arm=[(40, 20), (80, 10)]) + dress_coat_hat(900, 760, 1.45, 1, "#1e1e24")
    b += servant(1150, 860, 1.7, -1, tilt=10, arm=[(40, 40), (60, 90)]) + waiter(660, 770, 1.45, 1, arm=[(20, 40), (50, 80)])
    b += man(1380, 700, 1.5, -1, coat="#c8a030", trousers="#3a2a1c", hair="#4a3a2a", moust="#4a3a2a", arm=[(40, 10), (80, 0)])
    return b


def sc_salon():
    b = b6_salon(False) + glow(1180, 450, 380, "#ffffff", .25)
    b += rect(1200, 180, 230, 460, "#2a1a14", 4) + rect(1214, 194, 202, 446, "#d8c8a0", 4) + rect(1360, 380, 14, 14, GOLD)
    b += b6_armchair(560, 860, 2.0, 1, "#6a1830") + b6_polozov(570, 840, 1.55, 1, fez=True, sit=True, robe=True, arm=[(20, 70), (30, 100)], arm2=[(20, 70), (30, 100)])
    b += sanin(200, 900, 1.7, 1, arm=[(30, 50), (50, 80)])
    b += b6_maria_white(1250, 890, 1.75, -1, arm=[(30, 20), (50, -40)], arm2=[(-10, 40), (0, 80)])
    return b


def sc_dinner():
    b = b6_salon(False, 14) + glow(800, 600, 600, "#ffc873", .15)
    b += g(table(0, 0, 700, 200, "#f2ede0"), 800, 620, 1.0)
    b += chair(380, 880, 1.7, "#6a1830") + sanin(560, 870, 1.55, 1, sit=True, arm=[(30, 60), (60, 70)])
    b += b6_armchair(1190, 880, 1.7, -1, "#6a1830") + b6_polozov(1060, 880, 1.45, -1, fez=True, sit=True, arm=[(30, 30), (30, 70)], arm2=[(30, 30), (60, 70)], tilt=8)
    b += plate(1000, 640, "#b8602c") + plate(640, 640, "#c89048") + cup(780, 636, 1.2) + rect(830, 540, 20, 90, "#2a4a2a", 4) + rect(836, 520, 8, 24, "#2a4a2a")
    b += waiter(800, 780, 1.6, -1, arm=[(-30, 30), (-60, 60)])
    return b


def sc_ask():
    b = b6_salon(False, 16)
    b += g(table(0, 0, 760, 200, "#f2ede0"), 800, 640, 1.0) + plate(700, 660, "#c89048", .9) + cup(920, 654, 1.2)
    b += b6_armchair(330, 880, 1.7, 1, "#6a1830") + sanin(380, 870, 1.55, 1, sit=True, arm=[(30, 60), (60, 70)])
    b += b6_armchair(1300, 880, 1.7, -1, "#6a1830") + b6_maria_white(1240, 872, 1.55, -1, sit=True, arm=[(10, 70), (30, 20)], arm2=[(10, 60), (20, 10)])
    b += b6_polozov(190, 800, 1.1, -1, fez=True, robe=True, arm=[(-10, 60), (-6, 110)]) + rect(70, 360, 150, 300, "#2a1a14", 4)
    return b


def sc_tea():
    b = b6_salon(True, 17) + rect(0, 0, W, H, "#1a0a20", e=op(.18))
    b += g(table(0, 0, 640, 200, "#efe6d0"), 800, 650, 1.0) + samovar(800, 662, 1.5) + cup(630, 656, 1.2) + cup(980, 656, 1.2) + ell(900, 646, 30, 8, "#f8f2e2")
    b += lamp(1180, 660, .9, "#d87a4a", halo=True)
    b += b6_armchair(280, 880, 1.7, 1, "#6a1830") + sanin(330, 870, 1.55, 1, sit=True, arm=[(30, 60), (70, 40)])
    b += b6_armchair(1330, 880, 1.7, -1, "#6a1830") + b6_maria_white(1270, 872, 1.55, -1, sit=True, arm=[(0, 70), (-30, 30)], arm2=[(10, 60), (-20, 20)])
    b += servant(1480, 880, 1.5, -1, arm=[(20, 50), (30, 100)])
    return b


def sc_leave():
    b = b6_salon(True, 18) + rect(0, 0, W, H, "#1a0a20", e=op(.2)) + lamp(540, 660, .9, "#d87a4a") + g(table(0, 0, 220, 100, "#efe6d0"), 540, 640, 1.0)
    b += rect(150, 190, 220, 450, "#2a1a14", 4) + rect(164, 204, 192, 436, "#d8c8a0", 4)
    b += b6_armchair(1180, 880, 2.1, -1, "#6a1830") + maria(1130, 880, 1.6, -1, dress="#f4f0e8", sit=True, arm=[(-4, 20), (-4, -60)], arm2=[(20, 40), (36, -80)], seat=None)
    b += sanin(330, 890, 1.75, 1, arm=[(30, 40), (60, 0)], tilt=0)
    return b


def sc_letter():
    b = wall("#6a5a44", "#5a4a34", "#3a2a1c", 640) + window(1130, 120, 260, 340, ("#0e1230", "#2a2c58"), rain=False, seed=19, curtain="#3a4a5a", garden=False)
    b += moon(1260, 240, 40) + g(bed(0, 0, 1.0), 260, 720, 1.1) + rug(700, 840, 560, "#4a3028")
    b += g(table(0, 0, 560, 190, "#7a5a3a"), 800, 610, 1.0) + b6_letter(760, 610, -3, 1.0) + lamp(1000, 600, 1.0, "#d89a40") + glow(780, 500, 600, "#ffc873", .3)
    b += rect(940, 590, 6, 0, "#000") + circ(870, 600, 6, "#1a1a26") + b6_letter(660, 608, 6, .5)
    b += chair(480, 880, 1.7, "#4a2e1c") + sanin(560, 880, 1.65, 1, sit=True, arm=[(40, 70), (100, 80)], tilt=10)
    return b


def sc_garden_bench():
    b = garden_alley("day", 9, bench=False)
    b += rect(60, 440, 360, 24, "#d8c8a0", 4) + "".join(rect(80 + i * 62, 464, 12, 90, "#d8c8a0") for i in range(6)) + path("M40 440 L240 360 L440 440 Z", "#8a4a3a")
    b += "".join(man(110 + i * 62, 556, .45, 1, coat="#4a3a5a", hair="#4a3a2a", sit=False, arm=[(20, 50), (40, 30)]) for i in range(5))
    b += "".join(circ(200 + i * 30, 300 - i * 12, 5, "#2a2a30", op(.6)) + line(205 + i * 30, 300 - i * 12, 205 + i * 30, 270 - i * 12, "#2a2a30", 2, op(.6)) for i in range(4))
    b += b6_bench(850, 770, 2.0) + sanin(840, 770, 1.7, 1, sit=True, arm=[(20, 80), (50, 90)], tilt=10) 
    b += b6_maria_white(1190, 890, 1.75, -1, dress="#9ab8a0", arm=[(-40, 20), (-90, -50)], arm2=[(10, 60), (14, 100)], seat=None) + b6_parasol(1050, 520, 1.0, -1, 30, "#ffffff")
    return b


def sc_walk():
    b = garden_alley("day", 10) + dress_coat_hat(250, 650, .6, 1)
    b += man(250, 650, .6, 1, coat="#3a2a2a", hair="#2a1a1a", moust="#2a1a1a", arm=[(30, -20), (50, -60)]) + dress_coat_hat(250, 650, .6, 1)
    b += sanin(720, 890, 1.75, 1, arm=[(40, 60), (90, 50)]) + maria(880, 890, 1.75, 1, dress="#9ab8a0", arm=[(-10, 60), (-70, 50)], arm2=[(30, -20), (50, -90)])
    b += b6_parasol(985, 680, 1.4, 1, 0, "#f4f0e8")
    return b


def sc_breakfast():
    b = b6_salon(False, 20) + g(table(0, 0, 700, 200, "#f2ede0"), 1050, 640, 1.0) + cup(1000, 654, 1.2) + cup(1200, 654, 1.2) + rect(1300, 540, 70, 100, "#d8d0c0", 8) + rect(1110, 618, 60, 16, "#d8a850", 8)
    b += b6_armchair(1380, 890, 1.7, -1, "#6a1830") + b6_polozov(1300, 886, 1.5, -1, fez=True, sit=True, arm=[(30, 40), (40, 60)], arm2=[(30, 50), (50, 70)], tilt=10)
    b += b6_maria_white(560, 890, 1.75, 1, dress="#9ab8a0", arm=[(30, 40), (60, 20)]) + sanin(260, 890, 1.75, 1, arm=[(10, 60), (20, 110)])
    b += waiter(840, 850, 1.5, -1, arm=[(-40, 50), (-70, 40)])
    return b


def sc_theatre_bill():
    b = b6_salon(False, 21) + g(table(0, 0, 780, 200, "#f2ede0"), 800, 650, 1.0) + cup(620, 664, 1.2) + cup(980, 664, 1.2)
    b += b6_armchair(280, 890, 1.7, 1, "#6a1830") + sanin(320, 880, 1.55, 1, sit=True, arm=[(20, 70), (60, 80)])
    b += b6_armchair(1300, 890, 1.7, -1, "#6a1830") + b6_polozov(1210, 886, 1.4, -1, fez=True, sit=True, arm=[(30, 50), (-20, -20)], arm2=[(30, 50), (50, 80)], tilt=6)
    b += b6_maria_white(780, 890, 1.6, 1, dress="#9ab8a0", sit=True, seat="#5a3a22", arm=[(40, 20), (80, -30)], arm2=[(10, 60), (20, 20)]) + rect(900, 360, 70, 94, "#f4efe0", 3, 'transform="rotate(8 935 407)"') + b6_waiter_tray(1480, 880, 1.6, -1, 14)
    return b


SCENES = [
    ("XXXII", 1, "b6_01_shop_measuring", sc_shop),
    ("XXXII", 4, "b6_02_telling", sc_tell),
    ("XXXII", 22, "b6_03_gemma_room", sc_gemma_room),
    ("XXXII", 27, "b6_04_running_street", sc_street_run),
    ("XXXII", 28, "b6_05_loading_carriage", sc_load_carriage),
    ("XXXIII", 1, "b6_06_carriage_oranges", sc_carriage_inside),
    ("XXXIII", 33, "b6_07_wiesbaden_hotel", sc_wiesbaden),
    ("XXXIII", 39, "b6_08_salon_idol", sc_salon),
    ("XXXIV", 13, "b6_09_dinner", sc_dinner),
    ("XXXIV", 16, "b6_10_are_you_marrying", sc_ask),
    ("XXXV", 51, "b6_11_tea_sugar", sc_tea),
    ("XXXV", 72, "b6_12_leaving_the_room", sc_leave),
    ("XXXVI", 1, "b6_13_night_letter", sc_letter),
    ("XXXVI", 2, "b6_14_garden_bench", sc_garden_bench),
    ("XXXVI", 7, "b6_15_walk_in_park", sc_walk),
    ("XXXVI", 25, "b6_16_breakfast", sc_breakfast),
    ("XXXVI", 32, "b6_17_theatre_bill", sc_theatre_bill),
]

ALT = {
    "b6_01_shop_measuring": "In the pastry shop Frau Lenore measures the gap between the windows with a folding rule while Gemma greets Sanin as he enters.",
    "b6_02_telling": "Sanin stands waving his arms before Frau Lenore and Gemma, seated on a sofa, telling them about Polozov and the sale of his estate.",
    "b6_03_gemma_room": "In Gemma's bedroom Sanin and Gemma embrace in a last moment alone before he leaves.",
    "b6_04_running_street": "Sanin runs down the street while old Pantaleone bursts out of the pastry shop door shouting and shaking his raised fist.",
    "b6_05_loading_carriage": "Outside the Frankfurt hotel waiters load trunks into a coach with four horses as Polozov, in hat and coat, prepares to climb in.",
    "b6_06_carriage_oranges": "Inside the coach Sanin sits beside Polozov, who peels an orange amid cushions, while the fields flash by the window.",
    "b6_07_wiesbaden_hotel": "At the palatial Wiesbaden hotel servants hurry out as Polozov steps from the coach like a triumphant conqueror onto the red carpet.",
    "b6_08_salon_idol": "Polozov sits motionless as an idol in a velvet armchair, wearing a fez, while Sanin watches and a young woman appears in the doorway.",
    "b6_09_dinner": "Polozov eats slowly at the laid table, sniffing every morsel, while bored Sanin sits opposite and a waiter pours wine.",
    "b6_10_are_you_marrying": "Maria Nikolaevna leans eagerly on the table to question Sanin, while her heavy husband shuffles out through a door.",
    "b6_11_tea_sugar": "In the evening Maria Nikolaevna pours tea from a samovar and puts sugar in Sanin's cup with her bare fingers.",
    "b6_12_leaving_the_room": "Sanin turns at the door to look back at Maria Nikolaevna, who lounges in an armchair with both arms behind her head.",
    "b6_13_night_letter": "Late at night by lamplight Sanin sits at a table writing a long letter to Gemma.",
    "b6_14_garden_bench": "In the Kurhaus garden Sanin sits lost in thought on a bench while Maria Nikolaevna taps his shoulder with her parasol handle.",
    "b6_15_walk_in_park": "Sanin and Maria Nikolaevna stroll side by side along a park alley under her parasol while a gentleman bows from afar.",
    "b6_16_breakfast": "Maria Nikolaevna and Sanin return to the hotel to find fez-wearing Polozov waiting sourly at the breakfast table.",
    "b6_17_theatre_bill": "Maria Nikolaevna, holding the playbill, orders a theatre box while a waiter bows and Polozov sips his coffee.",
}
FX = {"b6_11_tea_sugar": "flicker", "b6_12_leaving_the_room": "flicker", "b6_13_night_letter": "flicker"}
