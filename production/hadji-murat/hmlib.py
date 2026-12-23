#!/usr/bin/env python3
"""Hadji Murat: the people, hats, horses with riders, mountains, auls, forts, interiors, weather. Import: from hmlib import *  (artlib comes with it).
Looks (the same everywhere): HADJI MURAT: medium height, lean, short reddish-brown beard, dark brown cherkeska with white cartridge-cases (gazyrs), grey papakha, black burka over the shoulders;
SHAMIL: stern, red-dyed beard, white turban over a green-grey cloak; VORONTSOV: old, slender, white hair and side-whiskers, dark-green uniform with epaulettes and a star;
MARYA VASILYEVNA: elegant, dark hair, pale-blue gown; BUTLER: young, fair, small moustache, dark-green coat with silver epaulettes, forage cap; POLTORATSKY: young, handsome, dark, white cap;
KAMENEV: thickset, grey moustache, blue-grey coat; NICHOLAS I: tall, balding, heavy moustache, green uniform with gold epaulettes; ELDAR: young, beardless, black cherkeska;
KHANEFI: broad, black beard; GAMZALO: thin, sandy beard; BATA: stocky, dark; KHAN-MAGOMA: cheerful, red-brown beard; SOLDIER: grey greatcoat, forage cap; COSSACK: dark-blue coat, black fur hat."""
import math, os, random
import artlib
from artlib import *

# ---------------------------------------------------------------- hats (drawn in the same transform as the man; head centre is at (6, -302*tall))
def _hc(tall=1.0): return 6, -302 * tall


def papakha(tall=1.0, col="#6a6560", h=34):
    x, y = _hc(tall)
    return ell(x - 2, y - 24, 33, h * .62, col) + ell(x - 2, y - 40, 30, 12, "#00000022") + path(f"M{x-31} {y-18} Q{x-2} {y-8} {x+29} {y-20}", "none", "#00000040", 3)


def turban(tall=1.0, col="#f1ede2"):
    x, y = _hc(tall)
    return ell(x - 2, y - 14, 34, 24, col) + path(f"M{x-34} {y-12} Q{x-2} {y+8} {x+30} {y-14}", "none", "#c9c2b0", 4) + path(f"M{x-26} {y-30} Q{x-2} {y-22} {x+24} {y-30}", "none", "#c9c2b0", 4)


def forage_cap(tall=1.0, col="#e9e4d4", band="#2e3a30"):
    x, y = _hc(tall)
    return path(f"M{x-27} {y-12} C{x-28} {y-44} {x+20} {y-48} {x+27} {y-12} Z", col) + rect(x - 28, y - 18, 56, 10, band, 3) + path(f"M{x+4} {y-14} L{x+38} {y-8} L{x+30} {y-3} L{x+4} {y-6} Z", "#1a1612")


def fur_hat(tall=1.0, col="#17120f"):
    x, y = _hc(tall)
    return ell(x - 2, y - 28, 30, 24, col) + rect(x - 28, y - 22, 56, 8, "#00000030")


def shako_bald(tall=1.0):
    return ""


def hat_on(who_args, hat):
    return hat


def person(fn, x, y, s=1.0, flip=1, hat=None, **k):
    """fn(x, y, s, flip, **k) is a man function below; hat is the hat string (made with the same `tall`)."""
    return fn(x, y, s, flip, **k) + (g(hat, x, y, s, flip) if hat else "")


# ---------------------------------------------------------------- people (feet at (x, y), facing right unless flip=-1)
def _man(x, y, s, flip, hat, k, **d):
    kk = {**d, **k}
    return man(x, y, s, flip, **kk) + (g(hat, x, y, s, flip) if hat else "")


def cherkeska(coat="#3b2c24", gaz="#e8e2d0"):
    """A dark cherkeska: returns the chest decoration (the cartridge-cases) to be drawn over the man in the same transform."""
    out = ""
    for k in range(5):
        out += rect(-22 + k * 0, -226 + k * 0, 0, 0, gaz)
    return out


def gazyrs(tall=1.0, col="#e8e2d0"):
    sh = -262 * tall
    return "".join(rect(-24 + k * 7, sh + 28, 5, 36, col, 2) + rect(2 + k * 7, sh + 28, 5, 36, col, 2) for k in range(3))


