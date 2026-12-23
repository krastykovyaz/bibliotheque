from cast import *

# ------------------------------------------------------------ local props
def poplar(x, base, h, seed=1, leaf=("#6f9a4a", "#85ae55", "#5b8640")):
    r = R(seed)
    b = rect(x - 5, base - h * .3, 10, h * .3, "#4a3a2a")
    for i in range(9):
        b += ell(x + r.uniform(-6, 6), base - h * .3 - i * h * .085, h * .06 + r.uniform(0, 8), h * .09, r.choice(leaf))
    return b

def bench(x, y, w=300, col="#8a6a44"):
    return rect(x - w / 2, y - 58, w, 14, col, 3) + rect(x - w / 2 + 14, y - 44, 12, 44, "#5a4028") + rect(x + w / 2 - 26, y - 44, 12, 44, "#5a4028")

def rifle(x, y, ang=0, s=1.0, col="#3a2a1e"):
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">' + line(0, 0, 0, -150, col, 7) + line(0, -150, 0, -170, "#9aa0a4", 3) + '</g>'

def stack(x, y, s=1.0):
    """Stacked rifles (a pyramid)."""
    b = "".join(line(0, 0, d, -120, "#3a2a1e", 6) for d in (-46, 46, 0)) + "".join(line(d, 0, 0, -138, "#3a2a1e", 6) for d in (-30, 30)) + circ(0, -140, 6, "#9aa0a4")
    return g(b, x, y, s)

def aquarium(x, y, w, h, water="#6fa8a4"):
    b = rect(x, y, w, h, "#2a1e16", 4) + rect(x + 8, y + 8, w - 16, h - 16, water, 3) + rect(x + 8, y + h * .42, w - 16, 4, "#d8f0ec", 0, op(.7))
    b += rect(x + 8, y + h - 34, w - 16, 26, "#c9ae7a")
    for i in range(3):
        b += ell(x + w * (.25 + .25 * i), y + h * (.45 + .1 * i), 14, 6, "#e8a050") + path(f"M{x+w*(.25+.25*i)+12:.0f} {y+h*(.45+.1*i):.0f} l12 -7 v14 Z", "#e8a050")
    b += path(f"M{x+30} {y+h-30} q6 -50 -4 -70 M{x+44} {y+h-30} q-8 -40 6 -60", "none", "#3c7a4a", 5)
    return b

def cage(x, y, w, h, bird="#e8c040"):
    b = rect(x, y, w, h, "none", 0, 'stroke="#3a2a1e" stroke-width="4"') + "".join(line(x + i * w / 6, y, x + i * w / 6, y + h, "#3a2a1e", 2) for i in range(1, 6))
    b += ell(x + w * .5, y + h - 30, 22, 14, bird) + circ(x + w * .62, y + h - 40, 9, bird) + line(x, y + h * .6, x + w, y + h * .6, "#3a2a1e", 4)
    b += line(x + w / 2, y, x + w / 2, y - 30, "#3a2a1e", 3)
    return b

def dane(x, y, s=1.0, flip=1):
    c = "#8a8a8e"
    b = "".join(path(f"M{a} -80 L{a} 0", "none", c, 12) for a in (-70, -50, 50, 70))
    b += path("M-90 -110 C-90 -150 60 -150 80 -126 L104 -170 L120 -176 L150 -150 L146 -132 L112 -126 L90 -90 C40 -70 -70 -70 -90 -110 Z", c) + path("M-90 -116 C-120 -110 -126 -86 -132 -70", "none", c, 9) + circ(128, -156, 4, INK)
    return g(b, x, y, s, flip)

def hen(x, y, s=1.0, flip=1, col="#a8602c"):
    b = ell(0, -22, 20, 15, col) + circ(18, -40, 8, col) + path("M24 -40 l9 3 l-9 3 Z", "#e8b040") + circ(18, -48, 4, "#c02c2c") + path("M-18 -28 l-14 -18 l8 18 Z", "#6a3a1c") + line(-3, -8, -3, 0, "#c8a040", 2) + line(5, -8, 5, 0, "#c8a040", 2)
    return g(b, x, y, s, flip)

