"""Pictures of In Paris (XVII), Galya Ganskaya (XVIII) and Heinrich (XIX)."""
import math
from cast import *

# ------------------------------------------------------------------ shared helpers
def hat(x, y, s=1.0, flip=1, kind="fedora", col="#7a7a74", ox=6, oy=-302):
    """a hat on the head of man(): head centre at (ox, oy) in local coordinates."""
    if kind == "top":
        b = ell(ox, oy - 26, 36, 7, "#0c0a10") + rect(ox - 25, oy - 82, 50, 58, "#0c0a10", 6) + rect(ox - 25, oy - 38, 50, 8, "#2a2a30")
    elif kind == "cap":
        b = path(f"M{ox-30} {oy-22} C{ox-30} {oy-58} {ox+24} {oy-62} {ox+34} {oy-22} L{ox+54} {oy-18} L{ox+30} {oy-14} L{ox-30} {oy-14} Z", col)
    elif kind == "astrakhan":
        b = ell(ox, oy - 34, 30, 22, col) + rect(ox - 30, oy - 30, 60, 12, col, 5)
    else:
        b = ell(ox, oy - 24, 40, 8, col) + path(f"M{ox-26} {oy-24} C{ox-26} {oy-62} {ox+26} {oy-62} {ox+26} {oy-24} Z", col) + rect(ox - 26, oy - 34, 52, 8, "#00000055")
    return g(b, x, y, s, flip)


def sil(x, y, s=1.0, col="#1a1822", kind="coat", hatc=None, flip=1):
    """crowd silhouette"""
    if kind == "woman":
        b = path("M-18 -128 C-30 -70 -48 -30 -52 0 L52 0 C46 -30 30 -70 18 -128 Z", col)
    else:
        b = path("M-20 -128 C-30 -80 -30 -30 -26 0 L26 0 C30 -30 30 -80 20 -128 Z", col)
    b += circ(0, -148, 15, col)
    if hatc:
        b += ell(0, -160, 24, 5, hatc) + rect(-14, -180, 28, 22, hatc, 4) if kind != "woman" else ell(0, -160, 26, 9, hatc)
    return g(b, x, y, s, flip)


def umbrella(x, y, r, col="#1a1822", tilt=0):
    return g(path(f"M{-r} 0 C{-r} {-r*.9:.0f} {r} {-r*.9:.0f} {r} 0 Q{r*.5:.0f} {-r*.18:.0f} 0 0 Q{-r*.5:.0f} {-r*.18:.0f} {-r} 0 Z", col) + line(0, 0, 0, r * 1.3, "#2a2a2e", 4), x, y, 1.0, 1, f'transform-origin="{x} {y}" ')


def gaslamp(x, y, h, glowc="#ffd68a", r=260, o=.7):
    return glow(x, y - h, r, glowc, o) + rect(x - 5, y - h, 10, h, "#1c1c22") + rect(x - 14, y - 10, 28, 10, "#1c1c22") + \
        path(f"M{x-16} {y-h-6} L{x+16} {y-h-6} L{x+11} {y-h-44} L{x-11} {y-h-44} Z", glowc) + path(f"M{x-20} {y-h-44} L{x+20} {y-h-44} L{x} {y-h-58} Z", "#1c1c22")


def facade(x, y, w, h, col, win="#2a2a36", rows=4, cols=5, lit=0.0, seed=1, shut=None, ledge="#00000030"):
    r = R(seed)
    b = rect(x, y, w, h, col) + rect(x, y, w, 10, "#00000030")
    ch, cw = h / rows, w / cols
    for i in range(rows):
        b += rect(x, y + i * ch + ch - 8, w, 8, ledge)
        for j in range(cols):
            wx, wy = x + j * cw + cw * .26, y + i * ch + ch * .2
            c = "#ffc873" if r.random() < lit else win
            b += rect(wx, wy, cw * .48, ch * .58, c, 2)
            if c != win:
                b += glow(wx + cw * .24, wy + ch * .3, cw * .7, "#ffc873", .35)
            b += line(wx + cw * .24, wy, wx + cw * .24, wy + ch * .58, "#00000066", 2)
            if shut:
                b += rect(wx - cw * .13, wy, cw * .12, ch * .58, shut) + rect(wx + cw * .49, wy, cw * .12, ch * .58, shut)
    return b


def front_girl(x, y, s=1.0, dress="#d8d4cc", hair="#e0b060", hatk=None, coat=False, laugh=False, muff=None, hem=70, arms="down", curls=False, collar="#efe9dc", skirt_len=0):
    """a woman seen from the front, feet at (x, y)"""
    b = ""
    top = -250
    b += path(f"M-20 {top+30} C-28 {top+90} -26 -150 -24 -140 C-50 -90 {-hem} -30 {-hem-6} 0 L{hem+6} 0 C{hem} -30 50 -90 24 -140 C26 -150 28 {top+90} 20 {top+30} Z", dress)
    b += path(f"M-22 {top+34} C-30 {top+90} -22 -170 -20 -150 L20 -150 C22 -170 30 {top+90} 22 {top+34} Z", dress)
    if hair and curls:
        b += path("M-26 -258 C-40 -222 -34 -196 -24 -190 L-14 -250 Z", hair) + path("M26 -258 C40 -222 34 -196 24 -190 L14 -250 Z", hair)
    b += rect(-8, top + 16, 16, 22, SKIN2)
    b += path(f"M-12 {top+32} Q0 {top+52} 12 {top+32}", "none", collar, 8)
    # arms
    if arms == "down":
        b += path(f"M-22 {top+40} Q-36 -190 -30 -140", "none", dress, 15) + path(f"M22 {top+40} Q36 -190 30 -140", "none", dress, 15) + circ(-30, -134, 8, SKIN) + circ(30, -134, 8, SKIN)
    if muff:
        b += ell(0, -170, 42, 24, muff) + ell(0, -170, 42, 24, "none", 'stroke="#00000040" stroke-width="3"')
    # head
    b += ell(0, -282, 22, 27, SKIN)
    if hair:
        b += path("M-24 -276 C-30 -322 28 -322 24 -276 C16 -300 -10 -304 -24 -276 Z", hair)
        if curls:
            b += circ(-22, -262, 8, hair) + circ(22, -262, 8, hair)
    b += circ(-8, -284, 2.4, INK) + circ(8, -284, 2.4, INK)
    b += (path("M-8 -270 Q0 -258 8 -270 Z", "#8a2a2a") if laugh else path("M-6 -271 Q0 -266 6 -271", "none", "#8a2a2a", 2.5))
    if hatk == "straw":
        b += ell(0, -300, 52, 12, "#d8b868") + path("M-28 -300 C-28 -336 28 -336 28 -300 Z", "#d8b868") + rect(-28, -308, 56, 7, "#7a3a3a")
    elif hatk == "beret":
        b += ell(2, -308, 36, 15, "#15121a") + ell(0, -300, 26, 8, "#15121a")
    return g(b, x, y, s)


def tprint(x, y, txt, size, col, e=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-family="Georgia,serif" fill="{col}" {e}>{txt}</text>'

def stars_(seed, n, y1, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2), "#f4efe2", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))

def wet_street(y, col="#2a2a38", glowx=(), gc="#ffc873", seed=5):
    """a wet road with reflections of lights in x positions"""
    b = vgrad(0, y, W, H - y, col, "#101018")
    for gx in glowx:
        for k in range(7):
            b += rect(gx - 40 + k * 4, y + 10 + k * 34, 80 - k * 8, 8, gc, 3, op(f"{.35 - k*.04:.2f}"))
    return b

PICS = {}
FX = {}

# ================================================================== XVII  In Paris
def p17a():
    b = rect(0, 0, W, H, "#cfc6a8")
    b += vgrad(0, 0, W, 190, "#e4dcc0", "#cbbf9c")
    # ceiling lamps
    for lx in range(140, W, 280):
        b += glow(lx, 150, 190, "#fff0c0", .55) + ell(lx, 150, 34, 14, "#fff6d8")
    # advertising strip
    for i in range(12):
        b += rect(30 + i * 134, 210, 112, 70, ["#b8452e", "#2f5d7a", "#d6a640", "#4f7a4a"][i % 4], 3) + rect(40 + i * 134, 222, 60, 8, "#f4efe2", 2) + rect(40 + i * 134, 240, 40, 6, "#f4efe2", 2)
    # window band with dark tunnel
    b += rect(0, 300, W, 330, "#4a3a2a")
    for k in range(3):
        wx = 90 + k * 520
        b += vgrad(wx, 330, 440, 270, "#07080e", "#171a26")
        for j in range(9):   # tunnel lamps streaking by
            b += rect(wx + 20 + j * 48, 420 + (j % 3) * 30, 34, 4, "#ffd890", 2, op(".6"))
        b += path(f"M{wx} 600 L{wx+440} 600 L{wx+440} 560 Q{wx+220} 520 {wx} 560 Z", "#0e1018")
        # reflections of carriage lamps
        b += ell(wx + 120, 372, 22, 10, "#fff2c8", op(".55")) + ell(wx + 330, 372, 22, 10, "#fff2c8", op(".5")) + rect(wx, 330, 440, 270, "#9ab0c8", 0, op(".07"))
    for wx in (60, 560, 1080, 1560):
        b += rect(wx, 300, 24, 330, "#6a5338")
    # bench
    b += rect(0, 630, W, 36, "#6a4a2c") + rect(0, 666, W, 90, "#58391f") + "".join(line(0, 676 + i * 18, W, 676 + i * 18, "#3a2412", 3) for i in range(4))
    # floor
    b += vgrad(0, 756, W, 144, "#4a4036", "#241e1a") + "".join(line(0, 780 + i * 30, W, 780 + i * 30, "#00000050", 3) for i in range(4))
    # seated passengers (backs) on far bench
    b += sil(1130, 700, 1.7, "#3a3040", "coat", "#22202a") + sil(1280, 700, 1.7, "#5a3a3a", "woman", "#2a2a3a") + sil(160, 700, 1.7, "#34402e", "coat", "#403428")
    # pole + straps
    b += rect(930, 190, 12, 690, "#c8c6c0") + rect(934, 190, 4, 690, "#f4f2ec")
    # the man
    cx = 700
    b += man(cx, 900, 2.0, 1, coat="#8a8a76", trousers="#5e5d52", hair="#9a5a3a", arm=[(30, 40), (92, -30)], arm2=[(-8, 62), (4, 112)])
    b += g(path("M-44 -120 L46 -120 C60 -60 62 -20 66 20 L-60 20 C-56 -30 -50 -80 -44 -120 Z", "#8a8a76") + path("M-44 -120 L46 -120 L40 -96 L-40 -96 Z", "#78786a"), cx, 900 - 50, 2.0)
    b += hat(cx, 900, 2.0, 1, "fedora", "#8c8c88")
    b += glow(cx + 130, 540, 260, "#fff2c8", .18)
    return b
PICS["17a_man_in_the_metro"] = p17a


