#!/usr/bin/env python3
"""Drawing kit for Oblomov's Dream: warm, sleepy, flat-shape pictures of a Russian country estate (1600x900). Builds on artlib's primitives."""
import math
from artlib import W, H, R, rect, circ, ell, path, poly, line, g, op, grad, vgrad, glow, candle, samovar, cup, lampada
import artlib

CREAM, GOLD, BROWN, INK = "#f6ebd0", "#c79a4a", "#6b4a32", "#3a2a22"
SKIN, SKIN2 = "#ecc39b", "#d9a87c"
SKY = {"dawn": ("#fde9b8", "#f6c78c"), "day": ("#9fd0e0", "#f7efd6"), "noon": ("#7fc0da", "#fbf3da"), "gold": ("#f9d79a", "#f3a965"),
       "dusk": ("#f2a468", "#7c5c8c"), "night": ("#1c2650", "#4c4c7c"), "grey": ("#c9d0cc", "#ebe6da"), "winter": ("#d8e2e8", "#f5f0e6"),
       "rose": ("#f7c8a0", "#c9809a")}


def S(body, w=W, h=H, vig=True):
    v = ""
    if vig:
        v = (f'<defs><radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#3b2415" stop-opacity="0"/><stop offset="1" stop-color="#2a1608" stop-opacity=".38"/></radialGradient></defs>'
             f'<rect width="{w}" height="{h}" fill="url(#vg)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


def sky(kind="day", h=H):
    a, b = SKY[kind]
    return vgrad(0, 0, W, h, a, b)


def sun(x, y, r=60, col="#fff1b8", halo=.55):
    return glow(x, y, r * 4.2, "#ffe7a0", halo) + circ(x, y, r, col)


def moonw(x, y, r=60):
    return glow(x, y, r * 4, "#ffe9b0", .5) + circ(x, y, r, "#f6e2a8") + circ(x - r*.3, y - r*.2, r*.16, "#e8cd8a", op(.6)) + circ(x + r*.25, y + r*.25, r*.11, "#e8cd8a", op(.6))


def clouds(seed, n=5, y0=60, y1=260, col="#ffffff", o=.75, s=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, k = r.uniform(0, W), r.uniform(y0, y1), r.uniform(.7, 1.4) * s
        for dx, dy, rx, ry in ((0, 0, 110, 32), (-70, 10, 70, 24), (80, 8, 82, 26), (20, -22, 70, 28)):
            out += ell(x + dx * k, y + dy * k, rx * k, ry * k, col, op(o))
    return out


def stars(seed, n=70, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2.4), "#fff6dc", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def rolling(y, amp, col, seed, bottom=H, n=7):
    r = R(seed)
    xs = [-100 + i * (W + 200) / n for i in range(n + 1)]
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]:.0f} {bottom} L{xs[0]:.0f} {ys[0]:.0f} "
    for i in range(1, len(xs)):
        mx = (xs[i - 1] + xs[i]) / 2
        d += f"C{mx:.0f} {ys[i-1]:.0f} {mx:.0f} {ys[i]:.0f} {xs[i]:.0f} {ys[i]:.0f} "
    return path(d + f"L{xs[-1]:.0f} {bottom} Z", col)


def meadow(y, c1="#a9bf62", c2="#6f8a40", seed=1, flowers=True):
    out = vgrad(0, y, W, H - y, c1, c2)
    if flowers:
        r = R(seed)
        for _ in range(int((H - y) / 7)):
            fx, fy = r.uniform(0, W), r.uniform(y + 20, H - 6)
            out += circ(fx, fy, r.uniform(2, 4.6), r.choice(("#fff3c4", "#f2b8c0", "#ffffff", "#f4d35e")), op(f"{r.uniform(.5, .95):.2f}"))
    return out


def fields(y, seed=2, cols=("#d9b95a", "#c9a447", "#b9c46a", "#e1c97a")):
    r = R(seed)
    out = ""
    x = -40
    while x < W:
        w = r.uniform(180, 340)
        out += poly([(x, y), (x + w, y), (x + w + r.uniform(-90, 160), H), (x - 60 + r.uniform(-60, 60), H)], r.choice(cols))
        x += w
    return out


def river(y0, y1, col="#8cc0d4", hi="#d8eef2", bend=0, seed=3):
    r = R(seed)
    d = f"M{-20} {y0} C{W*.3:.0f} {y0 - 40 + bend} {W*.55:.0f} {y1 + 60 - bend} {W+20} {y1} L{W+20} {y1 + 60} C{W*.55:.0f} {y1 + 120 - bend} {W*.3:.0f} {y0 + 40 + bend} -20 {y0 + 50} Z"
    out = path(d, col)
    for _ in range(14):
        sx = r.uniform(60, W - 120)
        sy = y0 + (y1 - y0) * sx / W + r.uniform(18, 40)
        out += line(sx, sy, sx + r.uniform(40, 100), sy, hi, 3, op(.6))
    return out


