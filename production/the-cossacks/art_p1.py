#!/usr/bin/env python3
"""The Cossacks, pictures 01-20 (Moscow, the road south, arrival at the stanitsa)."""
from chars import *
import math

_p1n = [0]


# ---------------------------------------------------------------- small helpers
def p1_fade(y0, y1, col, o0, o1, x=0, w=W):
    _p1n[0] += 1
    i = f"p1f{_p1n[0]}"
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="{o0}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="{o1}"/></linearGradient></defs>' + rect(x, y0, w, y1 - y0, f"url(#{i})"))


def p1_haze(col="#fff4e0", o=.45):
    _p1n[0] += 1
    i = f"p1h{_p1n[0]}"
    return (f'<defs><radialGradient id="{i}" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="{o}"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#{i})"/>')


def p1_pt(X, Y, s, flip, lx, ly): return X + lx * s * flip, Y + ly * s


def p1_mouth(X, Y, s, flip=1, tall=1.0, sit=False):
    hip = -100 if sit else -140 * tall
    return p1_pt(X, Y, s, flip, 30, hip - 122 * tall - 26)


def p1_breath(X, Y, s, flip=1, tall=1.0, sit=False, o=.55):
    mx, my = p1_mouth(X, Y, s, flip, tall, sit)
    return "".join(circ(mx + flip * (10 + k * 15) * s, my - k * 4 * s, (5 + k * 3) * s, "#ffffff", op(f"{o - k * .13:.2f}")) for k in range(3))


def p1_fur(X, Y, s, flip=1, col="#a39a8c", tall=1.0, sit=False):
    sh = (-100 if sit else -140 * tall) - 122 * tall
    x, y = p1_pt(X, Y, s, flip, 6, sh + 2)
    return ell(x, y, 36 * s, 15 * s, col) + ell(x + flip * 4 * s, y + 8 * s, 28 * s, 10 * s, "#8a8174")


def p1_glass(x, y, s=1.0, col="#f4e6b0"):
    return g(path("M-9 -34 L9 -34 L6 -8 L-6 -8 Z", col, None, 0, op(.85)) + rect(-1.5, -8, 3, 14, "#e8e0c8") + ell(0, 6, 8, 2.5, "#e8e0c8"), x, y, s)


def p1_smoke(x, y, s=1.0, n=2, o=.35):
    out = ""
    for k in range(n):
        out += path(f"M{x+k*10*s:.0f} {y:.0f} C{x-24*s+k*10*s:.0f} {y-30*s:.0f} {x+26*s:.0f} {y-50*s:.0f} {x-4*s:.0f} {y-90*s:.0f}", "none", "#ffffff", 5 * s, op(o))
    return out


def p1_dome(x, y, r, col="#b89a50", cross="#d9bf6a"):
    b = path(f"M{x-r} {y} C{x-r*1.15} {y-r*1.0} {x-r*.25} {y-r*1.45} {x} {y-r*2.1} C{x+r*.25} {y-r*1.45} {x+r*1.15} {y-r*1.0} {x+r} {y} Z", col)
    b += ell(x - r * .3, y - r * .8, r * .12, r * .4, "#ffffff", op(.18))
    b += line(x, y - r * 2.0, x, y - r * 2.9, cross, max(3, r * .09)) + line(x - r * .3, y - r * 2.55, x + r * .3, y - r * 2.55, cross, max(3, r * .09))
    return b + rect(x - r * .8, y - 2, r * 1.6, r * .18, cross)


def p1_block(x, y, w, h, col, rows=2, cols=3, wc="#262a46", shut="#3a2c30", snow="#dde6f4", glow_win=()):
    """Stone town house; y = ground. Closed shutters or lit windows."""
    b = rect(x, y - h, w, h, col) + path(f"M{x-10} {y-h+4} Q{x+w*.25} {y-h-26} {x+w*.5} {y-h-14} T{x+w+10} {y-h+4} L{x+w+10} {y-h+20} L{x-10} {y-h+20} Z", snow)
    b += rect(x, y - 24, w, 24, "#00000030")
    wh = (h - 90) / rows * .66
    for r_ in range(rows):
        for c in range(cols):
            ww = w / cols * .52
            wx, wy = x + w * (c + .5) / cols - ww / 2, y - h + 50 + r_ * (h - 90) / rows
            if (r_, c) in glow_win:
                b += rect(wx, wy, ww, wh, "#ffc873") + line(wx + ww / 2, wy, wx + ww / 2, wy + wh, col, 4)
            else:
                b += rect(wx, wy, ww, wh, shut) + line(wx + ww / 2, wy, wx + ww / 2, wy + wh, wc, 3) + "".join(line(wx, wy + wh * k / 4, wx + ww, wy + wh * k / 4, wc, 2) for k in (1, 2, 3))
            b += rect(wx - 4, wy + wh, ww + 8, 6, snow)
    return b


def p1_lamppost(x, y, h=260, col="#1c1a26", lit=False):
    b = rect(x - 5, y - h, 10, h, col) + rect(x - 14, y - 12, 28, 12, col) + path(f"M{x-20} {y-h} L{x+20} {y-h} L{x+14} {y-h-38} L{x-14} {y-h-38} Z", "#2a3050" if not lit else "#ffc873") + path(f"M{x-24} {y-h-38} L{x} {y-h-58} L{x+24} {y-h-38} Z", col)
    return (glow(x, y - h - 20, 120, "#ffc873", .5) if lit else "") + b


def p1_fir(x, y, h, col="#10203a"):
    return "".join(path(f"M{x-h*.3*(1-k*.18):.0f} {y-h*k*.28:.0f} L{x:.0f} {y-h*(k*.28+.42):.0f} L{x+h*.3*(1-k*.18):.0f} {y-h*k*.28:.0f} Z", col) for k in range(3)) + rect(x - 4, y - 8, 8, 8, col)


def p1_poplar(x, y, h, col="#3a5a34"):
    return rect(x - 3, y - h * .25, 6, h * .25, "#2e2018") + ell(x, y - h * .6, h * .1, h * .4, col) + ell(x + h * .02, y - h * .55, h * .06, h * .3, "#4e6e3e")


def p1_range(base, seed=7, hmin=120, hmax=300, snow="#eef0f8", shade="#a9b5d6", tint="#f6c8d0", rock="#8a9ac0"):
    r = R(seed)
    peaks, x = [], -120
    sp = 150 + (hmax - hmin) * .9
    while x < W + 200:
        peaks.append((x, r.uniform(hmin, hmax), r.uniform(.55, .95))); x += r.uniform(sp * .6, sp * 1.1)
    pts = []
    xx = -60
    while xx < W + 80:
        h = max(max(ph - abs(xx - px) * sl for px, ph, sl in peaks), hmin * .25)
        pts.append((xx, base - h + r.uniform(-10, 10))); xx += 26
    d = f"M-100 {base+30} " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts) + f" L{W+100} {base+30} Z"
    out = path(d, snow)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y1 > y0 + 1:
            out += path(f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} L{x1+34:.0f} {base+30} L{x0+34:.0f} {base+30} Z", shade, None, 0, op(.42))
        elif y1 < y0 - 1 and y0 < base - hmin * .6:
            out += path(f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} L{x1-8:.0f} {y1+70:.0f} L{x0-8:.0f} {y0+70:.0f} Z", tint, None, 0, op(.5))
    out += p1_fade(base - 90, base + 30, rock, 0, .9)
    return out


def p1_clouds(seed, y0, y1, n=6, col="#ffffff", o=.6):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        for k in range(4):
            out += ell(x + k * 60 - 90, y + r.uniform(-8, 8), r.uniform(70, 130), r.uniform(14, 26), col, op(f"{o:.2f}"))
    return out


def p1_horses(hx, hs, cols, n):
    b = ""
    if n >= 3:
        b += horse(hx + 80, -30, hs * .86, 1, cols[1]) + horse(hx - 70, -26, hs * .86, 1, cols[2])
    elif n == 2:
        b += horse(hx + 60, -26, hs * .88, 1, cols[1])
    return b + horse(hx, 0, hs, 1, cols[0])


def p1_troika(x, y, s=1.0, flip=1, riders="", n=3, hs=.8, hx=560, cols=("#3a2a22", "#8a5a30", "#a89478"), body="#7a2c2a", lamp=False, box=True):
    """Post sleigh facing right (flip=-1: left). Sleigh -200..+200 at the origin, horses at hx. Riders: svg in local coordinates, feet y=-36 (passengers) / -24 (box)."""
    b = p1_horses(hx, hs, cols, n)
    a = hx + 30
    if n >= 3:
        b += path(f"M{a-8} {-150*hs/.8:.0f} C{a-40} -380 {a+70} -390 {a+52} {-180*hs/.8:.0f}", "none", "#c8963c", 9) + circ(a + 12, -332, 9, "#e0c060")
    for k in range(2):
        b += line(210, -70 - k * 16, hx + 40 * hs, -150 * hs + k * 18, "#2a1c14", 4)
    # sleigh, back part
    b += path("M-190 -52 C-200 -4 -160 0 -120 0 L150 0 C196 0 208 -34 196 -70", "none", "#1c141a", 9) + line(-110, 0, -110, -40, "#1c141a", 7) + line(60, 0, 60, -40, "#1c141a", 7) + line(150, 0, 150, -40, "#1c141a", 7)
    b += rect(-176, -48, 360, 14, "#2a1c14") + path("M-178 -48 L-172 -170 C-150 -184 -120 -176 -100 -158 L-106 -48 Z", body)
    b += rect(-150, -134, 200, 24, "#a89a82", 10) if box else ""
    if box:
        b += rect(40, -122, 150, 76, "#4a2a22") + rect(40, -122, 150, 8, GOLD)
    b += riders
    # front panel
    b += path(f"M-178 -48 L-172 -96 L110 -96 C156 -94 196 -76 206 -52 L170 -40 Z", body) + line(-172, -96, 110, -96, GOLD, 5)
    if lamp:
        b += glow(214, -92, 110, "#ffc873", .75) + rect(205, -108, 18, 24, "#ffd98a") + rect(202, -112, 24, 5, "#2a1c14")
    return g(b, x, y, s, flip)


