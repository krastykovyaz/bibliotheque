#!/usr/bin/env python3
"""Pictures for chapters V and VI of The Enchanted Wanderer: the liman and the uhlan, the road to Penza, the horse fair beyond the Sura,
Khan Dzhangar, Chepkun and Bakshey, Savakirei, the Ryn sands.  Run from the book folder:  ../pipeline/.venv/bin/python make_art_V-VI.py"""
import math, re
import artlib
from art_common import *

SENT = "#010203"          # sentinel trousers colour: legs are cut out and drawn by hand


# ---------------------------------------------------------------- small geometry helpers
def body_y(tall=1.0, sit=False):
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return hip, sh, sh - 40          # hip, shoulder, head centre (local, x of head = 6)


def at(x, y, s, flip, lx, ly):
    return x + flip * s * lx, y + s * ly


def rot(inner, x, y, ang, s=1.0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.1f}) scale({s:.3f})">{inner}</g>'


def reskin(b, col, col2=None):
    return b.replace(SKIN, col).replace(SKIN2, col2 or col)


def strip_legs(b):
    b = re.sub(r'<path d="[^"]*" fill="none" stroke="' + SENT + r'"[^>]*/>', "", b)
    for cx in ("-8.0", "32.0", "104.0"):
        b = b.replace(f'<ellipse cx="{cx}" cy="-7.0" rx="{"28.0" if cx == "104.0" else "26.0"}" ry="10.0" fill="{INK}" />', "")
    return b


def with_legs(b, legs):
    """put hand-drawn legs inside the first (body) group, behind the coat"""
    i = b.index(">") + 1
    return b[:i] + legs + b[i:]


def legs_cross(col, tall=1.0):
    """cross-legged on the ground (the figure is moved down by DROP[legs_cross] * s)"""
    return ell(18, -78, 88, 28, col) + ell(-52, -60, 18, 8, INK) + ell(88, -60, 18, 8, INK)


def legs_floor(col, tall=1.0):
    """sitting on the ground with the legs straight out in front, soles up (moved down by DROP[legs_floor] * s)"""
    return path("M-6 -98 L70 -94 L112 -96", "none", col, 30) + ell(124, -108, 10, 22, INK)


def drop(legs, y, s):
    return y + ({legs_cross: 52, legs_floor: 78}.get(legs, 0)) * s


def legs_bowed(col, tall=1.0):
    hip = -140 * tall
    return (path(f"M-12 {hip:.0f} Q-70 -80 -34 -14", "none", col, 30) + path(f"M14 {hip:.0f} Q78 -80 44 -14", "none", col, 30)
            + ell(-40, -8, 20, 11, INK) + ell(52, -8, 20, 11, INK))


def legs_ride(col, tall=1.0):
    hip = -140 * tall
    return path(f"M6 {hip:.0f} L52 {hip+62:.0f} L30 {hip+128:.0f}", "none", col, 30) + ell(44, hip + 134, 22, 9, INK)


def legs_kneel(col, tall=1.0):
    hip = -140 * tall
    return path(f"M0 {hip:.0f} L40 -30 L-60 -18", "none", col, 30) + ell(-70, -12, 22, 9, INK)


def legs_run(col, tall=1.0):
    hip = -140 * tall
    return (path(f"M-8 {hip:.0f} L-60 -70 L-96 -40", "none", col, 30) + path(f"M10 {hip:.0f} L60 -70 L56 -10", "none", col, 30)
            + ell(-100, -38, 22, 9, INK) + ell(64, -8, 22, 9, INK))


# ---------------------------------------------------------------- headgear
def cap(x, y, s=1.0, flip=1, tall=1.0, sit=False, col="#2a1c16", band="#c8a040"):
    _, _, hc = body_y(tall, sit)
    top = hc - 34
    return g(path(f"M-24 {top+16:.0f} Q4 {top-14:.0f} 34 {top+16:.0f} Z", col) + rect(-24, top + 12, 58, 7, band), x, y, s, flip)


def hat(x, y, s=1.0, flip=1, kind="top", tall=1.0, sit=False, col="#1a1618", band="#b8343a"):
    _, _, hc = body_y(tall, sit)
    if kind == "top":
        b = rect(-16, hc - 66, 46, 46, col, 3) + rect(-28, hc - 26, 70, 8, col, 3)
    elif kind == "peak":
        b = rect(-22, hc - 44, 56, 22, col, 5) + rect(-22, hc - 28, 56, 7, band) + path(f"M28 {hc-24:.0f} L52 {hc-14:.0f} L26 {hc-14:.0f} Z", INK)
    elif kind == "uhlan":
        b = path(f"M-20 {hc-24:.0f} L-26 {hc-66:.0f} L38 {hc-66:.0f} L32 {hc-24:.0f} Z", col) + rect(-24, hc - 30, 58, 9, band) + rect(-28, hc - 72, 70, 9, band) + path(f"M30 {hc-26:.0f} L52 {hc-16:.0f} L28 {hc-16:.0f} Z", INK)
    elif kind == "cap":
        b = path(f"M-26 {hc-14:.0f} C-30 {hc-50:.0f} 30 {hc-54:.0f} 36 {hc-20:.0f} L46 {hc-12:.0f} L-26 {hc-12:.0f} Z", col)
    else:  # broad felt hat
        b = ell(6, hc - 22, 50, 10, col) + ell(6, hc - 34, 28, 18, col)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- the people of these two chapters
def fly(x, y, s=1.0, flip=1, legs=None, **k):
    """Flyagin young, in his coachman's caftan (V)."""
    if legs:
        y = drop(legs, y, s)
        return with_legs(strip_legs(flyagin_young(x, y, s, flip, trousers=SENT, **k)), legs(k.pop("trousers", "#22202a") if False else "#22202a", 1.05))
    return flyagin_young(x, y, s, flip, **k)


def fly_steppe(x, y, s=1.0, flip=1, legs=None, bare=False, capcol="#3a1c24", coat="#5a6a3a", sit=False, **k):
    """Flyagin in the steppe: the same giant, head shaved, a skullcap, a Tatar robe."""
    tr = SENT if legs else "#2a2a30"
    y = drop(legs, y, s)
    if bare:
        coat = k.pop("skin", SKIN); k["shirt"] = coat
    b = man(x, y, s, flip, coat=coat, trousers=tr, hair="#2c2018", style="bald", moust="#2c2018", wide=1.3, tall=1.05, sit=sit, **k)
    if legs:
        b = with_legs(strip_legs(b), legs("#2a2a30", 1.05))
    return b + (cap(x, y, s, flip, 1.05, sit, capcol) if capcol else "")


def tat(x, y, s=1.0, flip=1, coat="#a8442c", trousers="#3a4a3a", wide=1.1, tall=1.0, skin=None, capcol="#2a1c16", band="#c8a040", beard=None,
        moust="#2a1c16", legs=None, sit=False, bare=False, **k):
    if bare:
        coat = skin or SKIN; k["shirt"] = coat
    y = drop(legs, y, s)
    b = man(x, y, s, flip, coat=coat, hair="#2a1c16", style="bald", moust=moust, beard=beard, trousers=SENT if legs else trousers, wide=wide, tall=tall, sit=sit, **k)
    if legs:
        b = with_legs(strip_legs(b), legs(trousers, tall))
    if skin:
        b = reskin(b, skin)
    return b + (cap(x, y, s, flip, tall, sit, capcol, band) if capcol else "")


