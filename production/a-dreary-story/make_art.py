#!/usr/bin/env python3
"""The illustrations of A Dreary Story: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, the same people look the same everywhere:
the professor Nikolai Stepanovich thin, bald with white side hair, dark frock-coat (grey dressing-gown at night); his wife Varya stout, grey bun, dark dress;
Liza dark-haired, rose coat; Katya slim, dark hair, black dress and a shawl; Mikhail Fyodorovich tall, grey hair, black brows, clean-shaven; Gnekker stout, fair,
red whiskers, checked trousers, yellow boots; Nikolai the porter an old soldier with a grey moustache; Pyotr Ignatyevich bald, round-bellied, grey jacket.
Nothing violent or distressing is shown. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *

# ---------------------------------------------------------------- the people
def prof(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c3040")
    k.setdefault("hair", "#d8d4cc")
    return man(x, y, s, flip, style="bald", wide=.82, tall=.98, **k)


def varya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a4658")
    k.setdefault("hair", "#b8b2a8")
    return woman(x, y, s * .98, flip, style="bun", wide=1.5, **k)


def varya_young(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#9fb2c8")
    k.setdefault("hair", "#8c6238")
    return woman(x, y, s * 1.02, flip, style="bun", **k)


def liza(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#b8606c")
    k.setdefault("hair", "#4a2e20")
    return woman(x, y, s * .98, flip, style="bun", **k)


def katya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#1e1c26")
    k.setdefault("hair", "#241a18")
    return woman(x, y, s, flip, style="bun", **k)


def mikhail(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e3038")
    k.setdefault("hair", "#cfcfca")
    return man(x, y, s, flip, style="short", tall=1.08, wide=.95, **k)


def gnekker(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a6a3a")
    k.setdefault("trousers", "#6a6048")
    return man(x, y, s, flip, hair="#e0c27a", style="short", moust="#a04a22", wide=1.32, tall=.96, **k)


def porter(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4658")
    return man(x, y, s, flip, hair="#b8b8b0", style="short", moust="#b8b8b0", wide=1.1, tall=.98, **k)


def pyotr(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#56565e")
    return man(x, y, s, flip, hair="#7a6a58", style="bald", wide=1.3, tall=.95, **k)


def student(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3a4a")
    return man(x, y, s, flip, hair="#6a4a2a", style="short", beard=("#6a4a2a", 36), wide=.95, **k)


def medals(x, y, s=1.0, flip=1):
    b = "".join(circ(-14 + i * 10, -224 + (i % 2) * 6, 5, GOLD) + line(-14 + i * 10, -238, -14 + i * 10, -228 + (i % 2) * 6, "#a03a3a", 3) for i in range(5))
    b += circ(14, -196, 10, "#d9d9e0") + circ(14, -196, 5, "#a03a3a") + circ(-8, -192, 8, GOLD)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- things and rooms
def specs(x, y, s=1.0, flip=1, hy=-294, hx=17):
    return g(circ(hx, hy, 11, "none", f'stroke="#c8c8d0" stroke-width="3"') + circ(hx + 24, hy - 2, 11, "none", f'stroke="#c8c8d0" stroke-width="3"'), x, y, s, flip)


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def dacha(x, y, s=1.0, lit=False, wall_="#e4d8b8", roof="#7a4a3a", veranda=True):
    b = rect(-250, -190, 500, 190, wall_) + path("M-280 -186 L-180 -290 L180 -290 L280 -186 Z", roof) + rect(-60, -330, 120, 46, wall_) + path("M-80 -326 L0 -372 L80 -326 Z", roof)
    for dx in (-200, -120, 60, 140, 200):
        b += rect(dx - 18, -160, 36, 76, "#ffcf7e" if lit else "#5a6a82") + line(dx, -160, dx, -84, wall_, 4)
    if veranda:
        b += rect(-96, -150, 150, 150, "#6a8a5a") + "".join(rect(-96 + i * 30, -150, 6, 150, "#3a5a3a") for i in range(6))
    b += rect(-80, -90, 40, 90, "#4a3024")
    return g(b, x, y, s)


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040", frames=True):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    if frames:
        b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def night_veil(o=.42):
    return rect(0, 0, W, H, "#0a0c22", 0, op(o))


def desk(x, y, w=460, lamp_on=False):
    """y = top of the desk."""
    b = rect(x - w / 2, y, w, 22, "#4a2e1c", 4) + rect(x - w / 2 + 20, y + 22, 40, 150, "#3a2216") + rect(x + w / 2 - 60, y + 22, 40, 150, "#3a2216") + rect(x - w / 2 + 60, y + 22, w - 120, 60, "#3e2618")
    b += paper(x - 120, y - 8, 120, 8, 0, False) + rect(x + 60, y - 30, 70, 30, "#6a3a3a", 2) + rect(x + 66, y - 52, 58, 22, "#3a5a6a", 2)
    if lamp_on:
        b += lamp(x + w / 2 - 90, y, .8, "#3a7a5a")
    return b


def bookcase(x, y, w, h, seed=1):
    r = R(seed)
    b = rect(x, y, w, h, "#2a1a14", 4)
    rows = int(h / 90)
    for k in range(rows):
        yy = y + 10 + k * (h - 20) / rows
        bx = x + 10
        while bx < x + w - 24:
            bw = r.uniform(12, 24)
            bh = r.uniform(52, 74)
            b += rect(bx, yy + 80 - bh, bw, bh, r.choice(["#6a2c2c", "#2c4a5a", "#4a5a2c", "#8a6a2c", "#3a2c5a", "#5a3a2c"]), 2)
            bx += bw + 2
        b += rect(x + 4, yy + 80, w - 8, 8, "#4a3020")
    return b


def hall(seed=7, n=7, heads=1.0, dim=0.0):
    """The lecture amphitheatre seen from the lecturer's side: tiers of students, a blackboard behind the desk."""
    r = R(seed)
    b = rect(0, 0, W, H, "#4a5a4a") + rect(0, 0, W, 90, "#3a2a20") + rect(110, 120, 520, 280, "#26342c", 4, 'stroke="#6a4a2a" stroke-width="10"')
    b += path("M180 330 C260 180 340 360 420 220 C470 150 540 300 580 200", "none", "#e8e4d4", 4, op(.85)) + circ(260, 250, 36, "none", 'stroke="#e8e4d4" stroke-width="4"')
    b += rect(0, 420, W, 480, "#5a4028")
    for t in range(n):
        y = 440 + t * 62
        b += rect(0, y, W, 56, ["#6a4a30", "#74543a"][t % 2]) + rect(0, y + 50, W, 6, "#2e1c10")
        cols = 13 - t // 2
        for c in range(cols):
            if r.random() > heads:
                continue
            x = (c + .5) * W / cols + r.uniform(-12, 12)
            sc = 1 + t * .06
            b += ell(x, y + 40, 38 * sc, 26 * sc, r.choice(["#2a3a4a", "#3a2a2a", "#2a2a3a", "#4a4a52"])) + circ(x, y + 6, 17 * sc, SKIN, "") + path(f"M{x-17*sc:.0f} {y+6*sc:.0f} C{x-14*sc:.0f} {y-16*sc:.0f} {x+14*sc:.0f} {y-16*sc:.0f} {x+17*sc:.0f} {y+4*sc:.0f} C{x+8*sc:.0f} {y-6*sc:.0f} {x-8*sc:.0f} {y-6*sc:.0f} {x-17*sc:.0f} {y+6*sc:.0f} Z", r.choice(["#2a1a14", "#5a3a1c", "#8a6a2c", "#1a1a1a"]))
    if dim:
        b += rect(0, 0, W, H, "#10141a", 0, op(dim))
    return b