def birch(x, y, s=1.0, leaf="#8cae4a", leaf2="#a9c85e", seed=1, bare=False, snow=False):
    r = R(seed)
    b = path("M-9 0 C-7 -90 -12 -170 -4 -250 L6 -250 C12 -170 8 -90 11 0 Z", "#f1e8d4")
    for i in range(7):
        yy = -r.uniform(20, 230)
        b += rect(-9 + r.uniform(-1, 3), yy, r.uniform(8, 13), 6, "#3b3030", 0, op(.75))
    b += path("M0 -150 Q40 -190 62 -230 M0 -190 Q-44 -220 -60 -265", "none", "#e9dfc9", 5)
    if not bare:
        for cx, cy, cr in ((0, -300, 66), (-58, -262, 48), (58, -268, 50), (-24, -350, 46), (34, -352, 46), (-92, -228, 30), (92, -234, 32)):
            b += circ(cx, cy, cr, snow and "#f4f2ea" or leaf) + circ(cx + cr*.22, cy - cr*.24, cr*.6, snow and "#ffffff" or leaf2, op(.8))
    else:
        for i in range(8):
            a = r.uniform(-1.2, 1.2)
            b += path(f"M0 {-200 - i*10} q{60*a:.0f} -60 {110*a:.0f} -120", "none", "#e9dfc9", 3)
    return g(b, x, y, s)


def pine(x, y, s=1.0, col="#3f5f3a", trunk="#6b4a32"):
    b = rect(-12, -70, 24, 70, trunk)
    for i, (w, h0) in enumerate(((120, 70), (100, 150), (80, 220), (56, 290))):
        b += poly([(-w, -h0), (0, -h0 - 110), (w, -h0)], col)
    return g(b, x, y, s)


def willow(x, y, s=1.0, col="#6f9248", seed=3):
    r = R(seed)
    b = path("M-26 0 L-14 -190 L16 -190 L24 0 Z", "#5a4332")
    for _ in range(30):
        x1, y1 = r.uniform(-130, 130), r.uniform(-120, -20)
        b += path(f"M{x1*.1:.0f} -200 Q{x1*.9:.0f} -330 {x1:.0f} {y1:.0f}", "none", col, r.choice((4, 6, 8)), op(.85))
    return g(b + ell(0, -250, 120, 60, col, op(.8)), x, y, s)


def bush(x, y, s=1.0, col="#6b8c3e", berries=None, seed=1):
    r = R(seed)
    b = "".join(circ(r.uniform(-60, 60), -r.uniform(10, 60), r.uniform(24, 42), col) for _ in range(7))
    if berries:
        b += "".join(circ(r.uniform(-70, 70), -r.uniform(10, 70), 5, berries) for _ in range(14))
    return g(b, x, y, s)


def lilac(x, y, s=1.0):
    return bush(x, y, s, "#7fa04c", "#b79ad0", 5) + g("".join(circ(dx, dy, 9, c) for dx, dy, c in ((-30, -70, "#c4a8dc"), (10, -90, "#b494cf"), (40, -60, "#cdb4e2"), (-5, -50, "#b494cf"))), x, y, s)


def haystack(x, y, s=1.0, col="#d7b45a"):
    b = path("M-90 0 Q-100 -60 -50 -110 Q0 -170 50 -110 Q100 -60 90 0 Z", col) + path("M-70 -20 Q0 -50 70 -20", "none", "#b8933e", 4) + path("M-50 -60 Q0 -90 50 -60", "none", "#b8933e", 4)
    return g(b, x, y, s)


def fence(y, x0=0, x1=W, h=60, col="#a67c4e", step=34, seed=2):
    r = R(seed)
    b = "".join(rect(x, y - h + r.uniform(-6, 4), 12, h + r.uniform(0, 8), col, 3) + poly([(x, y - h), (x + 6, y - h - 9), (x + 12, y - h)], col) for x in range(int(x0), int(x1), step))
    return b + rect(x0, y - h * .72, x1 - x0, 7, col) + rect(x0, y - h * .3, x1 - x0, 7, col)


def wattle(y, x0=0, x1=W, h=70, col="#b08a52", seed=4):
    r = R(seed)
    b = ""
    for x in range(int(x0), int(x1), 26):
        b += rect(x, y - h, 6, h, "#8a6a3e")
    for k in range(4):
        d = f"M{x0} {y - h + 10 + k * 16} " + "".join(f"q13 {(-8 if i % 2 else 8)} 26 0 " for i in range(int((x1 - x0) / 26)))
        b += path(d, "none", col, 6)
    return b


def smoke(x, y, s=1.0, col="#efe9f2"):
    return g(path("M0 0 c-30 -34 30 -56 4 -96 c-24 -36 18 -52 10 -90", "none", col, 14, op(.5)), x, y, s)