def dzhangar(x, y, s=1.0, flip=1, **k):
    """Khan Dzhangar: the khan's green patterned robe and grey beard, long and thin as a pole, gold skullcap."""
    k.setdefault("coat", "#2c6a4c")
    return tat(x, y, s, flip, trousers="#5a2a2c", wide=.8, tall=1.12, beard=("#d8d4c8", 46), moust=None, capcol="#d8a838", band="#8a2a30", **k)


def bakshey(x, y, s=1.0, flip=1, **k):
    """Bakshey Otuchev: huge, pot-bellied, sunburnt peeling face."""
    k.setdefault("coat", "#7a2a34")
    return tat(x, y, s, flip, trousers=k.pop("trousers", "#3a3a5a"), wide=1.5, tall=1.08, skin="#d6825e", capcol="#3a2018", **k)


def chepkun(x, y, s=1.0, flip=1, **k):
    """Chepkun Emgurcheyev: lean, yellow, all bones."""
    k.setdefault("coat", "#3a6a4a")
    return tat(x, y, s, flip, trousers=k.pop("trousers", "#6a3a2a"), wide=.74, tall=1.14, skin="#d8bc7a", capcol="#1a2a3a", **k)


def savakirei(x, y, s=1.0, flip=1, **k):
    """Savakirei: stumpy, strong, round shaved head, red as a carrot."""
    k.setdefault("coat", "#c8902c")
    return tat(x, y, s, flip, trousers=k.pop("trousers", "#3a2a4a"), wide=1.35, tall=.86, skin="#e0805a", capcol="#2a3a2a", **k)


def uhlan(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#24305a")
    b = man(x, y, s, flip, hair="#c89a5a", style="short", moust="#a07040", wide=.92, tall=1.02, trousers="#b8343a", **k)
    return b + hat(x, y, s, flip, "uhlan", 1.02, k.get("sit", False), "#24305a", "#b8343a")


def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e6d2b8")
    return woman(x, y, s, flip, hair="#c89a5a", style="bun", **k)


def girl(x, y, s=1.0, flip=1, **k):
    return child(x, y, s, flip, col="#e8a0a8", hair="#e2c070", **k)


def acq(x, y, s=1.0, flip=1, **k):
    """the acquaintance from the tavern: a shrewd townsman in a brown coat and a cap."""
    k.setdefault("coat", "#6a4a2c")
    return man(x, y, s, flip, hair="#7a5a3a", style="short", beard=("#7a5a3a", 36), trousers="#2a2420", **k) + hat(x, y, s, flip, "cap", 1.0, k.get("sit", False), "#3a3030")


def gent(x, y, s=1.0, flip=1, kind="top", coat="#2a2a34", hair="#5a3a24", **k):
    hc = {"top": "#1a1618", "peak": "#3a4a5a"}.get(kind, "#3a3030")
    b = man(x, y, s, flip, coat=coat, hair=hair, style="short", moust=hair, **k)
    return b + hat(x, y, s, flip, kind, 1.0, k.get("sit", False), hc, "#b8343a")


def tatwoman(x, y, s=1.0, flip=1, dress="#7a2a4a", scarf="#c8603a", **k):
    return woman(x, y, s, flip, dress=dress, hair=scarf, style="scarf", collar="#c8a040", **k)


def natasha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c8484a")
    return woman(x, y, s, flip, hair="#1a1214", style="long", collar="#e8c050", **k)


# ---------------------------------------------------------------- things
def yurt(x, y, s=1.0, col="#d8ccb0", trim="#8a3a2a", motley=False, door="#5a2a20", lit=False):
    b = rect(-124, -112, 248, 112, col)
    if motley:
        cols = ["#c8342c", "#e8a030", "#e8d050", "#4a8a4a", "#3a6aa8", "#7a4a9a"]
        b += "".join(rect(-124 + i * 31, -112, 31, 112, cols[i % 6]) for i in range(8))
    b += path("M-132 -108 Q-112 -206 0 -216 Q112 -206 132 -108 Z", col)
    if motley:
        pts = [(-132 + i * 33, -108) for i in range(9)]
        cols = ["#e8a030", "#3a6aa8", "#c8342c", "#4a8a4a", "#e8d050", "#7a4a9a", "#c8342c", "#3a6aa8"]
        b += "".join(path(f"M0 -212 L{a[0]} {a[1]} L{c[0]} {c[1]} Z", cols[i]) for i, (a, c) in enumerate(zip(pts, pts[1:])))
    b += rect(-128, -118, 256, 12, trim) + path("M-124 -60 L124 -60", "none", trim, 5, op(.7)) + ell(0, -212, 26, 7, "#3a2a24")
    b += rect(-28, -94, 56, 94, "#ffcf7e" if lit else door, 3) + rect(-34, -100, 68, 8, trim)
    return g(b, x, y, s)


def tarantass(x, y, s=1.0, flip=1, inside="", driver="", horses=True):
    b = path("M-244 -170 C-262 -326 -110 -350 16 -322 L22 -168 Z", "#2a1e1a") + path("M-222 -176 C-236 -296 -120 -318 0 -300 L4 -176 Z", "#4a3a30")
    b += inside
    b += path("M-240 -176 L118 -176 L168 -126 L150 -92 L-214 -92 Z", "#4a3426") + rect(-226, -170, 330, 10, "#6a4a30")
    b += line(-260, -96, 210, -96, "#2a1a14", 10)
    for cx, r in ((-150, 64), (122, 52)):
        b += circ(cx, -64, r, "#1c1418") + circ(cx, -64, r - 12, "#7a5a34") + circ(cx, -64, 10, "#1c1418") + "".join(line(cx, -64, cx + (r - 12) * math.cos(a), -64 + (r - 12) * math.sin(a), "#1c1418", 4) for a in (0, .9, 1.8, 2.7, 3.6, 4.5, 5.4))
    b += rect(100, -232, 80, 60, "#4a3426", 6) + driver
    if horses:
        b += line(160, -130, 440, -150, "#2a1a14", 7)
        for hx, col in ((470, "#4a2c1c"), (420, "#7a4a2c"), (520, "#2c1e18")):
            b += horse(hx, 0, .95, 1, col)
        b += path("M520 -230 Q560 -330 610 -232", "none", "#b8343a", 12)
        b += path("M150 -200 Q400 -190 620 -230", "none", "#2a1a14", 3)
    return g(b, x, y, s, flip)


def horse_run(x, y, s=1.0, flip=1, col="#6a3c24", mane=INK):
    b = path("M-92 -140 L-160 -96 L-214 -60", "none", col, 20) + path("M-54 -140 L-110 -84 L-150 -40", "none", col, 20)
    b += path("M52 -140 L120 -110 L176 -126", "none", col, 20) + path("M88 -140 L160 -100 L210 -70", "none", col, 20)
    b += ell(-216, -58, 14, 7, INK) + ell(-152, -38, 14, 7, INK) + ell(178, -128, 14, 7, INK) + ell(212, -68, 14, 7, INK)
    b += path("M-118 -180 C-96 -222 -40 -206 6 -204 C46 -206 70 -220 104 -240 L140 -260 L152 -284 L162 -256 L212 -214 L200 -190 L146 -208 C130 -180 126 -160 94 -136 C40 -114 -60 -114 -106 -136 Z", col)
    b += path("M-114 -186 C-170 -190 -210 -170 -250 -176", "none", mane, 18) + path("M144 -264 C110 -244 84 -228 56 -214", "none", mane, 16) + circ(166, -244, 4, INK)
    return g(b, x, y, s, flip)


def rider(x, y, s, flip, who, horsecol="#6a3c24", run=False, mane=INK, lean=0, sx=-10, hs=1.0):
    """who: function(x, y, s, flip, legs=...) that accepts legs=; the man sits on the horse's back."""
    h = (horse_run if run else horse)(x, y, s * hs, flip, horsecol, *( [mane] if run else []))
    if not run and mane != INK:
        h = h.replace(f'stroke="{INK}" stroke-width="16"', f'stroke="{mane}" stroke-width="16"').replace(f'stroke="{INK}" stroke-width="18"', f'stroke="{mane}" stroke-width="18"')
    hx, hy = at(x, y, s * hs, flip, sx, -196 if run else -186)
    m = who(hx, hy + 140 * s * .82, s * .82, flip, legs=legs_ride)
    if lean:
        m = f'<g transform="rotate({lean * flip} {hx:.0f} {hy:.0f})">{m}</g>'
    return h + m


def nagaika(x, y, ang=0, s=1.0, col="#3a2618"):
    b = rect(0, -7, 64, 14, col, 5) + rect(56, -9, 10, 18, "#c8a040", 2) + path("M64 0 C110 8 150 -6 190 4 C210 8 222 4 232 -2", "none", col, 7)
    return rot(b, x, y, ang, s)


def pipe(x, y, s=1.0, flip=1, smoke=True):
    b = line(0, 0, 60, 6, "#2a1a14", 6) + path("M56 -4 L74 -4 L72 18 L58 18 Z", "#6a3a20")
    if smoke:
        b += "".join(path(f"M{64+i*6} {-10-i*34} q-16 -14 0 -28 q16 -14 0 -28", "none", "#e8e4dc", 6 - i, op(f"{.7-i*.15:.2f}")) for i in range(4))
    return g(b, x, y, s, flip)


def notes(seed, x0, x1, y0, y1, n=12):
    r = R(seed)
    out = ""
    for _ in range(n):
        out += rot(rect(-24, -14, 48, 28, r.choice(["#d8e0e8", "#e8d0d4", "#e0e4cc"]), 2, 'stroke="#8a8a9a" stroke-width="2"') + rect(-14, -6, 28, 12, "#9aa8b8", 2, op(.6)),
                   r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(-60, 60))
    return out


def steppe(sky=("#8cc0e4", "#d8e8ec", "#f2e6c4"), hy=470, far="#a8a888", ground=("#c8b878", "#8a8a4a"), seed=1, sun=None, tuftcol="#b8a060"):
    b = vgrad(0, 0, W, hy + 40, *sky)
    if sun:
        b += glow(*sun)
    b += hill(hy, far, seed, 8) + vgrad(0, hy + 18, W, H - hy - 18, *ground) + hill(hy + 30, ground[0], seed + 5, 6)
    b += tufts(seed + 9, hy + 120, H, 46, tuftcol)
    return b


def drove(seed, x0, x1, y0, y1, n, smin=.16, smax=.3):
    r = R(seed)
    out = []
    for _ in range(n):
        yy = r.uniform(y0, y1)
        out.append((yy, horse(r.uniform(x0, x1), yy, smin + (smax - smin) * (yy - y0) / max(1, y1 - y0), r.choice((1, -1)), r.choice(["#6a3c24", "#4a2c1c", "#8a5a34", "#2c1e18", "#b89a70", "#e8e0d0"]))))
    return "".join(h for _, h in sorted(out))


def crowd(seed, x0, x1, y, n, s=.8, tatars=.6, dark=False):
    r = R(seed)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + r.uniform(-.3, .3)) / max(1, n - 1)
        fl = r.choice((1, -1))
        ss = s * r.uniform(.9, 1.08)
        if r.random() < tatars:
            out += tat(x, y + r.uniform(-8, 8), ss, fl, coat=r.choice(["#a8442c", "#2c6a4c", "#c8902c", "#6a3a6a", "#3a5a8a", "#8a2a30"]), capcol=r.choice(["#2a1c16", "#3a2a4a", "#5a1a20"]))
        else:
            out += gent(x, y + r.uniform(-8, 8), ss, fl, r.choice(["top", "peak", "cap"]), coat=r.choice(["#2a2a34", "#4a5a70", "#5a4a3a", "#3a4a3a"]), hair=r.choice(["#5a3a24", "#2a2018", "#8a6a4a"]))
    if dark:
        out = f'<g opacity=".9" filter="">{out}</g>'
    return out


