#!/usr/bin/env python3
"""Recurring cast of War and Peace, drawn with artlib: use these (never re-invent them) so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.3-2.2 for a main figure in a 1600x900 picture); flip=-1 faces left;
k = the artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...). One-off people: build them from artlib man()/woman()/child().
Head of a standing man (local coords, before s): centre (6, -302*tall); a woman's head: (5, -290)."""
from artlib import *

WHITE, GREEN, FRBLUE, GREYC = "#efeadc", "#41593a", "#2b3a68", "#7c7870"

# ---- little overlays (drawn in the figure's own coordinates, so they scale/flip with it)
def _hx(tall=1.0): return 6, -302 * tall
def _man(x, y, s, flip, over="", **k):
    return g(man(0, 0, 1, 1, **k) + over, x, y, s, flip)
def _woman(x, y, s, flip, over="", **k):
    return g(woman(0, 0, 1, 1, **k) + over, x, y, s, flip)
def _eps(tall=1.0, col=GOLD, ww=40):            # epaulettes
    y = -254 * tall
    return ell(-ww * .78, y, 15, 6, col) + ell(ww * .85, y + 2, 15, 6, col)
def _braid(n=4, tall=1.0, col=GOLD, ww=40):    # hussar braid across the chest
    y0 = -230 * tall
    return "".join(line(-ww * .4, y0 + i * 20, ww * .6, y0 + i * 20, col, 4) for i in range(n))
def _cap(col, band, tall=1.0, h=40):           # forage cap
    hx, hy = _hx(tall)
    return path(f"M{hx-26} {hy-12} C{hx-30} {hy-h} {hx+20} {hy-h-6} {hx+30} {hy-12} Z", col) + path(f"M{hx-26} {hy-12} L{hx+30} {hy-12}", "none", band, 8)
def _shako(col, tall=1.0, plume=None):         # tall military hat
    hx, hy = _hx(tall)
    b = rect(hx - 22, hy - 76, 44, 58, col, 4) + rect(hx - 22, hy - 24, 52, 8, "#141214")
    if plume: b += ell(hx, hy - 82, 8, 16, plume)
    return b
def _spectacles(tall=1.0):
    hx, hy = _hx(tall)
    return circ(hx + 11, hy - 4, 8.5, "none", f'stroke="#2a2018" stroke-width="2.4"') + line(hx + 2, hy - 4, hx - 20, hy - 6, "#2a2018", 2.4)
def _curls(col, tall=1.0, n=7):
    hx, hy = _hx(tall)
    return "".join(circ(hx - 24 + i * 7.5, hy - 28 - (3 if i % 2 else 0), 8, col) for i in range(n)) + circ(hx - 26, hy - 4, 8, col) + circ(hx - 28, hy + 8, 7, col)
def _whiskers(col, tall=1.0):
    hx, hy = _hx(tall)
    return path(f"M{hx-2} {hy-6} C{hx+4} {hy+10} {hx+4} {hy+22} {hx+8} {hy+26} L{hx+4} {hy+10} Z", col)
def _crossbelts(tall=1.0, col=WHITE):
    return line(-26, -258 * tall, 28, -176 * tall, col, 8) + line(28, -258 * tall, -22, -176 * tall, col, 8)

# ============================================================ the Rostovs, Bolkonskys, Bezukhovs
def pierre(x, y, s=1.0, flip=1, **k):        # Pierre Bezukhov: huge, stout, short-sighted (spectacles), curly dark hair, a brown coat, a white cravat
    k.setdefault("coat", "#6a4a30")
    return _man(x, y, s * 1.08, flip, _curls("#2a1c14") + _spectacles(), hair="#2a1c14", style="short", wide=1.4, **k)

def andrei(x, y, s=1.0, flip=1, **k):        # Prince Andrei Bolkonsky: slim, tall, dark hair, a dry handsome face, the Russian officer's green coat with gold epaulettes
    k.setdefault("coat", "#3a5638")
    k.setdefault("trousers", "#e8e4d8")
    return _man(x, y, s * 1.03, flip, _eps(1.03), hair="#2a2018", style="short", wide=.88, tall=1.03, **k)

