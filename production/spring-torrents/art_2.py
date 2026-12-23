#!/usr/bin/env python3
"""Spring Torrents, block 2: chapters IX-XVI (Sanin at the Rosellis' confectionery, the trip to Soden, the insult)."""
from make_art_base import *

YEL = "#e0b83a"      # Gemma's yellow blouse (chapter X)
STRAW = "#e4cf8e"


# ---------------------------------------------------------------- helpers
def b2_hat(x, y, s=1.0, flip=1, dy=0, col="#1e1e24"):
    return dress_coat_hat(x, y + dy * s, s, flip, col)


def b2_strawhat(x, y, s=1.0, flip=1, dy=0):
    """Gemma's big straw hat with brown ribbons, for a standing woman placed at x,y,s (head centre about -302)."""
    b = ell(8, -318, 70, 14, STRAW) + path("M-36 -318 Q8 -382 52 -318 Z", STRAW) + rect(-34, -330, 84, 9, "#6a4a2a")
    return g(b, x, y + dy * s, s, flip)


def b2_cane(x, y, s=1.0, flip=1):
    return g(line(0, -10, 0, -200, "#4a3020", 8) + circ(0, -204, 9, GOLD), x, y, s, flip)


def b2_fur_cap(x, y, s=1.0, flip=1):
    return g(ell(6, -322, 38, 20, "#5a4636") + ell(6, -334, 28, 14, "#6a5646"), x, y, s, flip)


def b2_bust(fn, x, y, s=1.0, flip=1, **k):
    """A person seated in a carriage / behind a table (no chair, legs hidden by what is drawn after)."""
    return fn(x, y, s, flip, sit=True, **k)


def b2_sunstripes(x0=0, x1=W, y0=0, y1=H, n=7, o=.28):
    return "".join(path(f"M{x0 + 170 * i} {y0} L{x0 + 170 * i + 36} {y0} L{x0 + 170 * i + 36 - 300} {y1} L{x0 + 170 * i - 300} {y1} Z", "#fff0b8", e=op(o)) for i in range(n))


def b2_armchair(x, y, s=1.0, col="#5a2e34", flip=1):
    b = rect(-70, -120, 140, 40, "#6e3a40", 14) + rect(-80, -230, 40, 140, col, 14) + rect(-78, -150, 36, 80, col, 10) + rect(-70, -130, 150, 50, col, 16) + rect(52, -170, 34, 100, col, 14)
    b += rect(-64, -80, 12, 80, "#2a1a14") + rect(50, -80, 12, 80, "#2a1a14")
    return g(b, x, y, s, flip)


def b2_backroom(sun=True, seed=31):
    """The back room of the confectionery: cool, shuttered, a little acacia garden at the window."""
    b = wall("#b4a27a", "#a49268", "#5a3a28", 650)
    wx, wy, ww, wh = 1010, 110, 330, 380
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#3a2418", 4) + vgrad(wx, wy, ww, wh, "#a8c8a0", "#e8e4b8")
    r = R(seed)
    for _ in range(40):
        b += circ(wx + r.uniform(10, ww - 10), wy + r.uniform(20, wh - 20), r.uniform(8, 20), r.choice(["#e8c43a", "#d8b028", "#6a9a48", "#5a8a40"]), op(".85"))
    for i in range(9):
        b += rect(wx, wy + i * 42, ww, 24, "#7a5a3a", e=op(".92" if i < 7 else ".0"))
    b += rect(wx - 30, wy + wh + 10, ww + 60, 18, "#4a2e1c")
    b += frame(150, 160, 210, 150, "#5a6a58") + frame(460, 190, 130, 110, "#6a5a48")
    b += rug(560, 840, 760, "#7a3a40")
    if sun:
        b += b2_sunstripes(700, 1500, 60, 780, 6, .16)
    return b


def b2_roundtable(x, y, w=380, cloth="#f2ece0", cups=True):
    t = table(x, y, w, 190, cloth)
    if cups:
        t += cup(x - w * .22, y + 6, .9) + cup(x + w * .15, y + 4, .9) + plate(x - w * .02, y + 12, "#c89048", .8)
    return t