def felt(x, y, rx, col="#b8343a"):
    return ell(x, y, rx, rx * .2, col) + ell(x, y, rx * .82, rx * .15, "none", f'stroke="#e8c050" stroke-width="5"') + ell(x, y, rx * .5, rx * .08, "#3a6aa8", op(.8))


def town(x, y, s=1.0, col="#e8e0d0"):
    b = ""
    for i, (dx, w, h) in enumerate(((-260, 90, 50), (-160, 120, 64), (-20, 80, 46), (80, 110, 58), (200, 90, 44))):
        b += rect(dx, -h, w, h, col) + path(f"M{dx-6} {-h} L{dx+w/2:.0f} {-h-30} L{dx+w+6} {-h} Z", "#9a5a44")
    b += rect(-80, -150, 60, 150, col) + ell(-50, -158, 30, 30, "#4a8a6a") + line(-50, -188, -50, -214, "#c8a040", 4) + line(-60, -204, -40, -204, "#c8a040", 4)
    return g(b, x, y, s)


def bird(x, y, s=1.0):
    return g(path("M-12 0 q6 -10 12 0 q6 -10 12 0", "none", "#2a2a30", 3), x, y, s)


def corncrake(x, y, s=1.0):
    b = ell(0, 0, 34, 16, "#9a7a4a") + circ(30, -8, 10, "#8a6a3a") + path("M38 -8 L52 -5 L38 -2 Z", "#c8a060") + circ(32, -10, 2, INK)
    b += path("M-10 -6 C-30 -40 -70 -46 -90 -30 C-60 -24 -36 -10 -14 2 Z", "#b8945a") + path("M6 -6 C20 -44 56 -52 78 -40 C52 -30 30 -16 12 2 Z", "#a8844a")
    b += path("M-8 12 L-14 48 M4 12 L2 50", "none", "#c8a060", 4)
    return g(b, x, y, s)


def sheep(x, y, s=1.0, flip=1):
    b = ell(0, -40, 44, 28, "#ece6d6") + "".join(circ(-30 + i * 15, -58 + (i % 2) * 6, 14, "#f4eee0") for i in range(5)) + ell(46, -50, 16, 12, "#3a3030")
    b += "".join(rect(a, -18, 7, 18, "#3a3030") for a in (-26, -12, 16, 28))
    return g(b, x, y, s, flip)