def goose(x, y, s=1.0, flip=1):
    b = ell(0, -26, 32, 18, "#f2eee6") + path("M20 -34 C34 -50 28 -70 38 -72", "none", "#f2eee6", 9) + circ(40, -74, 7, "#f2eee6") + path("M46 -74 l12 3 l-12 4 Z", "#e8a030") + circ(40, -80, 5, "#e8a030") + path("M-30 -30 l-18 -4 l16 14 Z", "#f2eee6")
    return g(b, x, y, s, flip)

def donkey(x, y, s=1.0, flip=1):
    c = "#7a7468"
    b = "".join(line(a, -50, a, 0, c, 10) for a in (-34, -20, 26, 40))
    b += ell(0, -72, 52, 28, c) + path("M40 -84 L58 -118 L84 -108 L84 -80 L56 -66 Z", c) + path("M60 -116 l-4 -26 l12 22 Z", c) + path("M70 -112 l4 -24 l6 24 Z", c) + path("M-50 -80 q-22 14 -16 44", "none", "#4a463c", 6) + circ(76, -98, 3, INK)
    return g(b, x, y, s, flip)

def pig(x, y, s=1.0):
    b = ell(0, -34, 70, 38, "#e8a9a0") + ell(66, -30, 24, 22, "#e8a9a0") + ell(88, -26, 10, 8, "#d88a88") + path("M58 -52 l12 -18 l8 14 Z", "#d88a88") + ell(-10, -52, 40, 8, "#f6c8c0", op(.6)) + "".join(rect(a, -14, 10, 14, "#c88888") for a in (-48, -26, 24, 44))
    return g(b, x, y, s)

def tobacco_smoke(seed, n=14, y0=140, y1=560, col="#b8c4dc"):
    r = R(seed)
    return "".join(ell(r.uniform(60, 1540), r.uniform(y0, y1), r.uniform(120, 260), r.uniform(26, 56), col, op(f"{r.uniform(.07, .16):.2f}")) for _ in range(n))

def sun_shafts(xs, y0=80, col="#fff0c0", o=.16, width=140, drop=560, dx=260):
    return "".join(path(f"M{x} {y0} L{x+width} {y0} L{x+width+dx} {y0+drop} L{x+dx-40} {y0+drop} Z", col, None, 0, op(o)) for x in xs)

def sky_day(h=520):
    return vgrad(0, 0, W, h, "#8fb4d4", "#c8dcea", "#efe8d2")

def clouds(seed, n=5, y0=60, y1=260, o=.7):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(100, 1500), r.uniform(y0, y1)
        for k in range(4):
            out += ell(x + k * 46 - 70, y + r.uniform(-8, 8), r.uniform(50, 80), r.uniform(18, 28), "#fbf7ee", op(f"{o:.2f}"))
    return out

def fence_wood(y, x0=0, x1=W, h=120, col="#a89270", s=1.0):
    n = int((x1 - x0) / (28 * s))
    return rect(x0, y - h * .7, x1 - x0, 10, col) + rect(x0, y - h * .3, x1 - x0, 10, col) + "".join(rect(x0 + i * 28 * s, y - h, 18 * s, h, col, 0, op(.95)) + path(f"M{x0+i*28*s:.0f} {y-h:.0f} l{9*s:.0f} -12 l{9*s:.0f} 12 Z", col) for i in range(n))

def blossom(x, y, s=1.0, col="#f6f2ea", seed=1):
    r = R(seed)
    b = path(f"M{x} {y} q{-8*s:.0f} {-80*s:.0f} {-10*s:.0f} {-150*s:.0f}", "none", "#4a3a2c", 8 * s)
    for _ in range(18):
        b += ell(x + r.uniform(-60, 60) * s, y - r.uniform(70, 190) * s, r.uniform(22, 40) * s, r.uniform(14, 28) * s, col, op(f"{r.uniform(.8, 1):.2f}"))
    for _ in range(10):
        b += ell(x + r.uniform(-60, 60) * s, y - r.uniform(70, 190) * s, 20 * s, 12 * s, "#6f9a4a", op(.9))
    return b

def doorway(x, y, w, h, light="#ffd890"):
    return rect(x - w / 2 - 14, y - h - 14, w + 28, h + 14, "#e6dcc6") + rect(x - w / 2, y - h, w, h, "#2a2030") + vgrad(x - w / 2, y - h, w, h * .3, "#3a2c3a", "#2a2030")

def paper(x, y, s=1.0, rot=-8):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-30, -22, 60, 44, "#f6f0e0", 2) + line(-20, -8, 20, -8, "#8a7a6a", 2) + line(-20, 2, 14, 2, "#8a7a6a", 2) + line(-20, 12, 8, 12, "#8a7a6a", 2) + '</g>'

