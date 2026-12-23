#!/usr/bin/env python3
"""Shared drawing helpers for the illustrations of The Gambler (1600x900, flat-colour figures, like The Garnet Bracelet): the people (always the same look),
roulette things (table, wheel, chips, rake), the gaming hall, hotel rooms, avenue and park. Built on artlib.py (copied from The Garnet Bracelet).
Every function returns SVG text; (x, y) is where the feet / floor / base is; s = scale; flip = -1 turns the figure to the left."""
import math
import artlib
from artlib import *

# ---------------------------------------------------------------- the people (same everywhere)
def alexei(x, y, s=1.0, flip=1, **k):
    """Alexei Ivanovich, 25, slim, pale, dark-brown hair, dark olive frock coat, light waistcoat; the narrator."""
    k.setdefault("coat", "#3a4236")
    k.setdefault("trousers", "#2a2a30")
    return man(x, y, s, flip, hair="#2a1c14", style="short", wide=.9, tall=1.03, **k)


def general(x, y, s=1.0, flip=1, **k):
    """The General (Zagoryansky), 55, stout, bald crown, grey whiskers and moustache, dark blue frock coat, gold watch-chain."""
    k.setdefault("coat", "#2a3054")
    k.setdefault("chain", True)
    return man(x, y, s, flip, hair="#bdb8b0", style="bald", beard=("#bdb8b0", 26), moust="#bdb8b0", wide=1.36, tall=.97, **k)


def polina(x, y, s=1.0, flip=1, **k):
    """Polina Alexandrovna, 22, slender, pale, dark hair in a bun, proud; a dark green-grey dress."""
    k.setdefault("dress", "#4c5a58")
    return woman(x, y, s * 1.0, flip, hair="#1c1418", style="bun", wide=.9, **k)


def astley(x, y, s=1.0, flip=1, **k):
    """Mr. Astley, tall lanky Englishman, fair hair, ginger side-whiskers, light grey-tan suit."""
    k.setdefault("coat", "#8a8472")
    k.setdefault("trousers", "#6a6658")
    return man(x, y, s, flip, hair="#d8b070", style="short", beard=("#c88a50", 14), wide=.8, tall=1.1, **k)


def blanche(x, y, s=1.0, flip=1, **k):
    """Mademoiselle Blanche de Cominges, a showy Parisian beauty, black hair in a bun, crimson dress."""
    k.setdefault("dress", "#b3243a")
    return woman(x, y, s * .97, flip, hair="#16101a", style="bun", wide=1.12, **k)


def mme_cominges(x, y, s=1.0, flip=1, **k):
    """Blanche's mother, stout, grey hair, black lace dress."""
    k.setdefault("dress", "#2a2430")
    return woman(x, y, s * .95, flip, hair="#9a9a9a", style="bun", wide=1.4, **k)


def desgrieux(x, y, s=1.0, flip=1, **k):
    """Des Grieux, the French 'marquis', 40, neat, black pointed beard and moustache, lilac-grey frock coat."""
    k.setdefault("coat", "#58546a")
    return man(x, y, s, flip, hair="#1c1410", style="short", beard=("#1c1410", 22), moust="#1c1410", wide=.95, **k)


def potapych(x, y, s=1.0, flip=1, **k):
    """Potapych, Babushka's old manservant: white hair and beard, long brown coat."""
    k.setdefault("coat", "#5a4630")
    k.setdefault("trousers", "#3a2e22")
    return man(x, y, s, flip, hair="#d8d4cc", style="short", beard=("#d8d4cc", 40), wide=1.0, tall=.97, **k)


def marfa(x, y, s=1.0, flip=1, **k):
    """Marfa, Babushka's village maid: kerchief, brown-red dress."""
    k.setdefault("dress", "#7a4a3a")
    return woman(x, y, s * .95, flip, hair="#a0603a", style="scarf", wide=1.1, **k)


def baron(x, y, s=1.0, flip=1, **k):
    """Baron Wurmerhelm: short, stocky, red-faced Prussian, big moustache, dark coat, stick."""
    k.setdefault("coat", "#34344a")
    return man(x, y, s, flip, hair="#7a6048", style="short", moust="#7a6048", wide=1.25, tall=.92, **k)


def baroness(x, y, s=1.0, flip=1, **k):
    """Baroness Wurmerhelm: very wide pale-grey silk dress, flowers on her hat."""
    k.setdefault("dress", "#a9acb8")
    return woman(x, y, s * .98, flip, hair="#6a4a30", style="bun", wide=1.8, **k)