def natasha(x, y, s=1.0, flip=1, girl=False, **k):    # Natasha Rostova: dark hair, black eyes, quick; a white or rose dress; girl=True for the 13-year-old (smaller, loose hair)
    k.setdefault("dress", "#eadcd8")
    if girl: s *= .8
    return woman(x, y, s * .96, flip, hair="#241618", style="long", wide=.9, **k)

def natasha_wife(x, y, s=1.0, flip=1, **k):  # Natasha as Pierre's wife, 28: fuller, hair pinned up, a plain dark-rose house dress with a shawl
    k.setdefault("dress", "#7a5660")
    shawl = path("M-26 -250 C-8 -262 22 -262 32 -246 L10 -196 Z", "#b89a78")
    return _woman(x, y, s * .98, flip, shawl, hair="#241618", style="bun", wide=1.08, **k)

def nikolai(x, y, s=1.0, flip=1, **k):       # Nikolai Rostov, hussar: curly dark-brown hair, open face, a dark-blue dolman with gold braid, red breeches
    k.setdefault("coat", "#2f3f6e")
    k.setdefault("trousers", "#a8363a")
    return _man(x, y, s, flip, _braid(4) + _curls("#4a2c1c", n=5), hair="#4a2c1c", style="short", wide=.98, **k)

def marya(x, y, s=1.0, flip=1, **k):         # Princess Marya Bolkonskaya: plain, thin, heavy dark luminous eyes, hair in a plain knot, a dark grey-blue dress, a small cross
    k.setdefault("dress", "#3c4054")
    hx = 5; hy = -290
    eyes = ell(hx + 12, hy - 4, 8, 5.5, "#14101a", op(".55")) + circ(hx + 12, hy - 4, 3.4, "#14101a") + path(f"M{hx-6} {-244} L{hx+4} {-230}", "none", GOLD, 3)
    return _woman(x, y, s * .93, flip, eyes, hair="#241a20", style="bun", wide=.84, **k)

def sonya(x, y, s=1.0, flip=1, **k):         # Sonya, the Rostovs' ward: slender, black plaits, a modest sage-green dress
    k.setdefault("dress", "#6c8a74")
    return woman(x, y, s * .92, flip, hair="#16121a", style="bun", wide=.86, **k)

def count_rostov(x, y, s=1.0, flip=1, **k):  # Count Ilya Rostov: stout, genial, grey hair and side-whiskers, a plum-brown coat
    k.setdefault("coat", "#5e3a3c")
    return _man(x, y, s * .98, flip, _whiskers("#bcb8b0"), hair="#bcb8b0", style="short", wide=1.25, **k)

def countess_rostov(x, y, s=1.0, flip=1, **k):   # the Countess, 45: tired, handsome, dark hair under a white lace cap, a dark plum gown
    k.setdefault("dress", "#5a3c52")
    hx, hy = 5, -290
    capw = path(f"M{hx-26} {hy-6} C{hx-32} {hy-44} {hx+22} {hy-48} {hx+28} {hy-14} C{hx+6} {hy-22} {hx-10} {hy-14} {hx-14} {hy+8} Z", "#f3eee2")
    return _woman(x, y, s * .98, flip, capw, hair="#3a2a2c", style="bun", wide=1.12, **k)

def petya(x, y, s=1.0, flip=1, **k):         # Petya Rostov, 15 (a boy): small, round-faced, curly brown hair, a short light-blue jacket
    k.setdefault("coat", "#4a6a8a")
    k.setdefault("trousers", "#d8d4c8")
    return _man(x, y, s * .72, flip, _curls("#6a4630", n=5), hair="#6a4630", style="short", wide=.9, **k)

def old_bolkonsky(x, y, s=1.0, flip=1, **k): # Old Prince Nikolai Bolkonsky: small, dry, erect, powdered white hair, a quilted dressing gown, sharp brows
    k.setdefault("coat", "#5c4a6a")
    brow = line(*(_hx()[0] + 4, _hx()[1] - 14, _hx()[0] + 24, _hx()[1] - 11), "#d8d4cc", 4)
    sash = line(-34, -150, 36, -140, "#2a2230", 7)
    return _man(x, y, s * .92, flip, sash + brow, hair="#ece8e0", style="short", wide=.92, **k)