def plain_room(col="#d9d0b8", fy=650, floor="#8a6a46", seed=2, shade=0.06):
    b = rect(0, 0, W, fy, col) + rect(0, fy - 60, W, 60, "#00000014") + rect(0, fy - 66, W, 6, "#00000026")
    b += vgrad(0, fy, W, H - fy, floor, "#5a4228")
    b += "".join(line(0, fy + k * 38, W, fy + k * 38, "#00000022", 3) for k in range(1, 7))
    r = R(seed)
    for _ in range(22):
        b += ell(r.uniform(0, W), r.uniform(60, fy - 80), r.uniform(60, 190), r.uniform(8, 30), "#000", op(f"{shade:.2f}"))
    return b

def simple_window(x, y, w, h, sun=True):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#6a5a48", 3) + vgrad(x, y, w, h, "#bcd4e4", "#f4f0dc")
    b += circ(x + w * .3, y + h * .3, 4, "#fff", op(.0)) + line(x + w / 2, y, x + w / 2, y + h, "#6a5a48", 8) + line(x, y + h / 2, x + w, y + h / 2, "#6a5a48", 8) + rect(x - 20, y + h + 12, w + 40, 12, "#7a6a54")
    return b


# ------------------------------------------------------------ chapter XI
def p11a():
    b = plain_room("#dcd4be", 640, "#6e5a40", 3)
    b += simple_window(1180, 170, 230, 250)
    b += path("M1160 150 L1450 150 L1260 640 L1000 640 Z", "#f6f0d0", None, 0, op(.14))
    b += frame(160, 150, 150, 190, "#4a3a2a") + g(circ(0, 0, 4, "#fff", op(0)), 0, 0)
    # benches in a quadrangle: back row + sides seen in perspective
    b += bench(700, 470, 560) + bench(700, 560, 620)
    b += rect(380, 400, 14, 70, "#5a4028") + rect(1010, 400, 14, 70, "#5a4028")
    # soldiers on benches facing inward
    for i, x in enumerate(range(470, 960, 82)):
        b += soldier(x, 470, .62, 1 if i % 2 else -1, hat=False, hair=["#7a5a3a", "#3a2a1c", "#b89a68", "#1c1410", "#5a3a24"][i % 5])
    for i, x in enumerate(range(430, 1000, 90)):
        b += soldier(x, 560, .74, -1 if x > 700 else 1, hat=False, hair=["#3a2a1c", "#b89a68", "#7a5a3a", "#1c1410"][i % 4])
    # Arkhipov at the window
    b += soldier(1080, 640, .98, -1, hat=False, hair="#8a6a44")
    # Seroshtan pacing in the middle
    b += soldier(700, 700, 1.05, -1, hat=False, hair="#5a3a24", arm=[(30, 40), (70, 12)]) 
    b += romashov(220, 700, 1.0, 1, hat=True, arm=[(8, 70), (6, 112)])
    b += path("M300 700 L1300 700", "none", "#000", 0)
    b += glow(900, 360, 480, "#fff4d0", .22)
    return svg(b)

def p11c():
    b = sky_day(470) + clouds(11, 4, 60, 200, .8)
    b += hill(470, "#9cae84", 4, 12) + hill(500, "#b8b480", 7, 8)
    # highway with poplars
    b += path("M0 470 L1600 470 L1600 500 L0 500 Z", "#d8c9a0")
    for i, x in enumerate(range(40, 1600, 200)):
        b += poplar(x, 500, 300 - (i % 3) * 20, i + 1)
    b += rect(0, 500, W, H - 500, "#cdb98a") + vgrad(0, 500, W, H - 500, "#d4c394", "#b8a272")
    b += tufts(3, 520, 880, 40, "#8aa060")
    # distant platoons practising
    for k, (x, y) in enumerate(((330, 560), (780, 580), (1260, 570))):
        for i in range(5):
            b += soldier(x + i * 56, y, .46, 1, summer=True, hair=["#7a5a3a", "#3a2a1c", "#b89a68"][(i + k) % 3])
            b += rifle(x + i * 56 + 20, y - 70, 50, .5)
    b += sliva(980, 650, .62, -1)
    # mirror man
    b += soldier(1450, 700, .8, -1, summer=True) + rect(1370, 560, 40, 52, "#c8dce4", 2, 'stroke="#6a4a2a" stroke-width="4"')
    b += vetkin(640, 880, 1.2, 1, arm=[(10, 60), (60, 70)]) + romashov(760, 880, 1.2, -1, arm=[(14, 66), (22, 116)], arm2=[(-10, 50), (-40, 66)])
    return svg(b)