def lecture_desk(x, y):
    return rect(x - 190, y, 380, 180, "#5a3a22", 6) + rect(x - 200, y - 14, 400, 18, "#7a5232", 4) + rect(x - 120, y - 40, 90, 28, "#e8e0cc", 2) + cup(x + 110, y - 14, .9)


def snowfall(seed, n=120, col="#f6f6fa"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 5), col, op(f"{r.uniform(.5, .95):.2f}")) for _ in range(n))


def houses_row(y, seed, col=("#c8b890", "#a89878", "#b8a888", "#8a9aa8"), floors=3, snow=True):
    r = R(seed)
    b, x = "", -40
    while x < W:
        w = r.uniform(190, 280)
        h = floors * 96 + r.uniform(0, 70)
        c = r.choice(col)
        b += rect(x, y - h, w, h, c) + rect(x - 6, y - h - 16, w + 12, 20, "#4a3a3a") + (rect(x - 6, y - h - 28, w + 12, 14, "#f6f6fa", 6) if snow else "")
        for fl in range(floors):
            for k in range(int(w // 66)):
                b += rect(x + 22 + k * 62, y - h + 26 + fl * 94, 34, 54, "#ffd890" if r.random() < .3 else "#3a3a4a") + rect(x + 22 + k * 62, y - h + 20 + fl * 94, 40, 6, "#e8e0cc")
        x += w + r.uniform(6, 20)
    return b


def street_lamp(x, y, s=1.0):
    return glow(x, y - 330 * s, 160 * s, "#ffd890", .6) + g(rect(-5, -320, 10, 320, "#26262e") + rect(-16, -352, 32, 36, "#ffe8a8", 4) + rect(-22, -362, 44, 10, "#26262e"), x, y, s)


def cap_hat(x, y, s=1.0, col="#2a2a30"):
    return g(ell(0, 0, 28, 10, col) + rect(-20, -16, 40, 18, col, 6), x, y, s)


def jars(x, y, n=5, s=1.0):
    r = R(x)
    b = ""
    for i in range(n):
        h = r.uniform(70, 110)
        b += rect(i * 62, -h, 46, h, "#bcd8d0", 8, op(.55)) + ell(i * 62 + 23, -h * .45, 14, 20, r.choice(["#c88a8a", "#d8b878", "#a89ab8"])) + rect(i * 62 - 2, -h - 8, 50, 10, "#6a5a4a", 3)
    return g(b, x, y, s)


def skeleton(x, y, s=1.0):
    b = circ(0, -330, 22, "#ece6d6") + rect(-5, -308, 10, 130, "#ece6d6") + "".join(path(f"M-4 {-296+k*22} q-30 6 -34 24 M4 {-296+k*22} q30 6 34 24", "none", "#ece6d6", 5) for k in range(4))
    b += rect(-26, -180, 52, 22, "#ece6d6", 6) + line(-14, -160, -20, -20, "#ece6d6", 8) + line(14, -160, 20, -20, "#ece6d6", 8) + line(0, -400, 0, -352, "#7a6a5a", 4) + rect(-26, -410, 52, 8, "#7a6a5a")
    return g(b, x, y, s)


def microscope(x, y, s=1.0):
    return g(ell(0, 0, 40, 8, "#2a2a30") + rect(-6, -90, 12, 90, "#2a2a30") + path("M0 -92 L36 -150 L52 -138 L16 -80 Z", "#b8942c") + rect(26, -170, 14, 40, "#2a2a30", 2) + rect(-18, -30, 50, 8, "#b8942c"), x, y, s)


def paper_stack(x, y, s=1.0):
    return g(rect(-40, -20, 80, 20, "#efe6d2", 2) + rect(-36, -34, 76, 16, "#e6dcc4", 2) + rect(-42, -48, 80, 16, "#f4ecd8", 2), x, y, s)


def tea_set(x, y, s=1.0):
    return samovar(x, y, s) + cup(x + 120 * s, y, s) + cup(x + 180 * s, y, s)


def toad(x, y, s=1.0, col="#2f4a30"):
    return g(ell(0, -30, 56, 34, col) + ell(40, -52, 28, 22, col) + circ(54, -70, 8, "#e8e0a0") + circ(36, -70, 8, "#e8e0a0") + circ(55, -70, 3, INK) + circ(37, -70, 3, INK) + ell(-40, -8, 34, 12, col) + ell(34, -6, 30, 10, col), x, y, s)


def bubble(cx, cy, rx, ry, inner, col="#f4ecd8"):
    return ell(cx, cy, rx, ry, col, op(.92)) + circ(cx - rx * .55, cy + ry + 30, 14, col, op(.9)) + circ(cx - rx * .35, cy + ry + 62, 8, col, op(.9)) + inner


def moon(x, y, r=60):
    return glow(x, y, r * 3.2, "#e8ecf8", .3) + circ(x, y, r, "#f4f0e0")


def curtain_stage():
    b = rect(0, 0, W, H, "#1a0e12") + vgrad(0, 0, W, 560, "#2a1018", "#5a2028") + rect(0, 560, W, 340, "#3a2418")
    b += path("M0 0 L380 0 C320 200 200 380 120 560 L0 560 Z", "#7a1c2a") + path("M1600 0 L1220 0 C1280 200 1400 380 1480 560 L1600 560 Z", "#7a1c2a")
    return b + rect(0, 0, W, 70, "#5a1018") + rect(0, 66, W, 8, GOLD)


# ---------------------------------------------------------------- the pictures
def name():
    b = room("#7a7a58", "#6a6a4a", lit=True, win=False, seed=3, rugcol="#4a3a2c", frames=False) + bookcase(80, 130, 380, 500, 3) + bookcase(1140, 130, 380, 500, 5)
    b += frame(560, 150, 220, 150, "#5a4a60") + desk(800, 600, 460, True) + prof(800, 905, 2.0, 1, arm=[(26, 70), (50, 100)]) + medals(800, 905, 2.0, 1)
    b += g(rect(-80, -30, 160, 30, "#6a2c34", 6) + "".join(circ(-60 + i * 24, -18, 8, GOLD) for i in range(6)), 1300, 640, 1.0)
    return b


def night():
    b = room("#6a6a50", "#5a5a44", night=True, seed=11, rugcol="#3a2c3c", frames=False) + bookcase(80, 130, 340, 500, 8) + desk(760, 610, 520, True)
    b += prof(700, 905, 1.9, 1, sit=True, seat="#4a2e1c", coat="#5a4a5a", arm=[(40, 60), (60, 70)], tilt=10) + night_veil(.3) + lamp(1010, 610, .85, "#3a7a5a")
    b += g(circ(0, 0, 44, "#f4ecd8") + line(0, 0, 0, -28, INK, 4) + line(0, 0, 18, 8, INK, 4), 1010, 300, 1.0) + glow(1010, 300, 140, "#ffc873", .2)
    return b


def wife():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=21, rugcol="#5a2a3c") + table(1000, 560, 380, 150, "#e9e2d0") + samovar(1000, 560, .8)
    b += prof(1230, 905, 1.9, -1, sit=True, seat="#4a2e1c", coat="#5a4a5a", arm=[(-30, 60), (-60, 80)]) + varya(420, 905, 1.85, 1, arm=[(40, 50), (70, 40)], arm2=[(20, 60), (40, 70)], tilt=-4)
    b += lamp(1130, 560, .6, "#c8603c", halo=False)
    return b


def varya_memory():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=22, rugcol="#5a2a3c") + glow(560, 480, 560, "#ffd890", .3)
    b += varya(420, 905, 2.1, 1, arm=[(30, 56), (60, 50)], arm2=[(10, 60), (20, 80)]) + f'<g opacity=".5">{glow(1050, 520, 360, "#cfe0f8", .5)}{varya_young(1050, 905, 2.1, -1, arm=[(-20, 60), (-40, 90)])}</g>'
    b += prof(1400, 905, 1.7, -1, arm=[(-20, 70), (-30, 110)])
    return b


