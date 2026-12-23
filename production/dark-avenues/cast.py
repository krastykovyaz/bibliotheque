"""The people of the Belkin Tales, drawn the same way everywhere (flat colour, after the helpers of artlib.py), and a few shared backdrops."""
import math
from props import *

# ---- the tellers and the neighbour
def neighbour(x, y, s=1.0, flip=1, **k):          # the old friend of Belkin: grey whiskers, bottle-green coat
    k.setdefault("coat", "#3a5a44")
    return man(x, y, s, flip, hair=GREY, style="bald", beard=(GREY, 22), wide=1.1, **k)
def belkin(x, y, s=1.0, flip=1, **k):             # Ivan Petrovich: young, thin, fair, a loose brown coat
    k.setdefault("coat", "#7a6048")
    return man(x, y, s, flip, hair="#c8a870", style="short", wide=.85, **k)
def bailiff(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a36")
    return man(x, y, s, flip, hair="#4a3020", style="short", beard=("#4a3020", 30), wide=1.1, **k)
def housekeeper(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a5a7a")
    return woman(x, y, s, flip, hair="#bdb6b0", style="scarf", wide=1.2, **k)
def officer(x, y, s=1.0, flip=1, **k):            # the young narrator of The Shot: army blue coat, red collar
    k.setdefault("coat", "#2f4468")
    return man(x, y, s, flip, hair="#6a4a2a", style="short", moust="#6a4a2a", wide=.95, **k)
def silvio(x, y, s=1.0, flip=1, **k):             # tall, dark, black frock coat, black moustache
    k.setdefault("coat", "#17151c")
    return man(x, y, s, flip, hair=DARK, style="short", moust=DARK, tall=1.1, wide=.9, shirt="#d8d2c4", **k)
def rival(x, y, s=1.0, flip=1, **k):              # the young rich hussar, fair, in a pale uniform
    k.setdefault("coat", "#8a3a44")
    return man(x, y, s, flip, hair="#d8b868", style="short", wide=.95, **k)
def count(x, y, s=1.0, flip=1, **k):              # the Count, thirty-two, handsome, bottle-green coat
    k.setdefault("coat", "#2a4a3a")
    return man(x, y, s, flip, hair="#6a3a22", style="short", wide=1.0, shirt="#f4efe2", **k)
def countess(x, y, s=1.0, flip=1, dress="#d9d2e8", **k):
    return woman(x, y, s, flip, dress=dress, hair="#7a4a2a", style="bun", **k)
# ---- The Blizzard
def masha(x, y, s=1.0, flip=1, dress="#e6e0ec", **k):    # slender, pale, seventeen
    return woman(x, y, s, flip, dress=dress, hair="#8a6a3a", style="long", **k)
def vladimir(x, y, s=1.0, flip=1, **k):                 # the poor ensign: a plain green army coat, dark hair
    k.setdefault("coat", "#3a4a3a")
    return man(x, y, s, flip, hair="#2a1c18", style="short", moust="#2a1c18", wide=.9, **k)
def gavrila(x, y, s=1.0, flip=1, **k):                  # the hospitable old squire, stout, white hair, a nightcap in the morning
    k.setdefault("coat", "#6a4a3a")
    return man(x, y, s, flip, hair="#ddd8d0", style="short", wide=1.35, tall=.97, **k)
def praskovya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a5a6a")
    return woman(x, y, s, flip, hair="#cfc8c4", style="bun", wide=1.3, **k)
def burmin(x, y, s=1.0, flip=1, **k):                   # the hussar colonel: red dolman, dark hair, pale, a bandaged arm
    k.setdefault("coat", "#9a2a34")
    return man(x, y, s, flip, hair="#1c1418", style="short", moust="#1c1418", tall=1.05, wide=.95, **k)
def coachman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a3a")
    return man(x, y, s, flip, hair="#6a4a30", style="short", beard=("#6a4a30", 36), wide=1.2, **k)
def peasant_old(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a46")
    return man(x, y, s, flip, hair="#d8d4cc", style="bald", beard=("#d8d4cc", 52), wide=1.0, **k)
def maid(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a5a4a")
    return woman(x, y, s, flip, hair="#5a3a22", style="scarf", **k)
# ---- The Undertaker
def adrian(x, y, s=1.0, flip=1, **k):                   # the undertaker: black coat, grave face, heavy brows
    k.setdefault("coat", "#26232c")
    return man(x, y, s, flip, hair="#3a2a20", style="short", wide=1.1, **k)
def schultz(x, y, s=1.0, flip=1, **k):                  # the German shoemaker: round, cheerful, leather apron
    k.setdefault("coat", "#6a7a8a")
    return man(x, y, s, flip, hair="#e0c880", style="short", moust="#e0c880", wide=1.3, tall=.93, apron=True, **k)
def yurko(x, y, s=1.0, flip=1, **k):                    # the Finnish watchman: grey frieze coat, a halberd
    k.setdefault("coat", "#6a6a60")
    return man(x, y, s, flip, hair="#bfb8a0", style="short", beard=("#bfb8a0", 30), wide=1.15, **k)
def daughter(x, y, s=1.0, flip=1, dress="#c8b25a", **k):
    return woman(x, y, s, flip, dress=dress, hair="#7a4a2a", style="bun", **k)
def dead(x, y, s=1.0, flip=1, coat="#4a5a6a", **k):     # a guest of the dead: grey-green face, hollow look
    return g(man(0, 0, 1, 1, coat=coat, hair="#cfd2c4", style="bald", shirt="#d8dccc", **k), x, y, s, flip, 'opacity=".9"')
def skeleton(x, y, s=1.0, flip=1):
    b = ell(0, -330, 30, 38, "#e6e2d2") + rect(-6, -300, 12, 120, "#e6e2d2") + "".join(line(-34, -270 + i * 18, 34, -270 + i * 18, "#e6e2d2", 6) for i in range(5))
    b += line(-10, -180, -20, -20, "#e6e2d2", 10) + line(10, -180, 24, -20, "#e6e2d2", 10) + ell(-22, -10, 28, 12, "#3a2a20") + ell(30, -10, 28, 12, "#3a2a20")
    b += circ(-10, -336, 7, "#2a2024") + circ(12, -336, 7, "#2a2024") + rect(-12, -318, 24, 6, "#2a2024")
    b += line(-34, -270, -70, -210, "#e6e2d2", 8) + line(34, -270, 70, -230, "#e6e2d2", 8)
    return g(b, x, y, s, flip)
# ---- The Stationmaster
def samson(x, y, s=1.0, flip=1, old=False, **k):        # Samson Vyrin: green frock coat, three medals
    k.setdefault("coat", "#4a6a3a")
    kw = dict(hair="#d8d4cc", style="bald", beard=("#d8d4cc", 24)) if old else dict(hair="#8a8a7a", style="short")
    return man(x, y, s, flip, wide=1.0 if not old else .9, **kw, **k)
def dunya(x, y, s=1.0, flip=1, dress="#7a9ac8", **k):   # Dunya: fourteen to seventeen, fair, blue eyes
    return woman(x, y, s, flip, dress=dress, hair="#d8b060", style="long", **k)
def hussar(x, y, s=1.0, flip=1, **k):                   # Minsky: slender hussar, black moustache, dark blue dolman
    k.setdefault("coat", "#26365a")
    return man(x, y, s, flip, hair="#1c1418", style="short", moust="#1c1418", wide=.9, tall=1.05, **k)
def vanka(x, y, s=1.0, flip=1, **k):
    return child(x, y, s, flip, col="#8a7a5a", hair="#c8602a", **k)
# ---- The Young Lady
def liza(x, y, s=1.0, flip=1, dress="#f0ece4", **k):    # Liza: seventeen, black eyes, dark hair
    return woman(x, y, s, flip, dress=dress, hair="#1c1418", style="long", **k)
def nastya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a8584a")
    return woman(x, y, s, flip, hair="#6a3a22", style="scarf", **k)
def jackson(x, y, s=1.0, flip=1, **k):                  # Miss Jackson: tall, thin, whitened, a dark dress
    k.setdefault("dress", "#3a3a4a")
    return woman(x, y, s, flip, hair="#8a7a6a", style="bun", wide=.8, **k)
def alexey(x, y, s=1.0, flip=1, **k):                   # Alexey: tall, dark, a moustache, a black ring, a long dark coat
    k.setdefault("coat", "#2a2e3a")
    return man(x, y, s, flip, hair="#2a1c18", style="short", moust="#2a1c18", tall=1.06, wide=.95, **k)
def berestov(x, y, s=1.0, flip=1, **k):                 # Ivan Petrovich Berestov: broad, red-faced, a fox-lined coat
    k.setdefault("coat", "#8a5a2a")
    return man(x, y, s, flip, hair="#bfb8aa", style="short", beard=("#bfb8aa", 20), wide=1.4, tall=.97, **k)
def muromsky(x, y, s=1.0, flip=1, **k):                 # Muromsky: slim Anglomaniac in a blue tailcoat
    k.setdefault("coat", "#3a4a8a")
    return man(x, y, s, flip, hair="#a89a8a", style="short", moust="#a89a8a", wide=.95, **k)
# ---- shared backdrops
def stars(seed, n=90, y1=500):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1.2, 3), "#f4efd8", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))
def moon(x, y, r=60, col="#f0e8c8"):
    return glow(x, y, r * 6, "#d8e0f0", .35) + circ(x, y, r, col)
def snow_ground(y, col1="#e4eaf2", col2="#aab8cc"):
    return vgrad(0, y, W, H - y, col1, col2)
def winter_sky(): return vgrad(0, 0, W, 560, "#7e8aa2", "#cfd6e0")
def night_blue(): return vgrad(0, 0, W, 620, "#10162c", "#2a3a62")
def room(wall_col="#6a5c48", stripe="#5e5040", fy=650, floor="#33211a", window_=True, sky=("#9aa2aa", "#c8ccd0"), seed=2, curtain="#4a3a50", x=520, w=460):
    b = wall(wall_col, stripe, floor, fy)
    if window_:
        b += window(x, 90, w, 400, sky, rain=False, seed=seed, curtain=curtain, garden=False)
    return b
def door(x, y, w=150, h=380, col="#4a3024", open_=False):
    if open_:
        return rect(x, y, w, h, "#120c10") + path(f"M{x} {y} L{x+w*.55:.0f} {y+20} L{x+w*.55:.0f} {y+h-10} L{x} {y+h} Z", col)
    return rect(x - 10, y - 10, w + 20, h + 10, "#2a1a14") + rect(x, y, w, h, col) + circ(x + w - 18, y + h * .55, 7, GOLD)
def fire_flash(x, y, r=120):
    return glow(x, y, r * 2, "#ffb040", .8) + path(f"M{x} {y-r*.5:.0f} L{x+r*.2:.0f} {y-r*.1:.0f} L{x+r*.6:.0f} {y} L{x+r*.2:.0f} {y+r*.15:.0f} L{x} {y+r*.55:.0f} L{x-r*.2:.0f} {y+r*.15:.0f} L{x-r*.6:.0f} {y} L{x-r*.2:.0f} {y-r*.1:.0f} Z", "#ffe08a")
def bullet_holes(x0, y0, x1, y1, n, seed):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(5, 9), "#1a120e") + circ(0, 0, 0, "none") for _ in range(n))
def candlestick(x, y, s=1.0, rot=0):
    return g(rect(-5, -70, 10, 60, "#c8a040") + ell(0, -4, 22, 7, "#c8a040") + rect(-8, -86, 16, 18, "#f4efe2") + path("M0 -112 C10 -96 6 -90 0 -88 C-6 -90 -8 -98 0 -112 Z", "#ffd04a"), x, y, s, 1, f'transform-origin="0 0"')