def dust(seed, x0, x1, y0, y1, n, col="#e6d6b0", o=.5):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(40, 110), r.uniform(20, 50), col, op(f"{r.uniform(.2, o):.2f}")) for _ in range(n))


def sack(x, y, s=1.0, col="#b89a6a"):
    return g(path("M-40 0 C-50 -50 -30 -90 -10 -96 L14 -96 C34 -90 50 -50 40 0 Z", col) + path("M-14 -96 L-20 -116 L22 -116 L16 -96", "#9a7a4a") + ell(0, 0, 40, 8, "#8a6a3a"), x, y, s)


def saddle(x, y, s=1.0):
    return g(path("M-60 0 C-60 -30 -40 -44 -20 -40 L30 -40 C50 -48 62 -34 62 0 Z", "#6a3a20") + rect(-30, -6, 10, 40, "#3a2a1c") + ell(-25, 36, 12, 5, "#9a9aa0"), x, y, s)


def robe_heap(x, y, s=1.0, cols=("#7a2a34", "#3a6a4a")):
    return g(path("M-90 0 C-80 -40 -20 -50 10 -30 C40 -54 90 -40 96 0 Z", cols[0]) + path("M-50 0 C-40 -26 0 -30 30 -14 C50 -24 70 -16 72 0 Z", cols[1]) + "".join(line(-70 + i * 26, -4, -60 + i * 26, -30, "#e8c050", 3, op(.6)) for i in range(6)), x, y, s)


def puff(x, y, s, flip, tall=1.05, col="#eab49a"):
    _, _, hc = body_y(tall)
    return g(ell(24, hc + 10, 13, 13, col) + ell(24, hc + 10, 13, 13, "none", 'stroke="#c88a70" stroke-width="2"'), x, y, s, flip)


def flush(x, y, s, flip, tall=1.0, sit=False):
    _, _, hc = body_y(tall, sit)
    return g(circ(16, hc + 10, 9, "#e0706a", op(.55)), x, y, s, flip)


def peel(x, y, s, flip, tall=1.08):
    _, _, hc = body_y(tall)
    return g(circ(0, hc - 8, 5, "#f0b090") + circ(12, hc + 6, 4, "#f0b090") + circ(-8, hc + 8, 3.5, "#f0b090"), x, y, s, flip)


def liman(seed=1, town_=False):
    b = vgrad(0, 0, W, 420, "#7cb8e4", "#cfe4ee", "#f4ead0") + glow(1300, 110, 320, "#fff4c8", .5)
    b += path("M0 372 C300 360 600 380 900 368 C1200 358 1450 372 1600 364 L1600 400 L0 400 Z", "#8a9a78")
    b += sea(390, 560, cols=("#4a90b8", "#3a7aa4"), seed=seed)
    b += path("M0 540 C400 520 900 548 1600 526 L1600 900 L0 900 Z", "#e2cc98") + vgrad(0, 600, W, 300, "#e2cc98", "#c8a870")
    b += tufts(seed + 3, 560, 900, 30, "#8a8a50")
    return b


# ================================================================ CHAPTER V
def notes_flung():
    b = liman(1)
    b += "".join(bird(x, y, s) for x, y, s in ((420, 160, 1.2), (470, 140, 1), (1050, 220, .9)))
    b += lady(300, 850, 1.38, 1, arm=[(40, 30), (84, 20)], arm2=[(20, 50), (50, 40)], tilt=-4)
    b += uhlan(640, 866, 1.36, 1, arm=[(50, 10), (96, -10)], arm2=[(26, 60), (40, 100)]) + flush(640, 866, 1.36, 1, 1.02)
    b += fly(1100, 884, 1.8, -1, arm=[(54, -14), (112, -64)], arm2=[(10, 64), (20, 116)])
    b += girl(1300, 874, 1.15, -1, arm=[(10, 60), (30, 80)])
    b += line(850, 872, 1050, 864, "#a8acb4", 9) + rect(836, 860, 26, 22, "#c8a040", 3)  # the sabre on the sand
    b += notes(5, 760, 960, 160, 480, 12) + notes(6, 700, 1000, 830, 890, 5)
    return b


def child_handed():
    b = liman(2)
    b += town(260, 400, .55)
    b += path("M0 560 C200 548 360 560 520 556", "none", "#c8b080", 0)
    b += gent(330, 640, .5, 1, "cap", coat="#5a4a3a", arm=[(30, -20), (60, -60)]) + glow(370, 535, 40, "#ffffff", .9) + circ(372, 532, 12, "#f4f2ec", op(.8))
    b += tarantass(1180, 810, .82, 1)
    b += uhlan(1060, 864, 1.36, -1, arm=[(40, 40), (70, 60)])
    b += lady(930, 872, 1.36, -1, arm=[(40, 20), (90, 10)], arm2=[(30, 30), (70, 20)], tilt=6)
    b += fly(560, 884, 1.7, 1, arm=[(50, 60), (110, 70)], arm2=[(40, 70), (100, 80)])
    b += girl(770, 660, 1.4, 1, arm=[(10, 40), (-10, 60)])
    return b


def road_to_penza():
    b = vgrad(0, 0, W, 560, "#5a6a9a", "#d8907a", "#f6cf8a") + glow(1350, 430, 360, "#ffe0a0", .7) + circ(1350, 440, 46, "#ffe6a8")
    b += hill(440, "#8a6a6a", 11, 22) + hill(500, "#9a7a5a", 12, 14) + vgrad(0, 530, W, 370, "#b89a5a", "#6a5a34")
    b += path("M-40 900 C300 760 700 720 1000 640 C1200 590 1400 560 1600 548 L1600 590 C1400 600 1200 640 1040 700 C760 780 500 840 300 900 Z", "#d8b880")
    b += tufts(14, 600, 900, 40, "#8a7040") + dust(15, -40, 300, 640, 820, 6, "#e8cf9a", .3)
    ins = lady(-160, -130, .8, 1, sit=True, arm=[(30, 40), (50, 60)]) + girl(-96, -150, 1.0, 1) + uhlan(-50, -130, .82, -1, sit=True, arm=[(10, 60), (20, 100)])
    drv = fly(150, -150, .8, 1, sit=True, arm=[(40, 40), (90, 50)], arm2=[(40, 50), (90, 60)])
    b += tarantass(470, 800, 1.18, 1, ins, drv)
    b += "".join(bird(x, y, s) for x, y, s in ((300, 180, 1.2), (340, 200, 1), (900, 120, .9)))
    return b


def puffed_cheeks():
    b = wall("#c8b48a", "#b8a47a", "#4a3020", 640)
    b += window(1150, 110, 300, 340, ("#9cc4e0", "#e8eee0"), rain=False, seed=21, curtain="#6a3040", garden=True)
    b += table(380, 560, 360, 150, "#e8dcc4") + samovar(300, 560, .9) + cup(420, 560, 1.1) + notes(22, 450, 520, 540, 552, 3)
    b += rug(800, 860, 620, "#6a2a3c") + chair(560, 860, 1.3)
    b += uhlan(650, 872, 1.46, 1, arm=[(50, 20), (110, -6)], arm2=[(40, 20), (96, 0)])
    b += fly(1010, 880, 1.62, -1, arm=[(8, 62), (4, 120)], arm2=[(-8, 62), (-4, 120)]) + puff(1010, 880, 1.62, -1)
    return b