def izba(x, y, s=1.0, wall="#a8743f", roof="#cfa84e", door=True, open_door=False, smokes=False, lean=0, shutters="#4f7fa8"):
    """Log hut; (x, y) = bottom left, 300 wide."""
    b = rect(0, -150, 300, 150, wall)
    for i in range(1, 6):
        b += line(0, -150 + i * 25, 300, -150 + i * 25, "#7d5128", 3, op(.8))
    b += poly([(-24, -145), (150, -250), (324, -145)], roof) + poly([(-24, -145), (150, -250), (324, -145), (300, -140), (150, -232), (0, -140)], "#b38a36", op(.8))
    for i in range(10):
        b += line(-10 + i * 34, -150, 36 + i * 30, -225 + abs(5 - i) * 6, "#a47e30", 3, op(.7))
    b += rect(70, -118, 54, 56, "#fbe9b0") + rect(60, -128, 74, 8, shutters) + rect(60, -62, 74, 8, shutters) + rect(60, -128, 8, 74, shutters) + rect(126, -128, 8, 74, shutters)
    b += line(97, -118, 97, -62, shutters, 4) + line(70, -90, 124, -90, shutters, 4)
    if door:
        b += rect(200, -108, 52, 108, "#6b4426" if not open_door else "#2a1a10", 3) + (poly([(200, -108), (222, -100), (222, -4), (200, 0)], "#7a5030") if open_door else "")
    if smokes:
        b += smoke(230, -240, 1.0)
        b += rect(214, -270, 34, 40, "#8a5a34")
    return g(b, x, y, s)


def manor(x, y, s=1.0, lit=False, gallery=True, sag=True, window_light=False, lean=0):
    """The Oblomovs' wooden house, front view; (x, y) = bottom left, 700 wide, ~420 tall."""
    wall, trim, roof = "#d2b87c", "#f4ecd2", "#6f5a3a"
    b = rect(0, -250, 700, 250, wall)
    for i in range(1, 10):
        b += line(0, -250 + i * 25, 700, -250 + i * 25, "#b99a5c", 2, op(.8))
    b += poly([(-40, -245), (120, -380), (580, -380), (740, -245)], roof) + path("M-30 -245 L120 -372 L580 -372 L730 -245", "none", "#5a4730", 4)
    if sag:
        b += path("M120 -380 Q350 -360 580 -380 L580 -372 Q350 -350 120 -372 Z", "#5a4730")
    for mx, my, mr in ((200, -352, 26), (300, -346, 34), (460, -352, 28), (560, -360, 18)):
        b += ell(mx, my, mr, 8, "#86a850", op(.9))
    for i in range(4):
        wx = 70 + i * 150
        glass = "#ffe7a0" if (lit or window_light) else "#a9cbd2"
        b += rect(wx - 8, -208, 76, 96, trim) + rect(wx, -200, 60, 80, glass) + line(wx + 30, -200, wx + 30, -120, trim, 5) + line(wx, -160, wx + 60, -160, trim, 5)
        b += rect(wx - 22, -208, 14, 96, "#5c7a52") + rect(wx + 68, -208, 14, 96, "#5c7a52")
    b += rect(0, -20, 700, 20, "#9a7c4a") + rect(300, -118, 100, 118, "#6b4426") + rect(285, -126, 130, 10, trim)
    if gallery:
        b += rect(-10, -262, 720, 10, "#8a6a3e") + "".join(rect(i, -262 - 46, 8, 46, "#8a6a3e") for i in range(0, 700, 44)) + rect(-10, -312, 720, 8, "#8a6a3e")
    # porch
    b += rect(290, -26, 120, 10, "#8a6a3e") + rect(280, -10, 140, 10, "#8a6a3e") + rect(280, 0, 140, 8, "#7a5a30")
    return g(b, x, y, s, e=f'transform-origin="0 0"') if False else g(b, x, y, s)


def church(x, y, s=1.0, col="#f2ecd8", dome="#4f8a8a"):
    b = rect(-60, -160, 120, 160, col) + rect(-34, -250, 68, 90, col)
    b += path("M-40 -250 C-62 -290 -28 -310 0 -352 C28 -310 62 -290 40 -250 Z", dome) + line(0, -352, 0, -388, GOLD, 4) + line(-10, -372, 10, -372, GOLD, 4)
    b += rect(70, -220, 40, 220, col) + poly([(66, -218), (90, -290), (114, -218)], dome) + rect(-28, -120, 20, 60, "#7a5a3a", 8) + rect(8, -120, 20, 60, "#7a5a3a", 8)
    return g(b, x, y, s)


def well(x, y, s=1.0):
    b = rect(-44, -50, 88, 50, "#a8865a") + rect(-50, -56, 100, 10, "#8a6a3e") + rect(-52, -150, 8, 100, "#8a6a3e") + rect(44, -150, 8, 100, "#8a6a3e") + poly([(-64, -148), (0, -190), (64, -148)], "#8a6a3e") + line(0, -150, 0, -90, "#4a3a2a", 3) + rect(-10, -92, 20, 22, "#6b4426")
    return g(b, x, y, s)


def cartw(x, y, s=1.0, barrel=False, hay=False):
    b = rect(-90, -80, 190, 36, "#a67c4e") + rect(-90, -110, 10, 36, "#8a6a3e") + rect(90, -110, 10, 36, "#8a6a3e")
    for wx in (-50, 60):
        b += circ(wx, -26, 34, "none", 'stroke="#5a3d22" stroke-width="8"') + circ(wx, -26, 5, "#5a3d22") + "".join(line(wx, -26, wx + 34 * math.cos(a), -26 + 34 * math.sin(a), "#5a3d22", 3) for a in (0, 1, 2, 3, 4, 5))
    if barrel:
        b += rect(-60, -190, 110, 110, "#8c5a30", 14) + rect(-60, -165, 110, 8, "#4a3220") + rect(-60, -120, 110, 8, "#4a3220") + ell(-5, -190, 55, 12, "#a8743f")
    if hay:
        b += path("M-92 -80 Q-70 -170 0 -165 Q80 -170 102 -80 Z", "#d7b45a")
    b += line(100, -70, 190, -96, "#6b4426", 8)
    return g(b, x, y, s)


