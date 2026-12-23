"""Recurring cast of «My Childhood». name(x, y, s, flip, ...), (x, y) = feet (on a seat or on the knees: the floor)."""
import math
from artlib import *

BLACK = "#17121a"
RED_GOLD, GREYRED = "#c8752c", "#a89070"


def pts(a, sh, x0=0, dy=16):
    return f"M{x0} {sh+dy:.0f} L{x0+a[0][0]} {sh+a[0][1]:.0f} L{x0+a[1][0]} {sh+a[1][1]:.0f}"


# ------------------------------------------------------------- grandmother Akulina Ivanovna: big, round, soft, black hair
def gran_head(x, y, loose=False, sing=False, sad=False, closed=False):
    b = ""
    if loose:
        b += path(f"M{x-30} {y-20} C{x-84} {y+20} {x-64} {y+90} {x-78} {y+150} C{x-40} {y+164} {x-6} {y+150} {x-4} {y+120} L{x+4} {y} Z", "#1a141c")
    else:
        b += circ(x - 30, y - 6, 21, "#1a141c")
    b += rect(x - 14, y + 18, 28, 26, SKIN2) + ell(x, y, 34, 36, SKIN)
    if closed:
        b += path(f"M{x+5} {y-5} q7 5 14 0", "none", INK, 3.5)
    else:
        b += circ(x + 13, y - 5, 4.6, "#221418") + circ(x + 14.5, y - 6.5, 1.5, "#ffffff")
    b += path(f"M{x+3} {y-15} q10 -7 22 -1", "none", BLACK, 4)
    b += ell(x + 31, y + 6, 11, 10, "#dc9a80") + circ(x + 35, y + 6, 5, "#cf7f6c")
    b += circ(x + 9, y + 13, 7, "#e08a74", op(.35))
    if sing:
        b += ell(x + 22, y + 23, 6, 7, "#5a2420")
    elif sad:
        b += path(f"M{x+12} {y+25} q9 -5 18 0", "none", "#7a3028", 3.5)
    else:
        b += path(f"M{x+10} {y+20} q10 9 21 0", "none", "#7a3028", 3.5)
    b += path(f"M{x-32} {y+14} C{x-48} {y-40} {x+4} {y-56} {x+32} {y-24} C{x+12} {y-30} {x-6} {y-26} {x-12} {y+22} Z", "#1a141c")
    b += path(f"M{x-24} {y-28} C{x-10} {y-52} {x+22} {y-46} {x+30} {y-26} C{x+8} {y-38} {x-8} {y-36} {x-24} {y-28} Z", "#3a2a44")
    b += path(f"M{x-22} {y-18} q14 -14 34 -12", "none", "#4a4058", 2.5)
    return b


def gran(x, y, s=1.0, flip=1, dress="#2a2430", flower="#8a5a6a", sit=False, seat=None, arm=None, arm2=None, tilt=0, loose=False, sing=False, sad=False, closed=False, apron=False):
    hip = -108 if sit else -144
    sh = hip - 116
    b = ""
    a2 = arm2 or [(-22, 66), (20, 96)]
    a = arm or [(26, 68), (48, 100)]
    if sit and seat:
        b += rect(-72, -108, 118, 20, seat, 6) + rect(-72, -96, 14, 96, seat) + rect(32, -96, 14, 96, seat)
    b += path(pts(a2, sh, -8, 20), "none", dress, 30) + circ(a2[1][0] - 8, sh + a2[1][1], 13, SKIN)
    if sit:
        skirt = f"M-58 {hip-16} L30 {hip-18} C80 {hip-16} 118 {hip+0} 122 {hip+34} C126 -60 130 -26 134 0 L-70 0 C-66 -40 -86 {hip+20} -58 {hip-16} Z"
    else:
        skirt = f"M-56 {hip-18} L52 {hip-18} C78 -100 80 -40 96 0 L-98 0 C-82 -40 -84 -100 -56 {hip-18} Z"
    b += path(skirt, dress)
    r = R(7)
    for _ in range(34):
        fx, fy = r.uniform(-60, 80 if not sit else 108), r.uniform(hip + 20, -14)
        b += circ(fx, fy, 3.4, flower, op(.8))
    b += path(f"M-30 {sh-2} C10 {sh-20} 56 {sh+6} 60 {sh+50} C78 {hip-44} 60 {hip-10} 50 {hip-6} L-56 {hip-4} C-72 {hip-50} -70 {sh+20} -30 {sh-2} Z", dress)
    if apron:
        b += path(f"M8 {hip-12} L56 {hip-12} L80 -26 L4 -26 Z", "#d8d0c0")
    b += path(f"M-14 {sh-2} Q12 {sh+24} 34 {sh+2}", "none", "#e8dcc8", 6)
    b += path(f"M-52 {hip-8} Q0 {hip+2} 52 {hip-10}", "none", "#00000050", 8)
    hd = gran_head(6, sh - 36, loose, sing, sad, closed)
    b += f'<g transform="rotate({tilt} 6 {sh})">{hd}</g>' if tilt else hd
    b += path(pts(a, sh, 8, 22), "none", dress, 32) + circ(a[1][0] + 8, sh + a[1][1], 14, SKIN)
    return g(b, x, y, s, flip)