def hadji(x, y, s=1.0, flip=1, burka=True, hatcol="#6a6560", **k):
    b = man(x, y, s, flip, **{**dict(coat="#3b2c24", trousers="#2a2220", hair="#5a3a22", style="short", beard=("#7a4a2a", 34), wide=1.0, tall=.98), **k})
    b += g(gazyrs(.98), x, y, s, flip)
    if burka:
        b += g(path("M-44 -246 C-60 -200 -62 -120 -52 -70 L-30 -90 L-30 -240 Z", "#14100e") + path("M40 -246 C56 -200 58 -130 48 -80 L30 -100 L30 -240 Z", "#14100e", e=op(.0)), x, y, s, flip)
    return b + g(papakha(.98, hatcol), x, y, s, flip)


def shamil(x, y, s=1.0, flip=1, **k):
    b = man(x, y, s, flip, **{**dict(coat="#4f5d4c", trousers="#2a2a26", hair="#3a2a20", style="short", beard=("#a8441f", 46), wide=1.05, tall=1.0), **k})
    return b + g(turban(1.0), x, y, s, flip)


def vorontsov(x, y, s=1.0, flip=1, **k):
    b = man(x, y, s, flip, **{**dict(coat="#2c3a30", trousers="#1e2428", hair="#e8e6e0", style="short", moust="#e8e6e0", wide=.82, tall=1.02), **k})
    sh = -262 * 1.02
    b += g(rect(-34, sh + 6, 20, 8, GOLD) + rect(20, sh + 6, 20, 8, GOLD) + circ(10, sh + 52, 9, GOLD) + circ(-8, sh + 62, 6, "#c8d0e0"), x, y, s, flip)
    return b