def liza_morning():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=23, rugcol="#5a2a3c") + table(480, 570, 380, 150) + samovar(430, 570, .8) + cup(540, 570)
    b += prof(380, 905, 1.9, 1, sit=True, seat="#4a2e1c", coat="#5a4a5a", arm=[(30, 60), (50, 70)], tilt=6)
    b += liza(900, 905, 1.9, -1, dress="#a8505c", arm=[(-30, 50), (-60, 20)], tilt=-6) + path("M740 650 L830 630 L836 660 L746 680 Z", "#f4ecd8", "#6a5a4a", 3)
    b += ell(960, 330, 46, 16, "#5a4a5a")
    return b


def walk():
    b = vgrad(0, 0, W, 560, "#9aa8b8", "#d8dce4") + houses_row(620, 33) + rect(0, 620, W, 280, "#e4e8f0") + path("M0 760 C400 700 1000 720 1600 680 L1600 900 L0 900 Z", "#cdd3df")
    b += rect(1020, 330, 440, 300, "#d6c28a") + "".join(rect(1050 + k * 90, 380, 52, 100, "#3a3a4a", 3) for k in range(4)) + rect(1190, 520, 100, 110, "#4a3a2a") + rect(1010, 316, 460, 24, "#8a6a4a") + path("M1010 316 L1240 250 L1470 316 Z", "#8a7a6a")
    b += street_lamp(340, 700, 1.1) + prof(660, 890, 2.1, 1, coat="#3a3a48", arm=[(20, 60), (30, 100)]) + g(ell(0, 0, 34, 11, "#2a2a30") + rect(-22, -24, 44, 26, "#2a2a30", 8), 673, 236, 2.1) + snowfall(5, 160)
    return b


def porter_scene():
    b = rect(0, 0, W, 650, "#8a7a5a") + rect(0, 0, W, 90, "#6a5a40") + vgrad(0, 650, W, 250, "#4a3a2a", "#2a2018") + "".join(rect(x, 100, 18, 550, "#7a6a4a") for x in (100, 700, 1300))
    b += "".join(g(rect(0, 0, 20, 200, "#2a1a14") + "".join(circ(10, 20 + k * 40, 14, "#4a2e1c") for k in range(4)), x, 340, 1.0) for x in (180, 280, 380)) + rect(1050, 150, 330, 480, "#5a3a22", 6) + rect(1070, 170, 290, 440, "#6a4a2c") + circ(1330, 400, 12, GOLD)
    b += porter(720, 905, 2.1, 1, coat="#3a4658", arm=[(60, 30), (130, 20)], arm2=[(30, 70), (60, 90)]) + prof(1100, 905, 2.0, -1, coat="#3a3a48", arm=[(-30, 60), (-60, 90)])
    b += g(path("M0 0 C-30 -40 -20 -130 0 -150 C40 -170 80 -120 70 -40 Z", "#3a3a48"), 880, 700, 1.0)
    return b


def prosector_scene():
    b = rect(0, 0, W, 640, "#a8a88a") + vgrad(0, 640, W, 260, "#7a6a54", "#3a3028") + rect(0, 120, W, 8, "#8a8a70") + rect(120, 380, 1300, 260, "#6a4a30") + rect(110, 366, 1320, 22, "#8a6a42")
    b += jars(140, 366, 6, 1.1) + jars(940, 366, 5, 1.0) + skeleton(1450, 640, 1.2) + g(rect(-6, -100, 12, 100, "#2a2a30"), 700, 380, 0)
    b += pyotr(560, 905, 2.1, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (70, 70)], tilt=26) + microscope(820, 640, 1.5)
    b += prof(1020, 905, 2.0, -1, arm=[(-20, 60), (-40, 80)]) + porter(1250, 905, 1.7, -1, arm=[(-10, 60), (-14, 60)])
    return b


def procession():
    b = rect(0, 0, W, 640, "#7a7a62") + vgrad(0, 640, W, 260, "#4a3a2a", "#2a2018") + rect(0, 400, W, 14, "#5a5a46")
    b += rect(1180, 120, 300, 520, "#2a1a14", 6) + rect(1196, 136, 268, 488, "#f0d890") + glow(1330, 380, 400, "#ffe8a8", .5)
    b += "".join(path(f"M{1180+k*8} {260+k*70} q-40 -20 -80 0", "none", "#8aa8c8", 3, op(.7)) for k in range(4))
    b += porter(380, 905, 1.9, 1, arm=[(60, 40), (100, 20)]) + g(rect(0, 0, 130, 160, "#6a2c34", 6) + rect(10, 10, 110, 140, "#e8dcc0", 3) + circ(65, 80, 26, "none", 'stroke="#6a2c34" stroke-width="5"'), 470, 700, 1.0)
    b += prof(760, 905, 2.0, 1, arm=[(20, 60), (30, 100)]) + pyotr(1060, 905, 1.95, 1, tilt=10, arm=[(14, 66), (22, 116)])
    return b


def lecture():
    b = hall(7, 7, 1.0) + lecture_desk(900, 560) + prof(900, 905, 2.2, 1, coat="#2c3040", arm=[(40, 20), (110, -40)], arm2=[(-10, 70), (0, 120)]) + g("", 0, 0)
    return b


def lecture_weak():
    b = hall(8, 7, .75, .25) + lecture_desk(900, 560) + prof(900, 905, 2.2, 1, arm=[(30, 70), (80, 40)], arm2=[(-10, 70), (30, 20)], tilt=14) + g(rect(-24, -90, 48, 90, "#bcd8d0", 6, op(.8)), 1090, 556, 1.0)
    return b


def colleague():
    b = room("#8a8460", "#7c7656", lit=True, seed=31) + bookcase(1180, 130, 340, 500, 31) + desk(420, 600, 380)
    b += prof(760, 905, 2.0, 1, arm=[(30, 40), (70, 30)], arm2=[(20, 60), (50, 70)]) + man(1020, 905, 2.0, -1, coat="#5a4a3a", hair="#8a7a6a", style="bald", wide=1.1, arm=[(-30, 40), (-70, 30)], arm2=[(-10, 60), (-24, 100)])
    b += g(ell(0, 0, 40, 10, "#2a2a30") + rect(-26, -34, 52, 34, "#2a2a30", 6) + line(70, -120, 82, 120, "#3a2a1c", 8), 1100, 520, 1.0)
    return b


def student_scene():
    b = room("#8a8460", "#7c7656", lit=True, seed=32) + desk(740, 580, 560, True)
    b += prof(620, 905, 1.95, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (60, 70)]) + student(1180, 905, 2.0, -1, arm=[(-20, 70), (-20, 110)], arm2=[(-16, 70), (-26, 108)], tilt=-8) + cap_hat(1090, 620, 1.1)
    return b