def penza_fair():
    b = vgrad(0, 0, W, 500, "#8cc0e4", "#d8eaf0", "#f4ead0") + glow(500, 90, 300, "#fff6d0", .45)
    b += hill(400, "#a8b098", 31, 10) + town(330, 420, .6) + town(700, 430, .4)
    b += path("M0 452 C400 440 800 470 1200 450 C1400 440 1500 446 1600 444 L1600 488 C1300 492 900 500 500 490 C300 486 100 492 0 490 Z", "#5a90b0")
    b += vgrad(0, 486, W, 414, "#c8bc80", "#8a8448") + tufts(33, 560, 900, 46, "#a89450")
    b += drove(34, 1180, 1600, 500, 590, 22, .16, .3) + drove(35, 40, 520, 500, 560, 12, .14, .22)
    b += "".join(yurt(x, y, s, col=c) for x, y, s, c in ((140, 560, .42, "#d8ccb0"), (560, 548, .36, "#c8bca0"), (720, 556, .4, "#ddd0b4"), (1450, 600, .5, "#d0c4a8")))
    b += yurt(1120, 650, .9, motley=True)
    b += crowd(36, 780, 1400, 690, 8, .68, .25)
    b += felt(1000, 770, 180)
    b += dzhangar(1000, 770, 1.0, -1, sit=True, legs=legs_cross, arm=[(30, 50), (40, 90)])
    b += acq(160, 884, 1.42, 1, arm=[(50, -10), (110, -40)])
    b += fly(400, 890, 1.55, 1, arm=[(20, 60), (30, 110)])
    return b


def khan_and_mare():
    b = steppe(seed=41, hy=470, ground=("#c8b878", "#9a8e52"))
    b += yurt(330, 700, 1.25, motley=True) + drove(42, 1200, 1600, 480, 540, 10, .14, .22)
    b += crowd(43, 80, 660, 760, 6, .86, .3) + crowd(44, 1220, 1560, 760, 4, .86, .4)
    b += felt(560, 820, 200)
    b += horse(1180, 830, 1.18, -1, "#f0ece2").replace(f'stroke="{INK}" stroke-width="18"', 'stroke="#d8d0c0" stroke-width="18"').replace(f'stroke="{INK}" stroke-width="16"', 'stroke="#d8d0c0" stroke-width="16"')
    b += tat(1330, 820, 1.0, -1, coat="#3a5a8a", arm=[(30, 40), (60, 20)])
    b += dzhangar(700, 860, 1.5, 1, arm=[(50, 30), (100, 54)])
    hx, hy = at(700, 860, 1.5, 1, 100, body_y(1.12)[1] + 54)
    b += line(hx, hy, 980, hy + 12, "#3a2618", 6) + path(f"M980 {hy+12:.0f} q30 16 10 40", "none", "#3a2618", 4)
    b += fly(1500, 896, 1.5, -1, arm=[(10, 60), (14, 116)])
    return b


def mare_in_flight():
    b = steppe(sky=("#9cc8e4", "#e4eee8", "#f4e8c4"), seed=51, hy=460, ground=("#d8c488", "#a8945a"))
    b += path("M800 470 C1000 466 1300 474 1600 468 L1600 482 C1300 486 1000 482 800 484 Z", "#6a98b8")
    b += rider(1340, 474, .34, -1, lambda x, y, s, f, legs=None: bakshey(x, y, s, f, legs=legs, arm=[(20, -60), (30, -130)]), "#1c1418", run=True, lean=8)
    b += dust(52, 200, 900, 520, 720, 26, "#ecdcb2", .6)
    b += rider(980, 720, 1.05, 1, lambda x, y, s, f, legs=None: tat(x, y, s, f, coat="#3a5a8a", legs=legs, arm=[(50, 40), (90, 70)]), "#f2eee6", run=True, mane="#d8d0c0", lean=24)
    b += ell(1000, 742, 220, 16, "#6a5a30", op(.3))
    b += crowd(53, 120, 560, 640, 6, .62, .3)
    b += fly(230, 900, 1.5, 1, arm=[(40, 0), (70, -40)])
    return b


def two_riders():
    b = steppe(seed=61, hy=470, ground=("#cabb7c", "#9a8a50"))
    b += yurt(160, 640, .8, motley=True) + drove(62, 1300, 1600, 490, 540, 8, .14, .2)
    b += horse(560, 700, .72, 1, "#1c1418") + horse(1430, 710, .74, -1, "#a8582c").replace(f'stroke="{INK}" stroke-width="18"', 'stroke="#f0dca0" stroke-width="18"').replace(f'stroke="{INK}" stroke-width="16"', 'stroke="#f0dca0" stroke-width="16"')
    b += crowd(63, 640, 1320, 720, 6, .74, .4)
    b += felt(330, 800, 150) + dzhangar(330, 800, 1.0, 1, sit=True, legs=legs_cross, arm=[(30, 50), (50, 80)])
    b += horse(1190, 820, 1.1, -1, "#f0ece2").replace(f'stroke="{INK}" stroke-width="18"', 'stroke="#d8d0c0" stroke-width="18"').replace(f'stroke="{INK}" stroke-width="16"', 'stroke="#d8d0c0" stroke-width="16"')
    b += bakshey(790, 870, 1.5, 1, arm=[(40, -20), (80, -80)]) + peel(790, 870, 1.5, 1)
    b += chepkun(1080, 880, 1.48, -1, arm=[(50, 30), (96, 40)])
    b += fly(120, 900, 1.36, 1)
    return b


def pulled_apart():
    b = steppe(seed=71, hy=460, sky=("#94c0e0", "#dce8ec", "#f2e2bc"), ground=("#c8b474", "#968650"))
    b += drove(72, 0, 400, 480, 530, 9, .14, .2)
    b += crowd(73, 300, 1400, 690, 10, .7, .6)
    b += felt(1060, 712, 120) + dzhangar(1060, 712, .78, -1, sit=True, legs=legs_cross, arm=[(30, 50), (50, 80)])
    b += horse(860, 790, 1.0, 1, "#f0ece2").replace(f'stroke="{INK}" stroke-width="18"', 'stroke="#d8d0c0" stroke-width="18"').replace(f'stroke="{INK}" stroke-width="16"', 'stroke="#d8d0c0" stroke-width="16"')
    b += tat(330, 866, 1.42, 1, coat="#2c6a4c", arm=[(50, 40), (96, 50)], arm2=[(40, 50), (90, 60)]) + tat(220, 880, 1.36, 1, coat="#c8902c", arm=[(50, 30), (100, 40)])
    b += bakshey(520, 870, 1.5, 1, coat="#e8dcc0", arm=[(60, -10), (120, -30)], arm2=[(40, 0), (100, -10)]) + peel(520, 870, 1.5, 1)
    b += tat(1330, 870, 1.42, -1, coat="#6a3a6a", arm=[(50, 40), (96, 50)], arm2=[(40, 50), (90, 60)]) + tat(1450, 884, 1.36, -1, coat="#3a5a8a", arm=[(50, 30), (100, 40)])
    b += chepkun(1170, 880, 1.48, -1, coat="#e8dcc0", arm=[(60, -10), (120, -36)], arm2=[(40, 0), (100, -14)])
    b += robe_heap(760, 880, 1.1) + saddle(940, 870, 1.1)
    return b