def b2_shop(sun=True):
    """The confectionery: shelves of jars, counter, shuttered window, door to the back room."""
    b = wall("#c4b088", "#b49c70", "#5a3a28", 660)
    for sy in (210, 330, 450):
        b += rect(90, sy, 600, 12, "#5a3a24")
        for i in range(10):
            b += rect(110 + i * 58, sy - 74, 44, 74, ["#e8d8a0", "#d89a8a", "#c8d8a8", "#e0b878", "#b8c0d8"][(i + sy // 120) % 5], 6) + rect(116 + i * 58, sy - 88, 32, 16, "#6a4a2a", 3)
    wx, wy, ww, wh = 1130, 120, 300, 360
    b += rect(wx - 14, wy - 14, ww + 28, wh + 28, "#3a2418", 4) + vgrad(wx, wy, ww, wh, "#b8d4e8", "#f0ecd0")
    for i in range(8):
        b += rect(wx, wy + i * 46, ww, 28, "#7a5a3a", e=op(".92"))
    b += rug(760, 860, 800, "#7a3a40")
    if sun:
        b += b2_sunstripes(600, 1500, 80, 800, 7, .16)
    return b


def b2_counter(x=520, w=720):
    """Wooden counter with glass jars, scales (drawn AFTER the people behind it)."""
    b = rect(x - w / 2, 640, w, 190, "#6a4428") + rect(x - w / 2 - 14, 622, w + 28, 26, "#8a5c38") + rect(x - w / 2 + 20, 668, w - 40, 140, "#7a5030", 4)
    b += "".join(rect(x - w / 2 + 40 + i * 110, 660 + 16, 74, 120, "#8a5c38", 6) for i in range(w // 110 - 1))
    b += g(rect(-46, -78, 92, 78, "#e8d8a0", 8) + rect(-34, -98, 68, 22, "#6a4a2a", 5), x - w / 2 + 90, 622, 1.0)
    b += g(path("M-60 -60 L60 -60", "none", "#8a6a30", 6) + line(0, -60, 0, 0, "#8a6a30", 6) + path("M-70 -58 Q-60 -36 -50 -58 M50 -58 Q60 -36 70 -58", "none", "#8a6a30", 5), x + w / 2 - 110, 622, 1.1)
    return b


def b2_street_bg(time="day", seed=41, side="both"):
    """A narrow old street of Frankfurt: half-timbered gabled houses, cobbles, a strip of sky."""
    b = sky(time) + clouds(seed, 3, 40, 160)
    def house_(x, w, h, col, roof):
        o = rect(x, 640 - h, w, h, col) + path(f"M{x - 20} {640 - h} L{x + w / 2} {640 - h - 130} L{x + w + 20} {640 - h} Z", roof)
        o += "".join(line(x, 640 - h + k * 90, x + w, 640 - h + k * 90, "#5a4030", 8) for k in range(1, int(h / 90) + 1)) + line(x + w / 2, 640 - h, x + w / 2, 640, "#5a4030", 8)
        for k in range(int(h / 130)):
            for dx in (w * .2, w * .62):
                o += rect(x + dx, 640 - h + 20 + k * 120, 46, 64, "#5a6a78") + rect(x + dx - 6, 640 - h + 14 + k * 120 + 64, 58, 8, "#4a3020")
        return o
    b += house_(0, 360, 360, "#e8d8b4", "#9a4a3a") + house_(360, 260, 440, "#d8c8a8", "#6a4a3a") + house_(1180, 420, 380, "#e4d4b0", "#8a4a3a") + house_(1120, 220, 460, "#d4c4a0", "#5a4a44")
    b += vgrad(0, 640, W, 260, "#8a8070", "#5a5248")
    r = R(seed)
    for _ in range(90):
        b += ell(r.uniform(0, W), r.uniform(650, 900), r.uniform(22, 46), 8, r.choice(["#7a7062", "#9a9082", "#6a6254"]), op(".5"))
    return b


def b2_post_sign(x, y, s=1.0):
    return g(rect(-4, -230, 8, 230, "#4a3020") + rect(-70, -330, 140, 100, "#e8c840", 8) + path("M-30 -250 q30 -60 60 -10", "none", "#3a2a20", 9) + circ(34, -262, 8, "#3a2a20"), x, y, s)


def b2_garden_acacia(seed=51):
    b = sky("day") + hill(500, "#7a9a64", seed, 20) + grass(540, ("#6a9448", "#3e6030"), seed)
    r = R(seed)
    for x, bs, h in ((140, 700, 560), (560, 600, 420), (1420, 720, 580), (1060, 580, 400)):
        b += tree(x, bs, h, leaf=("#6a9a48", "#8aa83a", "#d8b82e", "#5a8a40"), seed=seed + x)
    b += "".join(circ(r.uniform(0, W), r.uniform(120, 600), r.uniform(3, 7), "#e8c43a", op(".7")) for _ in range(40))
    b += rect(0, 700, W, 200, "#c8b88a", e=op(".5"))
    return b


def b2_bench(x, y, s=1.0):
    return g(rect(-120, -80, 240, 14, "#6a4428") + rect(-120, -150, 240, 12, "#6a4428") + rect(-110, -66, 12, 66, "#4a2e1c") + rect(98, -66, 12, 66, "#4a2e1c") + rect(-110, -150, 12, 80, "#4a2e1c") + rect(98, -150, 12, 80, "#4a2e1c"), x, y, s)


def b2_carriage(x, y, s=1.0, flip=1, who=(), dog=True):
    """Open carriage drawn facing right with its horse; who = list of ('fn', dx, flip, kwargs) busts. Local scale 1: body 560 wide."""
    b = horse(560, 0, .86, 1, col="#5a3820") + line(300, -150, 440, -150, "#17121a", 9) + line(300, -120, 440, -90, "#17121a", 7)
    b += path("M-290 -140 L-270 -250 L-190 -250 L-170 -140 Z", "#2a2218", e=op(".0"))
    bl = ""
    for fn, dx, fl, kw in who:
        bl += fn(dx, -10, 1.0, fl, sit=True, **kw)
    b += bl
    b += path("M-300 -150 L300 -150 L330 -86 L-290 -66 Z", "#6a2c34") + rect(-300, -160, 610, 16, "#4a1e26", 6) + path("M-290 -66 L330 -86", "none", "#3a1a1e", 8)
    b += rect(-310, -186, 24, 56, "#4a1e26", 8)
    b += carriage_wheel(-190, -50, 74, "#c8a040") + carriage_wheel(210, -50, 74, "#c8a040")
    if dog:
        b += g(poodle(0, 0, .55), 375, -240, 1)
        b += rect(300, -250, 90, 16, "#4a2e1c", 4) + rect(318, -236, 12, 90, "#4a2e1c") + rect(380, -236, 12, 90, "#4a2e1c")
    return g(b, x, y, s, flip)


def b2_road_bg(time="day", seed=61, river=True):
    b = sky(time) + clouds(seed, 4, 40, 240) + hill(430, "#6a8a8a", seed, 30) + hill(500, "#7a9a64", seed + 1, 20)
    if river:
        b += vgrad(0, 520, W, 90, "#7aa4c0", "#a8c8d8")
    b += grass(590, ("#78a050", "#4a7036"), seed, 40) + path("M0 700 L1600 660 L1600 900 L0 900 Z", "#d4c49a")
    r = R(seed)
    for x in (60, 330, 600, 860, 1130, 1420):
        b += rect(x - 6, 520, 12, 90, "#4a3020") + circ(x, 500, 52, "#5a8a40") + circ(x - 20, 480, 34, "#6a9a48") + "".join(circ(x + r.uniform(-40, 40), 500 + r.uniform(-34, 34), 6, "#c83a30") for _ in range(7))
    return b


def b2_inn(x, y, s=1.0):
    b = rect(-320, -230, 640, 230, "#e8dcc0") + path("M-350 -228 L-290 -330 L290 -330 L350 -228 Z", "#8a4a3a") + rect(-300, -190, 60, 80, "#5a6a78") + rect(-210, -190, 60, 80, "#5a6a78") + rect(150, -190, 60, 80, "#5a6a78") + rect(240, -190, 60, 80, "#5a6a78")
    b += rect(-60, -150, 120, 150, "#4a3024") + path("M-60 -150 Q0 -190 60 -150 Z", "#3a2418") + rect(-340, -10, 680, 14, "#c8b890") + g(rect(-60, -10, 120, 10, "#a8987a"), 0, 0)
    b += path("M-290 -240 L290 -240 L270 -210 L-270 -210 Z", "#c8423a", e=op(".0"))
    return g(b, x, y, s)


def b2_wirt_bg(seed=71, officers=False):
    """The Wirtschaft in the Soden park: lime trees, lawn, the inn, little tables."""
    b = sky("day") + clouds(seed, 3, 60, 200, o=.5) + hill(450, "#6a8a64", seed, 20) + grass(520, ("#78a050", "#4a7036"), seed, 50)
    b += b2_inn(1230, 560, 1.0)
    for x, h in ((120, 560), (470, 440), (1500, 600)):
        b += tree(x, 640, h, leaf=("#4a7a3a", "#5a8a40", "#3a6a30"), seed=seed + x)
    b += rect(0, 640, W, 260, "#d4c49a")
    b += "".join(ell(r_x, 650 + r_y, 18, 5, "#c0b088", op(".6")) for r_x, r_y in ((200, 80), (700, 120), (1100, 60), (1500, 140), (350, 190), (950, 220)))
    if officers:
        b += b2_officers_back()
    return b


def b2_small_table(x, y, s=1.0, cloth="#f2ece0"):
    return g(ell(0, -80, 80, 18, cloth) + rect(-5, -80, 10, 80, "#4a3020") + ell(0, 0, 40, 8, "#4a3020"), x, y, s)


def b2_officers_back():
    """The officers' table in the back (small figures with bottles)."""
    b = b2_small_table(300, 720, 1.4)
    for dx, col, h in ((-90, "#34466e", "#d8c080"), (80, "#4a5266", "#6a4a2a")):
        b += donhof(300 + dx, 760, .85, 1 if dx < 0 else -1, sit=True) if col == "#34466e" else richter(300 + dx, 760, .85, 1 if dx < 0 else -1, sit=True)
    b += b2_small_table(300, 720, 1.4) + "".join(rect(262 + i * 36, 600, 14, 46, c) + rect(266 + i * 36, 584, 6, 18, c) for i, c in enumerate(("#3a6a3a", "#4a7a4a", "#3a6a3a")))
    return b


def b2_skittles(x, y, s=1.0):
    return g("".join(path("M-9 0 L-6 -36 Q-12 -46 -4 -56 Q0 -66 4 -56 Q12 -46 6 -36 L9 0 Z", "#efe6d0") + rect(-7, -30, 14, 5, "#c0422a") for _ in [0]) , x, y, s)


def b2_pins(x, y, s=1.0):
    pos = [(0, 0), (-30, 14), (30, 14), (-60, 28), (0, 28), (60, 28), (-30, 42), (30, 42), (0, 56)]
    return "".join(g(path("M-11 0 L-7 -44 Q-15 -56 -5 -68 Q0 -80 5 -68 Q15 -56 7 -44 L11 0 Z", "#f0e8d2") + rect(-9, -38, 18, 6, "#c0422a"), x + dx * s, y + dy * s, s) for dx, dy in pos)


def b2_glass(x, y, s=1.0, wine="#c8a028"):
    return g(path("M-12 -34 L12 -34 L8 -10 L-8 -10 Z", "#e8f0f4", e=op(".8")) + path("M-9 -28 L9 -28 L7 -14 L-7 -14 Z", wine) + rect(-2, -10, 4, 10, "#e8f0f4") + rect(-10, 0, 20, 3, "#e8f0f4"), x, y, s)


def b2_bottle(x, y, s=1.0, col="#3a6a3a"):
    return g(rect(-12, -70, 24, 70, col, 5) + rect(-5, -96, 10, 28, col, 3) + rect(-12, -44, 24, 18, "#e8d8a0"), x, y, s)


def b2_rose(x, y, s=1.0):
    return g(line(0, 0, -30, 34, "#3a6a3a", 5) + circ(0, 0, 14, "#c4283c") + circ(-3, -2, 8, "#d8485a") + circ(2, 2, 4, "#a81c30") + path("M-14 22 q-16 -2 -20 -14 q14 0 20 14", "#4a8a40"), x, y, s)


def b2_organ(x, y, s=1.0):
    b = rect(-60, -120, 120, 80, "#7a4a2a", 8) + rect(-52, -112, 104, 64, "#9a6a3a", 4) + circ(-24, -80, 14, "#e8c840") + circ(24, -80, 14, "#c8423a") + line(0, -40, 0, 0, "#3a2418", 10)
    b += line(-26, -2, 26, -2, "#3a2418", 8) + line(60, -90, 100, -70, "#3a2418", 7) + circ(104, -68, 7, "#c8a040")
    return g(b, x, y, s)


# ---------------------------------------------------------------- scenes
def sc_shave():
    b = wallroom("#b49a74", "#a48a64", lit=False, night=False, seed=11, rugcol="#7a4a3a", curtain="#4a6a8a", wx=1160)
    b += b2_sunstripes(900, 1500, 120, 700, 3, .14)
    b += g(rect(-120, -20, 240, 20, "#5a3a28") + rect(-110, 0, 14, 170, "#4a2e1c") + rect(96, 0, 14, 170, "#4a2e1c") + ell(0, -26, 52, 12, "#e8eef4") + ell(0, -34, 40, 8, "#f6f8fa"), 330, 700, 1.0)
    b += g(ell(0, -170, 54, 70, "#c8d8e0", 'stroke="#8a6a30" stroke-width="10"') + path("M-30 -200 q20 -20 40 -10", "none", "#ffffff", 5, op(".7")), 330, 700, 1.0)
    b += g(rect(-100, -50, 200, 50, "#7a4a2a", 8) + rect(-100, -62, 200, 14, "#9a6a3a", 6) + rect(-8, -50, 16, 14, GOLD), 1000, 840, 1.0)
    b += g(path("M0 0 L36 -64 L90 -50 L56 14 Z", "#8a3a3a") + rect(-20, -20, 70, 20, "#d8c8a0", 4), 700, 780, 1.0) if False else ""
    b += sanin(600, 880, 1.75, -1, arm=[(26, 56), (-4, -20)], arm2=[(0, 60), (-6, 100)], tilt=-3) + g(rect(-20, -60, 40, 12, "#f2f0e8", 6), 520, 540, 1.0)
    b += emilio(980, 880, 1.9, -1, arm=[(38, 50), (96, 24)], arm2=[(10, 66), (30, 112)])
    b += books(1160, 700, 4) + g(rect(-90, -50, 180, 50, "#4a3a2a", 6) + rect(-80, -60, 160, 14, "#6a5a3a", 5), 1230, 920, .8) if False else ""
    return b


def sc_street():
    b = b2_street_bg("day", 41) + b2_post_sign(1130, 640, 1.1)
    b += emilio(980, 860, 1.8, 1, arm=[(30, 50), (84, 30)], arm2=[(8, 66), (22, 110)]) + sanin(560, 880, 1.75, 1, arm=[(10, 70), (22, 110)], arm2=[(-8, 62), (4, 112)])
    b += g(rect(-60, -50, 120, 50, "#8a6a3a", 4) + rect(-50, -90, 100, 40, "#c8a860", 4), 1450, 850, .9)
    return b


def sc_breakfast():
    b = b2_backroom(True)
    b += b2_armchair(280, 860, 2.0, "#5a2e34", 1)
    b += lenore(300, 880, 1.6, 1, sit=True, tilt=-4, arm=[(20, 50), (16, -22)], arm2=[(0, 50), (18, 86)])
    b += gemma(840, 790, 1.6, -1, dress=YEL, arm=[(18, 60), (30, 96)], tilt=3)
    b += b2_roundtable(900, 650, 560, "#f6f0e2", False) + plate(760, 660, "#c89048", 1.0) + cup(980, 660, 1.1) + cup(1080, 650, 1.1) + g(rect(-24, -64, 48, 64, "#d8d0c0", 8) + rect(-10, -80, 20, 18, "#d8d0c0"), 860, 650, 1.0)
    b += rect(740, 725, 360, 40, "#f6f0e2", e=op("0")) + sanin(1330, 880, 1.65, -1, sit=True, seat="#6a4a2a", arm=[(30, 56), (50, 76)])
    return b


def sc_estro():
    b = b2_backroom(True, 32)
    b += pantaleone(260, 880, 2.0, 1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(30, 50), (14, 40)], arm2=[(10, 60), (30, 90)])
    b += sanin(660, 880, 1.65, 1, sit=True, seat="#6a4a2a", arm=[(26, 56), (50, 74)])
    b += b2_roundtable(880, 640, 260, "#f2ece0", True)
    b += gemma(1040, 880, 1.6, -1, dress=YEL, tilt=-3, arm=[(22, 50), (10, 34)])
    b += lenore(1360, 880, 1.6, -1, arm=[(34, 20), (74, -52)], arm2=[(0, 60), (14, 100)], tilt=3)
    return b


def sc_handkerchief():
    b = b2_backroom(True, 33)
    b += b2_armchair(1130, 880, 2.1, "#5a2e34", -1)
    b += lenore(1130, 880, 1.6, -1, sit=True, tilt=-12, arm=[(10, 70), (30, 100)], arm2=[(0, 60), (22, 96)])
    b += gemma(780, 880, 1.7, 1, dress=YEL, tilt=9, arm=[(46, 50), (100, 18)], arm2=[(0, 60), (-10, 100)])
    b += g(path("M0 0 L46 -10 L58 30 L8 38 Z", "#ffffff") + path("M0 0 L46 -10", "none", "#dcdcdc", 3), 905, 497, 1.0)
    b += sanin(420, 880, 1.7, 1, arm=[(8, 70), (20, 110)])
    return b


def sc_shop_sale():
    b = b2_shop(True)
    b += rect(1130, 480, 300, 8, "#2a1a14") if False else ""
    # door to the back room (open) with Gemma peeping
    b += rect(1180, 200, 280, 460, "#2a1c16") + rect(1196, 216, 248, 444, "#6a5238") + gemma(1330, 700, 1.1, -1, dress=YEL, tilt=5, arm=[(10, 60), (22, 90)])
    b += sanin(430, 800, 1.65, 1, arm=[(34, 54), (74, 56)], arm2=[(0, 60), (20, 98)])
    b += b2_counter(560, 760)
    b += g(path("M0 0 L36 -20 L66 4 L30 24 Z", "#f0e8d2") + circ(18, -8, 5, "#e0c070") + circ(40, 2, 5, "#e0c070"), 520, 640, 1.0)
    b += servant(1000, 880, 1.7, -1, coat="#7a4a34", hair="#5a4636", arm=[(-24, 60), (-70, 60)], arm2=[(0, 60), (8, 104)]) + g(rect(-14, -150, 28, 90, "#b83a34", e=op("0")), 1000, 880, 1.0)
    b += b2_fur_cap(1000, 880, 1.7, -1)
    b += g(path("M-30 -150 L30 -150 L24 -40 L-24 -40 Z", "#b83a34"), 1000, 880, 1.0) if False else ""
    return b


def sc_whisper():
    b = b2_shop(True)
    b += b2_armchair(220, 880, 2.0, "#5a2e34", 1) + lenore(240, 890, 1.55, 1, sit=True, tilt=7, arm=[(10, 70), (30, 100)], arm2=[(0, 60), (22, 96)])
    b += g("", 0, 0)
    b += gemma(760, 880, 1.6, 1, sit=True, seat="#6a4a2a", dress="#d8c8a0", tilt=-3, arm=[(30, 56), (50, 76)]) + embroidery_frame(960, 700) if False else ""
    b += gemma(780, 880, 1.6, 1, sit=True, seat="#6a4a2a", dress=YEL, tilt=-3, arm=[(26, 60), (60, 70)])
    b += sanin(1300, 880, 1.65, -1, sit=True, seat="#6a4a2a", tilt=3, arm=[(24, 50), (6, 14)])
    b += g(table(0, 0, 220, 130, "#e0d0a8"), 1040, 640, 1.0) + g(path("M-34 0 L34 0 L28 -40 L-28 -40 Z", "#d8c8a0") + rect(-26, -56, 52, 18, "#c06060", 4), 1040, 636, 1.0)
    return b


def sc_organ():
    b = sky("day") + clouds(8, 3) + rect(0, 440, W, 220, "#d8c8a4") + rect(0, 640, W, 260, "#8a8070") + vgrad(0, 640, W, 260, "#8a8070", "#5a5248")
    b += rect(60, 180, 760, 480, "#e8d8b0") + path("M20 190 L440 70 L860 190 Z", "#8a4a3a") + rect(110, 300, 320, 240, "#4a5060") + rect(120, 310, 300, 220, "#e8d8b8", e=op(".35"))
    b += "".join(ell(150 + i * 62, 480, 26, 16, c) + rect(130 + i * 62, 480, 40, 10, "#e8d8b0") for i, c in enumerate(("#d88a8a", "#e8c070", "#c8a070", "#d88a8a", "#e8c070"))) + rect(110, 500, 320, 12, "#6a4a2a")
    b += rect(540, 330, 190, 330, "#4a3024") + rect(552, 342, 166, 150, "#b8d0e0") + g(circ(0, 0, 18, GOLD) + path("M-6 -18 L6 -18 L0 -48 Z", GOLD), 635, 300, 1.0)
    b += b2_organ(1120, 820, 2.2) + coachman(1340, 900, 1.75, -1, coat="#5a4a3a", hair="#3a2a20", arm=[(-30, 70), (-70, 60)], arm2=[(0, 60), (-10, 100)]) + g(path("M-34 -300 L40 -300 L30 -340 L-30 -340 Z", "#3a2a20"), 1340, 900, 1.75)
    b += sanin(780, 900, 1.8, 1, arm=[(40, 40), (110, 24)], arm2=[(0, 60), (12, 100)], tilt=0)
    b += g(circ(0, 0, 8, "#e8c860") + circ(16, 8, 8, "#e8c860"), 960, 622, 1.0)
    b += g(path("M0 0 q12 -30 24 0 q-12 -12 -24 0", "none", "#e8e0c8", 5, op(".7")), 1200, 330, 1.0) + g(circ(0, 0, 4, "#8a7a5a") + path("M8 -6 l0 -30 l16 6", "none", "#8a7a5a", 4), 1190, 300, 1.0)
    return b


def b2_tale():
    """A bubble with the story of Hoffmann: a girl and a stern old man."""
    b = ell(1230, 250, 250, 170, "#f4efe0", op(".92")) + circ(1000, 390, 18, "#f4efe0", op(".92")) + circ(960, 430, 10, "#f4efe0", op(".92"))
    b += g(rect(-100, -20, 200, 10, "#c8b890"), 1230, 360, 1.0)
    b += woman(1180, 380, .5, 1, dress="#c8d4e8", hair="#15101a", style="long") + man(1300, 380, .5, -1, coat="#2a2230", trousers="#201c28", hair="#cfcfd0", style="short", wide=.8, tall=1.0, arm=[(10, 40), (-30, 36)])
    return b


def sc_hoffmann():
    b = b2_shop(True)
    b += b2_armchair(210, 880, 2.0, "#5a2e34", 1) + lenore(230, 890, 1.55, 1, sit=True, tilt=7, arm=[(10, 70), (30, 100)], arm2=[(0, 60), (22, 96)])
    b += gemma(740, 880, 1.65, 1, sit=True, seat="#6a4a2a", dress="#e6dcc4", arm=[(30, 40), (70, 12)], tilt=-2)
    b += sanin(1240, 880, 1.7, -1, sit=True, seat="#6a4a2a", arm=[(26, 56), (50, 76)])
    b += b2_tale()
    return b


def sc_dinner_call():
    b = b2_backroom(False, 34)
    b += rect(0, 0, W, H, "#ffb860", e=op(".07"))
    b += b2_armchair(300, 880, 2.0, "#5a2e34", 1) + lenore(340, 880, 1.6, 1, arm=[(30, 40), (40, 70)], tilt=2)
    b += emilio(620, 880, 1.9, 1, arm=[(30, 20), (50, -40)], arm2=[(10, 60), (20, 110)], tilt=-4)
    b += gemma(900, 880, 1.65, 1, arm=[(10, 70), (20, 110)])
    b += g(table(0, 0, 360, 170, "#f6f0e2"), 1130, 680, 1.0) + plate(1050, 690, "#c89048", 1.0) + plate(1200, 690, "#b8602c", 1.0) + b2_bottle(1130, 690, 1.1, "#3a6a3a")
    b += pantaleone(1390, 900, 1.8, -1, apron=True, arm=[(-30, 60), (-70, 30)], arm2=[(0, 60), (20, 100)])
    b += g(ell(0, -4, 48, 12, "#d8d4cc") + path("M-44 -4 Q0 -64 44 -4 Z", "#e8e4dc") + circ(0, -62, 8, "#d8d4cc"), 1290, 760, 1.0)
    b += sanin(1060, 560, 1.0, 1, e="") if False else ""
    return b


def sc_garden():
    b = b2_garden_acacia(51)
    b += lenore(440, 860, 1.6, 1, sit=True, seat="#6a4a2a", arm=[(30, 50), (60, 60)]) + pantaleone(1110, 860, 1.9, -1, sit=True, seat="#4a2e1c", arm=[(-30, 50), (-60, 60)])
    b += sanin(780, 780, 1.4, 1, sit=True, seat="#6a4a2a", arm=[(26, 56), (50, 56)])
    b += b2_roundtable(780, 650, 460, "#f2ece0", False) + cup(660, 660, 1.1) + cup(900, 660, 1.1) + g(rect(-14, 0, 28, 6, "#fff") + rect(-12, -34, 24, 36, "#f6f2e8", 3) + rect(2, -30, 22, 28, "#ede4d0", 3) + rect(-26, -26, 22, 28, "#ede4d0", 3), 780, 640, 1.2)
    b += gemma(1390, 880, 1.65, -1, dress="#e6dcc4", tilt=-6, arm=[(30, 20), (26, -36)], arm2=[(0, 60), (12, 100)]) + g(rect(0, 0, 0, 0, "#fff"), 0, 0)
    return b


def sc_bedroom():
    b = wallroom("#b49a74", "#a48a64", lit=False, night=False, seed=12, rugcol="#7a4a3a", curtain="#4a6a8a", wx=1120)
    b += b2_sunstripes(900, 1500, 100, 700, 3, .14)
    b += bed(420, 800, 1.9, "#6a2c34", "#ece6d6") + g(head(-100, -176, "#7a5232", "short"), 420, 800, 1.9)
    b += g(path("M-60 -150 C-20 -176 140 -176 170 -150 L170 -140 L-60 -140 Z", "#6a2c34"), 420, 800, 1.9)
    b += emilio(1130, 890, 1.95, -1, coat="#4a6aa0", hair="#8a6a30", arm=[(40, 40), (80, -10)], arm2=[(10, 60), (-20, 80)]) + b2_cane(1000, 890, 1.0, 1)
    b += g(ell(0, -4, 34, 8, "#2a2230") + rect(-20, -34, 40, 30, "#2a2230", 4), 1260, 520, 1.0) if False else ""
    return b


def sc_carriage_off():
    b = b2_street_bg("day", 43)
    # the confectionery on the left with Lenore at the window
    b += rect(40, 250, 460, 420, "#d8c8a0") + path("M10 260 L270 130 L530 260 Z", "#8a4a3a") + rect(80, 320, 180, 170, "#3a2418") + rect(90, 330, 160, 150, "#d8e4ec") + lenore(170, 520, .72, 1, arm=[(30, 40), (60, -10)]) if False else ""
    b += rect(0, 220, 430, 440, "#d8c8a0") + path("M-30 230 L215 100 L460 230 Z", "#8a4a3a") + rect(60, 300, 180, 180, "#3a2418") + vgrad(70, 310, 160, 160, "#b8d4e8", "#e8e4cc") + rect(260, 360, 120, 300, "#4a3024") + "".join(rect(70, 310 + i * 40, 160, 4, "#3a2418") for i in range(1, 4)) + rect(150, 310, 4, 160, "#3a2418")
    b += lenore(160, 500, .8, 1, arm=[(30, 30), (60, -20)], tilt=-4)
    b += b2_carriage(980, 770, 1.0, 1, who=[(gemma, 150, 1, dict(dress="#e6dcc4", hair="#15101a", style="long")), (sanin, 290, 1, {}), (emilio, 430, -1, {}), (man, 560, -1, dict(coat="#18181e", trousers="#18181e", hair="#e8d8a0", style="short", wide=1.0, tall=1.1))])
    b += b2_strawhat(980 - 280 + 150, 770 - 10 + 40, 1.0, 1, 0) if False else ""
    return b


def _carriage_people(klu_arm=None, **_):
    return [(gemma, 150, 1, dict(dress="#e6dcc4", style="long")), (sanin, 290, 1, {}), (emilio, 440, -1, {}), (kluber, 580, -1, dict(arm=klu_arm) if klu_arm else {})]


def sc_soden_road():
    b = b2_road_bg("day", 61)
    b += b2_carriage(820, 830, 1.15, 1, who=_carriage_people())
    return b


def sc_pins():
    b = b2_wirt_bg(72)
    b += rect(60, 690, 1480, 120, "#c8a060") + rect(60, 690, 1480, 14, "#e0b878") + rect(60, 806, 1480, 10, "#8a6a38")
    b += b2_pins(300, 735, 1.4)
    b += kluber(1180, 900, 1.8, -1, arm=[(-20, 90), (-110, 120)], arm2=[(10, 60), (40, 70)]) + circ(1000, 840, 22, "#3a2418") + circ(994, 834, 7, "#6a4a3a")
    b += b2_bench(620, 760, 1.2)
    b += gemma(560, 770, 1.0, 1, dress="#e6dcc4", sit=True) if False else ""
    b += emilio(1450, 900, 1.7, -1, arm=[(-30, 40), (-60, 20)], arm2=[(0, 60), (10, 100)]) + poodle(1330, 900, .55, -1)
    return b


def sc_gemma_waits():
    b = b2_wirt_bg(73)
    b += kluber(960, 700, 1.0, 1, arm=[(30, 70), (50, 70)]) + b2_hat(960, 700, 1.0, 1, 0)
    b += gemma(560, 890, 1.9, 1, dress="#e6dcc4", tilt=8, arm=[(20, 70), (36, 112)], arm2=[(0, 60), (30, 100)]) + b2_strawhat(560, 890, 1.9, 1, dy=0)
    b += sanin(250, 890, 1.75, 1, arm=[(10, 70), (20, 110)]) + emilio(1320, 890, 1.8, -1, arm=[(10, 70), (20, 110)])
    b += b2_small_table(1420, 770, 1.2) + b2_small_table(900, 790, 1.3)
    return b


def b2_dinner_table(extra=""):
    b = b2_wirt_bg(74, officers=True)
    return b


def sc_dinner():
    b = b2_wirt_bg(74, officers=True)
    b += b2_bust(kluber, 400, 860, 1.6, 1) + b2_hat(400, 860, 1.6, 1, 40) if False else ""
    b += b2_bust(kluber, 420, 880, 1.6, 1, arm=[(26, 56), (60, 80)]) + b2_bust(gemma, 660, 880, 1.6, 1, dress="#e6dcc4") + b2_bust(emilio, 1010, 880, 1.8, -1) + b2_bust(sanin, 1220, 880, 1.6, -1)
    b += g(table(0, 0, 640, 200, "#f6f0e2"), 810, 650, 1.0) + plate(620, 690, "#c89048", 1.1) + plate(990, 690, "#b8602c", 1.1) + plate(810, 700, "#c8d8a0", 1.1) + b2_bottle(740, 680, 1.1, "#3a6a3a") + b2_glass(900, 680, 1.4)
    b += b2_rose(560, 668, 1.3)
    return b


def sc_toast():
    b = b2_wirt_bg(75, officers=True)
    b += b2_bust(gemma, 1000, 880, 1.7, -1, dress="#e6dcc4", tilt=-6, arm=[(0, 60), (-20, 100)])
    b += g(table(0, 0, 420, 200, "#f6f0e2"), 1090, 680, 1.0) + b2_rose(1010, 700, 1.4) + b2_glass(1160, 700, 1.5, "#c8a028") + plate(1220, 706, "#c89048", 1.0)
    b += donhof(560, 900, 1.9, 1, arm=[(34, 40), (90, 6)], tilt=-5) + b2_glass(560 + 90 * 1.9 * 1.0 + 20, 900 - 150 * 1.9 + 0, 1.5, "#c8a028") if False else ""
    b += donhof(580, 900, 1.9, 1, arm=[(34, 20), (80, -34)], arm2=[(0, 60), (14, 100)], tilt=-5) + b2_glass(580 + 80 * 1.9, 900 - (140 + 122 - 34 + 20) * 1.9 * 1.04 + 0, 1.5, "#c8a028")
    b += kluber(1420, 900, 1.8, -1, arm=[(10, 60), (20, 100)]) + b2_hat(1420, 900, 1.8, -1, 0, "#18181e")
    return b


def sc_leave():
    b = b2_wirt_bg(76)
    b += emilio(430, 900, 1.8, 1, tilt=6, arm=[(0, 70), (6, 110)], arm2=[(-6, 70), (-4, 110)]) + poodle(300, 900, .5, 1)
    b += gemma(760, 890, 1.8, 1, dress="#e6dcc4", arm=[(0, 70), (6, 110)], arm2=[(30, 50), (64, 54)], tilt=-2)
    b += kluber(940, 900, 1.8, 1, arm=[(26, 40), (46, 70)], arm2=[(30, 56), (50, 76)]) + b2_hat(940, 900, 1.8, 1, 0, "#18181e")
    b += b2_small_table(1380, 790, 1.4)
    return b


def sc_challenge():
    b = b2_wirt_bg(77)
    b += donhof(1010, 900, 1.9, -1, tilt=4, arm=[(-20, 70), (-34, 106)], arm2=[(0, 60), (10, 100)], sit=True, seat="#6a4a2a") if False else ""
    b += donhof(1060, 900, 1.9, -1, tilt=5, arm=[(-20, 60), (-50, 80)], arm2=[(0, 60), (10, 100)])
    b += richter(1380, 900, 1.9, -1, arm=[(-34, 54), (-76, 36)], arm2=[(0, 60), (10, 100)])
    b += g(table(0, 0, 520, 190, "#f0e8d6"), 900, 720, 1.0) + "".join(b2_bottle(700 + i * 70, 722, 1.2, c) for i, c in enumerate(("#3a6a3a", "#4a7a4a", "#3a6a3a", "#3a6a3a"))) + b2_glass(1010, 724, 1.4) + plate(840, 740, "#c89048", 1.0)
    b += g(rect(-34, -4, 68, 44, "#fbf8ef", 3) + line(-22, 10, 22, 10, "#9a8a6a", 3) + line(-22, 22, 10, 22, "#9a8a6a", 3), 760, 740, 1.0) + b2_rose(940, 724, 1.0)
    b += sanin(430, 900, 1.9, 1, arm=[(34, 50), (90, 24)], arm2=[(0, 60), (10, 100)])
    return b


def sc_ride_home():
    b = b2_road_bg("dusk", 62)
    b += rect(0, 0, W, H, "#ff9a50", e=op(".08"))
    b += b2_carriage(820, 830, 1.15, 1, who=[(gemma, 150, 1, dict(dress="#e6dcc4", style="long", tilt=-6)), (sanin, 290, 1, dict(tilt=-4)), (emilio, 440, -1, dict(tilt=4)), (kluber, 580, -1, dict(arm=[(-30, 40), (-70, 0)]))])
    return b


def sc_rose():
    b = b2_street_bg("dusk", 44)
    b += rect(0, 0, W, H, "#ff9a50", e=op(".1"))
    b += rect(560, 260, 700, 400, "#d8c8a0") + path("M520 270 L910 120 L1300 270 Z", "#8a4a3a") + rect(640, 340, 200, 200, "#3a2418") + vgrad(650, 350, 180, 180, "#f0c070", "#ffe8a0") + rect(960, 380, 170, 280, "#4a3024") + rect(990, 400, 110, 140, "#f0c070") + glow(740, 440, 300, "#ffc873", .3)
    b += gemma(1000, 900, 1.9, -1, dress="#e6dcc4", tilt=6, arm=[(-20, 60), (-50, 30)], arm2=[(0, 60), (-6, 100)]) + b2_strawhat(1000, 900, 1.9, -1, 0)
    b += sanin(560, 900, 1.9, 1, arm=[(44, 56), (96, 30)], arm2=[(0, 60), (12, 100)]) + b2_rose(560 + 100 * 1.9 + 4, 900 - (140 + 122 - 30 + 0) * 1.9 * 1.04 - 2, 1.2)
    b += g(carriage_wheel(0, 0, 90, "#c8a040"), 160, 790, 1.0)
    return b


def sc_pacing():
    b = hotel_room(False, True, 23)
    b += sanin(640, 880, 1.8, 1, tilt=-4, arm=[(14, 50), (22, 24)], arm2=[(-10, 70), (-14, 108)])
    b += g(b2_rose(0, 0, 1.4), 0, 0) if False else b2_rose(1010, 662, 1.1) + circ(1030, 700, 4, "#fff", op("0"))
    return b


# ---------------------------------------------------------------- the plan
SCENES = [
    ("IX", 1, "b2_01_shave", sc_shave),
    ("IX", 4, "b2_02_street", sc_street),
    ("X", 1, "b2_03_breakfast", sc_breakfast),
    ("X", 5, "b2_04_estro", sc_estro),
    ("X", 14, "b2_05_handkerchief", sc_handkerchief),
    ("XI", 1, "b2_06_shop_sale", sc_shop_sale),
    ("XI", 5, "b2_07_whisper", sc_whisper),
    ("XI", 7, "b2_08_organ", sc_organ),
    ("XII", 1, "b2_09_hoffmann", sc_hoffmann),
    ("XII", 7, "b2_10_dinner_call", sc_dinner_call),
    ("XIII", 1, "b2_11_garden", sc_garden),
    ("XIV", 4, "b2_12_bedroom", sc_bedroom),
    ("XIV", 8, "b2_13_carriage_off", sc_carriage_off),
    ("XV", 1, "b2_14_soden_road", sc_soden_road),
    ("XV", 4, "b2_15_gemma_waits", sc_gemma_waits),
    ("XV", 5, "b2_16_skittles", sc_pins),
    ("XV", 6, "b2_17_dinner", sc_dinner),
    ("XVI", 2, "b2_18_toast", sc_toast),
    ("XVI", 5, "b2_19_leave", sc_leave),
    ("XVI", 7, "b2_20_challenge", sc_challenge),
    ("XVI", 15, "b2_21_ride_home", sc_ride_home),
    ("XVI", 18, "b2_22_rose", sc_rose),
    ("XVI", 19, "b2_23_pacing", sc_pacing),
]

ALT = {
    "b2_01_shave": "In Sanin's sunny hotel room the boy Emilio chatters to him while Sanin shaves at a mirror.",
    "b2_02_street": "Sanin and young Emilio walk along an old gabled street in Frankfurt toward the post office with its yellow sign.",
    "b2_03_breakfast": "In the cool back room Frau Lenore, ill with a migraine, rests in an armchair while Gemma in a yellow blouse serves Sanin breakfast.",
    "b2_04_estro": "In the back room Frau Lenore lectures about Emilio's talent, gesturing, while gloomy old Pantaleone, Gemma and Sanin listen around a small table.",
    "b2_05_handkerchief": "Gemma lowers a white handkerchief from her dozing mother's face as Sanin watches quietly.",
    "b2_06_shop_sale": "Sanin plays shopkeeper in the confectionery, weighing sweets for a peasant lad in a fur cap, while Gemma watches from the doorway.",
    "b2_07_whisper": "Sanin and Gemma whisper together by the counter while Frau Lenore dozes in her armchair and sunbeams slip through the shutters.",
    "b2_08_organ": "Sanin presses coins into the hand of a street organ grinder outside the confectionery to make him go away.",
    "b2_09_hoffmann": "Gemma tells Sanin a half-remembered Hoffmann story of a young man and a beautiful girl with a stern old man, shown in a bubble.",
    "b2_10_dinner_call": "Emilio bursts in, waking his mother, as old Pantaleone, now the cook, comes in with a tureen to announce that dinner is ready.",
    "b2_11_garden": "In the acacia garden Frau Lenore and Pantaleone play cards with Sanin while Gemma laughs her quiet laugh.",
    "b2_12_bedroom": "Next morning Sanin lies in bed as Emilio, dressed up, pomaded and holding a cane, bursts into his room.",
    "b2_13_carriage_off": "Gemma in a straw hat, Sanin, Klüber and Emilio drive off in a carriage as Frau Lenore waves from the window; the poodle sits on the box.",
    "b2_14_soden_road": "The carriage rolls along the Main road lined with fruit trees on the way to Soden, Sanin watching Gemma and her stiff fiancé.",
    "b2_15_gemma_waits": "In the Soden park Gemma stands motionless, eyes lowered, while Klüber goes off to the inn to order dinner.",
    "b2_16_skittles": "Stiff Herr Klüber solemnly bowls at skittles while Emilio and the poodle look on.",
    "b2_17_dinner": "Klüber, Gemma, Emilio and Sanin dine at a small table in the open air, with a rose by Gemma's plate and officers at a table behind.",
    "b2_18_toast": "A tipsy young officer raises his glass to Gemma and takes her rose; she stares at him in anger as Klüber rises.",
    "b2_19_leave": "Klüber leads the pale, silent Gemma away on his arm toward the inn, with downcast Emilio and the poodle following.",
    "b2_20_challenge": "Sanin steps up to the officers' table, hands over his card and takes back Gemma's rose while the officers rise.",
    "b2_21_ride_home": "On the drive home Klüber lectures in the dusk while Gemma, Sanin and Emilio sit in silence in the carriage.",
    "b2_22_rose": "In front of the confectionery at dusk Sanin silently gives the rescued rose to Gemma, who blushes.",
    "b2_23_pacing": "Alone in his hotel room Sanin paces in lamplight, restless and happily dazed, with a thought of Gemma.",
}
FX = {"b2_23_pacing": "flicker"}