def doctor():
    b = room("#8a8460", "#7c7656", lit=True, seed=33) + bookcase(80, 130, 340, 500, 33)
    b += prof(560, 905, 2.1, 1, arm=[(70, -10), (130, -60)], arm2=[(-10, 70), (0, 120)], tilt=-6) + man(1100, 905, 2.0, -1, coat="#1a1a22", hair="#8a6a3a", style="short", wide=.9, arm=[(-20, 70), (-24, 110)]) + specs(1100, 905, 2.0, -1, -301, 14)
    b += path("M1060 640 L1090 700 L1060 760 L1034 700 Z", "#f4f4f4")
    return b


def katya_child():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=34, rugcol="#5a2a3c") + table(560, 600, 420, 150, "#e9e2d0") + cup(500, 600) + paper(620, 580, 80, 10, 0, False)
    b += child(500, 905, 2.5, 1, col="#c8606c", hair="#3a2a1c") + prof(1150, 905, 1.9, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-50, 70)])
    b += desk(1200, 640, 300) + g(ell(0, -22, 52, 24, "#c8a060") + circ(58, -34, 20, "#c8a060") + path("M-52 -26 q-30 -10 -34 -40", "none", "#c8a060", 10), 280, 880, 1.0)
    return b


def theatre_talk():
    b = room("#6a3a3c", "#5a2a2e", lit=True, win=False, seed=35, rugcol="#3a2a2c", frames=False)
    r = R(35)
    for i in range(12):
        x, y = 120 + (i % 6) * 100, 150 + (i // 6) * 150
        b += frame(x, y, 80, 110, r.choice(["#4a5a50", "#5a4a60", "#4a4a5a"])) + circ(x + 40, y + 54, 20, SKIN) + path(f"M{x+16} {y+104} Q{x+40} {y+70} {x+64} {y+104} Z", "#2a2a30")
    b += katya(540, 905, 2.0, 1, dress="#7a8aa8", hair="#2a1a14", arm=[(30, 20), (70, -30)], arm2=[(10, 40), (50, -10)]) + prof(1100, 905, 2.0, -1, sit=True, seat="#4a2e1c", arm=[(-40, 60), (-80, 50)]) + desk(1250, 640, 340)
    b += g(circ(0, 0, 26, "#f4ecd8", 'stroke="#2a2a30" stroke-width="3"') + line(0, 0, 0, -16, INK, 3) + line(0, 0, 10, 4, INK, 3), 1030, 520, 1.0)
    return b


def katya_leaves():
    b = vgrad(0, 0, W, 500, "#f2b878", "#f8e4b8") + circ(1250, 330, 110, "#fff2c8") + glow(1250, 330, 500, "#ffd890", .4) + rect(0, 480, W, 420, "#4a7a9a") + hill(470, "#6a8a5a", 41, 22)
    b += "".join(path(f"M{x} {y} q40 -10 80 0", "none", "#8ab8d0", 4, op(.7)) for x, y in ((120, 600), (400, 700), (700, 640), (1000, 760), (200, 820)))
    b += g(rect(-300, -90, 600, 90, "#f0ece0", 6) + rect(-300, -20, 600, 20, "#2a2a30") + rect(-200, -160, 360, 70, "#e4dcc8", 4) + rect(-120, -260, 40, 100, "#2a2a30") + rect(60, -240, 40, 80, "#2a2a30") + circ(-100, -270, 24, "#8a8a90", op(.7)) + "".join(rect(-170 + k * 70, -140, 40, 30, "#4a7a9a") for k in range(5)) + ell(-310, -40, 50, 50, "#b8403c") + rect(-320, -90, 40, 90, "#b8403c"), 960, 800, 1.2)
    b += katya(430, 905, 2.1, 1, dress="#4a4a6a", hair="#3a2418", arm=[(40, 60), (60, 80)], arm2=[(30, 50), (50, 70)]) + g(rect(0, 0, 110, 80, "#8a5a3a", 8) + rect(10, -14, 90, 16, "#6a3a22", 6), 540, 790, 1.0)
    return b


def letter_reply():
    b = room("#5a5a48", "#4a4a3c", night=True, seed=36, rugcol="#3a2c3c", frames=False) + desk(760, 620, 700, False) + night_veil(.25) + lamp(1050, 620, 1.0, "#3a7a5a")
    b += prof(620, 905, 1.95, 1, sit=True, seat="#4a2e1c", coat="#5a4a5a", arm=[(50, 70), (90, 100)], tilt=18)
    b += paper(760, 560, 150, 60, -4, True) + paper(920, 550, 130, 70, 6, True) + g(rect(0, 0, 80, 100, "#eae0c8", 3) + circ(40, 40, 18, SKIN) + ell(40, 22, 34, 8, "#2a2a30") + rect(24, 56, 32, 36, "#3a3a44"), 1130, 520, 1.0)
    return b


def katya_flat():
    b = room("#6a7a7a", "#5a6a6a", lit=True, win=False, seed=37, rugcol="#8a5a6a", frames=False)
    r = R(37)
    for i in range(7):
        b += g(path("M0 0 L-60 -90 Q0 -130 60 -90 Z", r.choice(["#c88a8a", "#8aa8b8", "#d8b878", "#a89ab8"])) + line(0, 0, 0, 30, "#4a3a2a", 4), 160 + i * 150, 250 + (i % 2) * 80, 1.0)
    b += sofa(800, 780, 620, "#7a5a6a")
    b += g(path("M-240 -20 Q-60 -90 220 -60 L240 -10 Z", "#1e1c26") + circ(-260, -40, 40, SKIN) + path("M-300 -50 Q-270 -90 -230 -60 L-240 -20 Z", "#241a18") + rect(-190, -110, 150, 70, "#c8a870", 6), 820, 700, 1.0)
    b += "".join(g(rect(-40, -80, 80, 80, "#4a3020", 4) + ell(0, -80, 52, 14, "#6a4a30") + rect(-14, -108, 28, 28, "#c8a870", 3), x, 905, 1.0) for x in (170, 1400))
    return b


def katya_sofa():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=38, rugcol="#5a2a3c") + desk(1150, 620, 440, True)
    b += sofa(500, 790, 560, "#6a4a4a") + katya(480, 800, 1.7, 1, sit=True, dress="#2a2630", arm=[(40, 60), (70, 50)], tilt=-8) + path("M380 560 C440 520 560 540 600 640 L580 700 L380 700 Z", "#8a5a6a")
    b += prof(1100, 905, 1.95, -1, sit=True, seat="#4a2e1c", arm=[(-40, 60), (-80, 70)], tilt=12)
    return b


def katya_sofa2():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=138, rugcol="#5a2a3c") + rect(120, 170, 190, 470, "#2a1a14", 6) + rect(136, 186, 158, 438, "#f0d890")
    b += sofa(940, 800, 760, "#7a3a3c") + g(path("M-300 -10 Q-60 -80 250 -50 L280 -4 Z", "#1e1c26") + circ(-320, -40, 40, SKIN) + path("M-364 -50 Q-330 -92 -290 -60 L-300 -20 Z", "#241a18") + rect(-250, -118, 150, 70, "#c8a870", 6), 960, 700, 1.0)
    b += prof(380, 905, 2.05, 1, coat="#3a3a48", arm=[(30, 60), (60, 70)], tilt=-4)
    return b