# ------------------------------------------------------------------ animals
def dog(x, y, s=1.0, col="#8a6a48", flip=1, howl=False, sit=False):
    b = ell(0, -40, 46, 24, col) + circ(46, -62 if not howl else -92, 20, col) + poly([(58, -76 if not howl else -108), (80, -62 if not howl else -118), (60, -62 if not howl else -92)], col)
    b += poly([(44, -80), (54, -108), (62, -80)], "#6b4a2e") + path("M-44 -48 q-30 -12 -34 -40", "none", col, 9) + "".join(rect(i, -30, 10, 30, col) for i in (-30, -10, 20, 36))
    b += circ(54, -64 if not howl else -94, 3, INK)
    return g(b, x, y, s, flip)


def hen(x, y, s=1.0, col="#b8743a", flip=1):
    b = ell(0, -26, 28, 20, col) + circ(26, -48, 12, col) + poly([(36, -48), (48, -44), (36, -42)], "#e8b040") + path("M-26 -30 q-14 -14 -8 -30 q10 12 16 20", col) + circ(28, -50, 2, INK) + path("M24 -60 q4 -10 8 0 q4 -10 8 4", "#c0392b", "#c0392b", 2) + line(-4, -8, -4, 6, "#e8b040", 3) + line(8, -8, 8, 6, "#e8b040", 3)
    return g(b, x, y, s, flip)


def chick(x, y, s=1.0):
    return g(circ(0, -12, 11, "#f4d35e") + circ(10, -22, 7, "#f4d35e") + poly([(15, -22), (22, -20), (15, -18)], "#e8903a"), x, y, s)


def cow(x, y, s=1.0, col="#f0e6d0", spot="#8a5a34", flip=1):
    b = rect(-90, -130, 180, 80, col, 24) + ell(-20, -92, 26, 18, spot) + ell(50, -108, 20, 14, spot) + "".join(rect(i, -64, 14, 64, col) for i in (-76, -50, 38, 64))
    b += rect(80, -150, 54, 54, col, 14) + ell(120, -104, 22, 14, "#e9b9a0") + poly([(88, -150), (80, -178), (100, -154)], col) + poly([(120, -150), (130, -178), (136, -150)], col) + circ(118, -128, 3, INK)
    b += path("M-90 -120 q-24 20 -18 60", "none", col, 8) + circ(-108, -60, 8, spot)
    return g(b, x, y, s, flip)


def goat(x, y, s=1.0, flip=1, col="#efe8dc"):
    b = rect(-50, -90, 100, 50, col, 18) + "".join(rect(i, -48, 8, 48, col) for i in (-44, -26, 20, 38)) + rect(42, -118, 34, 40, col, 10) + path("M52 -118 q-4 -30 14 -34 M68 -118 q10 -26 24 -26", "none", "#7a6a50", 5) + path("M72 -82 q-4 24 6 24", "none", col, 6) + circ(66, -100, 3, INK)
    return g(b, x, y, s, flip)


def horse(x, y, s=1.0, col="#d9d2c4", mane="#6b5a4a", flip=1, patch=None):
    b = ell(0, -150, 100, 52, col) + path("M70 -170 L124 -250 L152 -236 L112 -150 Z", col) + ell(152, -240, 38, 24, col) + poly([(132, -254), (140, -284), (150, -252)], col) + circ(160, -246, 4, INK)
    if patch:
        b += ell(-30, -160, 36, 24, patch) + ell(90, -230, 14, 10, patch)
    b += path("M80 -178 Q100 -270 130 -262", "none", mane, 12) + path("M-96 -170 Q-150 -150 -130 -80", "none", mane, 14)
    b += "".join(rect(i, -112, 16, 112, col) + rect(i, -14, 18, 14, "#4a3a2a") for i in (-70, -44, 44, 70))
    return g(b, x, y, s, flip)


def sheep(x, y, s=1.0, flip=1):
    b = "".join(circ(dx, dy, 24, "#f4efe4") for dx, dy in ((-26, -52), (0, -62), (26, -52), (-14, -36), (14, -36))) + circ(48, -58, 16, "#3a2c24") + "".join(rect(i, -28, 7, 28, "#3a2c24") for i in (-24, -6, 12, 28))
    return g(b, x, y, s, flip)


def bear(x, y, s=1.0, flip=1, col="#5a3c28"):
    b = ell(0, -150, 80, 110, col) + circ(10, -280, 54, col) + circ(-26, -326, 18, col) + circ(48, -326, 18, col) + ell(34, -268, 24, 18, "#c9a47a") + circ(40, -278, 6, INK) + circ(8, -292, 4, "#f5d36a") + circ(30, -292, 4, "#f5d36a")
    b += path("M60 -210 Q130 -170 130 -110", "none", col, 34) + path("M-60 -210 Q-110 -170 -96 -110", "none", col, 34) + rect(-60, -60, 46, 60, col, 14) + rect(10, -60, 30, 40, "#b8905a", 6) + rect(14, -20, 22, 20, "#7a5a3a")
    return g(b, x, y, s, flip)