def croupier(x, y, s=1.0, flip=1, **k):
    """A croupier: black coat, white shirt, neat moustache."""
    k.setdefault("coat", "#1a1a22")
    k.setdefault("trousers", "#14141a")
    return man(x, y, s, flip, hair="#2a2018", style="short", moust="#2a2018", wide=.95, **k)


def waiter(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1a1a22")
    return man(x, y, s, flip, hair="#4a3a2a", style="short", wide=.9, apron=True, **k)


def gambler(x, y, s=1.0, flip=1, coat="#4a3a30", hair="#3a2a20", **k):
    return man(x, y, s, flip, coat=coat, hair=hair, style="short", moust=hair, wide=1.0, **k)


def pole(x, y, s=1.0, flip=1, **k):
    """The little Pole, shabby, thin, dark hair, long moustache, worn brown coat."""
    k.setdefault("coat", "#5a4a3a")
    return man(x, y, s, flip, hair="#2a2018", style="short", moust="#2a2018", wide=.85, tall=.92, **k)


def prince(x, y, s=1.0, flip=1, **k):
    """The little Russian prince: small, fair, light coat."""
    k.setdefault("coat", "#7a7a96")
    return man(x, y, s * .9, flip, hair="#d8c08a", style="short", wide=.85, tall=.9, **k)


def porter(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a3a2a")
    return man(x, y, s, flip, hair="#2a2018", style="short", moust="#2a2018", wide=1.1, **k)


def nadya(x, y, s=1.0, flip=1, **k):
    return child(x, y, s, flip, col="#c88aa0", hair="#d8b070", **k)


def misha(x, y, s=1.0, flip=1, **k):
    return child(x, y, s, flip, col="#4a6aa0", hair="#8a6a40", **k)


def babushka_seated(x, y, s=1.0, flip=1, **k):
    """Antonida Vasilyevna 'Babushka', 75, tiny and fierce: black dress, white cap and lace, a stick across her knees. Seated (use in babushka_chair)."""
    k.setdefault("dress", "#1e1a24")
    k.setdefault("collar", "#f1ece0")
    return woman(x, y, s * .88, flip, hair="#e4e0d8", style="bun", sit=True, wide=.8, **k)


def babushka_chair(x, y, s=1.0, flip=1, carried=True, **k):
    """Babushka in her wheeled chair (a basket-chair on a frame with two long poles, carried by porters or pushed): (x, y) = the ground under the chair; chair ~ 260 wide."""
    b = rect(-150, -150, 260, 18, "#6a4a2a", 6) + rect(-156, -300, 22, 160, "#6a4a2a", 8) + rect(-150, -300, 120, 18, "#6a4a2a", 6) + rect(100, -210, 14, 70, "#6a4a2a", 5)
    b += circ(-90, -50, 54, "#17121a") + circ(-90, -50, 42, "#8a6a3a") + circ(-90, -50, 8, "#17121a") + circ(70, -34, 34, "#17121a") + circ(70, -34, 25, "#8a6a3a")
    b += "".join(line(-90, -50, -90 + 42 * math.cos(a), -50 + 42 * math.sin(a), "#17121a", 3) for a in (0, 1, 2, 3, 4, 5))
    b += babushka_seated(-24, -56, 1.0, 1, **k)
    if carried:
        b += line(-176, -160, 150, -160, "#3a2a1c", 9) + line(-176, -138, 150, -138, "#3a2a1c", 9)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- roulette things
def wheel(x, y, r=120, s=1.0):
    """The roulette wheel seen from above; (x, y) centre."""
    b = circ(0, 0, r, "#3a2412") + circ(0, 0, r * .9, "#1a1a1e")
    for i in range(37):
        a = i * 2 * math.pi / 37
        col = "#2a8a4a" if i == 0 else ("#c8283a" if i % 2 else "#14141a")
        b += path(f"M{r*.5*math.cos(a):.0f} {r*.5*math.sin(a):.0f} L{r*.86*math.cos(a):.0f} {r*.86*math.sin(a):.0f} L{r*.86*math.cos(a+.17):.0f} {r*.86*math.sin(a+.17):.0f} L{r*.5*math.cos(a+.17):.0f} {r*.5*math.sin(a+.17):.0f} Z", col)
    b += circ(0, 0, r * .48, "#c8a050") + circ(0, 0, r * .3, "#8a6a30") + circ(0, 0, r * .08, "#f0d890") + circ(r * .66, -r * .2, 6, "#f4f0e4")
    return g(b, x, y, s)


def chips(x, y, n=5, s=1.0, cols=("#c8a050", "#c8283a", "#2a2a30", "#f1ece0")):
    """A stack of gold coins / chips (friedrichs d'or): (x, y) base."""
    b = ""
    for i in range(n):
        b += ell(0, -i * 7, 20, 7, cols[i % len(cols)]) + ell(0, -i * 7 - 3, 20, 6, "#e8c868" if i % 2 == 0 else cols[i % len(cols)])
    return g(b, x, y, s)


def gold_coins(x, y, s=1.0, n=3):
    b = "".join(ell(i * 16 - 16, 0 - (i % 2) * 6, 18, 7, "#d8b040") + ell(i * 16 - 16, -3 - (i % 2) * 6, 18, 6, "#f0d870") for i in range(n))
    return g(b, x, y, s)


def banknotes(x, y, s=1.0, rot=0):
    return g(rect(-40, -16, 80, 32, "#d8d4a8", 3) + rect(-34, -10, 68, 20, "none", 0, 'stroke="#8a8a60" stroke-width="2"') + circ(0, 0, 8, "#a0a070"), x, y, s, 1)


def rake(x, y, s=1.0, flip=1):
    """The croupier's rake: long handle with a flat head."""
    return g(line(0, 0, 220, -30, "#6a4a2a", 8) + rect(-20, -8, 20, 60, "#8a6a3a", 3), x, y, s, flip)


def gaming_table(x, y, w=900, h=120, cloth="#1f6a3e"):
    """A long roulette table in perspective: (x, y) = the middle of the front edge of the cloth; green cloth, numbered grid, gold edge, wheel not included."""
    b = path(f"M{x-w*.46:.0f} {y-h} L{x+w*.46:.0f} {y-h} L{x+w/2:.0f} {y} L{x-w/2:.0f} {y} Z", cloth) + path(f"M{x-w/2:.0f} {y} L{x+w/2:.0f} {y} L{x+w/2:.0f} {y+24} L{x-w/2:.0f} {y+24} Z", "#4a2e1c")
    for i in range(13):
        t = i / 12
        xa, xb = x - w * .44 + t * w * .88, x - w / 2 + t * w
        b += line(xa, y - h + 8, xb, y - 8, "#e8e0c8", 2, op(.55))
    for j in range(1, 4):
        yy = y - h + j * h / 4
        b += line(x - w * (.46 - .02 * j / 4 * 0) , yy, x + w * .46, yy, "#e8e0c8", 2, op(.45))
    b += path(f"M{x-w*.46:.0f} {y-h} L{x+w*.46:.0f} {y-h} L{x+w/2:.0f} {y} L{x-w/2:.0f} {y} Z", "none", "#c8a050", 5)
    return b


def chandelier(x, y, s=1.0):
    b = line(0, -400, 0, -90, "#c8a050", 5) + path("M-110 -50 C-90 -90 90 -90 110 -50 L100 -34 L-100 -34 Z", "#c8a050") + "".join(circ(dx, -16, 7, "#fff0b8") + rect(dx - 3, -48, 6, 14, "#f4efe2") for dx in (-90, -45, 0, 45, 90))
    return glow(x, y - 20 * s, 300 * s, "#ffd890", .5) + g(b, x, y, s)


def gas_lamp(x, y, s=1.0):
    return glow(x, y - 250 * s, 220 * s, "#ffd890", .5) + g(rect(-5, -230, 10, 230, "#2a2a30") + rect(-18, -272, 36, 44, "#f4e0a0", 4) + path("M-24 -272 L0 -300 L24 -272 Z", "#2a2a30"), x, y, s)


def column(x, y, h, w=46, col="#e8e0cc"):
    return rect(x - w / 2, y - h, w, h, col) + rect(x - w / 2 - 8, y - h, w + 16, 16, "#cfc6ae") + rect(x - w / 2 - 8, y - 14, w + 16, 14, "#cfc6ae") + "".join(line(x + d, y - h + 16, x + d, y - 14, "#b8ae96", 2) for d in (-w * .25, 0, w * .25))


# ---------------------------------------------------------------- places
def hall(night=True, seed=1, crowd=True):
    """The gaming hall of the Kursaal: tall walls with gilded panels, a parquet floor, chandeliers; people in the back. Floor line at y=640."""
    b = rect(0, 0, W, 640, "#6a2a30") + "".join(rect(x, 40, 120, 560, "#7a343a", 4) + rect(x + 10, 50, 100, 540, "none", 0, f'stroke="{GOLD}" stroke-width="3" opacity=".55"') for x in range(40, W, 180))
    b += rect(0, 560, W, 80, "#00000030") + vgrad(0, 640, W, H - 640, "#6a4a2a", "#2a1a0e")
    b += "".join(line(800 + (x - 800) * .5, 640, x, H, "#000", 3, op(.28)) for x in range(-600, 2300, 150))
    b += chandelier(400, 120, 1.0) + chandelier(1200, 120, 1.0) + glow(800, 380, 700, "#ffc873", .25)
    if crowd:
        r = R(seed + 40)
        for i in range(9):
            x = 80 + i * 180 + r.uniform(-30, 30)
            b += (gambler(x, 640 + r.uniform(-4, 6), .9 + r.uniform(0, .15), r.choice([1, -1]), coat=r.choice(["#3a3036", "#2a2a38", "#4a3a2a", "#2a3a38"]), hair=r.choice(["#2a1c14", "#6a5a4a", "#cfc9c0"]))
                  if i % 3 else woman(x, 640, .9, r.choice([1, -1]), dress=r.choice(["#6a3a5a", "#3a5a6a", "#7a5a3a", "#5a3a4a"]), hair=r.choice(["#2a1c14", "#8a5a30", "#d8b070"]), wide=1.2))
    return b


def street_bg(sky=("#9ab0c8", "#e8dcc0"), ground="#b8a47a", horizon=520):
    return vgrad(0, 0, W, horizon, *sky) + rect(0, horizon, W, H - horizon, ground) + vgrad(0, horizon, W, H - horizon, ground, "#6a5a3a")


def avenue(horizon=480, autumn=False, seed=7):
    """A chestnut avenue running into the distance, a gravel path in the middle, trees on both sides, a stripe of sky."""
    leaf = ("#c8982c", "#d8b040", "#9a6a2a") if autumn else ("#3f6a34", "#4e8040", "#33582c")
    b = vgrad(0, 0, W, horizon, "#9ab8d0", "#e8e4d0") + rect(0, horizon, W, H - horizon, "#5a7a3a") + vgrad(0, horizon, W, H - horizon, "#6a8a44", "#3e5a28")
    b += path(f"M700 {horizon} L900 {horizon} L1500 {H} L100 {H} Z", "#c8b48a")
    for i, (xl, base, hh) in enumerate(((560, 520, 150), (420, 560, 230), (260, 640, 360), (60, 790, 540))):
        b += tree(xl, base, hh, seed=seed + i, leaf=leaf) + tree(W - xl, base, hh, seed=seed + 10 + i, leaf=leaf)
    return b


def hotel_room(wall_col="#8a8460", stripe="#7c7656", night=False, lit=False, window_on=True, rugcol="#5a2a3c", curtain="#6a3040"):
    """A hotel room: papered wall, window (right), pictures, rug, floor. Floor line y=640."""
    b = wall(wall_col, stripe, "#3a251c", 640)
    if window_on:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def stairs_hall(night=False):
    """The wide hotel staircase seen from the foot: marble steps rising to a landing, red carpet, balustrade, a high window."""
    b = rect(0, 0, W, H, "#cfc6ae") + vgrad(0, 0, W, 520, "#e4dcc8", "#bdb298")
    b += "".join(column(x, 640, 560, 60) for x in (120, 1480))
    for i in range(9):
        y = 860 - i * 54
        b += rect(300 + i * 20, y, 1000 - i * 40, 54, "#e8e0cc" if i % 2 else "#d8cfb6") + rect(420 + i * 18, y, 760 - i * 36, 54, "#8a1c2a" if i % 2 else "#a02838")
    b += rect(180, 360, 1240, 14, "#4a2e1c") + "".join(rect(210 + k * 70, 374, 12, 120, "#4a2e1c") for k in range(18))
    return b


def sign_text(x, y, text, size=40, col=None, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="Lora, Georgia, serif" font-size="{size}" text-anchor="{anchor}" fill="{col or CREAM}">{text}</text>'


# ---------------------------------------------------------------- registry helper
PICS = {}


def pic(name):
    """Decorator: registers a picture function under its file name."""
    def deco(fn):
        PICS[name] = fn
        return fn
    return deco


def render_all(names=None, outdir="art"):
    import os
    os.makedirs(outdir, exist_ok=True)
    for n, fn in PICS.items():
        if names and n not in names:
            continue
        artlib._ids[0] = 0
        open(f"{outdir}/{n}.svg", "w").write(svg(fn()))
