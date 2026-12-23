#!/usr/bin/env python3
"""The people and the shared settings of the illustrations of The Duel (Chekhov). Flat-colour figures (artlib), the same people look the same everywhere:
Laevsky thin, fair, in a white linen jacket; Nadezhda Fyodorovna plump, auburn, blue print dress and a big straw hat; Samoylenko huge, grey, in a white tunic with a cross;
von Koren swarthy, black curly hair and short black beard, flowered shirt with a leather belt; the deacon young, thin, long brown hair, white cassock;
Marya Konstantinovna a dark-green lady with a bun; Kirilin tall, moustached, greatcoat; Achmianov young and dandyish; Sheshkovsky stout with a black beard."""
from artlib import *
import artlib


def laevsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#e4dfcf")
    return man(x, y, s, flip, hair="#d6bf86", style="short", wide=.78, tall=1.03, trousers="#6a6a74", **k)


def nadya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7aa0cc")
    return woman(x, y, s, flip, hair="#a9764a", style="bun", wide=1.12, **k)


def samoylenko(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#efece2")
    return man(x, y, s, flip, hair="#9a9a96", style="short", beard=("#9a9a96", 26), wide=1.48, tall=.95, trousers="#3a3a44", **k)


def koren(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#c58a54")
    return man(x, y, s, flip, hair="#14100e", style="short", beard=("#14100e", 44), wide=1.14, tall=1.03, trousers="#7a6a4a", **k)


def deacon(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#f0ede4")
    return man(x, y, s, flip, hair="#6a4a2a", style="long", wide=.82, tall=1.05, trousers="#f0ede4", **k)


def marya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4c6d5a")
    return woman(x, y, s * .96, flip, hair="#8a6a4a", style="bun", wide=1.08, **k)


def katya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7e4e40")
    return woman(x, y, s * .8, flip, hair="#8a5a32", style="long", **k)


def kostya(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4a6a")
    return man(x, y, s * .66, flip, hair="#6a4a2a", style="short", wide=.8, **k)


def nikodim(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a44")
    return man(x, y, s * .82, flip, hair="#7a7a76", style="bald", wide=.8, **k)


def kirilin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#58644e")
    return man(x, y, s, flip, hair="#2a1c14", style="short", moust="#2a1c14", wide=1.1, tall=1.1, **k)


def achmianov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#cbc4ae")
    return man(x, y, s * .96, flip, hair="#14100e", style="short", wide=.85, trousers="#b8b09a", **k)


def sheshkovsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#585868")
    return man(x, y, s, flip, hair="#1a1410", style="short", beard=("#1a1410", 46), wide=1.3, tall=.95, **k)


def ustimovich(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c2c30")
    return man(x, y, s, flip, hair="#4a4a44", style="short", moust="#4a4a44", wide=.66, tall=1.08, **k)


def officer(x, y, s=1.0, flip=1, **k):
    """Boyko, Govorovsky: young officers in white tunics."""
    k.setdefault("coat", "#eeeae0")
    return man(x, y, s, flip, hair="#6a4a2a", style="short", wide=.85, trousers="#2a2a3a", **k)


def kerbalay(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a68a8")
    return man(x, y, s * .84, flip, hair="#14100e", style="short", moust="#14100e", wide=.9, apron=True, **k)


def olga(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a8468")
    return woman(x, y, s * .96, flip, hair="#6a4a2a", style="scarf", **k)


def clerk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a4a")
    return man(x, y, s, flip, hair="#8a6a3a", style="short", wide=.82, **k)


def boatman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4a5a")
    return man(x, y, s, flip, hair="#1a1410", style="short", moust="#1a1410", wide=1.0, **k)


# ---------------------------------------------------------------- shared settings
def coast_sky(kind="day"):
    """Sky + far Caucasian mountains + sea band; the sea starts at y=560."""
    cols = {"day": ("#8fb4d6", "#d9e4ea"), "dawn": ("#3f4a6a", "#e8b08a"), "dusk": ("#35365a", "#d8906a"), "night": ("#0c1022", "#2a2f4c"),
            "grey": ("#7d8794", "#b8bec4"), "storm": ("#1e2230", "#58606e")}[kind]
    b = vgrad(0, 0, W, 600, *cols)
    mt = {"day": ("#7f8fa6", "#6a7c94"), "dawn": ("#5a5a78", "#4a4a68"), "dusk": ("#4a4468", "#3a3858"), "night": ("#161a2e", "#10142a"),
          "grey": ("#7a8494", "#687484"), "storm": ("#2a303e", "#1e2430")}[kind]
    b += hill(420, mt[0], 41, 40) + hill(480, mt[1], 42, 30)
    sea = {"day": ("#4f86a8", "#2f5f84"), "dawn": ("#4a5a7a", "#2a3a5a"), "dusk": ("#3a4468", "#222c4a"), "night": ("#101830", "#080c1c"),
           "grey": ("#6a7e92", "#4a6075"), "storm": ("#26323f", "#141c28")}[kind]
    b += vgrad(0, 540, W, 360, *sea)
    return b


def waves(seed, y0=560, y1=880, n=40, col="#ffffff", o=.35):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        w = 30 + (y - y0) * .25
        out += path(f"M{x:.0f} {y:.0f} q{w/4:.0f} -8 {w/2:.0f} 0 t{w/2:.0f} 0", "none", col, 3, op(f"{r.uniform(.15, o):.2f}"))
    return out


def stars(seed, n=60, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1.2, 3), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def cypress(x, base, h=300, col="#1f3a2c"):
    return path(f"M{x} {base} C{x-h*.14:.0f} {base-h*.4:.0f} {x-h*.06:.0f} {base-h*.8:.0f} {x} {base-h} C{x+h*.06:.0f} {base-h*.8:.0f} {x+h*.14:.0f} {base-h*.4:.0f} {x} {base} Z", col)


def palm(x, base, h=200):
    b = path(f"M{x-6} {base} Q{x+10} {base-h*.6:.0f} {x+4} {base-h}", "none", "#5a3e2a", 12)
    for a in (-70, -35, 0, 35, 70):
        ex, ey = x + 4 + 90 * math.sin(math.radians(a)), base - h - 40 * math.cos(math.radians(a)) + 40
        b += path(f"M{x+4} {base-h} Q{x+4+45*math.sin(math.radians(a)):.0f} {base-h-50:.0f} {ex:.0f} {ey:.0f}", "none", "#4a7a3a", 9)
    return b


def whitehouse(x, y, s=1.0, roof="#a8553a", lit=False):
    """A small white southern house with a red roof (the town)."""
    b = rect(-90, -110, 180, 110, "#ece6d4") + path("M-104 -108 L0 -170 L104 -108 Z", roof)
    for dx in (-60, 20):
        b += rect(dx, -86, 36, 46, "#ffc873" if lit else "#3a4658") + line(dx + 18, -86, dx + 18, -40, "#ece6d4", 3)
    b += rect(-14, -52, 30, 52, "#4a3024")
    return g(b, x, y, s)


def dark_room(w_col="#4a3a34", floor="#2a1c18"):
    """Interior with a back wall and a plain floor (floor line at y=640)."""
    return wall(w_col, "#00000022", floor, 640)


def lamp_glow(x, y, r=380, o=.5):
    return glow(x, y, r, "#ffc873", o)