def marya(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#a9c0dc", hair="#2a1c20", style="bun", wide=1.12), **k})


def officer(x, y, s=1.0, flip=1, coat="#2e4034", hair="#c9a468", moust="#c9a468", cap=True, **k):
    b = man(x, y, s, flip, **{**dict(coat=coat, trousers="#25282c", hair=hair, style="short", moust=moust, wide=.92), **k})
    b += g(rect(-32, -258, 18, 7, "#cfd4d8") + rect(18, -258, 18, 7, "#cfd4d8"), x, y, s, flip)
    return b + (g(forage_cap(1.0), x, y, s, flip) if cap else "")


def butler(x, y, s=1.0, flip=1, **k):
    return officer(x, y, s, flip, **k)


def poltoratsky(x, y, s=1.0, flip=1, **k):
    return officer(x, y, s, flip, **{**dict(hair="#1c1410", moust="#1c1410", coat="#2a3a52"), **k})


def kamenev(x, y, s=1.0, flip=1, **k):
    return officer(x, y, s, flip, **{**dict(hair="#9a9a96", moust="#9a9a96", coat="#44505c", wide=1.2, tall=.97), **k})


def nicholas(x, y, s=1.0, flip=1, **k):
    b = man(x, y, s, flip, **{**dict(coat="#2a4030", trousers="#d8d4c8", hair="#b8a888", style="bald", moust="#8e7a5a", wide=1.12, tall=1.06), **k})
    sh = -262 * 1.06
    return b + g(rect(-40, sh + 4, 26, 9, GOLD) + rect(22, sh + 4, 26, 9, GOLD) + rect(-12, sh + 40, 5, 70, GOLD) + circ(12, sh + 70, 7, GOLD), x, y, s, flip)


def eldar(x, y, s=1.0, flip=1, **k):
    return hadji(x, y, s * .96, flip, **{**dict(coat="#1c1816", beard=None, hair="#2a1c14", burka=False, hatcol="#2a2724"), **k})


def murid(x, y, s=1.0, flip=1, beard=("#3a2a1e", 30), coat="#3a3430", hatcol="#4a4642", **k):
    return hadji(x, y, s, flip, **{**dict(coat=coat, beard=beard, burka=False, hatcol=hatcol), **k})


def khanefi(x, y, s=1.0, flip=1, **k): return murid(x, y, s * 1.04, flip, beard=("#16100c", 40), coat="#3a3028", wide=1.2, **k)
def gamzalo(x, y, s=1.0, flip=1, **k): return murid(x, y, s, flip, beard=("#b09064", 28), coat="#46403a", wide=.85, tall=1.02, **k)
def bata(x, y, s=1.0, flip=1, **k): return murid(x, y, s * .98, flip, beard=("#2a1e16", 22), coat="#34302c", wide=1.1, **k)
def magoma(x, y, s=1.0, flip=1, **k): return murid(x, y, s, flip, beard=("#9a5a2a", 22), coat="#4a2e26", **k)


def soldier(x, y, s=1.0, flip=1, coat="#8a8478", **k):
    b = man(x, y, s, flip, **{**dict(coat=coat, trousers="#6a665c", hair="#6a4a2a", style="short", moust="#6a4a2a", wide=1.0), **k})
    b += g(rect(-12, -258, 5, 90, "#e6e1d0") + rect(6, -258, 5, 90, "#e6e1d0"), x, y, s, flip)
    return b + g(forage_cap(1.0, "#7a7468", "#5a5e50"), x, y, s, flip)


def cossack(x, y, s=1.0, flip=1, **k):
    b = man(x, y, s, flip, **{**dict(coat="#2c3650", trousers="#262a36", hair="#4a2e1a", style="short", moust="#4a2e1a", wide=1.05), **k})
    return b + g(fur_hat(1.0), x, y, s, flip) + g(gazyrs(1.0, "#c9c2b0"), x, y, s, flip)


def mountain_woman(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .94, flip, **{**dict(dress="#6a4a5a", hair="#e8e2d6", style="scarf"), **k})


def old_mountaineer(x, y, s=1.0, flip=1, **k):
    return hadji(x, y, s * .95, flip, **{**dict(coat="#4a4238", beard=("#e0ded6", 52), burka=False, hatcol="#8a847c", tall=.94), **k})


def boy(x, y, s=1.0, flip=1, col="#6a4a3a"):
    return child(x, y, s * 1.3, flip, col=col, hair="#2a1c14")


# ---------------------------------------------------------------- horses with riders
def rider(x, y, s=1.0, flip=1, who=hadji, horse_col="#5a3a26", hat=None, **k):
    """Draws the man (any of the functions above) sitting on a horse: hip at the horse's back; (x, y) = the ground under the horse; facing right."""
    inner = who(-6, -58, 1, 1, **k) + horse(0, 0, 1, 1, horse_col) + rect(-60, -204, 70, 16, "#7a1c1c", 6)
    return g(inner, x, y, s, flip)


# ---------------------------------------------------------------- the land
def mountains(y, cols=("#6c7d98", "#566684", "#43506c"), seed=1, snow=True, amp=170, w=W):
    """Layered ridges; y = base line of the nearest ridge."""
    r = R(seed)
    out = ""
    for k, c in enumerate(cols):
        base = y - (len(cols) - 1 - k) * 90
        pts, x = [], -60
        while x < w + 120:
            pts.append((x, base - r.uniform(.3, 1) * amp * (1 + (len(cols) - 1 - k) * .55)))
            x += r.uniform(130, 260)
        d = f"M-80 {H} L{pts[0][0]} {pts[0][1]:.0f} " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts[1:]) + f" L{w+120} {H} Z"
        out += path(d, c)
        if snow and k < len(cols) - 1:
            for px, py in pts:
                if py < base - amp * .8:
                    out += path(f"M{px-52:.0f} {py+46:.0f} L{px:.0f} {py:.0f} L{px+52:.0f} {py+48:.0f} L{px+26:.0f} {py+38:.0f} L{px+6:.0f} {py+56:.0f} L{px-14:.0f} {py+38:.0f} Z", "#eef1f5", e=op(.9))
    return out


def sky(kind="day"):
    return {"day": vgrad(0, 0, W, H, "#8fb4d8", "#cfe0ea"), "dusk": vgrad(0, 0, W, H, "#4a4a78", "#e8a070"), "night": vgrad(0, 0, W, H, "#0e1426", "#2a3558"),
            "dawn": vgrad(0, 0, W, H, "#7a82aa", "#f2c8a0"), "grey": vgrad(0, 0, W, H, "#8d949c", "#b8bcc0"), "snow": vgrad(0, 0, W, H, "#a8b2bc", "#dfe3e6"),
            "warm": vgrad(0, 0, W, H, "#e8b878", "#f6e0b8")}[kind]


def stars(seed=7, n=60, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.6), "#f4ecd8", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n)) + circ(1280, 130, 46, "#f2e8d0") + glow(1280, 130, 220, "#f0e0c0", .25)