def complaint():
    b = room("#9a8a78", "#8a7a68", lit=True, seed=39, rugcol="#6a3a4c", frames=False) + desk(1100, 600, 400) + bookcase(1260, 170, 260, 440, 39) + frame(200, 180, 210, 150, "#5a4a60")
    b += katya(420, 905, 1.95, 1, sit=True, seat="#6a3a3a", arm=[(40, 60), (70, 60)], tilt=-4) + prof(880, 905, 1.95, -1, sit=True, seat="#4a2e1c", arm=[(-40, 50), (-80, 20)], arm2=[(-20, 70), (-60, 60)], tilt=-6)
    b += g(path("M-40 0 L-40 -50 L-20 -30 L0 -64 L20 -30 L40 -50 L40 0 Z", GOLD, "#a07a28", 4) + "".join(circ(x, -50, 6, "#a03a3a") for x in (-40, 0, 40)), 880, 322, 1.0, 1, op(.5))
    return b


def tea():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=40, rugcol="#5a2a3c") + table(700, 600, 440, 150) + samovar(700, 600, .9) + cup(580, 600) + cup(840, 600)
    b += prof(300, 905, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (80, 30)]) + katya(1130, 905, 1.9, -1, sit=True, seat="#6a3a3a", arm=[(-40, 60), (-70, 60)], tilt=6)
    b += bubble(1260, 230, 230, 130, rect(1090, 280, 340, 20, "#6a8a4a") + "".join(tree(1150 + k * 80, 290, 90, seed=k) for k in range(4)) + g(horse(0, 0, .26) + rect(-10, 0, 60, 10, "#2a2a30"), 1330, 292, 1.0)) + night_veil(.0)
    return b


def mikhail_arrives():
    b = room("#9a9a74", "#8a8a66", lit=True, seed=41, rugcol="#5a2a3c") + table(560, 600, 420, 150) + samovar(560, 600, .8) + rect(1260, 170, 180, 470, "#4a3020", 6) + rect(1276, 186, 148, 438, "#2a1a14")
    b += prof(330, 905, 1.85, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (70, 60)]) + katya(820, 905, 1.85, -1, sit=True, seat="#6a3a3a", arm=[(-30, 60), (-50, 70)]) + mikhail(1230, 905, 2.0, -1, arm=[(-30, 60), (-60, 80)], arm2=[(-10, 70), (-30, 90)])
    return b


def patience():
    b = room("#6a6a50", "#5a5a44", night=True, seed=42, rugcol="#3a2c3c") + night_veil(.2) + table(800, 610, 560, 150, "#2c6a3c") + lamp(1100, 610, .85, "#c8603c") + "".join(rect(620 + k * 50, 575 + (k % 2) * 6, 34, 46, "#f6f2e6", 3) for k in range(6))
    b += g(rect(-14, -110, 28, 110, "#2a4a2a", 6) + rect(-8, -128, 16, 22, "#d8c898"), 980, 600, 1.0) + g(path("M0 0 L80 -10 L90 -50 L0 -60 Z", "#e6c050"), 720, 600, 1.0)
    b += mikhail(520, 905, 1.95, 1, sit=True, seat="#4a2e1c", arm=[(50, 70), (80, 90)], arm2=[(30, 70), (70, 85)]) + katya(1180, 905, 1.9, -1, sit=True, seat="#6a3a3a", arm=[(-40, 70), (-70, 80)]) + prof(1450, 905, 1.2, -1, sit=True, seat="#4a2e1c")
    return b


def students_scene():
    b = vgrad(0, 0, W, 560, "#aab8c8", "#dce2ea") + houses_row(600, 28) + rect(0, 600, W, 300, "#e4e8f0") + rect(300, 380, 1000, 260, "#d6c28a") + "".join(rect(340 + k * 120, 430, 70, 130, "#3a3a4a", 3) for k in range(8)) + "".join(rect(300 + k * 125, 636, 120, 20, "#cdc6b4") for k in range(8))
    cols = ["#2a3a4a", "#3a2a2a", "#2a2a3a", "#4a4a52", "#1e3a2a"]
    for i, x in enumerate((220, 520, 800, 1080, 1360)):
        b += man(x, 905 - (i % 2) * 40, 1.9, 1 if i % 2 else -1, coat=cols[i], hair=["#6a4a2a", "#2a1a14", "#c8a050", "#4a3a2a", "#8a6a3a"][i], style="short", beard=("#4a3a2a", 28) if i % 2 == 0 else None, wide=.9, arm=[(20, 60), (40, 90)], arm2=[(-10, 70), (-14, 100)])
    b += g(rect(0, 0, 70, 90, "#6a2c34", 4) + rect(8, 8, 54, 74, "#e8dcc0", 2), 660, 730, 1.0) + snowfall(9, 60)
    return b


def gossip():
    b = room("#9a9a74", "#8a8a66", lit=True, night=True, seed=43, rugcol="#5a2a3c") + night_veil(.25) + table(800, 620, 500, 150) + lamp(1000, 620, .8, "#c8603c")
    b += toad(300, 520, 2.6, "#2a3a2a") + toad(1180, 460, 2.2, "#2a3a2a")
    b += mikhail(560, 905, 1.95, 1, sit=True, seat="#4a2e1c", arm=[(50, 60), (90, 40)], tilt=8) + katya(1000, 905, 1.9, -1, sit=True, seat="#6a3a3a", arm=[(-30, 70), (-50, 40)], tilt=-14) + prof(1420, 905, 1.9, -1, arm=[(-50, 20), (-100, -40)], arm2=[(-10, 70), (-20, 110)], tilt=-6)
    return b


def night_walk():
    b = starsky(44, 110, 560, "#0a0e2a", "#2a3058") + moon(1250, 190, 70) + rect(0, 560, W, 340, "#2a2e3a") + hill(560, "#1c2030", 44, 20)
    b += path("M600 900 C720 760 880 660 1000 600 L1020 600 C940 680 860 780 800 900 Z", "#3a3e4e") + street_lamp(300, 760, 1.3) + street_lamp(1350, 700, 1.0) + prof(840, 905, 1.6, 1, coat="#2a2a38", arm=[(20, 60), (30, 100)]) + g(ell(0, -10, 30, 11, "#202028") + rect(-20, -34, 40, 28, "#202028", 8), 864, 410, 1.0)
    return b


def dacha_drive():
    b = vgrad(0, 0, W, 520, "#f2c890", "#fbe8c0") + hill(500, "#8aaa6a", 46, 30) + rect(0, 560, W, 340, "#b8a870") + path("M0 700 C500 640 1000 680 1600 620 L1600 900 L0 900 Z", "#cdbf8a")
    b += "".join(g(rect(-6, -90, 12, 90, "#5a3a22") + rect(-30, -66, 60, 12, "#5a3a22"), 120 + k * 120, 600 + (k % 3) * 8, 1.0) for k in range(8))
    b += horse(1230, 820, 1.2, 1, "#5a3a22") + g(rect(-120, -70, 240, 36, "#2a2a30", 6) + circ(-70, -10, 44, "#3a3a40") + circ(80, -10, 44, "#3a3a40") + rect(-100, -150, 130, 80, "#2a2a30", 8), 900, 810, 1.0)
    b += g(prof(0, 0, 1.0, 1, sit=True, coat="#3a3a48"), 800, 752, 1.0) + g(liza(0, 0, 1.0, 1, sit=True), 880, 752, 1.0)
    return b