def equal_whips():
    b = steppe(seed=81, hy=450, sky=("#9ab8d8", "#e6dcc8", "#f4d8a0"), ground=("#c4b070", "#8e7e46"), sun=(1300, 200, 300, "#fff0c0", .5))
    b += yurt(1380, 600, .7, motley=True) + yurt(180, 580, .5)
    b += crowd(82, 120, 1500, 676, 13, .74, .75)
    b += tat(800, 720, 1.0, 1, coat="#5a4a6a", beard=("#cfc8bc", 40), moust=None, arm=[(56, -40), (76, -116)], arm2=[(-40, -40), (-60, -116)])
    _, sh, _ = body_y(1.0)
    for dx, ang in ((-60, -80), (76, -100)):
        hx, hy = at(800, 720, 1.0, 1, dx, sh - 120)
        b += nagaika(hx, hy, ang, .9)
    b += robe_heap(300, 820, .9) + robe_heap(1310, 826, .9, ("#3a6a4a", "#c8a040"))
    b += chepkun(605, 850, 1.5, 1, bare=True, sit=True, legs=legs_floor, arm=[(64, 40), (126, 60)], arm2=[(-20, 70), (-30, 116)])
    b += bakshey(995, 850, 1.5, -1, bare=True, sit=True, legs=legs_floor, arm=[(64, 40), (126, 60)], arm2=[(-20, 70), (-30, 116)])
    return b


def the_wager():
    b = vgrad(0, 0, W, 520, "#6a7aa8", "#e8a878", "#f8d898") + glow(1180, 380, 420, "#ffe0a0", .6) + circ(1180, 390, 50, "#ffe8b0")
    b += hill(450, "#8a7a6a", 91, 10) + vgrad(0, 470, W, 430, "#b8a06a", "#7a6a3a") + tufts(92, 620, 900, 40, "#9a8040")
    b += "".join(yurt(x, y, s, col="#c8b49a") for x, y, s in ((200, 520, .4), (380, 512, .32), (1460, 530, .45)))
    # the duel far off, half hidden by the ring of backs: two whips up against the sky
    for x, fl, ang in ((770, 1, -120), (850, -1, -60)):
        b += tat(x, 640, .42, fl, bare=True, sit=True, legs=legs_floor, skin="#c89a70", capcol="#2a1c16", arm=[(30, -40), (40, -100)])
    b += nagaika(778, 552, -100, .5) + nagaika(842, 552, -80, .5)
    b += crowd(93, 560, 1060, 676, 9, .56, .7)
    b += crowd(94, 420, 1240, 712, 9, .66, .6)
    b += felt(1330, 712, 110) + dzhangar(1330, 712, .7, -1, sit=True, legs=legs_cross) + pipe(1300, 560, .6, -1)
    b += gent(250, 880, 1.36, 1, "peak", coat="#4a5a70", arm=[(40, 30), (80, 20)]) + circ(360, 640, 8, "#e8c050")
    b += gent(520, 884, 1.32, -1, "top", coat="#3a3a44", arm=[(40, 30), (90, 30)])
    b += acq(1000, 890, 1.4, -1, arm=[(50, -20), (100, -60)])
    b += fly(1230, 896, 1.52, -1)
    return b


def connoisseur():
    b = vgrad(0, 0, W, 540, "#7080b0", "#e4a884", "#f6d6a0") + glow(300, 300, 380, "#ffe0a0", .5)
    b += hill(470, "#8a7a6a", 101, 10) + vgrad(0, 490, W, 410, "#b8a06a", "#7a6a3a")
    b += yurt(1400, 560, .6, motley=True)
    b += nagaika(760, 420, -110, .7) + nagaika(880, 420, -70, .7)
    b += crowd(102, 300, 1300, 650, 12, .9, .7)
    b += tufts(103, 700, 900, 30, "#9a8040")
    b += acq(560, 900, 1.6, 1, arm=[(40, -30), (60, -110)], arm2=[(20, 60), (30, 110)]) + circ(*at(560, 900, 1.6, 1, 60, body_y()[1] - 120), 9, "#d8d8d0")
    b += fly(940, 904, 1.66, -1, arm=[(20, 60), (40, 100)])
    return b


def chepkun_rides_off():
    b = vgrad(0, 0, W, 520, "#4a4a80", "#d8806a", "#f6c47a") + glow(1250, 420, 420, "#ffd890", .7) + circ(1250, 440, 58, "#ffe0a0")
    b += hill(460, "#6a5070", 111, 14) + hill(500, "#8a6a5a", 112, 8) + vgrad(0, 520, W, 380, "#a88a5a", "#5a4a2a") + tufts(113, 600, 900, 36, "#7a6a3a")
    b += "".join(yurt(x, y, s, col="#b8a48a") for x, y, s in ((140, 560, .5), (330, 548, .38)))
    m = horse(0, 0, 1, 1, "#f0ece2").replace(f'stroke="{INK}" stroke-width="18"', 'stroke="#d8d0c0" stroke-width="18"').replace(f'stroke="{INK}" stroke-width="16"', 'stroke="#d8d0c0" stroke-width="16"')
    m += path("M-90 -190 C-60 -214 40 -214 70 -194 L64 -150 L-84 -150 Z", "#3a6a4a") + path("M-60 -200 L50 -200", "none", "#e8c050", 4)
    m += path("M-96 -226 L-150 -180 L-140 -140", "none", "#6a3a2a", 24) + ell(-150, -136, 20, 8, INK)
    m += ell(-6, -230, 96, 30, "#c8a860") + ell(-6, -240, 80, 14, "#d8bc7a") + circ(100, -240, 27, "#d8bc7a") + path("M74 -252 Q100 -286 126 -252 Z", "#1a2a3a") + rect(74, -256, 52, 7, "#c8a040")
    m += path("M70 -222 L92 -170", "none", "#c8a860", 18) + circ(94, -164, 10, "#c8a860")
    b += g(m, 1000, 700, 1.0)
    b += crowd(114, 560, 900, 700, 5, .66, .8)
    b += fly(620, 880, 1.48, 1, arm=[(6, 64), (0, 118)])
    b += dzhangar(260, 890, 1.56, 1, arm=[(40, 40), (64, 20)]) + pipe(*at(260, 890, 1.56, 1, 64, body_y(1.12)[1] + 20), 1.3, 1)
    return b