def gran_kneel(x, y, s=1.0, flip=1, dress="#2a2430", arm=None, arm2=None, loose=False, tilt=0, closed=False):
    sh = -198
    a = arm or [(30, 66), (36, 40)]
    a2 = arm2 or [(20, 54), (68, 34)]
    b = path(pts(a2, sh, -4, 20), "none", dress, 28) + circ(a2[1][0] - 4, sh + a2[1][1], 13, SKIN)
    b += path("M-40 -96 C-90 -80 -150 -30 -170 0 L96 0 C108 -36 80 -66 46 -92 Z", dress)
    r = R(9)
    b += "".join(circ(r.uniform(-120, 60), r.uniform(-50, -10), 3.4, "#8a5a6a", op(.8)) for _ in range(20))
    b += path(f"M-30 {sh-2} C10 {sh-20} 56 {sh+6} 58 {sh+50} C66 -110 56 -86 46 -80 L-52 -76 C-70 -110 -68 {sh+20} -30 {sh-2} Z", dress)
    hd = gran_head(6, sh - 36, loose, closed=closed)
    b += f'<g transform="rotate({tilt} 6 {sh})">{hd}</g>' if tilt else hd
    b += path(pts(a, sh, 8, 22), "none", dress, 30) + circ(a[1][0] + 8, sh + a[1][1], 13, SKIN)
    return g(b, x, y, s, flip)


# ------------------------------------------------------------- grandfather Vasily Kashirin: small, dry, red-gold beard
def ded(x, y, s=1.0, flip=1, shirt="#8a4a56", vest="#242026", trousers="#3a343c", hair=RED_GOLD, sit=False, arm=None, arm2=None, tilt=0, seat=None, bare=False):
    s *= .84
    b = man(x, y, s, flip, coat=shirt, shirt=shirt, trousers=trousers, hair=hair, style="short", beard=(hair, 52), moust=hair, sit=sit,
            arm=arm or [(20, 60), (34, 106)], arm2=arm2, wide=.82, tall=.94, tilt=tilt, seat=seat, headk=1.04)
    hip = -100 if sit else -140 * .94
    sh = hip - 122 * .94
    v = path(f"M-22 {sh+2:.0f} L2 {sh+50:.0f} L24 {sh+2:.0f} C38 {sh+44:.0f} 32 {hip-20:.0f} 30 {hip+8:.0f} L-31 {hip+8:.0f} C-34 {hip-44:.0f} -34 {sh+30:.0f} -22 {sh+2:.0f} Z", vest)
    v += "".join(circ(8, sh + 62 + i * 18, 3, GOLD) for i in range(3))
    a = arm or [(20, 60), (34, 106)]
    v += path(pts(a, sh), "none", shirt, 22) + hand(a[1][0], sh + a[1][1])
    if not bare:
        v += path(f"M30 {sh-43:.0f} L44 {sh-31:.0f} L29 {sh-28:.0f} Z", SKIN)
    return b + (g(v, x, y, s, flip) if vest else "")


# ------------------------------------------------------------- the boy Alyosha Peshkov
def alyosha(x, y, s=1.0, flip=1, col="#b0482e", sit=False, arm=None, arm2=None, tilt=0, trousers="#35405a", hair="#4a2c1c", seat=None, sad=False):
    k = s * .64
    b = man(x, y, k, flip, coat=col, shirt=col, trousers=trousers, hair=hair, style="short", sit=sit, arm=arm or [(16, 58), (26, 104)],
            arm2=arm2, wide=.92, tall=.8, tilt=tilt, seat=seat, headk=1.36)
    hip = -100 if sit else -112
    sh = hip - 122 * .8
    v = path(f"M-34 {hip-6} L32 {hip-6}", "none", "#e8c870", 8) + path(f"M24 {hip-6} q6 16 2 32", "none", "#e8c870", 5)
    a = arm or [(16, 58), (26, 104)]
    v += path(pts(a, sh), "none", col, 23) + hand(a[1][0], sh + a[1][1])
    return b + g(v, x, y, k, flip)