def cat(x, y, s=1.0, col="#a0a0a0", flip=1):
    b = ell(0, -26, 34, 20, col) + circ(34, -44, 15, col) + poly([(26, -54), (30, -74), (38, -56)], col) + poly([(40, -56), (50, -72), (48, -50)], col) + path("M-34 -26 q-30 -4 -26 -34", "none", col, 8) + circ(38, -46, 2, INK)
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ people
def head(x, y, r=24, skin=SKIN, eyes=True, shut=False, smile=True, cheeks=True):
    b = circ(x, y, r, skin)
    if cheeks:
        b += circ(x - r * .5, y + r * .25, r * .22, "#e88f86", op(.5)) + circ(x + r * .5, y + r * .25, r * .22, "#e88f86", op(.5))
    if eyes:
        if shut:
            b += path(f"M{x-r*.55:.1f} {y-r*.05:.1f} q{r*.2:.1f} {r*.2:.1f} {r*.4:.1f} 0 M{x+r*.15:.1f} {y-r*.05:.1f} q{r*.2:.1f} {r*.2:.1f} {r*.4:.1f} 0", "none", INK, max(1.5, r * .07))
        else:
            b += circ(x - r * .33, y - r * .05, r * .09, INK) + circ(x + r * .33, y - r * .05, r * .09, INK)
    if smile:
        b += path(f"M{x-r*.3:.1f} {y+r*.4:.1f} q{r*.3:.1f} {r*.25:.1f} {r*.6:.1f} 0", "none", "#9a4a3a", max(1.5, r * .06))
    return b


def woman(x, y, s=1.0, dress="#b2574a", apron="#f2e6cc", kerchief="#c9a232", skin=SKIN, hair="#6b4a2a", flip=1, arms="down", old=False, shut=False, face=True, shawl=None, sit=False, arm_pts=None):
    """Peasant or lady; feet at (x, y); about 290 tall."""
    b = path("M-64 0 C-60 -50 -40 -110 -28 -150 L28 -150 C40 -110 60 -50 64 0 Z", dress)
    if apron:
        b += path("M-34 -110 L34 -110 L48 0 L-48 0 Z", apron, e=op(.95))
    b += path("M-30 -150 Q-34 -200 -22 -222 L22 -222 Q34 -200 30 -150 Z", dress)
    if shawl:
        b += path("M-34 -216 Q0 -240 34 -216 L44 -150 Q0 -120 -44 -150 Z", shawl)
    # arms
    if arm_pts:
        (ax, ay), (bx, by_) = arm_pts
        b += path(f"M-24 -208 Q{-40 + ax*.5:.0f} {-160 + ay*.5:.0f} {ax:.0f} {ay:.0f}", "none", dress, 15) + circ(ax, ay, 8, skin)
        b += path(f"M24 -208 Q{40 + bx*.5:.0f} {-160 + by_*.5:.0f} {bx:.0f} {by_:.0f}", "none", dress, 15) + circ(bx, by_, 8, skin)
    elif arms == "up":
        b += path("M-24 -208 Q-70 -250 -58 -300", "none", dress, 15) + circ(-58, -304, 8, skin) + path("M24 -208 Q70 -250 58 -300", "none", dress, 15) + circ(58, -304, 8, skin)
    elif arms == "out":
        b += path("M-24 -208 Q-70 -190 -84 -150", "none", dress, 15) + circ(-86, -146, 8, skin) + path("M24 -208 Q70 -190 84 -150", "none", dress, 15) + circ(86, -146, 8, skin)
    elif arms == "fold":
        b += path("M-24 -208 Q-40 -160 -4 -150 M24 -208 Q40 -160 4 -150", "none", dress, 15) + circ(0, -150, 9, skin)
    else:
        b += path("M-24 -208 Q-42 -170 -34 -128", "none", dress, 15) + circ(-34, -124, 8, skin) + path("M24 -208 Q42 -170 34 -128", "none", dress, 15) + circ(34, -124, 8, skin)
    b += rect(-8, -232, 16, 18, skin)
    b += head(0, -250, 26, skin, eyes=face, shut=shut, smile=face)
    if kerchief:
        b += path("M-28 -252 Q-30 -292 2 -292 Q32 -292 28 -252 Q10 -274 -28 -252 Z", kerchief) + poly([(-26, -250), (-44, -222), (-18, -236)], kerchief)
    elif hair:
        b += path("M-27 -252 Q-30 -290 2 -288 Q32 -288 27 -252 Q4 -276 -27 -252 Z", hair) + circ(0, -292, 14, hair)
    if old:
        b += path("M-14 -236 q6 4 12 0", "none", "#a07a5a", 2)
    return g(b, x, y, s, flip)