def p1_cart(x, y, s=1.0, flip=1, riders="", hood=True, n=2, hs=.8, hx=520, cols=("#4a3228", "#7a5230")):
    b = "".join(horse(hx + 56 * k, -22 * k, hs * (1 - .1 * k), 1, cols[k]) for k in range(n - 1, -1, -1))
    for k in range(2):
        b += line(170, -118 - k * 8, hx + 50, -150 * hs, "#2a1c14", 5)
    if hood:
        b += path("M-186 -118 C-206 -330 -110 -456 0 -456 C46 -456 74 -436 84 -400 L84 -118 Z", "#d8ceb0") + "".join(path(f"M{hx_} -118 C{hx_-10} -300 {hx_+4} -420 {hx_+16} -450", "none", "#8a7a58", 4) for hx_ in (-150, -90, -30, 30))
    b += rect(-190, -84, 366, 20, "#6a4a2c") + rect(-186, -184, 12, 108, "#6a4a2c")
    b += ell(-80, -176, 70, 22, "#b09a6a") + ell(0, -170, 50, 18, "#a08a5c") + rect(60, -176, 120, 96, "#5a3a24")
    b += riders
    b += rect(-190, -132, 366, 52, "#7a5a38") + line(-190, -132, 176, -132, "#4a3020", 5)
    for wx, wr in ((-120, 56), (110, 50)):
        b += circ(wx, -wr, wr, "none", f'stroke="#3a2418" stroke-width="9"') + circ(wx, -wr, 10, "#3a2418") + "".join(
            line(wx, -wr, wx + wr * math.cos(a_ * math.pi / 4), -wr + wr * math.sin(a_ * math.pi / 4), "#3a2418", 4) for a_ in range(8))
    return g(b, x, y, s, flip)


def p1_cow(x, y, s=1.0, flip=1, col="#a8683a", buf=False, white="#e8dcc0"):
    b = ""
    for lx in (-62, -40, 46, 68):
        b += rect(lx - 7, -70, 14, 70, col if lx in (-40, 68) else "#00000040") + rect(lx - 8, -8, 16, 8, INK)
    b += path("M-100 -120 C-100 -190 80 -192 108 -160 C112 -110 90 -78 40 -72 L-70 -72 C-96 -80 -100 -100 -100 -120 Z", col)
    if not buf:
        b += ell(-30, -140, 36, 22, white, op(.9))
    b += path("M96 -166 C124 -150 150 -140 166 -126 C176 -112 164 -96 148 -100 C126 -100 106 -112 92 -128 Z", col) + circ(150, -118, 3, INK)
    if buf:
        b += path("M110 -168 C84 -200 50 -198 36 -176", "none", "#d8d0c0", 8) + path("M140 -146 C150 -184 120 -206 90 -196", "none", "#d8d0c0", 7)
    else:
        b += path("M118 -160 C112 -190 126 -196 130 -194", "none", "#e8e0d0", 6) + path("M134 -152 C148 -176 160 -176 164 -170", "none", "#e8e0d0", 6)
    b += path("M-96 -150 C-120 -130 -126 -100 -124 -60", "none", INK, 7) + ell(-124, -56, 7, 12, INK)
    return g(b, x, y, s, flip)


def p1_hen(x, y, s=1.0, flip=1, col="#a8602c"):
    b = ell(0, -20, 22, 16, col) + path("M-18 -26 L-34 -48 L-14 -34 Z", "#4a2a18") + circ(20, -38, 9, col) + path("M18 -48 L22 -56 L26 -46 Z", "#c0392b") + path("M28 -38 L36 -36 L28 -34 Z", "#e8b83a") + line(-4, -6, -4, 0, "#c89a3a", 3) + line(6, -6, 6, 0, "#c89a3a", 3)
    return g(b, x, y, s, flip)


def p1_camel(x, y, s=1.0, flip=1, col="#a8803c"):
    b = ""
    for lx in (-78, -54, 56, 80):
        b += path(f"M{lx} -100 L{lx+4} -50 L{lx} 0", "none", col, 15) + ell(lx, -2, 14, 6, "#3a2a18")
    b += ell(0, -140, 112, 48, col) + path("M-24 -170 C-30 -222 8 -222 14 -172 Z", col) + path("M44 -172 C40 -226 76 -224 80 -168 Z", col)
    b += path("M92 -150 C118 -190 118 -240 126 -270 L162 -270 L158 -250 L144 -250 C138 -222 150 -176 120 -134 Z", col) + path("M140 -262 L178 -268 L176 -246 L142 -246 Z", col) + circ(160, -258, 3, INK)
    b += path("M-108 -146 C-124 -130 -124 -100 -118 -76", "none", "#6a4a2a", 6)
    return g(b, x, y, s, flip)


def p1_rider(x, y, s=1.0, flip=1, col="#4a3020", coat="#3a2a20", hat="#2a2018"):
    return horse(x, y, s, flip, col) + man(x + 10 * s * flip, y - 200 * s + 96 * s, s * .82, flip, coat=coat, hat=papakha(hat), sit=True)


def p1_yurt(x, y, s=1.0, col="#d8c8a0"):
    b = rect(-64, -70, 128, 70, col) + path("M-72 -68 C-70 -150 70 -150 72 -68 Z", "#e8dcb8") + path("M-64 -70 L64 -70", "none", "#8a7a58", 5) + path("M-14 0 L-14 -46 L14 -46 L14 0 Z", "#3a2a1c") + path("M-30 -108 C-10 -122 12 -122 30 -108", "none", "#8a7a58", 4)
    return g(b, x, y, s)


def p1_wheel(x, y, r, col="#5a4028"):
    return circ(x, y, r, "none", f'stroke="{col}" stroke-width="{max(4, r*.12):.0f}"') + circ(x, y, r * .16, col) + "".join(
        line(x, y, x + r * math.cos(a * math.pi / 5), y + r * math.sin(a * math.pi / 5), col, 3) for a in range(10))


# ---------------------------------------------------------------- 01
def p1_moscow_night():
    b = vgrad(0, 0, W, 600, "#070c22", "#16264f", "#3a4b7e") + stars(11, 60, 360) + glow(1180, 230, 260, "#9ab0e0", .12)
    c, c2 = "#4e5886", "#434d7a"
    b += rect(690, 390, 240, 200, c) + rect(640, 450, 60, 140, c2) + rect(930, 310, 76, 280, c2) + rect(770, 340, 72, 60, c)
    b += p1_dome(806, 340, 36) + p1_dome(668, 450, 24) + p1_dome(750, 392, 18)
    b += p1_dome(968, 310, 32) + rect(940, 330, 56, 60, "#22294a") + path("M944 390 L944 340 Q968 322 992 340 L992 390 Z", "#1a203c")
    b += "".join(path(f"M{wx} 480 L{wx} 440 Q{wx+16} 420 {wx+32} 440 L{wx+32} 480 Z", "#1a203c") for wx in (710, 760, 810, 860))
    r = R(5)
    xx = -40
    while xx < W:
        w = r.uniform(110, 190); h = r.uniform(90, 170)
        b += p1_block(xx, 600, w, h, r.choice(["#2c3560", "#333b66", "#3a3a5e", "#2e3a5a"]), rows=2 if h > 120 else 1, cols=2)
        xx += w + r.uniform(-10, 16)
    b += vgrad(0, 598, W, H - 598, "#6578a8", "#9fb2d4", "#6f84b4")
    b += "".join(line(800 + dx * .18, 604, 800 + dx, H, "#3a4a7a", 4, op(.5)) for dx in (-300, -200, 170, 250))
    b += p1_block(-60, 700, 460, 420, "#2e3562", rows=3, cols=3) + p1_block(1330, 650, 340, 250, "#3a3a5e", rows=2, cols=2)
    b += p1_lamppost(470, 700, 280) + p1_lamppost(1110, 660, 220) + p1_lamppost(740, 614, 90)
    b += p1_troika(1240, 672, .28, -1, n=1, hx=470, hs=.85, body="#4a2a2a", lamp=True, cols=("#1c141a", "", ""), box=False)
    for ex, ey, rx in ((120, 880, 260), (1420, 880, 240), (700, 898, 300)):
        b += ell(ex, ey, rx, 36, "#9db0d6", op(.55))
    return svg(b)