def p11e():
    b = rect(0, 0, W, H, "#241a2e") + wall("#3c3048", "#473a54", "#2a1a1e", 600)
    b += glow(800, 360, 760, "#ffb860", .42)
    b += frame(150, 130, 200, 150, "#3c3048") + frame(1240, 140, 190, 140, "#3c3048")
    b += table(820, 570, 760, 210, "#8a7a5a")
    b += rect(520, 480, 18, 90, "#2a4a3a", 4) + rect(515, 470, 28, 12, "#d8d0b0", 3)
    for x in (610, 700, 960, 1050): b += rect(x, 548, 14, 24, "#e8e6e0", 2, op(.7))
    b += lamp(1130, 570, 1.2, "#c8603c")
    b += tobacco_smoke(8, 12, 100, 520, "#c8c0d8")
    b += vetkin(720, 900, 1.6, 1, hat=False, sit=True, seat="#4a2a2a", arm=[(30, 60), (80, 70)])
    b += romashov(970, 880, 1.45, -1, hat=False, sit=True, seat="#4a2a2a", tilt=14, arm=[(20, 60), (-20, 80)], arm2=[(-8, 60), (4, 100)])
    return svg(b)

# ------------------------------------------------------------ chapter XII
def p12a():
    b = plain_room("#cfc8b0", 640, "#7a5a3a", 5)
    b += simple_window(1130, 130, 260, 300) + path("M1110 120 L1420 120 L1180 650 L840 650 Z", "#fff4c8", None, 0, op(.22)) + glow(1100, 300, 600, "#ffe8a0", .26)
    b += bed(330, 640, 1.15, "#5a4a6a", "#e8e2d4")
    b += table(950, 540, 340, 160, "#9a7a52") + rect(850, 468, 40, 54, "#b8a050", 3) + cup(1010, 540, 1.1)
    b += frame(560, 140, 120, 150, "#5a4a3a")
    b += gaynan(1460, 700, 1.15, -1, arm=[(10, 60), (14, 100)])
    b += paper(700, 700, 0)
    b += romashov(720, 790, 1.35, 1, hat=False, coat="#efe9dc", arm=[(30, 60), (80, 20)], arm2=[(14, 56), (70, 14)]) + paper(838, 520, 1.1, -14)
    b += rect(1500, 80, 90, 580, "#d0c8a8") + rect(1514, 120, 62, 540, "#2c2630")
    return svg(b)

def p12c():
    b = sky_day(560) + clouds(21, 5, 70, 260, .85)
    b += rect(0, 470, W, 130, "#d2c8a8") + hill(520, "#a8b888", 9, 10)
    b += vgrad(0, 640, W, 260, "#a8946a", "#8a7650") + ell(800, 700, 1100, 40, "#6a7a98", op(.35)) + ell(300, 790, 300, 22, "#6a7a98", op(.3))
    b += rect(0, 580, W, 14, "#c8bc98") 
    for x, s_, sd in ((140, 1.4, 1), (560, 1.2, 2), (1180, 1.5, 3), (1500, 1.1, 4)):
        b += blossom(x, 640, s_, "#f6f2ea" if sd % 2 else "#b79ad0", sd)
    b += fence_wood(660, 0, W, 130, "#b09c76")
    b += fence_wood(690, 0, 360, 90, "#c8b58a", 1.2)
    # house far
    b += house(1050, 560, .5, "#e2d8be", "#6a5a48")
    b += glow(800, 420, 800, "#fff0c0", .2)
    b += romashov(780, 880, 1.4, 1, arm=[(18, 60), (10, 20)], arm2=[(-4, 56), (6, 100)]) + paper(838, 604, .9, -5) if False else romashov(780, 880, 1.4, 1, arm=[(18, 40), (42, 8)], arm2=[(-4, 56), (6, 100)])
    b += paper(838, 598, .6, -12)
    b += ell(780, 892, 120, 12, "#000", op(.2))
    return svg(b)