def sakli(x, y, w=240, h=120, col="#8a7c68", roof="#6a5a48", lit=False, step=0):
    """A mountain stone house with a flat earth roof and a small dark window; (x, y) = bottom left."""
    b = rect(x, y - h, w, h, col) + rect(x - 6, y - h - 14, w + 12, 18, roof)
    for k in range(5):
        b += rect(x + 10 + (k * 53) % (w - 40), y - h + 12 + (k * 29) % (h - 40), 36, 14, "#00000018")
    b += rect(x + w * .62, y - h * .62, 30, 40, "#ffc873" if lit else "#2a2018") + rect(x + w * .14, y - h * .5, 34, h * .5, "#3a2a1e")
    if step:
        b += rect(x + w - 20, y - h - step, w * .7, step + 4, roof) + rect(x + w, y - h - step + 14, w * .7 - 10, step, col)
    return b


def aul(x, y, s=1.0, lit=False, seed=3, n=6):
    """A mountain village climbing a slope with a minaret; (x, y) = bottom centre."""
    r = R(seed)
    b = ""
    for k in range(n):
        for j in range(3):
            xx, yy = -330 + k * 120 + j * 40 + r.uniform(-14, 14), -j * 96 + r.uniform(-8, 8)
            b += sakli(xx, yy, r.uniform(150, 210), r.uniform(70, 104), r.choice(["#8a7c68", "#9a8c76", "#7a6e5e"]), "#5e5040", lit and r.random() < .5)
    b += rect(250, -330, 30, 260, "#cfc7b4") + path("M244 -330 L265 -380 L286 -330 Z", "#8a6a4a") + rect(258, -290, 14, 26, "#2a2018")
    return g(b, x, y, s)


def smoke(x, y, n=5, seed=1, col="#d8d4cc", o=.5):
    r = R(seed)
    return "".join(ell(x + r.uniform(-18, 30) * k * .6, y - k * 38, 16 + k * 7, 12 + k * 4, col, op(f"{o * (1 - k / (n + 1)):.2f}")) for k in range(n))


def fire(x, y, s=1.0):
    return glow(x, y - 30 * s, 220 * s, "#ff9a3a", .55) + g(path("M-34 0 L34 -6 L22 8 L-26 8 Z", "#2a1a10") + path("M-18 -4 C-30 -50 -4 -60 0 -96 C14 -66 30 -44 18 -4 Z", "#ff8a1e") + path("M-8 -4 C-14 -30 0 -40 2 -60 C10 -40 16 -28 8 -4 Z", "#ffd860"), x, y, s)


def fort(x, y, s=1.0, snow=False):
    """A Russian wooden-and-earth fortress seen from the front: rampart, palisade, watch-tower, whitewashed barracks."""
    b = path("M-420 0 L-380 -70 L380 -70 L420 0 Z", "#5e4a36" if not snow else "#cfd4d8")
    b += "".join(rect(-370 + k * 28, -150, 20, 84, "#6a5238") + path(f"M{-370 + k * 28} -150 L{-360 + k * 28} -168 L{-350 + k * 28} -150 Z", "#6a5238") for k in range(27))
    b += rect(-80, -300, 80, 230, "#7a6040") + rect(-96, -330, 112, 40, "#4a3a28") + path("M-104 -330 L-40 -380 L24 -330 Z", "#3a2a1e") + rect(-60, -310, 40, 20, "#1e1612")
    b += rect(150, -250, 190, 110, "#e8e2d0") + path("M140 -250 L245 -310 L350 -250 Z", "#7a3a2a") + "".join(rect(176 + k * 54, -224, 26, 34, "#3a3a44") for k in range(3))
    return g(b, x, y, s)


def tent(x, y, s=1.0, col="#d8d2c0"):
    return g(path("M-150 0 L0 -190 L150 0 Z", col) + path("M-30 0 L0 -110 L30 0 Z", "#2a2018") + line(0, -190, 0, -214, "#5a4a38", 6), x, y, s)