def french_books():
    b = room("#6a8aaa", "#5a7a9a", lit=True, seed=47, rugcol="#8a6a5a", frames=False) + window(1090, 100, 330, 380, ("#aebcc8", "#dce8ec"), rain=False, seed=47, curtain="#d8c8a8", garden=True)
    b += table(560, 600, 380, 150) + g("".join(rect(k * 36, -50 - k * 4, 30, 50 + k * 4, c, 2) for k, c in enumerate(["#e6c850", "#e8d070", "#d8b840", "#e6c850"])), 520, 600, 1.0)
    b += prof(480, 905, 1.95, 1, sit=True, seat="#4a2e1c", coat="#5a4a5a", arm=[(40, 60), (70, 70)], tilt=8) + g(rect(0, 0, 90, 60, "#e8d070", 3) + line(45, 0, 45, 60, "#b89a28", 4), 540, 700, 1.0)
    return b


def serious_articles():
    b = room("#8a8460", "#7c7656", lit=True, seed=48, win=False, frames=False) + bookcase(1180, 130, 340, 500, 48)
    b += porter(1000, 905, 2.6, -1, coat="#2a3a5a", arm=[(-40, 60), (-60, 90)], arm2=[(-10, 70), (-24, 110)]) + medals(1000, 905, 2.6, -1)
    b += prof(380, 905, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (70, 70)], tilt=-10)
    b += "".join(paper(180 + k * 120, 130 + (k % 2) * 80, 100, 130, -14 + k * 8, True) for k in range(5)) + "".join(g(text_q(), 330 + k * 150, 440 + (k % 2) * 40, 1.0) for k in range(4))
    return b


def text_q():
    return f'<text x="0" y="0" font-family="Georgia, serif" font-size="70" font-weight="700" fill="#5a4a3a" opacity=".5">?</text>'


def porter_visit():
    b = vgrad(0, 0, W, 560, "#9ac0e0", "#e6f0f4") + hill(520, "#6a8a5a", 49, 28) + rect(0, 560, W, 340, "#7a9a5a") + tufts(49, 600, 880, 60, "#4a6a3a")
    b += "".join(rect(60 + k * 66, 520, 36, 120, "#b89868", 0) + path(f"M{60+k*66} 520 l18 -26 l18 26 Z", "#b89868") for k in range(24)) + rect(0, 636, W, 14, "#8a6a4a")
    b += porter(430, 905, 2.0, 1, coat="#3a4658", arm=[(60, 40), (100, 30)], arm2=[(30, 60), (60, 80)], tilt=6) + prof(720, 905, 1.95, -1, coat="#3a3a48", arm=[(-10, 60), (-30, 90)])
    b += table(1250, 640, 340, 150) + pyotr(1330, 905, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-40, 70)]) + paper(1180, 600, 110, 10, 0, False)
    return b


def dinner_hen():
    b = room("#aab898", "#9aa888", lit=True, seed=50, rugcol="#7a5a5a") + table(800, 600, 760, 170, "#f2ece0") + plate(600, 600) + plate(800, 600) + plate(1000, 600)
    b += prof(420, 905, 1.85, 1, sit=True, seat="#4a2e1c", coat="#3a3a48", arm=[(50, 60), (90, 60)], tilt=-6) + gnekker(1180, 905, 1.9, -1, sit=True, seat="#4a2e1c", arm=[(-40, 60), (-80, 70)])
    b += bubble(480, 250, 200, 110, g(ell(0, 0, 40, 26, "#c8a050") + circ(46, -16, 14, "#c8a050") + path("M52 -20 l16 6 l-14 4 Z", "#d86a2a") + rect(-8, 20, 6, 24, "#a07a30") + rect(10, 20, 6, 24, "#a07a30"), 380, 262, 1.0) + g(path("M-60 20 C-30 -30 20 -30 50 0 L80 -20 L70 20 Z", "#4a3a2a") + circ(86, -22, 14, "#4a3a2a") + path("M96 -24 l22 6 l-20 6 Z", "#d8a030"), 520, 262, 1.0))
    return b


def outburst():
    b = room("#8a8460", "#7c7656", lit=True, seed=51, rugcol="#5a2a3c") + rect(1260, 170, 190, 470, "#2a1a14", 6) + rect(1276, 186, 158, 438, "#f0d890")
    b += prof(620, 905, 2.2, 1, arm=[(30, -40), (10, -110)], arm2=[(10, 30), (0, -100)], tilt=-8) + varya(260, 905, 1.8, 1, dress="#4a4658", arm=[(30, 40), (50, 20)], tilt=-18) + liza(1080, 905, 1.7, -1, arm=[(-20, 50), (-30, 20)], tilt=8) + gnekker(1360, 905, 1.7, -1, arm=[(-20, 60), (-30, 20)])
    b += "".join(line(540 + k * 40, 190 + (k % 2) * 30, 580 + k * 46, 150 + (k % 2) * 30, "#ffd04a", 4) for k in range(5))
    return b


def drive():
    b = vgrad(0, 0, W, 520, "#a8c8e8", "#e8f2f4") + hill(500, "#8aaa6a", 52, 24) + hill(560, "#6a8a54", 53, 20) + rect(0, 620, W, 280, "#8aa86a") + tufts(52, 640, 880, 50, "#4a6a3a") + path("M0 800 C500 740 1000 780 1600 720 L1600 900 L0 900 Z", "#cdbf8a")
    b += horse(1280, 800, 1.5, 1, "#6a3c24") + g(rect(-140, -80, 280, 36, "#2a2a30", 6) + circ(-80, -10, 50, "#3a3a40", "") + circ(80, -10, 50, "#3a3a40"), 740, 820, 1.0)
    b += g(katya(0, 0, 1.0, 1, sit=True, dress="#2a2630", arm=[(60, 50), (110, 50)]), 790, 790, 1.15) + g(prof(0, 0, 1.0, 1, sit=True, coat="#3a3a48"), 700, 790, 1.15)
    return b


def mikhail_gate():
    b = vgrad(0, 0, W, 560, "#e8a870", "#f6d8a0") + hill(540, "#6a7a54", 54, 24) + rect(0, 580, W, 320, "#8a9a60") + tufts(54, 600, 880, 50, "#4a6a3a")
    b += dacha(400, 640, 1.5, True) + rect(900, 440, 30, 230, "#6a4a2a") + rect(1360, 440, 30, 230, "#6a4a2a") + rect(900, 430, 490, 20, "#6a4a2a") + path("M930 640 L1360 640", "none", "#6a4a2a", 8)
    b += mikhail(1150, 905, 2.05, 1, hair="#a8a8a4", arm=[(20, 60), (70, 50)], arm2=[(10, 70), (30, 80)], tilt=6) + g(horse(0, 0, .8, -1, "#6a3c24") + rect(-120, -50, 200, 24, "#2a2a30"), 1480, 880, 0.8)
    return b


def night_terror():
    b = room("#4a4a58", "#3e3e4c", night=True, seed=55, rugcol="#2a2430", frames=False) + night_veil(.35) + moon(1240, 250, 74) + bed(500, 780, 1.55, "#4a2c3c", "#d8d4cc") + glow(1240, 250, 520, "#cfd8f0", .25)
    b += g(prof(0, 0, 1.0, 1, sit=True, coat="#e8e0d0", arm=[(30, 50), (30, 20)], tilt=-12), 520, 700, 1.8) + path("M1000 640 L1400 900 L1000 900 Z", "#cfd8f0", "", 0, op(.12))
    b += g(path("M0 0 L260 -40 L260 70 L0 110 Z", "#14141c", "", 0, op(.5)), 1000, 660, 1.0) + g(path("M-20 0 C0 -60 40 -60 60 0 Z", "#14141c"), 900, 880, 1.0, 1, op(.4))
    return b


