#!/usr/bin/env python3
"""Sevastopol Sketches: backgrounds, people and props for the illustrations (1600x900, flat colour, calm; war is only smoke, flashes, silhouettes, bandages)."""
import math
from artlib import *

# ---------------------------------------------------------------- sea (from the Garnet Bracelet)
def sea(y, h=H, cols=("#2f78a8", "#1a4a78"), seed=3, foam=.5, calm=True):
    r = R(seed)
    b = vgrad(0, y, W, h - y, *cols)
    for i in range(26):
        yy = r.uniform(y + 8, h - 6)
        x = r.uniform(-40, W)
        L = r.uniform(40, 140) * (1 + (yy - y) / 200)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} {-6 if calm else -16} {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#e8f2f8", 3, op(f"{foam * r.uniform(.4, 1):.2f}"))
    return b


def sail(x, y, s=1.0, col="#f2eee0"):
    return g(path("M0 0 L0 -150 L70 -10 Z", col) + path("M-6 0 L-6 -120 L-56 -6 Z", "#e2dccb") + path("M-50 0 L74 0 L56 16 L-34 16 Z", "#3a2a24") + line(0, 0, 0, -170, "#3a2a24", 4), x, y, s)


def boat(x, y, s=1.0, flip=1):
    return g(path("M-60 0 L60 0 L44 20 L-44 20 Z", "#6a3a2a") + line(0, 0, 0, -70, "#3a2a24", 4) + path("M0 -66 L34 -8 L0 -8 Z", "#e9e2d0"), x, y, s, flip)



# ---------------------------------------------------------------- skies and light
SK = {"dawn": ("#33406a", "#eaa77a"), "day": ("#6fa3d0", "#d4e6ee"), "overcast": ("#848c96", "#c4c6c4"), "dusk": ("#2c2c56", "#c4805e"), "sunset": ("#4c3c5c", "#f2a252"),
      "night": ("#070a1e", "#1e2850"), "evening": ("#3c5a86", "#f0c08a"), "noon": ("#5d97cc", "#d8ecf2"), "smoky": ("#6a6c78", "#c9b49c")}
GROUND = {"dawn": "#4a4a46", "day": "#7a6a4c", "overcast": "#5e5a50", "dusk": "#3a3434", "sunset": "#5a4a3c", "night": "#16161c", "evening": "#6a5a44", "noon": "#82704e", "smoky": "#6a5a48"}


def sky(t, hz=520, seed=1, stars=True):
    top, bot = SK[t]
    b = vgrad(0, 0, W, hz, top, bot)
    if t == "night" and stars:
        r = R(seed)
        b += "".join(circ(r.uniform(0, W), r.uniform(0, hz - 80), r.uniform(1.1, 2.6), "#f4efe0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(60))
    if t in ("dawn", "sunset", "dusk", "evening"):
        b += glow(1150 if t != "dawn" else 400, hz - 30, 520, "#ffd9a0", .55)
    if t in ("day", "noon"):
        b += circ(1330, 150, 54, "#fff6d0", op(.9)) + glow(1330, 150, 260, "#fff6d0", .35)
    if t == "night":
        b += circ(280, 140, 40, "#efe6c8") + circ(298, 130, 36, "#0b0f28") + glow(280, 140, 200, "#efe6c8", .14)
    return b


def clouds(seed, n=6, y0=60, y1=300, col="#ffffff", o=.55):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        out += "".join(ell(x + r.uniform(-90, 90), y + r.uniform(-14, 14), r.uniform(70, 150), r.uniform(18, 36), col, op(f"{o:.2f}")) for _ in range(4))
    return out


def smoke(seed, x, y, n=7, col="#8a8a90", o=.55, sc=1.0, rise=1.0):
    r = R(seed)
    out = ""
    for k in range(n):
        out += ell(x + r.uniform(-40, 60) * sc + k * 14 * sc, y - k * 50 * rise * sc, (40 + k * 12) * sc, (30 + k * 8) * sc, col, op(f"{o * (1 - k / (n + 2)):.2f}"))
    return out


def flashes(seed, n, y0, y1, col="#ffb050", x0=0, x1=W, sc=1.0):
    r = R(seed)
    return "".join(glow(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(40, 90) * sc, col, .8) for _ in range(n))


def shells(seed, n, y0=60, y1=420, x0=100, x1=W - 100):
    """Glowing shell trails across the night sky (thin curved streaks)."""
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0 + 80, y1)
        dx, dy = r.uniform(-300, 300), r.uniform(-160, -40)
        out += path(f"M{x:.0f} {y:.0f} Q{x + dx / 2:.0f} {y + dy * 1.8:.0f} {x + dx:.0f} {y + dy + 150:.0f}", "none", "#ffc070", 3, op(.75))
        out += circ(x + dx, y + dy + 150, 5, "#ffe8b0") + glow(x + dx, y + dy + 150, 26, "#ffb050", .9)
    return out


# ---------------------------------------------------------------- places
def hills_far(hz, cols=("#566a74", "#44585a"), seed=4, amp=30):
    return hill(hz - 20, cols[0], seed, amp) + hill(hz + 10, cols[1], seed + 3, amp * .7)


def town_far(y, x0, x1, col="#e6e2d6", seed=7, dome=True, dark=False):
    """White houses of Sevastopol along the far shore of the bay."""
    r = R(seed)
    b = ""
    x = x0
    while x < x1:
        w, h = r.uniform(34, 80), r.uniform(22, 60)
        b += rect(x, y - h, w, h, col if not dark else "#2a2c40") + rect(x - 2, y - h - 6, w + 4, 8, "#9a6050" if not dark else "#1c1e30")
        if r.random() < .5:
            b += "".join(rect(x + 8 + k * 16, y - h + 10, 7, 11, "#4a5468" if not dark else "#e8c070") for k in range(int(w // 16)))
        x += w + r.uniform(-6, 10)
    if dome:
        b += rect(x0 + (x1 - x0) * .55, y - 98, 46, 98, "#efe8d8") + path(f"M{x0 + (x1 - x0) * .55 - 4:.0f} {y - 98} Q{x0 + (x1 - x0) * .55 + 23:.0f} {y - 160} {x0 + (x1 - x0) * .55 + 50:.0f} {y - 98} Z", "#3f7a62") + \
             rect(x0 + (x1 - x0) * .55 + 21, y - 186, 4, 30, "#c8a040") if not dark else ""
    return b


def ship(x, y, s=1.0, flip=1, col="#2a2a30", sails=True):
    b = path("M-150 0 L150 0 L120 34 L-120 34 Z", col) + rect(-110, -18, 220, 18, "#c0b080") + "".join(line(dx, -18, dx, -230, "#2a2018", 5) for dx in (-80, 0, 80))
    if sails:
        b += "".join(path(f"M{dx - 34} -60 L{dx + 34} -60 L{dx + 28} -190 L{dx - 28} -190 Z", "#e9e2d0", e=op(.93)) for dx in (-80, 0, 80))
    return g(b, x, y, s, flip)


def bay(t="day", hz=470, ships=True, seed=2, town=True):
    cal = t not in ("night",)
    sea_cols = {"day": ("#3f86b4", "#1d507c"), "noon": ("#3f86b4", "#1d507c"), "dawn": ("#6c7aa0", "#2a3558"), "dusk": ("#40507a", "#1c2442"), "sunset": ("#a0705a", "#3a3050"),
                "overcast": ("#6a7e8c", "#3e5262"), "evening": ("#6c88a8", "#34507a"), "night": ("#0e1430", "#080a1c"), "smoky": ("#6a7e8c", "#3e5262")}[t]
    b = sky(t, hz, seed) + hills_far(hz, ("#5a6a70", "#4a5a5c") if t not in ("night", "dusk") else ("#1a2038", "#141a2e"), seed)
    b += sea(hz + 14, H, sea_cols, seed, .4 if cal else .12)
    if town:
        b += town_far(hz + 24, 80, 1180, "#e6e2d6" if t not in ("night", "dusk") else "#4a4a64", seed + 5, True, t == "night")
    if ships:
        b += ship(1280, hz + 70, .5, 1, "#2a2a30", t not in ("night",)) + ship(760, hz + 110, .66, -1, "#383840", t not in ("night",)) + ship(1450, hz + 140, .4, 1)
    return b


def shore(y, col="#7a6a4c", rock="#5a4c38"):
    return path(f"M0 {y} C300 {y - 30} 700 {y + 10} 1100 {y - 10} L1600 {y - 20} L1600 900 L0 900 Z", col) + ell(200, y + 40, 130, 20, rock) + ell(1250, y + 60, 160, 24, rock)


def ground_plane(hz, t="day", mud=False):
    c1 = GROUND[t]
    b = vgrad(0, hz, W, H - hz, c1, "#241c16" if t in ("night", "dusk") else "#4a3c2c")
    r = R(11)
    for _ in range(26):
        x, y = r.uniform(0, W), r.uniform(hz + 20, H)
        b += ell(x, y, r.uniform(30, 110), r.uniform(5, 14), "#2a2018" if mud else "#9a8660", op(.25))
    return b


def earthwork(x0, x1, y, h=70, col="#6a5a40", gab=True, seed=3):
    """Bank of earth with a row of gabions on top."""
    b = path(f"M{x0} {y + h} L{x0 + 40} {y + 10} L{x1 - 40} {y + 4} L{x1} {y + h} Z", col)
    if gab:
        n = int((x1 - x0 - 100) // 46)
        b += "".join(g(rect(-18, -44, 36, 44, "#8a7448", 6) + line(-18, -30, 18, -30, "#5a4a2c", 2) + line(-18, -14, 18, -14, "#5a4a2c", 2), x0 + 70 + k * 46, y + 14, 1.0) for k in range(n))
    return b


def cannon(x, y, s=1.0, flip=1, col="#2c2c30"):
    b = path("M-60 0 L70 0 L50 -34 L-30 -34 Z", "#5a4630") + ell(-40, -6, 22, 22, "#3a2c1c") + ell(40, -6, 22, 22, "#3a2c1c")
    b += path("M-70 -60 L90 -46 L130 -50 L132 -34 L90 -30 L-70 -32 Z", col) + circ(-70, -46, 16, col) + line(-20, -58, -20, -34, "#1a1a1e", 6)
    return g(b, x, y, s, flip)


def parapet_scene(t="night", hz=500, left=True, mud=True, guns=2, seed=5, sm=True, flash=True, shell=True):
    """Earth bastion wall, cannon on the firing step, gabions; sky behind."""
    b = sky(t, hz, seed) + hills_far(hz - 40, ("#2a3042", "#222838") if t in ("night", "dusk") else ("#6a746c", "#5a645a"), seed)
    if flash and t == "night":
        b += flashes(seed, 4, hz - 120, hz + 20, "#ffa040", sc=1.2)
    if shell and t == "night":
        b += shells(seed, 4, 40, 380)
    if sm:
        b += smoke(seed, 1180, hz - 10, 6, "#7a7a82" if t != "night" else "#3a3c4c", .5, 1.4)
    b += ground_plane(hz, t, mud) + earthwork(-40, W + 40, hz + 60, 120, "#5a4a34" if t == "night" else "#7a6848")
    for k in range(guns):
        b += cannon(300 + k * 520, hz + 190, 1.3, 1)
    return b


def trench(t="night", seed=2, flashy=True):
    b = sky(t, 360, seed) + (flashes(seed, 3, 260, 340, "#ffa040", sc=1.2) if flashy and t == "night" else "") + (shells(seed, 3, 40, 260) if t == "night" else "")
    b += path("M0 330 L0 900 L1600 900 L1600 330 L1400 400 L1000 380 L600 410 L200 390 Z", "#4a3c2c" if t != "night" else "#2a2018")
    b += path("M0 330 L200 390 L600 410 L1000 380 L1400 400 L1600 330 L1600 300 L1400 350 L1000 340 L600 370 L200 350 L0 300 Z", "#6a5840" if t != "night" else "#3a2c20")
    b += "".join(g(rect(-18, -44, 36, 44, "#8a7448", 6), 100 + k * 120, 380 + (k % 3) * 8, 1.1) for k in range(14))
    b += vgrad(0, 540, W, 360, "#3a2c1e" if t != "night" else "#1c1410", "#1e140e") + rect(0, 560, W, 14, "#00000030")
    return b


def street(t="day", ruined=False, seed=3, road="#6a5e4c"):
    cols = ("#d8cbb0", "#c8b898", "#e0d6c0", "#cfc2a4")
    r = R(seed)
    b = sky(t, 470, seed) + vgrad(0, 470, W, 430, road, "#3a3028")
    for side in (-1, 1):
        for k in range(4):
            w = (330, 200, 130, 90)[k]
            x0 = (0, 330, 530, 660)[k]
            if side > 0:
                x0 = W - x0 - w
            base = 820 - k * 115
            h = 540 - k * 110
            top = base - h
            b += rect(x0, top, w, h + 40, cols[(k + (side > 0)) % 4])
            if ruined and k < 3:
                b += path(f"M{x0} {top} l{w * .2:.0f} {-26} l{w * .15:.0f} {30} l{w * .25:.0f} {-22} l{w * .2:.0f} {24} l{w * .2:.0f} {-8} L{x0 + w} {top + 60} L{x0} {top + 60} Z", sky_col(t))
                b += rect(x0 + w * .15, top + h * .3, w * .2, h * .12, "#2a2228") + rect(x0 + w * .55, top + h * .55, w * .2, h * .12, "#2a2228") + ell(x0 + w / 2, base + 30, w * .5, 12, "#8a7a64")
            else:
                b += rect(x0 - 2, top - 4, w + 4, 10, "#8a5a4a") + "".join(rect(x0 + w * (.12 + .3 * j), top + 50 + i * h * .26, w * .18, h * .13, "#4a5468") for j in range(3) for i in range(3))
    return b


def sky_col(t):
    return SK[t][1]


def hut_interior(seed=3):
    """Hut of green branches with rugs hung on the sides."""
    b = vgrad(0, 0, W, 640, "#6a8a4a", "#4a6a34")
    r = R(seed)
    for _ in range(90):
        b += ell(r.uniform(0, W), r.uniform(0, 640), r.uniform(30, 70), r.uniform(10, 22), r.choice(["#5c7e3c", "#7a9a58", "#4a6a30"]), op(.8))
    b += vgrad(0, 640, W, 260, "#6a5a3c", "#2e2418") + rect(120, 120, 340, 330, "#6a2e2a") + rect(136, 136, 308, 298, "#8a3e34") + rect(1160, 130, 320, 300, "#2e4a6a") + rect(1176, 146, 288, 268, "#3e6088")
    return b


def log_shelter(seed=3, lit=True):
    """Inside a bomb-proof shelter of logs: low beamed ceiling, log walls."""
    b = rect(0, 0, W, H, "#4a3624") + "".join(rect(0, y, W, 44, "#5a4430" if (y // 44) % 2 else "#4e3a28") + line(0, y + 44, W, y + 44, "#2a1c10", 4) for y in range(0, 620, 44))
    b += vgrad(0, 620, W, 280, "#3a2a1c", "#150e08") + "".join(rect(x, 0, 36, 90, "#2e2014") for x in range(100, W, 330)) + rect(0, 80, W, 22, "#2a1c10")
    b += "".join(line(x, 100, x - 40, 620, "#00000030", 4) for x in range(120, W, 200))
    return b


def station_room(seed=3):
    b = wall("#b8a47c", "#a8946c", "#4a3626", 640) + window(1160, 180, 240, 260, ("#5d97cc", "#d8ecf2"), False, seed, None, False)
    b += rect(60, 120, 120, 170, "#d8cbb0", 3) + path("M70 130 L170 130 L120 250 Z", "#8a7a5c")      # a notice/picture
    return b


def hospital_hall(seed=3, rows=3):
    """Long hall seen from the door: pillars, rows of cots with bandaged figures (restrained, dim)."""
    b = vgrad(0, 0, W, 560, "#58503e", "#3a3428") + vgrad(0, 560, W, 340, "#3e3226", "#17110c")
    b += "".join(rect(x, 80, 44, 520, "#6e6450") + rect(x - 8, 560, 60, 20, "#4a4234") for x in (220, 560, 1000, 1340))
    b += "".join(rect(x, 120, 130, 190, "#d8d6c4", 3) + rect(x + 10, 130, 110, 170, "#6a7a8a") for x in (380, 1100)) + glow(800, 300, 600, "#ffcf80", .25)
    r = R(seed)
    for k in range(rows):
        y = 640 + k * 90
        sc = .7 + k * .22
        for j in range(5 - (0 if k else 1)):
            x = 160 + j * 330 * (1 + (0 if k else .08)) + (j % 2) * 20
            b += cot(x, y, sc, lying=(j + k) % 3 != 2, head_wrap=(j + k) % 2 == 0)
    return b


def cot(x, y, s=1.0, lying=True, head_wrap=True, flip=1):
    b = rect(-120, -26, 240, 12, "#3a2a1c", 4) + rect(-116, -14, 10, 40, "#2a1e14") + rect(104, -14, 10, 40, "#2a1e14") + rect(-124, -34, 248, 14, "#8a8a80", 5)
    if lying:
        b += path("M-90 -34 C-40 -70 40 -70 112 -36 Z", "#b8b6a8") + ell(-92, -52, 24, 19, "#e4b89a") + (ell(-92, -60, 25, 12, "#f4f2ea") if head_wrap else path("M-114 -58 C-100 -78 -76 -72 -72 -54 Z", "#5a3a24"))
    return g(b, x, y, s, flip)


def vault(seed=3):
    """Whitewashed barracks room with stone vault, lit by candles."""
    b = vgrad(0, 0, W, 900, "#4e463c", "#2a2420") + "".join(path(f"M{x} 620 L{x} 300 Q{x + 160} 120 {x + 320} 300 L{x + 320} 620 Z", "#5e564a") for x in (0, 320, 640, 960, 1280))
    b += vgrad(0, 620, W, 280, "#3a2e24", "#120c08") + "".join(rect(x - 14, 300, 28, 330, "#3e362c") for x in (0, 320, 640, 960, 1280, 1600))
    return b


def valley_road(t="day", seed=3, dust=True):
    hz = 420
    b = sky(t, hz, seed) + clouds(seed, 5, 40, 240, "#ffffff", .5) + hill(hz - 30, "#7a8a68", seed, 40) + hill(hz + 10, "#8a8a68", seed + 2, 30) + hill(hz + 50, "#a0946a", seed + 4, 24)
    b += vgrad(0, hz + 60, W, H - hz - 60, "#b6a276", "#7a6a48")
    b += path("M300 900 C500 780 760 700 860 620 C960 560 1100 520 1300 500 L1360 520 C1140 560 1020 640 960 700 C900 780 900 840 1000 900 Z", "#cdb98a")
    b += tufts(seed, hz + 80, 900, 40, "#6a7a44")
    if dust:
        b += ell(1000, 640, 200, 50, "#e4d3a6", op(.5)) + ell(1180, 580, 150, 40, "#e4d3a6", op(.4))
    return b


def boulevard(t="evening", seed=3, blossom=True, band=True):
    hz = 400
    b = sky(t, hz, seed) + vgrad(0, hz, W, H - hz, "#c4b48c", "#8a7a56") + path("M0 900 L420 560 L1180 560 L1600 900 Z", "#d9ccaa") + rect(0, hz - 20, W, 30, "#4a6a40")
    if band:
        b += rect(560, 380, 480, 20, "#c8b890") + "".join(rect(570 + k * 70, 300, 10, 90, "#e8dec4") for k in range(7)) + path("M550 300 L800 240 L1050 300 Z", "#7a4a3a")
    b += tree(180, 640, 520, "#3a2a1c", ("#e8e8e0", "#d8ecd0", "#f0e8e8") if blossom else ("#4a6a3a", "#5a7a44", "#3f5a34"), seed) + tree(1430, 640, 560, "#3a2a1c", ("#e8e8e0", "#d8ecd0", "#f0e8e8") if blossom else ("#4a6a3a", "#5a7a44", "#3f5a34"), seed + 1)
    b += tree(560, 600, 340, "#3a2a1c", ("#4a6a3a", "#5a7a44", "#3f5a34"), seed + 2) + tree(1060, 600, 340, "#3a2a1c", ("#4a6a3a", "#5a7a44", "#3f5a34"), seed + 3)
    return b


def field_valley(t="day", seed=3, flags=True):
    hz = 400
    b = sky(t, hz, seed) + clouds(seed, 4, 60, 220) + hill(hz - 10, "#6a7a68", seed, 30) + vgrad(0, hz + 10, W, H - hz, "#7a9a58", "#4a6a38") + tufts(seed, hz + 40, 900, 80, "#3a5a2c")
    r = R(seed)
    for _ in range(60):
        b += circ(r.uniform(0, W), r.uniform(hz + 60, H - 10), r.uniform(3, 6), r.choice(["#6a8ad8", "#e8e8f0", "#e8d060"]))
    if flags:
        for x in (500, 1100):
            b += g(line(0, 0, 0, -190, "#3a2a1c", 6) + path("M0 -190 L90 -176 L0 -150 Z", "#f4f4ee"), x, hz + 90, 1.0)
    b += earthwork(1100, 1700, hz + 20, 50, "#8a7a52", False) + earthwork(-100, 380, hz + 20, 40, "#9a8858", False)
    return b


def room_bg(wallc="#8a7e60", stripe="#7c7050", floor="#4a3426", night=False, seed=3, win=True, lamp_on=None, sky_t="day"):
    b = wall(wallc, stripe, floor, 640)
    if win:
        sky_c = (("#0d1230", "#26305a") if night else (("#5d97cc", "#d8ecf2") if sky_t == "day" else ("#8a8a90", "#c0c0c0")))
        b += window(1100, 170, 260, 280, sky_c, False, seed, None, False)
    return b


def porch_night(seed=3, lit=True):
    b = sky("night", 520, seed) + "".join(rect(0, y, W, 6, "#0c0e1c", 0, op(.4)) for y in range(300, 520, 40)) + vgrad(0, 520, W, 380, "#1e1c20", "#0a090c")
    b += rect(300, 150, 960, 440, "#6a5a48") + rect(300, 130, 960, 26, "#3a2a20") + path("M270 150 L780 60 L1290 150 Z", "#3a2a24")
    b += rect(700, 260, 170, 330, "#2a1c14") + rect(1000, 240, 160, 150, "#ffd98a" if lit else "#2a2a38") + rect(360, 240, 160, 150, "#ffd98a" if lit else "#2a2a38") + (glow(1080, 320, 300, "#ffc873", .5) + glow(440, 320, 300, "#ffc873", .5) if lit else "")
    b += "".join(rect(540 + k * 55, 600 + (k % 2) * 0, 50, 30, "#8a7a64") for k in range(0)) + rect(640, 590, 300, 20, "#8a7a64") + rect(610, 610, 360, 20, "#7a6a54")
    return b


# ---------------------------------------------------------------- people
UNI = "#6b6a5c"      # infantry greatcoat
NAVY = "#1f2536"
SOLD = "#72705f"
CAPCOL = "#4d4c40"


def cap(x, y, s=1.0, flip=1, col=CAPCOL, band="#a8423c", tall=1.0, visor=True, hy=-302, hx=6, drop=0):
    top = -262 * tall - 40 - 26 + drop
    b = rect(hx - 24, top - 8, 52, 24, col, 7) + rect(hx - 26, top + 10, 56, 8, band if band else col, 3) + (path(f"M{hx + 24} {top + 14} l26 6 l-26 4 Z", "#1a1a1a") if visor else "")
    return g(b, x, y, s, flip)


def P(kind, x, y, s=1.0, flip=1, **k):
    """People. kinds: off (infantry officer), nav (naval officer), sold, sail, mikh, kal, gal, prask, pest, koz, vol, kraut, vlang, nik, civ, sis, wom, boy, priest, doc, fr, zouave, wound."""
    D = {"off": dict(coat=UNI, hair="#4a3424", moust="#4a3424"), "nav": dict(coat=NAVY, trousers="#14182a", hair="#c8a468", style="short"),
         "sold": dict(coat=SOLD, trousers="#4a4a44", hair="#6a4a2c", moust="#6a4a2c", wide=1.05), "sail": dict(coat=NAVY, trousers="#14182a", hair="#4a3424", beard=("#4a3424", 50), shirt="#f0f0f4"),
         "mikh": dict(coat="#5d5c50", hair="#6a4a2c", moust="#6a4a2c", beard=None, wide=1.05, tall=.97), "kal": dict(coat="#2c3856", trousers="#e8e6e0", hair="#2a1e18", moust="#2a1e18", tall=1.04),
         "gal": dict(coat="#37405e", trousers="#e8e6e0", hair="#d8c080", tall=1.07, wide=.9), "prask": dict(coat="#3a4a5e", trousers="#d8d6cc", hair="#3a2a1c", moust="#3a2a1c", wide=.92),
         "pest": dict(coat="#556050", hair="#d8c488", wide=.82, tall=.96), "koz": dict(coat="#5c5b4c", hair="#2a1e18", moust="#2a1e18", wide=1.18, tall=.98),
         "vol": dict(coat="#56594a", hair="#d8c488", wide=.8, tall=.96), "kraut": dict(coat="#555a50", hair="#d8c47a", beard=("#d8c47a", 30), tall=1.07),
         "vlang": dict(coat="#565a52", hair="#4a3a2c", wide=.8, tall=.9), "nik": dict(coat="#6a5e4c", hair="#5a4028", beard=("#5a4028", 40), wide=1.1),
         "civ": dict(coat="#3a3a48", hair="#2a1e18", moust="#2a1e18", wide=.9, tall=.95), "priest": dict(coat="#2a2a30", hair="#a84a2a", beard=("#a84a2a", 70), wide=1.15),
         "doc": dict(coat="#cfcfc4", hair="#3a2a1c", moust="#3a2a1c"), "fr": dict(coat="#2c3a66", trousers="#a8383c", hair="#4a3424", moust="#4a3424"),
         "zouave": dict(coat="#2a4a78", trousers="#b8383c", hair="#2a1e18", moust="#2a1e18", wide=1.1)}[kind] if kind not in ("sis", "wom", "boy", "wound") else {}
    if kind == "sis":
        return woman(x, y, s, flip, dress="#8a8c92", hair="#f4f2ea", style="scarf", collar="#ffffff", **k)
    if kind == "wom":
        return woman(x, y, s, flip, dress=k.pop("dress", "#6a4a44"), hair="#3a2a2a", style="scarf", **k)
    if kind == "boy":
        return child(x, y, s * 1.5, flip, col="#6a6a5a", hair="#e0c070")
    D.update(k)
    capc = D.pop("cap", None)
    out = man(x, y, s, flip, **D)
    t = D.get("tall", 1.0)
    drop = 0 if not D.get("sit") else 40 * t
    if kind in ("off", "sold", "mikh", "kal", "gal", "prask", "pest", "koz", "vol", "kraut", "vlang", "fr"):
        out += cap(x, y, s, flip, {"kal": "#2c3856", "gal": "#37405e", "fr": "#a8383c"}.get(kind, CAPCOL), "#c8c0a0" if kind in ("gal", "kal") else "#a8423c", t, hy=-302, drop=drop)
    if kind in ("nav", "sail"):
        out += cap(x, y, s, flip, "#14182a", "#e8e4d8", t, hy=-302, drop=drop)
    if kind == "zouave":
        out += cap(x, y, s, flip, "#b8383c", "#e8c050", t, False, hy=-302, drop=drop)
    if kind == "priest":
        out += cap(x, y, s, flip, "#222228", None, t, False, hy=-302, drop=drop)
    return out


def bandage(x, y, s=1.0, flip=1, hy=-302, hx=6):
    return g(ell(hx, hy - 18, 26, 14, "#f4f2ea") + rect(hx - 26, hy - 20, 52, 12, "#f4f2ea") + path(f"M{hx + 8} {hy - 18} l8 28", "none", "#e6e2d6", 7), x, y, s, flip)


def rifle(x, y, s=1.0, flip=1):
    return g(line(0, 0, 20, -300, "#4a3220", 8) + line(20, -300, 24, -380, "#b8bcc4", 4), x, y, s, flip)


def lying(x, y, s=1.0, flip=1, col="#6a6a5c", wrap=True):
    """A wounded man lying on a stretcher or the ground; seen from the side, calm."""
    return g(rect(-120, -14, 240, 10, "#4a3220", 3) + path("M-96 -14 C-60 -52 50 -52 100 -14 Z", col) + ell(-102, -30, 22, 17, "#e4b89a") + (ell(-102, -40, 24, 12, "#f4f2ea") if wrap else ""), x, y, s, flip)


def stretcher(x, y, s=1.0, flip=1):
    """Two soldiers carry a stretcher with a wounded man."""
    return g(lying(0, -150, 1.0, 1) + line(-130, -130, -130, -150, "#4a3220", 6), x, y, s, flip) + P("sold", x - 150 * s * flip, y, s, flip, arm=[(10, 40), (20, 50)]) + P("sold", x + 150 * s * flip, y, s, flip)


def lantern(x, y, s=1.0):
    return glow(x, y - 20 * s, 130 * s, "#ffc873", .7) + g(rect(-9, -30, 18, 30, "#2a2a2a", 3) + rect(-6, -26, 12, 20, "#ffd88a") + path("M-8 -30 Q0 -44 8 -30", "none", "#2a2a2a", 3), x, y, s)


def bench(x, y, w=300, col="#6a4a30"):
    return rect(x, y - 60, w, 14, col, 4) + rect(x + 14, y - 46, 12, 46, "#4a3220") + rect(x + w - 26, y - 46, 12, 46, "#4a3220")


def cart(x, y, s=1.0, flip=1, wagon=False):
    b = path("M-140 -60 L130 -60 L150 -100 L-120 -100 Z", "#7a5a38") + rect(-140, -60, 270, 20, "#5a3e24") + ell(-70, -20, 44, 44, "#3a2a1c") + ell(-70, -20, 36, 36, "none", 'stroke="#8a7050" stroke-width="5"') + ell(80, -20, 40, 40, "#3a2a1c") + ell(80, -20, 32, 32, "none", 'stroke="#8a7050" stroke-width="5"')
    b += path("M-120 -100 Q0 -170 140 -100", "none", "#6a5a44", 8) + (path("M-120 -100 Q0 -190 140 -100 Z", "#8a7a60") if wagon else "") + line(150, -70, 250, -40, "#4a3220", 6)
    return g(b, x, y, s, flip)


def flag(x, y, s=1.0, col="#f4f4ee"):
    return g(line(0, 0, 0, -220, "#3a2a1c", 6) + path("M0 -220 L100 -204 L0 -170 Z", col), x, y, s)


def bundle(x, y, s=1.0):
    return g(ell(0, -20, 36, 24, "#8a7a5c") + path("M-24 -34 Q0 -50 24 -34", "none", "#4a3220", 4), x, y, s)


def note(x, y, s=1.0, rot=0):
    return g(rect(-22, -14, 44, 28, "#e6dcb8", 2) + line(-14, -4, 14, -4, "#8a7a5c", 2) + line(-14, 6, 8, 6, "#8a7a5c", 2), x, y, s) if not rot else g(rect(-22, -14, 44, 28, "#e6dcb8", 2), x, y, s)


def cards(x, y, s=1.0):
    return g("".join(rect(k * 20 - 40, -10 - (k % 2) * 6, 34, 46, "#f4f0e2", 3) + rect(k * 20 - 34, -4 - (k % 2) * 6, 22, 8, "#a8383c") for k in range(5)), x, y, s)


def icon(x, y, s=1.0):
    return glow(x, y + 40, 100, "#ff9050", .5) + g(rect(-30, -60, 60, 90, "#c89a46", 6) + rect(-22, -52, 44, 74, "#6a3a2a") + circ(0, -24, 14, "#e4b89a") + circ(0, 50, 7, "#ffb050"), x, y, s)


def bottle(x, y, s=1.0, col="#3a5a3a"):
    return g(rect(-10, -50, 20, 50, col, 5) + rect(-5, -70, 10, 24, col, 2), x, y, s)


def stove(x, y, s=1.0):
    return g(rect(-50, -120, 100, 120, "#3a3a3e", 6) + rect(-30, -90, 60, 40, "#ffb050") + rect(-44, -130, 88, 12, "#2a2a2e"), x, y, s)


def cross_small(x, y, s=1.0):
    return g(rect(-4, -40, 8, 60, "#c8c0a8") + rect(-18, -28, 36, 8, "#c8c0a8"), x, y, s)


def silhouette(x, y, s=1.0, flip=1, col="#14141c", rifle_=True, run=False):
    """A dark figure of a soldier, for distance and for the dangerous moments."""
    b = ell(0, -170, 18, 22, col) + path("M-26 -150 L26 -150 L32 -50 L-32 -50 Z", col) + line(-14, -50, -18, 0, col, 16) + line(14, -50, 18 + (14 if run else 0), 0, col, 16)
    if rifle_:
        b += line(34, -170, 50, -250, col, 6) + line(30, -100, 40, -240, col, 6)
    return g(b, x, y, s, flip)


def deck(y=640):
    return vgrad(0, y, W, H - y, "#6a5238", "#2a1e14") + "".join(line(0, y + k * 50, W, y + k * 50 + 4, "#00000030", 3) for k in range(1, 6))


def table2(x, y, w=500, h=150, col="#6a4a30"):
    """Plain wooden table (y = top)."""
    return rect(x - w / 2, y, w, 18, col, 4) + rect(x - w / 2 + 20, y + 18, 20, h, "#4a3220") + rect(x + w / 2 - 40, y + 18, 20, h, "#4a3220")


def bed2(x, y, s=1.0, flip=1, quilt="#7a6a5a"):
    return g(rect(-150, -40, 300, 18, "#3a2a1c", 4) + rect(-146, -22, 10, 60, "#2a1e14") + rect(136, -22, 10, 60, "#2a1e14") + rect(-146, -100, 300, 60, quilt, 8) + rect(-146, -118, 70, 30, "#e8e2d0", 8), x, y, s, flip)


def icon_lamp_room(x, y):
    return icon(x, y, 1.0)