def p17c():
    b = rect(0, 0, W, 640, "#6a5a3c") + "".join(rect(x, 0, 6, 640, "#5a4a30", 0, op(".6")) for x in range(0, W, 60))
    b += rect(0, 470, W, 14, "#3a2a1c") + rect(0, 484, W, 160, "#4a3624")
    b += vgrad(0, 640, W, 260, "#3a2a20", "#150f0c") + "".join(line(0, 670 + i * 40, W, 670 + i * 40, "#00000040", 3) for i in range(6))
    # window at left: night, shop glow
    b += rect(60, 110, 360, 300, "#1a1612", 4) + vgrad(76, 126, 328, 268, "#16202e", "#2a3040") + line(240, 126, 240, 394, "#1a1612", 10)
    b += glow(160, 340, 140, "#ffc873", .35) + rect(76, 340, 328, 54, "#241c16", 0, op(".6"))
    for i in range(6):
        b += rect(100 + i * 30, 300, 14, 40, ["#c85a6a", "#d8b84a"][i % 2], 3)
    # coat-rack with hat and coat
    b += rect(1396, 150, 10, 500, "#2a1a10") + "".join(path(f"M1401 {170+k*0} q{d*38} -30 {d*52} -64", "none", "#2a1a10", 7) for k, d in ((0, -1), (0, 1))) + ell(1401, 650, 50, 10, "#2a1a10")
    b += path("M1356 200 C1330 300 1350 420 1346 520 L1456 520 C1452 420 1470 300 1446 200 Z", "#8c8c84") + ell(1356, 190, 34, 8, "#7a7a76") + path("M1332 190 C1332 150 1384 150 1384 190 Z", "#7a7a76")
    # lamp on wall
    b += glow(700, 160, 380, "#ffc873", .45) + path("M672 130 L728 130 L744 180 L656 180 Z", "#c8803c") + ell(700, 182, 40, 7, "#ffe8a8")
    # tables with white paper
    for tx, ty, sc in ((260, 640, 1.0), (760, 600, .85), (1330, 700, .9)):
        b += g(rect(-100, -70, 200, 14, "#f2ecdc") + path("M-100 -56 L100 -56 L116 20 L-116 20 Z", "#e8e0cc") + rect(-70, 20, 14, 90, "#2a1a10") + rect(56, 20, 14, 90, "#2a1a10") + rect(-92, -84, 28, 14, "#cfd6e4", 3) + circ(40, -80, 11, "#f8f6ee"), tx, ty, sc)
    # man at far corner table
    b += man(1040, 700, 1.1, -1, coat="#3a3a42", hair="#b8b4ac", sit=True, seat="#4a3220", tilt=-6, arm=[(28, 50), (60, 36)], arm2=[(-4, 60), (30, 70)])
    b += g(rect(-100, -70, 200, 14, "#f2ecdc") + path("M-100 -56 L-100 -56 L100 -56 L116 20 L-116 20 Z", "#e8e0cc") + rect(-70, 20, 14, 90, "#2a1a10") + rect(56, 20, 14, 90, "#2a1a10") + rect(-20, -84, 30, 14, "#f8f6ee", 3), 1040, 700, 1.15)
    # Olga in the foreground
    ox, oy = 560, 900
    b += woman(ox, oy, 1.7, 1, dress="#16141a", hair="#15101a", style="bun", arm=[(14, 60), (34, 96)], arm2=[(-4, 60), (18, 74)], tilt=-3)
    b += g(path("M-22 -154 L24 -154 L44 -50 L-46 -50 Z", "#f1ece0") + path("M-18 -154 L-4 -204 L14 -204 L22 -154 Z", "#f1ece0") + path("M-44 -80 L46 -80", "none", "#c8bca4", 3), ox, oy, 1.7)
    b += g(rect(24, 118, 28, 36, "#f6f2e6", 2) + rect(30, 126, 16, 3, "#6a5a4a") + rect(30, 134, 16, 3, "#6a5a4a"), ox + 0, oy - 270, 1.7)
    b += glow(ox + 100, oy - 330, 200, "#fff0c0", .15)
    return b
PICS["17c_the_restaurant_second_evening"] = p17c


def p17d():
    b = vgrad(0, 0, W, 560, "#2a1e3a", "#8a3a3e")
    b += glow(900, 420, 700, "#d85a46", .35) + glow(300, 380, 380, "#e07a50", .22)
    # Arc silhouette far left
    b += rect(70, 230, 280, 220, "#2a1c2c") + rect(110, 300, 60, 150, "#3a2434") + rect(250, 300, 60, 150, "#3a2434") + rect(60, 214, 300, 22, "#241824")
    # buildings both sides
    b += facade(1020, 140, 580, 520, "#4a3a44", "#2a2230", 5, 6, .35, 4) + facade(-40, 260, 150, 380, "#4a3a44", "#2a2230", 4, 2, .3, 8)
    b += rect(1020, 130, 580, 14, "#2a1c26")
    # ground and wet street
    b += rect(0, 640, W, 260, "#26222e") + wet_street(700, "#2e2a3a", (260, 700, 1180), "#e88a6a")
    # steps down into the Metro (left centre)
    b += path("M420 640 L980 640 L1060 760 L360 760 Z", "#3a3238")
    for i in range(7):
        b += rect(430 - i * 10, 646 + i * 18, 540 + i * 24, 8, "#554a52")
    b += rect(430, 540, 10, 130, "#1a1a20") + rect(960, 540, 10, 130, "#1a1a20") + line(436, 546, 966, 546, "#1a1a20", 7)
    b += rect(560, 470, 280, 56, "#2a6a4a", 4) + tprint(588, 510, "METROPOLITAIN", 28, "#f4efe2", 'letter-spacing="2"') 
    b += glow(700, 498, 220, "#7ad8a8", .3)
    # crowd climbing, umbrellas
    cols = ["#1c1a22", "#2c2a38", "#3a2a34", "#242a34"]
    for i, (px, py) in enumerate([(470, 700), (540, 680), (610, 700), (700, 675), (780, 700), (860, 678), (930, 700), (590, 740), (820, 745)]):
        sc = .9 + (py - 675) / 220
        b += sil(px, py + 40, sc, cols[i % 4], "woman" if i % 3 == 0 else "coat", "#15141a" if i % 2 else None)
        if i % 2 == 0:
            b += g(path("M-46 0 C-44 -34 44 -34 46 0 Q22 -8 0 0 Q-22 -8 -46 0 Z", ["#1a1a22", "#6a2a3a", "#2a3a5a"][i % 3]) + line(0, 0, 0, 20, "#222", 3), px, py - 130 * sc, sc * 1.5)
    # taxi at the kerb (right)
    b += g(path("M-170 0 L-170 -60 L-140 -70 L-100 -130 L60 -130 L100 -80 L170 -70 L170 0 Z", "#1c2638") + path("M-92 -122 L52 -122 L86 -78 L-130 -78 Z", "#7a8aa0", e=op(".7")) + ell(-110, 2, 34, 34, "#0e0e12") + ell(110, 2, 34, 34, "#0e0e12") + circ(-110, 2, 14, "#6a6a70") + circ(110, 2, 14, "#6a6a70") + circ(166, -42, 12, "#ffe8a0") + glow(180, -42, 100, "#ffe8a0", .6), 1300, 820, 1.25)
    b += glow(1500, 780, 300, "#ffe8a0", .25)
    b += gaslamp(330, 760, 330, "#ffb878", 340, .6) + gaslamp(1180, 700, 280, "#ffb878", 300, .5)
    return b + rain(7, 330, .45, "#d8c8d8")
PICS["17d_etoile_in_the_rain"] = p17d
FX["17d_etoile_in_the_rain"] = "rain"


def p17e():
    b = rect(0, 0, W, H, "#0c0e18")
    b += vgrad(0, 0, W, H, "#0a0c16", "#1a1420")
    # beam of smoky light from the upper left behind the viewer across to the screen
    b += path("M-60 40 L1000 270 L1130 420 L-60 150 Z", "#9ab8e8", e=op(".16")) + path("M-60 70 L1000 290 L1080 380 L-60 130 Z", "#c8dcf8", e=op(".12"))
    # screen far away
    b += rect(940, 250, 420, 250, "#1a1a20") + vgrad(950, 260, 400, 230, "#f4f6fa", "#b8c0cc") + glow(1150, 375, 400, "#d8e4f8", .35)
    # screen figures (tiny silhouettes)
    b += sil(1100, 480, .9, "#383844", "coat") + sil(1190, 480, .85, "#4a4a58", "woman")
    # smoke wisps
    for i in range(7):
        b += ell(300 + i * 120, 230 + (i % 3) * 40, 150, 24, "#a8c0e8", op(".05"))
    # balcony rail and rows of seats
    b += rect(0, 560, W, 20, "#3a1a22") + rect(0, 580, W, 320, "#2a0f16")
    for i in range(8):
        b += path(f"M{i*220-20} 640 C{i*220-20} 590 {i*220+180} 590 {i*220+180} 640 L{i*220+180} 760 L{i*220-20} 760 Z", "#4a1a24") 
    # the two figures from behind
    b += g(head(0, 0, "#9a8a7a", "back") + path("M-58 52 C-80 120 -78 230 -70 300 L70 300 C78 230 80 120 58 52 C30 40 -30 40 -58 52 Z", "#2a2a36"), 600, 560, 1.55)
    b += g(head(0, 0, "#15101a", "back") + path("M-50 52 C-66 120 -64 230 -58 300 L58 300 C64 230 66 120 50 52 C26 40 -26 40 -50 52 Z", "#2a2234"), 800, 556, 1.45)
    # seat backs in front of them
    b += path("M440 790 C440 700 690 690 700 790 Z", "#5a2030") + path("M720 790 C720 700 940 700 950 790 Z", "#5a2030")
    # armrest and joined hands
    b += rect(660, 716, 60, 20, "#6a3a24", 6) + ell(690, 714, 20, 9, SKIN) + ell(702, 712, 14, 8, SKIN2) + glow(690, 712, 90, "#c8dcf8", .35)
    # rim light on hair
    b += ell(600, 462, 20, 6, "#c8dcf8", op(".4")) + ell(800, 476, 18, 6, "#c8dcf8", op(".4"))
    return b
PICS["17e_hands_in_the_cinema"] = p17e


def p17g():
    b = vgrad(0, 0, W, 900, "#10131e", "#262230")
    b += stars_(3, 20, 160, .4)
    # tall house
    b += rect(420, 20, 760, 800, "#4a4648") + "".join(rect(420 + k * 190, 20, 4, 800, "#00000040") for k in range(5))
    for r_ in range(5):
        for c in range(4):
            lit = (r_ + c) % 3 == 0
            wx, wy = 470 + c * 190, 60 + r_ * 130
            b += rect(wx, wy, 90, 90, "#e8b868" if lit else "#1c1a24", 3) + line(wx + 45, wy, wx + 45, wy + 90, "#2a2630", 4)
            if lit:
                b += glow(wx + 45, wy + 45, 130, "#ffc873", .25)
    b += rect(420, 20, 760, 10, "#2a2628")
    # lit doorway with glass and lift cage
    b += rect(690, 460, 220, 360, "#3a2a22") + rect(706, 476, 188, 344, "#f4d890") + glow(800, 650, 360, "#ffd890", .55)
    b += rect(722, 492, 156, 328, "#e8c070") + "".join(line(722 + i * 26, 492, 722 + i * 26, 820, "#2a2420", 4) for i in range(7)) + "".join(line(722, 492 + i * 34, 878, 492 + i * 34, "#2a2420", 4) for i in range(10))
    b += rect(752, 560, 96, 130, "#6a4a30", 3) + rect(764, 574, 72, 70, "#f6e4a8") + line(800, 692, 800, 492, "#1c1816", 3)
    b += rect(680, 450, 240, 14, "#2a2220") + path("M668 460 L932 460 L912 430 L688 430 Z", "#3a2a22")
    # pavement and wet cobbles
    b += rect(0, 820, W, 80, "#2a2830") + vgrad(0, 830, W, 70, "#34303a", "#16141a")
    b += rect(740, 826, 120, 70, "#e8c070", 0, op(".4"))
    for k in range(10):
        b += rect(700 + k * 6, 836 + k * 7, 200 - k * 12, 6, "#ffd890", 2, op(f"{.28 - k*.02:.2f}"))
    # gas lamp left with rain in its light
    b += gaslamp(300, 830, 520, "#ffd070", 420, .8)
    b += path("M298 306 L226 330 L370 330 Z", "#ffd070", e=op(".14"))
    # zinc bin
    b += g(path("M-44 0 L-40 -110 L40 -110 L44 0 Z", "#8a949c") + ell(0, -110, 40, 10, "#b8c0c8") + ell(0, -118, 44, 9, "#7a848c") + "".join(line(-30 + i * 20, -100, -34 + i * 20, -6, "#6a747c", 2) for i in range(4)) + glow(0, -110, 80, "#ffd070", .4), 480, 860, 1.2)
    b += ell(480, 880, 80, 10, "#ffd890", op(".18"))
    # right: a dim street lamp far
    b += gaslamp(1400, 840, 400, "#d8a860", 300, .45)
    return b + rain(11, 380, .5, "#e8eef6")