def p12d():
    b = sky_day(420) + clouds(31, 4, 60, 200, .8)
    b += hill(420, "#9cb084", 6, 14)
    b += rect(0, 400, W, 500, "#a8a070") + vgrad(0, 440, W, 460, "#b8b080", "#8a8458")
    # house, low
    b += house(1150, 560, 1.0, "#e6dcc2", "#7a4a3a")
    b += rect(1120, 500, 30, 60, "#4a3024")
    # tree
    b += tree(260, 520, 360, seed=7)
    # brick path
    b += path("M520 900 L700 900 L1190 580 L1130 580 Z", "#a85a44") + path("M520 900 L700 900 L1190 580 L1130 580 Z", "none", "#7a3a2c", 3)
    for i in range(7):
        b += line(560 + i * 20 - i * 9, 900 - i * 46, 680 + i * 20 - i * 12, 900 - i * 46, "#7a3a2c", 2, op(.6))
    # animals
    b += donkey(420, 700, 1.1) + pig(1380, 760, 1.3) + rect(1250, 700, 90, 26, "#6a4a2a", 4)
    b += dane(900, 760, 1.0, -1) + dane(1000, 830, .9, 1)
    for x, y, f, c in ((300, 780, 1, "#a8602c"), (360, 830, -1, "#2a2a2a"), (1230, 640, 1, "#c88a3c"), (1290, 660, -1, "#e0b050")):
        b += hen(x, y, 1.0, f, c)
    for x in (520, 580, 640): b += goose(x, 770 + (x - 520) / 6, 1.0, 1)
    # high green railing in front, partial
    b += rect(0, 860, W, 12, "#2f5a3a") + "".join(rect(i * 34, 790, 8, 110, "#2f5a3a") for i in range(48))
    b += romashov(700, 760, .9, 1, coat="#6a6a60")
    b += soldier(1480, 650, .85, -1, hair="#4a3a28", hat=False, coat="#7a6a50") if False else ""
    # shaggy orderly in gate (left)
    b += soldier(90, 780, 1.0, 1, hair="#5a4a34", hat=False)
    return svg(b)

def p12e():
    b = plain_room("#cdbf9a", 650, "#7a5a3a", 8)
    b += simple_window(120, 140, 200, 260) + glow(220, 300, 400, "#fff0c0", .24)
    # shelves with cages
    b += rect(1180, 130, 360, 14, "#6a4a2a") + rect(1180, 300, 360, 14, "#6a4a2a") + rect(1180, 470, 360, 14, "#6a4a2a")
    b += cage(1210, 60, 110, 70) + cage(1360, 230, 110, 70, "#c8a090") + cage(1220, 400, 120, 70, "#70a8d8") + cage(1380, 400, 100, 70)
    # big aquarium centre
    b += rect(430, 520, 640, 140, "#5a4228") + aquarium(450, 380, 600, 150) + rect(430, 520, 640, 18, "#3a2a1c")
    b += aquarium(130, 500, 220, 150, "#7ab0b4") + rect(110, 650, 260, 14, "#3a2a1c")
    b += glow(750, 450, 500, "#d8f4ee", .2)
    b += brem(760, 900, 1.45, -1, hat=False, hair="#6a5a40", coat="#8a6a3a", arm=[(40, 20), (70, -30)], arm2=[(14, 56), (22, 100)]) if False else ""
    # Rafalsky: officer with glasses, leather jacket
    b += officer(740, 900, 1.5, -1, hair="#7a7468", moust="#8a8478", hat=False, coat="#7a5a34", beard=("#7a7468", 40), arm=[(20, 70), (70, 50)]) + specs(740, 900, 1.5, -1)
    b += circ(790, 590, 14, "#f6f4f0") + circ(804, 586, 5, "#f8d8d8")
    b += romashov(1060, 900, 1.35, -1, hat=False, arm=[(8, 70), (6, 112)])
    return svg(b)