def liza_room():
    b = room("#6a5a6a", "#5a4a5a", night=True, seed=56, rugcol="#3a2a3a", frames=False) + night_veil(.2) + bed(560, 790, 1.6, "#8a5a6a", "#e8e0d4") + glow(1000, 480, 520, "#ffc873", .4)
    b += liza(560, 760, 1.5, 1, dress="#f0e8dc", sit=True, hair="#4a2e20", arm=[(20, 60), (50, 70)], tilt=16) + prof(930, 905, 1.95, -1, coat="#5a4a5a", arm=[(-50, 60), (-80, 60)], tilt=6) + varya(1260, 905, 1.85, -1, dress="#4a4658", arm=[(-30, 60), (-50, 50)])
    b += candle(1160, 640, 1.2)
    return b


def katya_window():
    b = starsky(57, 100, 640, "#0a0e2a", "#2a3058") + moon(1260, 160, 78) + hill(560, "#1c2030", 57, 20) + rect(0, 560, W, 340, "#2a3a2a") + tufts(57, 600, 880, 40, "#3a5a3a")
    b += rect(0, 0, W, 130, "#2a2a34", 0, op(.0)) + katya(420, 905, 2.2, 1, dress="#1e1c26", arm=[(40, 20), (60, -30)], arm2=[(30, 20), (50, -20)]) + glow(420, 560, 360, "#cfd8f0", .25)
    b += rect(840, 100, 760, 800, "#5a4a3a") + rect(900, 160, 520, 500, "#14161e") + glow(1160, 400, 360, "#ffc873", .35) + rect(1420, 160, 20, 500, "#3a2a22") + rect(900, 380, 520, 14, "#3a2a22")
    b += prof(1160, 640, 1.6, -1, coat="#5a4a5a", arm=[(-50, 70), (-100, 100)], tilt=4)
    return b


def kharkov_room():
    b = rect(0, 0, W, 640, "#7a7a6a") + rect(0, 560, W, 80, "#00000030") + vgrad(0, 640, W, 260, "#4a3a2a", "#241a14") + g(rect(0, 0, 60, 90, "#3a2a2a") + rect(-10, -20, 80, 24, "#b8b8c0", 4) + rect(10, -80, 40, 60, "#9a9aa4", 4), 160, 640, 1.8)
    b += g(rect(-190, -100, 380, 24, "#5a5a60", 4) + rect(-196, -170, 14, 170, "#4a4a50") + rect(182, -130, 14, 130, "#4a4a50") + rect(-180, -90, 360, 64, "#8a8a92", 8) + ell(-120, -112, 52, 20, "#e8e8e8"), 880, 760, 1.5)
    b += g(circ(0, 0, 50, "#f4ecd8") + line(0, 0, 0, -32, INK, 4) + line(0, 0, 22, 10, INK, 4), 1320, 270, 1.0) + rect(1180, 180, 280, 6, "#4a3a2a", 2)
    b += g(prof(0, 0, 1.0, 1, sit=True, coat="#5a4a5a", arm=[(30, 50), (30, 10)], tilt=10), 830, 700, 1.9) + night_veil(.15)
    return b


def gnekker_scene():
    b = room("#8a8460", "#7c7656", lit=True, seed=59, rugcol="#5a2a3c") + piano(520, 780, 1.5)
    b += gnekker(1060, 905, 2.3, -1, arm=[(-30, 60), (-60, 50)], arm2=[(-10, 70), (-24, 110)]) + liza(300, 905, 1.7, 1, sit=True, seat="#4a2e1c", dress="#b8606c", arm=[(40, 60), (70, 70)]) + varya(1400, 905, 1.7, -1, arm=[(-30, 50), (-50, 60)])
    b += g("".join(path(f"M{k*30} 0 L{k*30+10} 0 L{k*30+10} 28 L{k*30} 28 Z", "#e8d8a0") for k in range(4)), 1030, 880, 1.2)
    return b


def dinner_room(seed, col):
    return room(col, "#7c7656", lit=True, seed=seed, rugcol="#5a2a3c", frames=True) + table(800, 590, 820, 190, "#f2ece0") + "".join(plate(x, 590) for x in (520, 700, 900, 1080)) + samovar(800, 590, .0001) + g(rect(-12, -80, 24, 80, "#6a1c2a", 5) + rect(-6, -100, 12, 24, "#d8c898"), 800, 585, 1.0)


def dinner():
    b = dinner_room(60, "#8a8460") + prof(300, 905, 1.85, 1, sit=True, seat="#4a2e1c", coat="#3a3a48", arm=[(40, 60), (80, 60)], tilt=4) + varya(1400, 905, 1.75, -1, sit=True, seat="#4a2e1c", arm=[(-30, 70), (-60, 70)])
    b += gnekker(700, 905, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (80, 60)]) + liza(1040, 905, 1.8, -1, sit=True, seat="#4a2e1c", dress="#b8606c", arm=[(-30, 70), (-50, 70)])
    b += man(1560, 905, 1.7, -1, coat="#1e1e26", hair="#6a5a4a", style="short", arm=[(-30, 60), (-80, 40)], arm2=[(-10, 70), (-20, 100)])
    return b


def dinner_table():
    b = dinner_room(61, "#8a9a78") + varya(500, 905, 2.0, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (80, 80)], tilt=-8) + gnekker(1000, 905, 2.0, -1, sit=True, seat="#4a2e1c", arm=[(-40, 60), (-80, 80)])
    b += liza(1360, 905, 1.8, -1, sit=True, seat="#4a2e1c", dress="#b8606c", arm=[(-30, 60), (-50, 60)], tilt=12) + prof(180, 905, 1.7, 1, sit=True, seat="#4a2e1c", coat="#3a3a48", arm=[(30, 70), (50, 80)], tilt=8)
    return b


def kharkov_request():
    b = room("#6a6a50", "#5a5a44", night=True, seed=62, rugcol="#3a2c3c") + night_veil(.2) + desk(1150, 620, 400) + lamp(1150, 620, .8, "#c8603c")
    b += prof(1000, 905, 1.95, -1, sit=True, seat="#4a2e1c", coat="#5a4a5a", arm=[(-40, 60), (-80, 50)], tilt=-6) + varya(500, 905, 1.9, 1, arm=[(30, 40), (50, 10)], arm2=[(10, 50), (30, 20)], tilt=-12) + g(rect(0, 0, 60, 50, "#f6f2e8", 6), 560, 560, 1.0)
    b += g(path("M0 0 q10 -26 0 -50 q20 18 10 50 Z", "#c8c8d0", "", 0, op(.5)), 1090, 560, 1.0)
    return b


def evening():
    b = vgrad(0, 0, W, 560, "#2a3050", "#8a6a7a", "#e8a870") + houses_row(620, 63, ("#3a3a4a", "#44445a", "#4a4a5a"), 3, False) + rect(0, 620, W, 280, "#2a2c3a") + street_lamp(420, 760, 1.4) + street_lamp(1200, 700, 1.1)
    b += g(prof(0, 0, 1.0, 1, coat="#2a2a38", arm=[(20, 60), (30, 100)]), 800, 900, 1.9) + g(ell(0, -10, 30, 11, "#202028") + rect(-20, -34, 40, 28, "#202028", 8), 828, 470, 1.0) + path("M760 900 L400 880 L440 900 Z", "#10101a", "", 0, op(.4))
    return b