# ============================================================ society, court, command
def helene(x, y, s=1.0, flip=1, **k):        # Helene Kuragina: statuesque, dark hair, bare shoulders, a white gown, pearls
    k.setdefault("dress", "#f1ede4")
    sh = -252
    over = ell(2, sh + 12, 27, 11, SKIN) + path(f"M-12 {sh+8} Q6 {sh+30} 24 {sh+6}", "none", "#fffaf0", 4)
    return _woman(x, y, s * 1.06, flip, over, hair="#241816", style="bun", wide=1.0, **k)

def anatole(x, y, s=1.0, flip=1, **k):       # Anatole Kuragin: tall, strikingly handsome, curly chestnut hair, a white Chevalier-Guard coat with gold collar
    k.setdefault("coat", "#ebe6d8")
    k.setdefault("trousers", "#ddd8cc")
    return _man(x, y, s * 1.04, flip, _eps(1.06) + _curls("#6a4428", 1.06, 6), hair="#6a4428", style="short", wide=.94, tall=1.06, **k)

def prince_vasili(x, y, s=1.0, flip=1, **k): # Prince Vasili Kuragin, 50s: smooth, bald on top, courtly, an embroidered court coat with a star
    k.setdefault("coat", "#2a3552")
    star = circ(16, -214, 11, GOLD) + circ(16, -214, 5, "#e8e0c0")
    return _man(x, y, s, flip, star, hair="#8a8478", style="bald", wide=1.02, **k)

def anna_pavlovna(x, y, s=1.0, flip=1, **k): # Anna Pavlovna Scherer, 40, maid of honour: fair hair done high, a mauve silk gown, a fixed smile
    k.setdefault("dress", "#8a6c98")
    return woman(x, y, s * .96, flip, hair="#c8a468", style="bun", wide=1.0, **k)

def dolokhov(x, y, s=1.0, flip=1, **k):      # Dolokhov: medium height, slender, curly light hair, cold pale-blue eyes, a plain officer's dark-green coat
    k.setdefault("coat", "#34483a")
    return _man(x, y, s * .97, flip, _curls("#c8aa72", n=5), hair="#c8aa72", style="short", wide=.88, **k)

def denisov(x, y, s=1.0, flip=1, **k):       # Vasily Denisov, hussar: short, black curly hair, a big black moustache, a dark-green dolman with braid, red breeches
    k.setdefault("coat", "#2f4a46")
    k.setdefault("trousers", "#a8363a")
    return _man(x, y, s * .94, flip, _braid(4) + _curls("#14101a", n=6), hair="#14101a", style="short", moust="#14101a", wide=1.0, **k)

def kutuzov(x, y, s=1.0, flip=1, **k):       # Kutuzov: old, stout, heavy, a white forage cap, one eye (black patch), a plain grey greatcoat
    k.setdefault("coat", "#84807a")
    hx, hy = _hx()
    patch = circ(hx + 12, hy - 4, 7, "#14101a") + line(hx + 6, hy - 6, hx - 20, hy - 14, "#14101a", 2.4)
    return _man(x, y, s * .98, flip, patch + _cap("#efeade", "#c8c0b0", h=42), hair="#d8d4cc", style="short", wide=1.34, **k)

def napoleon(x, y, s=1.0, flip=1, **k):      # Napoleon: short, plump, a grey greatcoat, white breeches, a black bicorne hat worn sideways
    k.setdefault("coat", "#7a7a80")
    k.setdefault("trousers", "#e2ded2")
    hx, hy = _hx(.9)
    hat = path(f"M{hx-44} {hy-14} Q{hx} {hy-74} {hx+44} {hy-14} Q{hx} {hy-34} {hx-44} {hy-14} Z", "#16141a") + circ(hx + 30, hy - 26, 4, "#c8b060")
    return _man(x, y, s * .84, flip, hat, hair="#3a2c22", style="short", wide=1.22, tall=.9, **k)

def alexander(x, y, s=1.0, flip=1, **k):     # Emperor Alexander I, young, fair curls and side-whiskers, a green uniform, white breeches, a blue sash, a plumed bicorne
    k.setdefault("coat", "#3c5a3c")
    k.setdefault("trousers", "#f0ece2")
    hx, hy = _hx()
    sash = line(-30, -252, 32, -170, "#4a6aa8", 9)
    hat = path(f"M{hx-40} {hy-14} Q{hx} {hy-66} {hx+40} {hy-14} Q{hx} {hy-32} {hx-40} {hy-14} Z", "#16141a") + path(f"M{hx-30} {hy-34} Q{hx} {hy-70} {hx+32} {hy-36}", "none", "#f0ece2", 6)
    return _man(x, y, s * 1.01, flip, sash + _eps() + _whiskers("#c8a468") + hat, hair="#c8a468", style="short", wide=.96, **k)