def p12g():
    b = plain_room("#d8c690", 660, "#8a6a3e", 12, .09)
    b += glow(800, 400, 900, "#ffd070", .3)
    # big branching tree for birds
    b += path("M1200 700 C1190 520 1170 400 1210 260 M1200 520 C1280 460 1340 400 1420 380 M1200 420 C1130 380 1080 330 1030 270 M1210 300 C1250 220 1330 190 1410 180", "none", "#4a3220", 20)
    for x, y in ((1420, 370), (1030, 262), (1410, 172), (1260, 230)):
        b += hen(x, y + 10, .6, 1, "#c84030") + goose(x - 60, y + 60, .0, 1) if False else hen(x, y + 10, .6, 1, "#4a78b0")
    b += ell(1100, 340, 18, 14, "#8a5a38") + path("M1118 340 q40 -20 30 40 q-20 20 -30 -20", "#8a5a38")  # squirrel
    # glass cases with snakes
    for x in (110, 330):
        b += rect(x, 440, 190, 150, "#1a2a28", 4) + rect(x + 8, 448, 174, 134, "#8ab4a0", 3, op(.7)) + path(f"M{x+30} {570} q30 -30 60 0 t60 -10", "none", "#6a7a3a", 9) + rect(x - 10, 590, 210, 50, "#5a4228")
    # burrows in the corners and barrels
    b += ell(600, 650, 90, 32, "#2a1a10") + ell(600, 656, 70, 22, "#0a0604") + ell(1000, 650, 70, 28, "#2a1a10") + rect(500, 560, 80, 90, "#5a4228", 4) + rect(502, 580, 76, 8, "#2a1a10") + ell(540, 560, 40, 10, "#1a0e08")
    # kennel with wire and two glinting eyes
    b += rect(1360, 540, 190, 130, "#3a2a1c", 4) + rect(1380, 560, 150, 90, "#0a0604") + circ(1440, 600, 5, "#ffeea0") + circ(1470, 600, 5, "#ffeea0")
    b += "".join(line(1360, 540 + i * 18, 1550, 540 + i * 18, "#8a8a8a", 2) for i in range(8))
    b += rafal(500, 900) if False else officer(560, 900, 1.5, 1, hair="#7a7468", moust="#8a8478", hat=False, coat="#7a5a34", beard=("#7a7468", 40), arm=[(30, 30), (74, 20)]) + specs(560, 900, 1.5, 1)
    b += romashov(980, 900, 1.35, -1, hat=False)
    return svg(b)

def p12i():
    b = sky_day(520) + clouds(41, 4, 80, 240, .85)
    b += hill(520, "#a8b888", 5, 10) + rect(0, 520, W, 380, "#cbb98a") + vgrad(0, 540, W, 360, "#d0be90", "#a89468")
    b += house(430, 600, 1.15, "#ead9b8", "#7a4a3a") + fence_wood(640, 0, 900, 100, "#8aa070")
    b += tree(1250, 610, 400, seed=3) + poplar(1530, 600, 380, 9) + poplar(1400, 590, 340, 4)
    b += ell(800, 870, 520, 14, "#000", op(.18))
    # Vetkin with moustache embraces Romashov, then parts
    b += vetkin(780, 860, 1.5, 1, arm=[(40, 40), (90, 6)])
    b += romashov(920, 860, 1.5, -1, arm=[(8, 60), (16, 100)])
    b += glow(800, 300, 700, "#fff4d0", .2)
    return svg(b)

# ------------------------------------------------------------ chapter XIII
def p13a():
    b = vgrad(0, 0, W, 520, "#7a8ab4", "#e6b888", "#f6d090")
    b += clouds(51, 4, 100, 260, .45)
    b += hill(520, "#7a8a68", 8, 10) + rect(0, 520, W, 380, "#c4a878") + vgrad(0, 540, W, 360, "#c8aa78", "#8a7050")
    b += rect(0, 540, W, 12, "#6a5a48", 0, op(.3))
    # Nikolaev house at right with fence
    b += house(1220, 600, 1.1, "#e0d0ae", "#4a6a4a") + fence_wood(660, 700, W, 100, "#a89270")
    b += tree(1500, 640, 400, seed=5) + poplar(1020, 590, 380, 5) + poplar(420, 580, 360, 6)
    # three carriages beyond the fence + orderlies with horses
    for x in (820, 1000):
        b += rect(x - 70, 620, 150, 30, "#2a2a30", 4) + circ(x - 50, 655, 24, "none", 'stroke="#2a2a30" stroke-width="6"') + circ(x + 56, 655, 24, "none", 'stroke="#2a2a30" stroke-width="6"')
    b += horse(1360, 710, .4, -1, "#6a3c24") + horse(1450, 730, .42, -1, "#d09a40")
    b += soldier(1300, 700, .6, -1, hat=True) + soldier(1500, 710, .6, -1, hat=True)
    # Romashov in cabby's carriage
    b += horse(300, 840, .95, 1, "#4a3c34")
    b += rect(430, 640, 360, 30, "#1c1a22", 8) + path("M470 640 L470 520 Q620 440 770 520 L770 640 Z", "#1c1a22") + circ(500, 800, 54, "none", 'stroke="#1c1a22" stroke-width="10"') + circ(730, 800, 54, "none", 'stroke="#1c1a22" stroke-width="10"') + line(450, 700, 780, 700, "#3a3038", 14)
    b += romashov(640, 770, 1.05, 1, sit=True, seat="#3a3038") if False else romashov(620, 690, 1.0, 1)
    b += soldier(800, 640, .0) if False else man(380, 730, .9, 1, coat="#3a4a6a", style="short", hair="#241c18", beard=("#241c18", 36), sit=True, seat="#3a3038")
    b += glow(1100, 500, 600, "#ffcc80", .25)
    return svg(b)

