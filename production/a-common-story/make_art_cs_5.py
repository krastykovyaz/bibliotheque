#!/usr/bin/env python3
"""A Common Story, group 5 (Part Two of the novel, complete edition): the shared kit for groups 5 to 7 and the indoor scenes of Parts XIV to XVII."""
import random, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_art_cs_4 as k4
man, lady, sit, arm, window, curtain, fireplace, desk, bookcase = k4.man, k4.lady, k4.sit, k4.arm, k4.window, k4.curtain, k4.fireplace, k4.desk, k4.bookcase
floorboards, tree_bare, shade, svg, sky, stars, candle = k4.floorboards, k4.tree_bare, k4.shade, k4.svg, k4.sky, k4.stars, k4.candle
PAPER, GOLD, RED, LEAF, MUST, SK = k4.PAPER, k4.GOLD, k4.RED, k4.LEAF, k4.MUST, k4.SK
OUT = os.path.join(HERE, "art"); os.makedirs(OUT, exist_ok=True)
PALE = "#ecd8c8"
def R(s): return random.Random(s)
def glow(x, y, r=300, a=.2):      # a soft light: rings fading outwards
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r*(1-i/20):.0f}" fill="{GOLD}" opacity="{a/10:.3f}"/>' for i in range(20))
def rect(x, y, w, h, c, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def circ(x, y, r, c, extra=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def ell(x, y, rx, ry, c, extra=""): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def line(x1, y1, x2, y2, c, w=4, extra=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def path(d, c, extra=""): return f'<path d="{d}" fill="{c}" {extra}/>'

# ---- figures: la / ra are the hands (in the figure's own coordinates; shoulders are near y -174, the feet at 0)
def Mn(x, y, s=1.3, coat="#2a2a34", hair="#2a2018", la=None, ra=None, **kw):
    w = kw.get("wide", 1.0)
    return man(x, y, s, coat, hair, arms=arm(-30 * w, -174, *(la or (-40 * w, -98)), coat) + arm(30 * w, -174, *(ra or (40 * w, -98)), coat), **kw)
def St(x, y, s=1.3, coat="#2a2a34", hair="#2a2018", la=None, ra=None, **kw):
    w = kw.get("wide", 1.0)
    return sit(x, y, s, coat, hair, arms=arm(-26 * w, -164, *(la or (20, -96)), coat) + arm(26 * w, -164, *(ra or (50, -92)), coat), **kw)
def Ld(x, y, s=1.2, dress="#8a5a6a", hair="#4a2a22", la=None, ra=None, **kw):
    return lady(x, y, s, dress, hair, arms=arm(-24, -172, *(la or (-34, -112)), dress, 13) + arm(24, -172, *(ra or (34, -112)), dress, 13), **kw)
ALEX = dict(coat="#2e3a58", hair="#6a4a2a", skin="#e6caa8")
UNCLE = dict(coat="#22222c", hair="#3a2c24", whisk="#3a2c24")
OLDUNCLE = dict(coat="#3a3440", hair="#9a9690", whisk="#9a9690")
AUNT = dict(dress="#8a5a6a", hair="#4a2a22")
YULIA = dict(dress="#ece4dc", hair="#2a1c18", skin=PALE)
SURKOV = dict(coat="#5a3060", hair="#8a5a2a", skin="#e8b89a", pants="#c8c0a8")
KOST = dict(coat="#5a4a38", hair="#8a8478", whisk="#8a8478", hat="cap")
LIZA = dict(dress="#e6e2d4", hair="#3a2a22")
LFATHER = dict(coat="#e4dccb", hair="#d8d4cc", whisk="#d8d4cc", pants="#4a4038", skin="#c9a98a")
ANNA = dict(dress="#55557a", hair="#9a9690", kerch="#f1e6cc")
ANTON = dict(coat="#6a5a40", hair="#a8a49c", wide=1.5, skin="#e0b090")
YEVSEY = dict(coat="#6a5a48", hair="#3a2c22", skin="#c9a080")

# ---- furniture and rooms
def room(wall, stripe=None, floor="#3a2a2e", fy=650, rail="#8a7468", rug=None, step=80):
    d, b = sky(wall, wall)
    if stripe: b += "".join(rect(x, 0, 4, fy, stripe) for x in range(0, 1600, step))
    b += rect(0, fy, 1600, 900 - fy, floor) + rect(0, fy - 8, 1600, 14, rail)
    if rug: b += ell(800, 800, 640, 70, rug, 'opacity=".75"')
    return d, b
def sofa(x, y, w, col="#5a3a4a", col2="#6a4458", legs="#2a1c20"):
    return (rect(x, y - 150, w, 150, col, 'rx="30"') + rect(x, y - 230, w, 110, col2, 'rx="40"') + rect(x - 20, y - 170, 70, 170, col2, 'rx="26"') + rect(x + w - 50, y - 170, 70, 170, col2, 'rx="26"')
            + rect(x + 20, y, 14, 36, legs) + rect(x + w - 34, y, 14, 36, legs))
def armch(x, y, s=1.3, col="#5a2a28", flip=1):
    return (f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + rect(-70, -160, 40, 160, col, 'rx="12"') + rect(-70, -62, 150, 62, col, 'rx="10"') + rect(-60, -92, 150, 26, "#00000022")
            + rect(-50, -100, 140, 22, col, 'rx="10"') + rect(-62, 0, 12, 18, "#1a1010") + rect(64, 0, 12, 18, "#1a1010") + '</g>')
def chair(x, y, s=1.2, col="#4a3022", flip=1):
    return (f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + rect(-36, -150, 10, 150, col) + rect(-36, -150, 14, 70, col) + rect(-36, -66, 76, 12, col) + rect(30, -60, 10, 60, col) + '</g>')
def rtable(x, y, w=260, h=100, col="#5a3a28", leg="#2a1610", cloth=None):
    s = rect(x - 8, y - h, 16, h, leg) + ell(x, y, w * .22, 9, leg)
    if cloth: s += path(f"M{x-w/2} {y-h} L{x+w/2} {y-h} L{x+w/2-16} {y-h+60} L{x-w/2+16} {y-h+60} Z", cloth)
    return s + ell(x, y - h, w / 2, 16, cloth or col)
def stable(x, y, w=200, h=110, col="#5a3a28"):
    return rect(x - w / 2, y - h, w, 14, col) + rect(x - w / 2 + 10, y - h + 14, 12, h - 14, "#2a1610") + rect(x + w / 2 - 22, y - h + 14, 12, h - 14, "#2a1610")
def lamp(x, y, a=.22, r=420):
    return glow(x, y - 90, r, a) + rect(x - 7, y - 70, 14, 70, "#2a2a30") + path(f"M{x-52} {y-66} L{x+52} {y-66} L{x+32} {y-130} L{x-32} {y-130} Z", GOLD) + ell(x, y - 130, 32, 6, "#f1e6cc")
def cndl(x, y, h=60, a=.2, r=260): return glow(x, y - h - 20, r, a) + candle(x, y, h)
def picture(x, y, w, h, inner="#5a6a70", frame="#a88a50"): return rect(x, y, w, h, frame) + rect(x + 12, y + 12, w - 24, h - 24, inner)
def flames(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-80 -70 -40 -110 Q-36 -60 -10 -90 Q0 -150 30 -110 Q40 -70 60 -100 Q90 -40 70 0 Z" fill="#e8742c"/><path d="M-40 0 Q-44 -50 -14 -70 Q0 -30 20 -64 Q48 -30 40 0 Z" fill="{MUST}"/></g>'
def tree(r, x, y, h, w, cols=("#4a6a3c", "#5c7a48"), trunk="#3a2c22"):
    s = rect(x - w * .05, y - h * .55, w * .1, h * .55, trunk)
    for c in cols:
        for _ in range(6): s += ell(round(x + r.uniform(-w * .32, w * .32)), round(y - h * .72 + r.uniform(-h * .2, h * .18)), round(r.uniform(w * .2, w * .34)), round(r.uniform(h * .12, h * .2)), c)
    return s
def pwindow(x, y, w, h, light, col="#7a2a34", rod="#c8a050", frame="#d8c8a0"):
    """A tall window with a pair of drawn-back curtains."""
    return (window(x, y, w, h, light, frame) + path(f"M{x-30} {y-12} L{x-30} {y+h+14} L{x+30} {y+h+14} Q{x} {y+h*.5} {x+44} {y-12} Z", col)
            + path(f"M{x+w+30} {y-12} L{x+w+30} {y+h+14} L{x+w-30} {y+h+14} Q{x+w} {y+h*.5} {x+w-44} {y-12} Z", col) + rect(x - 50, y - 24, w + 100, 14, rod))
def stove(x, y, w=250, h=450):
    return rect(x, y, w, h, "#e8e0cc") + "".join(rect(x + i * w / 4, y + j * h / 6, w / 4 - 3, h / 6 - 3, "#e8e0cc", 'stroke="#c0b898" stroke-width="3"') for i in range(4) for j in range(6)) + rect(x - 10, y - 20, w + 20, 24, "#c8a050") + rect(x + w * .3, y + h * .74, w * .4, h * .22, "#1a0c0a")
def finish(d, b, op=.38):
    a, b2 = shade(op)
    return svg(b + b2, d + a)

def udr(night=True, lampx=None):
    """The Aduyevs' drawing room: striped wall, tall window on the left, the tiled stove on the right."""
    d, b = room("#4a323a", "#523a42", "#4a2a22", 650, "#2a1a1a", step=100)
    b += pwindow(150, 80, 260, 500, "#2c3a5a" if night else "#c4ccd0") + stove(1260, 190)
    return d, b
def boudoir():
    d, b = room("#7a5c60", "#6a4e52", "#3a2a2e", 660, "#8a7468", rug="#4a2a3a")
    return d, b
def study(day=True):
    d, b = room("#4c544c", None, "#3a2a22", 650, "#2a2018", rug="#5a2a2a")
    b += pwindow(120, 90, 250, 480, "#c9d0d2" if day else "#1c2438") + bookcase(1180, 150, 300, 420, R(5))
    return d, b
def lodging(night=True, shabby=False):
    """Alexander's rented room: bare wall, a narrow window on a brick wall."""
    d, b = room("#3a3440" if night else "#b4a890", None, "#3a2c24" if night else "#6a5240", 650, "#2a2018")
    b += rect(1010, 150, 200, 330, "#7a3a2a" if not night else "#1c2030") + "".join(rect(1010, yy, 200, 3, "#5a2a20" if not night else "#141824") for yy in range(170, 480, 26)) + rect(1010, 150, 200, 330, "none", 'stroke="#3a2a22" stroke-width="12"') + rect(1104, 150, 10, 330, "#3a2a22")
    return d, b
def tsalon():
    d, b = room("#3a2c44", "#44344e", "#2a1c28", 650, "#1a1018", rug="#5a2a44", step=90)
    return d, b


# 1 -- the aunt alone among her velvet
def aunt_alone_velvet():
    d, b = boudoir()
    b += pwindow(1180, 90, 240, 470, "#aab4bc", "#5a2a44") + picture(300, 110, 200, 250, "#6a5a50") + ell(400, 220, 44, 56, "#3a2a26") + picture(620, 150, 130, 160, "#8a9a90")
    b += rect(880, 430, 190, 220, "#6a3a28") + rect(870, 420, 210, 14, "#8a5a3a") + "".join(rect(894 + i * 44, 372 - (i % 2) * 16, 24, 48 + (i % 2) * 16, c, 'rx="8"') for i, c in enumerate(("#e8e0cc", "#8aa0b8", "#c8a050", "#e8e0cc")))
    b += sofa(330, 660, 480, "#5a2a44", "#6a3452") + Ld(560, 652, 1.15, la=(-10, -108), ra=(12, -106), **AUNT)
    b += rtable(960, 760, 220, 110, "#5a3a28") + rect(930, 620, 60, 30, "#e8d8b0") + circ(1000, 628, 16, "#8a9a6a") + circ(1012, 612, 8, RED)
    b += armch(1300, 760, 1.25, "#6a2a34", -1) + rect(0, 0, 1600, 900, "#1a0e18", 'opacity=".14"')
    return finish(d, b)

# 2 -- the friend's card party
def friend_card_party():
    r = R(52); d, b = room("#3a3038", "#44383e", "#2a1e1c", 640, "#1a1210")
    b += pwindow(80, 90, 200, 440, "#141a2c", "#3a4a3a") + picture(700, 120, 220, 160, "#4a5a50")
    for (tx, ty) in ((620, 700), (1120, 720)):
        b += glow(tx, ty - 190, 330, .2) + rtable(tx, ty + 60, 330, 140, "#2c5a3c", cloth="#2c5a3c") + candle(tx - 60, ty - 82, 50) + candle(tx + 70, ty - 82, 50)
        b += "".join(rect(tx - 40 + i * 26, ty - 92, 20, 6, PAPER, f'transform="rotate({i*9-14} {tx} {ty-90})"') for i in range(4))
    for i, (x, y, fl, c, h) in enumerate(((470, 760, 1, "#2a2a34", "#2a2018"), (770, 770, -1, "#3a2e2a", "#6a4a2a"), (610, 640, 1, "#242430", "#3a2c24"), (980, 780, 1, "#2e3440", "#2a2018"), (1270, 790, -1, "#3a2a34", "#8a6a4a"), (1120, 650, -1, "#2a2a34", "#4a3a2a"), (1010, 648, 1, "#40303a", "#2a2018"))):
        b += St(x, y, 1.15, c, h, flip=fl, la=(40, -110), ra=(56, -118), extra=rect(52, -134, 16, 24, PAPER))
    b += "".join(ell(r.randint(300, 1400), r.randint(120, 380), r.randint(80, 160), r.randint(16, 30), "#c8c0c0", 'opacity=".07"') for _ in range(12))
    b += sofa(1360, 700, 230, "#3a2a30", "#4a3438") + St(1440, 706, 1.2, la=(10, -70), ra=(30, -66), hat="top", flip=-1, **ALEX)
    return finish(d, b, .45)

# 3 -- the wife's request at the desk
def wife_request():
    d, b = study(True)
    b += desk(560, 560, 520) + rect(620, 536, 120, 24, "#6a3a32") + rect(640, 524, 100, 14, "#3a4a44") + rect(900, 544, 110, 16, PAPER) + rect(1020, 520, 40, 40, "#2a2a30") + line(1040, 520, 1066, 470, PAPER, 3)
    b += armch(760, 760, 1.3, "#5a2a28") + St(770, 772, 1.35, "#7a4a3a", "#3a2c24", whisk="#3a2c24", la=(20, -110), ra=(64, -128), extra=rect(56, -142, 34, 22, "#3a2418"))
    b += Ld(1090, 770, 1.3, la=(-70, -128), ra=(30, -110), flip=1, **AUNT)
    return finish(d, b)

# 4 -- reading from the two scraps of paper
def reading_scraps():
    d, b = udr()
    b += rtable(820, 720, 250, 120) + lamp(820, 600, .26, 520) + sofa(940, 650, 300, "#2e4a5a", "#38586a") + Ld(1090, 646, 1.1, la=(-8, -110), ra=(14, -108), **AUNT)
    b += armch(480, 730, 1.3, "#5a2a28") + St(490, 742, 1.3, la=(30, -90), ra=(70, -150), cross=True, **UNCLE)
    b += Mn(700, 770, 1.4, la=(-10, -150), ra=(44, -160), extra=rect(-22, -172, 24, 30, PAPER) + rect(34, -182, 24, 30, PAPER), **ALEX)
    return finish(d, b)

# 5 -- the uncle pacing
def uncle_pacing():
    d, b = udr()
    b += rtable(1000, 700, 230, 120) + lamp(1000, 580, .24, 480) + sofa(700, 650, 300, "#2e4a5a", "#38586a") + Ld(850, 646, 1.1, la=(-30, -100), ra=(60, -150), **AUNT)
    b += "".join(rect(x, y, 26, 16, PAPER, f'transform="rotate({a} {x} {y})"') for x, y, a in ((520, 790, 20), (600, 830, -30), (680, 800, 50), (560, 760, 10), (640, 770, -12)))
    b += Mn(280, 660, 1.3, la=(-20, -110), ra=(20, -110), **dict(ALEX, coat="#1c2030"))
    b += Mn(560, 780, 1.45, la=(-8, -96), ra=(8, -96), flip=-1, rot=-3, **UNCLE)
    b += armch(1150, 760, 1.3, "#5a2a28", -1)
    return finish(d, b)

# 6 -- the company as beasts of the fables
def fable_beasts():
    d, b = room("#5a4648", "#64504e", "#3a2824", 660, "#2a1a1a", step=120)
    b += glow(800, 120, 700, .14) + rect(760, 0, 8, 90, "#c9a050") + ell(764, 110, 150, 18, "none", 'stroke="#c9a050" stroke-width="8"') + "".join(f'<path d="M{x} 100 q-6 -16 0 -30 q6 14 0 30 Z" fill="#fff0b0"/>' for x in range(630, 910, 40))
    sh = "#2a1c22"
    def beast(x, kind):
        g = f'<g transform="translate({x} 560) scale(1.5)" fill="{sh}" opacity=".55">' + path("M-50 60 Q-56 -30 0 -40 Q56 -30 50 60 Z", sh)
        if kind == "fox": g += path("M-30 -40 L-44 -92 L-14 -66 L14 -66 L44 -92 L30 -40 L0 -8 Z", sh) + path("M50 40 Q110 20 96 -30 Q80 0 50 10 Z", sh)
        if kind == "ass": g += path("M-24 -40 L-30 -130 L-8 -70 L8 -70 L30 -130 L24 -40 L10 0 L-10 0 Z", sh)
        if kind == "wolf": g += path("M-30 -36 L-38 -84 L-12 -62 L50 -50 L70 -30 L20 -14 Z", sh)
        if kind == "monkey": g += circ(0, -60, 30, sh) + circ(-32, -64, 14, sh) + circ(32, -64, 14, sh) + path("M50 50 Q120 60 100 0 Q90 30 50 30 Z", sh)
        return g + '</g>'
    b += beast(250, "fox") + beast(560, "ass") + beast(900, "wolf") + beast(1230, "monkey")
    b += Ld(250, 800, 1.35, "#3a6a5a", "#6a3a22", la=(-40, -120), ra=(50, -150)) + Mn(560, 800, 1.4, "#3a3a50", "#8a8478", wide=1.3, bald=True) + Mn(900, 800, 1.45, "#22222c", "#2a2018", whisk="#2a2018", la=(-50, -120), ra=(40, -98))
    b += Ld(1230, 800, 1.3, "#7a3a5a", "#2a1c18", la=(-50, -150), ra=(40, -130), flip=-1)
    b += Mn(1470, 860, 1.5, la=(-10, -110), ra=(10, -112), flip=-1, **ALEX)
    return finish(d, b)

# 7 -- the mother's letter
def mother_letter():
    d, b = udr()
    b += rect(760, 440, 200, 210, "#3a2018") + rect(748, 428, 224, 16, "#5a3a28") + rect(770, 330, 180, 100, "#4a2c20") + "".join(rect(780 + i * 42, 344, 34, 34, "#2e1a12") for i in range(4)) + cndl(930, 428, 50, .22, 380)
    b += Mn(640, 770, 1.45, la=(-10, -206), ra=(14, -204), extra=rect(-20, -236, 40, 50, PAPER, 'transform="rotate(-4)"'), **ALEX)
    b += Ld(470, 770, 1.3, la=(-34, -112), ra=(84, -140), **AUNT)
    b += armch(1090, 750, 1.3, "#5a2a28", -1) + St(1080, 762, 1.3, flip=-1, cross=True, la=(20, -96), ra=(46, -150), **UNCLE)
    return finish(d, b)

# 8 -- aunt and nephew alone on the sofa
def aunt_nephew_sofa():
    d, b = udr()
    b += rect(1040, 130, 150, 520, "#2a1a14") + rect(1056, 150, 118, 500, "#3a2418") + circ(1070, 420, 8, "#c8a050")
    b += rtable(420, 720, 230, 120) + lamp(420, 600, .26, 520)
    b += sofa(560, 660, 420, "#2e4a5a", "#38586a") + Ld(690, 660, 1.2, la=(-30, -108), ra=(70, -120), **AUNT)
    b += St(830, 690, 1.3, la=(-30, -110), ra=(30, -70), rot=10, **ALEX)
    return finish(d, b)

# 9 -- the editor's letter read by one candle
def letter_reading():
    d, b = lodging(True)
    b += stable(700, 720, 220, 130) + cndl(700, 590, 60, .3, 420)
    b += Mn(560, 780, 1.45, la=(-10, -120), ra=(60, -170), extra=rect(44, -206, 40, 52, PAPER, 'transform="rotate(8 60 -180)"'), **ALEX)
    b += armch(1010, 780, 1.4, "#3a2a2a", -1) + St(1000, 790, 1.4, "#4a4a55", "#3a2c24", whisk="#3a2c24", flip=-1, cross=True, la=(40, -120), ra=(70, -60), extra=line(70, -60, 96, 0, "#1a1010", 6) + rect(36, -128, 30, 7, "#8a6a4a") + ell(84, -150, 14, 8, "#c8c0c0", 'opacity=".4"'))
    b += rect(140, 520, 420, 26, "#4a3022") + rect(150, 470, 400, 54, "#8a8478") + rect(140, 440, 16, 210, "#3a2418") + rect(544, 480, 16, 170, "#3a2418")
    return finish(d, b, .45)

# 10 -- Surkov the dandy
def surkov_dandy():
    d, b = room("#6a5a6a", "#74647a", "#3a2a34", 700, "#2a1a24", step=110)
    b += picture(160, 120, 260, 340, "#8a9aa0", "#c9a050") + path("M172 420 L260 300 L330 380 L408 320 L408 448 L172 448 Z", "#6a7a80") + pwindow(1180, 110, 240, 500, "#c4c0c8", "#7a3a5a")
    b += Mn(800, 880, 2.5, la=(-70, -130), ra=(74, -160), extra=rect(-12, -170, 24, 70, "#c8a050") + circ(0, -166, 8, "#e8e0f0") + "".join(rect(60 + i * 10, -196, 8, 30, PAPER, f'transform="rotate({i*12-12} 70 -170)"') for i in range(3))
            + "".join(circ(-76 + dx, -150 + dy, 9, c) for dx, dy, c in ((0, 0, RED), (-12, -8, "#e8a0b0"), (10, -10, "#f1e6cc"), (-2, -18, RED), (-16, 6, LEAF), (12, 6, LEAF))) + "".join(circ(sx, -226, 7, "#8a5a2a") for sx in (-16, -8, 0, 8, 16)), **SURKOV)
    return finish(d, b)

# 11 -- the commission by the dying fire
def fireside_commission():
    d, b = room("#3a2c2c", None, "#2a1c1a", 660, "#1a1010")
    b += fireplace(640, 400, 320, 260) + glow(800, 600, 420, .2) + ell(800, 648, 80, 16, "#0a0808") + "".join(rect(740 + i * 22, 630 - (i % 3) * 6, 18, 12, "#1a1412", f'transform="rotate({i*17} {750+i*22} 636)"') for i in range(6)) + flames(800, 650, .35)
    b += rect(700, 330, 60, 40, "#8a6a3a") + circ(730, 348, 14, "#e8dcc0") + candle(900, 366, 46)
    b += armch(470, 800, 1.5, "#4a2a26") + St(480, 812, 1.5, la=(30, -100), ra=(90, -190), **UNCLE)
    b += armch(1130, 800, 1.5, "#4a2a26", -1) + St(1120, 812, 1.5, flip=-1, la=(10, -80), ra=(40, -76), rot=-8, **ALEX)
    return finish(d, b, .5)

# 12 -- Yulia and Alexander on the sofa, Surkov ignored
def yulia_alexander_sofa():
    d, b = tsalon()
    b += pwindow(120, 90, 240, 480, "#1a2036", "#8a3a3a") + "".join(glow(x, 260, 150, .2) + candle(x, 300, 50) + rect(x - 30, 300, 60, 8, "#c9a050") for x in (560, 1380))
    b += picture(880, 120, 240, 180, "#5a5a70")
    b += sofa(760, 670, 520, "#6a2a44", "#7a3452") + Ld(900, 668, 1.2, la=(-20, -108), ra=(60, -120), **YULIA) + St(1090, 700, 1.3, flip=-1, la=(30, -110), ra=(60, -100), **ALEX)
    b += Mn(480, 790, 1.4, la=(-44, -98), ra=(40, -104), extra=rect(26, -100, 40, 36, "#14131a") + rect(18, -68, 56, 6, "#14131a") + line(-44, -98, -50, 0, "#c8a050", 5) + circ(-44, -100, 7, "#e8c050"), **SURKOV)
    b += rtable(1400, 760, 180, 110) + rect(1370, 590, 60, 60, "#8aa0b8", 'rx="14"')
    return finish(d, b, .42)

# 13 -- Surkov complains in the study
def surkov_complains():
    d, b = study(True)
    b += desk(480, 560, 520) + rect(540, 540, 130, 20, PAPER) + rect(700, 532, 110, 28, "#6a3a32") + rect(880, 520, 40, 40, "#2a2a30")
    b += armch(360, 770, 1.3, "#5a2a28") + St(370, 782, 1.35, la=(40, -120), ra=(84, -150), rot=-8, extra=line(84, -150, 110, -190, PAPER, 3), **UNCLE)
    b += Mn(1010, 800, 1.5, la=(-90, -250), ra=(96, -230), rot=4, extra=line(96, -230, 130, -300, "#c8a050", 5) + circ(132, -304, 8, "#e8c050"), **SURKOV)
    return finish(d, b)

# 14 -- cigar ash into the flower pot
def uncle_ash_flowers():
    r = R(64); d, b = udr(False)
    b += "".join(circ(r.randint(160, 400), r.randint(90, 560), 3, "#fff", 'opacity=".8"') for _ in range(40))
    b += rect(140, 590, 300, 16, "#3a2418") + "".join(rect(x, 548, 44, 44, "#8a4a32") + circ(x + 22, 524, 26, LEAF) + circ(x + 34, 508, 8, RED) + circ(x + 8, 512, 7, "#e8a0b0") for x in (170, 260, 350))
    b += Mn(520, 740, 1.45, flip=-1, la=(-20, -110), ra=(90, -150), extra=rect(88, -156, 30, 7, "#8a6a4a") + circ(122, -140, 4, "#c8c0c0"), **UNCLE)
    b += Ld(760, 760, 1.35, la=(-90, -160), ra=(30, -110), **AUNT)
    b += sofa(980, 650, 250, "#2e4a5a", "#38586a") + St(1080, 690, 1.3, flip=-1, cross=True, la=(30, -70), ra=(44, -66), rot=-8, **ALEX)
    return finish(d, b)


FILES = dict(aunt_alone_velvet=aunt_alone_velvet, friend_card_party=friend_card_party, wife_request=wife_request, reading_scraps=reading_scraps, uncle_pacing=uncle_pacing,
             fable_beasts=fable_beasts, mother_letter=mother_letter, aunt_nephew_sofa=aunt_nephew_sofa, letter_reading=letter_reading, surkov_dandy=surkov_dandy,
             fireside_commission=fireside_commission, yulia_alexander_sofa=yulia_alexander_sofa, surkov_complains=surkov_complains, uncle_ash_flowers=uncle_ash_flowers)
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