def man(x, y, s=1.0, shirt="#b8433a", trousers="#3f4a60", boots="#2a1d16", skin=SKIN, hair="#6b4a2a", beard=None, cap=None, flip=1, arms="down", shut=False, face=True, robe=None, apron=None, sit=False, arm_pts=None, bald=False):
    """Peasant, servant or master; feet at (x, y); about 300 tall."""
    b = rect(-30, -110, 24, 102, trousers) + rect(6, -110, 24, 102, trousers) + rect(-34, -16, 30, 16, boots, 5) + rect(4, -16, 32, 16, boots, 5)
    if robe:
        b += path("M-44 0 L-36 -210 Q0 -228 36 -210 L46 0 Z", robe)
        b += line(0, -200, 0, -4, "#00000022", 3) + rect(-38, -130, 76, 10, "#f0d9a0")
    else:
        b += path("M-38 -60 L-34 -210 Q0 -230 34 -210 L38 -60 Z", shirt) + rect(-38, -124, 76, 9, "#e9cf7a")
    if apron:
        b += path("M-30 -116 L30 -116 L34 -30 L-34 -30 Z", apron)
    sl = robe or shirt
    if arm_pts:
        (ax, ay), (bx, by_) = arm_pts
        b += path(f"M-34 -204 Q{-50 + ax*.5:.0f} {-150 + ay*.5:.0f} {ax:.0f} {ay:.0f}", "none", sl, 18) + circ(ax, ay, 9, skin)
        b += path(f"M34 -204 Q{50 + bx*.5:.0f} {-150 + by_*.5:.0f} {bx:.0f} {by_:.0f}", "none", sl, 18) + circ(bx, by_, 9, skin)
    elif arms == "up":
        b += path("M-34 -204 Q-80 -250 -66 -310", "none", sl, 18) + circ(-66, -314, 9, skin) + path("M34 -204 Q80 -250 66 -310", "none", sl, 18) + circ(66, -314, 9, skin)
    elif arms == "out":
        b += path("M-34 -204 Q-86 -190 -96 -140", "none", sl, 18) + circ(-98, -136, 9, skin) + path("M34 -204 Q86 -190 96 -140", "none", sl, 18) + circ(98, -136, 9, skin)
    elif arms == "back":
        b += path("M-34 -204 Q-52 -150 -22 -110", "none", sl, 18) + path("M34 -204 Q52 -150 22 -110", "none", sl, 18) + circ(0, -108, 10, skin)
    else:
        b += path("M-34 -204 Q-52 -160 -44 -112", "none", sl, 18) + circ(-44, -108, 9, skin) + path("M34 -204 Q52 -160 44 -112", "none", sl, 18) + circ(44, -108, 9, skin)
    b += rect(-9, -236, 18, 20, skin) + head(0, -262, 28, skin, eyes=face, shut=shut, smile=face)
    if not bald:
        b += path("M-29 -268 Q-32 -306 0 -306 Q32 -306 29 -268 Q0 -292 -29 -268 Z", hair)
    if beard:
        b += path("M-24 -256 Q0 -196 24 -256 Q0 -240 -24 -256 Z", beard)
    if cap:
        b += path("M-31 -274 Q0 -318 31 -274 Z", cap) + rect(-33, -278, 66, 9, cap)
    return g(b, x, y, s, flip)


def boy(x, y, s=1.0, shirt="#5b8fb9", pants="#8a6a48", hair="#e8c070", flip=1, arms="down", shut=False, face=True, run=False, cap=None, robe=None):
    """Ilyusha: about 190 tall at s=1, big round head."""
    b = ""
    if run:
        b += path("M-14 -70 L-40 -8 M14 -70 L48 -22", "none", pants, 22) + rect(-60, -16, 32, 14, "#3a2a22", 5) + rect(40, -34, 32, 14, "#3a2a22", 5)
    else:
        b += rect(-20, -76, 17, 70, pants) + rect(3, -76, 17, 70, pants) + rect(-24, -14, 24, 14, "#3a2a22", 5) + rect(0, -14, 26, 14, "#3a2a22", 5)
    b += path("M-30 -66 L-26 -134 Q0 -146 26 -134 L30 -66 Z", robe or shirt) + rect(-30, -90, 60, 8, "#e9cf7a")
    if arms == "up":
        b += path("M-26 -130 Q-62 -160 -54 -196", "none", shirt, 14) + circ(-54, -200, 7, SKIN) + path("M26 -130 Q62 -160 54 -196", "none", shirt, 14) + circ(54, -200, 7, SKIN)
    elif arms == "out":
        b += path("M-26 -130 Q-64 -120 -78 -92", "none", shirt, 14) + circ(-80, -88, 7, SKIN) + path("M26 -130 Q64 -120 78 -92", "none", shirt, 14) + circ(80, -88, 7, SKIN)
    elif arms == "run":
        b += path("M-26 -130 Q-60 -110 -64 -150", "none", shirt, 14) + circ(-64, -154, 7, SKIN) + path("M26 -130 Q60 -110 64 -76", "none", shirt, 14) + circ(64, -72, 7, SKIN)
    else:
        b += path("M-26 -130 Q-40 -104 -32 -84", "none", shirt, 14) + circ(-32, -80, 7, SKIN) + path("M26 -130 Q40 -104 32 -84", "none", shirt, 14) + circ(32, -80, 7, SKIN)
    b += rect(-6, -146, 12, 14, SKIN) + head(0, -172, 32, SKIN, eyes=face, shut=shut, smile=face)
    b += path("M-33 -176 Q-34 -214 0 -212 Q34 -214 33 -176 Q10 -196 -33 -176 Z", hair)
    if cap:
        b += path("M-34 -184 Q0 -224 34 -184 Z", cap)
    return g(b, x, y, s, flip)