# ---------------------------------------------------------------- 02
def p1_chevalier_farewell_table():
    b = wall("#5a1a22", "#6e2430", "#2a1612", 650)
    b += frame(130, 120, 220, 170, "#7a5a40") + frame(1250, 110, 230, 180, "#6a5a48")
    b += glow(800, 120, 700, "#ffc873", .35)
    b += line(800, 0, 800, 70, "#2a1a14", 6) + ell(800, 78, 120, 16, GOLD) + "".join(path(f"M{800+k*28} 70 L{800+k*28} 52 Z", "none", "#f4efe2", 6) + circ(800 + k * 28, 46, 6, "#ffd04a") for k in range(-4, 5))
    b += glow(800, 60, 260, "#ffe9a8", .6)
    tc = ["#1c1a26", "#2a2030", "#1e2a36", "#2a2420", "#241c2c"]
    b += man(300, 735, 1.0, 1, coat=tc[0], hair="#3a2a1c", moust="#3a2a1c", arm=[(30, 20), (50, -60)])
    b += man(520, 735, 1.0, 1, coat=tc[1], hair="#15100d", sit=True, arm=[(40, 20), (60, 70)])
    b += OLEN(800, 735, 1.08, mode="army", hat=None, arm=[(34, -14), (48, -76)])
    b += man(1070, 735, 1.0, -1, coat=tc[2], hair="#8a6a44", moust="#8a6a44", sit=True, arm=[(30, 20), (52, -52)])
    b += man(1300, 735, 1.02, -1, coat=tc[3], hair="#5a3a24", arm=[(34, -10), (46, -70)])
    b += man(1450, 735, .98, -1, coat=tc[4], hair="#d8b068", sit=True, arm=[(40, 30), (50, 80)])
    b += table(800, 628, 1100, 220, "#efe6d4")
    for gx, gy in ((300, 0), (520, 0), (1070, 0), (1300, 0)):
        pass
    b += p1_glass(*p1_pt(300, 735, 1.0, 1, 50, -262 - 60), 1.4) + p1_glass(*p1_pt(800, 735, 1.08, 1, 48, -262 - 76), 1.5)
    b += p1_glass(*p1_pt(1070, 735, 1.0, -1, 52, -222 - 52), 1.4) + p1_glass(*p1_pt(1300, 735, 1.02, -1, 46, -262 - 70), 1.4)
    for bx, col in ((640, "#1f3a28"), (960, "#1f3a28"), (430, "#3a2018")):
        b += rect(bx - 16, 530, 32, 96, col, 8) + rect(bx - 6, 490, 12, 44, col) + rect(bx - 8, 484, 16, 8, GOLD)
    b += rect(804, 536, 34, 94, "#2a4a30", 8) + rect(812, 490, 18, 50, "#2a4a30") + rect(808, 484, 26, 12, GOLD) + circ(836, 470, 5, "#ffffff", op(.8))
    for gx in (560, 720, 880, 1180, 390):
        b += p1_glass(gx, 630, 1.1)
    b += plate(1130, 626, "#b8602c", .7) + plate(470, 628, "#c89048", .7) + candle(660, 626, .9) + candle(940, 626, .9)
    for sx in (300, 1300):
        mx, my = p1_mouth(sx, 735, 1.0, 1 if sx < 800 else -1)
    mx, my = p1_mouth(520, 735, 1.0, 1, sit=True)
    b += line(mx, my, mx + 22, my - 4, "#6a3a1c", 5) + circ(mx + 24, my - 4, 3, "#ff8a2a") + p1_smoke(mx + 26, my - 6, .8, 2, .4)
    mx, my = p1_mouth(1300, 735, 1.02, -1)
    b += line(mx, my, mx - 22, my - 4, "#6a3a1c", 5) + circ(mx - 24, my - 4, 3, "#ff8a2a") + p1_smoke(mx - 26, my - 6, .8, 2, .4)
    b += p1_smoke(1080, 460, 1.0, 2, .25)
    return svg(b)


# ---------------------------------------------------------------- 03
def p1_olenin_rooms_friends_cigar():
    b = wall("#3a2e30", "#4a3a3a", "#2a1c18", 640)
    b += window(640, 120, 240, 290, ("#0c1434", "#1c2850"), False, 3, "#4a2030", False) + stars(4, 8, 200).replace('cx="', 'cx="0').replace('cx="0', 'cx="') if False else ""
    b += window(640, 120, 240, 290, ("#0c1434", "#1c2850"), False, 3, "#4a2030", False)
    b += rug(800, 790, 560, "#5a2a30")
    b += frame(1130, 170, 200, 150, "#4a5a50") + frame(160, 150, 190, 140, "#5a4a40")
    # sofa and the lying friend
    b += rect(40, 480, 540, 150, "#5a2e30", 30) + rect(26, 560, 56, 130, "#6a3a3a", 24) + rect(540, 560, 56, 130, "#6a3a3a", 24)
    b += ell(190, 622, 70, 18, "#d8cfc0")
    fr = man(0, 0, .95, 1, coat="#1c1a26", hair="#5a3a24", moust="#5a3a24", arm=[(30, 40), (60, 20)])
    b += f'<g transform="translate(500 590) rotate(-90)">{fr}</g>'
    b += rect(60, 624, 500, 100, "#6a3a3a", 20) + rect(60, 624, 500, 16, "#7a4a48", 8)
    mx, my = 500 - 302 * .95 + 30, 590 - 6 * .95 - 24
    b += line(213, 564, 192, 556, "#6a3a1c", 5) + circ(190, 555, 3, "#ff8a2a") + p1_smoke(190, 550, 1.0, 2, .35)
    # Olenin at the table packing a case
    b += OLEN(690, 790, 1.08, mode="home", arm=[(40, 50), (82, 98)], arm2=[(30, 56), (68, 108)])
    b += table(880, 604, 320, 200, "#8a6a48")
    b += rect(822, 548, 150, 54, "#5a3a24", 6) + path("M822 548 L838 490 L968 490 L972 548 Z", "#6a4a2c") + rect(880, 556, 30, 12, GOLD) + rect(840, 548, 40, 8, "#e8e0d0") + rect(900, 548, 44, 8, "#4a5a7a")
    # chair with the travelling coat
    b += rect(1010, 560, 16, 180, "#3a2418") + rect(1010, 690, 110, 16, "#4a2e20") + rect(1100, 706, 14, 84, "#3a2418") + rect(1014, 706, 14, 84, "#3a2418")
    b += path("M996 540 C1040 530 1050 600 1046 700 L1000 700 C984 640 990 580 996 540 Z", OLIVE) + ell(1004, 548, 26, 14, "#a39a8c") + rect(1000, 640, 60, 70, "#3b4a3c")
    # trunk open
    b += rect(1260, 690, 250, 110, "#5a3a24", 8) + path("M1252 690 L1280 560 L1500 560 L1520 690 Z", "#6a4a2c") + rect(1290, 574, 200, 20, "#e8dcc4", 4) + rect(1270, 700, 226, 14, "#3a2418") + rect(1330, 660, 130, 30, "#e8e0d0", 6) + rect(1372, 730, 40, 14, GOLD)
    # side table with papers and lamp
    b += table(1190, 512, 190, 130, "#6a4a30") if False else ""
    b += rect(1090, 520, 170, 14, "#3a2418") + rect(1100, 534, 12, 120, "#3a2418") + rect(1240, 534, 12, 120, "#3a2418")
    b += rect(1110, 508, 70, 12, "#f0e8d8") + rect(1130, 502, 70, 8, "#e0d8c4")
    b += lamp(1220, 520, .8)
    b += rect(0, 0, W, H, "#10080a", 0, op(.18))
    return svg(b)


# ---------------------------------------------------------------- 04
def p1_farewell_porch_troika():
    b = vgrad(0, 0, W, 600, "#a9c0dc", "#dde8f2", "#f4eee0") + glow(1100, 200, 400, "#fff6e0", .35)
    b += p1_range(560, 3, 30, 60, "#cfd8e8", "#b8c4da", "#cfd8e8", "#cfd8e8").replace("#eef0f8", "#d4dcea") if False else ""
    b += "".join(p1_poplar(x, 640, h, "#6a7a6a") for x, h in ((880, 230), (960, 190), (1560, 260)))
    b += hill(620, "#c8d4e4", 2, 10)
    b += vgrad(0, 640, W, H - 640, "#dfe8f4", "#bccce2")
    # the house
    b += rect(0, 140, 760, 560, "#d6c49a") + rect(-20, 120, 800, 40, "#efe8d8") + path("M-20 120 Q300 70 780 120 L780 140 L-20 140 Z", "#f4f6fa")
    b += "".join(rect(wx, wy, 70, 110, "#3a4a60") + rect(wx - 8, wy - 8, 86, 12, "#efe8d8") + line(wx + 35, wy, wx + 35, wy + 110, "#efe8d8", 5) for wx in (40, 140, 560, 660) for wy in (200, 420))
    b += "".join(rect(x_, 300, 36, 400, "#efe8d8") for x_ in (280, 420)) + path("M250 300 L450 300 L350 240 Z", "#efe8d8") + rect(300, 440, 100, 260, "#4a3020") + line(350, 440, 350, 700, "#2a1a14", 4) + circ(340, 580, 5, GOLD) + circ(360, 580, 5, GOLD)
    b += rect(150, 700, 500, 26, "#c8c0b0") + rect(120, 726, 560, 24, "#b8b0a2") + rect(90, 750, 620, 24, "#a8a094")
    b += rect(150, 700, 500, 6, "#f4f6fa") + rect(120, 726, 560, 5, "#f4f6fa")
    # figures
    cols = ["#1c1a26", "#2a3a4a"]
    b += man(250, 700, .95, 1, coat=cols[0], hair="#8a6a44", moust="#8a6a44", arm=[(30, -20), (44, -90)])
    b += man(340, 700, .95, 1, coat=cols[1], hair="#15100d", arm=[(34, -10), (60, -70)])
    # the troika, right
    box = VAN(95, -24, 1, 1, sit=True) + COS(170, -24, 1, 1, coat="#3a3a4a", hat_col="#4a3020", sit=True, arm=[(30, 30), (110, 36)], hat=papakha("#4a3020")).replace("", "")
    b += p1_troika(930, 790, .7, 1, riders=box)
    # Olenin and the friend
    b += man(870, 790, 1.0, -1, coat="#2a2030", hair="#8a6a44", moust="#8a6a44", arm=[(34, 40), (64, 26)])
    b += OLEN(770, 790, 1.0, arm=[(34, 40), (68, 28)], arm2=[(10, 50), (32, 96)]) + p1_fur(770, 790, 1.0)
    for ox, oy, ofl in ((770, 790, 1), (870, 790, -1)):
        b += p1_breath(ox, oy, 1.0, ofl, 1.0, False, .7)
    b += ell(800, 800, 200, 20, "#9fb2d0", op(.35))
    b += p1_fade(0, H, "#ffffff", .06, .0)
    return svg(b)


