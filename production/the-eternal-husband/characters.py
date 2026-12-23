#!/usr/bin/env python3
"""Shared drawing kit for The Eternal Husband (read-only for the picture authors): the people (the same person looks the same in every picture) and generic rooms/things.
Rooms and props below come from Rudin's kit (country things included); Petersburg rooms and street things are added by the picture files themselves."""
import math, os, random
import artlib
from artlib import *


# ---------------------------------------------------------------- the people (feet at the given y; flip=-1 faces left)
def velchaninov(x, y, s=1.0, flip=1, **k):
    """Alexei Ivanovich, 38-39: tall, stout, ruddy, thick light-brown hair, a long fair beard to mid-chest, a well-kept dark-blue frock coat (shabby-genteel at the end)."""
    return man(x, y, s * 1.04, flip, **{**dict(coat="#2f3550", trousers="#26283a", hair="#a98a5a", style="short", beard=("#b79a68", 70), wide=1.2, tall=1.04), **k})


def pavel(x, y, s=1.0, flip=1, hat=False, **k):
    """Pavel Pavlovich Trusotsky: smallish, spare, bald crown with a fringe of fair hair, small eyes, a black frock coat; hat=True puts on the round hat with the black crape band."""
    s2 = s * .93
    b = man(x, y, s2, flip, **{**dict(coat="#1c1c22", trousers="#17171c", hair="#b9a888", style="bald", wide=.8, tall=.94, tilt=2), **k})
    if hat:
        hx, hy = x + 6 * s2 * flip, y + (-(140 + 122) * .94 - 40 - 24) * s2
        b += g(ell(0, 0, 44, 8, "#17171c") + rect(-26, -34, 52, 34, "#17171c", 6) + rect(-27, -12, 54, 9, "#050507"), hx, hy, s2, flip)
    return b


def lisa(x, y, s=1.0, flip=1, **k):
    """Lisa, eight: pale, very fair hair, large blue eyes (looks like her father Velchaninov, not like Pavel Pavlovich); a plain pale-blue child's dress."""
    return child(x, y, s * 1.55, flip, col=k.pop("dress", "#a9b9d2"), hair="#ecd9a6", **k)


def klavdia(x, y, s=1.0, flip=1, **k):
    """Klavdia Petrovna: Velchaninov's friend, a warm, stout, kind lady of forty, soft brown hair, plum-lilac gown."""
    return woman(x, y, s * 1.0, flip, **{**dict(dress="#7a5a82", hair="#6a4a30", style="bun", wide=1.25), **k})


def natalya_v(x, y, s=1.0, flip=1, **k):
    """Natalya Vasilyevna, Pavel Pavlovich's late wife (only in memory): fair, delicate, a light blue-grey gown."""
    return woman(x, y, s, flip, **{**dict(dress="#b8c4d8", hair="#d8c08a", style="bun"), **k})


def bagautov(x, y, s=1.0, flip=1, **k):
    """Stepan Mikhailovich Bagautov: a handsome, well-to-do man of forty-odd, dark hair, dark moustache, good dark coat."""
    return man(x, y, s * 1.02, flip, **{**dict(coat="#2c2a34", hair="#2a1e18", style="short", moust="#2a1e18", wide=1.05), **k})


def predposylov(x, y, s=1.0, flip=1, **k):
    """Predposylov: a lean, fidgety clerk in a brown frock coat, thin ginger hair, a small moustache."""
    return man(x, y, s * .96, flip, **{**dict(coat="#5a4a3a", hair="#a0683a", style="short", moust="#a0683a", wide=.82), **k})


def zakhlebinin(x, y, s=1.0, flip=1, **k):
    """Fedosei Petrovich Zakhlebinin: elderly state councillor, grey, bald, grey whiskers, a dark old-fashioned coat with a ribbon."""
    return man(x, y, s, flip, **{**dict(coat="#3a3640", hair="#cfcfca", style="bald", beard=("#cfcfca", 36), wide=1.1), **k})


def nadya(x, y, s=1.0, flip=1, **k):
    """Nadezhda Fedoseyevna (Nadya), fifteen: small, slim, dark, fiery, a wild little face; short dark hair; a plain dark-red dress."""
    return woman(x, y, s * .86, flip, **{**dict(dress="#a8483c", hair="#1c120e", style="short"), **k})