PICS["17g_the_flat_at_night"] = p17g
FX["17g_the_flat_at_night"] = "rain"


def p17h():
    b = rect(0, 0, W, 720, "#c8b898") + "".join(rect(x, 0, 10, 720, "#b8a888", 0, op(".6")) for x in range(40, W, 110))
    b += rect(0, 640, W, 90, "#8a7456") + rect(0, 720, W, 180, "#6a4a30")
    for i in range(14):
        b += line(i * 120 - 100, 900, i * 80 + 300, 730, "#00000030", 3)
    # light falling across the floor from a window at the left (a pale parallelogram)
    b += path("M-40 900 L700 900 L1140 740 L420 740 Z", "#ffe8b0", e=op(".42")) + path("M-40 900 L420 900 L760 770 L380 770 Z", "#fff4d0", e=op(".25"))
    # closet door frame (open)
    b += rect(520, 40, 640, 740, "#3a2a1e") + rect(548, 68, 584, 700, "#5c4a38")
    b += rect(548, 68, 584, 700, "#000", 0, op(".28"))
    b += rect(548, 150, 584, 12, "#2a1c12") + rect(548, 150, 584, 12, "#fff", 0, op(".05"))
    # hat shelf with a box
    b += rect(548, 200, 584, 14, "#8a6a44") + g(rect(0, 0, 140, 60, "#7a8a9a", 4) + rect(0, 0, 140, 10, "#5a6a7a", 3), 590, 140, 1.0) + ell(980, 190, 60, 10, "#4a4a50") + path("M936 190 C936 150 1024 150 1024 190 Z", "#4a4a50")
    # rail + hanger
    b += line(560, 238, 1120, 238, "#c0a060", 8)
    b += path("M840 238 L840 262 Q840 270 852 268", "none", "#b09050", 4) + path("M840 270 L780 306 L900 306 Z", "none", "#b09050", 4)
    # the coat: grey, red lining visible at open front
    b += path("M780 296 C730 330 700 380 690 470 L680 740 L810 750 L840 330 Z", "#8c8c88")
    b += path("M900 296 C950 330 980 380 990 470 L1000 740 L870 750 L840 330 Z", "#9a9a94")
    b += path("M840 330 L810 750 L870 750 Z", "#a02a2e") + path("M840 330 L826 560 L852 560 Z", "#c2403a", e=op(".8"))
    b += path("M780 296 L840 330 L830 400 L760 330 Z", "#7c7c78") + path("M900 296 L840 330 L850 400 L920 330 Z", "#8a8a84")
    b += "".join(circ(820, 440 + i * 70, 7, "#4a4a46") for i in range(4))
    b += path("M690 470 L680 740 L720 744 L730 480 Z", "#fff", e=op(".12"))
    b += path("M1000 740 L1070 600 L1100 480 L1020 520 Z", "#fff", e=op(".0"))
    # a shoe pair and a scarf shadow
    b += ell(660, 786, 56, 10, "#000", op(".25")) + ell(1010, 786, 56, 10, "#000", op(".25"))
    # sunlit spot edge on the coat
    b += path("M690 470 L750 340 L780 296 L800 330 L760 470 L750 740 L690 740 Z", "#fff0c8", e=op(".18"))
    # dust motes
    r = R(4)
    b += "".join(circ(r.uniform(100, 900), r.uniform(560, 860), r.uniform(1.5, 3.5), "#fff6d8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(30))
    return b
PICS["17h_the_grey_coat"] = p17h


# ================================================================== XVIII  Galya Ganskaya
def lerp(a, b, t): return a + (b - a) * t

def wallq(xa, xb, ta, tb, ba, bb, u0, u1, v0, v1):
    """a quad inside a receding wall: u along x (0..1), v down (0..1)"""
    def pt(u, v):
        x = lerp(xa, xb, u)
        t, bt = lerp(ta, tb, u), lerp(ba, bb, u)
        return x, lerp(t, bt, v)
    p = [pt(u0, v0), pt(u1, v0), pt(u1, v1), pt(u0, v1)]
    return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in p) + " Z"

def side_wall(xa, xb, ta, tb, ba, bb, col, rows=4, cols=6, win="#3a3a48", lit="#ffd890", seed=1, nlit=.3, shade="#00000030"):
    r = R(seed)
    b = path(wallq(xa, xb, ta, tb, ba, bb, 0, 1, 0, 1), col) + path(wallq(xa, xb, ta, tb, ba, bb, 0, 1, 0, 1), shade)
    for i in range(rows):
        for j in range(cols):
            u0, u1 = (j + .25) / cols, (j + .7) / cols
            v0, v1 = (i + .2) / (rows + 1), (i + .72) / (rows + 1)
            b += path(wallq(xa, xb, ta, tb, ba, bb, u0, u1, v0, v1), lit if r.random() < nlit else win)
        b += path(wallq(xa, xb, ta, tb, ba, bb, 0, 1, (i + .85) / (rows + 1), (i + .93) / (rows + 1)), "#00000028")
    return b


def starling(x, y, s=1.0, flip=1):
    return g(ell(0, 0, 9, 5, "#1c1a22") + path("M8 -1 L16 -4 L16 3 Z", "#1c1a22") + circ(-8, -3, 3.4, "#1c1a22") + path("M-10 -3 L-15 -2 L-10 -1 Z", "#c8a040"), x, y, s, flip)


def bunch(x, y, s=1.0):
    return g("".join(circ(dx, dy, 6, c) for dx, dy, c in ((0, 0, "#6a3a8a"), (10, -6, "#7a4a9a"), (-9, -5, "#5a3a7a"), (5, 8, "#7a4a9a"), (-4, 9, "#6a3a8a"))) + "".join(path(f"M{dx} {dy} l{dx*.2:.0f} 16", "none", "#4a6a3a", 3) for dx, dy in ((0, 0), (10, -6), (-9, -5))) + ell(0, 14, 10, 4, "#4a6a3a"), x, y, s)


def p18a():
    b = vgrad(0, 0, W, 520, "#a8cde8", "#e8f0f0") + glow(1300, 120, 500, "#fff0c0", .5)
    # haussmann facade behind
    b += rect(0, 90, W, 460, "#e6dcc0") + rect(0, 90, W, 22, "#cfc4a4")
    for k in range(6):
        for j in range(5):
            x0 = 40 + j * 330
            y0 = 130 + k * 0
        pass
    for j in range(5):
        x0 = 70 + j * 320
        b += rect(x0, 150, 120, 190, "#4a5266") + rect(x0 - 10, 340, 140, 12, "#b8ac8c") + rect(x0 + 20, 340, 80, 20, "#2a2a30", 0, op(".6")) + line(x0 + 60, 150, x0 + 60, 340, "#c8c0a4", 5) + line(x0, 240, x0 + 120, 240, "#c8c0a4", 4)
        b += rect(x0 - 6, 410, 132, 110, "#d8cdb0") + rect(x0 + 12, 424, 96, 96, "#3a4258") + glow(x0 + 60, 470, 100, "#fff", .1)
    b += rect(0, 540, W, 10, "#00000030")
    # budding plane trees
    for tx, sd in ((140, 3), (1460, 5)):
        b += rect(tx - 12, 380, 24, 330, "#6a5a48") + "".join(ell(tx + R(sd + i).uniform(-90, 90), 330 + R(sd + i * 3).uniform(-80, 60), R(i).uniform(36, 62), R(i + 4).uniform(28, 44), ["#9cc070", "#b0d080", "#88b060"][i % 3], op(".9")) for i in range(16))
    # street and pavement
    b += rect(0, 550, W, 350, "#cfc4aa") + vgrad(0, 700, W, 200, "#b8ac90", "#a89c82") + rect(0, 696, W, 6, "#8a7e68")
    # passers-by, young women in pastel costumes
    for px, py, d, hc, sc in ((330, 700, "#a8c8a8", "#5a3a2a", .62), (1180, 706, "#e8b8c0", "#2a1a14", .66), (1420, 704, "#b8c4e4", "#c89a4a", .6)):
        b += front_girl(px, py, sc, dress=d, hair=hc, hatk="straw", hem=58, collar="#fff") + g(rect(-4, -120, 8, 60, "#00000000"), 0, 0)
    b += sil(900, 706, .75, "#4a4a58", "coat", "#2a2a30") + sil(1020, 704, .72, "#7a6a5a", "coat", "#3a3028")
    # awning and terrace
    b += path("M-20 0 L1620 0 L1620 70 Q1520 100 1420 70 Q1320 100 1220 70 Q1120 100 1020 70 Q920 100 820 70 Q720 100 620 70 Q520 100 420 70 Q320 100 220 70 Q120 100 20 70 Q-60 100 -20 70 Z", "#c8452e")
    b += "".join(path(f"M{x} 0 L{x+50} 0 L{x+50} 78 Q{x+25} 94 {x} 78 Z", "#f4ecd8") for x in range(30, W, 200))
    # tables and the two men
    b += table(750, 640, 340, 190, "#f1ead8")
    b += g(path("M-14 -40 L14 -40 L10 0 L-10 0 Z", "#f4d070", e=op(".95")) + rect(-14, -50, 28, 10, "#fff", 2), 690, 628, 1.4)
    b += g(path("M-14 -40 L14 -40 L10 0 L-10 0 Z", "#f4d070", e=op(".95")) + rect(-14, -50, 28, 10, "#fff", 2), 830, 632, 1.4)
    b += man(500, 900, 1.5, 1, coat="#5a6a8a", trousers="#3a3a44", hair="#a8a090", moust="#a8a090", sit=True, seat="#8a6a3a", arm=[(28, 50), (70, 44)], tilt=-2)
    b += line(530, 600, 556, 606, "#3a2a1c", 5) + circ(560, 604, 9, "#4a2a1a") + path("M552 596 q4 -14 -2 -26 q10 8 6 26", "#cfcfcf", e=op(".5"))
    b += man(1040, 900, 1.5, -1, coat="#2a3a5a", trousers="#2a2a34", hair="#5a4a3a", style="short", sit=True, seat="#8a6a3a", arm=[(28, 50), (60, 40)])
    b += hat(1040, 900, 1.5, -1, "cap", "#1c2a44", 6, -262)
    # chairs behind with wicker, glass of beer on table
    return b
PICS["18a_paris_cafe_terrace"] = p18a


def p18c():
    b = vgrad(0, 0, W, 600, "#7ab4e4", "#d8ecf4") + glow(300, 100, 520, "#fff6d0", .5)
    # right: five-storey corner house
    b += rect(1000, 60, 640, 760, "#eadbb4") + rect(1000, 60, 640, 760, "#fff", 0, op(".06")) + rect(1000, 60, 640, 26, "#c8b88a")
    ys = [150, 300, 450, 600, 740]
    for i, yy in enumerate(ys):
        for j in range(4):
            wx = 1040 + j * 150
            if i < 4:
                b += rect(wx, yy - 40 + 0, 80, 100, "#3a4a6a", 3) + rect(wx - 8, yy + 60, 96, 10, "#c8b88a") + line(wx + 40, yy - 40, wx + 40, yy + 60, "#e8d8b0", 4) + rect(wx - 8, yy - 56, 96, 14, "#d8c898")
        b += rect(1000, yy - 70, 640, 12, "#d0bf90") + rect(1000, yy - 58, 640, 6, "#00000030")
    b += rect(1000, 700, 640, 120, "#b89a68") + "".join(rect(1030 + j * 150, 710, 110, 100, "#2a3a4a") for j in range(4)) + glow(1200, 760, 300, "#fff0c0", .1)
    # starlings on cornices
    r = R(7)
    for yy in (ys[0] - 74, ys[1] - 74, ys[2] - 74, ys[3] - 74, 58):
        for k in range(14):
            b += starling(1020 + k * 46 + r.uniform(-12, 12), yy, r.uniform(.9, 1.2), r.choice([1, -1]))
    b += starling(1180, 48, 1.2) + starling(1500, 300, 1, -1)
    # left: far buildings and street
    b += side_wall(0, 1000, 220, 330, 650, 640, "#d8c8a4", 3, 8, "#4a5a7a", "#8aa8c8", 2, .0)
    b += rect(0, 640, 1000, 14, "#b0a07c")
    b += rect(0, 640, W, 260, "#bfb090") + vgrad(0, 700, W, 200, "#c8b894", "#a89878")
    # trees (acacia just leafing)
    for tx in (150, 520):
        b += rect(tx - 8, 470, 16, 190, "#4a3a2a") + "".join(ell(tx + R(tx + i).uniform(-70, 70), 440 + R(tx + 2 * i).uniform(-60, 40), R(i).uniform(26, 44), R(i + 3).uniform(20, 32), ["#b0d078", "#98c060", "#c4dc88"][i % 3], op(".88")) for i in range(14))
    # crowd on the street
    r = R(9)
    pal = ["#e8d8c8", "#c8d0e0", "#a8b0c0", "#d8c0b0", "#3a3a48", "#4a4048", "#c0d0b8", "#e0c8d0"]
    for i in range(16):
        px, py = r.uniform(80, 980), r.uniform(670, 730)
        sc = .55 + (py - 670) / 120
        b += sil(px, py, sc, r.choice(pal), "woman" if i % 2 else "coat", r.choice([None, "#2a2a30", "#e8d8b0"]) if i % 2 == 0 else r.choice(["#e8d8b0", "#d8b8c0", None]))
    # the girl in light grey with violets
    b += front_girl(560, 900, 1.45, dress="#c4c4c4", hair="#d8a858", hatk=None, laugh=False, curls=True, hem=62)
    b += bunch(612, 770, 1.5) + path("M505 575 C520 540 580 540 600 580", "none", "#d8a858", 0)
    b += glow(520, 760, 400, "#fff6d0", .12)
    return b
PICS["18c_starlings_on_deribasovskaya"] = p18c


def p18d():
    b = vgrad(0, 0, W, 400, "#b8cad0", "#e0e6e0")
    b += ell(1100, 150, 300, 40, "#fff", op(".45")) + ell(400, 90, 340, 30, "#fff", op(".35"))
    b += vgrad(0, 390, W, 520, "#3e7a74", "#24505a") + rect(0, 386, W, 6, "#8ab8b0")
    r = R(2)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(410, 780)
        sc = (y - 400) / 380 + .3
        b += path(f"M{x:.0f} {y:.0f} q{16*sc:.0f} -{8*sc:.0f} {32*sc:.0f} 0", "none", "#eef8f4", max(2, 3 * sc), op(f"{r.uniform(.35, .85):.2f}"))
    # far headland
    b += path("M1180 392 C1300 340 1460 350 1600 372 L1600 392 Z", "#6a8a90", e=op(".6"))
    # cliff with gardens
    b += path("M0 560 C260 560 560 650 760 740 C840 780 880 840 900 900 L0 900 Z", "#7a8a52")
    b += path("M0 700 C200 700 520 770 700 840 L760 900 L0 900 Z", "#5e6e3e", e=op(".7"))
    b += path("M640 710 C760 740 860 820 890 900 L840 900 C800 820 720 760 620 730 Z", "#b8a888", e=op(".9"))
    # villa roofs and leafing trees on the left
    b += rect(40, 440, 200, 150, "#eadbb4") + path("M20 440 L140 380 L260 440 Z", "#b8583a") + rect(90, 480, 40, 60, "#3a4a6a") + rect(160, 480, 40, 60, "#3a4a6a")
    for tx, ty in ((330, 540), (420, 560), (260, 560), (500, 590), (580, 610)):
        b += rect(tx - 5, ty, 10, 40, "#4a3a2a") + "".join(ell(tx + R(tx + i).uniform(-30, 30), ty - 14 + R(tx - i).uniform(-26, 20), R(i).uniform(14, 26), R(i + 5).uniform(12, 20), ["#b4d880", "#9cc468", "#c8e498"][i % 3], op(".9")) for i in range(7))
    b += tufts(4, 640, 880, 40, "#4a5c2c")
    # the girl in white lace, back turned, with a lace parasol
    gx, gy = 560, 770
    b += woman(gx, gy, 1.55, 1, dress="#f2efe8", hair="#c89a54", style="back", arm=[(16, 56), (30, 30)], arm2=[(-4, 58), (6, 96)])
    b += g(path("M-22 -2 Q0 -14 22 -2", "none", "#d8d4c8", 4) + path("M-36 -120 Q0 -108 36 -120", "none", "#d8d4c8", 4) + path("M-50 -60 Q0 -48 52 -60", "none", "#d8d4c8", 4), gx, gy, 1.55)
    # parasol held over shoulder
    b += g(path("M-110 0 C-100 -86 100 -86 110 0 Q80 -14 55 0 Q27 -14 0 0 Q-27 -14 -55 0 Q-80 -14 -110 0 Z", "#f6f2ea") + "".join(circ(-70 + i * 28, -30 - (1 - abs(i - 2.5) / 3) * 28, 5, "#d8d4c8") for i in range(6)) + path("M-100 -8 Q-60 -44 0 -52 Q60 -44 100 -8", "none", "#d8d4c8", 2) + line(0, 0, -40, 220, "#8a7a5a", 5), gx + 30, gy - 330, 1.0)
    # wind in the grass / a gull
    b += path("M1000 250 q16 -16 32 0 q16 -16 32 0", "none", "#f4f4f0", 3) + path("M1220 300 q12 -12 24 0 q12 -12 24 0", "none", "#f4f4f0", 3)
    return b
PICS["18d_cliff_above_the_black_sea"] = p18d


def p18e():
    b = vgrad(0, 0, W, 500, "#f0d8a0", "#f8ecd0") + glow(800, 360, 800, "#ffe8a8", .5)
    # blue sea sliver at the end of the street
    b += rect(700, 400, 200, 60, "#5a8ab8") + rect(700, 400, 200, 8, "#a8c8e0")
    # street perspective
    b += path("M0 900 L560 520 L1040 520 L1600 900 Z", "#cfb890") + path("M560 520 L1040 520 L1600 900 L1300 900 L800 520 Z", "#bfa578", e=op(".5"))
    b += "".join(line(800, 480, x, 900, "#00000020", 3) for x in (-200, 200, 600, 1000, 1400, 1800))
    b += side_wall(0, 700, 40, 400, 880, 520, "#e4b868", 4, 5, "#4a4a5a", "#ffd890", 3, .15, "#00000035")
    b += side_wall(1600, 900, 0, 390, 900, 520, "#d89a58", 4, 5, "#4a4a5a", "#ffd890", 5, .15, "#00000040")
    # coffee-house on the right corner with awning and tables
    b += path("M1600 560 L1340 600 L1340 640 L1600 620 Z", "#b8452e") + "".join(path(f"M{1600 - k * 52} {560 + k * 8} L{1600 - k * 52 - 26} {564 + k * 8} L{1600 - k * 52 - 26} {640 - k * 4 + 6} L{1600 - k * 52} {632 - k * 4} Z", "#f4ecd8") for k in range(0, 5, 2))
    b += rect(1380, 700, 220, 8, "#e8dcc0") + circ(1470, 760, 36, "#e8dcc0") + circ(1470, 736, 12, "#6a3a1a") + rect(1466, 770, 8, 70, "#2a1a10") + ell(1470, 842, 30, 6, "#2a1a10")
    b += rect(1290, 500, 120, 36, "#3a2a1a", 3) + tprint(1304, 526, "CAFE", 26, "#f2d890", 'font-weight="bold" letter-spacing="3"')
    # chestnut/acacia trees in gold
    for tx, tb in ((250, 760), (1230, 640)):
        b += rect(tx - 12, tb - 280, 24, 280, "#4a3a28") + "".join(ell(tx + R(tx + i).uniform(-110, 110), tb - 320 + R(tx - i).uniform(-90, 70), R(i).uniform(34, 62), R(i + 7).uniform(26, 44), ["#e2a838", "#c88a2a", "#f0c050", "#d8742a"][i % 4], op(".92")) for i in range(24))
    # distant people
    b += sil(760, 540, .26, "#6a5a5a", "coat") + sil(880, 544, .24, "#8a7a8a", "woman") + sil(620, 600, .45, "#5a4a4a", "coat", "#3a3028") + sil(1010, 600, .45, "#7a6a7a", "woman")
    # falling leaves
    r = R(5)
    b += "".join(ell(r.uniform(0, W), r.uniform(0, H), 9, 4, r.choice(["#e2a838", "#c88a2a", "#d8742a"]), f'transform="rotate({r.randint(0,180)})" opacity=".8"') for _ in range(26) if False)
    b += "".join(path(f"M{x:.0f} {y:.0f} q8 -6 16 2 q-8 8 -16 -2", r.choice(["#e2a838", "#c88a2a", "#d8742a"])) for x, y in [(r.uniform(0, W), r.uniform(0, H)) for _ in range(30)])
    # the young woman walking toward us, laughing
    b += ell(780, 888, 100, 12, "#000", op(".18"))
    b += front_girl(780, 884, 1.55, dress="#e8cfae", hair="#5a2e1c", hatk="straw", laugh=True, hem=64, collar="#ffffff")
    b += glow(780, 600, 360, "#ffe8a8", .2)
    return b
PICS["18e_bessarabian_autumn"] = p18e


def p18g():
    b = rect(0, 0, W, 700, "#5a3e2e") + "".join(rect(x, 0, 6, 700, "#4a3024", 0, op(".5")) for x in range(0, W, 70))
    b += rect(0, 640, W, 60, "#00000035") + vgrad(0, 700, W, 200, "#4a2e22", "#1a0e0c") + "".join(line(0, 730 + i * 36, W, 730 + i * 36, "#00000040", 3) for i in range(5))
    # big studio window with copper evening light (left)
    b += rect(60, 70, 520, 520, "#2a1a12", 4) + vgrad(84, 94, 472, 472, "#c8683a", "#f0b068") + glow(320, 460, 360, "#ffd890", .6)
    b += line(320, 94, 320, 566, "#2a1a12", 12) + line(84, 300, 556, 300, "#2a1a12", 10) + path("M84 566 L556 566 L556 540 L400 500 L300 530 L84 540 Z", "#6a2a22", e=op(".55"))
    b += path("M84 650 L556 650 L760 900 L-120 900 Z", "#e8a060", e=op(".0"))
    # light on floor
    b += path("M84 700 L556 700 L880 880 L-100 880 Z", "#f4a860", e=op(".28")) + path("M180 710 L480 710 L640 860 L40 860 Z", "#ffd890", e=op(".2"))
    # canvases leaning on the wall and scattered
    cols = [("#5a7a8a", "#8a3a3a"), ("#a8884a", "#3a5a4a"), ("#7a3a4a", "#d8b878"), ("#3a4a6a", "#9a8a6a")]
    for i, (x0, w_, h_) in enumerate(((660, 150, 200), (780, 110, 160), (610, 120, 120), (1330, 170, 230), (1470, 120, 170))):
        c1, c2 = cols[i % 4]
        b += g(rect(0, -h_, w_, h_, "#c8a878", 2) + rect(8, -h_ + 8, w_ - 16, h_ - 16, c1) + ell(w_ / 2, -h_ * .4, w_ * .3, h_ * .22, c2) + ell(w_ * .3, -h_ * .75, w_ * .2, h_ * .12, "#e8d8a8", op(".7")), x0, 700 if i < 3 else 700, 1.0, 1, f'transform-origin="{x0} 700"')
    b += g(rect(0, -220, 180, 220, "#c8a878", 2) + rect(8, -212, 164, 204, "#6a8a7a") + ell(90, -110, 50, 40, "#c88a4a"), 940, 880, 1.0, 1, 'opacity="1"')
    # easel with a canvas, turned towards the window
    b += path("M360 460 L420 880 M470 460 L420 880 M415 460 L450 880", "none", "#4a2e1a", 10) + rect(340, 470, 160, 200, "#d8c8a8") + rect(348, 478, 144, 184, "#8a7a62") + ell(420, 580, 40, 50, "#b86a4a", op(".7"))
    # sofa with a glove
    b += sofa(980, 810, 380, "#5a2e34") + g(path("M0 0 C-4 -22 -12 -40 -4 -48 C4 -52 6 -38 8 -28 C10 -44 14 -56 22 -52 C28 -46 22 -30 22 -20 C28 -30 36 -34 40 -28 C42 -20 30 -8 28 0 Z", "#e8dcc8") + path("M-2 0 L30 0 L30 10 L-2 10 Z", "#c8b898"), 970, 770, 1.0)
    # the door, shut
    b += rect(1280, 150, 200, 560, "#2a1810", 4) + rect(1296, 166, 168, 528, "#4a2e1e") + rect(1310, 190, 140, 200, "#3a2216", 3) + rect(1310, 420, 140, 240, "#3a2216", 3) + circ(1316, 440, 9, "#c8a050") + rect(1296, 120, 168, 30, "#1a1210") + rect(1306, 128, 148, 16, "#0c0a10")
    b += rect(1296, 692, 168, 6, "#ffc070", 0, op(".6")) + path("M1296 696 L1464 696 L1520 760 L1260 760 Z", "#ffb060", e=op(".12"))
    b += rect(0, 0, W, H, "#1a0a08", 0, op(".16"))
    return b
PICS["18g_the_slammed_door"] = p18g


# ================================================================== XIX  Heinrich
def belfry(x, base, h, col="#2a3248", w=70):
    return rect(x - w / 2, base - h, w, h, col) + path(f"M{x-w/2} {base-h} Q{x} {base-h-w*.9:.0f} {x+w/2} {base-h} Z", col) + circ(x, base - h - w * .8, 7, "#c8a040") + \
        "".join(path(f"M{x+d*w*.2-9} {base-h*.28} L{x+d*w*.2-9} {base-h*.45} Q{x+d*w*.2} {base-h*.55} {x+d*w*.2+9} {base-h*.45} L{x+d*w*.2+9} {base-h*.28} Z", "#0e1420") for d in (-1, 0, 1))


def hoar_tree(x, base, h, seed, cols=("#d8c8e8", "#c0a8d8", "#e8dcf0")):
    r = R(seed)
    b = rect(x - 7, base - h * .6, 14, h * .6, "#4a4258")
    b += "".join(path(f"M{x:.0f} {base-h*.5:.0f} L{x+r.uniform(-.4,.4)*h:.0f} {base-h*r.uniform(.8,1.05):.0f}", "none", "#7a6a90", 4) for _ in range(6))
    for _ in range(30):
        b += ell(x + r.uniform(-.34, .34) * h, base - h * .8 + r.uniform(-.24, .24) * h, r.uniform(.05, .12) * h, r.uniform(.03, .07) * h, r.choice(cols), op(".8"))
    return b


def sledge(x, y, s=1.0):
    b = path("M-150 -10 L130 -10 Q190 -12 186 -52 Q176 -26 130 -24 L-150 -24 Z", "#1a1620") + rect(-130, -24, 8, 40, "#1a1620") + rect(60, -24, 8, 40, "#1a1620") + line(-144, -12, 180, -12, "#d8e0f0", 3)
    b += path("M-130 -36 L110 -36 L120 -112 L-110 -112 Z", "#2a3a5a") + path("M-134 -112 L124 -112 L132 -130 Q-140 -130 -134 -112 Z", "#1c2a44")
    b += path("M-130 -120 Q-150 -170 -112 -190", "none", "#1a1620", 6)
    return g(b, x, y, s)


def p19a():
    b = vgrad(0, 0, W, 560, "#2a3a6a", "#3a6a7a") + vgrad(0, 340, W, 220, "#00000000", "#7ab898") + glow(240, 470, 600, "#9ad8a8", .5)
    b += rect(0, 0, W, 330, "#1a2650", 0, op(".0")) + stars_(11, 18, 160, .5)
    b += belfry(1180, 560, 260) + belfry(1380, 560, 200, w=56) + belfry(250, 560, 160, w=50)
    # houses on both sides, hazy
    b += facade(-20, 360, 460, 250, "#4a5a7a", "#1a2236", 3, 7, .35, 3) + facade(1100, 380, 520, 240, "#4a5a7a", "#1a2236", 3, 8, .3, 4) + facade(440, 420, 400, 190, "#5a6a88", "#1a2236", 2, 6, .3, 5)
    b += rect(0, 540, W, 400, "#2a3452", 0, op(".28"))
    # snow street
    b += vgrad(0, 590, W, 310, "#a8b8d8", "#6a7ca4") + path("M0 640 C400 620 900 650 1600 630 L1600 660 C900 680 400 650 0 670 Z", "#d8e4f4", e=op(".5"))
    b += "".join(line(800, 590, x, 900, "#5a6c94", 4, op(".5")) for x in (-300, 300, 700, 1100, 1900))
    # frosted trees and lamps
    b += hoar_tree(330, 640, 260, 2) + hoar_tree(1480, 640, 280, 3) + hoar_tree(960, 604, 150, 4) + hoar_tree(620, 606, 150, 5)
    for lx, ly, hh in ((150, 700, 280), (780, 620, 190), (1330, 700, 280), (1000, 618, 190)):
        b += gaslamp(lx, ly, hh, "#ffe0a0", 220 if hh > 200 else 140, .65)
    # kicked snow dust
    b += ell(340, 770, 210, 26, "#f0f4fc", op(".5")) + ell(260, 740, 120, 40, "#f0f4fc", op(".35")) + "".join(circ(120 + i * 22, 760 - (i % 4) * 16, 7 + i % 3 * 3, "#f4f8ff", op(".55")) for i in range(12))
    # the horse and the sledge
    b += horse(1180, 836, 1.25, 1, "#3a2a24")
    b += line(990, 700, 940, 744, "#1a1418", 4)
    b += sledge(760, 840, 1.25)
    b += man(740, 760, 1.0, 1, coat="#3a4a7a", trousers="#2a2a34", hair="#5a4030", sit=True, arm=[(30, 50), (80, 30)])
    b += hat(740, 760, 1.0, 1, "cap", "#1c1c26", 6, -262)
    b += man(610, 760, 1.0, 1, coat="#2a2a34", trousers="#2a2a34", hair="#3a2a20", moust="#3a2a20", sit=True)
    b += hat(610, 760, 1.0, 1, "top", "#0c0a10", 6, -262)
    b += g(path("M-30 -80 L110 -80 L120 0 L-30 0 Z", "#6a5a4a") + path("M-30 -80 L110 -80 L110 -70 L-30 -70 Z", "#a89a88"), 630, 780, 1.0)
    return b
PICS["19a_tverskaya_frost"] = p19a


def p19c():
    b = vgrad(0, 0, W, 900, "#0c1430", "#1e3058") + stars_(5, 70, 400, .8)
    # station building
    b += rect(260, 120, 1080, 560, "#7a5a50") + rect(260, 120, 1080, 30, "#4a3430") + rect(260, 150, 1080, 6, "#c8a878")
    for i in range(7):
        x0 = 310 + i * 150
        b += path(f"M{x0} 380 L{x0} 260 Q{x0+50} 190 {x0+100} 260 L{x0+100} 380 Z", "#ffd890") + line(x0 + 50, 200, x0 + 50, 380, "#4a3430", 4) + line(x0, 300, x0 + 100, 300, "#4a3430", 4) + glow(x0 + 50, 320, 140, "#ffd890", .25)
        b += rect(x0 - 8, 380, 116, 8, "#c8a878")
    b += rect(760, 40, 80, 80, "#efe6d2") + circ(800, 80, 34, "#fff") + line(800, 80, 800, 58, "#1a1a20", 3) + line(800, 80, 818, 86, "#1a1a20", 3) + rect(740, 120, 120, 24, "#5a4038")
    # big lit entrance
    b += rect(600, 400, 400, 280, "#3a2a26") + path("M620 680 L620 470 Q800 380 980 470 L980 680 Z", "#ffe4a0") + glow(800, 620, 500, "#ffd890", .6)
    b += line(800, 440, 800, 680, "#4a3430", 6) + "".join(line(620 + i * 120, 480, 620 + i * 120, 680, "#4a3430", 4) for i in range(4))
    b += "".join(sil(660 + i * 70, 680, .62, "#5a4a42", "coat") for i in range(5) if i in (1, 3)) + sil(930, 680, .6, "#4a3a4a", "coat", "#2a2028")
    # snow ground
    b += vgrad(0, 680, W, 220, "#6a82b8", "#34487a") + ell(800, 740, 560, 40, "#ffd890", op(".18")) + path("M0 700 C400 690 1200 720 1600 700 L1600 900 L0 900 Z", "#b8c8e8", e=op(".22"))
    # lamps
    b += gaslamp(180, 760, 380, "#ffd890", 320, .7) + gaslamp(1440, 760, 380, "#ffd890", 320, .7)
    # porters with luggage
    b += g(rect(-60, -80, 120, 80, "#5a3a24", 6) + rect(-60, -40, 120, 6, "#c8a050") + rect(-6, -86, 12, 8, "#c8a050"), 1230, 810, 1.1) + g(rect(-50, -60, 100, 60, "#3a4a3a", 6) + rect(-50, -30, 100, 5, "#c8a050"), 1330, 820, 1.0)
    b += man(1120, 840, 1.15, -1, coat="#2a2e3a", trousers="#2a2a34", hair="#3a2a20", apron=True, moust="#3a2a20", arm=[(10, 80), (-30, 130)])
    b += hat(1120, 840, 1.15, -1, "cap", "#1c2030", 6, -302) + g(circ(0, 0, 9, "#c8a050"), 1120 + 26 * 1.15, 840 - 230 * 1.15)
    b += man(420, 850, 1.2, 1, coat="#2a2e3a", trousers="#2a2a34", hair="#5a4030", apron=True, beard=("#5a4030", 40), arm=[(26, 70), (50, 100)])
    b += hat(420, 850, 1.2, 1, "cap", "#1c2030", 6, -302)
    b += g(rect(-60, -80, 120, 80, "#6a4a30", 6) + rect(-60, -44, 120, 6, "#c8a050"), 560, 850, 1.05)
    # Li
    b += ell(800, 880, 100, 12, "#000", op(".3"))
    b += front_girl(800, 876, 1.75, dress="#15121a", hair="#1a1016", hatk="beret", curls=True, hem=56, muff="#241f26", collar="#2e2832")
    b += glow(800, 600, 300, "#ffd890", .14)
    b += snowfall(3, 60, .5)
    return b
PICS["19c_brest_station_li"] = p19c


def p19e():
    b = vgrad(0, 0, W, 900, "#04060e", "#0c1220") + stars_(9, 50, 300, .9)
    # snow slopes
    b += path("M0 560 C300 470 600 560 900 480 C1200 400 1400 520 1600 470 L1600 900 L0 900 Z", "#cfdcf0") + path("M0 640 C400 580 800 660 1200 600 C1400 570 1500 620 1600 600 L1600 900 L0 900 Z", "#e8f0fa")
    b += path("M0 740 C500 700 1000 770 1600 720 L1600 900 L0 900 Z", "#a8b8d8", e=op(".6"))
    # black pine thickets
    r = R(21)
    for i in range(46):
        x = r.uniform(-20, 1620)
        base = r.uniform(430, 720)
        h = r.uniform(120, 330) * (base / 640)
        w_ = h * .34
        b += path(f"M{x-w_:.0f} {base:.0f} L{x:.0f} {base-h:.0f} L{x+w_:.0f} {base:.0f} Z", r.choice(["#0a1210", "#0e1a16", "#06100e"]))
        b += path(f"M{x-w_*.8:.0f} {base-h*.35:.0f} L{x:.0f} {base-h*.88:.0f} L{x+w_*.8:.0f} {base-h*.35:.0f} Z", "#0a1612")
    # light of the train falling on the slope (warm band)
    b += path("M0 620 L1600 560 L1600 700 L0 780 Z", "#ffb060", e=op(".08"))
    # orange sparks streaming backward (to the left)
    r = R(8)
    for i in range(70):
        x, y = r.uniform(300, 1500), r.uniform(120, 620)
        ln = r.uniform(20, 120)
        b += path(f"M{x:.0f} {y:.0f} Q{x-ln/2:.0f} {y-6 + r.uniform(-8,8):.0f} {x-ln:.0f} {y+r.uniform(-14,14):.0f}", "none", r.choice(["#ff9a30", "#ffc04a", "#ff7a20"]), r.uniform(2, 4), op(f"{r.uniform(.5, 1):.2f}"))
        b += circ(x, y, r.uniform(2, 4), "#ffd890")
    b += glow(1500, 250, 400, "#ff8a30", .25)
    # the window: frame, sill, faint reflection
    b += rect(0, 0, W, 80, "#1a0f0a") + rect(0, 0, 60, H, "#1a0f0a") + rect(1540, 0, 60, H, "#1a0f0a") + rect(0, 820, W, 80, "#2a1810") + rect(0, 810, W, 12, "#6a4a2a")
    b += rect(60, 80, 1480, 6, "#c8a050", 0, op(".4")) + rect(0, 0, W, H, "#fff", 0, op(".0"))
    b += path("M60 86 L1540 86 L1540 820 L60 820 Z", "none", "#0a0a0a", 0) + path("M70 90 L520 90 L330 810 L70 810 Z", "#9ab0d8", e=op(".05"))
    b += circ(200, 840, 12, "#3a2a1a") + path("M120 870 q40 -34 80 0", "none", "#8a6a3a", 4) + ell(1380, 850, 70, 10, "#ffb060", op(".18"))
    return b
PICS["19e_snow_forest_night"] = p19e


def p19f():
    b = rect(0, 0, W, 620, "#6a1c24") + "".join(rect(x, 0, 6, 620, "#4a1018", 0, op(".6")) for x in range(0, W, 54))
    b += rect(0, 560, W, 20, "#c8a050") + rect(0, 0, W, 40, "#c8a050", 0, op(".3"))
    b += vgrad(0, 620, W, 280, "#3a1814", "#140808") + rug(800, 800, 880, "#7a2a2a")
    # chandelier / lamps
    b += glow(800, 120, 700, "#ffd890", .5) + line(800, 0, 800, 100, "#8a6a30", 6) + ell(800, 106, 110, 16, "#c8a050") + "".join(circ(x, 100, 9, "#fff2c8") + glow(x, 96, 60, "#ffd890", .5) for x in (700, 760, 800, 840, 900))
    for wx in (180, 1420):
        b += rect(wx - 50, 100, 100, 330, "#1a1210", 4) + rect(wx - 40, 110, 80, 310, "#2a2a4a") + path(f"M{wx-70} 80 L{wx} 90 L{wx} 420 L{wx-60} 440 Z", "#9a2a34", e=op(".95")) + path(f"M{wx+70} 80 L{wx} 90 L{wx} 420 L{wx+60} 440 Z", "#8a2430", e=op(".95"))
    # chorus behind
    cols = ["#2a6a8a", "#9a2a4a", "#4a8a4a", "#c8903a", "#6a3a8a", "#2a6a8a", "#9a2a4a"]
    for i, cx in enumerate((340, 470, 600, 1000, 1130, 1260, 1390)):
        if i % 3 == 1:
            b += man(cx, 700, 1.0, 1 if cx < 800 else -1, coat="#a82a2a", trousers="#1a1620", hair="#1a1216", moust="#1a1216", arm=[(20, 50), (50, 20)], arm2=[(-4, 60), (30, 70)])
            b += g(ell(34, -30, 50, 18, "#6a3a1a", 'transform="rotate(-30)"') + line(20, -30, 150, -88, "#6a3a1a", 7), cx, 700, 1.0) if False else ""
        else:
            b += front_girl(cx, 700, .9, dress=cols[i % 7], hair="#15101a", hem=56, arms="none", collar="#fff")
            tx = cx + (28 if i % 2 else -28)
            b += circ(tx, 700 - 230 * .9, 24, "#e8d8b0") + circ(tx, 700 - 230 * .9, 24, "none", 'stroke="#8a5a2a" stroke-width="5"') + "".join(circ(tx + 24 * math.cos(a), 700 - 230 * .9 + 24 * math.sin(a), 3, "#c8c8d0") for a in (0, 1.6, 3.2, 4.7))
    # table with food and wine in front left/right
    b += table(280, 780, 380, 180, "#f2ead8") + g(rect(-6, -110, 12, 70, "#2a3a2a") + rect(-3, -126, 6, 16, "#c8a050") + path("M-16 -40 L16 -40 L14 0 L-14 0 Z", "#2a3a2a"), 250, 780, 1.1) + plate(340, 774, "#b8602c", .8) + cup(190, 776, .9)
    b += table(1320, 800, 340, 180, "#f2ead8") + plate(1280, 794, "#b8602c", .8) + g(path("M-14 -48 L14 -48 L10 0 L-10 0 Z", "#fff", e=op(".6")) + rect(-14, -56, 28, 8, "#f4d070", 2), 1370, 796, 1.1)
    # the soloist in the golden-onion-skin silk dress
    sx, sy, ss = 800, 890, 1.7
    b += ell(sx, sy + 4, 110, 12, "#000", op(".35"))
    # shawl held up with both hands (heavy, deep green with a red border and fringe)
    b += g(path("M-110 -330 C-120 -250 -140 -160 -150 -60 L-60 -50 C-40 -150 -10 -240 0 -300 C10 -240 40 -150 60 -50 L150 -60 C140 -160 120 -250 110 -330 Z", "#2a4a3a", e=op(".95")) + path("M-110 -330 C-60 -350 60 -350 110 -330", "none", "#a8342c", 10) + path("M-150 -60 L-60 -50", "none", "#a8342c", 10) + path("M60 -50 L150 -60", "none", "#a8342c", 10) + "".join(line(-150 + i * 8, -60 + i * 1.1, -152 + i * 8, -42 + i * 1.1, "#d8c080", 2) for i in range(12)), sx, sy, ss)
    b += front_girl(sx, sy, ss, dress="#c8892f", hair="#120c12", hem=70, arms="none", collar="#e8c070")
    b += g(path("M-20 -240 C-60 -290 -90 -320 -108 -334", "none", "#c8892f", 15) + path("M20 -240 C60 -290 90 -320 108 -334", "none", "#c8892f", 15) + circ(-108, -334, 9, SKIN) + circ(108, -334, 9, SKIN), sx, sy, ss)
    # silver earrings, swaying
    b += g(line(-22, -278, -24, -250, "#e8ecf4", 3) + circ(-24, -246, 5, "#e8ecf4") + line(22, -278, 24, -250, "#e8ecf4", 3) + circ(24, -246, 5, "#e8ecf4"), sx, sy, ss)
    b += glow(sx, sy - 300, 340, "#ffd890", .16)
    return b
PICS["19f_gypsy_at_the_strelna"] = p19f
FX["19f_gypsy_at_the_strelna"] = "flicker"


def p19g():
    b = rect(0, 0, W, H, "#0a0e18")
    # panelled wall
    b += rect(0, 0, W, 640, "#2a1c16") + "".join(rect(x, 0, 6, 640, "#1a100c", 0, op(".6")) for x in range(0, W, 120))
    b += rect(0, 0, W, 640, "#0a1224", 0, op(".45"))
    # window with the blind drawn; station lamps flicker along its edge
    b += rect(560, 120, 480, 400, "#0e0a08") + rect(580, 140, 440, 360, "#3a3a44") + "".join(rect(580, 140 + i * 24, 440, 3, "#2a2a32") for i in range(15))
    b += rect(580, 140, 440, 360, "#0a1020", 0, op(".3"))
    for i in range(6):
        b += rect(582 + i * 70, 140, 10, 360, "#ffc070", 0, op(f"{.22 + .1 * (i % 2):.2f}"))
    b += rect(578, 140, 8, 360, "#ffc070", 0, op(".75")) + rect(1014, 140, 8, 360, "#ffb050", 0, op(".6")) + rect(580, 496, 440, 6, "#ffc070", 0, op(".55")) + rect(580, 138, 440, 5, "#ffc070", 0, op(".45"))
    b += glow(580, 320, 260, "#ffb860", .3) + glow(1020, 320, 220, "#ffb860", .25)
    b += rect(540, 100, 520, 24, "#1a100c") + rect(540, 516, 520, 14, "#1a100c") + rect(780, 96, 40, 8, "#c8a050")
    # small blue night lamp
    b += glow(300, 220, 220, "#6a8ac8", .25) + ell(300, 216, 22, 14, "#a8c0e8", op(".7")) + rect(296, 150, 8, 60, "#3a3a44")
    # the lower berth: blanket with two shapes lying side by side (only shapes)
    b += rect(0, 640, W, 260, "#14100f") + rect(120, 640, 1360, 200, "#241a18") + rect(120, 632, 1360, 20, "#3a2a22")
    b += path("M360 700 C380 640 520 628 620 650 C760 620 920 630 1020 660 C1120 640 1240 650 1290 700 L1290 790 C1100 800 600 800 360 790 Z", "#3a4468") + path("M360 700 C380 640 520 628 620 650 C760 620 920 630 1020 660 L1010 690 C800 670 560 680 360 724 Z", "#566090", e=op(".35"))
    b += ell(420, 690, 66, 40, "#e8e2d4") + ell(1230, 692, 56, 36, "#e8e2d4", op(".9"))
    b += path("M390 678 C410 650 470 646 500 664 C480 690 430 700 390 692 Z", "#1a1016") + path("M1180 676 C1200 652 1250 652 1268 674 C1250 696 1210 700 1180 692 Z", "#3a2418")
    b += path("M640 650 C700 700 760 720 820 690", "none", "#2a3050", 5, op(".7"))
    # rail of the berth and strap
    b += rect(0, 790, W, 110, "#0c0808") + rect(120, 790, 1360, 14, "#5a3a24")
    b += rect(0, 0, W, H, "#000", 0, op(".14"))
    return b
PICS["19g_night_in_the_compartment"] = p19g
FX["19g_night_in_the_compartment"] = "flicker"


def p19i():
    b = vgrad(0, 0, W, 560, "#2a3446", "#4a566a")
    # low provincial houses, shuttered
    b += facade(-30, 300, 520, 330, "#5a5a6a", "#1c202e", 2, 4, .45, 3, "#3a3a46") + facade(1080, 280, 560, 350, "#5a5260", "#1c202e", 2, 4, .5, 6, "#3a3440") + facade(520, 380, 540, 250, "#4a5062", "#1c202e", 2, 4, .3, 8)
    b += rect(0, 620, W, 280, "#2c3040") + vgrad(0, 640, W, 260, "#3a3e50", "#14161e")
    b += wet_street(660, "#34384a", (260, 800, 1350), "#ffc873")
    b += gaslamp(250, 700, 330, "#ffd070", 300, .7) + gaslamp(1350, 690, 310, "#ffd070", 280, .6) + gaslamp(840, 640, 180, "#ffd070", 150, .45)
    # horses (driven angrily): two abreast, heads up, flying manes
    b += horse(1330, 835, .95, 1, "#2a2420") + horse(1180, 815, .95, 1, "#6a3c24")
    b += path("M1000 640 L1230 620 L1330 590", "none", "#14100e", 4) + path("M1000 650 L1180 600", "none", "#14100e", 4)
    # the open carriage
    cx, cy = 640, 830
    b += g(ell(0, 0, 70, 70, "none", 'stroke="#2a1c14" stroke-width="12"') + ell(0, 0, 8, 8, "#c8a050") + "".join(line(0, 0, 66 * math.cos(a * .785), 66 * math.sin(a * .785), "#2a1c14", 3) for a in range(8)), cx - 190, cy - 70, 1.0)
    b += g(ell(0, 0, 70, 70, "none", 'stroke="#2a1c14" stroke-width="12"') + ell(0, 0, 8, 8, "#c8a050") + "".join(line(0, 0, 66 * math.cos(a * .785), 66 * math.sin(a * .785), "#2a1c14", 3) for a in range(8)), cx + 140, cy - 70, 1.0)
    b += path(f"M{cx-330} {cy-110} C{cx-300} {cy-240} {cx-120} {cy-250} {cx+30} {cy-230} L{cx+230} {cy-230} L{cx+330} {cy-190} L{cx+300} {cy-110} Z", "#1c2438") + rect(cx - 330, cy - 130, 640, 14, "#c8a050", 0, op(".6"))
    b += rect(cx + 100, cy - 250, 220, 24, "#14100e") + path(f"M{cx-320} {cy-232} C{cx-290} {cy-340} {cx-170} {cy-350} {cx-110} {cy-240}", "#1a1c26")
    # passengers in the back under a wet hood and rug (shapes)
    b += sil(cx - 170, cy - 130, 1.1, "#3a3248", "coat", "#1a1620") + sil(cx - 70, cy - 130, 1.05, "#4a3a3a", "woman", "#2a2430")
    b += g(path("M-130 -36 C-100 -80 100 -80 130 -36 Z", "#2a3a2a"), cx - 120, cy - 96, 1.0)
    # the cabman: wrinkled, leather cap, wet cloak
    b += man(cx + 200, cy - 180, 1.15, 1, coat="#3a2e22", trousers="#2a2420", hair="#9a9a92", beard=("#9a9a92", 34), sit=True, arm=[(30, 40), (100, 10)])
    b += hat(cx + 200, cy - 180, 1.15, 1, "cap", "#5a3a22", 6, -262) + line(cx + 300, cy - 340, cx + 560, cy - 460, "#14100e", 3)
    b += path(f"M{cx+170} {cy-330} Q{cx+220} {cy-300} {cx+240} {cy-250}", "none", "#4a2a1a", 3)
    return b + rain(15, 440, .55, "#d0dae8")
PICS["19i_warsaw_wet_evening"] = p19i
FX["19i_warsaw_wet_evening"] = "rain"


def p19k():
    # left panel: Vienna station cab, early winter morning; right: dining car window with the Semmering
    L = rect(0, 0, 800, 900, "#7a8aa0") + vgrad(0, 0, 800, 520, "#8a9ab4", "#d8d4c8")
    L += path("M-20 330 Q200 -80 400 330 Z", "none", "#2a2e3a", 0) + "".join(path(f"M{-40+i*200} 400 L{-40+i*200} 150 Q{60+i*200} 30 {160+i*200} 150 L{160+i*200} 400 Z", "none", "#3a4050", 10) for i in range(5))
    L += rect(0, 130, 800, 24, "#3a4050") + "".join(line(i * 100, 154, i * 100 + 40, 400, "#5a6272", 3) for i in range(9)) + "".join(rect(30 + i * 120, 190, 70, 100, "#e8e0d0", 0, op(".15")) for i in range(6))
    L += rect(0, 520, 800, 380, "#5a5a64") + vgrad(0, 540, 800, 360, "#6a6a74", "#3a3a44") + "".join(line(400, 520, x, 900, "#2a2a34", 3, op(".5")) for x in (-400, 0, 400, 800, 1200))
    L += gaslamp(110, 700, 330, "#ffd8a0", 240, .5)
    L += ell(560, 440, 220, 60, "#fff", op(".3")) + ell(440, 410, 160, 40, "#fff", op(".25"))
    # the cab: nervous thin horse and a red-nosed cabman in a cape
    L += g(horse(0, 0, .95, -1, "#8a7a6a") + path("M60 -250 L110 -330", "none", "#6a5a4a", 0), 340, 800, 1.0)
    L += g(path("M-120 -10 L130 -10 L130 -30 L-120 -30 Z", "#1a1620") + path("M-110 -30 C-110 -110 -60 -120 -20 -120 L100 -120 L110 -30 Z", "#1a2030") + ell(-90, 20, 46, 46, "none", 'stroke="#1a1218" stroke-width="10"') + ell(90, 20, 46, 46, "none", 'stroke="#1a1218" stroke-width="10"'), 580, 770, 1.0)
    L += man(560, 700, .9, -1, coat="#4a5a4a", trousers="#2a2a30", hair="#6a5a4a", sit=True, arm=[(30, 40), (-40, 30)])
    L += g(path("M-60 -210 C-90 -150 -90 -60 -50 -20 L40 -20 C70 -60 70 -150 40 -210 Z", "#5a6a54") + circ(14, -188, 7, "#c84a3a"), 560, 700, .9)
    L += hat(560, 700, .9, -1, "cap", "#3a3a34", 6, -262)
    L += ell(120, 800, 140, 20, "#fff", op(".15")) + "".join(ell(150 + i * 30, 640 - i * 16, 40 + i * 10, 22, "#fff", op(".16")) for i in range(5))
    # right panel
    Rr = vgrad(0, 0, 800, 900, "#8ac0ea", "#d8ecf6")
    Rr += path("M0 440 L120 220 L190 300 L320 120 L420 260 L520 190 L660 340 L800 250 L800 540 L0 540 Z", "#f4f8fc") + path("M320 120 L420 260 L380 300 L330 210 Z", "#c8d8ec") + path("M120 220 L190 300 L160 330 Z", "#c8d8ec") + path("M520 190 L660 340 L600 360 L540 260 Z", "#c8d8ec")
    Rr += path("M0 500 L800 470 L800 700 L0 700 Z", "#3a5a8a") + path("M0 540 C200 500 300 600 480 560 C640 530 700 600 800 560 L800 700 L0 700 Z", "#2a4472") + "".join(path(f"M{40+i*70} 600 l16 -44 l16 44 Z", "#1c3a3a") for i in range(11))
    Rr += rect(0, 0, 800, 40, "#2a1a10") + rect(0, 0, 36, 900, "#3a2416") + rect(764, 0, 36, 900, "#3a2416") + rect(0, 700, 800, 22, "#5a3a22")
    Rr += rect(0, 722, 800, 178, "#3a2416") + rect(0, 722, 800, 178, "#000", 0, op(".15"))
    Rr += rect(40, 740, 720, 160, "#efe8d8") + rect(40, 740, 720, 14, "#d8d0bc")
    # posy in a little vase and two glasses
    Rr += g(path("M-18 0 L18 0 L24 -40 L-24 -40 Z", "#9ab8d8") + "".join(circ(dx, dy, 11, c) for dx, dy, c in ((-14, -66, "#e8a8c0"), (4, -78, "#f4d070"), (18, -58, "#d85a6a"), (-4, -56, "#f8f0f0"), (-22, -48, "#f4d070"))) + "".join(line(0, -40, dx, -50, "#3a6a3a", 3) for dx in (-14, 4, 18)), 240, 800, 1.5)
    for gx in (470, 590):
        Rr += g(path("M-20 -70 L20 -70 L14 -20 Q0 -8 -14 -20 Z", "#d8e8f8", e=op(".7")) + path("M-17 -46 L17 -46 L14 -20 Q0 -8 -14 -20 Z", "#c8a850") + rect(-2, -20, 4, 24, "#d8e8f8") + ell(0, 4, 18, 4, "#d8e8f8"), gx, 830, 1.4)
    Rr += glow(560, 700, 300, "#fff6d8", .25)
    b = '<clipPath id="kpl"><rect x="0" y="0" width="780" height="900"/></clipPath><clipPath id="kpr"><rect x="0" y="0" width="800" height="900"/></clipPath>'
    b += f'<g clip-path="url(#kpl)">{L}</g>' + f'<g transform="translate(800 0)" clip-path="url(#kpr)">{Rr}</g>' + rect(780, 0, 24, 900, "#1a1210")
    return b
PICS["19k_vienna_to_the_semmering"] = p19k


def lights_chain(pts, col="#ffd890", s=1.0, seed=1):
    r = R(seed)
    b = ""
    for (x, y) in pts:
        b += glow(x, y, 20 * s, col, .5) + circ(x, y, 2.4 * s, "#fff6d8")
    return b


def bay_points(x0, y0, x1, y1, n, bulge):
    out = []
    for i in range(n):
        t = i / (n - 1)
        out.append((lerp(x0, x1, t), lerp(y0, y1, t) + math.sin(t * math.pi) * bulge))
    return out


def p19l():
    b = vgrad(0, 0, W, 520, "#14204a", "#4a6a9a") + vgrad(0, 300, W, 230, "#00000000", "#e8a888") + glow(200, 440, 520, "#f0a880", .35)
    b += stars_(13, 20, 160, .6)
    # sea and the far headland of Cap d'Antibes
    b += vgrad(0, 470, W, 300, "#1c2c50", "#0a1226")
    b += path("M0 470 L300 466 C380 440 460 452 520 468 L600 470 L600 480 L0 480 Z", "#0a1226") + path("M120 470 C200 430 300 420 380 454 L420 470 Z", "#0c1428")
    b += lights_chain(bay_points(1560, 560, 200, 470, 40, 60), "#ffd890", 1.0, 1) + lights_chain([(250, 458), (276, 452), (300, 460), (330, 448)], "#ffd890", .8)
    b += "".join(rect(1400 - i * 30, 700 + i * 2, 14, 2, "#ffd890", 0, op(".3")) for i in range(1))
    # promenade below with lamp globes and palms
    b += rect(0, 640, W, 60, "#1a2038") + "".join(circ(x, 630, 6, "#ffe8b0") + glow(x, 630, 40, "#ffe8b0", .5) for x in range(60, W, 90))
    b += "".join(path(f"M{px} 640 L{px} 560", "none", "#0c0c14", 6) + "".join(path(f"M{px} 560 q{d*50} -34 {d*86} {12 + k*6}", "none", "#0c0c14", 6) for d in (-1, 1) for k in range(3)) for px in (140, 820, 1300))
    # the hotel hall with the bellboy, far below, left
    b += rect(60, 680, 360, 130, "#ffd890") + glow(240, 760, 330, "#ffd890", .45) + rect(60, 680, 360, 14, "#4a3a2a") + "".join(rect(100 + i * 110, 700, 70, 110, "#fff2c8") for i in range(3)) + sil(180, 810, .5, "#2a4a8a", "coat") + sil(300, 810, .46, "#3a3a4a", "coat")
    # balcony floor and wrought iron rail
    b += rect(0, 760, W, 140, "#3a3a44") + vgrad(0, 760, W, 140, "#4a4a54", "#1a1a24") + rect(0, 740, W, 26, "#2a2a34")
    b += rect(0, 700, W, 10, "#14141c") + "".join(rect(x, 710, 6, 34, "#14141c") + circ(x + 3, 706, 7, "#14141c") for x in range(10, W, 44)) + rect(0, 742, W, 8, "#14141c")
    b += glow(1160, 780, 300, "#ffd890", .08)
    # the man in evening dress, alone, leaning to the rail (seen from behind-left)
    b += man(1060, 900, 1.5, -1, coat="#0e0e14", trousers="#0e0e14", hair="#3a2a20", moust="#3a2a20", shirt="#f2eee4", arm=[(-20, 60), (-60, 80)], arm2=[(-8, 62), (-40, 100)])
    b += g(path("M-30 -250 L-8 -190 L8 -250 Z", "#f6f2e8") + rect(-6, -258, 12, 8, "#f6f2e8", 2) + path("M-46 -120 C-60 -60 -70 -30 -80 20 L-10 20 L-10 -120 Z", "#0e0e14") + path("M10 -120 L10 20 L90 20 C80 -30 70 -60 56 -120 Z", "#0e0e14"), 1060, 900 - 20, 1.5, -1)
    return b
PICS["19l_nice_balcony_at_dusk"] = p19l


def p19m():
    b = vgrad(0, 0, W, 480, "#080c1c", "#161c3a") + stars_(14, 25, 300, .6)
    # the pitch-black sea with the necklace of lights
    b += rect(0, 430, W, 270, "#04060e") + vgrad(0, 430, W, 270, "#060a18", "#02040a")
    b += lights_chain(bay_points(1560, 470, 140, 470, 56, 90), "#ffd890", 1.1, 2) + path("M0 440 C200 420 320 422 460 436 L460 446 L0 446 Z", "#04060e")
    for i in range(14):
        b += rect(300 + i * 70, 546 + (i * 17) % 90, 40, 2, "#ffd890", 0, op(".16"))
    # parapet
    b += rect(0, 640, W, 22, "#3a3640") + rect(0, 662, W, 40, "#242028") + "".join(rect(x, 662, 20, 40, "#4a4650") for x in range(20, W, 140))
    # promenade
    b += vgrad(0, 700, W, 200, "#3a3238", "#16121a")
    # lamps with globes and glow
    for lx, ly, hh in ((120, 760, 330), (560, 740, 280), (1000, 740, 280), (1440, 760, 330)):
        b += glow(lx, ly - hh, 300, "#ffe0a0", .6) + rect(lx - 4, ly - hh, 8, hh, "#14121a") + circ(lx, ly - hh - 14, 20, "#fff0c8") + rect(lx - 12, ly - 14, 24, 14, "#14121a")
    # palms
    for px, ph in ((330, 330), (1230, 360)):
        b += path(f"M{px} 720 C{px-8} 560 {px+6} 480 {px} {720-ph}", "none", "#1c1216", 12) + "".join(path(f"M{px} {720-ph} q{d*(70+k*14)} {-30+k*16} {d*(130+k*10)} {40+k*22}", "none", "#0c1410", 7) for d in (-1, 1) for k in range(4))
    # thick crowd: silhouettes in dark coats with pale faces and hats, ladies in light dresses
    r = R(31)
    for i in range(30):
        px, py = r.uniform(30, 1570), r.uniform(745, 800)
        sc = .8 + (py - 745) / 130
        kind = "woman" if i % 3 == 0 else "coat"
        hc = r.choice(["#14121a", "#1c1a24", "#e8dcc8", None])
        b += sil(px, py + 40, sc * 1.05, r.choice(["#1a1620", "#241c2a", "#2c2430", "#3a3040", "#e0d4c0", "#b8a8b8"]), kind, hc if kind == "coat" else r.choice(["#3a2030", "#1a1620", None]))
    # the man in top hat and white tie, walking slowly, seen from the side
    mx = 800
    b += glow(mx, 540, 300, "#ffe0a0", .2)
    b += man(mx, 905, 1.7, 1, coat="#0c0c12", trousers="#0c0c12", hair="#3a2a20", moust="#3a2a20", shirt="#f4f0e6", arm=[(14, 66), (22, 116)])
    b += hat(mx, 905, 1.7, 1, "top", "#0a0a10", 6, -302)
    b += g(path("M-4 -300 L8 -280 L20 -300 L8 -292 Z", "#f6f2e8") + path("M-40 -118 C-50 -80 -60 -40 -64 10 L-8 10 L-8 -118 Z", "#0c0c12") + path("M8 -118 L8 10 L60 10 C60 -40 50 -80 40 -118 Z", "#0c0c12"), mx, 905 - 6, 1.7)
    return b
PICS["19m_nice_night_streets"] = p19m


def p19n():
    b = vgrad(0, 0, W, 470, "#aab8c8", "#f0c8a0") + glow(1120, 440, 400, "#f4a860", .5)
    b += ell(500, 140, 380, 28, "#f4e4d4", op(".4")) + ell(1300, 200, 300, 22, "#d8a890", op(".5"))
    # the small dim orange sun
    b += circ(1120, 430, 52, "#f08a3a", op(".9")) + circ(1120, 430, 52, "#e8683a", op(".0"))
    # headland, Cap d'Antibes, dark
    b += path("M600 470 C760 440 940 420 1100 448 C1200 436 1330 440 1420 468 L1420 480 L600 480 Z", "#6a5a6a") + path("M1020 470 C1100 440 1240 442 1330 470 Z", "#524656")
    # pale flat sea like green opal
    b += vgrad(0, 470, W, 330, "#b8d8c8", "#78a8a0") + rect(0, 470, W, 6, "#f4e4d0", 0, op(".6"))
    b += path("M1080 480 L1160 480 L1190 800 L1020 800 Z", "#f4a860", e=op(".25"))
    r = R(4)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(490, 780)
        b += line(x, y, x + r.uniform(40, 120) * (y - 470) / 250, y, "#f4f0e0", 2, op(f"{r.uniform(.15, .45):.2f}"))
    # gulls
    for gx, gy, gs in ((380, 250, 1.2), (470, 210, 1), (760, 300, .8), (1290, 170, 1.1), (200, 340, .8)):
        b += path(f"M{gx} {gy} q{16*gs:.0f} {-14*gs:.0f} {32*gs:.0f} 0 q{16*gs:.0f} {-14*gs:.0f} {32*gs:.0f} 0", "none", "#fff", 3)
    # promenade with railing
    b += rect(0, 770, W, 130, "#8a8478") + vgrad(0, 770, W, 130, "#9a9488", "#5a564e") + rect(0, 760, W, 14, "#6a665c")
    b += "".join(rect(x, 700, 8, 62, "#2a2a30") for x in range(0, W, 70)) + rect(0, 700, W, 8, "#2a2a30") + rect(0, 740, W, 6, "#2a2a30")
    # bench and the man with the paper
    bx = 500
    b += rect(bx - 150, 790, 340, 16, "#4a3a2a") + rect(bx - 150, 700, 14, 110, "#2a2a30") + rect(bx - 150, 700, 340, 12, "#3a2a1a") + rect(bx - 150, 730, 340, 10, "#3a2a1a") + rect(bx + 176, 790, 14, 90, "#2a2a30") + rect(bx - 140, 806, 14, 74, "#2a2a30")
    b += man(bx + 20, 806, 1.5, 1, coat="#3a3a44", trousers="#2a2a34", hair="#3a2a20", moust="#3a2a20", sit=True, arm=[(30, 40), (90, -10)], arm2=[(20, 44), (92, 4)])
    b += hat(bx + 20, 806, 1.5, 1, "fedora", "#2a2a30", 6, -262)
    # the newspaper held open in front of him
    b += g(path("M0 0 L100 -14 L110 -150 L6 -170 Z", "#efe8d8") + "".join(line(14 + i * 6, -22 - i * 4, 96 + i * 2, -34 - i * 2, "#8a8478", 2) for i in range(1)) + "".join(line(14, -30 - i * 18, 98, -42 - i * 18, "#8a8478", 3) for i in range(7)) + path("M6 -170 L110 -150 L108 -140 L8 -158 Z", "#cfc8b8"), bx + 102, 806 - 200, 1.0)
    b += g(ell(0, 0, 14, 7, SKIN), bx + 98, 806 - 224, 1.0)
    b += rect(0, 0, W, H, "#1a1018", 0, op(".08"))
    return b
PICS["19n_dusk_over_the_sea_and_the_paper"] = p19n