# ---------------------------------------------------------------- 05
def p1_troika_leaves_moscow_snow():
    b = vgrad(0, 0, W, 560, "#7a8cc0", "#e8b898", "#fbe0b0") + glow(1330, 470, 420, "#ffd8a0", .8) + circ(1330, 470, 54, "#fff0cc")
    b += hill(500, "#c8cfe0", 4, 12) + vgrad(0, 520, W, H - 520, "#f0e8e4", "#d4dcee", "#aebbd8")
    # Moscow skyline at left
    c = "#7a7094"
    b += rect(30, 430, 180, 70, c) + rect(30, 400, 40, 30, c) + rect(170, 400, 40, 30, c) + path("M90 500 L90 450 Q120 420 150 450 L150 500 Z", "#4a4466") + p1_dome(50, 400, 14) + p1_dome(190, 400, 14)
    b += rect(250, 440, 70, 60, "#8a7c9c") + p1_dome(285, 440, 24) + rect(340, 410, 40, 90, "#8a7c9c") + p1_dome(360, 410, 18) + rect(400, 450, 120, 50, "#7a7094") + p1_dome(430, 450, 16) + p1_dome(490, 450, 16)
    b += p1_fade(420, 520, "#f6dcc4", 0, .6, 0, 560)
    b += vgrad(0, 640, W, 80, "#cfd8ec", "#b8c4de").replace("#cfd8ec", "#c8d0e4") if False else ""
    b += path("M0 700 L1600 640 L1600 720 L0 790 Z", "#bcc8e0", None, 0, op(.8)) + line(0, 730, 1600, 676, "#98a6c8", 4, op(.6)) + line(0, 762, 1600, 708, "#98a6c8", 4, op(.6))
    for k, (px, py, rx) in enumerate(((120, 790, 120), (290, 770, 190), (470, 748, 120))):
        b += ell(px, py, rx, 30, "#ffffff", op(.75 - k * .12))
    riders = OLEN(-70, -36, 1.0, sit=True, arm=[(40, 10), (30, -50)]) + p1_fur(-70, -36, 1.0, 1, "#a39a8c", 1.0, True) + VAN(30, -36, 1.0, sit=True) + COS(150, -24, .96, 1, coat="#4a3a2c", sit=True, hat=papakha("#2a2018"), arm=[(30, 40), (130, 20)])
    b += p1_troika(330, 790, .95, 1, riders=riders)
    b += "".join(ell(80 + k * 40, 770 - k * 6, 70 - k * 8, 14, "#ffffff", op(.6)) for k in range(4))
    b += ell(1120, 770, 150, 22, "#ffffff", op(.5)) + ell(1300, 820, 200, 24, "#ffffff", op(.4))
    return svg(b)


# ---------------------------------------------------------------- 06
def p1_olenin_moscow_ballroom_memory():
    b = wall("#efe2c0", "#e0cc98", "#9a6a3a", 640)
    for wx in (180, 520, 860):
        b += window(wx, 170, 170, 300, ("#1c2850", "#3a4a7a"), False, 3, "#a8303a", False)
    b += rect(1160, 130, 330, 340, GOLD, 6) + rect(1174, 144, 302, 312, "#9fb0c8") + path("M1174 144 L1300 144 L1174 330 Z", "#ffffff", None, 0, op(.2))
    b += rect(0, 0, W, 70, "#d8c08a") + rect(0, 66, W, 10, GOLD)
    for cx_, s_ in ((300, 1.0), (800, 1.25), (1300, 1.0)):
        b += glow(cx_, 120, 380 * s_, "#ffe9a8", .5) + line(cx_, 70, cx_, 112, "#7a6a3a", 5) + ell(cx_, 124, 90 * s_, 16, GOLD) + "".join(circ(cx_ + k * 24 * s_, 112, 5, "#fff2a8") + rect(cx_ + k * 24 * s_ - 3, 112, 6, 12, "#f4efe2") for k in range(-3, 4)) + "".join(line(cx_ + k * 26 * s_, 130, cx_ + k * 26 * s_, 150 + abs(k) * 5, "#fff6d8", 2) for k in range(-3, 4))
    b += ell(560, 800, 520, 40, "#c8904a", op(.35))

    def couple(x, y, s, ct, wd, hh, wh):
        return (man(x, y, s, 1, coat=ct, hair=hh, moust=hh, arm=[(40, 40), (78, 60)], arm2=[(20, 60), (60, 40)]) +
                woman(x + 92 * s, y, s, -1, dress=wd, hair=wh, style="bun", wide=1.45, arm=[(30, 30), (50, -10)]))
    for (x, y, s, ct, wd, hh, wh) in ((250, 640, .58, "#1c1a26", "#c8708a", "#5a3a24", "#2a1c14"), (560, 636, .58, "#2a2030", "#7aa0c8", "#15100d", "#e2b45c"), (850, 640, .58, "#1e2a36", "#e8d070", "#8a6a44", "#5a3a24")):
        b += couple(x, y, s, ct, wd, hh, wh)
    for (x, y, s, ct, wd, hh, wh) in ((200, 800, .82, "#2a2420", "#d86a6a", "#15100d", "#2a1c14"), (520, 806, .86, "#1c1a26", "#6aa88a", "#5a3a24", "#e2b45c"), (850, 800, .82, "#241c2c", "#a88ac8", "#8a6a44", "#8a4a2c")):
        b += couple(x, y, s, ct, wd, hh, wh)
    b += man(1050, 770, .95, 1, coat="#3a2030", hair="#5a3a24", moust="#5a3a24", arm=[(30, 50), (70, 40)])
    b += OLEN(1280, 748, 1.0, 1, mode="x", coat="#1c1a26", hat=None, sit=True, arm=[(40, 40), (90, 66)]) if False else ""
    b += man(1160, 748, 1.0, 1, coat="#1c1a26", trousers="#26222a", hair="#2a1d16", moust="#2a1d16", sit=True, wide=.92, arm=[(40, 40), (90, 70)], shirt="#ffffff")
    b += man(1530, 748, 1.0, -1, coat="#2a3a4a", hair="#8a6a44", moust="#8a6a44", sit=True, arm=[(40, 40), (70, 70)])
    b += man(1350, 640, .9, 1, coat="#3a2030", hair="#d8b068", sit=True, arm=[(40, 20), (60, 80)]) if False else ""
    b += table(1360, 640, 300, 180, "#2a5a3c")
    for k in range(5):
        b += rect(1290 + k * 22, 628, 18, 26, "#f6f1e4", 2, f'transform="rotate({-20+k*10} {1300+k*22} 640)"')
    b += "".join(circ(1420 + k * 18, 626 - (k % 2) * 2, 8, GOLD) for k in range(4)) + candle(1360, 618, .8)
    b += p1_haze("#fff4d8", .55) + p1_fade(0, H, "#ffe9b8", .12, .12)
    return svg(b)


# ---------------------------------------------------------------- 07
def p1_post_station_night_horses():
    b = vgrad(0, 0, W, 560, "#16264f", "#3a4a88", "#a8a0c0") + stars(8, 40, 220)
    b += hill(540, "#3a4468", 9, 14) + "".join(p1_fir(x, 560, h, "#1c2848") for x, h in ((1060, 150), (1130, 190), (1200, 130), (1480, 170), (1540, 120)))
    b += vgrad(0, 560, W, H - 560, "#a8b4d6", "#8296c4", "#5a6ea0")
    # the station house
    b += rect(-40, 330, 520, 280, "#5a3a28") + "".join(rect(-40, 330 + k * 28, 520, 3, "#3a2418") for k in range(10)) + path("M-70 336 L110 240 L400 240 L510 336 Z", "#2a2438") + path("M-60 338 L110 250 L400 250 L500 338 Z", "#dfe6f4", None, 0, op(.9))
    b += glow(150, 470, 240, "#ffc873", .7) + rect(100, 430, 100, 90, "#ffcf7a") + line(150, 430, 150, 520, "#5a3a28", 6) + line(100, 475, 200, 475, "#5a3a28", 6)
    b += rect(280, 440, 80, 170, "#2a1a14") + rect(250, 600, 140, 14, "#4a3020") + rect(-40, 604, 520, 14, "#3a2418")
    b += rect(520, 450, 24, 180, "#f0f0f0") + "".join(rect(520, 462 + k * 44, 24, 22, "#1c1a26") for k in range(4)) + path("M516 450 L532 430 L548 450 Z", "#c0392b")
    b += p1_lamppost(1330, 700, 250, lit=True)
    # the troika
    van = VAN(80, -36, .96, 1, sit=True)
    drv = ""
    b += p1_troika(430, 770, .8, 1, riders=van, lamp=True)
    b += OLEN(300, 770, 1.0, arm=[(30, 30), (66, 4)])
    b += man(1070, 770, 1.0, -1, coat="#c8b48c", hair="#5a3a24", moust="#5a3a24", beard=("#5a3a24", 40), hat=papakha("#4a3020"), arm=[(30, 50), (62, 20)], arm2=[(10, 60), (20, 110)])
    b += ell(500, 780, 440, 26, "#d8e0f0", op(.4)) + ell(1200, 850, 360, 34, "#d8e0f0", op(.4))
    b += p1_fade(0, H, "#10183a", .0, .0)
    return svg(b)


# ---------------------------------------------------------------- 08
def p1_olenin_sleigh_moonlit_thoughts():
    b = vgrad(0, 0, W, 520, "#050a1e", "#12204a", "#2c3e74") + stars(21, 120, 460) + moon(1120, 160, 70)
    b += hill(510, "#4a5c8e", 6, 8) + "".join(p1_fir(x, 520, h) for x, h in ((1260, 110), (1320, 150), (1380, 120), (1440, 170), (1500, 130), (1560, 150)))
    b += vgrad(0, 508, W, H - 508, "#9fb2d8", "#7e96c6", "#566ea4")
    for dx, dy, rx in ((300, 590, 220), (900, 580, 300), (1250, 640, 200), (200, 810, 330), (1100, 840, 360)):
        b += ell(dx, dy, rx, rx * .06, "#c8d6ee", op(.55)) + ell(dx + 30, dy + 8, rx * .8, rx * .05, "#4a5e90", op(.35))
    b += path("M-20 700 C400 660 900 650 1620 690 L1620 730 C900 690 400 700 -20 750 Z", "#6a82b4", None, 0, op(.7))
    b += ell(260, 760, 380, 18, "#2a3c70", op(.7)) + ell(160, 750, 200, 10, "#1c2c5c", op(.5))
    riders = OLEN(-70, -36, 1.0, sit=True, tilt=22, arm=[(30, 40), (30, 90)]) + p1_fur(-70, -36, 1.0, 1, "#8a8478", 1.0, True) + VAN(30, -36, 1.0, sit=True, tilt=8)
    riders += COS(150, -24, .96, 1, coat="#3a2e24", sit=True, hat=papakha("#1c1410"), arm=[(30, 40), (130, 20)])
    b += p1_troika(480, 730, .5, 1, riders=riders, cols=("#2a2020", "#4a3a30", "#6a5a4a"))
    b += glow(1120, 160, 500, "#cfe0ff", .1)
    return svg(b)