def bagration(x, y, s=1.0, flip=1, **k):     # Prince Bagration: short, swarthy, a big hooked nose, dark hair, a green general's coat with a star and epaulettes
    k.setdefault("coat", "#3a5236")
    k.setdefault("trousers", "#e0dccf")
    star = circ(18, -214, 10, GOLD) + circ(18, -214, 4.5, "#b8382c")
    return _man(x, y, s * .93, flip, _eps() + star, hair="#1c161a", style="short", wide=1.0, **k)

def tushin(x, y, s=1.0, flip=1, **k):        # Captain Tushin, artillery: small, stooping, untidy hair, a big kind forehead, a worn green coat, no cap
    k.setdefault("coat", "#4a5a40")
    return man(x, y, s * .8, flip, hair="#5a4632", style="short", wide=.92, tilt=4, **k)

def karataev(x, y, s=1.0, flip=1, **k):      # Platon Karataev: round, soft, a small grey beard, a worn grey coat, a rope belt, a round cap
    k.setdefault("coat", "#7c786c")
    belt = line(-44, -150, 46, -146, "#b8a070", 8)
    return _man(x, y, s * .86, flip, belt + _cap("#6a645a", "#5a554c", h=34), hair="#9a968c", style="short", beard=("#9a968c", 34), wide=1.26, **k)

# ============================================================ helpers: soldiers, peasants, cossacks, hussars
def soldier_ru(x, y, s=1.0, flip=1, **k):    # a Russian infantryman: green coat, white crossbelts, grey-brown trousers, a dark forage cap with a red band
    k.setdefault("coat", "#4a5e3a")
    k.setdefault("trousers", "#6c6a60")
    return _man(x, y, s, flip, _crossbelts() + _cap("#2c2a2c", "#a8363a"), hair="#5a4632", style="short", moust=k.pop("moust", "#5a4632"), wide=1.0, **k)

def soldier_fr(x, y, s=1.0, flip=1, **k):    # a French infantryman: dark-blue coat, white crossbelts, white-grey trousers, a black shako with a red plume
    k.setdefault("coat", "#2a3a68")
    k.setdefault("trousers", "#d8d4c8")
    return _man(x, y, s, flip, _crossbelts() + _shako("#1a181c", plume="#b8382c"), hair="#3a2c22", style="short", moust=k.pop("moust", "#3a2c22"), wide=1.0, **k)

def peasant(x, y, s=1.0, flip=1, **k):       # a muzhik: grey-brown zipun, rope belt, beard
    k.setdefault("coat", "#6a6050")
    return _man(x, y, s, flip, line(-42, -150, 44, -146, "#b8a070", 7), hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.02, **k)

def cossack(x, y, s=1.0, flip=1, **k):       # a Cossack: dark-blue coat, wide trousers with a red stripe, a tall black fur hat, a beard
    k.setdefault("coat", "#2c3a58")
    k.setdefault("trousers", "#2c3a58")
    hx, hy = _hx()
    hat = ell(hx, hy - 38, 30, 24, "#241e1c") + ell(hx + 4, hy - 56, 12, 5, "#a8363a")
    stripe = line(-18, -140, -22, -12, "#a8363a", 4) + line(18, -140, 24, -12, "#a8363a", 4)
    return _man(x, y, s, flip, stripe + hat, hair="#241e1c", style="short", beard=("#241e1c", 40), wide=1.0, **k)

def hussar(x, y, s=1.0, flip=1, **k):        # a hussar (Pavlograd type): dark-blue dolman with gold braid, red breeches, a tall black shako with a white plume
    k.setdefault("coat", "#2f3f6e")
    k.setdefault("trousers", "#a8363a")
    return _man(x, y, s, flip, _braid(5) + _shako("#1c181e", plume="#efeadc"), hair="#3a2a20", style="short", moust="#3a2a20", wide=.96, **k)