def katerina(x, y, s=1.0, flip=1, **k):
    """Katerina Fedoseyevna: tall, full, fair, sleepy-sweet; golden hair; a pale sea-green gown."""
    return woman(x, y, s * 1.04, flip, **{**dict(dress="#78a898", hair="#e3c26e", style="bun", wide=1.22), **k})


def alexandra(x, y, s=1.0, flip=1, **k):
    """Alexandra Fedoseyevna (Sasha, Sashenka): the eldest Zakhlebinin girl, fair-brown, composed, a rose-mauve gown."""
    return woman(x, y, s * 1.0, flip, **{**dict(dress="#b27a9c", hair="#7a5232", style="bun"), **k})


def marya_n(x, y, s=1.0, flip=1, **k):
    """Marya Nikitishna: Nadya's quick friend, a brunette with a comical face, a bright yellow-ochre dress."""
    return woman(x, y, s * .94, flip, **{**dict(dress="#c09a3a", hair="#161010", style="bun"), **k})


def lobov(x, y, s=1.0, flip=1, **k):
    """Alexander (Sasha) Lobov: a young man above middle height, thick black unruly hair, bold dark eyes, a smart coat."""
    return man(x, y, s * 1.0, flip, **{**dict(coat="#4e3a3a", hair="#0c0a0a", style="long", wide=.92), **k})


def mavra(x, y, s=1.0, flip=1, **k):
    """Mavra, Velchaninov's old servant woman: stout, a kerchief, a brown dress and white apron."""
    return woman(x, y, s * .96, flip, **{**dict(dress="#6a5a48", hair="#8a7a68", style="scarf", wide=1.2), **k})