def pine(x, base, h, seed=1, col=("#27402e", "#33503a", "#1f3326"), snow=False):
    r = R(seed)
    b = rect(x - 7, base - h * .22, 14, h * .22, "#2e2018")
    for k in range(6):
        w = h * (.34 - k * .04)
        yy = base - h * .16 - k * h * .15
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.26:.0f} L{x+w:.0f} {yy:.0f} Z", r.choice(col))
        if snow:
            b += path(f"M{x-w*.5:.0f} {yy-h*.12:.0f} L{x:.0f} {yy-h*.26:.0f} L{x+w*.5:.0f} {yy-h*.12:.0f} Z", "#eef1f5", e=op(.85))
    return b


def forest(y, seed=5, n=14, snow=False, h0=210, x0=0, x1=W):
    r = R(seed)
    return "".join(pine(r.uniform(x0, x1), y + r.uniform(-20, 40), r.uniform(.7, 1.2) * h0, r.randint(0, 99), snow=snow) for _ in range(n))


def snowfall(seed=2, n=140, w=W, h=H):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.6, 4.4), "#f6f8fa", op(f"{r.uniform(.45, .95):.2f}")) for _ in range(n))


def ground(y, col1="#7a8a5a", col2="#4e5c3a"):
    return vgrad(0, y, W, H - y, col1, col2)


def snow_ground(y):
    return vgrad(0, y, W, H - y, "#e6eaee", "#b8c0ca")


def rugs_floor(y=640):
    return vgrad(0, y, W, H - y, "#6a2a2a", "#2a1214") + "".join(rect(60 + k * 200, y + 30, 140, 190, ["#8a3a34", "#3a4a6a", "#8a6a34"][k % 3], 6, op(.65)) for k in range(8))


def saklya_wall(fy=640, col="#8a7a64"):
    """The inside of a mountain house: stone wall, beams, a niche and a floor of beaten earth with felt rugs."""
    b = rect(0, 0, W, fy, col) + "".join(rect(x, 0, 6, fy, "#00000014") for x in range(0, W, 140))
    b += "".join(rect(0, 70 + k * 140, W, 8, "#00000012") for k in range(5)) + rect(0, 0, W, 90, "#3a2a1c") + rect(0, 86, W, 12, "#2a1c12")
    b += vgrad(0, fy, W, H - fy, "#5a4632", "#2a2018")
    return b


def hearth(x, y, s=1.0, lit=True):
    b = path("M-150 0 L-110 -260 L110 -260 L150 0 Z", "#6a5a48") + rect(-70, -170, 140, 170, "#1c1410")
    return g(b + (fire(0, -6, 1.2) if lit else ""), x, y, s)


def carpet_wall(x, y, w=300, h=200):
    return rect(x, y, w, h, "#7a2a2a", 4) + rect(x + 14, y + 14, w - 28, h - 28, "#a8483a") + "".join(path(f"M{x+20+k*50} {y+20} l25 {h/2-20} l-25 {h/2-20} l-25 -{h/2-20} Z", "#d8b868", e=op(.6)) for k in range(int((w - 40) // 50)))


def kinzhal_on_wall(x, y):
    return g(path("M0 0 L10 -4 L90 0 L10 4 Z", "#cfd4d8") + rect(-30, -6, 34, 12, "#5a3a22", 4) + rect(-2, -9, 8, 18, GOLD), x, y, 1.0)


def flagstaff(x, y, s=1.0, col="#f2f2f2"):
    return g(rect(-3, -280, 6, 280, "#4a3a2a") + path("M3 -280 L90 -262 L3 -234 Z", col), x, y, s)


def mist(y, h=120, o=.35, seed=4):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), y + r.uniform(-h / 2, h / 2), r.uniform(240, 420), r.uniform(30, 55), "#e8eef4", op(f"{o:.2f}")) for _ in range(9))


def cannon(x, y, s=1.0, flip=1):
    return g(path("M-60 -58 L70 -80 L74 -56 L-56 -34 Z", "#3a3a3e") + circ(-20, -22, 40, "#4a3a2a") + circ(-20, -22, 14, "#2a1e14") + rect(-80, -52, 40, 14, "#2a2a2e"), x, y, s, flip)


def hut_door(x, y, s=1.0):
    return g(rect(-40, -150, 80, 150, "#3a2a1e", 4) + rect(-46, -156, 92, 10, "#5a4630"), x, y, s)


def vignette_light(x, y, r=360, o=.5, col="#ffc873"):
    return glow(x, y, r, col, o)


SOLDIER_GREY, CAUCASUS_SKY = "#8a8478", "#8fb4d8"