def telegram():
    b = rect(0, 0, W, 640, "#6a6a5e") + vgrad(0, 640, W, 260, "#3a2c20", "#1e1612") + night_veil(.35) + rect(1000, 140, 330, 500, "#3a2a1c", 6) + rect(1018, 158, 294, 464, "#5a4a3a") + circ(1270, 400, 12, GOLD)
    b += prof(560, 905, 2.1, 1, coat="#5a4a5a", arm=[(60, 60), (110, 70)], tilt=4) + man(1180, 905, 2.0, -1, coat="#3a2a2a", hair="#6a5a4a", style="short", moust="#6a5a4a", arm=[(-50, 50), (-110, 70)], arm2=[(-10, 70), (-24, 110)]) + candle(820, 620, 1.3)
    b += paper(850, 560, 90, 60, -8, True) + glow(820, 560, 360, "#ffc873", .3)
    return b


def dawn():
    b = vgrad(0, 0, W, 640, "#6a78a8", "#e8b890", "#f6e0b0") + rect(1000, 140, 400, 500, "#2a1a14", 6) + vgrad(1018, 158, 364, 464, "#7a88b8", "#f2c898") + rect(1196, 158, 8, 464, "#2a1a14") + rect(1000, 330, 400, 8, "#2a1a14")
    b += rect(0, 0, 1000, 640, "#7a7a6a") + vgrad(0, 640, W, 260, "#4a3a2a", "#241a14") + g(rect(-190, -100, 380, 24, "#5a5a60", 4) + rect(-196, -170, 14, 170, "#4a4a50") + rect(-180, -90, 360, 64, "#8a8a92", 8), 560, 780, 1.4)
    b += g(prof(0, 0, 1.0, 1, sit=True, coat="#5a4a5a", arm=[(30, 50), (20, 20)], tilt=6), 520, 700, 1.9)
    b += bubble(1240, 740, 150, 90, rect(1130, 700, 220, 80, "#8a8a92", 4) + "".join(rect(1146 + k * 20, 716, 10, 22, GOLD) for k in range(9)) + path("M1196 700 L1196 660 L1230 660", "none", "#6a6a74", 6))
    return b


def katya_arrives():
    b = rect(0, 0, W, 640, "#7a7a6a") + vgrad(0, 640, W, 260, "#4a3a2a", "#241a14") + window(1100, 120, 280, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=58, curtain="#8a8a70", garden=False)
    b += g(rect(-45, -90, 90, 14, "#4a3020", 5) + rect(-42, -76, 10, 76, "#4a3020") + rect(32, -76, 10, 76, "#4a3020") + rect(-46, -210, 12, 130, "#4a3020", 5), 620, 800, 1.7)
    b += katya(620, 790, 1.9, 1, sit=True, dress="#1e1c26", arm=[(10, 40), (-20, 10)], arm2=[(20, 50), (50, 20)], tilt=24) + g(ell(0, 0, 40, 12, "#1e1c26") + rect(-24, -30, 48, 30, "#1e1c26", 8), 560, 480, 1.0)
    b += prof(1000, 905, 2.0, -1, coat="#5a4a5a", arm=[(-30, 70), (-50, 90)], arm2=[(-20, 70), (-30, 90)], tilt=-6) + "".join(paper(820 + k * 70, 860 + k * 8, 60, 40, -20 + k * 24, False) for k in range(3))
    return b


def farewell():
    b = rect(0, 0, W, 700, "#8a8a78") + vgrad(0, 700, W, 200, "#4a3a2a", "#241a14") + "".join(g(rect(0, 0, 90 - k * 8, 260 - k * 16, "#3a2a1c", 4), 260 + k * 170, 620 - k * 10, 1.0) for k in range(7)) + path("M0 900 L560 520 L1040 520 L1600 900 Z", "#6a5a46") + rect(560, 340, 480, 180, "#f0e8d0") + glow(800, 430, 360, "#ffe8b0", .5)
    b += katya(800, 560, 0.6, 1, dress="#1e1c26") + prof(1250, 905, 2.1, -1, coat="#5a4a5a", arm=[(-40, 60), (-80, 40)], tilt=-4) + g(rect(0, 0, 180, 640, "#3a2a1c", 6), 1480, 280, 1.0, 1, op(.6))
    return b


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#10131c"/>' + vgrad(0, 0, S, 2300, "#10162a", "#2a3550", "#6a7a98")
    r = R(301)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(2, 5), "#f4ecd8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(70))
    b += circ(2530, 1560, 130, "#f2ecd8") + glow(2530, 1560, 600, "#e8ecf8", .22)
    b += rect(0, 2150, S, 850, "#161a26") + rect(900, 1500, 1200, 700, "#2a3040", 20) + rect(960, 1560, 1080, 560, "#0e1018", 12) + glow(1500, 1800, 900, "#ffc873", .4)
    b += g(prof(0, 0, 1.0, 1, sit=True, seat="#4a2e1c", coat="#5a4a5a", arm=[(40, 70), (60, 90)], tilt=14), 1380, 2850, 5.0) + g(lamp(0, 0, 1.0, "#3a7a5a"), 1950, 2300, 3.2)
    b += g(katya(0, 0, 1, -1, dress="#12121a"), 600, 3000, 3.4) + path("M100 2600 L0 3000 L800 3000 Z", "#0a0c14", "", 0, op(.5))
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("Скучная", 330), ("история", 330)], ["ИЗ ЗАПИСОК СТАРОГО ЧЕЛОВЕКА"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("A Dreary", 330), ("Story", 330)], ["FROM THE NOTES OF AN OLD MAN"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="64" letter-spacing="6" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_name": name, "02_night": night, "03_wife": wife, "04_varya": varya_memory, "05_liza": liza_morning, "06_walk": walk, "07_porter": porter_scene,
         "08_prosector": prosector_scene, "09_procession": procession, "10_lecture": lecture, "11_lecture_weak": lecture_weak, "12_colleague": colleague, "13_student": student_scene,
         "14_doctor": doctor, "15_katya_child": katya_child, "16_theatre": theatre_talk, "17_katya_letters": katya_leaves, "17b_letter_reply": letter_reply,
         "18_katya_flat": katya_flat, "18b_katya_sofa": katya_sofa, "19_gnekker": gnekker_scene, "20_dinner": dinner, "20b_dinner_table": dinner_table,
         "21_kharkov": kharkov_request, "22_evening": evening, "23_katya_sofa": katya_sofa2, "24_complaint": complaint, "25_tea": tea, "26_mikhail": mikhail_arrives,
         "27_patience": patience, "28_students": students_scene, "29_gossip": gossip, "30_night_walk": night_walk, "31_dacha": dacha_drive, "32_french_books": french_books,
         "32b_serious_articles": serious_articles, "33_porter_visit": porter_visit, "34_dinner_hen": dinner_hen, "35_outburst": outburst, "36_drive": drive,
         "37_mikhail_gate": mikhail_gate, "38_night_terror": night_terror, "39_liza_room": liza_room, "40_katya_window": katya_window, "41_kharkov_room": kharkov_room,
         "42_telegram": telegram, "43_dawn": dawn, "44_katya_arrives": katya_arrives, "45_farewell": farewell}
if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")