def doctor(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#26302e", hair="#6a6a66", style="short", beard=("#7a7a76", 40), wide=1.0), **k})


def servant(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#3a4a6a", hair="#6a5a3a", style="short", wide=.95), **k})


def maid(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .92, flip, **{**dict(dress="#7a5a6a", hair="#5a3a22", style="scarf"), **k})


def stranger(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#4a4a50", hair="#4a3a2a", style="short"), **k})


def lady(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#6a5a7a", hair="#4a3a2a", style="bun"), **k})


# ---------------------------------------------------------------- things and places (from the Rudin kit)
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def specs(x, y, s=1.0, flip=1, hy=-294, hx=17):
    return g(circ(hx, hy, 11, "none", 'stroke="#c8c8d0" stroke-width="3"') + circ(hx + 24, hy - 2, 11, "none", 'stroke="#c8c8d0" stroke-width="3"'), x, y, s, flip)


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def moon(x, y, r=60, o=1):
    return glow(x, y, r * 5, "#f0e6c8", .25) + circ(x, y, r, "#f4ecd0", op(o))


def clouds(seed, n=5, y0=60, y1=260, col="#ffffff", o=.55):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        out += "".join(ell(x + r.uniform(-90, 90), y + r.uniform(-14, 14), r.uniform(70, 150), r.uniform(18, 34), col, op(o)) for _ in range(5))
    return out


def sky(kind="day"):
    return {"day": vgrad(0, 0, W, 600, "#8cb8e0", "#e4eef2"), "grey": vgrad(0, 0, W, 600, "#8a909a", "#c4c8cc"), "dusk": vgrad(0, 0, W, 600, "#6a78b0", "#e8a870", "#f6d890"),
            "dawn": vgrad(0, 0, W, 600, "#b8a8c0", "#f0c8a0", "#f8e8c0"), "night": starsky(11, 60, 600), "storm": vgrad(0, 0, W, 600, "#3a404c", "#7a828c"),
            "noon": vgrad(0, 0, W, 600, "#6aa6dc", "#dcecf4")}[kind]


def ryefield(y0=520, seed=5, col=("#d8b24a", "#b88c30"), waves=True):
    b = vgrad(0, y0, W, H - y0, *col)
    r = R(seed)
    if waves:
        for _ in range(60):
            x, y = r.uniform(-100, W), r.uniform(y0 + 10, H)
            b += path(f"M{x:.0f} {y:.0f} q80 -14 170 0", "none", r.choice(["#e8cc6a", "#a87a28", "#c8a040"]), 4, op(".45"))
    return b


def grass(y0=560, cols=("#6a8a48", "#3e5a30"), seed=4, n=70):
    return vgrad(0, y0, W, H - y0, *cols) + tufts(seed, y0 + 20, H, n, "#8aaa5a")


def pathway(x0=640, x1=1000, y0=560, col="#c8b48a"):
    return path(f"M{x0} {y0} L{x1} {y0} L{x1 + 700} {H} L{x0 - 700} {H} Z", col, e=op(.9))


def thatch_hut(x, y, s=1.0, flip=1, lit=False):
    b = rect(-170, -150, 340, 150, "#cbbf9a") + path("M-210 -140 L-120 -250 L120 -250 L210 -140 Z", "#8a7a44") + path("M-210 -140 L210 -140", "none", "#6a5a30", 10)
    b += rect(-110, -112, 56, 50, "#f0c070" if lit else "#4a4a50") + line(-82, -112, -82, -62, "#cbbf9a", 4) + rect(60, -120, 70, 120, "#5a3e2a") + rect(-170, -20, 340, 24, "#9a8a64")
    return g(b, x, y, s, flip)


def fence(x0, x1, y, col="#6a5236"):
    return "".join(rect(x, y - 70, 10, 70, col) for x in range(x0, x1, 46)) + rect(x0, y - 56, x1 - x0, 8, col) + rect(x0, y - 30, x1 - x0, 8, col)


def manor(x, y, s=1.0, lit=False, wall_="#e8dcc0"):
    b = rect(-300, -160, 600, 160, wall_) + path("M-326 -156 L-250 -250 L250 -250 L326 -156 Z", "#6a4a3a") + rect(-80, -330, 160, 90, wall_) + path("M-104 -326 L0 -386 L104 -326 Z", "#6a4a3a")
    for i, dx in enumerate((-250, -190, -130, 90, 150, 210)):
        b += rect(dx, -126, 34, 66, "#ffc873" if lit else "#4a5060") + line(dx + 17, -126, dx + 17, -60, wall_, 3)
    b += "".join(rect(dx, -160, 14, 160, "#f6f0e0") for dx in (-60, -20, 20, 54)) + rect(-70, -170, 140, 14, "#f6f0e0") + rect(-76, 0, 152, 14, "#cfc6b0")
    b += rect(-32, -90, 64, 90, "#4a3024") + "".join(rect(dx, -312, 36, 52, "#4a5060") for dx in (-60, 24))
    return g(b, x, y, s)


def lawn_house(lit=False, time="day", seed=7):
    b = sky(time) + hill(540, "#7a8a6a", seed, 20) + grass(560, seed=seed) + tree(130, 640, 420, seed=seed + 1) + tree(1470, 660, 460, seed=seed + 2) + manor(800, 640, 1.5, lit)
    b += path("M780 640 L820 640 L1100 H L500 H Z".replace("H", str(H)), "#cdbb90")
    return b


def wallroom(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040", wx=1090, rain_=False):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(wx, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=rain_, seed=seed, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def drawing_room(night=False, seed=3, lit=None):
    lit = night if lit is None else lit
    b = wallroom("#9a8e70", "#8a7e60", lit=lit, night=night, seed=seed, rugcol="#5a2a3c", wx=1160)
    b += g(piano(0, 0, 1.0), 200, 660, 1.0) + sofa(760, 700, 360, "#5a2e34") + lamp(1050, 650, .8, "#e0a04a", halo=night) + g(table(0, 0, 260, 120, "#7a5a3a"), 1000, 690, 1.0)
    return b


def study(night=False, seed=4):
    b = wall("#5a4a3a", "#4e3e2e", "#2e2018", 640) + window(1140, 120, 260, 320, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#3a4a3a", garden=not night)
    b += rect(80, 120, 380, 520, "#3a2616") + "".join(rect(100 + (i % 5) * 70, 140 + (i // 5) * 100, 56, 84, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 3) % 5]) for i in range(20))
    b += g(rect(-220, -20, 440, 22, "#4a2e1c") + rect(-200, 2, 20, 150, "#4a2e1c") + rect(180, 2, 20, 150, "#4a2e1c"), 840, 650, 1.0) + lamp(840, 630, .7, "#3a8a5a", halo=night)
    if night:
        b += glow(840, 520, 600, "#ffc873", .3)
    return b


def terrace_bg(time="day", seed=2):
    b = sky(time) + hill(500, "#7a8a6a", seed, 20) + grass(540, seed=seed) + tree(1420, 640, 480, seed=seed + 3) + tree(180, 620, 400, seed=seed + 4)
    b += rect(0, 640, W, 260, "#cdc4ae") + rect(0, 620, W, 30, "#e0d8c4") + "".join(rect(x, 340, 40, 290, "#f4eedc") + rect(x - 8, 330, 56, 18, "#e0d8c4") for x in (120, 620, 1120, 1480)) + rect(100, 300, 1460, 30, "#e0d8c4")
    return b


def garden_alley(time="day", seed=6, bench=False, moonlit=False):
    b = sky(time) + hill(470, "#5a7a54", seed, 18) + grass(520, ("#5a7a44", "#2e4a28"), seed) + path("M700 520 L900 520 L1300 H L200 H Z".replace("H", str(H)), "#bba982", e=op(.85))
    for i, x in enumerate((60, 260, 420, 1180, 1340, 1520)):
        b += tree(x, 560 + (i % 3) * 120, 360 + (i % 3) * 110, seed=seed + i, leaf=("#3a5a30", "#4a6a38", "#2a4a28"))
    if bench:
        b += rect(1000, 620, 200, 16, "#4a2e1c") + rect(1000, 590, 200, 10, "#4a2e1c") + rect(1010, 636, 10, 50, "#4a2e1c") + rect(1180, 636, 10, 50, "#4a2e1c")
    if moonlit:
        b += rect(0, 0, W, H, "#0a1030", e=op(.5))
    return b


def pond_bg(time="grey", seed=9):
    b = sky(time) + hill(420, "#4a5a4a", seed, 22) + tree(150, 520, 560, seed=seed, leaf=("#2e4a2a", "#3a5a30", "#264022")) + tree(1450, 540, 600, seed=seed + 1, leaf=("#2e4a2a", "#3a5a30", "#264022"))
    b += vgrad(0, 520, W, 220, "#6a7a84", "#3e4e58") + "".join(line(200 + x, 560 + (x * 7) % 130, 330 + x, 560 + (x * 7) % 130, "#aab8c0", 3, op(.4)) for x in range(0, 1300, 160))
    b += path("M0 700 C400 680 1200 680 1600 700 L1600 900 L0 900 Z", "#5a6a40") + rect(0, 690, W, 24, "#6a5a3a") + tufts(seed, 720, 900, 40, "#8aaa5a")
    return b


def carriage_wheel(cx, cy, r, col="#7a5a34"):
    return circ(cx, cy, r, "#17121a") + circ(cx, cy, r - 12, col) + circ(cx, cy, r - 24, "#17121a") + circ(cx, cy, 10, "#17121a") + "".join(line(cx, cy, cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), col, 5) for a in (0, 1, 2, 3, 4, 5))


def tarantass(x, y, s=1.0, flip=1):
    b = rect(-170, -130, 340, 40, "#4a3a2a", 10) + path("M-170 -130 L-150 -230 L120 -230 L170 -130 Z", "#2a2218") + rect(-130, -210, 220, 70, "#d8c8a0", 4)
    b += carriage_wheel(-110, -54, 54) + carriage_wheel(120, -54, 54) + line(170, -110, 250, -80, "#17121a", 10)
    return g(b, x, y, s, flip)


def droshky(x, y, s=1.0, flip=1):
    b = rect(-90, -110, 190, 22, "#3a2a1c", 8) + rect(-80, -140, 70, 36, "#6a4a2a", 6) + carriage_wheel(-60, -50, 46) + carriage_wheel(70, -50, 46) + line(100, -100, 220, -80, "#17121a", 8)
    return g(b, x, y, s, flip)


def stove_hut_in():
    b = wall("#6a5a40", "#5a4a30", "#2a1c12", 640) + rect(40, 160, 420, 480, "#e8e0d0", 8) + ell(250, 360, 100, 80, "#2a1c18") + rect(560, 120, 12, 0, "#000")
    b += rect(1100, 260, 200, 260, "#2a1c12") + rect(1130, 290, 140, 200, "#b88a3a") + circ(1200, 360, 40, "#e8c870") + glow(1200, 400, 220, "#ffc873", .5) + line(1200, 100, 1200, 260, "#2a1c12", 6)
    b += rect(560, 560, 440, 22, "#4a3420") + rect(580, 582, 18, 140, "#4a3420") + rect(960, 582, 18, 140, "#4a3420")
    return b


def hotel_room(rain_=True, lit=True, seed=21):
    b = wallroom("#8a7a60", "#7a6a50", lit=lit, night=True, seed=seed, rugcol="#4a3028", curtain="#4a3a3a", wx=1150, rain_=rain_)
    b += sofa(300, 760, 400, "#4a3a2a") + g(table(0, 0, 400, 150, "#5a4a3a"), 800, 680, 1.0) + lamp(800, 676, .8, "#d89a40")
    b += g(rect(-12, -70, 24, 70, "#2a3a2a", 4) + rect(-8, -92, 16, 28, "#2a3a2a"), 900, 680, 1.0) + g(rect(-12, -70, 24, 70, "#4a2a1a", 4) + rect(-8, -92, 16, 28, "#4a2a1a"), 940, 680, 1.0)
    return b


def post_room(seed=22):
    b = wall("#6e6248", "#5e5238", "#3a2a1c", 640) + window(1060, 140, 260, 300, ("#9aa4ac", "#c8ccc8"), rain=True, seed=seed, curtain=None, garden=False)
    b += rect(120, 560, 540, 24, "#4a3420") + rect(140, 584, 20, 150, "#4a3420") + rect(620, 584, 20, 150, "#4a3420") + g(table(0, 0, 330, 140, "#7a5a3a"), 920, 700, 1.0) + samovar(900, 698, .8)
    b += line(520, 140, 520, 330, "#3a2a1c", 5) + rect(470, 330, 100, 70, "#8a6a3a", 4) + glow(700, 600, 300, "#ffc873", .18)
    return b


def barricade_bg():
    b = vgrad(0, 0, W, 560, "#b8a888", "#e8d8b0", "#f0e4c0") + rect(0, 0, W, 560, "#d8c8a0", e=op(.2))
    for x, w, h, c in ((0, 330, 620, "#8a7a68"), (1240, 360, 640, "#7a6a58")):
        b += rect(x, 0, w, h, c) + "".join(rect(x + 30 + (i % 2) * 140, 40 + (i // 2) * 120, 70, 90, "#3a342e") for i in range(10))
    b += vgrad(0, 640, W, 260, "#6a6258", "#3a342e")
    b += g(rect(-300, -200, 600, 200, "#5a4a3a") + "".join(rect(-280 + (i * 53) % 560, -200 + (i * 31) % 160, 70, 40, ["#7a6a5a", "#4a3a2a", "#8a7a6a"][i % 3]) for i in range(22)), 800, 780, 1.4)
    b += g(path("M-180 -10 L-120 -150 L180 -150 L240 -10 Z", "#2e2a28") + rect(-120, -200, 260, 60, "#38322e"), 600, 640, 1.4)
    b += "".join(path(f"M{x} {y} q30 -40 60 0 q-30 -20 -60 0", "none", "#bdb4a0", 20, op(.28)) for x, y in ((300, 400), (700, 250), (1100, 380)))
    return b


def flag(x, y, s=1.0):
    return g(line(0, 0, 0, -330, "#4a3a2a", 10) + path("M4 -330 C60 -350 100 -300 160 -320 L160 -250 C100 -230 60 -280 4 -260 Z", "#c0222a"), x, y, s)


def lamp_light(x, y):
    return glow(x, y, 380, "#ffc873", .38)


def paper_sheet(x, y, w, h, rot=0, col="#f1ead6"):
    return g(rect(-w / 2, -h / 2, w, h, col, 3) + "".join(line(-w / 2 + 10, -h / 2 + 14 + i * 12, w / 2 - 10 - (i % 3) * 14, -h / 2 + 14 + i * 12, "#8a7a5a", 2) for i in range(int(h / 12) - 1)), x, y, 1, 1, f'transform-origin="{x} {y}"') if False else \
        f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, col, 3) + "".join(line(-w / 2 + 10, -h / 2 + 14 + i * 12, w / 2 - 10 - (i % 3) * 14, -h / 2 + 14 + i * 12, "#8a7a5a", 2) for i in range(int(h / 12) - 1)) + "</g>"


def books(x, y, n=4):
    return "".join(rect(x + i * 34, y - 56 - (i % 2) * 8, 28, 56 + (i % 2) * 8, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a"][i % 4]) for i in range(n))


def embroidery_frame(x, y):
    return ell(x, y, 60, 46, "#e8d8b0", 'stroke="#8a6a3a" stroke-width="6"') + path(f"M{x-30} {y} q15 -30 30 0 q15 30 30 0", "none", "#c04050", 5)


def crowd_light():
    return ""


def spots(seed, n, y0, y1, cols, rmin=3, rmax=8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(rmin, rmax), r.choice(cols), op(f"{r.uniform(.5, 1):.2f}")) for _ in range(n))