# ================================================================ CHAPTER VI
def bay_colt():
    b = vgrad(0, 0, W, 520, "#8ab0d8", "#f0dcb0", "#f8e2a8") + glow(240, 220, 380, "#fff0c0", .6)
    b += hill(460, "#a89a7a", 121, 8) + vgrad(0, 480, W, 420, "#d4bc78", "#9a8448") + tufts(122, 560, 900, 50, "#b09040")
    b += yurt(1350, 560, .7, motley=True) + crowd(123, 1100, 1560, 600, 8, .56, .4)
    b += dust(124, 120, 600, 620, 700, 8, "#ecdcb0", .35)
    b += ell(820, 760, 220, 16, "#6a5a30", op(.28))
    b += rider(780, 690, 1.05, 1, lambda x, y, s, f, legs=None: tat(x, y, s, f, coat="#8a2a30", legs=legs, arm=[(50, 40), (90, 70)]), "#3a1e14", run=True, lean=22)
    b += corncrake(240, 820, 1.4) + tufts(125, 820, 900, 20, "#8a7030")
    return b


def savakirei_challenge():
    b = steppe(seed=131, hy=470, sky=("#8ab8e0", "#e2ece8", "#f4e2b8"), ground=("#c8b478", "#968650"))
    b += yurt(280, 640, .85, motley=True) + felt(480, 700, 120) + dzhangar(480, 700, .76, 1, sit=True, legs=legs_cross) + pipe(500, 560, .5, 1)
    b += gent(110, 840, 1.18, -1, "top", coat="#3a3a44") + gent(230, 850, 1.2, -1, "peak", coat="#4a5a70")
    b += crowd(132, 760, 1260, 690, 6, .7, .5)
    b += rider(1460, 690, .7, -1, lambda x, y, s, f, legs=None: tat(x, y, s, f, coat="#8a2a30", legs=legs), "#3a1e14", hs=1.0)
    b += savakirei(560, 870, 1.55, 1, arm=[(30, -50), (40, -120)])
    b += uhlan(900, 870, 1.42, -1, arm=[(30, 60), (50, 100)])
    b += fly(1120, 884, 1.58, -1, arm=[(60, 40), (130, 50)])
    return b


def before_the_duel():
    b = vgrad(0, 0, W, 520, "#4a5088", "#c87a74", "#f0b878") + glow(800, 470, 460, "#ffcf90", .55)
    b += hill(460, "#5a4a64", 141, 10) + vgrad(0, 480, W, 420, "#9a8058", "#4e4028") + tufts(142, 620, 900, 30, "#6a5a30")
    b += yurt(1440, 590, .6, motley=True) + yurt(150, 580, .5, col="#b8a88a")
    b += crowd(143, 140, 1460, 680, 13, .72, .8)
    b += uhlan(260, 800, 1.1, 1) + felt(1250, 760, 120) + dzhangar(1250, 760, .8, -1, sit=True, legs=legs_cross)
    b += tat(800, 720, 1.0, 1, coat="#5a4a6a", beard=("#cfc8bc", 40), moust=None, arm=[(40, 40), (40, 70)], arm2=[(30, 40), (34, 76)])
    b += savakirei(610, 852, 1.5, 1, bare=True, sit=True, legs=legs_floor, arm=[(64, 40), (126, 60)], arm2=[(-20, 70), (-30, 116)])
    b += fly(990, 852, 1.5, -1, coat=SKIN, shirt=SKIN, sit=True, legs=legs_floor, arm=[(64, 40), (122, 66)], arm2=[(-20, 70), (-30, 116)])
    for x, fl, tl in ((610, 1, .86), (990, -1, 1.05)):
        hx, hy = at(x, 852 + 78 * 1.5, 1.5, fl, -30, -100 - 122 * tl + 116)
        b += nagaika(hx, hy, 100 if fl == 1 else 80, .75)
    return b


def hidden_by_tatars():
    b = vgrad(0, 0, W, 520, "#20284a", "#6a5a7a", "#c88a6a") + glow(1200, 480, 400, "#f0a070", .45)
    b += hill(460, "#3a3448", 151, 10) + vgrad(0, 480, W, 420, "#6a5a48", "#2e281c") + tufts(152, 620, 900, 30, "#4a4028")
    b += "".join(yurt(x, y, s, col="#8a7a6a", lit=True) for x, y, s in ((1100, 560, .45), (1300, 548, .38)))
    b += horse(1460, 760, .9, 1, "#3a2418") + horse(1380, 740, .8, 1, "#6a4a30")
    b += gent(150, 870, 1.42, 1, "top", coat="#2a2a34", arm=[(50, -20), (110, -40)]) + gent(320, 880, 1.36, 1, "peak", coat="#4a5a70", arm=[(30, -50), (40, -120)])
    b += fly(960, 880, 1.6, 1, arm=[(20, 60), (40, 100)])
    r = R(153)
    for x, y, fl, col in ((760, 884, 1, "#a8442c"), (860, 900, 1, "#2c6a4c"), (1080, 896, -1, "#c8902c"), (1180, 884, -1, "#6a3a6a"), (700, 900, 1, "#3a5a8a"), (1010, 912, 1, "#8a2a30")):
        b += tat(x, y, 1.32 + r.uniform(-.05, .05), fl, coat=col, arm=[(44, 50), (84, 70)])
    return b


def steppe_doctor():
    b = steppe(sky=("#a8c8e0", "#f0ecdc", "#f6e6c0"), seed=161, hy=480, far="#c8b890", ground=("#dcc890", "#b09a60"), tuftcol="#a89050")
    b += glow(1250, 140, 300, "#fff8d8", .6)
    b += "".join(yurt(x, y, s, col=c) for x, y, s, c in ((1120, 640, .9, "#d8ccb0"), (1380, 610, .7, "#ccc0a2"), (180, 580, .5, "#d0c4a6")))
    b += "".join(sheep(x, y, s, f) for x, y, s, f in ((240, 700, .7, 1), (330, 720, .75, -1), (420, 704, .7, 1), (150, 730, .8, 1), (520, 726, .72, -1)))
    b += horse(600, 860, 1.25, 1, "#7a4a2c")
    b += fly_steppe(910, 880, 1.55, -1, arm=[(50, 20), (112, 0)], arm2=[(40, 50), (90, 40)])
    b += sack(1080, 880, 1.1) + "".join(rect(x, y, 18, 40, "#7a8a4a", 4) for x, y in ((1050, 760), (1076, 770)))
    b += tatwoman(1260, 880, 1.36, -1, arm=[(20, 50), (30, 90)]) + tatwoman(1400, 880, 1.3, -1, dress="#2c5a7a", scarf="#c84a3a") + child(1340, 880, 1.2, -1, col="#c8902c", hair="#2a1c16")
    return b


def lost_in_steppe():
    b = vgrad(0, 0, W, 560, "#c8d0d0", "#f4ead0", "#f8e0b0") + glow(800, 120, 420, "#fffae0", .8) + circ(800, 120, 40, "#fffbe8")
    b += path("M0 520 L1600 516 L1600 900 L0 900 Z", "#d8c48a") + vgrad(0, 530, W, 370, "#d8c48a", "#a8904e") + rect(0, 500, W, 30, "#f4ead0", 0, op(.5))
    b += tufts(171, 560, 900, 60, "#9a8040")
    b += "".join(rider(x, 532, .16, -1, lambda xx, yy, s, f, legs=None: tat(xx, yy, s, f, legs=legs, coat="#5a3a2a"), "#3a2418") for x in (1350, 1400, 1440))
    b += dust(172, 1380, 1520, 520, 540, 5, "#f0e2c0", .5)
    b += bird(600, 300, 1.3) + bird(1000, 260, 1.1)
    b += fly_steppe(560, 800, 1.25, 1, arm=[(30, -30), (20, -70)])
    b += ell(600, 806, 90, 12, "#6a5a30", op(.25))
    return b