def sleeper(x, y, s=1.0, shirt="#b8433a", flip=1, kerchief=None, cover=None, snore=True, woman_=False):
    """Someone asleep, lying on the ground facing up; (x, y) = ground under the head."""
    b = rect(-8, -34, 190, 34, cover or shirt, 16) + rect(168, -26, 70, 20, "#3f4a60", 8) + rect(232, -22, 26, 16, "#2a1d16", 6)
    b += circ(0, -42, 30, SKIN) + path("M-28 -48 Q-24 -80 6 -76 Q28 -72 26 -50 Q0 -62 -28 -48 Z", kerchief or "#7a5a36") + head(0, -42, 30, SKIN, shut=True, smile=False, cheeks=True)
    if snore:
        b += g("".join(f'<text x="{40 + i*26}" y="{-80 - i*28}" font-family="Georgia,serif" font-size="{26 + i*8}" fill="#fff" opacity="{.85 - i*.18}">z</text>' for i in range(3)), 0, 0, 1)
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ interiors
def room(wall1="#d9b57c", wall2="#b88a52", floor="#a3703f", fy=640, planks=True):
    out = vgrad(0, 0, W, fy, wall1, wall2)
    if planks:
        out += "".join(line(x, 0, x, fy, "#8a5e34", 2, op(.35)) for x in range(0, W, 120))
    out += vgrad(0, fy, W, H - fy, floor, "#6f4624") + rect(0, fy - 6, W, 14, "#7a4f2a")
    for i in range(-10, 11):
        out += line(800 + i * 90, fy, 800 + i * 240, H, "#5a3a1e", 2, op(.45))
    return out


def window(x, y, w, h, view="", day=True, curtain="#d9776a", sk=None):
    _id = artlib._ids
    _id[0] += 1
    c = f"cw{_id[0]}"
    a, b_ = sk or (SKY["day"] if day else SKY["night"])
    out = rect(x - 16, y - 16, w + 32, h + 32, "#f2e8cc") + f'<defs><clipPath id="{c}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{c})">' + vgrad(x, y, w, h, a, b_) + view + "</g>"
    out += rect(x + w / 2 - 5, y, 10, h, "#f2e8cc") + rect(x, y + h * .42, w, 9, "#f2e8cc") + rect(x - 24, y + h + 12, w + 48, 16, "#e7dbb8")
    if curtain:
        out += path(f"M{x-28} {y-24} L{x+34} {y-24} Q{x+28} {y+h*.5} {x+6} {y+h*.7} L{x-28} {y+h*.7} Z", curtain) + path(f"M{x+w+28} {y-24} L{x+w-34} {y-24} Q{x+w-28} {y+h*.5} {x+w-6} {y+h*.7} L{x+w+28} {y+h*.7} Z", curtain)
    return out


def icon_corner(x, y, s=1.0):
    b = rect(-120, 4, 240, 12, "#7a5030") + rect(-130, -120, 260, 6, "#f4e8c8", 0, op(.8)) + rect(-130, -120, 8, 130, "#f4e8c8", 0, op(.8)) + rect(122, -120, 8, 130, "#f4e8c8", 0, op(.8))
    for xx, w, h in ((-110, 66, 94), (-34, 76, 114), (46, 64, 94)):
        b += rect(xx, -h, w, h, GOLD) + rect(xx + 6, -h + 6, w - 12, h - 12, "#6a3a22") + circ(xx + w / 2, -h * .62, w * .17, "#e7be86") + path(f"M{xx+w*.2:.0f} {-h*.12:.0f} Q{xx+w/2:.0f} {-h*.66:.0f} {xx+w*.8:.0f} {-h*.12:.0f} Z", "#b8433a")
    b += g(artlib.lampada(0, 0, 1.0), 0, 60, .8)
    return g(b, x, y, s)


def stove(x, y, s=1.0, fire=False, w=300, h=420):
    b = rect(0, -h, w, h, "#f3ecdc") + rect(-12, -h - 18, w + 24, 22, "#d8cfb8") + rect(-8, -22, w + 16, 22, "#b7a98a")
    b += rect(w * .3, -h * .38, w * .4, h * .26, "#2a1a14", 40) + rect(w * .08, -h * .85, w * .84, 10, "#d8cfb8")
    for i in range(3):
        b += rect(20 + i * (w - 40) / 3, -h * .95 + 14, 50, 50, "#4f7fa8", 6) if False else ""
    if fire:
        b += glow(w / 2, -h * .25, 150, "#ff9a4a", .8) + path(f"M{w*.4:.0f} {-h*.15:.0f} q10 -60 30 -30 q10 -40 34 30 Z", "#ffb35a")
    return g(b, x, y, s)


def sofa(x, y, w=520, col="#6f8aa8", s=1.0):
    b = rect(0, -150, w, 150, col, 26) + rect(-24, -110, 54, 112, "#5a7490", 20) + rect(w - 30, -110, 54, 112, "#5a7490", 20) + rect(14, -230, w - 28, 100, "#7c98b4", 26)
    b += "".join(circ(40 + i * 54, -178, 4, "#d9e4ee", op(.6)) for i in range(int((w - 80) / 54)))
    b += rect(30, -6, 20, 24, "#3a2a22") + rect(w - 50, -6, 20, 24, "#3a2a22")
    return g(b, x, y, s)