# ---------------------------------------------------------------- 09
def p1_station_room_morning_tea():
    b = wall("#8a6a44", "#7a5a38", "#5a3a24", 690)
    b += rect(0, 0, W, 60, "#3a2418") + rect(0, 56, W, 8, "#2a1810")
    b += window(260, 120, 230, 300, ("#c8d8e4", "#eef3f6"), False, 3, None, False)
    b += "".join(path(f"M{x_} {y_} q16 -20 34 -4 q-12 12 -4 30 M{x_} {y_} q22 14 40 40", "none", "#ffffff", 3, op(.7)) for x_, y_ in ((262, 122), (462, 122), (262, 410), (466, 405)))
    b += glow(380, 280, 360, "#e8f0f8", .4)
    b += rect(1000, 90, 220, 14, "#4a3020") + "".join(rect(1014 + k * 66, 20, 54, 70, "#c8a24a", 3) + rect(1018 + k * 66, 24, 46, 62, "#6a3a24") + circ(1041 + k * 66, 50, 12, "#e8c878") for k in range(3))
    b += glow(1110, 100, 100, "#ff5a3a", .5) + circ(1110, 106, 6, "#ff5a3a")
    b += rect(1260, 240, 240, 450, "#1c1410") + rect(1252, 232, 256, 14, "#4a3020") + rect(1280, 262, 200, 428, "#3a3430")
    b += rect(60, 600, 380, 18, "#4a3020") + rect(80, 618, 14, 80, "#4a3020") + rect(400, 618, 14, 80, "#4a3020")
    b += man(260, 700, 1.0, 1, coat="#7a3a30", hair="#8a6a44", style="short", tilt=10, arm=[(30, 56), (84, 96)], arm2=[(20, 66), (70, 106)]) if False else ""
    b += VAN(240, 700, 1.0, 1, tilt=12, arm=[(30, 56), (84, 100)], arm2=[(20, 66), (74, 104)])
    for bx, by, bw, bh, col in ((300, 590, 110, 70, "#c8b48c"), (340, 540, 70, 54, "#a89478"), (130, 600, 70, 50, "#8a7458")):
        b += rect(bx, by, bw, bh, col, 14) + line(bx + bw / 2, by, bx + bw / 2, by + bh, "#5a4028", 5) + line(bx, by + bh / 2, bx + bw, by + bh / 2, "#5a4028", 5)
    b += rect(560, 640, 140, 14, "#3a2418") + rect(574, 654, 12, 62, "#3a2418") + rect(676, 654, 12, 62, "#3a2418")
    b += OLEN(640, 715, 1.05, hat=None, sit=True, arm=[(34, 36), (48, -24)], arm2=[(20, 70), (70, 100)])
    b += table(920, 600, 460, 170, "#e8e0cc")
    b += samovar(990, 590, .9) + cup(860, 604, 1.0) + cup(1100, 604, 1.0) + rect(1080, 566, 66, 20, "#c8b48c", 6) + plate(880, 600, "#c89048", .6)
    b += cup(*p1_pt(640, 715, 1.05, 1, 48, -222 - 24 - 6), 1.0)
    b += COS(1400, 700, 1.0, -1, coat="#6a5a48", hair="#7a7a72", hat=None, beard=("#7a7a72", 40), gaz=None, arm=[(30, 76), (-16, 98)], arm2=[(10, 80), (46, 100)])
    b += rug(900, 830, 600, "#6a3a30")
    b += p1_fade(0, H, "#d8e4ec", .1, .05)
    return svg(b)


# ---------------------------------------------------------------- 10
def p1_olenin_sleigh_counting_money():
    b = vgrad(0, 0, W, 560, "#aeb4be", "#d2d6dc", "#e6e6e8")
    b += hill(540, "#c4cad6", 5, 8) + "".join(p1_fir(x, 556, h, "#7a8498") for x, h in ((200, 70), (260, 60), (1300, 80), (1370, 70)))
    b += vgrad(0, 548, W, H - 548, "#e8eaee", "#d2d8e4", "#bcc4d6")
    b += path("M-20 690 C400 650 1100 650 1620 680 L1620 800 C1100 770 400 790 -20 840 Z", "#bcc4d6", None, 0, op(.8)) + line(-20, 730, 1620, 716, "#98a2bc", 4, op(.5)) + line(-20, 790, 1620, 760, "#98a2bc", 4, op(.5))
    for mx_ in (150, 520, 1380):
        b += rect(mx_, 520, 8, 40, "#6a6a72") + rect(mx_ - 6, 516, 20, 6, "#6a6a72")
    luggage = rect(-170, -220, 90, 180, "#6a4a2c", 8) + rect(-166, -270, 80, 64, "#8a7458", 14) + line(-166, -238, -86, -238, "#3a2418", 5) + rect(-176, -140, 36, 100, "#c8b48c", 10)
    riders = luggage + VAN(-84, -36, 1.0, sit=True, tilt=-22, arm=[(20, 70), (40, 90)], arm2=[(10, 70), (30, 96)]) + OLEN(20, -36, 1.05, sit=True, arm=[(30, 70), (52, 98)], arm2=[(20, 76), (60, 106)])
    nbx, nby = p1_pt(20, -36, 1.05, 1, 54, -222 + 100)
    riders += f'<g transform="translate({20+54*1.05:.0f} {-36+(-222+100)*1.05:.0f}) rotate(-20)">' + rect(-4, -26, 36, 26, "#f4efe2", 2) + line(0, -20, 30, -20, "#8a7a68", 2) + line(0, -12, 30, -12, "#8a7a68", 2) + line(24, -34, 12, -10, "#2a1c14", 3) + '</g>'
    riders += COS(155, -24, .96, 1, coat="#5a4a3a", sit=True, hat=papakha("#3a2a20"), arm=[(30, 40), (130, 24)])
    b += p1_troika(1080, 800, 1.0, -1, riders=riders, hs=.8, cols=("#6a5a50", "#3a2a22", "#8a8070"), body="#3a5a6a")
    b += ell(1000, 805, 450, 18, "#8a96b4", op(.4))
    return svg(b)


# ---------------------------------------------------------------- 11
def p1_steppe_road_cart_sunny():
    b = vgrad(0, 0, W, 520, "#8cbce0", "#cfe0e4", "#f4ecd0") + p1_clouds(3, 60, 200, 4, "#ffffff", .5)
    b += hill(500, "#c8b878", 3, 14) + vgrad(0, 496, W, H - 496, "#cdb464", "#dcc070", "#b8964a")
    b += hill(560, "#bfa65a", 8, 18)
    b += tufts(4, 520, 880, 90, "#e8d488") + tufts(5, 540, 880, 60, "#9a8040")
    # windmill
    b += path("M1210 520 L1236 380 L1274 380 L1300 520 Z", "#8a6a44") + path("M1228 380 L1255 350 L1282 380 Z", "#5a3a28")
    for a_ in (20, 110, 200, 290):
        ca, sa = math.cos(math.radians(a_)), math.sin(math.radians(a_))
        b += line(1255, 366, 1255 + ca * 100, 366 + sa * 100, "#4a3020", 6) + path(f"M{1255+ca*34:.0f} {366+sa*34:.0f} L{1255+ca*100:.0f} {366+sa*100:.0f} L{1255+ca*100-sa*22:.0f} {366+sa*100+ca*22:.0f} L{1255+ca*34-sa*22:.0f} {366+sa*34+ca*22:.0f} Z", "#efe6d0", None, 0, op(.9))
    b += circ(1255, 366, 8, "#2a1c14")
    b += p1_cow(420, 570, .3, 1, "#4a3020") + p1_cow(500, 586, .26, -1, "#8a5a30") + p1_cow(600, 566, .24, 1, "#2a2018") + p1_cow(940, 580, .28, -1, "#6a4a30", False, "#e8dcc0")
    b += path("M-20 760 C300 690 800 700 1100 650 C1300 620 1500 640 1620 610 L1620 700 C1500 720 1300 710 1100 740 C800 790 300 800 -20 870 Z", "#dac692") + path("M-20 790 C300 730 800 740 1100 700 C1300 670 1500 680 1620 660", "none", "#bca46a", 5, op(.6))
    riders = OLEN(-80, -80, 1.0, 1, sit=True, coat="#4a3a2c", hat=None, arm=[(20, 70), (40, 100)], arm2=[(10, 80), (30, 106)]) + VAN(10, -80, .96, 1, sit=True, arm=[(20, 80), (40, 100)])
    riders += COS(125, -80, .96, 1, coat="#6a5a48", sit=True, hat=papakha("#3a2a20"), arm=[(30, 40), (130, 24)])
    b += p1_cart(620, 790, .92, 1, riders=riders, hood=True)
    b += p1_fade(0, H, "#ffe8a0", .08, .0)
    return svg(b)


