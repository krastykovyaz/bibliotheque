#!/usr/bin/env python3
"""Pictures for chapters XIII-XIV of The Enchanted Wanderer: the gypsy house, Grusha singing and dancing, the Prince.
Run from the book folder:  ../pipeline/.venv/bin/python make_art_XIII-XIV.py"""
import os
import artlib
from art_common import *

os.makedirs("art", exist_ok=True)


# ---------------------------------------------------------------- own helpers
def vasily(x, y, s=1.0, flip=1, **k):
    """Vasily Ivanov, Grusha's father: the tall old gypsy, grizzled hair and beard, velvet coat, silk trousers."""
    k.setdefault("coat", "#4a1e40")
    return man(x, y, s, flip, hair="#5a5658", style="short", beard=("#6a6668", 40), trousers="#8a6a2a", tall=1.08, **k)


def brother(x, y, s=1.0, flip=1, **k):
    """Grusha's young brother (guitar)."""
    k.setdefault("coat", "#2a5a4a")
    return man(x, y, s, flip, hair="#14101a", style="short", trousers="#1c1a22", wide=.9, **k)


def hussar(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#24407a")
    return man(x, y, s, flip, hair="#5a3a24", style="short", moust="#3a2414", trousers="#a8342c", chain=True, wide=1.0, tall=1.04, **k)


def police_chief(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4e3a")
    return man(x, y, s, flip, hair="#b8b0a4", style="bald", moust="#8a8278", wide=1.55, tall=.95, chain=True, **k)


def gent(x, y, s=1.0, flip=1, i=0, **k):
    """A gentleman of the audience (merchant, landowner, officer); i picks the look."""
    coats = ["#2c3a52", "#4a3a2a", "#2a2a30", "#5a4a32", "#3a4a5a", "#4a2a2a", "#34402e"]
    hairs = ["#5a3a24", "#2a1c14", "#9a9084", "#c8a060", "#3a2a1c", "#7a6a5a", "#1c1410"]
    k.setdefault("coat", coats[i % 7])
    beard = ("#5a4a3a", 46) if i % 3 == 2 else None
    moust = None if beard else hairs[i % 7]
    return man(x, y, s, flip, hair=hairs[i % 7], style="bald" if i % 4 == 3 else "short", beard=beard, moust=moust, wide=1.0 + (i % 3) * .12, **k)


def chorus_girl(x, y, s=1.0, flip=1, i=0, **k):
    k.setdefault("dress", ["#c8783a", "#3a6a5a", "#7a3a6a", "#c8a03a", "#2a4a7a"][i % 5])
    return woman(x, y, s, flip, hair="#14101a", style="scarf" if i % 2 else "long", **k)


def orderly(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a6a52")
    return man(x, y, s, flip, hair="#a07a4a", style="short", moust="#7a5a34", **k)


def shawl(x, y, s=1.0, flip=1, sit=False):
    """Grusha's yellow-gold shawl over the shoulders, drawn over grusha() at the same x, y, s, flip."""
    sh = (-108 if sit else -140) - 112
    return g(path(f"M-30 {sh+2} C-10 {sh-14} 22 {sh-14} 34 {sh+4} L28 {sh+70} C10 {sh+90} -16 {sh+86} -34 {sh+66} Z", "#d8a83a", e=op(.95))
             + "".join(line(-34 + i * 9, sh + 66 + (i % 2) * 6, -36 + i * 9, sh + 84 + (i % 2) * 6, "#b88a2a", 3) for i in range(8)), x, y, s * .98, flip)


def sit_floor(body, x, y, s=1.0, flip=1, trousers="#201d28"):
    """A figure drawn with sit=True at (x, y + 90 s), clipped at the floor line y; folded legs drawn on the floor."""
    i = artlib._id()
    legs = g(path("M-20 -40 L70 -60 L30 -8", "none", trousers, 34) + ell(-4, -10, 34, 12, trousers) + ell(44, -6, 24, 9, INK), x, y, s, flip)
    return f'<defs><clipPath id="{i}"><rect x="0" y="0" width="{W}" height="{y - 30 * s:.0f}"/></clipPath></defs><g clip-path="url(#{i})">{body}</g>' + legs


def smoke(seed, n=26, y0=60, y1=520, o=.13, col="#c8baa8"):
    r = R(seed)
    return "".join(ell(r.uniform(-100, W + 100), r.uniform(y0, y1), r.uniform(120, 340), r.uniform(26, 60), col, op(f"{r.uniform(.4, 1) * o:.3f}")) for _ in range(n))


def chandelier(x, y, s=1.0):
    b = line(0, -260, 0, -40, "#4a3a24", 4) + ell(0, 0, 110, 22, "none", f'stroke="{GOLD}" stroke-width="8"') + ell(0, -40, 20, 24, GOLD)
    for k in range(-3, 4):
        b += rect(k * 32 - 4, -26 + abs(k) * 3, 8, 22, "#f4efe2") + path(f"M{k*32} -44 c8 10 4 16 0 16 c-4 0 -8 -6 0 -16 Z", "#ffd04a")
    return glow(x, y - 20 * s, 360 * s, "#ffc873", .55) + g(b, x, y, s)


def sconce(x, y, s=1.0):
    """A wall sconce with little mirror stars."""
    b = rect(-26, -30, 52, 60, "#2a2018", 6)
    for a in range(8):
        import math
        b += path(f"M0 0 L{38*math.cos(a*math.pi/4):.0f} {38*math.sin(a*math.pi/4):.0f}", "none", "#d8e0e8", 5, op(.75))
    b += circ(0, 0, 14, "#e8f0f4") + rect(-4, -34, 8, 22, "#f4efe2") + path("M0 -56 c10 12 6 20 0 20 c-6 0 -10 -8 0 -20 Z", "#ffd04a")
    return glow(x, y - 30 * s, 160 * s, "#ffd890", .55) + g(b, x, y, s)


def wall_rug(x, y, w, h, col="#7a2430", seed=1):
    r = R(seed)
    b = rect(x, y, w, h, col, 4) + rect(x + 14, y + 14, w - 28, h - 28, "none", 0, f'stroke="{GOLD}" stroke-width="5" opacity=".6"')
    for i in range(3):
        cx, cy = x + w * (i + .5) / 3, y + h / 2
        b += path(f"M{cx} {cy - h*.3:.0f} L{cx + w*.11:.0f} {cy} L{cx} {cy + h*.3:.0f} L{cx - w*.11:.0f} {cy} Z", r.choice(["#c8a040", "#2a4a5a", "#e8d8b0"]), e=op(.7))
    return b


def gypsy_room(seed=1, dawn=False, rug=True):
    """The low smoky room: sagging sooty ceiling, dark walls with rugs, a chandelier glimmering in the smoke."""
    b = vgrad(0, 0, W, 660, "#3e2c22", "#2a1c16") + "".join(rect(x, 0, 12, 660, "#24180f", 0, op(.5)) for x in range(40, W, 110))
    if dawn:
        for wx in (250, 1260):
            b += rect(wx - 10, 180, 120, 150, "#1a120c", 4) + vgrad(wx, 190, 100, 130, "#5a6a9a", "#e8b890") + line(wx + 50, 190, wx + 50, 320, "#1a120c", 8)
            b += glow(wx + 50, 260, 160, "#f0c8a0", .3)
    if rug:
        b += wall_rug(520, 220, 220, 200, "#6a2430", seed) + wall_rug(880, 230, 200, 180, "#2a4a4a", seed + 1)
    b += vgrad(0, 640, W, 260, "#4a2e1e", "#160c08") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#000", 3, op(.25)) for x in range(-700, 2400, 140))
    b += rect(0, 630, W, 12, "#1a100a")
    b += path("M0 0 L1600 0 L1600 150 C1250 140 1100 300 800 300 C500 300 350 140 0 150 Z", "#1c140f") + path("M0 150 C350 140 500 300 800 300 C1100 300 1250 140 1600 150", "none", "#3a2a1e", 6)
    return b


def flute(x, y, s=1.0, full=True):
    return g(path("M-7 -40 L7 -40 L3 -12 L-3 -12 Z", "#f4e8b0" if full else "#e8f0f4", e=op(.9)) + line(0, -12, 0, 0, "#e8f0f4", 3) + ell(0, 0, 8, 2.5, "#e8f0f4"), x, y, s)


def note(x, y, rot=0, col="#f4f0e4", s=1.0):
    """A rouble banknote; white = the hundred-rouble 'swan'."""
    b = rect(-26, -15, 52, 30, col, 2, 'stroke="#8a8270" stroke-width="1.5"') + rect(-18, -8, 36, 16, "none", 0, 'stroke="#8a8270" stroke-width="1.5" opacity=".6"')
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({s})">{b}</g>'


def tray(x, y, s=1.0, seed=3, money=True):
    """The big round tray: glasses of champagne round the rim, a heap of gold and notes in the middle. (x, y) = centre of the tray."""
    r = R(seed)
    b = ell(0, 6, 96, 22, "#8a6424") + ell(0, 0, 96, 22, "#d8a84a") + ell(0, 0, 80, 16, "#c8963a")
    if money:
        for _ in range(12):
            b += note(r.uniform(-34, 34), r.uniform(-16, -2), r.uniform(-30, 30), r.choice(["#7a9ac8", "#a8a8a8", "#c86a5a", "#f4f0e4"]), .6)
        b += "".join(circ(r.uniform(-30, 30), r.uniform(-22, -6), 6, "#f0c848", 'stroke="#a8802a" stroke-width="1.5"') for _ in range(9))
    for k in (-80, -54, 54, 80):
        b += flute(k, 4 - abs(k) * .05, 1.0)
    return g(b, x, y, s)


def guitar(x, y, s=1.0, rot=0, ribbon=False):
    b = ell(0, 30, 46, 40, "#b8742c") + ell(0, -26, 36, 32, "#b8742c") + ell(0, 30, 40, 34, "#c8843a") + circ(0, -6, 14, "#2a1a10")
    b += rect(-8, -170, 16, 120, "#3a2414") + rect(-12, -200, 24, 34, "#2a1a10", 4) + rect(-16, 56, 32, 8, "#2a1a10", 3)
    b += "".join(line(-5 + k * 2.5, -190, -5 + k * 2.5, 60, "#efe6d2", 1, op(.7)) for k in range(5))
    if ribbon:
        b += path("M-10 -160 C-90 -140 -120 -40 -90 60", "none", "#d82a3a", 8)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


def hussar_cap(x, y, s=1.0, rot=0):
    b = path("M-34 0 L-28 -44 L28 -44 L34 0 Z", "#1a1416") + rect(-30, -50, 60, 10, "#a8342c", 3) + path("M28 -46 q20 -8 24 14", "none", GOLD, 4) + ell(0, 0, 36, 7, "#2a2024")
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


def bottle(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">' + path("M-14 0 L-14 -70 C-14 -86 -6 -92 -5 -110 L5 -110 C6 -92 14 -86 14 -70 L14 0 Z", "#2a4a2a") + rect(-14, -60, 28, 30, "#e8d8a0") + "</g>"


def sofa(x, y, w=420, col="#6a2434", flip=1):
    """A wide soft sofa; (x, y) = floor under its middle."""
    return g(rect(-w / 2, -210, w, 150, col, 26) + rect(-w / 2 - 26, -150, 60, 150, col, 22) + rect(w / 2 - 34, -150, 60, 150, col, 22)
             + rect(-w / 2 + 20, -96, w - 40, 64, "#82303e", 18) + rect(-w / 2 + 10, -34, 18, 34, "#2a1a10") + rect(w / 2 - 28, -34, 18, 34, "#2a1a10"), x, y, 1, flip)


def cushion(x, y, rx=46, col="#2a4a6a"):
    return ell(x, y, rx, rx * .62, col) + ell(x - rx * .2, y - rx * .15, rx * .5, rx * .25, "#ffffff", op(.15)) + circ(x, y, 5, GOLD)


def pipe(x, y, s=1.0, rot=0):
    """A long chibouk pipe; (x, y) = the mouthpiece."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">' + line(0, 0, 0, 230, "#4a2e1a", 7) + path("M-14 230 L14 230 L10 262 L-10 262 Z", "#8a4a2a") + rect(-4, -6, 8, 14, GOLD, 2) + "</g>"


def bow(body, x, hip_y, angle):
    """Bend a standing figure forward at the hip: legs stay, the upper body turns by angle (degrees, clockwise) round (x, hip_y)."""
    a, c = artlib._id(), artlib._id()
    return (f'<defs><clipPath id="{a}"><rect x="0" y="{hip_y + 18:.0f}" width="{W}" height="{H}"/></clipPath><clipPath id="{c}"><rect x="0" y="0" width="{W}" height="{hip_y + 22:.0f}"/></clipPath></defs>'
            f'<g clip-path="url(#{a})">{body}</g><g transform="rotate({angle} {x} {hip_y:.0f})"><g clip-path="url(#{c})">{body}</g></g>')


def interior(col="#6a6a5a", stripe="#5e5e4e", floor="#4a301e", fy=650):
    return wall(col, stripe, floor, fy)


def glass_shards(seed, x0, x1, y0, y1, n=40):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, a = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(6, 22)
        out += path(f"M{x:.0f} {y:.0f} l{a:.0f} {-a*.4:.0f} l{-a*.3:.0f} {a*.7:.0f} Z", r.choice(["#d8ecf4", "#b8d8e8", "#f4fbff"]), e=op(f"{r.uniform(.5, .95):.2f}"))
    return out


def chorus_bench(seed, x0, x1, y, s=.95, n=6):
    """A row of gypsy singers sitting at the back."""
    r = R(seed)
    out = ""
    for k in range(n):
        x = x0 + (x1 - x0) * k / max(1, n - 1)
        if k % 2:
            out += chorus_girl(x, y, s, 1 if x < 800 else -1, k, sit=True, arm=[(26, 50), (40, 70)])
        else:
            out += gypsy(x, y, s, 1 if x < 800 else -1, sit=True, coat=r.choice(["#7a2430", "#2a3a5a", "#5a2a4a"]), arm=[(24, 54), (44, 72)])
    return out


def save(name, body):
    open(f"art/{name}.svg", "w").write(svg(body))


# ---------------------------------------------------------------- chapter XIII
def gypsy_house_passage():
    """The long passage of the gypsy house: lantern at the far end, matting doors with mirror-star sconces; far away the tall gypsy shows a guest out."""
    b = vgrad(0, 0, W, H, "#2a1e18", "#120c0a")
    vx0, vx1, vy0, vy1 = 700, 980, 270, 580
    b += path(f"M0 0 L{vx0} {vy0} L{vx0} {vy1} L0 {H} Z", "#3a2a1e") + path(f"M{W} 0 L{vx1} {vy0} L{vx1} {vy1} L{W} {H} Z", "#30231a")
    b += path(f"M0 0 L{W} 0 L{vx1} {vy0} L{vx0} {vy0} Z", "#1a120e") + path(f"M0 {H} L{W} {H} L{vx1} {vy1} L{vx0} {vy1} Z", "#4a3020")
    b += "".join(line(vx0 + (vx1 - vx0) * t, vy1, -400 + 2400 * t, H, "#2a1a10", 3, op(.5)) for t in (.1, .3, .5, .7, .9))
    b += rect(vx0, vy0, vx1 - vx0, vy1 - vy0, "#4a3426")
    # far door (back wall) with the guest going out, and the far lantern
    b += rect(735, 370, 90, 210, "#0e0a08") + vgrad(745, 380, 70, 200, "#2a3450", "#141a2a")
    b += sconce(870, 340, .7)
    b += magnetiser(770, 580, .55, -1, arm=[(-10, 60), (-16, 110)])
    b += vasily(880, 580, .62, -1, arm=[(-50, 20), (-100, 30)])
    # two matting doors on the left wall, light and song leaking out
    for (xa, xb, top, bot) in ((330, 470, 150, 720), (540, 620, 220, 650)):
        ya, yb = top + (xa / vx0) * 0, top
        t1, t2 = xa / vx0, xb / vx0
        p = f"M{xa} {vy0 * t1 + 140 * (1 - t1):.0f} L{xb} {vy0 * t2 + 140 * (1 - t2):.0f} L{xb} {vy1 * t2 + 860 * (1 - t2):.0f} L{xa} {vy1 * t1 + 860 * (1 - t1):.0f} Z"
        b += glow((xa + xb) / 2, 500 * t1 + 300, 260 * (1.2 - t1), "#ffb860", .5) + path(p, "#8a7448")
        for k in range(1, 6):
            xx = xa + (xb - xa) * k / 6
            tt = xx / vx0
            b += line(xx, vy0 * tt + 140 * (1 - tt), xx, vy1 * tt + 860 * (1 - tt), "#6a5634", 3)
        b += path(f"M{xb} {vy0 * t2 + 140 * (1 - t2):.0f} L{xb + 8} {vy0 * t2 + 150 * (1 - t2):.0f} L{xb + 8} {vy1 * t2 + 850 * (1 - t2):.0f} L{xb} {vy1 * t2 + 860 * (1 - t2):.0f} Z", "#ffc870", e=op(.8))
    b += sconce(400, 170, 1.15) + sconce(580, 240, .85)
    # wavy lines of the song drifting from the door
    b += "".join(path(f"M{480 + k * 40} {420 - k * 30} q30 -30 60 0 t60 0", "none", "#ffd890", 3, op(.35 - k * .06)) for k in range(4))
    # Flyagin in the foreground, listening
    b += glow(1200, 560, 520, "#ffb860", .12)
    b += flyagin_young(1240, 890, 1.85, -1, arm=[(40, 50), (30, 4)], arm2=[(10, 66), (0, 116)], tilt=-6)
    return b


def smoky_room_tray():
    """The low smoky room full of guests in a half-circle; Grusha goes round with the tray; Flyagin stands at the back."""
    b = gypsy_room(11)
    b += chandelier(800, 270, 1.0) + smoke(12, 18, 120, 420, .12)
    b += chorus_bench(13, 380, 1220, 610, .72, 7)
    b += smoke(14, 10, 380, 560, .10)
    # back row (smaller), then middle row, then the front row seen from behind
    for k, x in enumerate((260, 420, 1150, 1330)):
        b += gent(x, 700, 1.0, 1 if x < 800 else -1, k + 2, sit=True, seat="#3a2418", arm=[(30, 50), (50, 70)])
    b += old_gypsy_and_grusha(780, 760, 1.15)
    for k, x in enumerate((120, 340, 1240, 1460)):
        b += gent(x, 900, 1.35, 1 if x < 800 else -1, k, sit=True, seat="#2a1a12", arm=[(30, 50), (60, 64)])
    b += smoke(15, 8, 500, 700, .07)
    # Flyagin standing behind the last chair on the right
    b += flyagin_young(1480, 900, 1.9, -1, arm=[(30, 66), (60, 110)], arm2=[(14, 70), (10, 118)])
    return b


def old_gypsy_and_grusha(x, y, s):
    b = vasily(x - 150 * s, y - 20, s * .95, 1, arm=[(30, 50), (60, 30)])
    b += grusha(x, y, s, 1, arm=[(40, 30), (70, 14)], arm2=[(30, 40), (60, 20)]) + shawl(x, y, s)
    b += tray(x + 75 * s, y - 238 * s, s * .95, 5)
    b += gent(x + 210 * s, y + 20, s * 1.05, -1, 5, sit=True, seat="#3a2418", arm=[(30, 40), (20, -20)]) + flute(x + 210 * s - 20 * s * 1.05, y + 20 + s * 1.05 * -232, s)
    return b


def drink_dear_guest():
    """Grusha bends over the tray before Flyagin; he drinks to her health; the old gypsy looks on."""
    b = gypsy_room(21, rug=True) + chandelier(820, 250, .9) + smoke(22, 16, 100, 520, .12)
    b += chorus_bench(23, 300, 1300, 620, .7, 7) + smoke(24, 8, 420, 620, .12)
    b += vasily(330, 880, 1.6, 1, arm=[(50, 20), (110, -10)], tilt=-4)
    b += grusha(720, 890, 1.85, 1, tilt=10, arm=[(50, 26), (96, 10)], arm2=[(34, 44), (86, 18)]) + shawl(720, 890, 1.85)
    b += tray(890, 890 - 240 * 1.85, 1.5, 7)
    b += chair(1080, 900, 1.6, "#3a2418", -1)
    b += flyagin_young(1230, 900, 2.15, -1, arm=[(46, 50), (30, -6)], arm2=[(10, 70), (0, 120)], tilt=-4)
    b += flute(1230 - 30 * 2.15, 900 + 2.15 * (-275 - 6) + 20, 1.9)
    return b


def front_row():
    """Seated in the very front row beside the police chief; Grusha wipes his lips with a white handkerchief."""
    b = gypsy_room(31, rug=True) + chandelier(760, 250, .95) + smoke(32, 14, 100, 480, .11)
    b += chorus_bench(33, 120, 640, 640, .75, 5)
    b += smoke(34, 6, 450, 640, .10)
    b += brother(260, 760, 1.05, 1, arm=[(30, 40), (50, 60)])
    b += vasily(1500, 870, 1.45, -1, arm=[(30, 60), (20, 110)])
    b += gent(1000, 880, 1.35, -1, 1, sit=True, seat="#2a1a12", arm=[(30, 50), (50, 70)])
    b += police_chief(1300, 890, 1.4, -1, sit=True, seat="#2a1a12", arm=[(30, 50), (60, 66)])
    b += flyagin_young(1110, 900, 1.75, -1, sit=True, seat="#3a2418", arm=[(30, 54), (60, 80)], arm2=[(14, 60), (30, 100)], tilt=-8)
    b += grusha(820, 900, 1.7, 1, tilt=8, arm=[(60, 0), (110, -20)], arm2=[(30, 44), (60, 30)]) + shawl(820, 900, 1.7)
    b += tray(890, 900 - 225 * 1.7, 1.25, 8)
    b += g(path("M0 0 q18 10 30 -4 q10 18 -6 34 q-20 -6 -24 -30 Z", "#f8f6ee"), 990, 430, 1.4)
    return b


def the_boat():
    """'The Boat': Grusha sings, her brother plays the guitar, the chorus around; in the smoke, a dream of the moaning sea, a little boat and a star."""
    b = gypsy_room(41) + smoke(42, 14, 100, 420, .14)
    # the dream in the smoke: waves, a boat, a golden star
    b += "".join(path(f"M{200 + k * 70} {300 + (k % 3) * 26} q60 -40 120 0 t120 0", "none", "#a8c0d0", 5, op(.22)) for k in range(14))
    b += g(path("M-60 0 L60 0 L40 22 L-40 22 Z", "#c8d4dc") + line(0, 0, 0, -70, "#c8d4dc", 4) + path("M0 -66 L34 -8 L0 -8 Z", "#e8eef2"), 520, 270, 1.3, e=op(.45))
    b += glow(1130, 150, 140, "#ffe08a", .8) + path("M1130 120 L1140 146 L1166 150 L1144 164 L1150 190 L1130 174 L1110 190 L1116 164 L1094 150 L1120 146 Z", "#ffe08a", e=op(.9))
    b += chandelier(800, 250, .8)
    b += chorus_bench(43, 280, 1320, 640, .85, 6)
    b += smoke(44, 6, 460, 640, .10)
    b += glow(820, 520, 380, "#ffc873", .25)
    b += brother(1020, 820, 1.35, -1, sit=True, seat="#3a2418", arm=[(20, 60), (-10, 80)], arm2=[(36, 30), (70, 40)])
    b += guitar(990, 760 - 1.35 * 100 + 40, .95, -55)
    b += grusha(780, 830, 1.65, 1, tilt=-10, arm=[(50, 20), (110, -10)], arm2=[(-20, 50), (-40, 80)]) + shawl(780, 830, 1.65)
    # audience seen from behind in the foreground, Flyagin the largest
    b += gent(160, 900, 1.5, 1, 4, sit=True, seat="#1e140e", arm=[(30, 50), (60, 70)]) + gent(1420, 900, 1.5, -1, 6, sit=True, seat="#1e140e", arm=[(30, 50), (50, 70)])
    b += flyagin_young(440, 920, 1.75, 1, sit=True, seat="#2a1a12", arm=[(30, 50), (70, 70)], tilt=-6)
    return b


def hussar_dance():
    """Dawn: everybody dances; the hussar captain throws his cap at Grusha's feet; Flyagin alone keeps his seat."""
    b = gypsy_room(51, dawn=True) + chandelier(780, 260, .85) + smoke(52, 12, 100, 440, .10)
    b += police_chief(330, 760, 1.15, 1, arm=[(50, -10), (90, -60)], arm2=[(-40, 30), (-80, -20)], tilt=6)
    b += gypsy(170, 740, 1.05, 1, arm=[(40, -20), (60, -80)], arm2=[(-30, 20), (-50, -40)])
    b += chorus_girl(1180, 750, 1.05, -1, 2, arm=[(30, -30), (40, -90)])
    b += gent(1040, 760, 1.05, -1, 3, arm=[(40, 20), (70, -30)], arm2=[(-30, 10), (-60, -40)], tilt=-6)
    b += smoke(53, 6, 520, 700, .08)
    b += grusha(700, 860, 1.65, 1, tilt=-6, arm=[(40, -40), (40, -100)], arm2=[(-40, 10), (-90, -10)]) + shawl(700, 860, 1.65)
    b += hussar_cap(860, 862, 1.4, -8)
    b += hussar(1010, 870, 1.65, -1, arm=[(50, 50), (24, 104)], arm2=[(-46, 50), (-20, 104)], tilt=-10)
    for k, (x, y, r) in enumerate(((520, 870, 20), (600, 880, -30), (940, 885, 40), (1100, 890, 10))):
        b += note(x, y, r, ["#7a9ac8", "#c86a5a", "#a8a8a8", "#f4f0e4"][k], 1.0)
    b += flyagin_young(1440, 900, 1.8, -1, sit=True, seat="#3a2418", arm=[(30, 50), (70, 80)], arm2=[(10, 60), (40, 100)])
    return b


def swans_under_her_feet():
    """Flyagin dances in a squat before Grusha and throws hundred-rouble 'swans' under her little feet."""
    b = gypsy_room(61, dawn=True) + chandelier(800, 260, .85) + smoke(62, 12, 100, 440, .10)
    b += chorus_bench(63, 240, 1360, 650, .8, 6)
    b += vasily(1460, 820, 1.25, -1, arm=[(40, 50), (30, 100)])
    b += hussar(180, 820, 1.35, 1, arm=[(40, 40), (20, 80)], arm2=[(-30, 40), (-14, 80)], tilt=10)
    b += table(1380, 740, 220, 120, "#e8e0cc") + bottle(1330, 744, .8) + flute(1420, 744, 1.3, False)
    b += grusha(1040, 870, 1.65, -1, tilt=-6, arm=[(30, -30), (20, -90)], arm2=[(40, 20), (80, 0)]) + shawl(1040, 870, 1.65, -1)
    b += flyagin_young(520, 880, 1.9, 1, sit=True, arm=[(70, -30), (110, -110)], arm2=[(-60, -10), (-110, -60)], tilt=8)
    r = R(64)
    for _ in range(22):
        b += note(r.uniform(640, 1160), r.uniform(200, 640), r.uniform(-60, 60), "#f4f0e4", r.uniform(.8, 1.2))
    for _ in range(14):
        b += note(r.uniform(820, 1240), r.uniform(855, 890), r.uniform(-40, 40), "#f4f0e4", 1.1)
    return b


# ---------------------------------------------------------------- chapter XIV
def crystal_cabinet():
    """Night in the prince's quarters: the orderly brings a light; Flyagin stands amid the smashed crystal cabinet; the prince in the doorway."""
    b = interior("#4a4e5a", "#3e424e", "#3a2a1e", 650)
    b += rect(0, 0, W, H, "#0a0c1a", 0, op(.35))
    b += rect(80, 500, 360, 80, "#5a3a24", 6) + rect(90, 580, 20, 90, "#3a2418") + rect(410, 580, 20, 90, "#3a2418")  # the bench
    b += rect(1180, 180, 220, 470, "#1a1418") + glow(1290, 420, 400, "#ffc873", .45)  # doorway
    b += orderly(1260, 650, 1.25, -1, arm=[(40, 30), (80, 0)]) + candle(1160, 336, 1.0)
    b += prince(1370, 650, 1.25, -1, coat="#7a3a3a", arm=[(20, 60), (10, 110)])
    # the cabinet, door hanging, shelves empty, crystal everywhere
    b += ('<g transform="translate(820 690) rotate(-6)">' + rect(-120, -440, 240, 440, "#4a2e1c", 6) + rect(-100, -420, 200, 400, "#1a1418") + "".join(rect(-100, -340 + k * 100, 200, 10, "#4a2e1c") for k in range(4))
          + path("M100 -420 L200 -380 L200 -30 L100 -20 Z", "#b8d8e8", e=op(.25)) + flute(-40, -250, 1.4, False) + flute(50, -150, 1.4, False) + "</g>")
    b += glass_shards(71, 560, 1180, 690, 890, 70)
    b += glow(1100, 500, 300, "#ffd890", .2)
    b += flyagin_young(620, 900, 1.8, 1, arm=[(40, 10), (70, -40)], arm2=[(-30, 40), (-60, 10)], tilt=-10)
    b += glass_shards(72, 460, 760, 830, 895, 20)
    return b


def reckoning():
    """At the prince's estate: Flyagin bows down before the prince and begs for a proper thrashing; the prince sits with his pipe."""
    b = interior("#8a8460", "#7c7656", "#4a301e", 650)
    b += window(220, 110, 300, 360, ("#9ab4cc", "#e2e6d8"), rain=False, seed=81, curtain="#5a3040")
    b += window(1150, 110, 300, 360, ("#9ab4cc", "#e2e6d8"), rain=False, seed=82, curtain="#5a3040")
    b += frame(660, 140, 280, 200, "#5a6a50") + rug(800, 820, 720, "#5a2a34")
    b += glow(380, 300, 500, "#fff4d8", .25)
    b += prince(1080, 880, 1.75, -1, sit=True, seat="#6a3a2a", coat="#4a5870", arm=[(40, 40), (30, -10)], arm2=[(20, 60), (40, 100)])
    b += pipe(1027, 474, 1.0, 30)
    b += bow(flyagin_young(600, 900, 1.9, 1, tilt=10, arm=[(14, 70), (18, 122)], arm2=[(4, 70), (8, 122)]), 600, 900 - 140 * 1.05 * 1.9, 38)
    return b


def fifty_thousand():
    """The prince strikes his pipe on the floor and confesses he gave the camp fifty thousand for Grusha; Flyagin stares, aghast."""
    b = interior("#5a4a3a", "#4e4032", "#3a2618", 650) + glow(800, 360, 700, "#ffc873", .3)
    b += window(640, 100, 320, 380, ("#2a3058", "#c87850"), rain=False, seed=91, curtain="#6a2434")
    b += g(table(0, 0, 260, 140, "#2c4a3a"), 1380, 660) + lamp(1380, 660, .8, "#c8603c", halo=True)
    b += rug(800, 830, 700, "#4a2430") + rect(330, 140, 180, 470, "#2a1a14", 4) + rect(350, 160, 140, 430, "#3a2418")
    b += prince(1060, 880, 1.8, -1, arm=[(50, 20), (100, -10)], arm2=[(20, 60), (30, 110)], tilt=-6)
    b += pipe(1006, 600, 1.1, 0)
    b += flyagin_young(420, 900, 1.95, 1, arm=[(30, 40), (10, 10)], arm2=[(-10, 50), (16, 20)], tilt=6)
    return b


def grusha_on_sofa():
    """The prince sets Grusha in the corner of the wide sofa with the guitar; he sits on the floor by her slipper; Flyagin sits by the threshold."""
    b = interior("#5a3e3a", "#4e3430", "#3a2418", 640) + glow(900, 360, 700, "#ffc873", .3)
    b += rect(70, 140, 210, 500, "#2a1a14", 4) + rect(88, 158, 174, 482, "#3a2418") + circ(240, 420, 8, GOLD)
    b += g(table(0, 0, 120, 100, "#3a2418"), 1450, 560) + lamp(1450, 560, .7, "#c8603c", halo=True)
    b += rug(900, 820, 640, "#2a3a5a")
    b += sofa(1020, 760, 520, "#6a2434")
    b += cushion(1180, 640, 54, "#2a4a6a") + cushion(1240, 690, 40, "#c8a040")
    b += grusha(1140, 750, 1.35, -1, sit=True, tilt=22, arm=[(30, 50), (60, 70)], arm2=[(10, 60), (40, 80)]) + shawl(1140, 750, 1.35, -1, sit=True)
    b += guitar(1080, 640, .75, 60, ribbon=True)
    b += ell(1000, 752, 18, 8, "#c8283a")  # the scarlet morocco slipper
    b += sit_floor(prince(870, 860 + 90 * 1.45, 1.45, 1, sit=True, tilt=20, arm=[(40, 40), (70, 30)]), 870, 860, 1.45, 1, "#1c2030")
    b += sit_floor(flyagin_young(320, 880 + 90 * 1.7, 1.7, 1, sit=True, arm=[(40, 50), (70, 74)]), 320, 880, 1.7, 1, "#201d28")
    return b


def she_weeps():
    """She has flung the guitar away and wept; now she lays her hand on the weeping prince's head; Flyagin slips out quietly."""
    b = interior("#5a3e3a", "#4e3430", "#3a2418", 640) + glow(980, 380, 680, "#ffc873", .32)
    b += rect(52, 122, 256, 518, "#2a1a14", 4) + vgrad(70, 140, 220, 500, "#c8a878", "#e8c890") + glow(180, 400, 300, "#ffe0a0", .35)
    b += path("M290 140 L380 110 L380 670 L290 640 Z", "#3a2418") + path("M300 150 L370 128 L370 650 L300 630 Z", "#4a2e1c") + circ(360, 400, 7, GOLD)  # the open door leaf
    b += g(table(0, 0, 110, 100, "#3a2418"), 1480, 570) + lamp(1480, 570, .65, "#c8603c", halo=True)
    b += rug(900, 820, 640, "#2a3a5a") + sofa(1060, 760, 520, "#6a2434")
    b += cushion(1240, 640, 54, "#2a4a6a")
    b += grusha(1080, 750, 1.35, -1, sit=True, tilt=20, arm=[(50, 50), (84, 99)], arm2=[(10, 60), (30, 90)]) + shawl(1080, 750, 1.35, -1, sit=True)
    b += path("M760 870 q40 -20 90 -4 q-10 20 -50 24 Z", "#e8d8a0")  # the kerchief on the floor
    b += sit_floor(prince(960, 870 + 90 * 1.45, 1.45, 1, sit=True, tilt=24, arm=[(50, 30), (60, 70)], arm2=[(30, 40), (40, 80)]), 960, 870, 1.45, 1, "#1c2030")
    b += guitar(1010, 800, .6, 70, ribbon=True)
    b += flyagin_young(210, 650, 1.35, -1, arm=[(20, 60), (20, 110)], arm2=[(-10, 60), (-14, 110)])
    return b


PICS = [("13a_gypsy_house_passage", gypsy_house_passage), ("13b_smoky_room_tray", smoky_room_tray), ("13c_drink_dear_guest", drink_dear_guest),
        ("13d_front_row", front_row), ("13e_the_boat", the_boat), ("13f_hussar_cap", hussar_dance), ("13g_swans_under_her_feet", swans_under_her_feet),
        ("14a_crystal_cabinet", crystal_cabinet), ("14b_reckoning", reckoning), ("14c_fifty_thousand", fifty_thousand),
        ("14d_grusha_on_sofa", grusha_on_sofa), ("14e_she_weeps", she_weeps)]

if __name__ == "__main__":
    for n, f in PICS:
        artlib._ids[0] = 0
        save(n, f())
    print(len(PICS), "pictures")