def p13b():
    b = rect(0, 0, W, 560, "#d8c9a4") + vgrad(0, 0, W, 560, "#e8d6ac", "#d0bd92")
    b += rect(0, 560, W, 340, "#9a8458") + vgrad(0, 580, W, 320, "#b8a070", "#7a6444")
    # wall boards
    b += "".join(rect(x, 0, 6, 560, "#00000012") for x in range(0, W, 60))
    b += rect(560, 80, 520, 480, "#e6dcc6") + rect(600, 120, 440, 440, "#1e1624") + vgrad(600, 120, 440, 240, "#2a2030", "#4a3a3a") + rect(600, 380, 440, 180, "#3a2a30", 0, op(.6))
    b += rect(540, 560, 560, 22, "#bdb090") + rect(520, 580, 600, 20, "#a89870")
    b += glow(820, 520, 520, "#ffd890", .5) + path("M620 560 L1020 560 L1190 900 L420 900 Z", "#ffe2a0", None, 0, op(.32))
    # climbing plant / vines
    b += tree(260, 600, 360, seed=2) + blossom(1380, 640, 1.5, "#b79ad0", 8)
    b += shurochka(770, 600, 1.35, 1, dress="#f2eee6", arm=[(30, 60), (70, 50)], arm2=[(10, 56), (50, 90)])
    b += romashov(900, 900, 1.5, -1, arm=[(30, 60), (-10, 60)], arm2=[(12, 60), (-8, 94)]) if False else ""
    b += romashov(1000, 900, 1.4, -1, arm=[(10, 50), (-70, 50)])
    b += shurochka(700, 900, 1.45, 1, dress="#f4f0ea", arm=[(30, 40), (110, 50)], arm2=[(10, 56), (50, 70)])
    # red flowers
    b += circ(726, 780, 6, "#c02c32") + circ(742, 788, 6, "#c02c32") + circ(742, 450, 0, "#c02c32")
    b += rect(1050, 800, 36, 26, "#d8c0a0", 3)
    return svg(b)

def p13c():
    b = plain_room("#cfd0d8", 650, "#8a6a46", 14, .05)
    b += simple_window(160, 100, 220, 330) + simple_window(560, 100, 220, 330) + simple_window(960, 100, 220, 330)
    b += sun_shafts((140, 540, 940), 120, "#fff2c0", .2, 150, 540, 220)
    b += tobacco_smoke(9, 18, 100, 560, "#a8b8e0")
    b += sofa(1280, 690, 400, "#5a3a4a")
    b += lady(1190, 650, 1.05, 1, dress="#c8d8e4", sit=True) if False else ""
    for i, (x, d) in enumerate(((1160, "#e8e4dc"), (1230, "#d4d4e4"), (1360, "#e6e2da"))):
        b += woman(x, 660, 1.0, -1, dress=d, hair=["#241a18", "#4a3224", "#241a18"][i], sit=True) if False else lady(x, 700 + i * 4, 1.0, -1, hair=["#241a18", "#4a3224", "#1c1414"][i], dress=["#f0ece4", "#f0ece4", "#8a9ab8"][i])
    b += "".join(path(f"M{x-18} {y-148} l14 6 l-6 14 z", "#4a8a50") for x, y in ((1172, 700), (1242, 704)))
    b += officer(250, 760, 1.2, 1, hair="#4a3624", moust="#4a3624") + officer(430, 780, 1.2, -1, hair="#241a14", moust="#241a14", arm=[(30, 40), (66, 10)]) + officer(560, 780, 1.15, 1, hair="#8a7a50", moust="#8a7a50", arm2=[(10, 40), (50, 30)])
    b += officer(700, 800, 1.2, -1, hair="#6a5a38", moust="#c8b890") + officer(860, 790, 1.2, 1, hair="#1c1410") 
    b += officer(1010, 820, 1.15, -1, hair="#3a2a1c", moust="#3a2a1c", sit=True, seat="#6a4a44", tall=1.0, coat="#3c4a40") if False else ""
    b += romashov(760, 900, 1.3, 1) if False else ""
    b += glow(800, 480, 700, "#fff2c8", .18)
    return svg(b)