# ---------------------------------------------------------------- 12
def p1_nogai_steppe_cart_evening():
    b = vgrad(0, 0, W, 560, "#4a5a98", "#a07a98", "#f0925a", "#f8c878") + glow(800, 520, 600, "#ffb860", .55) + circ(800, 520, 62, "#ffe0a0") + p1_clouds(5, 100, 260, 4, "#f4b890", .4)
    b += vgrad(0, 520, W, H - 520, "#d89a50", "#a8703a", "#5a3a22") + hill(540, "#c08844", 4, 8)
    # yurts and smoke on the left horizon
    for x_, s_ in ((170, .9), (290, .7), (390, .55), (110, .5)):
        b += p1_yurt(x_, 540 + (1 - s_) * 20, s_, "#c8a878")
    b += p1_smoke(180, 440, 1.2, 2, .4) + p1_smoke(300, 450, 1.0, 1, .35)
    b += p1_camel(1340, 700, .8, -1, "#8a6030")
    # the cart and three riders, far away, dark against the sun
    b += p1_cart(720, 578, .17, 1, riders="", hood=True, hs=.8, cols=("#2a1c14", "#2a1c14"))
    b += p1_rider(930, 575, .2, 1, "#2a1c14", "#1c1410") + p1_rider(990, 590, .2, 1, "#2a1c14", "#1c1410") + p1_rider(1040, 576, .18, 1, "#2a1c14", "#1c1410")
    b += ell(700, 600, 120, 4, "#3a2214", op(.4)) + ell(1000, 606, 200, 5, "#3a2214", op(.4))
    b += tufts(7, 560, 900, 140, "#d8b868") + tufts(8, 640, 900, 90, "#8a5a2a")
    
    b += ell(1330, 720, 120, 8, "#3a2214", op(.45))
    b += p1_fade(0, H, "#f0802a", .0, .12)
    return svg(b)


# ---------------------------------------------------------------- 13
def p1_first_sight_snow_mountains():
    b = vgrad(0, 0, W, 520, "#6a96cc", "#b8c8e4", "#f4d8d0") + p1_clouds(12, 60, 150, 4, "#ffffff", .55)
    b += p1_range(500, 17, 150, 300, "#f6f2f6", "#a9b5d6", "#f8bcc8", "#8a9ac0")
    b += p1_clouds(15, 380, 450, 5, "#ffffff", .7) + p1_fade(400, 540, "#c8d4ec", 0, .9)
    b += vgrad(0, 528, W, H - 528, "#b6b070", "#a89a58", "#7a6a3a") + tufts(3, 560, 900, 100, "#d8c878") + tufts(4, 600, 900, 70, "#6a5a30")
    b += path("M-20 800 C300 770 700 780 1100 760 C1300 750 1500 760 1620 750 L1620 900 L-20 900 Z", "#c8b88a")
    riders = OLEN(-30, -80, 1.04, 1, mode="cossack", hat=papakha("#2a2018"), arm=[(46, -20), (96, -50)], arm2=[(-6, 62), (4, 112)]) if False else ""
    riders = OLEN(-30, -80, 1.04, 1, arm=[(46, -16), (100, -44)], arm2=[(-6, 62), (4, 112)], coat="#3b4a3c") + VAN(-120, -80, .96, 1, arm=[(30, 40), (60, 20)])
    riders += COS(125, -80, .96, -1, coat="#6a5a48", sit=True, hat=papakha("#3a2a20"), arm=[(30, 40), (-30, 70)])
    b += p1_cart(330, 840, 1.1, 1, riders=riders, hood=False, hs=.8, hx=480)
    b += p1_haze("#ffe8d8", .25)
    return svg(b)


# ---------------------------------------------------------------- 14
def p1_greben_terek_landscape():
    b = vgrad(0, 0, W, 360, "#9ab4d8", "#d4dcea", "#f6e0c0") + p1_clouds(4, 40, 120, 3, "#ffffff", .4)
    b += p1_range(330, 5, 90, 190, "#f0f0f6", "#a9b5d6", "#f8c8c8", "#8a9ac0") + p1_fade(250, 380, "#d8dcea", 0, .85)
    b += hill(400, "#4a6a52", 3, 12) + forest_wall(430, 6, ("#2e4a2a", "#3a5a32", "#26402a"), 100, W, 40) + vgrad(0, 428, W, 100, "#8a9a58", "#a0a868")
    r = R(8)
    x_ = 120
    while x_ < 1500:
        w = r.uniform(50, 78)
        b += rect(x_, 458, w, 26, "#e4dcc4") + path(f"M{x_-8} 460 L{x_+8} 438 L{x_+w-8} 438 L{x_+w+8} 460 Z", "#b49a48") + rect(x_ + 8, 464, 12, 12, "#4a3a30")
        if r.random() < .6:
            b += p1_poplar(x_ + w + 14, 492, r.uniform(110, 150))
        x_ += w + r.uniform(20, 60)
    b += vgrad(0, 486, W, 50, "#8a9a58", "#7a8a4a")
    b += river(520, 770, ("#7a6044", "#a28258", "#8a6c48"), 6)
    for sx, sy, rx, ry in ((260, 640, 220, 24), (900, 600, 300, 20), (1250, 700, 220, 26), (560, 730, 160, 14)):
        b += ell(sx, sy, rx, ry, "#dcc890") + ell(sx, sy - 4, rx * .8, ry * .6, "#ead8a4", op(.7))
    # watch tower on the bend
    tx, ty = 1380, 520
    b += ell(tx, ty + 10, 150, 22, "#c8b478") + p1_poplar(1190, 520, 130)
    b += "".join(line(tx + dx, ty, tx + dx * .5, ty - 150, "#4a3020", 8) for dx in (-40, 40)) + line(tx - 40, ty - 70, tx + 20, ty - 130, "#4a3020", 4) + line(tx + 40, ty - 70, tx - 20, ty - 130, "#4a3020", 4)
    b += rect(tx - 34, ty - 168, 68, 20, "#6a4a2c") + path(f"M{tx-40} {ty-168} L{tx} {ty-206} L{tx+40} {ty-168} Z", "#a8923c") + line(tx + 26, ty - 168, tx + 26, ty - 250, "#3a2418", 5) + circ(tx + 26, ty - 252, 12, "#6a5a3a")
    b += reeds(3, 0, 1600, 770, 60, "#7a8a4a", 80, 150) + reeds(4, 0, 700, 900, 50, "#6a7a3a", 130, 220) + reeds(5, 1000, 1600, 900, 40, "#8a8a4a", 130, 200)
    b += vgrad(0, 770, W, 130, "#a08a54", "#7a6a3a") + reeds(6, 0, 1600, 830, 40, "#8a9a4a", 100, 160)
    b += p1_haze("#fff0d0", .35) + p1_fade(0, H, "#f8d8a0", .1, .12)
    return svg(b)


# ---------------------------------------------------------------- 15
def p1_cossack_family_old_believers_hut():
    b = rect(0, 0, W, 720, "#d8c9a8") + rect(0, 0, W, 90, "#5a3a24") + "".join(rect(x_, 0, 40, 90, "#4a2e1c") for x_ in (200, 700, 1200))
    b += rect(0, 600, W, 120, "#00000018") + vgrad(0, 700, W, H - 700, "#6a4a32", "#3a2418")
    b += "".join(line(800 + (x_ - 800) * .6, 700, x_, H, "#00000040", 3) for x_ in range(-400, 2000, 160))
    # stove
    b += rect(10, 320, 330, 390, "#efe6d4", 12) + rect(0, 300, 350, 30, "#d8cdb8", 8) + path("M70 640 L70 520 Q140 470 210 520 L210 640 Z", "#1c1410") + glow(140, 600, 120, "#ff8a2a", .55) + rect(90, 620, 100, 14, "#ff9a3a", 4)
    b += rect(250, 230, 70, 80, "#3a3430", 6) + circ(285, 226, 20, "#3a3430")
    # window with sunset
    b += window(1290, 240, 190, 250, ("#6a7ab0", "#f0a070"), False, 3, None, False) + glow(1380, 360, 300, "#ffb870", .45)
    # icon corner
    b += path("M1060 60 L1250 60 L1250 200 L1060 200 Z", "#00000000") + rect(1000, 180, 250, 12, "#3a2418") + "".join(rect(1020 + k * 74, 100, 62, 82, "#c8a24a", 3) + rect(1026 + k * 74, 106, 50, 70, "#6a3a24") + circ(1051 + k * 74, 132, 13, "#e8c878") for k in range(3))
    b += rect(1050, 74, 150, 22, "#efe6d4", 3) + glow(1124, 214, 90, "#ff4a2a", .55) + circ(1124, 216, 6, "#ff5a3a") + line(1124, 192, 1124, 210, "#c8a24a", 3)
    # bench along the wall
    b += rect(340, 600, 600, 18, "#5a3a24") + rect(360, 618, 14, 82, "#4a2e1c") + rect(900, 618, 14, 82, "#4a2e1c")
    # spinning wheel
    b += p1_wheel(600, 636, 58) + line(600, 636, 640, 700, "#4a3020", 8) + line(600, 636, 560, 700, "#4a3020", 8) + rect(660, 560, 12, 90, "#4a3020") + path("M652 560 L690 540 L690 590 Z", "#e8e0c8")
    b += ULI(440, 715, 1.0, 1, sit=True, arm=[(40, 50), (96, 70)], arm2=[(26, 56), (70, 90)])
    # the loom
    b += rect(930, 340, 16, 380, "#5a3a24") + rect(1110, 340, 16, 380, "#5a3a24") + rect(920, 330, 216, 20, "#6a4a2c") + rect(920, 450, 216, 14, "#6a4a2c")
    b += "".join(line(946 + k * 11, 350, 946 + k * 11, 600, "#e8e0cc", 2) for k in range(16)) + rect(946, 520, 164, 90, "#b8505a") + "".join(rect(946, 520 + k * 22, 164, 8, "#e8d8b0") for k in range(4))
    b += MAR(840, 800, 1.1, 1, arm=[(40, 40), (96, 30)], arm2=[(24, 56), (84, 66)])
    # the old man at the window
    b += rect(1190, 640, 330, 16, "#5a3a24") + rect(1210, 656, 14, 50, "#4a2e1c") + rect(1480, 656, 14, 50, "#4a2e1c")
    b += man(1370, 730, 1.0, -1, coat="#2e2a2a", trousers="#2a2420", hair="#e4e0d6", beard=("#e4e0d6", 54), moust="#e4e0d6", sit=True, wide=1.1, arm=[(40, 60), (90, 90)], arm2=[(30, 70), (70, 96)])
    b += line(1210, 610, 1390, 548, "#7a7a80", 7) + path("M1390 548 L1470 520 L1480 540 L1400 570 Z", "#4a2e1c") + line(1214, 610, 1300, 576, "#3a2a20", 3)
    b += rug(1000, 840, 500, "#6a2a30") if False else ""
    b += glow(300, 640, 500, "#ff9a3a", .22) + p1_haze("#ffcf80", .35) + p1_fade(0, H, "#ffb050", .06, .12)
    return svg(b)