def child(x, y, s=1.0, flip=1, col="#4a6a54", hair="#c89a50", sit=False, arm=None, arm2=None, **kw):
    return alyosha(x, y, s, flip, col=col, hair=hair, sit=sit, arm=arm, arm2=arm2, **kw)


# ------------------------------------------------------------- mother Varvara: tall, straight, a crown of fair braids
def mother(x, y, s=1.0, flip=1, dress="#a8322e", sit=False, arm=None, arm2=None, tilt=0, seat=None, kika=False, loose=False):
    s *= 1.08
    hip = -108 if sit else -140
    sh = hip - 112
    pre = ""
    if loose:
        pre = path(f"M-16 {sh-60} C-56 {sh-40} -40 {sh+30} -50 {sh+66} C-26 {sh+76} -8 {sh+60} -6 {sh+30} L8 {sh-40} Z", "#d8aa54")
        pre = g(pre, x, y, s, flip)
    b = woman(x, y, s, flip, dress=dress, hair="#d8aa54", style="bun" if not loose else "short", sit=sit, arm=arm, arm2=arm2, tilt=tilt, seat=seat, wide=1.0)
    hx, hy = 5, sh - 38
    cr = ""
    if kika:
        cr = path(f"M{hx-26} {hy-18} C{hx-28} {hy-60} {hx+22} {hy-68} {hx+28} {hy-22} Q{hx} {hy-30} {hx-26} {hy-18} Z", "#2c4a8a")
        cr += "".join(circ(hx - 22 + i * 8, hy - 22 - (3 - abs(i - 3)) * 2, 3.6, "#f4f0e8") for i in range(7)) + circ(hx + 2, hy - 46, 7, GOLD)
    elif not loose:
        cr = "".join(ell(hx - 24 + i * 11, hy - 27 - (2.2 - abs(i - 2.2)) * 5, 9, 8, "#e4ba62", 'stroke="#a87c34" stroke-width="2"') for i in range(5))
    if cr and tilt:
        cr = f'<g transform="rotate({tilt} {hx} {hy+20})">{cr}</g>'
    return pre + b + (g(cr, x, y, s, flip) if cr else "")


# ------------------------------------------------------------- others
def boots(x, y, s, flip, sit=False, col=BLACK):
    if sit:
        b = path("M87 -62 L89 -10", "none", col, 38) + ell(104, -7, 30, 11, col)
    else:
        b = path("M-17 -62 L-18 -10", "none", col, 36) + path("M20 -62 L22 -10", "none", col, 36) + ell(-8, -7, 28, 11, col) + ell(32, -7, 28, 11, col)
    return g(b, x, y, s, flip)


def curls(x, y, col, r=12, rad=28):
    return "".join(circ(x + rad * math.cos(a), y + rad * math.sin(a), r, col) for a in (math.radians(d) for d in range(150, 345, 24)))


def tsyganok(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, shirt="#dca42c", tilt=0, **k):
    b = man(x, y, s, flip, coat=shirt, shirt=shirt, trousers="#2a2430", hair="#141014", style="short", moust="#141014", sit=sit, arm=arm, arm2=arm2, wide=1.16, tilt=tilt, **k)
    hip = -100 if sit else -140
    sh = hip - 122
    c = curls(5, sh - 40, "#141014", 13, 27) + path(f"M-42 {hip-4} L40 {hip-4}", "none", "#3a6a4a", 11)
    return b + g(c, x, y, s, flip) + boots(x, y, s, flip, sit)


def grigory(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, apron=True, **k):
    k.setdefault("coat", "#4a4a56")
    b = man(x, y, s, flip, hair="#8a8680", style="bald", beard=("#9a968e", 76), moust="#9a968e", sit=sit, arm=arm, arm2=arm2, wide=.92, tall=1.1, apron=apron, **k)
    sh = (-100 if sit else -154) - 134
    gl = circ(20, sh - 43, 9, "#17121a") + path(f"M12 {sh-45:.0f} L-12 {sh-40:.0f}", "none", INK, 3)
    return b + g(gl, x, y, s, flip)