def ankle_walk():
    b = steppe(sky=("#9cc4e0", "#e8efe6", "#f6e8c8"), seed=181, hy=470, ground=("#cdbb80", "#9a8a54"))
    b += "".join(yurt(x, y, s, col=c) for x, y, s, c in ((300, 690, 1.1, "#d8ccb0"), (900, 590, .6, "#cfc2a4"), (1480, 600, .55, "#d2c6a8")))
    b += drove(182, 1000, 1500, 490, 540, 8, .14, .22)
    b += tat(1030, 870, 1.4, -1, coat="#2c6a4c", arm=[(40, -20), (70, -50)], arm2=[(40, -10), (66, -40)]) + tat(1250, 880, 1.36, -1, coat="#a8442c", arm=[(30, 40), (60, 70)])
    b += tatwoman(1420, 884, 1.3, -1)
    b += fly_steppe(720, 884, 1.56, 1, legs=legs_bowed, arm=[(40, 40), (70, 100)])
    hx, hy = at(720, 884, 1.56, 1, 70, body_y(1.05)[1] + 100)
    b += line(hx + 4, hy - 30, hx + 30, 884, "#5a3a20", 9)
    return b


def natasha_skullcap():
    b = rect(0, 0, W, H, "#3a2420")
    for i in range(-4, 26):
        b += line(i * 70, 120, i * 70 + 200, 640, "#7a5434", 5) + line(i * 70 + 200, 120, i * 70, 640, "#7a5434", 5)
    b += rect(0, 0, W, 130, "#2a1a16") + "".join(line(800, -200, x, 130, "#8a6440", 7) for x in range(-200, 1900, 110)) + ell(800, 40, 120, 40, "#1a1830") + circ(760, 30, 3, "#f4efe0") + circ(840, 46, 2, "#f4efe0")
    b += rect(100, 180, 340, 400, "#8a2a30") + rect(120, 200, 300, 360, "none", 0, 'stroke="#e8b040" stroke-width="8"') + "".join(path(f"M{270} {240+i*80} l60 30 l-60 30 l-60 -30 Z", "#1a3a6a") for i in range(4))
    b += rect(1140, 200, 320, 380, "#2a4a6a") + rect(1160, 220, 280, 340, "none", 0, 'stroke="#e8b040" stroke-width="8"')
    b += vgrad(0, 620, W, 280, "#6a2a28", "#2a1414") + rug(800, 800, 640, "#8a3a30")
    b += glow(800, 640, 520, "#ffb860", .5) + g(path("M-60 0 L60 0 L40 -20 L-40 -20 Z", "#3a2a24") + path("M-28 -16 C-34 -60 -8 -80 0 -120 C14 -80 36 -56 26 -16 Z", "#ffb040") + path("M-12 -16 C-14 -40 0 -54 0 -80 C8 -56 18 -40 12 -16 Z", "#ffe890"), 800, 700, 1.0)
    b += path("M800 560 C780 400 830 300 800 120", "none", "#cfc8c0", 16, op(.18))
    b += rect(120, 770, 250, 90, "#6a3a5a", 24) + rect(110, 830, 280, 46, "#c8a040", 18)
    b += woman(250, 836, 1.3, 1, dress="#4a3a5a", hair="#6a8a6a", style="scarf", sit=True, arm=[(40, 60), (60, 80)], tilt=6)
    b += fly_steppe(560, 880, 1.5, 1, capcol=None, sit=True, legs=legs_cross, arm=[(60, -20), (120, -60)])
    b += natasha(1070, 880, 1.12, 1, arm=[(50, -40), (84, -100)], arm2=[(-30, 40), (-60, 60)], tilt=-6)
    hx, hy = at(1070, 880, 1.12, 1, 84, -252 - 100)
    b += g(path("M-30 16 Q4 -26 38 16 Z", "#3a1c24") + rect(-30, 12, 68, 9, "#c8a040"), hx - 6, hy - 22, 1.5)
    return b


def carried_off():
    b = starsky(191, 80, 540, "#0c1028", "#2c3060") + circ(1320, 120, 44, "#f4ecd0") + glow(1320, 120, 200, "#f4ecd0", .4)
    b += hill(470, "#1e2234", 192, 10) + vgrad(0, 490, W, 410, "#3a3a40", "#181820") + tufts(193, 600, 900, 30, "#3a3a34")
    b += "".join(yurt(x, y, s, col="#8a7a6a", lit=True) for x, y, s in ((140, 590, .6), (360, 570, .5), (560, 584, .55), (760, 566, .42)))
    for fx in (260, 470, 660):
        b += glow(fx, 600, 140, "#ff9a3a", .6) + g(path("M-24 0 C-30 -40 -6 -60 0 -90 C14 -60 34 -40 24 0 Z", "#ffb040") + path("M-10 0 C-12 -24 0 -36 0 -54 C8 -36 16 -24 10 0 Z", "#ffe890"), fx, 610, .7)
        b += "".join(tat(fx + dx, 616, .4, 1 if dx < 0 else -1, coat="#5a3a3a", arm=[(30, -40), (40, -90)]) for dx in (-70, 70))
    b += rider(1460, 760, .8, 1, lambda x, y, s, f, legs=None: tat(x, y, s, f, legs=legs, coat="#6a3a6a"), "#4a2c1c", run=True, lean=14)
    b += rider(1090, 800, .95, 1, lambda x, y, s, f, legs=None: tat(x, y, s, f, legs=legs, coat="#2c6a4c", beard=("#d8d4c8", 40), moust=None, trousers="#5a2a2c", capcol="#6a2a30"), "#e8e0d0", run=True, lean=12)
    b += rider(720, 840, 1.05, 1, lambda x, y, s, f, legs=None: fly_steppe(x, y, s, f, legs=legs), "#5a3a24", run=True, lean=14)
    return b


PICS = [("05a_notes_flung", notes_flung), ("05b_child_handed", child_handed), ("05c_road_to_penza", road_to_penza), ("05d_puffed_cheeks", puffed_cheeks),
        ("05e_penza_fair", penza_fair), ("05f_khan_and_mare", khan_and_mare), ("05g_mare_in_flight", mare_in_flight), ("05h_two_riders", two_riders),
        ("05i_pulled_apart", pulled_apart), ("05j_equal_whips", equal_whips), ("05k_the_wager", the_wager), ("05l_the_connoisseur", connoisseur),
        ("05m_chepkun_rides_off", chepkun_rides_off),
        ("06a_bay_colt", bay_colt), ("06b_savakirei", savakirei_challenge), ("06c_before_the_duel", before_the_duel), ("06d_hidden_by_tatars", hidden_by_tatars),
        ("06e_steppe_doctor", steppe_doctor), ("06f_lost_in_steppe", lost_in_steppe), ("06g_ankle_walk", ankle_walk), ("06h_natasha_skullcap", natasha_skullcap),
        ("06i_carried_off", carried_off)]

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for n, f in PICS:
        if only and not any(n.startswith(o) for o in only):
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(f()))
    print("ok")