# ---------------------------------------------------------------- 16
def p1_novomlinskaya_stanitsa_wide():
    b = vgrad(0, 0, W, 392, "#7aa4d4", "#cfe0ea", "#f6e4bc") + p1_clouds(9, 40, 140, 3, "#ffffff", .45)
    b += p1_range(300, 9, 80, 170, "#f0f0f6", "#a9b5d6", "#f8d0c0", "#8a9ac0") + p1_fade(210, 340, "#d6dcea", 0, .8)
    b += forest_wall(380, 4, ("#3a5a34", "#4a6a3a", "#2e4a2c"), 110, W, 36) + vgrad(0, 376, W, 120, "#8a9a58", "#a8a864")
    # church at the end of the street
    b += rect(740, 396, 120, 72, "#e8e0cc") + rect(700, 420, 50, 48, "#e8e0cc") + rect(780, 340, 40, 60, "#e8e0cc") + path("M770 340 L800 306 L830 340 Z", "#5a8a5a") + circ(800, 296, 6, GOLD) + p1_dome(725, 420, 16, "#5a8a5a") + rect(790, 350, 20, 24, "#3a3430")
    b += vgrad(0, 466, W, H - 466, "#a8aa66", "#8a9a58") + path("M780 468 L820 468 L1700 900 L-100 900 Z", "#dcc890")
    b += path("M780 468 L820 468 L1700 900 L1200 900 Z", "#c8b070", None, 0, op(.35))
    for k in range(3):
        b += line(790 + k * 10, 470, 380 + k * 420, 900, "#b89c5c", 3, op(.35))
    spots = [(150, 880, .82, -1), (350, 700, .55, -1), (520, 590, .36, -1), (640, 530, .24, -1), (1450, 880, .82, 1), (1250, 700, .55, 1), (1090, 590, .36, 1), (970, 530, .24, 1)]
    for hx_, hy_, hs_, side in sorted(spots, key=lambda t: t[1]):
        b += fence(hx_ + side * 170 * hs_ - 10, hx_ + side * 330 * hs_ - 10 if False else hx_ + side * 170 * hs_ + 10, hy_ + 10 * hs_, 60 * hs_, "#7a6a46", int(hx_)) if False else ""
        b += hut(hx_, hy_, hs_, "#d8cca6" if side < 0 else "#cdbd96", "#a8923c", lit=False)
        b += p1_poplar(hx_ + side * 250 * hs_, hy_ + 6, 270 * hs_) + tree(hx_ - side * 230 * hs_, hy_ + 4, 140 * hs_, "#2e2018", ("#4a6a34", "#5a7a3a", "#3e5a2c"), int(hx_))
    b += fence(0, 140, 905, 90, "#7a6a46", 3) if False else ""
    for fx, fy, fs in ((560, 640, .5), (1020, 640, .5), (330, 780, .8), (1270, 780, .8)):
        b += fence(fx - 90, fx + 90, fy, 70 * fs, "#7a6a46", int(fx))
    # cattle and dust
    for cx_, cy_, cs, cf, cc in ((700, 700, .32, 1, "#4a3020"), (760, 720, .3, -1, "#8a5a30"), (880, 690, .28, 1, "#2a2018"), (820, 760, .4, 1, "#6a4a30")):
        b += p1_cow(cx_, cy_, cs, cf, cc)
    b += ell(780, 690, 160, 30, "#e8c880", op(.5)) + ell(840, 740, 220, 30, "#e8c880", op(.4))
    for fx, fy, fs, col in ((600, 800, .36, "#c9923e"), (1000, 760, .3, "#b8506c"), (500, 640, .22, "#7a4a8a")):
        b += woman(fx, fy, fs, 1, dress=col, hair="#e9e1d0", style="scarf")
    b += man(900, 780, .34, -1, coat="#5a4a38", hat=papakha("#2a2018"))
    b += p1_haze("#ffd890", .4) + p1_fade(0, H, "#f8c880", .08, .14)
    return svg(b)


# ---------------------------------------------------------------- 17
def p1_evening_cattle_street_stanitsa():
    b = vgrad(0, 0, W, 480, "#5a5a9a", "#c8789a", "#f0985c", "#f8c878") + glow(800, 460, 640, "#ffb860", .55) + p1_clouds(3, 80, 220, 4, "#f4a890", .5)
    b += p1_range(430, 14, 120, 240, "#f8d0d0", "#b890a8", "#ffa89a", "#a07aa0") + p1_fade(330, 480, "#f0a880", 0, .9)
    b += vgrad(0, 456, W, 60, "#a08a50", "#8a7a48")
    b += vgrad(0, 466, W, H - 466, "#9a8c54", "#7a7040") + path("M770 470 L830 470 L1900 900 L-300 900 Z", "#e0b878") + path("M770 470 L830 470 L1900 900 L1300 900 Z", "#c8985c", None, 0, op(.4))
    spots = [(150, 740, .8, -1), (440, 600, .52, -1), (620, 530, .34, -1), (720, 495, .22, -1), (1450, 740, .8, 1), (1160, 600, .52, 1), (980, 530, .34, 1), (880, 495, .22, 1)]
    for hx_, hy_, hs_, side in spots:
        b += hut(hx_, hy_, hs_, "#d8bc90" if side < 0 else "#cfae80", "#a88a3c", lit=hs_ > .5)
        b += p1_poplar(hx_ + side * 250 * hs_, hy_ + 6, 250 * hs_, "#3a5a30")
    b += fence(0, 120, 800, 60, "#7a6a46", 3) if False else ""
    # herd
    herd = [(800, 560, .24, 1, "#2a2018", True), (850, 575, .26, -1, "#8a5a30", False), (750, 585, .26, 1, "#3a2a20", True),
            (790, 625, .34, 1, "#6a4a30", False), (880, 635, .36, -1, "#2a2018", True), (700, 670, .4, 1, "#9a5a30", False),
            (900, 700, .46, -1, "#3a2a20", True), (770, 740, .5, 1, "#8a6a40", False), (1000, 780, .52, -1, "#2a2018", True)]
    for hx_, hy_, hs_, hf, hc, bf in sorted(herd, key=lambda t: t[1]):
        b += p1_cow(hx_, hy_, hs_, hf, hc, bf)
    b += ell(800, 640, 260, 70, "#f4c070", op(.35)) + ell(800, 780, 360, 70, "#f4c070", op(.3)) + glow(800, 700, 500, "#ffcf80", .35)
    b += woman(250, 880, .9, 1, dress="#c0392b", hair="#f0e8d8", style="scarf", arm=[(30, 20), (50, -40)]) if False else ""
    b += woman(380, 800, .62, 1, dress="#c0392b", hair="#f0e8d8", style="scarf", arm=[(36, 0), (64, -56)]) + woman(1230, 790, .62, -1, dress="#2f6aa8", hair="#e04a4a", style="scarf", arm=[(36, 0), (60, -52)])
    b += woman(560, 650, .38, 1, dress="#c9923e", hair="#e9e1d0", style="scarf") + woman(1040, 640, .38, -1, dress="#b8506c", hair="#f0e8d8", style="scarf")
    # boy with a whip
    b += NAZ(1180, 890, .6, -1, arm=[(34, 20), (80, -10)], arm2=[(0, 60), (10, 110)]) + path(f"M{1180-62*.6:.0f} {890-242*.6:.0f} C{1180-140:.0f} {890-300*.6:.0f} {1180-200:.0f} {890-220*.6:.0f} {1180-250:.0f} 850", "none", "#3a2418", 4)
    # girl with a yoke
    gx, gy, gs = 560, 900, .9
    b += GIRL(gx, gy, gs, 1, dress="#7a4a8a", kerchief="#f0e8d8")
    ys = gy - 252 * gs
    b += line(gx - 90 * gs, ys + 6 * gs, gx + 100 * gs, ys + 10 * gs, "#5a3a24", 7) + line(gx - 80 * gs, ys + 6 * gs, gx - 80 * gs, ys + 100 * gs, "#5a3a24", 3) + line(gx + 90 * gs, ys + 10 * gs, gx + 90 * gs, ys + 100 * gs, "#5a3a24", 3)
    b += path(f"M{gx-110*gs:.0f} {ys+100*gs:.0f} L{gx-50*gs:.0f} {ys+100*gs:.0f} L{gx-58*gs:.0f} {ys+160*gs:.0f} L{gx-102*gs:.0f} {ys+160*gs:.0f} Z", "#8a6a44") + path(f"M{gx+60*gs:.0f} {ys+100*gs:.0f} L{gx+120*gs:.0f} {ys+100*gs:.0f} L{gx+112*gs:.0f} {ys+160*gs:.0f} L{gx+68*gs:.0f} {ys+160*gs:.0f} Z", "#8a6a44")
    b += p1_haze("#ffb860", .4) + p1_fade(0, H, "#ffb050", .05, .15)
    return svg(b)