def p13e():
    b = vgrad(0, 0, W, 520, "#6a7aa8", "#e8a878", "#f6c880")
    b += clouds(61, 4, 100, 240, .4)
    b += hill(520, "#6a7a60", 8, 10) + rect(0, 520, W, 380, "#b89c6c") + vgrad(0, 540, W, 360, "#c0a470", "#7a6240")
    b += house(1130, 590, 1.3, "#e0d0ae", "#4a6a4a") + rect(960, 540, 340, 20, "#c8b890") + rect(1000, 560, 260, 20, "#b8a880")
    b += poplar(330, 560, 400, 7) + poplar(180, 560, 360, 8) + tree(1540, 600, 380, seed=9)
    b += glow(500, 560, 700, "#ffb868", .28)
    # phaetons
    for x, f in ((470, 1), (1240, -1)):
        b += rect(x - 120, 700, 240, 30, "#201a26", 6) + path(f"M{x-100} 700 Q{x} 590 {x+100} 700 Z", "#2a2230") + circ(x - 80, 800, 46, "none", 'stroke="#201a26" stroke-width="9"') + circ(x + 80, 800, 46, "none", 'stroke="#201a26" stroke-width="9"') + line(x - 100, 720, x + 100, 720, "#4a3a44", 8)
    b += horse(210, 790, .9, 1, "#d09a40") + horse(1500, 780, .75, -1, "#6a3c24")
    # ladies in hats with parasols
    for x, y, f, d in ((620, 760, -1, "#f0ece4"), (740, 790, 1, "#c8a0b8"), (900, 770, -1, "#f0ece4")):
        b += lady(x, y, 1.1, f, dress=d, hair="#3a2a22")
        b += path(f"M{x-40} {y-340} Q{x+10} {y-410} {x+60} {y-340} Z", "#e8d8b8") + line(x + 10, y - 360, x + 6, y - 200, "#6a4a2a", 3)
    # officers mounting; clowning on old brown gelding
    b += horse(1010, 780, .9, -1, "#6a3c24") + officer(1010, 650, 1.0, 1, hair="#8a6a3a", moust="#8a6a3a", sit=True) if False else ""
    b += officer(1330, 860, 1.25, -1, hair="#6a5a3a", moust="#6a5a3a", arm=[(30, 20), (70, -20)])
    b += romashov(700, 900, 1.3, 1, arm=[(10, 60), (6, 100)])
    b += officer(1080, 880, 1.2, -1, hair="#1c1410", moust="#1c1410")
    return svg(b)

PIC = {
    "11a_company_school_classroom": p11a,
    "11c_rifle_drill_yard": p11c,
    "11e_club_and_bed": p11e,
    "12a_letter_in_romashovs_room": p12a,
    "12c_rafalsky_and_the_street": p12c,
    "12d_brems_yard": p12d,
    "12e_conversation_about_animals": p12e,
    "12g_the_menagerie_rooms": p12g,
    "12i_street_with_vetkin": p12i,
    "13a_road_to_house": p13a,
    "13b_front_door": p13b,
    "13c_drawing_room_guests": p13c,
    "13e_carriages_leaving": p13e,
}
ALIAS = {
    "11b_second_platoon_lesson": "11a_company_school_classroom",
    "11d_resting_company_and_rifle_drill": "11c_rifle_drill_yard",
    "12b_borrowing_money_reckoning": "12a_letter_in_romashovs_room",
    "12f_dogs_and_their_language": "12e_conversation_about_animals",
    "12h_the_clever_pigs": "12g_the_menagerie_rooms",
    "13d_nikolaev_greets": "13c_drawing_room_guests",
}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items(): open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())