def good(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, tilt=0, **k):
    b = man(x, y, s, flip, coat="#9a5a2c", trousers="#77767c", hair="#1a1418", style="long", beard=("#1a1418", 44), moust="#1a1418", sit=sit, arm=arm, arm2=arm2, wide=.82, tilt=tilt, shirt="#cfc8b8", **k)
    sh = (-100 if sit else -140) - 122
    gl = circ(19, sh - 44, 10, "none", 'stroke="#2a2a30" stroke-width="3"') + path(f"M9 {sh-45:.0f} L-12 {sh-42:.0f} M29 {sh-44:.0f} l6 0", "none", "#2a2a30", 3)
    return b + g(f'<g transform="rotate({tilt} 6 {sh-20})">{gl}</g>', x, y, s, flip)


def petr(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, pipe=True):
    s *= .76
    b = man(x, y, s, flip, coat="#5a5a46", trousers="#3a342c", hair="#a8a49c", style="short", beard=("#b8b4ac", 48), moust="#b8b4ac", sit=sit, arm=arm, arm2=arm2, wide=.86, tall=.9, headk=1.12, shirt="#b86a4a")
    sh = (-100 if sit else -126) - 110
    c = path(f"M-24 {sh-58:.0f} C-22 {sh-92:.0f} 30 {sh-90:.0f} 32 {sh-62:.0f} L52 {sh-56:.0f} L-24 {sh-52:.0f} Z", "#2e2a2c") + curls(4, sh - 40, "#a8a49c", 8, 26)
    if pipe:
        c += path(f"M36 {sh-24:.0f} L60 {sh-16:.0f}", "none", "#4a2a18", 7) + rect(54, sh - 30, 15, 18, "#4a2a18", 4) + circ(64, sh - 46, 9, "#d8d4d0", op(.6)) + circ(76, sh - 66, 13, "#d8d4d0", op(.4))
    return b + g(c, x, y, s, flip) + boots(x, y, s, flip, sit)


def mikhail(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a85a2c"); k.setdefault("trousers", "#4a4a5a")
    return man(x, y, s, flip, hair="#171016", style="short", beard=("#171016", 36), moust="#171016", wide=.86, **k) + boots(x, y, s, flip, k.get("sit"), "#5a5660")


def yakov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a6a7a")
    sit = k.get("sit", False)
    sh = (-100 if sit else -140) - 122
    b = man(x, y, s, flip, hair="#d8b060", style="short", moust="#c8a860", wide=.98, **k)
    return b + g(curls(5, sh - 40, "#d8b060", 11, 27), x, y, s, flip) + boots(x, y, s, flip, sit)


def maxim(x, y, s=1.0, flip=1, arm=None, arm2=None, sit=False, barefoot=True, **k):
    k.setdefault("coat", "#eeeae0")
    b = man(x, y, s, flip, trousers="#2a2a3a", shirt="#eeeae0", hair="#6a4424", style="long", moust="#6a4424", sit=sit, arm=arm, arm2=arm2, wide=1.18, tall=1.05, **k)
    sh = (-100 if sit else -147) - 128
    c = path(f"M-20 {sh-54:.0f} Q6 {sh-66:.0f} 32 {sh-54:.0f}", "none", "#3a2414", 6)
    if barefoot and not sit:
        c += ell(-8, -7, 25, 10, SKIN2) + ell(32, -7, 25, 10, SKIN2)
    return b + g(c, x, y, s, flip)


def stepfather(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, **k):
    b = man(x, y, s, flip, coat="#3f6450", trousers="#2c3a68", hair="#1b1418", style="long", beard=("#1b1418", 42), moust="#1b1418", sit=sit, arm=arm, arm2=arm2, wide=.82, tall=1.1, **k)
    hip = -100 if sit else -154
    sh = hip - 134
    c = "".join(circ(x_, sh + 30 + i * 24, 5, "#e8c050") for i in range(4) for x_ in (20,)) + rect(-22, sh - 2, 24, 9, "#e8c050", 3)
    return b + g(c, x, y, s, flip)


def granny_green(x, y, s=1.0, flip=1, sit=False, **k):
    b = woman(x, y, s, flip, dress="#5a7a50", hair="#8a9a7a", style="bun", sit=sit, wide=.8, collar="#c8d0b0", **k)
    sh = (-108 if sit else -140) - 112
    hat = ell(2, sh - 66, 40, 9, "#3f5a38") + path(f"M-20 {sh-66:.0f} C-18 {sh-102:.0f} 22 {sh-102:.0f} 24 {sh-66:.0f} Z", "#4a6a42") + circ(22, sh - 26, 4, "#5a7a40")
    return b + g(hat, x, y, s, flip)