# ---------------------------------------------------------------- 18
def p1_ulita_yard_dusk_milking():
    b = vgrad(0, 0, W, 600, "#34448a", "#9a6a9a", "#f0a878") + stars(2, 14, 160) + glow(900, 560, 600, "#ffb070", .4)
    b += hill(600, "#4a4a6a", 4, 14) + "".join(p1_poplar(x_, 610, h_, "#243424") for x_, h_ in ((700, 300), (760, 240), (1020, 280), (60, 220)))
    b += vgrad(0, 596, W, H - 596, "#7a6040", "#6a5238", "#4a3826") + fence(0, 1600, 640, 90, "#6a5a3c", 4)
    b += hut(340, 730, 1.15, "#c8b890", "#8a7634", lit=True)
    b += glow(340, 560, 300, "#ffc873", .4)
    # haystack
    b += path("M1040 700 C1050 580 1120 490 1160 470 C1200 490 1270 580 1280 700 Z", "#b89a48") + line(1160, 470, 1160, 430, "#4a3020", 5)
    for k in range(5):
        b += path(f"M{1070+k*40} 690 C{1090+k*30} 620 {1120+k*20} 560 {1150+k*10} 500", "none", "#d8bc66", 3, op(.5))
    # shed with doorway on the right
    b += rect(1360, 500, 240, 240, "#7a6648") + path("M1340 504 L1400 440 L1600 440 L1600 504 Z", "#8a7634") + rect(1410, 520, 120, 220, "#241a14") + glow(1470, 640, 140, "#ffb860", .55)
    b += MAR(1470, 738, .62, -1, dress="#b8506c", arm=[(30, 50), (50, 98)])
    # cow, Ulita
    b += p1_cow(760, 790, 1.35, -1, "#8a5a30", False, "#e8dcc0")
    b += rect(980, 790, 16, 10, "#00000000") + rect(1000, 770, 64, 56, "#a8803c", 8) + ell(1032, 770, 32, 8, "#e8e0d0") if False else ""
    b += ULI(1010, 800, 1.0, -1, sit=True, tilt=-6, arm=[(30, 60), (-10, 100)], arm2=[(20, 70), (70, 110)])
    b += rect(900, 772, 52, 44, "#9a7a3c", 6) + ell(926, 774, 26, 7, "#f0e8d8") + rect(1050, 700, 60, 10, "#00000000")
    b += rect(1040, 750, 44, 50, "#00000000")
    for hx_, hy_, hs_, hf in ((540, 860, .7, 1), (1180, 850, .6, -1), (640, 880, .5, -1)):
        b += p1_hen(hx_, hy_, hs_, hf)
    b += p1_hen(1270, 780, .5, 1, "#e8dcc0")
    b += p1_haze("#ff9a60", .35)
    return svg(b)


# ---------------------------------------------------------------- 19
def p1_women_gossip_bench_dusk():
    b = vgrad(0, 0, W, 400, "#d878a0", "#f0a0a8", "#f8d0a0") + glow(1200, 240, 500, "#ffe0b0", .45) + p1_clouds(6, 60, 160, 3, "#ffc8c0", .5)
    b += "".join(p1_poplar(x_, 260, h_, "#4a3a4a") for x_, h_ in ((120, 220), (1500, 260), (1450, 200)))
    b += rect(0, 240, W, 480, "#cdb996") + "".join(rect(0, 270 + k * 52, W, 4, "#a89a76") for k in range(9)) + rect(0, 700, W, 20, "#8a7a56")
    b += path("M-20 250 L-20 150 Q800 110 1620 150 L1620 250 Z", "#a8923c") + "".join(line(30 + k * 70, 148, 10 + k * 70, 250, "#8a762c", 3, op(.5)) for k in range(24))
    b += rect(670, 340, 170, 150, "#3c3640") + rect(660, 330, 190, 12, "#efe6d0") + line(755, 340, 755, 490, "#efe6d0", 6) + rect(1130, 330, 80, 380, "#5a3a24")
    b += rect(120, 596, 1380, 104, "#9a7c4c") + rect(120, 590, 1380, 12, "#b89a64") + rect(120, 596, 1380, 104, "#00000010")
    b += vgrad(0, 700, W, H - 700, "#c8a876", "#a88a58")
    b += "".join(ell(dx, dy, 18, 5, "#8a7248", op(.4)) for dx, dy in ((300, 830), (900, 860), (1400, 820), (200, 880)))
    b += woman(640, 700, .92, 1, dress="#c9923e", hair="#b03a3a", style="scarf", sit=True, arm=[(30, 40), (60, 70)])
    b += woman(820, 700, .92, 1, dress="#3a5a9a", hair="#e9e1d0", style="scarf", sit=True, arm=[(30, 40), (66, 56)])
    b += woman(1300, 700, 1.0, -1, dress="#4a3e52", hair="#9a9a90", style="scarf", wide=1.2, sit=True, arm=[(20, 70), (40, 100)], arm2=[(20, 80), (50, 100)])
    b += woman(1000, 800, 1.0, -1, dress="#b83a3a", hair="#f0e8d8", style="scarf", arm=[(30, 40), (60, 20)])
    b += woman(320, 810, 1.28, 1, dress="#5a6a4a", hair="#7a6a5a", style="scarf", wide=.9, arm=[(50, -10), (96, -80)], arm2=[(30, 40), (86, 12)])
    b += ell(1130, 830, 40, 14, "#8a6a40") + ell(1118, 822, 14, 10, "#a8803c") + circ(1090, 826, 11, "#8a6a40") + ell(1100, 812, 8, 6, "#6a4a2c")
    b += p1_haze("#ff9a80", .3) + p1_fade(0, H, "#f0a070", .05, .12)
    return svg(b)


# ---------------------------------------------------------------- 20
def p1_ulita_neighbour_close_talk():
    b = vgrad(0, 0, W, 260, "#0c1844", "#1c2c6a", "#3a4a88") + glow(300, 70, 90, "#fff6cc", .6) + circ(300, 70, 4, "#ffffff") + circ(900, 120, 1.8, "#e8e8f8", op(.7)) + circ(1300, 50, 2, "#e8e8f8", op(.6))
    b += p1_poplar(1520, 280, 300, "#10182e") + p1_poplar(1460, 280, 220, "#10182e")
    b += rect(0, 240, W, 700, "#8a7650") + "".join(rect(0, 270 + k * 62, W, 5, "#6a5a3a") for k in range(11))
    b += path("M-20 270 L-20 160 Q800 120 1620 170 L1620 270 Z", "#6a5a2c") + "".join(line(30 + k * 70, 160, 10 + k * 70, 270, "#4a3c1c", 3, op(.5)) for k in range(24))
    b += glow(480, 520, 360, "#ffb860", .6) + rect(330, 330, 300, 400, "#2a1a14") + rect(344, 344, 272, 386, "#e8a850") + glow(480, 600, 220, "#ffd890", .7)
    b += rect(1220, 360, 200, 170, "#2a1a14") + rect(1232, 372, 176, 146, "#ffc873") + line(1320, 372, 1320, 518, "#2a1a14", 8) + line(1232, 445, 1408, 445, "#2a1a14", 8) + glow(1320, 450, 260, "#ffc873", .45)
    b += rect(300, 700, 360, 130, "#8a8a84") + rect(300, 700, 360, 12, "#a8a8a0")
    b += vgrad(0, 830, W, 70, "#4a3a28", "#2a1e16")
    b += ULI(420, 830, 1.3, 1, sit=True, arm=[(30, 70), (-4, 96)], arm2=[(10, 76), (40, 100)])
    b += rect(950, 500, 36, 340, "#5a4028") + path("M944 500 L992 500 L984 484 L952 484 Z", "#7a5a38") + fence(1020, 1600, 840, 90, "#7a6a46", 3) if False else ""
    b += fence(930, 1600, 850, 110, "#6a5a3c", 3) + rect(884, 540, 40, 320, "#5a4028") + path("M878 542 L930 542 L922 522 L886 522 Z", "#7a5a38")
    b += woman(1010, 850, 1.45, -1, dress="#5a6a4a", hair="#8a8a80", style="scarf", wide=.95, arm=[(46, 40), (74, 60)], arm2=[(10, 70), (30, 120)]) if False else ""
    b += woman(1020, 850, 1.45, -1, dress="#5a6a4a", hair="#8a8a80", style="scarf", wide=.95, arm=[(46, 30), (66, 56)], arm2=[(10, 70), (30, 120)])
    b += p1_fade(0, H, "#10182e", .0, .25) + p1_haze("#0a1030", .3)
    return svg(b)


PICS = {
    "01_moscow_night_street": p1_moscow_night,
    "02_chevalier_farewell_table": p1_chevalier_farewell_table,
    "03_olenin_rooms_friends_cigar": p1_olenin_rooms_friends_cigar,
    "04_farewell_porch_troika": p1_farewell_porch_troika,
    "05_troika_leaves_moscow_snow": p1_troika_leaves_moscow_snow,
    "06_olenin_moscow_ballroom_memory": p1_olenin_moscow_ballroom_memory,
    "07_post_station_night_horses": p1_post_station_night_horses,
    "08_olenin_sleigh_moonlit_thoughts": p1_olenin_sleigh_moonlit_thoughts,
    "09_station_room_morning_tea": p1_station_room_morning_tea,
    "10_olenin_sleigh_counting_money": p1_olenin_sleigh_counting_money,
    "11_steppe_road_cart_sunny": p1_steppe_road_cart_sunny,
    "12_nogai_steppe_cart_evening": p1_nogai_steppe_cart_evening,
    "13_first_sight_snow_mountains": p1_first_sight_snow_mountains,
    "14_greben_terek_landscape": p1_greben_terek_landscape,
    "15_cossack_family_old_believers_hut": p1_cossack_family_old_believers_hut,
    "16_novomlinskaya_stanitsa_wide": p1_novomlinskaya_stanitsa_wide,
    "17_evening_cattle_street_stanitsa": p1_evening_cattle_street_stanitsa,
    "18_ulita_yard_dusk_milking": p1_ulita_yard_dusk_milking,
    "19_women_gossip_bench_dusk": p1_women_gossip_bench_dusk,
    "20_ulita_neighbour_close_talk": p1_ulita_neighbour_close_talk,
}
