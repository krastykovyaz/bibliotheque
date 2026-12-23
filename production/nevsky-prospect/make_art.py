#!/usr/bin/env python3
"""The illustrations of Nevsky Prospect: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, the same few people look the same everywhere:
Piskaryov thin and pale, dark hair, a dark tail-coat and cloak; Pirogov a fair lieutenant with a small moustache, dark green uniform coat and gold epaulettes;
Schiller the stout German tinsmith with a red waistcoat and apron; Hoffmann the bootmaker and Kunz the joiner; Schiller's wife the pretty blonde; the dark-haired
beauty in a bright red cloak (lilac at the ball); her friend; the footman in red livery; the Persian in a white turban; the narrator in a long cloak and tall hat.
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
from artlib import *

# ---------------------------------------------------------------- the people
def pisk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3440")
    return man(x, y, s, flip, hair="#2c1c14", style="short", wide=.86, tall=.98, **k)


def epaul(x, y, s, flip=1, tall=1.0):
    sh = 262 * tall * s
    return "".join(rect(x + dx * s * flip - 11 * s, y - sh + 6 * s, 26 * s, 11 * s, GOLD, 3) for dx in (-36, 36))


def piro(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c5040")
    return man(x, y, s, flip, hair="#d9b46a", style="short", moust="#b8924a", wide=1.0, shirt="#efe9dc", **k) + epaul(x, y, s, flip)


def schiller(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a03c36")
    return man(x, y, s, flip, hair="#d6c08a", style="bald", wide=1.4, tall=.92, apron=True, **k)


def hoffmann(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5a6c")
    return man(x, y, s, flip, hair="#3a2618", style="short", beard=("#3a2618", 22), wide=1.1, apron=True, **k)


def kunz(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a3a")
    return man(x, y, s, flip, hair="#7a5a3a", style="short", moust="#7a5a3a", wide=1.2, tall=1.05, apron=True, **k)


def blonde(x, y, s=1.0, flip=1, dress="#c4d0e0", **k):
    return woman(x, y, s, flip, dress=dress, hair="#ecc868", style="bun", **k)


def beauty(x, y, s=1.0, flip=1, dress="#b8423a", **k):
    return woman(x, y, s, flip, dress=dress, hair="#1c141a", style="long", **k)


def friend(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a5a6a")
    return woman(x, y, s, flip, hair="#6a4a30", style="bun", **k)


def footman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a2434")
    return man(x, y, s, flip, hair="#4a3020", style="short", trousers="#e4e0d4", chain=True, **k)


def persian(x, y, s=1.0, flip=1, sit=True, **k):
    t = ell(x + 6 * s * flip, y - (288 if sit else 330) * s, 34 * s, 22 * s, "#f2ede0") + circ(x + 6 * s * flip, y - (306 if sit else 348) * s, 9 * s, "#f2ede0")
    return man(x, y, s, flip, coat="#6a2a5a", hair=DARK, style="short", beard=(DARK, 40), sit=sit, **k) + t


def narrator(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a2a38")
    b = man(x, y, s, flip, hair="#4a3a2a", style="short", wide=1.15, **k)
    return b + ell(x + 6 * s * flip, y - 326 * s, 40 * s, 8 * s, "#1c1820") + rect(x + 6 * s * flip - 24 * s, y - 372 * s, 48 * s, 48 * s, "#1c1820", 4 * s)


def walker(x, y, s=1.0, flip=1, kind=0, **k):
    pal = [("#2e2c3a", "#201d28"), ("#4a3a30", "#2a2018"), ("#2f3a4a", "#1e2630"), ("#3f5a44", "#1e2a24"), ("#5a4a3a", "#2a2018")]
    c, t = pal[kind % 5]
    if kind % 3 == 2:
        return woman(x, y, s, flip, dress=["#c0607a", "#6a8ab4", "#e0c070", "#7ab08a", "#a080b8"][kind % 5], hair=["#5a3a24", "#e2b45c", "#2a1a14"][kind % 3], style="bun")
    return man(x, y, s, flip, coat=c, trousers=t, hair=["#3a2618", "#6a5a3a", "#2a1a14", GREY][kind % 4], style="short", moust=("#3a2618" if kind % 2 else None),
               beard=((DARK, 20) if kind % 4 == 1 else None))


def crowd(seed, n, y0, y1, s0=.5, s1=1.0, x0=0, x1=W, kinds=5):
    r = R(seed)
    pts = sorted((r.uniform(y0, y1) for _ in range(n)))
    out = ""
    for k, y in enumerate(pts):
        t = (y - y0) / max(1, (y1 - y0))
        out += walker(r.uniform(x0, x1), y, s0 + (s1 - s0) * t, r.choice([1, -1]), r.randint(0, kinds - 1))
    return out


# ---------------------------------------------------------------- the city
TONES = ["#d9c7a0", "#c8b98f", "#b9a9a0", "#d8d0b8", "#c7a58a", "#a8b0a4", "#cfbf9f"]


def facades(y, seed, tones=TONES, floors=(3, 5), x0=-40, x1=W + 40, k=1.0, lit=0.0, snow=False, dark="#00000030"):
    r = R(seed)
    b, x = "", x0
    while x < x1:
        w = r.uniform(150, 250) * k
        fl = r.randint(*floors)
        h = fl * 74 * k
        c = r.choice(tones)
        b += rect(x, y - h, w, h, c) + rect(x - 4, y - h - 12 * k, w + 8, 14 * k, "#00000040") + rect(x, y - h, w, h, dark)
        for f in range(fl):
            for cx in range(int(w // (46 * k))):
                wx, wy = x + 14 * k + cx * 46 * k, y - h + 14 * k + f * 74 * k
                on = r.random() < lit
                b += rect(wx, wy, 26 * k, 40 * k, "#ffcd6a" if on else "#4a4858", 3 * k) + (glow(wx + 13 * k, wy + 20 * k, 50 * k, "#ffc873", .45) if on else "")
                b += rect(wx - 2 * k, wy - 5 * k, 30 * k, 5 * k, "#efe6d2", 0, op(.7))
        b += rect(x + w / 2 - 14 * k, y - 50 * k, 28 * k, 50 * k, "#3a2a24") + (rect(x, y - h - 12 * k, w, 6 * k, "#fff", 0, op(.8)) if snow else "")
        x += w
    return b


def spire(x, y, s=1.0, col="#d9b858"):
    return g(rect(-16, -140, 32, 140, "#c9b890") + path("M-30 -140 L0 -330 L30 -140 Z", "#a8a48c") + path("M-8 -330 L0 -470 L8 -330 Z", col) + circ(0, -480, 7, col) + path("M-12 -400 q12 -26 24 0", "none", col, 4), x, y, s)


def street(sky=("#c8d4e0", "#efe6d2"), tone="day", seed=11, ground=("#8b8a80", "#4a4a44"), lit=0.0, k=1.0, snow=False, hz=470, tones=TONES):
    b = vgrad(0, 0, W, hz + 30, *sky) + spire(800, hz - 150, 1.0, "#d9b858") + hill(hz - 10, "#8d94a0" if tone != "night" else "#1a1626", seed + 2, 10)
    b += facades(hz + 20, seed, tones if tone == "day" else (["#6a6070", "#5a5468", "#706478", "#5c586a"] if tone == "night" else ["#b8a890", "#a89888", "#b0a0a0", "#9c9488"]), (2, 4), k=k, lit=lit, snow=snow)
    b += vgrad(0, hz + 20, W, H - hz - 20, *ground)
    b += rect(0, hz + 20, W, 8, "#00000040")
    if tone == "night":
        b += rect(0, 0, W, H, "#0c0816", 0, op(.3))
    return b


def lamppost(x, y, s=1.0, lit=True):
    b = rect(-5, -280, 10, 280, "#1c1820") + rect(-16, -296, 32, 22, "#2a2630") + rect(-12, -312, 24, 18, "#ffd890" if lit else "#6a6a6a") + path("M-18 -314 L0 -334 L18 -314 Z", "#1c1820") + rect(-14, 0, 28, 14, "#1c1820")
    return (glow(x, y - 300 * s, 230 * s, "#ffc873", .65) if lit else "") + g(b, x, y, s)


def signboard(x, y, kind="pots", s=1.0):
    b = rect(-60, -40, 120, 80, "#efe6d2", 6) + rect(-56, -36, 112, 72, "none", 0, 'stroke="#7a3a34" stroke-width="4"')
    if kind == "pots":      # coffee pots and a samovar
        b += path("M-40 20 L-30 -12 L-8 -12 L-2 20 Z", "#b87a3a") + path("M-34 -12 Q-20 -26 -6 -12", "none", "#b87a3a", 4) + rect(10, -18, 30, 38, "#c88a3a", 6) + rect(18, -28, 14, 10, "#c88a3a")
    elif kind == "scissors":
        b += path("M-34 -20 L30 24 M-34 24 L30 -20", "none", "#4a5a6a", 6) + circ(-36, -24, 9, "none", 'stroke="#4a5a6a" stroke-width="5"') + circ(-36, 28, 9, "none", 'stroke="#4a5a6a" stroke-width="5"')
    elif kind == "boot":
        b += path("M-20 -26 L10 -26 L10 4 L36 14 L36 28 L-20 28 Z", "#5a3a28")
    return g(rect(-4, -90, 8, 60, "#2a1a14") + b, x, y, s)


def carriage(x, y, s=1.0, flip=1, col="#2a3a5a"):
    b = rect(-120, -150, 230, 90, col, 14) + rect(-100, -138, 70, 54, "#d0d8e0") + rect(-18, -138, 70, 54, "#d0d8e0") + circ(-70, -40, 38, "#1c1820") + circ(-70, -40, 20, "#8a7a5a") + circ(60, -40, 38, "#1c1820") + circ(60, -40, 20, "#8a7a5a")
    return g(b, x, y, s, flip)


def nevsky_night(seed=21, lamps=(260, 760, 1280), k=1.0, lit=.45):
    b = street(("#161226", "#3a2c4a"), "night", seed, ("#3a3640", "#17141c"), lit, k)
    for x in lamps:
        b += lamppost(x, 640, 1.0)
    return b


def butterfly(x, y, s=1.0, col="#e0a050", rot=0):
    return g(ell(-10, -4, 16, 22, col, 'transform="rotate(-30 -10 -4)"') + ell(10, -4, 16, 22, col, 'transform="rotate(30 10 -4)"') + ell(-8, 12, 10, 14, col, op(.8)) + ell(8, 12, 10, 14, col, op(.8)) + rect(-2, -14, 4, 34, "#2a1a14", 2), x, y, s, 1, f'rotate({rot})' if False else "")


def room(wallc="#7a6a58", stripe="#6a5a48", floor="#3a2a20", fy=640, window_=True, night=False, bare=False):
    b = wall(wallc, stripe, floor, fy)
    if window_:
        b += window(1140, 90, 320, 400, ("#101828", "#2a3450") if night else ("#c8ccd0", "#e4e0d4"), rain=False, curtain=None if bare else "#6a3040", garden=False)
    return b


def easel(x, y, s=1.0, canvas="#e8e0cc", broken=False):
    b = line(-70, 0, -10, -300, "#4a2e1c", 12) + line(70, 0, 10, -300, "#4a2e1c", 12) + line(0, 0, 0, -250, "#4a2e1c", 10) + rect(-70, -250, 140, 14, "#4a2e1c") + rect(-62, -246, 124, 8, "#4a2e1c")
    b += rect(-58, -390, 116, 150, canvas, 3) + path("M-50 -270 Q-10 -330 50 -290 L50 -250 L-50 -250 Z", "#6a8a6a") + ell(8, -340, 16, 12, "#e4b89a")
    return g(b, x, y, s, 1, 'transform-origin="0 0"' if False else "")


def plaster_head(x, y, s=1.0):
    return g(rect(-30, -22, 60, 22, "#d8cdb4") + path("M-26 -22 C-34 -80 -10 -100 4 -100 C26 -100 34 -70 26 -22 Z", "#e6dcc6") + circ(8, -64, 4, "#bdb09a") + path("M-4 -50 L-14 -34 L2 -34", "none", "#bdb09a", 3), x, y, s)


def sofa_(x, y, w=360, col="#5a2e34", flip=1):
    return sofa(x, y, w, col, flip)


def teapot_table(x, y, w=380):
    return table(x, y, w, 150) + samovar(x - w * .25, y - 8, .55) + cup(x + w * .1, y - 4) + cup(x + w * .28, y - 2)


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def mirror(x, y, w, h):
    return rect(x - 18, y - 18, w + 36, h + 36, GOLD, 10) + rect(x - 6, y - 6, w + 12, h + 12, "#8a6a2a", 6) + vgrad(x, y, w, h, "#8da0a8", "#4d5e64")


def pipe_smoke(x, y, n=7, s=1.0):
    return "".join(ell(x + k * 46 * s, y - k * 20 * s, (30 - k * 2) * s, (12 - k * .6) * s, "none", f'stroke="#e8e4dc" stroke-width="{4 - k * .3:.1f}" opacity="{.85 - k * .08:.2f}"') for k in range(n))


def coffeepots(x, y, s=1.0):
    return g(path("M-50 0 L-38 -62 L-6 -62 L-2 0 Z", "#c08a3a") + path("M-42 -62 Q-22 -88 -2 -62", "none", "#c08a3a", 6) + rect(10, -52, 44, 52, "#b8802c", 8) + rect(20, -70, 24, 18, "#b8802c") + path("M54 -34 q22 4 0 22", "none", "#b8802c", 6)
             + path("M-98 0 L-90 -48 L-70 -48 L-66 0 Z", "#9a9aa6"), x, y, s)


def spur(x, y, s=1.0):
    return g(path("M-40 0 Q-48 -40 -10 -50 L10 -50 Q48 -40 40 0", "none", "#c0c4d0", 8) + circ(-44, 0, 7, "#c0c4d0") + circ(44, 0, 7, "#c0c4d0") + path("M0 -50 L0 -86", "none", "#c0c4d0", 7) + circ(0, -96, 14, "#d8dce4") + circ(0, -96, 5, "#6a6a76"), x, y, s)


def dagger(x, y, s=1.0, rot=0):
    return g(path("M-6 0 L6 0 L6 -150 L0 -176 L-6 -150 Z", "#c8ccd8") + rect(-26, -10, 52, 12, GOLD, 4) + rect(-7, 2, 14, 46, "#6a2c34", 3) + circ(0, 54, 8, GOLD), x, y, s, 1, f'transform="rotate({rot})"' if False else "")


# ================================================================ the pictures
def p01_nevsky_panorama():
    b = street(("#b4cde0", "#f2ead2"), "day", 11, ("#a4a296", "#6a6a60"))
    b += crowd(101, 16, 520, 600, .34, .5) + carriage(500, 560, .5) + carriage(1180, 570, .5, -1, "#5a3a2a")
    b += crowd(102, 9, 640, 740, .6, .85)
    b += man(240, 880, 1.55, 1, coat="#6a6a5a", trousers="#3a3a30", hair=GREY, style="short", moust=GREY, arm=[(14, 70), (30, 100)], wide=1.2)
    b += woman(880, 890, 1.45, 1, dress="#d8a0b0", hair="#6a4a30", style="bun", arm=[(30, 40), (60, 20)]) + path("M930 560 Q1000 470 1090 560 Z", "#c0506a") + line(1010, 520, 1010, 640, "#4a3020", 4)
    b += piro(1330, 900, 1.5, -1, arm=[(-10, 70), (-20, 100)]) + line(1385, 790, 1330, 860, "#c8ccd8", 6)
    return b


def p02_morning_street():
    b = street(("#f0b8a0", "#fbe8c0"), "day", 12, ("#8f8a80", "#4a4640"), 0.05)
    b += rect(560, 330, 460, 330, "#d9c9a0") + rect(600, 420, 160, 240, "#3a4a5a") + rect(800, 420, 160, 240, "#c0803a") + rect(570, 300, 440, 44, "#7a3a34") + rect(610, 350, 360, 50, "#efe6d2", 4)
    b += "".join(ell(630 + k * 70, 395, 24, 9, "#c88a3a") for k in range(4))
    b += path("M0 700 C500 680 1100 690 1600 700 L1600 900 L0 900 Z", "#9a968c")
    for k, x in enumerate((110, 300, 420)):
        b += woman(x, 880 - k * 10, 1.35 - k * .1, 1, dress=["#4a3a3a", "#5a4a44", "#3a3a44"][k], hair="#8a8a90", style="scarf", wide=1.1, arm=[(26, 56), (48, 70)])
    b += man(1010, 880, 1.45, -1, coat="#e8e2d2", hair="#4a3a2a", style="short", apron=True, tilt=8, arm=[(-14, 80), (-30, 120)]) + line(1000, 900, 1100, 770, "#7a5a30", 7) + path("M1100 770 l40 6 l-8 20 l-44 -4 Z", "#9a7a40")
    b += man(1370, 890, 1.4, -1, coat="#6a5a46", trousers="#5a5040", hair="#7a5a3a", style="short", beard=("#7a5a3a", 20)) + "".join(circ(1318 + k * 20, 874 + (k % 2) * 6, 5, "#f6f2e6") for k in range(5)) + "".join(circ(1348 + k * 18, 884, 5, "#f6f2e6") for k in range(3))
    b += rect(180, 640, 120, 60, "#c88a3a", 6) + "".join(ell(200 + k * 36, 640, 20, 9, "#d89a48") for k in range(3))
    return b


def p03_tutors_noon():
    b = street(("#a8d0ec", "#f6f0dc"), "day", 13, ("#a8a69a", "#6a6a60"))
    b += crowd(103, 8, 540, 640, .36, .5) + signboard(1370, 520, "scissors", 1.1)
    b += man(330, 890, 1.55, 1, coat="#2c3a50", trousers="#3a3a40", hair="#d6a860", style="short", beard=("#d6a860", 24), arm=[(20, 70), (60, 80)], tall=1.05) + child(470, 890, 1.6, 1, "#4a5a8a", "#e2b45c")
    b += man(790, 890, 1.55, 1, coat="#5a3a3a", trousers="#2a2428", hair=DARK, style="short", moust=DARK, arm=[(20, 70), (60, 80)]) + child(940, 890, 1.6, 1, "#3a6a5a", BROWN)
    b += woman(1250, 890, 1.5, 1, dress="#9a6a84", hair="#e8d0a0", style="bun", arm=[(30, 50), (60, 70)]) + child(1380, 890, 1.55, 1, "#c0607a", FAIR) + child(1470, 890, 1.45, 1, "#6a8ab4", BROWN)
    b += "".join(rect(x - 20, 700, 40, 14, "#fff", 4, op(.0)) for x in (0,))
    return b


def p04_promenade():
    b = street(("#b0d0ec", "#f4ecd8"), "day", 14, ("#a8a69a", "#6a6a60"), 0.0)
    r = R(5)
    for k in range(16):
        b += butterfly(r.uniform(60, 1540), r.uniform(80, 420), r.uniform(.8, 1.7), r.choice(["#e0a050", "#d86a8a", "#8aa0e0", "#f0d070", "#a080d0"]))
    b += "".join(walker(120 + k * 220, 800 + (k % 2) * 40, 1.25 + (k % 2) * .15, -1 if k % 3 == 0 else 1, k) for k in range(7))
    b += man(580, 900, 1.65, 1, coat="#1c1c26", hair=DARK, style="short", beard=(DARK, 34), moust=DARK, arm=[(20, 70), (40, 100)], wide=.95)
    b += woman(1000, 900, 1.65, -1, dress="#e8b0c0", hair="#6a4a30", style="bun", wide=1.5, arm=[(-30, 40), (-60, 20)]) + woman(1260, 905, 1.6, -1, dress="#a8c0e0", hair="#e2b45c", style="bun", wide=1.5)
    return b


def p04b_boot_watchers():
    b = street(("#b0d0ec", "#f4ecd8"), "day", 15, ("#a8a69a", "#6a6a60"))
    b += man(560, 880, 1.6, 1, coat="#3a4a6a", trousers="#2a2a34", hair="#5a3a24", style="short", moust="#5a3a24", arm=[(20, 70), (40, 100)])
    b += man(300, 870, 1.55, 1, coat="#6a5a46", trousers="#3a3228", hair=GREY, style="short", tilt=24, arm=[(14, 70), (24, 90)]) + line(375, 820, 520, 860, "#e8e0cc", 3, op(.6))
    b += man(1050, 880, 1.6, -1, coat="#2a3a2a", hair="#2a1a14", style="short", beard=(DARK, 20), tilt=-16, arm=[(-14, 70), (-24, 90)]) + man(840, 900, 1.6, 1, coat="#5a2a3a", trousers="#2a2830", hair=DARK, style="short", moust=DARK)
    b += man(1340, 890, 1.55, 1, coat="#4a4a5a", hair="#6a5a3a", style="short", tilt=-12) + "".join(path(f"M{1240 + k * 16} 520 l-8 -26 l18 6 Z", "#ffe8a0", None, 0, op(.8)) for k in range(0))
    return b


def p05_green_uniforms():
    b = street(("#f2c890", "#fbeccc"), "day", 16, ("#a09888", "#5a554a"))
    b += glow(1250, 330, 520, "#ffd890", .5)
    for k in range(6):
        b += man(150 + k * 260, 880 - (k % 3) * 28, 1.45 - (k % 3) * .12, 1, coat="#3f6a4a", trousers="#2a2830", hair=["#3a2a1a", GREY, "#5a3a2a"][k % 3], style=["short", "bald", "short"][k % 3], tilt=14,
                 arm=[(18, 70), (34, 100)], wide=1.0 + (k % 2) * .1)
        b += rect(150 + k * 260 + 42, 880 - (k % 3) * 28 - 215, 54, 36, "#e8dcc0", 3)
    return b


def p06_lamplighter():
    b = street(("#40385a", "#e0a870"), "dusk", 17, ("#6a6458", "#2a2822"), 0.25)
    b += lamppost(260, 700, 1.15, True) + lamppost(1100, 640, 1.0, True) + lamppost(1480, 600, .85, True)
    b += line(300, 700, 430, 300, "#7a5a30", 9) + line(330, 700, 460, 300, "#7a5a30", 9) + "".join(line(318 + k * 22, 640 - k * 66, 349 + k * 22, 640 - k * 66, "#7a5a30", 6) for k in range(5))
    b += man(430, 360, .8, 1, coat="#8a7a5a", hair=GREY, style="short", moust=GREY, arm=[(20, -20), (40, -60)], tilt=-8) + path("M386 150 C392 100 480 100 486 150 L470 220 L400 220 Z", "#a89466")
    b += "".join(rect(600 + k * 160, 450, 120, 70, "#ffd27a") + glow(660 + k * 160, 485, 110, "#ffc873", .5) + rect(612 + k * 160, 462, 96, 46, "#c8785a") for k in range(3))
    b += "".join(path(f"M{x} 900 L{x+40} 700", "none", "#00000050", 40) for x in (700, 900, 1250))
    b += crowd(106, 8, 700, 860, .8, 1.2, 640, 1540)
    return b


def p07_the_parting():
    b = nevsky_night(22, (400, 1000, 1500), 1.0, .5)
    b += man(420, 880, 1.75, 1, coat="#2a2c2a", hair="#d9b46a", style="short", moust="#b8924a", arm=[(30, 20), (60, 0)]) + epaul(420, 880, 1.75, 1) + pisk(760, 890, 1.6, -1, arm=[(-20, 70), (-30, 100)], tilt=6)
    b += beauty(1140, 760, .85, 1, arm=[(14, 60), (26, 90)]) + path("M1085 520 C1130 480 1190 500 1210 560 C1180 600 1120 620 1086 600 Z", "#c84a3c", None, 0, op(.9)) + blonde(1350, 740, .8, 1, dress="#d0c8e0")
    return b


def p08_petersburg_artist():
    b = room("#8a7a62", "#7a6a52", "#3a2a20", 640, True, False, True)
    b += "".join(rect(60 + k * 160, 40, 110, 120, ["#8a6a50", "#5a6a5a", "#7a6a7a"][k % 3], 3) + rect(68 + k * 160, 48, 94, 104, ["#c8b890", "#a8b8a0", "#c8a8a0"][k % 3]) for k in range(3))
    b += plaster_head(1000, 640, 1.4) + g(path("M-20 0 L-4 -60 L24 -66 L36 0 Z", "#cfa88a"), 1320, 700, 1.3) + g(path("M-50 0 L-30 -26 L30 -26 L50 0 Z", "#d8cdb4"), 640, 720, 1.1)
    b += easel(300, 850, 1.7, "#e8e0cc") + path("M560 640 l40 0 l10 30 l-60 4 Z", "#efe6d2", None, 0, op(0))
    b += chair(740, 830, 1.2) + woman(740, 830, 1.35, -1, dress="#5a4a46", hair="#8a8a90", style="scarf", sit=True, seat=None, wide=1.05)
    b += pisk(480, 900, 1.65, 1, arm=[(30, 40), (70, 20)]) + path("M552 640 C560 600 600 600 604 640 Z", "#e6d8b0") + ell(580, 654, 60, 24, "#d8c898") + "".join(circ(540 + k * 20, 656 + (k % 2) * 6, 6, c) for k, c in enumerate(("#c0504c", "#e0b040", "#5a8ac0", "#6a9a5a")))
    b += man(1180, 900, 1.5, -1, coat="#4a5a6c", hair=BROWN, style="short", sit=True, seat="#4a2e1c", arm=[(-30, 60), (-60, 50)]) + path("M1100 690 q-60 6 -70 40 q50 6 80 -20 Z", "#b8803a")
    b += rug(900, 870, 700, "#4a3a3c")
    return b


def p09_her_glance():
    b = nevsky_night(23, (300, 900, 1450), 1.0, .45)
    b += beauty(520, 900, 2.35, 1, tilt=-8, arm=[(14, 60), (40, 100)]) + path("M370 410 C300 460 280 640 340 760 L420 760 L440 520 Z", "#c84a3c", None, 0, op(.85))
    b += pisk(1180, 780, 1.1, -1, tilt=14, arm=[(-14, 70), (-24, 90)]) + "".join(signboard(920 + k * 270, 520, ["scissors", "boot", "pots"][k], .8) for k in range(2))
    return b


def p10_whirling_street():
    b = vgrad(0, 0, W, H, "#241a38", "#7a4a4a", "#d8a060")
    r = R(31)
    for k in range(9):
        x = r.uniform(-60, 1500)
        rot = r.choice([-22, -14, 10, 18, 180, 168, -30])
        b += g(rect(-90, -220, 180, 220, r.choice(["#b8a888", "#a89888", "#c0a890"]), 4) + "".join(rect(-70 + c * 52, -190 + f * 64, 32, 40, "#ffcd6a" if r.random() < .6 else "#4a4858") for c in range(3) for f in range(3)), x, r.uniform(380, 740), r.uniform(.8, 1.4), 1, f'transform="rotate({rot})"') if False else \
            f'<g transform="translate({x:.0f} {r.uniform(380, 740):.0f}) rotate({rot}) scale({r.uniform(.8, 1.4):.2f})">' + rect(-90, -220, 180, 220, r.choice(["#b8a888", "#a89888", "#c0a890"]), 4) + "".join(rect(-70 + c * 52, -190 + f * 64, 32, 40, "#ffcd6a" if r.random() < .6 else "#4a4858") for c in range(3) for f in range(3)) + "</g>"
    b += path("M0 700 C300 600 600 800 900 700 C1200 600 1400 800 1600 720 L1600 900 L0 900 Z", "#6a6a70") + path("M200 560 Q500 380 800 560", "none", "#8a8a96", 26) + line(480 , 470, 560, 560, "#241a38", 18)
    b += "".join(line(0, 640 + k * 38, W, 600 + k * 50, "#c0b8c0", 3, op(.25)) for k in range(6))
    b += rect(1090, 180, 330, 660, "#c8b896") + "".join(rect(1118 + c * 100, 220 + f * 140, 60, 100, "#ffd070") + glow(1148 + c * 100, 270 + f * 140, 80, "#ffc873", .5) for c in range(3) for f in range(4))
    b += rect(1040, 780, 450, 20, "#1c1820") + "".join(rect(1060 + k * 52, 740, 10, 60, "#1c1820") for k in range(8))
    b += woman(1330, 770, .5, -1, dress="#b8423a", hair="#1c141a", style="long", arm=[(-14, 60), (-6, 40)]) + pisk(560, 860, 1.5, 1, tilt=10, arm=[(30, 60), (60, 60)])
    return b


def p11_the_room():
    b = wall("#8a7e6a", "#7e7260", "#3a2c24", 650) + rect(0, 0, W, 90, "#00000020")
    b += "".join(path(f"M{x} 0 L{x+60} 60 L{x+120} 0", "none", "#d8d4cc", 2, op(.6)) for x in (80, 700, 1300)) + line(1280, 0, 1330, 120, "#d8d4cc", 2, op(.6)) + circ(1330, 126, 6, "#2a2a2a")
    b += rect(180, 140, 300, 340, "#2a2030") + rect(196, 156, 268, 308, "#8a96a0") + line(330, 156, 330, 464, "#2a2030", 8) + "".join(line(200, 200 + k * 48, 460, 200 + k * 48, "#fff", 2, op(.25)) for k in range(5))
    b += rect(1160, 220, 180, 440, "#4a3a34") + rect(1190, 450, 18, 200, "#2a2a30") + ell(1198, 664, 30, 10, "#1c1820") + path("M1194 640 l-18 -20 l20 -4 Z", "#c0c4d0", None, 0, op(.0)) + rect(1190, 560, 90, 14, "#a82a34") + circ(1255, 654, 8, "#c0c4d0")
    b += g(table(0, 0, 340, 130, "#7a5a3a"), 640, 660) + "".join(rect(560 + k * 54, 640, 38, 54, "#efe6d2", 3, op(.9)) for k in range(3))
    b += woman(650, 760, 1.4, 1, dress="#6a4a5a", hair="#4a3a2a", style="bun", sit=True, seat="#4a2e1c", arm=[(30, 40), (60, 20)], arm2=[(20, 40), (50, 20)]) + piano(1000, 800, .9) + woman(920, 860, 1.3, -1, dress="#8a6a5a", hair="#3a2a1a", style="bun", sit=True, seat="#4a2e1c")
    b += mirror(1360, 150, 160, 220) + woman(1320, 900, 1.5, -1, dress="#a09098", hair="#3a2a1a", style="long", arm=[(-20, 40), (-30, 10)])
    b += pisk(160, 900, 1.75, 1, tilt=-6, arm=[(14, 70), (24, 100)], coat="#3a3440")
    b += rug(760, 880, 520, "#6a3a3a")
    return b


def p12_the_smile():
    b = wall("#8a7e6a", "#7e7260", "#3a2c24", 650)
    b += rect(150, 130, 260, 330, "#2a2030") + rect(166, 146, 228, 298, "#8a96a0") + line(280, 146, 280, 444, "#2a2030", 8)
    b += friend(1230, 880, 1.5, -1, arm=[(-20, 40), (-30, 10)]) + friend(1470, 880, 1.45, -1, dress="#8a6a5a", arm=[(-20, 40), (-30, 10)])
    b += beauty(950, 900, 2.2, -1, dress="#b8423a", arm=[(-20, 60), (-50, 50)]) + glow(950, 440, 360, "#ffd890", .3)
    b += pisk(300, 900, 1.9, 1, tilt=-12, arm=[(14, 70), (24, 100)])
    return b


def p13_the_garret():
    b = room("#6a5e52", "#5a4e42", "#2e2018", 640, True, True, True) + glow(1300, 300, 400, "#9ab0d8", .25)
    b += easel(250, 860, 1.7, "#cfc8b6") + plaster_head(520, 700, 1.5)
    b += bed(1160, 860, 1.3, "#4a3a44") + chair(700, 880, 1.45) + pisk(700, 880, 1.5, -1, sit=True, tilt=16, arm=[(-10, 70), (-40, 100)], arm2=[(-10, 70), (-40, 110)])
    b += candle(900, 830, 1.1) + g(table(0, 0, 260, 120, "#6a4a30"), 900, 830)
    b += glow(900, 760, 480, "#ffc873", .4)
    return b


def p14_the_footman():
    b = room("#6a5e52", "#5a4e42", "#2e2018", 640, True, True, True)
    b += g(table(0, 0, 340, 130, "#6a4a30"), 560, 700) + candle(560, 700, 1.3) + glow(560, 640, 520, "#ffc873", .4)
    b += chair(380, 880, 1.45) + pisk(380, 880, 1.5, 1, sit=True, tilt=-10, arm=[(20, 60), (50, 80)], arm2=[(20, 60), (50, 80)])
    b += rect(1050, 200, 250, 560, "#2a2030") + rect(1066, 216, 218, 528, "#0e0a14") + footman(1250, 900, 1.8, -1, arm=[(-20, 60), (-50, 40)], tilt=-8) + glow(1250, 560, 400, "#ffc873", .3)
    b += carriage(1450, 400, .55, -1, "#1c2438")
    return b


def p15_great_hall():
    b = rect(0, 0, W, H, "#5a4a3a") + vgrad(0, 0, W, 640, "#e8dcc0", "#cbbd9c")
    b += "".join(rect(70 + k * 380, 0, 80, 700, "#f4eee0") + rect(60 + k * 380, 0, 100, 40, "#d8ccae") + rect(60 + k * 380, 660, 100, 40, "#d8ccae") + rect(80 + k * 380, 0, 14, 700, "#fff", 0, op(.6)) for k in range(5))
    b += vgrad(0, 700, W, 200, "#bfa070", "#6a5030")
    b += path("M600 720 L1100 720 L1500 200 L1340 120 L760 700 Z", "#d9c8a0") + "".join(line(640 + k * 40, 720 - k * 56, 1500 - 0, 200 + 10 * k, "#a08850", 3, op(.5)) for k in range(0)) + path("M600 722 L1180 722 L1500 200", "none", "#d9b858", 10)
    b += "".join(line(660 + k * 76, 700 - k * 60, 1100 + k * 40, 700 - k * 58, "#a89868", 3, op(.7)) for k in range(7))
    b += glow(800, 120, 420, "#ffe2a0", .6) + line(800, 0, 800, 90, "#6a5a3a", 5) + "".join(circ(800 + (k - 3) * 22, 104, 8, "#ffd890") for k in range(7))
    b += "".join(walker(900 + k * 90, 560 - k * 60, .55 - k * .02, 1, k + 1) for k in range(5))
    b += man(260, 880, 1.7, 1, coat="#e0d8c0", trousers="#c8c0a8", hair=GREY, style="bald", wide=1.3, arm=[(14, 70), (24, 100)]) + rect(190, 590, 140, 22, GOLD, 4) + path("M175 640 L360 640 L350 790 L185 790 Z", "none", GOLD, 6)
    b += footman(500, 900, 1.65, 1, arm=[(30, 40), (70, 20)]) + pisk(740, 890, 1.55, 1, tilt=8, arm=[(14, 70), (26, 90)])
    b += "".join(rect(60 + k * 150, 790 + (k % 2) * 40, 90, 26, ["#4a3a30", "#6a5a4a", "#3a2a2a"][k % 3], 8) for k in range(3))
    return b


def ballroom(dim=False):
    b = rect(0, 0, W, H, "#5a4a3a") + rect(0, 0, W, 620, "#e0d4b8") + "".join(rect(60 + k * 220, 80, 120, 360, "#7a90a8") + rect(54 + k * 220, 70, 132, 14, "#f6eed8") for k in range(7))
    b += rect(0, 620, W, 280, "#b08c58") + "".join(line(0, 640 + k * 40, W, 640 + k * 40, "#8a6e44", 2) for k in range(7))
    for x in (300, 800, 1300):
        b += glow(x, 110, 300, "#ffe2a0", .6) + line(x, 0, x, 80, "#6a5a3a", 4) + "".join(circ(x + (k - 3) * 22, 96, 8, "#ffd890") for k in range(7))
    b += rect(560, 380, 480, 70, "#8a6a3a", 4) + rect(580, 330, 440, 54, "#a07a40") + "".join(rect(600 + k * 100, 350, 50, 24, "#2a1a14", 4) for k in range(4))
    if dim:
        b += rect(0, 0, W, H, "#1a1218", 0, op(.3))
    return b


def p16_the_dancers():
    b = ballroom()
    r = R(41)
    for k in range(12):
        x = r.uniform(80, 1520)
        b += walker(x, r.uniform(700, 800), .95, 1, k + 1) if r.random() < .6 else ""
    b += woman(900, 780, 1.9, 1, dress="#a58ac4", hair="#1c141a", style="long", arm=[(30, 40), (60, 20)], wide=1.4) + man(1130, 780, 1.8, -1, coat="#26365a", hair="#3a2618", style="short", moust="#3a2618", arm=[(-30, 40), (-70, 20)])
    b += woman(500, 790, 1.8, 1, dress="#e0b0c0", hair="#e2b45c", style="bun", wide=1.4) + man(700, 780, 1.8, -1, coat="#1c1c26", hair=DARK, style="short", moust=DARK)
    b += ell(180, 800, 220, 260, "#1c141a") + "".join(path(f"M{110 + k * 30} 560 q16 20 6 40", "none", "#3a2a2a", 6) for k in range(6))
    b += pisk(1320, 900, 1.8, -1, tilt=6, arm=[(-14, 70), (-24, 100)], coat="#3a3440") + "".join(circ(1260 + k * 14, 700 + k * 22 % 90, 7, c) for k, c in enumerate(("#c0504c", "#e0b040", "#5a8ac0", "#6a9a5a", "#c0504c", "#e0b040")))
    b += man(1500, 890, 1.7, -1, coat="#2a3a6a", hair="#3a2a1a", style="short", moust="#3a2a1a") + epaul(1500, 890, 1.7, -1) + man(1580, 900, 1.5, -1, coat="#2a3a6a", hair="#6a4a2a", style="short")
    return b


def p17_lilac_dress():
    b = ballroom(True) + glow(740, 600, 520, "#ffe2a0", .35)
    b += sofa(740, 900, 460, "#6e3a54") + beauty(740, 850, 1.9, 1, dress="#a58ac4", sit=True, arm=[(30, 40), (50, 60)], arm2=[(20, 60), (50, 90)]) if False else sofa(760, 900, 460, "#6e3a54") + beauty(760, 850, 1.95, 1, dress="#a58ac4", sit=True, wide=1.4, arm=[(14, 60), (40, 70)])
    b += pisk(540, 890, 1.75, 1, tilt=-8, arm=[(14, 70), (24, 100)], coat="#3a3440")
    b += man(1150, 890, 1.75, -1, coat="#1c1c26", hair="#5a3a24", style="short", moust="#5a3a24", arm=[(-30, 60), (-50, 40)]) + path("M1080 350 q10 -40 40 -20 q-4 24 -40 20 Z", "#5a3a24", None, 0, op(0)) + epaul(1150, 890, 1.75, -1) + rect(1124, 600, 44, 12, GOLD, 3)
    b += "".join(walker(60 + k * 120, 760, 1.0, 1, k + 2) for k in range(3))
    return b


def p18_card_rooms():
    b = rect(0, 0, W, H, "#4a3a34") + vgrad(0, 0, W, 640, "#7a6a54", "#5a4a3a") + rect(0, 620, W, 280, "#4a3a2a") + "".join(rect(60 + k * 400, 120, 220, 380, "#2a2030", 4) + rect(76 + k * 400, 136, 188, 348, "#8a6a4a") for k in range(4))
    b += glow(500, 380, 520, "#ffc873", .35) + glow(1150, 380, 520, "#ffc873", .35)
    for x in (420, 1130):
        b += g(table(0, 0, 360, 140, "#2f5a3a"), x, 700) + "".join(rect(x - 100 + k * 50, 690, 30, 18, "#efe6d2", 2) for k in range(4))
        for dx, fl in ((-250, 1), (250, -1)):
            b += man(x + dx, 900, 1.35, fl, coat="#1c1c26", hair=GREY, style="bald", wide=1.25, sit=True, seat="#4a2e1c", arm=[(30 * fl, 70), (60 * fl, 60)])
    b += pisk(780, 900, 1.8, 1, tilt=8, arm=[(14, 70), (34, 90)])
    b += man(1480, 900, 1.65, -1, coat="#2a2a3a", hair=GREY, style="bald", wide=1.3, arm=[(-40, 20), (-80, 40)]) + circ(1448, 640, 11, GOLD) + path("M1448 650 l0 40", "none", "#c04040", 5)
    b += man(120, 880, 1.45, 1, coat="#2a2a3a", hair="#8a8a8a", style="bald", wide=1.2, arm=[(30, 60), (60, 50)])
    return b


def p19_grey_morning():
    b = room("#6e665e", "#5e564e", "#33261f", 650, True, False, True) + rect(0, 0, W, H, "#9aa0a8", 0, op(.2))
    b += bed(520, 880, 1.7, "#5a4a54") + man(560, 760, 1.25, -1, coat="#e6dfcf", hair="#2c1c14", style="short", sit=False, tilt=0, arm=[(-10, 20), (-10, 40)]) if False else bed(520, 880, 1.7, "#5a4a54") + ell(430, 650, 62, 40, "#f4efe2") + ell(430, 640, 28, 34, "#e4b89a") + ell(420, 618, 32, 22, "#2c1c14")
    b += "".join(circ(1130 + k * 20, 760, 3, "#fff", op(.6)) for k in range(0))
    b += window(1180, 110, 300, 360, ("#aab4be", "#d8dcdc"), rain=False, curtain=None, garden=False) + man(1330, 380, .4, 1, coat="#5a5a6a", hair=GREY, style="short") + rect(1290, 400, 40, 56, "#7a5a30", 4)
    b += path("M1040 140 C1000 80 1180 60 1210 120 C1250 90 1330 120 1290 190 C1290 250 1100 260 1040 190 Z", "#e8e4dc", None, 0, op(.85)) + piro(1100, 218, .42, 1, arm=[(10, 40), (22, 40)]) + ell(1148, 168, 10, 5, "#fff", op(.5)) + "".join(ell(1170 + k * 16, 172 - k * 6, 8, 4, "none", 'stroke="#fff" stroke-width="2" opacity=".6"') for k in range(3))
    return b


def p20_persian_shop():
    b = rect(0, 0, W, H, "#6a2a3a") + vgrad(0, 0, W, 660, "#7a3a4a", "#4a2030") + rect(0, 660, W, 240, "#3a2a2a")
    for k in range(8):
        c = ["#c8a040", "#3a6a8a", "#a84a4a", "#6a8a4a", "#8a4a8a", "#d08a4a", "#4a8a8a", "#c85a6a"][k]
        b += path(f"M{40 + k * 190} 0 L{150 + k * 190} 0 C{170 + k * 190} 200 {10 + k * 190} 360 {70 + k * 190} {520 - (k % 3) * 40} L{40 + k * 190} {520 - (k % 3) * 40} Z", c) + path(f"M{60 + k * 190} 0 L{70 + k * 190} {400}", "none", "#ffffff40", 6)
    b += rect(780, 640, 760, 70, "#b05a3a", 8) + rect(780, 600, 760, 50, "#d09a50", 8) + "".join(rect(800 + k * 90, 610, 60, 30, ["#4a2a5a", "#2a5a6a", "#8a2a3a"][k % 3], 6) for k in range(8))
    b += persian(1180, 700, 1.7, -1, sit=True, arm=[(-30, 50), (-60, 60)]) + path("M1000 700 C1020 640 1100 640 1130 700", "none", "#c8a040", 6) + rect(940, 600, 26, 100, "#c8a040", 6) + circ(953, 590, 20, "#c8a040")
    b += pisk(380, 900, 1.8, 1, tilt=6, arm=[(30, 60), (60, 70)]) + g(rect(-18, -50, 36, 50, "#3a2a1a", 6) + rect(-12, -44, 24, 34, "#1a1008", 4) + rect(-8, -62, 16, 14, "#2a2018", 3), 760, 820, 1.2) + glow(760, 790, 140, "#ffc873", .3)
    return b


def p21_village_window():
    b = vgrad(0, 0, W, H, "#fbe6bc", "#f3c4a0", "#c8a8d0") + glow(800, 400, 900, "#fff2cc", .7)
    b += rect(260, 120, 1000, 620, "#f0dcb4") + rect(300, 160, 920, 540, "#fbf2d6") + rect(300, 160, 920, 540, "none", 0, 'stroke="#c8a870" stroke-width="22"') + line(760, 160, 760, 700, "#c8a870", 16) + line(300, 430, 1220, 430, "#c8a870", 14)
    b += vgrad(300, 160, 920, 540, "#bfe0f0", "#e8f0d0") + "".join(ell(380 + k * 180, 640, 80, 40, "#9ac07a") for k in range(6)) + "".join(circ(360 + k * 92, 600 - (k * 37) % 50, 11, ["#f0a0b0", "#f8e070", "#fff"][k % 3]) for k in range(10))
    b += woman(560, 760, 1.55, 1, dress="#f6f0e0", hair="#3a2a20", style="bun", sit=True, seat="#d8c4a0", arm=[(20, 60), (50, 50)]) + glow(560, 440, 360, "#fff8e0", .6)
    b += glow(1230, 240, 320, "#fff", .5) + "".join(circ(100 + k * 120, 150 + (k * 53) % 260, 5, "#fff", op(.7)) for k in range(12))
    b += g(rect(-18, -50, 36, 50, "#3a2a1a", 6) + rect(-12, -44, 24, 34, "#1a1008", 4) + rect(-8, -62, 16, 14, "#2a2018", 3) + ell(60, 0, 36, 8, "#d8d0c0") + path("M42 0 L48 -56 L72 -56 L78 0 Z", "#e8eef6", None, 0, op(.8)), 1380, 880, 1.3) + glow(1400, 840, 180, "#ffe2a0", .3)
    return b


def p22_studio_dream():
    b = vgrad(0, 0, W, 660, "#f6ead0", "#e8d8b0") + vgrad(0, 660, W, 240, "#b08c58", "#8a6a3a") + window(1120, 80, 360, 420, ("#d0e4f0", "#f4f2e0"), rain=False, curtain="#c08a8a", garden=False) + glow(1300, 300, 560, "#fff2cc", .55)
    b += easel(480, 880, 2.0, "#f6f0e0") + "".join(frame(60 + k * 260, 100, 190, 140, ["#8a9a80", "#9a8a70", "#8a8aa0"][k % 3]) for k in range(1))
    b += pisk(760, 900, 1.8, -1, coat="#5a4a70", tilt=0, arm=[(-30, 60), (-70, 30)]) + rect(660, 680, 70, 40, "#efe6d2", 4, 'transform="rotate(-20 690 700)"')
    b += chair(1000, 900, 1.5, "#8a5a3a") + beauty(1010, 890, 1.65, 1, dress="#f0d0d8", hair="#3a2418", style="bun", sit=True, arm=[(-20, 60), (-50, 30)]) if False else chair(1000, 900, 1.5, "#8a5a3a") + woman(1030, 900, 1.65, -1, dress="#f0d0d8", hair="#3a2418", style="bun", sit=False, arm=[(-20, 50), (-50, 20)])
    b += "".join(circ(100 + k * 130, 160 + (k * 71) % 300, 4, "#fff", op(.8)) for k in range(12))
    return b


def p23_the_door():
    b = rect(0, 0, W, H, "#7a6c5a") + vgrad(0, 0, W, 700, "#8a7c68", "#5a4e40") + rect(0, 700, W, 200, "#3a2c24")
    b += rect(900, 120, 520, 640, "#3a2a24") + rect(930, 150, 460, 610, "#c8a878") + rect(960, 180, 400, 580, "#2a2030") + glow(1160, 460, 420, "#ffc873", .45)
    b += "".join(rect(0 + k * 60, 700 + k * 6, 1600 - k * 120, 8, "#00000040") for k in range(0)) + path("M0 760 L880 700 L880 900 L0 900 Z", "#4a3a2e") + "".join(line(0, 780 + k * 18, 880, 720 + k * 28, "#2a1a14", 3, op(.4)) for k in range(5))
    b += beauty(1170, 880, 2.1, 1, dress="#c8b8c8", tilt=4, arm=[(-10, 50), (10, 50)]) + glow(1170, 420, 200, "#ffd890", .25)
    b += pisk(560, 890, 1.9, 1, coat="#2c2832", tilt=-6, arm=[(20, 60), (50, 30)]) + ell(640, 360, 6, 6, "#f6f2e6", op(0))
    return b


def p24_exhortation():
    b = wall("#8a7e6a", "#7e7260", "#3a2c24", 650) + glow(300, 300, 420, "#c8d0e0", .25)
    b += rect(150, 140, 260, 330, "#2a2030") + rect(166, 156, 228, 298, "#b0b8c4") + line(280, 156, 280, 454, "#2a2030", 8)
    b += g(table(0, 0, 300, 120, "#7a5a3a"), 760, 700) + cup(720, 700) + rug(780, 880, 640, "#6a3a3a")
    b += pisk(600, 900, 1.85, 1, tilt=-4, arm=[(30, 20), (70, -20)]) + chair(1030, 900, 1.5) + beauty(1040, 900, 1.8, -1, dress="#d0b8c0", sit=True, wide=1.1, arm2=[(-20, 60), (-40, 80)]) if False else pisk(600, 900, 1.85, 1, tilt=-4, arm=[(30, 20), (70, -20)]) + beauty(1020, 900, 1.9, -1, dress="#d0b8c0", tilt=6, arm=[(-14, 60), (-24, 90)])
    b += friend(1380, 900, 1.6, -1, sit=True, seat="#4a2e1c", dress="#7a5a6a", arm=[(-20, 50), (-40, 60)]) + line(1260, 720, 1310, 700, "#c8a040", 5)
    return b


def p25_locked_door():
    b = rect(0, 0, W, H, "#1a1420") + vgrad(0, 0, W, 700, "#241c30", "#17121e") + rect(0, 700, W, 200, "#0e0a12")
    b += rect(560, 120, 480, 620, "#3a2a24") + rect(590, 150, 420, 590, "#4a3428") + rect(620, 180, 160, 230, "#3a281e") + rect(820, 180, 160, 230, "#3a281e") + rect(620, 440, 160, 250, "#3a281e") + rect(820, 440, 160, 250, "#3a281e") + circ(940, 450, 14, "#a88a3a")
    b += rect(590, 722, 420, 10, "#ffc873") + glow(800, 740, 340, "#ffc873", .5)
    b += path("M600 740 L1000 740 L1240 900 L360 900 Z", "#ffc873", None, 0, op(.12))
    b += rect(60, 80, 240, 340, "#0e0a16") + rect(76, 96, 208, 308, "#2a3050") + circ(220, 190, 40, "#f0e4c8") + glow(220, 190, 160, "#f0e4c8", .35) + line(180, 96, 180, 404, "#0e0a16", 8)
    b += chair(1280, 880, 1.6, "#2a1e18") + candle(1280, 640, 0) if False else chair(1280, 880, 1.6, "#2a1e18")
    b += lamp(360, 740, .9) if False else ""
    b += rect(1180, 720, 200, 8, "#00000060")
    return b


def p26_poor_coffin():
    b = vgrad(0, 0, W, 520, "#9aa0aa", "#cfd0cc") + hill(480, "#8d94a0", 41, 14) + facades(520, 42, ["#b0a898", "#a09c94", "#98948c"], (2, 3), k=.9)
    b += vgrad(0, 500, W, 400, "#8a8780", "#4a4842") + rect(0, 500, W, 8, "#00000040")
    b += g(rect(-210, -70, 420, 24, "#5a4a3a", 4) + circ(-120, -20, 42, "#2a2018") + circ(120, -20, 42, "#2a2018") + circ(-120, -20, 20, "#7a6a4a") + circ(120, -20, 20, "#7a6a4a")
           + path("M-190 -70 L190 -70 L170 -150 L-170 -150 Z", "#a02a2a") + path("M-190 -70 L-170 -150", "none", "#701a1a", 6), 680, 760, 1.5) + horse(1180, 800, .75, -1, "#4a3a30")
    b += man(1010, 790, 1.2, -1, coat="#5a4a40", hair=GREY, style="short", beard=(GREY, 24), arm=[(-14, 70), (-24, 80)]) + woman(240, 880, 1.5, 1, dress="#3a3a42", hair="#8a8a90", style="scarf", wide=1.15, arm=[(26, 56), (48, 70)])
    b += "".join(circ(100 + k * 130, 140 + (k * 77) % 260, 3, "#fff", op(.6)) for k in range(0))
    return b


def p27_pirogov_follows():
    b = street(("#40385a", "#d89870"), "dusk", 51, ("#6a6458", "#2a2822"), .3) + lamppost(1000, 700, 1.1, True)
    b += rect(260, 380, 640, 330, "#a8784a") + rect(280, 400, 600, 280, "#2a2030") + glow(580, 540, 340, "#ffc873", .45)
    b += "".join(path(f"M{320 + k * 80} 410 q{(k % 2) * 16 - 8} 60 0 110", "none", ["#c0506a", "#e0b040", "#5a8ac0", "#6a9a5a"][k % 4], 10) for k in range(7)) + "".join(circ(330 + k * 100, 600, 8, GOLD) for k in range(5))
    b += blonde(1180, 900, 1.5, -1, arm=[(-20, 50), (-40, 30)]) if False else blonde(520, 900, 1.5, -1, arm=[(-20, 50), (-40, 30)])
    b += piro(1160, 890, 1.6, -1, coat="#2c5040", arm=[(-30, 60), (-20, 80)]) + path("M1100 640 C1110 600 1190 600 1196 640 L1196 700 L1100 700 Z", "#2c5040", None, 0, op(.0))
    return b


def p28_officers_evening():
    b = wall("#8a8460", "#7c7656", "#3a251c", 640) + window(1140, 110, 300, 360, ("#2a3050", "#3a4468"), rain=False, curtain="#6a3040", garden=False) + frame(160, 150, 210, 160, "#5a4a60") + glow(700, 330, 640, "#ffc873", .35)
    b += rug(760, 840, 700, "#5a2a3c") + g(table(0, 0, 420, 150, "#e9e2d0"), 700, 690) + samovar(560, 686, .7) + cup(720, 688) + cup(840, 688) + lamp(700, 520, 1.0)
    b += piano(1120, 880, .9) + friend(1020, 900, 1.45, -1, dress="#d8d0c8", sit=True, seat="#4a2e1c", arm=[(-30, 40), (-50, 50)])
    b += woman(380, 900, 1.65, 1, dress="#dcd2d0", hair="#d8c8a0", style="bun", arm=[(30, 40), (50, 50)]) + woman(160, 900, 1.5, 1, dress="#d0d8e0", hair="#b8a888", style="bun")
    b += piro(560, 900, 1.7, 1, arm=[(20, 60), (50, 60)]) + man(1400, 890, 1.55, -1, coat="#1c1c26", hair=DARK, style="short", moust=DARK) + man(1260, 900, 1.5, -1, coat="#2a2a3a", hair=GREY, style="bald", wide=1.3)
    return b


def p29_pirogov_talents():
    b = wall("#7e6a5a", "#6e5a4a", "#3a251c", 640) + window(1120, 110, 320, 380, ("#2a3050", "#3a4468"), rain=False, curtain="#6a3040", garden=False) + rug(800, 850, 760, "#4a2a3c")
    b += sofa(620, 880, 560, "#5a2e34") + piro(660, 800, 1.65, -1, sit=True, arm=[(-40, 30), (-70, 0)]) if False else sofa(620, 880, 560, "#5a2e34") + piro(640, 830, 1.65, 1, sit=True, arm=[(30, 60), (70, 30)])
    b += pipe_smoke(840, 560, 7, 1.0) + lamp(260, 700, .9) + glow(700, 500, 600, "#ffc873", .25)
    b += man(1180, 890, 1.65, -1, coat="#2c5040", hair="#6a4a2a", style="short", moust="#4a3018", arm=[(-30, 60), (-50, 50)]) + epaul(1180, 890, 1.65, -1) + man(1380, 890, 1.55, -1, coat="#2c4a5a", hair=DARK, style="short", moust=DARK) + epaul(1380, 890, 1.55, -1)
    b += woman(150, 900, 1.5, 1, dress="#c0a0b8", hair="#6a4a30", style="bun", arm=[(30, 40), (60, 20)])
    return b


def p30_meshchanskaya():
    b = street(("#7a88a0", "#d0c8b0"), "dusk", 61, ("#7a7870", "#3a3a34"), .15, 1.0)
    b += rect(560, 260, 540, 460, "#b0a082") + rect(560, 240, 540, 26, "#6a4a34") + rect(660, 460, 340, 260, "#1c1822") + path("M640 470 Q830 360 1020 470", "none", "#8a7a5a", 18) + signboard(1200, 460, "pots", 1.1) + signboard(420, 520, "boot", .95)
    b += "".join(rect(600 + k * 100, 300 + (k % 2) * 6, 56, 80, "#4a4858", 3) for k in range(5))
    b += blonde(790, 760, 1.3, 1, arm=[(30, 40), (50, 20)], tilt=6) + piro(420, 890, 1.65, 1, coat="#2c5040", arm=[(20, 60), (60, 40)]) + "".join(walker(1300 + k * 120, 780, 1.0, -1, k + 3) for k in range(2))
    return b


def workshop_room(front=True):
    b = rect(0, 0, W, 640, "#2a2420") + vgrad(0, 0, W, 640, "#38302a", "#201a18") + vgrad(0, 640, W, 260, "#4a3c30", "#201814")
    b += "".join(circ(40 + k * 53 % 1500, 700 + (k * 31) % 190, 3, "#c08a3a", op(.8)) for k in range(30)) + "".join(circ(60 + k * 71 % 1500, 700 + (k * 17) % 190, 3, "#b0b4c0", op(.8)) for k in range(20))
    b += rect(1180, 120, 330, 330, "#201a18") + "".join(rect(1210 + (k % 3) * 100, 150 + (k // 3) * 100, 70, 70, "#4a4248", 4) for k in range(9))
    return b


def p31_the_nose():
    b = rect(0, 0, W, H, "#d8d0b4") + rect(0, 0, W, 640, "#d4cba8") + "".join(rect(40 + k * 100, 0, 8, 640, "#c8bd96") for k in range(16)) + vgrad(0, 640, W, 260, "#b09468", "#6a5030")
    b += rect(1040, 60, 120, 120, "#efe6d2", 60) + circ(1100, 120, 52, "#fff") + line(1100, 120, 1100, 80, "#1c1820", 5) + line(1100, 120, 1130, 140, "#1c1820", 5) + rect(1090, 180, 20, 140, "#7a5a30")
    b += g(table(0, 0, 300, 120, "#a07a4a"), 1380, 760) + "".join(rect(1300 + k * 40, 700, 26, 54, ["#3a6a3a", "#c0a040", "#3a6a3a"][k], 4) for k in range(3))
    b += chair(560, 900, 1.8) + schiller(560, 900, 1.8, 1, sit=True, tilt=-30, arm=[(30, 40), (50, 40)], arm2=[(30, 40), (60, 40)]) if False else chair(560, 900, 1.8) + schiller(560, 900, 1.8, 1, sit=True, tilt=-26, arm=[(-30, 40), (-60, 30)], arm2=[(-30, 40), (-60, 30)])
    b += hoffmann(830, 900, 1.8, -1, tilt=-6, arm=[(-30, 20), (-60, -40)], arm2=[(-20, 60), (-40, 80)]) + dagger(700, 470, .6, 0) if False else hoffmann(840, 900, 1.8, -1, arm=[(-40, 10), (-90, -50)], arm2=[(-14, 70), (-24, 100)]) + path("M690 520 L760 506 L766 516 L698 532 Z", "#c8ccd8")
    b += piro(1200, 900, 1.7, -1, arm=[(-14, 70), (-24, 90)])
    return b


def p32_get_out():
    b = rect(0, 0, W, H, "#d8d0b4") + rect(0, 0, W, 640, "#d4cba8") + "".join(rect(40 + k * 100, 0, 8, 640, "#c8bd96") for k in range(16)) + vgrad(0, 640, W, 260, "#b09468", "#6a5030")
    b += rect(1180, 150, 230, 520, "#3a2a24") + rect(1196, 166, 198, 504, "#201a18")
    b += chair(520, 900, 1.8) + schiller(520, 900, 1.85, 1, sit=True, arm=[(60, 30), (110, 0)], arm2=[(30, 50), (80, 50)]) + circ(700, 560, 5, "#fff", op(.0)) + "".join(ell(720 + k * 24, 520 - k * 6, 14, 8, "#fff", op(.6 - k * .15)) for k in range(3))
    b += hoffmann(330, 900, 1.65, 1, arm=[(20, 70), (30, 100)], tilt=4)
    b += piro(1050, 900, 1.8, -1, tilt=-6, arm=[(-30, 50), (-50, 20)]) + path("M1090 600 l60 -20", "none", "none")
    return b


def p33_blonde_at_door():
    b = workshop_room() + glow(800, 520, 600, "#ffc873", .1)
    b += table(1300, 700, 360, 150, "#5a4a3a") if False else g(table(0, 0, 360, 150, "#5a4a3a"), 1300, 720) + coffeepots(1230, 716, .9) + coffeepots(1380, 712, .7)
    b += blonde(780, 900, 1.9, 1, tilt=-6, arm=[(30, 40), (50, 10)]) + piro(430, 900, 1.9, 1, arm=[(30, 20), (80, -20)], tilt=6)
    b += path("M180 520 q-30 -40 10 -70", "none", "none")
    return b


def p34_spurs_bargain():
    b = workshop_room() + g(table(0, 0, 520, 160, "#5a4a3a"), 760, 700) + coffeepots(620, 696, 1.0) + coffeepots(800, 692, .85) + coffeepots(930, 696, .7)
    b += schiller(330, 900, 1.85, 1, tilt=-4, arm=[(30, 20), (60, -40)]) + piro(1120, 900, 1.7, -1, arm=[(-30, 50), (-80, 30)]) + blonde(1360, 900, 1.6, -1, tilt=8, arm=[(-20, 60), (-60, 50)]) + line(1180, 640, 1280, 620, "#e4b89a", 14)
    return b


def p35_spurs_ready():
    b = workshop_room() + g(table(0, 0, 420, 150, "#5a4a3a"), 1250, 720) + dagger(1280, 680, .55, 0) + "" if False else workshop_room() + g(table(0, 0, 420, 150, "#5a4a3a"), 1250, 730)
    b += spur(1210, 720, 1.1) + spur(1330, 722, .9)
    b += piro(520, 900, 1.9, 1, arm=[(30, 20), (70, -60)]) + spur(660, 400, 1.4) + schiller(880, 900, 1.85, -1, tilt=4, arm=[(-30, 60), (-50, 30)])
    return b


def p36_orderly_german():
    b = rect(0, 0, W, H, "#d8d0b4") + rect(0, 0, W, 640, "#d4cba8") + "".join(rect(40 + k * 100, 0, 8, 640, "#c8bd96") for k in range(16)) + vgrad(0, 640, W, 260, "#b09468", "#6a5030")
    b += rect(640, 60, 300, 400, "#efe6d2", 6) + "".join(line(670, 110 + k * 36, 910, 110 + k * 36, "#6a5a48", 3) for k in range(9)) + rect(640, 60, 300, 30, "#a03c36")
    b += rect(1100, 90, 160, 160, "#efe6d2", 80) + circ(1180, 170, 70, "#fff") + line(1180, 170, 1180, 120, "#1c1820", 6) + line(1180, 170, 1210, 190, "#1c1820", 6)
    b += g(table(0, 0, 560, 160, "#a07a4a"), 1200, 760) + "".join(rect(1020 + k * 50, 640 - (k % 3) * 0, 40, 100 - (k % 3) * 0, "#d4aa44", 4) if False else ell(1030 + (k // 4) * 70, 716 - (k % 4) * 14, 30, 8, "#d4aa44") for k in range(12))
    b += "".join(rect(1290 + k * 38, 676, 24, 70, ["#3a6a3a", "#3a6a3a", "#c0b8a0"][k], 4) for k in range(3)) + rect(1420, 730, 70, 12, "#c0a050", 6)
    b += schiller(420, 900, 1.9, 1, arm=[(30, 40), (50, 60)]) + blonde(760, 900, 1.6, 1, arm=[(30, 40), (50, 60)])
    return b


def p37_window_blonde():
    b = street(("#a8d0ec", "#f4ecd8"), "day", 71, ("#a8a69a", "#6a6a60"), 0.0)
    b += rect(700, 100, 600, 640, "#c8b896") + "".join(rect(740 + c * 130, 150 + f * 150, 80, 100, "#3a4452", 4) for c in range(4) for f in range(4) if not (c == 1 and f == 1)) + rect(870, 300, 100, 150, "#c8d4e4", 4) + signboard(1000, 760, "pots", 1.4)
    b += blonde(920, 470, .62, 1, dress="#f0e8e0", arm=[(14, 30), (30, 10)]) if False else blonde(920, 440, .62, -1, dress="#f0e8e0", arm=[(-14, 40), (-30, 50)])
    b += piro(360, 900, 1.9, 1, arm=[(30, 20), (80, -100)], tilt=0) + "".join(walker(1300 + k * 110, 800, .85, -1, k + 1) for k in range(2))
    return b


def p38_the_seizure():
    b = rect(0, 0, W, H, "#d8d0b4") + rect(0, 0, W, 640, "#d4cba8") + "".join(rect(40 + k * 100, 0, 8, 640, "#c8bd96") for k in range(16)) + vgrad(0, 640, W, 260, "#b09468", "#6a5030")
    b += rect(80, 130, 220, 500, "#3a2a24") + rect(96, 146, 188, 484, "#201a18") + schiller(160, 900, 1.8, 1, tilt=-6, arm=[(30, 20), (70, -60)]) if False else rect(80, 130, 220, 500, "#3a2a24") + rect(96, 146, 188, 484, "#201a18")
    b += schiller(330, 900, 1.8, 1, tilt=-4, arm=[(30, 20), (70, -60)]) + hoffmann(560, 900, 1.7, 1, tilt=-10, arm=[(30, 40), (70, 60)]) + kunz(1380, 900, 1.8, -1, tilt=8, arm=[(-30, 40), (-70, 60)])
    b += g(piro(0, 0, 1.0, 1, arm=[(-30, 50), (-50, 30)]), 960, 640, 1.6, 1, 'transform="rotate(-80)"') if False else f'<g transform="translate(1010 660) rotate(-82) scale(1.55)">' + piro(0, 0, 1.0, 1, arm=[(30, -20), (60, -40)]) + "</g>"
    b += blonde(1140, 900, 1.55, -1, tilt=6, arm=[(-14, 40), (-20, 10)]) if False else blonde(1170, 900, 1.5, -1, tilt=6, arm=[(-30, 40), (-40, 10)])
    return b


def p39_pastry_shop():
    b = rect(0, 0, W, H, "#5a3a2e") + vgrad(0, 0, W, 640, "#7a5646", "#4a2e24") + vgrad(0, 640, W, 260, "#6a4a30", "#2a1a14")
    b += rect(150, 100, 360, 440, "#1c1830") + rect(166, 116, 328, 408, "#2a2a50") + "".join(rect(180 + c * 100, 330 + (c % 2) * 6, 70, 150, "#c8b896") + rect(200 + c * 100, 360, 30, 40, "#ffcd6a") for c in range(3)) + circ(330, 200, 40, "#f0e4c8") + glow(330, 200, 160, "#f0e4c8", .3) + line(330, 116, 330, 524, "#4a2a20", 8)
    b += rect(700, 100, 700, 200, "#3a2418", 6) + "".join(ell(760 + k * 110, 290, 40, 12, "#d8a85a") + ell(760 + k * 110, 270, 34, 14, "#e8c070") for k in range(6)) + glow(1050, 160, 500, "#ffc873", .45)
    b += g(table(0, 0, 420, 150, "#e9e2d0"), 800, 760) + plate(740, 730, "#c89048", 1.1) + g(rect(-60, -10, 120, 40, "#efe6d2", 3) + "".join(line(-50, -2 + k * 8, 50, -2 + k * 8, "#7a6a58", 2) for k in range(4)), 900, 728, 1) + cup(820, 738)
    b += piro(780, 900, 1.8, 1, sit=True, arm=[(30, 50), (60, 60)], arm2=[(20, 60), (50, 80)]) if False else chair(560, 900, 1.5) + piro(560, 900, 1.75, 1, sit=True, arm=[(30, 50), (60, 60)])
    b += man(1380, 890, 1.55, -1, coat="#efe6d2", trousers="#2a2028", hair=BROWN, style="short", moust=BROWN, apron=True, arm=[(-30, 50), (-50, 50)]) + plate(1280, 700, "#c0804a", .9)
    return b


def p40_narrator_musing():
    b = nevsky_night(81, (300, 800, 1300), 1.0, .5)
    b += narrator(760, 900, 1.75, 1, coat="#2a2a38", arm=[(20, 60), (40, 80)])
    bub = lambda cx, cy, rx, ry: ell(cx, cy, rx, ry, "#efe6d2", op(.12)) + ell(cx, cy, rx, ry, "none", f'stroke="#efe6d2" stroke-width="3" opacity=".5"')
    b += bub(320, 300, 280, 220) + circ(560, 480, 12, "#efe6d2", op(.4)) + circ(620, 540, 8, "#efe6d2", op(.4))
    b += horse(290, 420, .55, 1, "#6a3c24") + man(210, 360, .6, 1, coat="#2a2a3a", hair=BROWN, style="short", sit=True, seat="#4a2e1c") if False else horse(300, 440, .5, 1, "#6a3c24") + man(100, 440, .5, 1, coat="#6a5a46", hair=BROWN, style="short", arm=[(20, 60), (34, 70)])
    b += bub(1240, 300, 280, 220) + circ(1000, 480, 12, "#efe6d2", op(.4)) + circ(940, 540, 8, "#efe6d2", op(.4))
    b += man(1130, 450, .55, 1, coat="#e8e2d2", hair=DARK, style="short", apron=True, arm=[(20, 50), (40, 40)]) + ell(1280, 400, 90, 36, "#e4b89a") + ell(1280, 420, 28, 12, "#7a2a2a") + "".join(rect(1190 + k * 24, 396, 10, 12, "#f6f2e6", 2) for k in range(0))
    b += man(1420, 450, .55, -1, coat="#6a5a46", hair=DARK, style="short")
    return b


def p41_demon_lamps():
    b = vgrad(0, 0, W, H, "#0a0614", "#2a1838", "#4a2840")
    r = R(91)
    for k in range(6):
        x = r.uniform(80, 1500)
        b += rect(x, r.uniform(200, 460), 150, 360, r.choice(["#3a3050", "#463a5a", "#352c48"])) + "".join(rect(x + 20 + c * 44, 240 + f * 70, 24, 40, "#ffcd6a" if r.random() < .5 else "#2a2438") for c in range(3) for f in range(4))
    b += path("M0 640 C300 560 800 700 1600 600 L1600 900 L0 900 Z", "#20182c")
    b += lamppost(260, 760, 1.2, True) + lamppost(1320, 760, 1.2, True) + lamppost(780, 740, .9, True)
    for k, (x, y, fl, rot) in enumerate(((420, 660, 1, -24), (1040, 700, -1, 14), (1500, 560, -1, -10))):
        b += f'<g transform="translate({x} {y}) rotate({rot})">' + carriage(0, 0, .6, fl, ["#5a2a3a", "#2a3a5a", "#3a2a4a"][k]) + horse(160 * fl, 10, .35, fl, "#3a2a2a") + "</g>"
    b += glow(780, 270, 400, "#ff8a3a", .5)
    b += path("M740 640 C740 520 780 470 780 400 C770 360 790 330 820 330 C860 330 880 360 870 410 C860 470 880 530 880 640 Z", "#0a0610") + path("M790 340 L770 270 L806 320 Z M850 340 L880 270 L836 320 Z", "#0a0610") + circ(808, 380, 6, "#ffcd3a") + circ(846, 380, 6, "#ffcd3a")
    b += path("M880 460 C960 420 1000 380 1010 320", "none", "#0a0610", 22) + line(1010, 320, 1030, 250, "#d8a050", 6) + path("M1030 250 C1018 220 1040 214 1030 190 C1050 210 1058 228 1030 250 Z", "#ffb040") + glow(1032, 230, 100, "#ff9a3a", .8)
    b += narrator(300, 900, 1.35, -1, tilt=8, arm=[(-20, 60), (-30, 40)])
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#17121a"/>' + vgrad(0, 0, S, 2200, "#1a1530", "#3a2c4a", "#8a5a5a")
    b += g(spire(0, 0, 1, "#d9b858"), 2560, 2185, 2.6) + circ(560, 1150, 170, "#f0e4c8") + glow(560, 1150, 700, "#f0d8a0", .3)
    b += g(facades(0, 99, ["#4a4058", "#3a344a", "#52465a", "#443c52"], (3, 5), 0, 1000, 1.9, .5, False, "#00000040"), 0, 2180, 1)
    b += vgrad(0, 2180, S, 820, "#35303c", "#14111a") + rect(0, 2180, S, 10, "#00000060")
    for x in (420, 1500, 2600):
        b += lamppost(x, 2560, 3.0, True)
    b += g(beauty(0, 0, 1, 1, tilt=-4, arm=[(14, 60), (30, 90)]), 2000, 2900, 3.0)
    b += g(pisk(0, 0, 1, 1, tilt=6, arm=[(30, 70), (60, 60)]), 1000, 2900, 3.2)
    if lang == "ru":
        a, t, sub = "НИКОЛАЙ ГОГОЛЬ", [("Невский", 320), ("проспект", 320)], ["ПОВЕСТЬ · 1835"]
    else:
        a, t, sub = "NIKOLAI GOGOL", [("Nevsky", 330), ("Prospect", 330)], ["A STORY · 1835"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_nevsky_panorama": p01_nevsky_panorama, "02_morning_street": p02_morning_street, "03_tutors_noon": p03_tutors_noon, "04_promenade": p04_promenade,
         "04b_boot_watchers": p04b_boot_watchers, "05_green_uniforms": p05_green_uniforms, "06_lamplighter": p06_lamplighter, "07_the_parting": p07_the_parting,
         "08_petersburg_artist": p08_petersburg_artist, "09_her_glance": p09_her_glance, "10_whirling_street": p10_whirling_street, "11_the_room": p11_the_room,
         "12_the_smile": p12_the_smile, "13_the_garret": p13_the_garret, "14_the_footman": p14_the_footman, "15_great_hall": p15_great_hall, "16_the_dancers": p16_the_dancers,
         "17_lilac_dress": p17_lilac_dress, "18_card_rooms": p18_card_rooms, "19_grey_morning": p19_grey_morning, "20_persian_shop": p20_persian_shop,
         "21_village_window": p21_village_window, "22_studio_dream": p22_studio_dream, "23_the_door": p23_the_door, "24_exhortation": p24_exhortation,
         "25_locked_door": p25_locked_door, "26_poor_coffin": p26_poor_coffin, "27_pirogov_follows": p27_pirogov_follows, "28_officers_evening": p28_officers_evening,
         "29_pirogov_talents": p29_pirogov_talents, "30_meshchanskaya": p30_meshchanskaya, "31_the_nose": p31_the_nose, "32_get_out": p32_get_out,
         "33_blonde_at_door": p33_blonde_at_door, "34_spurs_bargain": p34_spurs_bargain, "35_spurs_ready": p35_spurs_ready, "36_orderly_german": p36_orderly_german,
         "37_window_blonde": p37_window_blonde, "38_the_seizure": p38_the_seizure, "39_pastry_shop": p39_pastry_shop, "40_narrator_musing": p40_narrator_musing,
         "41_demon_lamps": p41_demon_lamps}

if __name__ == "__main__":
    import artlib
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    artlib._ids[0] = 0
    open("art/cover.svg", "w").write(cover("en"))
    artlib._ids[0] = 0
    open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + cover")