def armchair(x, y, s=1.0, col="#a0805a", cover="#efe7d3", covered=True, flip=1):
    b = rect(-60, -130, 120, 130, col, 14) + rect(-52, -250, 104, 130, col, 16) + rect(-74, -150, 24, 110, col, 10) + rect(50, -150, 24, 110, col, 10)
    if covered:
        b = rect(-62, -130, 124, 130, cover, 16) + rect(-54, -252, 108, 130, cover, 18) + rect(-76, -152, 26, 112, cover, 10) + rect(50, -152, 26, 112, cover, 10) + path("M-60 -130 q60 24 120 0", "none", "#d9ccb0", 3)
    return g(b, x, y, s, flip)


def stool(x, y, s=1.0, col="#8a5a30"):
    return g(rect(-36, -60, 72, 12, col) + rect(-30, -50, 8, 50, col) + rect(22, -50, 8, 50, col), x, y, s)


def tablew(x, y, w=520, top="#a8743f", cloth=None, h=100):
    b = rect(x - w / 2, y, w, 22, cloth or top, 6) + rect(x - w / 2 + 24, y + 22, 18, h, "#6f4624") + rect(x + w / 2 - 42, y + 22, 18, h, "#6f4624")
    if cloth:
        b += path(f"M{x-w/2} {y+16} L{x-w/2+8} {y+70} L{x+w/2-8} {y+70} L{x+w/2} {y+16} Z", cloth, e=op(.9))
    return b


def plate(x, y, r=40, food="#d99a4a"):
    return ell(x, y, r, r * .3, "#f4f0e4") + ell(x, y - 3, r * .75, r * .2, food)


def pie(x, y, s=1.0):
    b = ell(0, 0, 150, 34, "#a8743f") + path("M-130 0 Q-130 -70 0 -80 Q130 -70 130 0 Z", "#d99a4a") + path("M-110 -10 Q0 -60 110 -10", "none", "#f4c070", 8) + "".join(path(f"M{i} -50 l16 -22 l16 22", "none", "#b87a30", 5) for i in range(-80, 80, 40))
    return g(b, x, y, s)


def candle_w(x, y, s=1.0):
    return candle(x, y, s, True, "#b8903a")


def bubble(cx, cy, rx, ry, content="", col="#fff6dc"):
    """A dream/tale vision: a soft oval with the picture inside."""
    _id = artlib._ids
    _id[0] += 1
    c = f"bb{_id[0]}"
    return (glow(cx, cy, max(rx, ry) * 1.5, "#ffe8b0", .35) + f'<defs><clipPath id="{c}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath></defs>'
            + f'<g clip-path="url(#{c})">' + rect(cx - rx, cy - ry, rx * 2, ry * 2, col) + content + "</g>" + ell(cx, cy, rx, ry, "none", f'stroke="{GOLD}" stroke-width="6"'))


def rain(seed, n=240, col="#dfeaf0"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, k = r.uniform(0, W + 100), r.uniform(0, H), r.uniform(26, 56)
        out += line(x, y, x - k * .3, y + k, col, 2, op(f"{r.uniform(.3, .7):.2f}"))
    return out


def snowfall(seed, n=160, o=.9):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 6), "#ffffff", op(f"{r.uniform(.4, o):.2f}")) for _ in range(n))


def snow_ground(y, c1="#f6f3ea", c2="#d9e2ea", seed=2):
    out = vgrad(0, y, W, H - y, c1, c2)
    r = R(seed)
    for _ in range(26):
        out += ell(r.uniform(0, W), r.uniform(y + 20, H), r.uniform(40, 120), r.uniform(4, 12), "#c4d2de", op(.5))
    return out


def sunbeams(x, y, n=9, o=.16, col="#fff1b8", spread=1.0):
    out = ""
    for i in range(n):
        a = math.radians(70 + i * (40 * spread) / n)
        out += poly([(x, y), (x + 1800 * math.cos(a) - 40, y + 1800 * math.sin(a)), (x + 1800 * math.cos(a + .05) + 40, y + 1800 * math.sin(a + .05))], col, op(o))
    return out


def sparks(x, y, seed=3, n=8):
    r = R(seed)
    return "".join(circ(x + r.uniform(-30, 30), y - r.uniform(0, 70), r.uniform(2, 4), "#ffd070", op(.9)) for _ in range(n))


def tree(x, y, s=1.0, leaf="#6f8f3e", leaf2="#8aab50", trunk="#6b4a32", seed=1):
    r = R(seed)
    b = path("M-20 0 C-10 -80 -26 -130 -8 -190 L12 -190 C6 -120 24 -70 24 0 Z", trunk)
    for cx, cy, cr in ((0, -260, 100), (-100, -228, 76), (100, -236, 80), (-50, -320, 70), (60, -324, 70), (-160, -196, 46), (160, -200, 48)):
        b += circ(cx, cy, cr, leaf) + circ(cx + cr * .2, cy - cr * .25, cr * .6, leaf2, op(.75))
    return g(b, x, y, s)
