#!/usr/bin/env python3
"""On the Eve, block 7: chapters XXXII-XXXV (the departure from Moscow, Venice, Insarov's death, the ship to Zara, what became of the others)."""
from eve_common import *
import artlib


# ====================================================================== helpers
def b7_clip(x, y, w, h, inner):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def b7_water(y0, top, bot, seed, rip="#ffffff", n=60, o=.35, y1=H):
    b = vgrad(0, y0, W, y1 - y0, top, bot)
    r = R(seed)
    for _ in range(n):
        x, y, w = r.uniform(-50, W), r.uniform(y0 + 8, y1 - 6), r.uniform(40, 150)
        b += path(f"M{x:.0f} {y:.0f} q{w/4:.0f} -6 {w/2:.0f} 0 t{w/2:.0f} 0", "none", rip, 2.5, op(f"{r.uniform(.15, o):.2f}"))
    return b


def b7_trunk(x, y, s=1.0, col="#6a4a2c"):
    b = rect(-90, -120, 180, 120, col, 8) + path("M-90 -120 C-80 -170 80 -170 90 -120 Z", "#7a5a38") + rect(-96, -86, 192, 14, "#3a2a1a") + rect(-12, -90, 24, 26, GOLD, 4)
    b += "".join(rect(dx, -122, 12, 124, "#3a2a1a") for dx in (-60, 48)) + "".join(circ(cx, cy, 5, GOLD) for cx in (-84, 84) for cy in (-112, -8))
    return g(b, x, y, s)


def b7_bottle(x, y, s=1.0, col="#3a6a4a"):
    return g(rect(-12, -70, 24, 70, col, 4) + rect(-8, -92, 16, 28, col) + rect(-6, -98, 12, 8, "#c8b48a"), x, y, s)


def b7_coffeepot(x, y, s=1.0):
    return g(path("M-30 0 C-40 -40 -30 -80 -20 -90 L20 -90 C30 -80 40 -40 30 0 Z", "#c8c0b0") + rect(-24, -102, 48, 14, "#a89c88", 4) + path("M30 -70 q40 -10 30 30", "none", "#a89c88", 8) + path("M-28 -70 L-56 -84 L-52 -62", "#c8c0b0"), x, y, s)


def b7_clock(x, y, s=1.0):
    return g(rect(-40, -120, 80, 120, "#5a3a22", 8) + circ(0, -78, 28, "#efe6d2", 'stroke="#2a1a14" stroke-width="4"') + line(0, -78, 0, -98, "#17121a", 4) + line(0, -78, 14, -70, "#17121a", 4) + rect(-30, -34, 60, 30, "#3a2616", 5), x, y, s)


def b7_map(x, y, w=240, h=170):
    return rect(x, y, w, h, "#e6dcc0", 4, 'stroke="#4a3a28" stroke-width="6"') + path(f"M{x+30} {y+120} C{x+40} {y+50} {x+120} {y+30} {x+150} {y+70} C{x+190} {y+90} {x+210} {y+120} {x+180} {y+140} C{x+120} {y+160} {x+60} {y+150} {x+30} {y+120} Z", "#9ab080") \
        + path(f"M{x+60} {y+110} C{x+90} {y+90} {x+130} {y+110} {x+160} {y+104}", "none", "#7a6a4a", 3) + circ(x + 140, y + 92, 5, "#b02a2a")


def b7_lying(x, y, s=1.0, flip=1, blanket="#6a6a74", face="#e8d4c0"):
    """A man asleep, head on a pillow (left); y = the top of the mattress."""
    b = ell(-130, -16, 58, 20, "#f4efe2") + path("M-80 -2 C-50 -52 90 -54 200 -30 L214 0 L-80 0 Z", blanket) + path("M-80 -2 C-50 -52 90 -54 200 -30", "none", "#00000030", 4)
    b += ell(-124, -44, 28, 22, face) + path("M-150 -46 C-146 -80 -104 -80 -98 -50 C-112 -60 -134 -58 -150 -46 Z", "#14100e") + path("M-118 -42 q8 4 16 0", "none", INK, 3)
    b += ell(104, -34, 30, 11, face) + path("M-96 -40 L-80 -30", "none", face, 8)
    return g(b, x, y, s, flip)


def b7_shawl(x, y, s=1.0, flip=1, col="#5a4a58", sit=True):
    hip = -108 if sit else -140
    sh = hip - 112
    return g(path(f"M-30 {sh+4} C-14 {sh-14} 20 {sh-14} 34 {sh+6} C60 {sh+40} 44 {hip-16} 40 {hip+20} L-40 {hip+20} C-44 {hip-10} -50 {sh+40} -30 {sh+4} Z", col) + path(f"M-8 {sh-4} L18 {sh+60}", "none", "#00000030", 5), x, y, s * .98, flip)


def b7_pale(x, y, s=1.0, flip=1, sit=True, tall=1.03):
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return g(ell(7, sh - 38, 22, 27, "#f6f0ea", op(.4)), x, y, s * 1.02, flip)


def b7_stand(x, y, s=1.0):
    return glow(x, y - 330 * s, 200 * s, "#ffd27a", .5) + g(rect(-6, -300, 12, 300, "#b58a42") + ell(0, 0, 34, 9, "#8a6a30") + ell(0, -300, 18, 6, "#b58a42") + rect(-7, -352, 14, 52, "#f4efe2") + path("M0 -384 C12 -366 8 -356 0 -354 C-8 -356 -10 -366 0 -384 Z", "#ffd04a"), x, y, s)


# ---------------------------------------------------------------- Venice pieces (base at y = waterline / quay)
def b7_ducal(x, y, s=1.0):
    b = rect(-260, -64, 520, 64, "#efe2cc")
    for i in range(13):
        cx = -240 + i * 40
        b += path(f"M{cx-13} 0 L{cx-13} -30 Q{cx} -52 {cx+13} -30 L{cx+13} 0 Z", "#6a5a50")
    b += rect(-260, -112, 520, 48, "#efe2cc") + "".join(path(f"M{-250+i*40} -66 L{-250+i*40} -100 Q{-236+i*40} -118 {-222+i*40} -100 L{-222+i*40} -66 Z", "#7a6a60") for i in range(13))
    b += rect(-264, -230, 528, 118, "#e6c4ac")
    for j in range(5):
        for i in range(17):
            b += path(f"M{-250+i*31} {-122-j*22} l12 -11 l12 11 l-12 11 Z", "#f6e6d2")
    b += "".join(rect(dx, -214, 30, 62, "#6a5a58", 3) for dx in (-170, -40, 120)) + rect(-30, -226, 80, 10, "#efe2cc")
    b += "".join(path(f"M{-264+i*24} -230 l12 -16 l12 16 Z", "#f6ecda") for i in range(22))
    return g(b, x, y, s)


def b7_campanile(x, y, s=1.0):
    b = rect(-26, -330, 52, 330, "#b4583a") + rect(-32, -368, 64, 40, "#e0d4b4") + "".join(rect(dx, -358, 10, 28, "#5a4a3a") for dx in (-24, -5, 14))
    b += rect(-34, -376, 68, 10, "#cfc4a4") + path("M-30 -376 L0 -470 L30 -376 Z", "#5aa08a") + circ(0, -476, 7, GOLD) + path("M-12 -480 L0 -492 L12 -480", "none", GOLD, 4)
    b += "".join(rect(-18, -300 + i * 70, 36, 3, "#8a3a22") for i in range(4))
    return g(b, x, y, s)


def b7_domes(x, y, s=1.0):
    b = rect(-170, -90, 340, 90, "#e8dcc0") + "".join(path(f"M{-150+i*50} 0 L{-150+i*50} -52 Q{-125+i*50} -80 {-100+i*50} -52 L{-100+i*50} 0 Z", "#b8a888") for i in range(6))
    for dx, h, r in ((-110, 56, 42), (0, 90, 54), (110, 56, 42), (-55, 36, 30), (55, 36, 30)):
        b += ell(dx, -90 - h * .3, r, h * .8, "#d6dccc") + rect(dx - 4, -90 - h * 1.1 - 14, 8, 22, "#d6dccc") + circ(dx, -90 - h * 1.1 - 18, 4, GOLD)
    return g(b, x, y, s)


def b7_church(x, y, s=1.0, wall_="#ece6d8", dome="#9ab8a8", tower=False, brick="#b0583a"):
    b = rect(-120, -150, 240, 150, wall_) + path("M-130 -150 L0 -250 L130 -150 Z", wall_) + rect(-80, -130, 24, 130, "#cfc8b8") + rect(56, -130, 24, 130, "#cfc8b8") + path("M-20 0 L-20 -64 Q0 -90 20 -64 L20 0 Z", "#6a5a50")
    if tower:
        b += rect(150, -310, 56, 310, brick) + rect(144, -350, 68, 40, "#d8ccac") + path("M142 -350 L178 -440 L214 -350 Z", "#5aa08a") + circ(178, -446, 6, GOLD)
    else:
        b += ell(0, -190, 70, 56, dome) + rect(-8, -262, 16, 26, wall_) + path("M-100 -150 L-100 -210 L-60 -210 L-60 -150 Z", wall_) + path("M60 -150 L60 -210 L100 -210 L100 -150 Z", wall_)
    return g(b, x, y, s)


def b7_dogana(x, y, s=1.0):
    b = rect(-140, -70, 280, 70, "#c8bca4") + path("M-150 -70 L0 -100 L150 -70 Z", "#b0a48c") + rect(-8, -170, 16, 100, "#a89c84") + circ(0, -196, 30, GOLD) + path("M-12 -226 L0 -258 L12 -226 Z", "#c8b050")
    return g(b, x, y, s)


def b7_haze(inner, o=.85):
    return f'<g opacity="{o}">{inner}</g>'


def b7_venice_far(x, y, s=1.0):
    return g(b7_ducal(-340, 0, .7) + b7_campanile(-30, 0, .75) + b7_domes(200, 0, .8) + b7_ducal(480, 0, .5), x, y, s)


# ---------------------------------------------------------------- gondola and boats
def b7_gondola(x, y, s=1.0, flip=1, couple=True, col="#17121a", gondolier=True, lantern=False):
    b = ""
    if gondolier:
        b += line(-300, 40, -196, -190, "#5a3a22", 9) + path("M-306 44 L-286 56 L-296 20 Z", "#5a3a22")
    b += ell(0, 4, 300, 14, "#00000040")
    b += path("M-262 -130 C-240 -70 -200 -44 -140 -44 L140 -44 C200 -44 240 -70 266 -150 L254 -154 C230 -60 200 0 140 0 L-140 0 C-200 0 -240 -60 -250 -132 Z", col)
    b += path("M250 -152 L276 -196 L286 -190 L272 -150 Z", "#c8c8d0") + "".join(path(f"M{266+i*2} {-160+i*10} l22 0", "none", "#c8c8d0", 4) for i in range(3))
    b += rect(-190, -46, 350, 5, "#8a2a2a", 0, op(.8))
    if couple:
        b += rect(-92, -236, 204, 196, "#2e1c28") + rect(-84, -90, 190, 46, "#7a2a34", 8)
        b += insarov(-34, -40, .58, 1, sit=True, arm=[(24, 60), (50, 70)]) + elena(46, -40, .58, 1, sit=True, arm=[(20, 60), (40, 76)], arm2=[(0, 64), (14, 84)])
        b += rect(-104, -246, 228, 18, col, 8) + path("M-100 -246 C-60 -276 80 -276 120 -246 Z", col) + rect(-104, -234, 8, 196, col) + rect(112, -234, 8, 196, col) + rect(-96, -236, 216, 5, "#8a2a2a")
    if gondolier:
        b += insarov(-210, -44, .58, 1, coat="#3a3a58", hair="#2a2018", arm=[(24, 20), (44, -18)], arm2=[(18, 24), (36, -12)])
    if lantern:
        b += glow(280, -150, 130, "#ffd27a", .8) + circ(280, -150, 10, "#ffe6a0") + line(280, -140, 280, -120, col, 4)
    return g(b, x, y, s, flip)


def b7_rowboat(x, y, s=1.0, flip=1, col="#2a2018"):
    return g(path("M-250 -90 C-230 -10 230 -10 250 -100 L226 -96 C210 -50 -210 -50 -226 -96 Z", col) + path("M-226 -96 C-200 -80 200 -80 226 -96", "none", "#6a5238", 7) + ell(0, 6, 260, 14, "#00000040"), x, y, s, flip)


def b7_ship(x, y, s=1.0, col="#2a2430"):
    b = path("M-200 -50 C-180 10 180 10 220 -60 L190 -50 L-170 -50 Z", col) + rect(-210, -64, 410, 16, col, 3)
    for mx, mh in ((-70, 330), (80, 360)):
        b += rect(mx - 4, -mh, 8, mh - 50, "#3a3038") + rect(mx - 60, -mh + 60, 120, 6, "#3a3038") + rect(mx - 50, -mh + 90, 100, 6, "#3a3038")
        b += path(f"M{mx-56} {-mh+66} Q{mx} {-mh+110} {mx+56} {-mh+66} L{mx+50} {-mh+86} Q{mx} {-mh+120} {mx-50} {-mh+86} Z", "#cfc8b8", e=op(.7))
    b += line(-70, -330, 80, -360, "#3a3038", 3) + line(-200, -70, -70, -330, "#3a3038", 2) + line(220, -60, 80, -360, "#3a3038", 2)
    b += circ(150, -66, 6, "#ffc873") + glow(150, -66, 60, "#ffc873", .6)
    return g(b, x, y, s)


def b7_lagoon(kind="night", seed=3):
    """The wide lagoon seen from the hotel: San Giorgio, the Dogana, the Redentore, masts. 1600x900."""
    hz = 520
    if kind == "night":
        b = starsky(seed, 90, hz, "#0a0e2c", "#26306a") + moon(1010, 170, 50) + b7_water(hz, "#16224e", "#0a1030", seed, "#9aa8d8", 40, .25)
        tw, ch, bl, sil = "#2c3050", "#8a90b0", "#a89860", "#10163a"
        b += "".join(line(1010 + (i % 5 - 2) * 14, hz + 14 + i * 26, 1010 + (i % 5 - 2) * 14 + 40 + (i % 3) * 12, hz + 14 + i * 26, "#f0e6c8", 4, op(".5")) for i in range(14))
    elif kind == "day":
        b = vgrad(0, 0, W, hz, "#b8cce0", "#e8eef0") + clouds(seed, 4, 60, 260, "#ffffff", .6) + b7_water(hz, "#7a9cb0", "#4a6a86", seed, "#ffffff", 50)
        tw, ch, bl, sil = "#b0603e", "#d8d2c4", "#c8b050", "#5a6a80"
    else:
        b = vgrad(0, 0, W, hz, "#4a5058", "#9aa0a6") + clouds(seed, 7, 40, 300, "#d8dce0", .7) + b7_water(hz, "#4a5a6a", "#2a3844", seed, "#e8eef4", 70, .5)
        tw, ch, bl, sil = "#8a4a34", "#b8b4aa", "#b8a050", "#3a4450"
    b += b7_church(520, hz + 6, 1.0, ch, "#8aa89a", True, tw) + b7_dogana(1020, hz + 4, 1.0) + b7_church(1240, hz + 4, .7, ch, "#8aa89a")
    if kind == "night":
        b += rect(0, hz - 6, W, 14, sil, 0, op(.5))
    b += "".join(rect(mx, hz - mh, 5, mh + 20, sil) + rect(mx - 36, hz - mh + 40, 80, 4, sil) + rect(mx - 28, hz - mh + 90, 62, 4, sil) for mx, mh in ((350, 330), (420, 270), (480, 360)))
    b += path("M244 190 L330 176 Q300 212 330 246 L244 232 Z", "#f4efe2") + rect(280, 176, 8, 70, "#c02a2a") + rect(250, 200, 80, 8, "#c02a2a") if kind == "storm" else ""
    b += path("M20 560 L180 540 L330 560 L300 590 L40 590 Z", sil)
    return b


def b7_win_view(x, y, w, h, kind, curtain="#4a3a3a", seed=3):
    s = h / 900
    off = (1600 * s - w) * .52
    b = rect(x - 14, y - 14, w + 28, h + 28, "#2a1a14", 4) + b7_clip(x, y, w, h, g(b7_lagoon(kind, seed), x - off, y, s))
    b += line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 10) + line(x, y + h * .4, x + w, y + h * .4, "#2a1a14", 8) + rect(x - 24, y + h + 8, w + 48, 18, "#3a261c")
    for fx, d in ((x - 16, 1), (x + w + 16, -1)):
        b += path(f"M{fx-d*30} {y-30} L{fx+d*w*.2:.0f} {y-30} C{fx+d*w*.16:.0f} {y+h*.4:.0f} {fx+d*8} {y+h*.5:.0f} {fx+d*w*.15:.0f} {y+h+50} L{fx-d*34} {y+h+50} Z", curtain)
    return b + rect(x - 62, y - 44, w + 124, 18, GOLD, 6)


def b7_room(night=False, view="day", wx=1130, wy=90, ww=340, wh=420, cur="#4a3a3a", col="#9a8868", stripe="#8a7858", rugcol="#4a3028", frames=True):
    b = wall(col, stripe, "#3a251c", 650) + b7_win_view(wx, wy, ww, wh, view, cur) + rug(700, 830, 640, rugcol)
    if frames:
        b += frame(150, 140, 200, 160, "#5a4a60") + frame(430, 170, 140, 120, "#4a5a50") if wx > 700 else frame(900, 150, 200, 160, "#5a4a60") + frame(1200, 170, 140, 120, "#4a5a50")
    if night:
        b += rect(0, 0, W, 650, "#0a0a28", 0, op(.3))
    return b


# ---------------------------------------------------------------- canals
def b7_canal(night=False):
    VP = (800, 330)
    sky_ = vgrad(0, 0, W, 520, "#a8c4e0", "#f0e6d0") if not night else starsky(31, 70, 520, "#0a0e2c", "#2a3470")
    b = sky_ + (moon(1180, 120, 46) if night else clouds(5, 4, 50, 200, "#ffffff", .6))
    pal = [("#e8c8b0", "#d0a890"), ("#f0e6d0", "#d8ccb4"), ("#e0b8a0", "#c89c84"), ("#ece0c8", "#d4c8ac"), ("#d8c0a8", "#c0a48c"), ("#efe4d0", "#d6cab4"), ("#e4cab4", "#cdb098"), ("#ece2cc", "#d4c8b0"), ("#e0c8b0", "#c8ac94")]
    ts = [0, .2, .36, .5, .62, .72, .8, .87, .93, 1]

    def lerp(a, c, t): return (a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t)

    def side(nx):
        out = ""
        nt, nb = (nx, -140), (nx, 800)
        for k in range(9):
            t0, t1 = ts[k], ts[k + 1]
            TL, TR, BL, BR = lerp(nt, VP, t0), lerp(nt, VP, t1), lerp(nb, VP, t0), lerp(nb, VP, t1)
            col = pal[(k + (3 if nx else 0)) % len(pal)][0 if not night else 1]
            if night:
                col = ["#9a9a88", "#8a8a7c", "#a8a490", "#8c8a7c"][k % 4]
            P = lambda u, v: (TL[0] + (TR[0] - TL[0]) * u + (BL[0] - TL[0]) * v + ((BR[0] - BL[0]) - (TR[0] - TL[0])) * u * v * 0, 0)

            def pt(u, v):
                top = lerp(TL, TR, u)
                bot = lerp(BL, BR, u)
                return lerp(top, bot, v)
            out += "<path d=\"M%.0f %.0f L%.0f %.0f L%.0f %.0f L%.0f %.0f Z\" fill=\"%s\"/>" % (*TL, *TR, *BR, *BL, col)
            out += "<path d=\"M%.0f %.0f L%.0f %.0f\" stroke=\"#00000030\" stroke-width=\"3\"/>" % (*TL, *BL)
            for v0 in (.14, .34, .54):
                for u0 in (.15, .4, .65):
                    q = [pt(u0, v0), pt(u0 + .14, v0), pt(u0 + .14, v0 + .13), pt(u0, v0 + .13)]
                    out += "<path d=\"M%.0f %.0f L%.0f %.0f L%.0f %.0f L%.0f %.0f Z\" fill=\"%s\"/>" % (*q[0], *q[1], *q[2], *q[3], "#3a4658" if not night else ("#ffc873" if (k + int(u0 * 10) + int(v0 * 10)) % 7 == 0 else "#2a2e44"))
            q = [pt(0, .72), pt(1, .72), pt(1, .74), pt(0, .74)]
            out += "<path d=\"M%.0f %.0f L%.0f %.0f L%.0f %.0f L%.0f %.0f Z\" fill=\"#00000030\"/>" % (*q[0], *q[1], *q[2], *q[3])
        return out
    b += b7_haze(b7_domes(VP[0] + 10, VP[1] + 30, .5) + b7_church(VP[0] - 60, VP[1] + 30, .25), .7)
    b += side(0) + side(W)
    b += b7_water(560, "#7aa6b6", "#3a6682", 41, "#ffffff", 40, .35)
    # the water must lie between the facades: redraw the near facade feet over it
    b = b.replace(b7_water(560, "#7aa6b6", "#3a6682", 41, "#ffffff", 40, .35), "")
    wat = path(f"M0 800 L{VP[0]} {VP[1]+4} L{W} 800 L{W} {H} L0 {H} Z", "none") + vgrad(0, 330, W, 570, "#8ab4c4" if not night else "#16224e", "#3a6682" if not night else "#0a1030")
    clipid = artlib._id()
    wat = f'<defs><clipPath id="{clipid}"><path d="M0 800 L{VP[0]} {VP[1]+4} L{W} 800 L{W} {H} L0 {H} Z"/></clipPath></defs><g clip-path="url(#{clipid})">' + vgrad(0, 330, W, 570, "#8ab4c4" if not night else "#16224e", "#3a6682" if not night else "#0a1030") + "".join(path(f"M{x} {y} q30 -8 60 0 t60 0", "none", "#ffffff", 3, op(".35")) for x, y in ((120, 860), (400, 820), (700, 880), (1000, 840), (1300, 870), (560, 760), (900, 700), (780, 600), (1100, 790))) + "</g>"
    return b + wat


def b7_row_palaces(night=True, seed=8):
    """Frontal row of palaces across a canal, moonlit."""
    b = starsky(seed, 90, 540, "#08102c", "#232c66") + moon(420, 130, 52)
    r = R(seed)
    xs = [(-20, 330), (330, 640), (640, 930), (930, 1260), (1260, 1640)]
    tops = [330, 290, 360, 300, 340]
    cols = ["#e6e0c8", "#ece6d0", "#dcd6bc", "#e8e2ca", "#d8d4bc"]
    for (x0, x1), top, col in zip(xs, tops, cols):
        b += rect(x0, top, x1 - x0, 560 - top, col) + rect(x0 + 30, 560 - 56, x1 - x0 - 60, 56, "#b6b09a")
        b += rect(x0, top - 16, x1 - x0, 16, "#f4eed8") + "".join(path(f"M{x0+i*34} {top-16} l17 -12 l17 12 Z", "#f4eed8") for i in range((x1 - x0) // 34))
        n = int((x1 - x0) / 70)
        for rw in range(3):
            for i in range(n):
                wx0 = x0 + 28 + i * ((x1 - x0 - 56) / n)
                wy0 = top + 36 + rw * 58
                lit = r.random() < .12
                b += path(f"M{wx0:.0f} {wy0+36} L{wx0:.0f} {wy0+10} Q{wx0+12:.0f} {wy0-8} {wx0+24:.0f} {wy0+10} L{wx0+24:.0f} {wy0+36} Z", "#ffc873" if lit else "#2a3050")
        b += rect(x0 + 40, top + 100, x1 - x0 - 80, 6, "#c8c2a8")
        b += rect(x0 + 6, top, (x1 - x0) * .34, 560 - top, "#3a4478", 0, op(.3)) if col != cols[2] else ""
    b += b7_water(560, "#1a2656", "#0a1030", seed, "#a8b4e0", 40, .3)
    b += "".join(rect(x, 566, 6, 26, "#e6e0c8", 0, op(.5)) for x in range(40, 1600, 90) if r.random() < .6)
    return b


# ---------------------------------------------------------------- the theatre
def b7_theatre_house(seed=4):
    b = vgrad(0, 0, W, H, "#2a0e16", "#4a1820")
    r = R(seed)
    for j in range(4):
        y = 150 + j * 130
        b += rect(0, y + 100, 1180, 14, GOLD) + rect(0, y + 112, 1180, 10, "#6a1c28")
        for i in range(12):
            x = 20 + i * 98
            b += rect(x, y, 84, 100, "#16080c") + rect(x + 4, y + 50, 76, 50, "#00000040")
            if r.random() < .6:
                for k in range(r.choice([1, 2, 3])):
                    cx = x + 24 + k * 24
                    b += circ(cx, y + 62, 11, "#7a5a4a") + path(f"M{cx-15} {y+100} Q{cx} {y+66} {cx+15} {y+100} Z", r.choice(["#5a3a4a", "#3a4a5a", "#6a3a3a"]))
        b += "".join(circ(x, y - 6, 5, "#ffd27a") for x in range(60, 1180, 98)) + glow(580, y, 800, "#ffc873", .06)
    b += glow(560, 90, 460, "#ffd27a", .5) + line(560, 0, 560, 60, "#b58a42", 6) + ell(560, 82, 70, 24, "#e8c070") + ell(560, 70, 40, 18, "#fff0b0") + "".join(circ(560 + dx, 106, 5, "#fff0b0") for dx in (-60, -30, 0, 30, 60))
    return b


def b7_proscenium(x, y, w, h, inner):
    b = rect(x - 40, y - 60, w + 80, h + 110, GOLD, 8) + rect(x - 22, y - 38, w + 44, h + 70, "#7a1c28", 6) + b7_clip(x, y, w, h, inner)
    b += path(f"M{x-22} {y-38} L{x+w+22} {y-38} L{x+w+22} {y+30} Q{x+w/2} {y-30} {x-22} {y+30} Z", "#8a1c2c")
    b += "".join(circ(x + i * w / 8, y + h + 24, 5, "#ffd27a") for i in range(9))
    return b


# ====================================================================== SCENES
def b7_sledge(x, y, s=1.0, flip=1):
    b = path("M-150 -4 L130 -4 C176 -4 196 -30 184 -62", "none", "#17121a", 10) + line(-100, -8, -100, -50, "#17121a", 7) + line(80, -8, 80, -50, "#17121a", 7)
    b += path("M-150 -40 L-150 -118 C-150 -140 100 -140 120 -116 C170 -112 176 -66 144 -40 Z", "#6a2a2a") + path("M-140 -80 C-60 -110 40 -108 120 -84 L120 -60 L-140 -56 Z", "#d8d0c0", None, 0, op(.9))
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- XXXII
def b7_doctor():
    b = wall("#8a7c64", "#7a6c54", "#3a251c", 650) + window(1120, 100, 300, 360, ("#b8c0c8", "#e0e4e8"), rain=False, curtain="#5a4a4a", garden=False, seed=3) + rug(700, 840, 600, "#4a3028")
    b += b7_map(230, 140) + glow(700, 460, 560, "#ffe9b0", .18)
    b += b7_trunk(1000, 700, 1.4) + b7_trunk(1240, 700, 1.0, "#5a4028") + g(table(0, 0, 420, 130, "#6a4a30"), 560, 640, 1.0) + b7_bottle(500, 640, 1.0) + b7_bottle(560, 640, .8, "#6a4a2a") + paper_sheet(660, 626, 100, 60, -6)
    b += insarov(430, 880, 1.6, 1, arm=[(20, 60), (50, 90)], arm2=[(10, 60), (30, 100)], tilt=-4)
    b += man(820, 880, 1.6, -1, coat="#3a3a42", hair="#d8d4cc", style="long", wide=1.0, arm=[(-30, 40), (-70, 10)], arm2=[(-6, 60), (-16, 100)]) + specs(820, 880, 1.6, -1, hy=-306, hx=2)
    return b


def b7_anna_embrace():
    b = drawing_room(False, 71)
    b += insarov(520, 884, 1.55, 1, arm=[(20, 50), (60, 60)], tilt=6) + elena(720, 884, 1.55, 1, arm=[(30, 50), (90, 40)], arm2=[(14, 50), (60, 50)], tilt=-6)
    b += anna(940, 884, 1.55, -1, arm=[(46, 40), (96, 20)], arm2=[(30, 50), (80, 46)], tilt=-8)
    return b


def b7_lodging(lit=False):
    b = wall("#8a7c64", "#7a6c54", "#3a251c", 650) + window(640, 110, 280, 340, ("#b8c0c8", "#e0e4e8"), rain=False, curtain=None, garden=False, seed=8) + rug(640, 850, 560, "#4a3028")
    b += b7_clock(300, 520, 1.0) + b7_trunk(1300, 880, 1.3) + b7_trunk(1440, 880, 1.0, "#5a4028")
    return b


def b7_bersenev_waits():
    b = b7_lodging() + sofa(380, 800, 320, "#6a5a44")
    b += bersenev(780, 884, 1.55, -1, arm=[(-18, 56), (-34, 100)], arm2=[(-10, 70), (-20, 110)], tilt=-5)
    b += b7_trunk(1100, 880, 1.2, "#5a4028")
    b += b7_trunk(1190, 512, .9) + peasant(1240, 884, 1.5, 1, coat="#5a4a3a", arm=[(30, -10), (60, -60)], arm2=[(20, 4), (50, -40)])
    return b


def b7_sit_down():
    b = b7_lodging() + sofa(400, 790, 420, "#6a5a44")
    b += bersenev(360, 868, 1.5, 1, sit=True, arm=[(20, 60), (40, 70)], tilt=4) + elena(520, 868, 1.5, 1, sit=True, arm=[(20, 60), (50, 76)], arm2=[(0, 64), (20, 84)], tilt=6)
    b += insarov(780, 884, 1.55, -1, arm=[(-16, 60), (-30, 94)], arm2=[(-8, 64), (-18, 100)]) + shubin(940, 884, 1.5, -1, arm=[(-14, 50), (-40, 60)], tilt=-8)
    b += rect(1170, 150, 330, 500, "#3a2c22") + rect(1186, 166, 298, 484, "#8a8470") + peasantwoman(1280, 880, 1.45, -1, arm=[(-14, 60), (-24, 96)]) + kid(1400, 880, 1.45)
    return b


def b7_sledge_scene():
    b = vgrad(0, 0, W, 560, "#c8ccd4", "#eceef2") + house(300, 560, 1.5, "#cfc4a8", "#8a96a4") + vgrad(0, 540, W, 360, "#eef0f6", "#c2ccda") + spots(81, 90, 0, 900, ["#ffffff"], 2, 5)
    b += tree(1500, 600, 380, seed=7, leaf=("#d8dee6", "#c4ccd8", "#e6eaf0")) + b7_trunk(120, 800, .9, "#5a4028")
    b += peasant(110, 884, 1.35, 1, coat="#5a4a3a") + shubin(330, 884, 1.45, 1, coat="#7a4a2c", arm=[(16, 50), (60, 30)], tilt=6) + bersenev(210, 884, 1.5, 1, arm=[(10, 60), (20, 90)])
    b += tarantass(660, 790, 1.3)
    b += insarov(560, 744, 1.25, 1, sit=True, arm=[(30, 60), (60, 100)]) + elena(700, 744, 1.25, 1, sit=True, arm=[(20, 50), (60, 60)], arm2=[(0, 60), (20, 84)], tilt=6)
    b += nikolai(900, 884, 1.5, -1, coat="#3a3a3e", arm=[(-30, 40), (-70, 20)], arm2=[(-10, 60), (-30, 100)], tilt=10)
    b += g(rect(-9, -14, 18, 28, "#c02a3a", 4) + rect(-12, -18, 24, 8, "#e8c060"), 818, 560, 1.0)
    b += horse(1350, 740, 1.05, -1, "#3a2a22") + b7_sledge(1530, 740, 1.05, -1)
    b += peasant(1090, 884, 1.4, -1, coat="#4a3a5a", arm=[(-30, 40), (-70, 10)]) + b7_bottle(992, 590, .9, "#3a5a3a")
    return b


# ---------------------------------------------------------------- XXXIII
def b7_gondola_lagoon():
    b = vgrad(0, 0, W, 470, "#8cc0ec", "#e8f2f6") + clouds(72, 5, 50, 250, "#ffffff", .7) + b7_water(470, "#8ec0d0", "#4a86a4", 73, "#ffffff", 70)
    b += rect(1010, 440, 600, 24, "#d8c8a0") + "".join(path(f"M{x} 440 L{x} {400-(x%3)*10}", "none", "#4a5a3a", 5) + circ(x, 396 - (x % 3) * 10, 10, "#5a7048") for x in range(1060, 1600, 70))
    b += b7_haze(b7_venice_far(300, 466, .5), .8) + glow(1200, 300, 500, "#fff6d0", .3)
    b += "".join(path(f"M{x} {y} q10 -10 20 0 q10 -10 20 0", "none", "#4a5a6a", 3) for x, y in ((420, 220), (500, 160), (1150, 190)))
    b += g(ell(0, 0, 360, 24, "#2a5a76", op(.4)), 780, 840, 1.0) + b7_gondola(780, 820, 1.5)
    return b


def b7_shore_bg(seed=74):
    b = vgrad(0, 0, W, 430, "#b8c8d8", "#e8eaee") + clouds(seed, 4, 60, 240, "#ffffff", .5)
    b += vgrad(0, 420, W, 190, "#7a92b0", "#42607e")
    r = R(seed)
    for i in range(34):
        x, y, w = r.uniform(-60, W), r.uniform(440, 600), r.uniform(60, 190)
        b += path(f"M{x:.0f} {y:.0f} q{w/4:.0f} -10 {w/2:.0f} 0 t{w/2:.0f} 0", "none", "#e8eef4", 3, op(f"{r.uniform(.25, .6):.2f}"))
    b += path("M0 600 C300 574 700 626 1000 592 C1300 566 1500 600 1600 590 L1600 640 C1400 640 1000 650 700 650 C400 650 200 640 0 646 Z", "#eef4f8", e=op(.9))
    b += vgrad(0, 620, W, 280, "#d8c8a0", "#b0a078") + "".join(ell(r.uniform(0, W), r.uniform(660, 890), r.uniform(6, 14), 4, r.choice(["#e8dcc0", "#a89870", "#8a7a5a"])) for _ in range(30))
    b += path("M1240 470 L1320 470 L1280 380 Z", "#f4f2ea") + path("M1236 472 L1324 472 L1316 482 L1244 482 Z", "#4a3a2a")
    return b


def b7_lido_shore():
    b = b7_shore_bg(74)
    b += "".join(path(f"M{x} 640 L{x+4} {560-(x%4)*12}", "none", "#3a3028", 5) + "".join(circ(x + 4 + dx, 556 - (x % 4) * 12 + dy, 8, "#7a8a52") for dx, dy in ((-10, 4), (8, -6), (0, 10))) for x in (120, 260, 380))
    b += insarov(640, 824, 1.65, 1, arm=[(34, 40), (110, -10)], arm2=[(0, 60), (14, 100)]) + elena(470, 830, 1.6, 1, arm=[(10, 60), (20, 96)], arm2=[(-10, 54), (6, 100)], tilt=4)
    return b


def b7_austrian_officer():
    b = b7_shore_bg(75)
    b += "".join(ell(1100 + i * 90, 810 - i * 6, 70 - i * 6, 18, "#e0d4b4", op(".5")) for i in range(1, 5))
    b += elena(250, 760, 1.45, 1, arm=[(8, 60), (24, 96)], arm2=[(-6, 56), (10, 100)], tilt=-6) + insarov(400, 760, 1.5, 1, arm=[(10, 60), (20, 96)], arm2=[(0, 60), (10, 100)], tilt=-4)
    b += horse(1020, 850, 1.55, -1, "#5a3a24") + man(1010, 850 - 90 * 1.55, 1.55, -1, sit=True, coat="#9a9a98", trousers="#e8e8e0", hair="#3a2a1a", moust="#3a2a1a", arm=[(40, 20), (90, 40)], arm2=[(30, 40), (80, 60)])
    b += g(rect(-20, -300, 48, 22, "#3a6a3a", 6) + rect(14, -284, 20, 6, "#1a2a1a"), 1010, 850 - 90 * 1.55, 1.55, -1)
    return b


def b7_riva():
    b = vgrad(0, 0, W, 560, "#92c4ec", "#f0f4f0") + clouds(76, 4, 60, 220, "#ffffff", .6) + b7_haze(b7_domes(1300, 560, 1.0), .9)
    b += b7_ducal(430, 560, 1.4) + b7_campanile(1120, 560, 1.4) + g(rect(-6, -250, 12, 250, "#c8c0a8") + circ(0, -262, 14, "#c8c0a8") + rect(-20, -6, 40, 10, "#b8b098"), 800, 560, 1.0) + g(rect(-6, -250, 12, 250, "#c8c0a8") + path("M-14 -262 L0 -300 L14 -262 Z", "#b8a050"), 880, 560, 1.0)
    b += rect(0, 556, W, 22, "#cfc4a8") + b7_water(578, "#8ec0d0", "#3e7a98", 77, "#ffffff", 70)
    for x, hgt, c in ((140, 150, "#2a2430"), (330, 120, "#2a2430"), (1450, 130, "#2a2430")):
        b += g(path("M-90 -30 C-70 0 70 0 90 -50 L80 -50 C60 -20 -60 -20 -80 -40 Z", c), x, 640, 1.0) + rect(x + 120, 600, 8, 70, "#2a5a8a") + rect(x + 120, 612, 8, 14, "#f4efe2") + rect(x + 120, 640, 8, 14, "#f4efe2")
    b += g(ell(0, 0, 380, 20, "#2a5a76", op(.4)), 780, 850, 1.0) + b7_gondola(780, 840, 1.5)
    return b


def b7_grand_canal():
    b = b7_canal(False)
    b += g(ell(0, 0, 220, 14, "#2a5a76", op(.4)), 1100, 872, 1.0) + b7_gondola(1100, 864, 1.15)
    return b


def b7_opera_box():
    b = b7_theatre_house(4)
    stage = vgrad(0, 0, W, H, "#e8b860", "#7a4a28") + g(ell(0, 0, 300, 40, "#4a2a18", op(.5)), 1390, 640, 1.0)
    stage += "".join(rect(1190 + i * 60, 190, 8, 330, "#5a3a22") for i in range(7)) + rect(1190, 190, 420, 10, "#5a3a22")
    stage += woman(1380, 640, 1.0, -1, dress="#f2ece4", hair="#2a1c14", style="bun", wide=1.5, arm=[(-20, 60), (-30, 80)], arm2=[(-10, 50), (-30, 30)])
    b += b7_proscenium(1190, 190, 380, 450, stage)
    b += elena(780, 900, 1.55, 1, sit=True, arm=[(26, 60), (56, 76)], arm2=[(0, 64), (24, 84)], tilt=4) + insarov(560, 900, 1.55, 1, sit=True, arm=[(30, 40), (70, 50)], arm2=[(-4, 60), (30, 70)])
    b += rect(0, 770, W, 130, "#7a1c28") + rect(0, 760, W, 18, GOLD) + rect(0, 770, W, 6, "#00000040") + glow(700, 700, 500, "#ffc873", .12)
    return b


def b7_third_act():
    b = b7_theatre_house(5) + rect(0, 0, W, H, "#10060a", 0, op(.6))
    stage = vgrad(0, 0, W, H, "#d8a860", "#6a4a30") + rect(1040, 190, 540, 440, "#9a8468") + rect(1040, 590, 540, 60, "#5a4028")
    stage += bed(1250, 640, 1.25, "#5a3a58", "#e6dfcf") + path("M1000 190 C1060 250 1060 420 1020 600 L1000 600 Z", "#5a1c2c") + path("M1500 190 C1450 250 1450 420 1490 600 L1520 600 Z", "#5a1c2c") + g(table(0, 0, 130, 90, "#7a5a3a"), 1470, 540, 1.0) + b7_bottle(1440, 540, .8, "#6a4a2a") + b7_bottle(1480, 540, .7, "#3a6a4a") + lamp(1500, 536, .55, "#a8c0d0", halo=True)
    stage += woman(1050, 640, 1.05, 1, dress="#f2ece4", hair="#2a1c14", style="bun", wide=1.3, sit=True, arm=[(24, 50), (40, 30)], arm2=[(0, 60), (30, 70)], tilt=8)
    b += b7_proscenium(1010, 190, 560, 440, stage)
    r = R(9)
    b += "".join(circ(40 + i * 70 + r.uniform(-8, 8), 640 + (i % 3) * 8, 16, "#2a1418") + ell(40 + i * 70, 690, 28, 26, "#2a1418") for i in range(12))
    b += insarov(520, 900, 1.65, 1, sit=True, arm=[(40, 10), (60, -50)], arm2=[(0, 60), (36, 70)], tilt=-12) + elena(740, 900, 1.65, 1, sit=True, arm=[(-4, 50), (-40, 70)], arm2=[(0, 64), (24, 84)], tilt=-8)
    b += rect(0, 780, 1000, 120, "#6a1624") + rect(0, 770, 1000, 18, GOLD) + glow(760, 560, 500, "#ffc873", .12)
    return b


def b7_moonlit_palaces():
    b = b7_row_palaces(True, 8)
    b += g(ell(0, 0, 360, 24, "#10163a", op(.5)), 600, 860, 1.0)
    b += b7_gondola(600, 850, 1.55, 1, lantern=True) + "".join(line(300 + i * 36, 620 + (i % 3) * 30, 340 + i * 36, 620 + (i % 3) * 30, "#d8d4a8", 3, op(".4")) for i in range(22))
    return b


def b7_lagoon_night_view():
    b = b7_lagoon("night", 11)
    b += rect(0, 0, W, 50, "#2a1a14") + rect(0, 780, W, 120, "#3a261c") + rect(0, 770, W, 14, "#4a3426") + rect(0, 0, 70, H, "#2a1a14") + rect(1530, 0, 70, H, "#2a1a14")
    b += path("M70 0 L330 0 C300 300 290 520 340 800 L70 800 Z", "#3a2a3a") + path("M1530 0 L1270 0 C1300 300 1310 520 1260 800 L1530 800 Z", "#3a2a3a")
    b += candle(900, 780, 1.4)
    return b


def b7_night_room():
    b = b7_room(True, "night", 960, 90, 520, 520, "#3a2a3a", "#7a6a58", "#6a5a48", "#3a2028")
    b += glow(300, 560, 520, "#ffc873", .16) + sofa(300, 790, 420, "#4a3a3a") + b7_lying(300, 740, 1.0, 1, "#5a5a68")
    b += g(table(0, 0, 160, 100, "#5a4a3a"), 640, 640, 1.0) + b7_bottle(610, 640, .9, "#3a6a4a") + lamp(680, 636, .5, "#a89c80", halo=False)
    b += elena(790, 888, 1.75, 1, arm=[(26, 44), (46, 64)], arm2=[(8, 52), (36, 68)], tilt=-6)
    return b


def b7_asleep():
    b = wall("#8a7a68", "#7a6a58", "#3a251c", 650) + b7_win_view(1160, 100, 280, 360, "night", "#4a3a3a") + rug(700, 840, 620, "#4a3028") + rect(0, 0, W, 650, "#0a0a28", 0, op(.25))
    b += glow(1000, 520, 560, "#ffc873", .2) + bed(560, 740, 1.45, "#4a4a58", "#e6dfcf") + b7_lying(560, 740, 0.01)
    b += ell(560 - 130 * 1.45, 740 - 190 * 1.45 + 6, 30, 24, "#e8d4c0") + path(f"M{560-160*1.45:.0f} {740-190*1.45:.0f} C{560-156*1.45:.0f} {740-230*1.45:.0f} {560-110*1.45:.0f} {740-230*1.45:.0f} {560-104*1.45:.0f} {740-196*1.45:.0f} C{560-118*1.45:.0f} {740-206*1.45:.0f} {560-140*1.45:.0f} {740-204*1.45:.0f} {560-160*1.45:.0f} {740-190*1.45:.0f} Z", "#14100e")
    b += g(table(0, 0, 200, 100, "#6a4a30"), 1040, 640, 1.0) + b7_bottle(1000, 640, .9, "#3a6a4a") + b7_bottle(1040, 640, .8, "#6a4a2a") + lamp(1100, 636, .6, "#a89c80")
    b += elena(900, 884, 1.7, -1, arm=[(50, 60), (100, 16)], arm2=[(20, 70), (40, 100)], tilt=8)
    return b


# ---------------------------------------------------------------- XXXIV
def b7_lupoyarov(x, y, s, flip, **k):
    return man(x, y, s, flip, **{**dict(coat="#7a3a58", trousers="#4a4a58", hair="#b09060", style="short", moust="#8a6a3a", wide=.9), **k})


def b7_lup_arrives():
    b = b7_room(False, "day", 820, 90, 340, 420, "#4a3a3a")
    b += rect(1290, 160, 280, 500, "#2a1c16") + rect(1306, 176, 248, 484, "#6a5a48")
    b += g(table(0, 0, 340, 130, "#e9e2d0"), 640, 640, 1.0) + b7_coffeepot(560, 646, 1.1) + cup(700, 648, 1.2) + cup(760, 650, 1.1)
    b += chair(860, 884, 1.5, "#4a2e1c", -1) + insarov(860, 884, 1.5, -1, sit=True, arm=[(-30, 20), (-70, -10)], arm2=[(-20, 50), (-40, 60)], tilt=6) + paper_sheet(780, 520, 150, 190, -4, "#e8e4da")
    b += elena(420, 884, 1.55, 1, arm=[(30, 50), (110, 60)], arm2=[(0, 60), (14, 100)], tilt=4)
    b += b7_lupoyarov(1400, 884, 1.5, -1, arm=[(-30, 40), (-70, 50)], arm2=[(-8, 60), (-12, 100)], tilt=8)
    return b


def b7_lup_chatter():
    b = b7_room(False, "day", 200, 90, 340, 420, "#4a3a3a", rugcol="#3a2830")
    b += sofa(1330, 790, 380, "#4a3a2a") + lamp(1500, 640, .6, "#d89a40", halo=False)
    b += chair(420, 884, 1.5, "#4a2e1c", 1) + insarov(420, 884, 1.5, 1, sit=True, arm=[(20, 30), (30, -30)], arm2=[(0, 70), (30, 80)], tilt=10)
    b += elena(680, 884, 1.55, 1, arm=[(10, 60), (20, 94)], arm2=[(-4, 60), (6, 100)], tilt=2)
    b += b7_lupoyarov(1050, 884, 1.6, -1, arm=[(-50, 20), (-110, -10)], arm2=[(-40, 40), (-90, 66)], tilt=-4)
    return b


def b7_sofa_vigil():
    b = b7_room(False, "storm", 1060, 100, 360, 440, "#4a3a3a", "#7a7060", "#6a6050", "#3a2830")
    b += sofa(330, 780, 440, "#5a2e34") + b7_lying(330, 724, 1.05, 1, "#6a6a74") + g(table(0, 0, 150, 100, "#5a4030"), 640, 640, 1.0) + b7_clock(640, 640, 1.0) + b7_bottle(600, 640, .7, "#3a6a4a")
    b += elena(900, 892, 1.65, 1, sit=True, seat="#4a2e1c", arm=[(20, 60), (50, 80)], arm2=[(10, 64), (36, 90)], tilt=-6) + embroidery_frame(960, 760)
    return b


def b7_dream_boat():
    b = vgrad(0, 0, W, 900, "#a8a4d0", "#f0dce4", "#c8d0e8") + glow(800, 330, 600, "#fff0d0", .5)
    r = R(20)
    for k in range(5):
        y0 = 400 + k * 100
        b += path(f"M-40 {y0+60} " + "".join(f"Q{x+60} {y0-r.uniform(40, 90)-k*10:.0f} {x+130} {y0+40-k*8}" for x in range(-40, 1700, 130)) + f" L1700 {H} L-40 {H} Z", ["#6a74b0", "#4a5898", "#3a4684", "#2c3872", "#222c60"][k])
        b += "".join(path(f"M{x} {y0+30-k*6} q22 -34 44 -2 q-22 -10 -44 2", "#f6f2f6", None, 0, op(.85)) for x in range(int(r.uniform(0, 100)), 1600, 210))
    b += g(b7_rowboat(0, 0, 1.0, 1, "#4a3426") + "".join(path(f"M{x} -50 C{x-30} -60 {x-34} -150 {x-8} -170 C{x+14} -150 {x+22} -66 {x+26} -50 Z", "#3a3a4a") + circ(x - 4, -180, 18, "#2a2a38") for x in (-150, -50, 40)), 780, 740, 1.5)
    b += elena(990, 740, 1.45, 1, sit=True, arm=[(20, 60), (40, 76)], arm2=[(0, 64), (20, 84)], tilt=6)
    return b


def b7_dream_snow():
    b = vgrad(0, 0, W, 520, "#d4dcea", "#f6f8fc") + vgrad(0, 500, W, 400, "#f8fafe", "#cfd8e6")
    b += path("M0 560 C300 520 600 580 900 540 C1200 500 1400 560 1600 540 L1600 900 L0 900 Z", "#eef2f8")
    for i, x in enumerate(range(980, 1560, 80)):
        h = 130 + (i % 3) * 50
        b += rect(x, 500 - h, 46, h, "#eef2f8", 2, 'stroke="#c8d0dc" stroke-width="2"') + ell(x + 23, 500 - h - 14, 30, 28, "#dfe6ee", 'stroke="#aeb8c8" stroke-width="2"') + line(x + 23, 500 - h - 44, x + 23, 500 - h - 64, "#aeb8c8", 3)
    b += b7_haze("", 1) + "".join(line(x, y, x - 90, y + 36, "#ffffff", 3, op(".6")) for x, y in ((120, 80), (460, 200), (820, 120), (1200, 260), (300, 420), (1040, 60), (1500, 150), (700, 330)))
    b += tarantass(560, 800, 1.5) + horse(1020, 800, 1.35, 1, "#4a3a34")
    b += elena(540, 744, 1.4, 1, sit=True, arm=[(20, 60), (40, 76)], arm2=[(0, 64), (20, 84)], tilt=4)
    b += woman(720, 744, 1.25, 1, dress="#6e6a64", hair="#5a4a3a", style="scarf", sit=True, arm=[(10, 50), (20, 70)], tilt=12) + b7_shawl(720, 744, 1.25, 1, "#7a766e")
    b += spots(82, 120, 0, 900, ["#ffffff"], 2, 4)
    return b


def b7_dying():
    b = b7_room(False, "storm", 1130, 100, 330, 420, "#4a3a3a", "#6a6458", "#5a5448", "#3a2830")
    b += sofa(400, 790, 440, "#5a2e34") + g(table(0, 0, 150, 100, "#5a4030"), 880, 640, 1.0) + b7_clock(880, 640, .9) + glow(500, 520, 520, "#ffe9b0", .16)
    b += insarov(380, 874, 1.65, 1, sit=True, arm=[(40, 20), (90, -30)], arm2=[(10, 50), (60, 30)], tilt=-8)
    b += chair(1000, 892, 1.6, "#4a2e1c", -1) + elena(1000, 892, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-30, 20), (-70, -30)], arm2=[(-6, 40), (-30, 10)], tilt=-10)
    return b


def b7_rendich_doctor():
    b = b7_room(False, "storm", 160, 100, 320, 420, "#4a3a3a", "#6a6458", "#5a5448", "#3a2830")
    b += rect(1180, 160, 290, 500, "#2a1c16") + rect(1196, 176, 258, 484, "#7a6e5a") + sofa(560, 790, 440, "#5a2e34") + b7_lying(560, 734, 1.05, 1, "#6a6a74")
    b += woman(700, 920, 1.55, -1, dress="#aab6c8", hair="#4a2e20", style="bun", sit=True, wide=.95, arm=[(-20, 60), (-90, 76)], arm2=[(-10, 70), (-60, 100)], tilt=-24)
    b += man(930, 884, 1.5, -1, coat="#26262e", trousers="#2a2a30", hair="#e0e0d8", style="long", wide=.85, arm=[(-30, 50), (-70, 40)], arm2=[(-6, 60), (-16, 100)], tilt=-6) + specs(930, 884, 1.5, -1, hy=-306, hx=2)
    b += rendich(1320, 884, 1.65, -1, arm=[(-10, 60), (-30, 80)], arm2=[(-4, 64), (-10, 104)]) + g(path("M-24 -332 C-26 -368 34 -368 36 -332 Z", "#14141a") + ell(6, -332, 46, 8, "#14141a"), 1320, 884, 1.65, -1)
    return b


# ---------------------------------------------------------------- XXXV
def b7_rendich_window():
    b = b7_room(False, "day", 1060, 100, 340, 420, "#4a3a3a", "#8a8474", "#7a7464", "#4a3028", frames=False)
    b += rect(60, 170, 250, 490, "#1c1410") + rect(76, 186, 218, 474, "#2a2018") + b7_stand(130, 700, .8) + b7_stand(280, 700, .8) + g(rect(-100, -70, 200, 70, "#17141a", 6) + rect(-80, -80, 160, 10, "#2a2430"), 210, 700, .9)
    b += paper_sheet(1150, 532, 80, 54, -8) + chair(560, 886, 1.55, "#4a2e1c", 1)
    b += elena(560, 886, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(10, 70), (30, 90)], arm2=[(0, 64), (16, 90)], tilt=6) + b7_shawl(560, 886, 1.55, 1)
    b += rendich(980, 884, 1.6, -1, arm=[(-10, 60), (-24, 96)], arm2=[(-4, 64), (-12, 104)], coat="#2c4a78")
    return b


def b7_coffin(x, y, s=1.0):
    b = rect(-300, -110, 600, 110, "#1c1820") + path("M-300 -110 L-240 -168 L360 -168 L300 -110 Z", "#322c3a") + rect(-24, -110, 48, 110, "#b8b0a0", 0, op(.6)) + path("M30 -166 L-14 -112", "none", "#b8b0a0", 12, op(.6))
    b += rect(-300, -4, 600, 6, "#00000050")
    return g(b, x, y, s)


def b7_kneeling():
    b = wall("#6a6460", "#5a5450", "#2e2018", 650) + window(130, 150, 220, 280, ("#9aa0aa", "#c8ccd0"), rain=False, curtain=None, garden=False, seed=12) + rect(0, 0, W, 650, "#0a0a18", 0, op(.25)) + rug(900, 840, 700, "#3a2028")
    b += glow(1050, 520, 640, "#ffc873", .22) + b7_stand(640, 700, 1.0) + b7_stand(1480, 700, 1.0) + b7_coffin(1060, 740, 1.2)
    b += woman(600, 905, 1.7, 1, dress="#aab6c8", hair="#4a2e20", style="bun", wide=.95, sit=True, arm=[(40, 20), (120, 0)], arm2=[(30, 40), (110, 16)], tilt=22) + b7_shawl(600, 905, 1.7, 1)
    return b


def b7_night_boat():
    b = vgrad(0, 0, W, 500, "#0c1024", "#3a4262") + clouds(30, 8, 40, 340, "#5a6482", .8) + moon(1180, 140, 40, .6) + b7_water(500, "#1a2848", "#080c1c", 31, "#c8d0f0", 90, .5)
    r = R(32)
    b += "".join(circ(40 + i * 24, 500, 3, "#ffc873", op(".7")) for i in range(14)) + b7_ship(1250, 650, 1.0)
    for i in range(14):
        x, y = r.uniform(0, W), r.uniform(560, 880)
        b += path(f"M{x:.0f} {y:.0f} q30 -26 60 0 q-22 -8 -60 0", "#e8eef8", None, 0, op(f"{r.uniform(.3, .7):.2f}"))
    b += b7_rowboat(620, 800, 2.0, 1, "#17121a") + g(rect(-170, -110, 340, 50, "#1a161e", 4) + path("M-170 -110 L-140 -140 L180 -140 L170 -110 Z", "#322c3a") + rect(-8, -110, 16, 50, "#b8b0a0", 0, op(".6")), 620, 790, 1.0)
    b += woman(330, 760, 1.25, 1, dress="#aab6c8", hair="#4a2e20", style="bun", wide=.95, sit=True, arm=[(30, 30), (60, 40)], tilt=18) + b7_shawl(330, 760, 1.25, 1, "#4a4058")
    b += rendich(930, 780, 1.2, 1, arm=[(30, 40), (100, 90)], arm2=[(20, 50), (90, 100)]) + line(1040, 650, 900, 860, "#5a3a22", 8)
    return b


def b7_anna_letter():
    b = b7_room(False, "day", 1180, 100, 300, 400, "#6a3a50", "#9a8e70", "#8a7e60", "#5a2a3c")
    b += g(piano(0, 0, .9), 260, 660, 1.0) + lamp(1050, 650, .8, "#e0a04a", halo=False) + g(table(0, 0, 220, 110, "#7a5a3a"), 1030, 690, 1.0)
    b += chair(660, 890, 1.6, "#5a2e34", 1) + anna(660, 890, 1.6, 1, sit=True, seat="#5a2e34", arm=[(30, 40), (70, 30)], arm2=[(20, 60), (60, 60)], tilt=10) + paper_sheet(770, 640, 80, 100, 12, "#f4efe0")
    b += nikolai(900, 884, 1.5, -1, arm=[(-18, 56), (-36, 100)], arm2=[(-8, 70), (-20, 110)], tilt=8)
    return b


def b7_zara():
    b = vgrad(0, 0, W, 480, "#9ab4cc", "#e0e8ec") + clouds(40, 4, 60, 240, "#ffffff", .6) + b7_water(480, "#6a94b0", "#3a6684", 41, "#ffffff", 50)
    b += path("M980 480 C1100 400 1300 360 1600 380 L1600 480 Z", "#8a9a78") + "".join(rect(1020 + i * 56, 410 - (i * 11) % 40 + (0 if i < 5 else 20), 48, 48 + (i * 7) % 30, ["#e8dcc0", "#d8c8a8", "#efe4cc"][i % 3]) + path(f"M{1016+i*56} {410-(i*11)%40+(0 if i < 5 else 20)} l28 -22 l28 22 Z", "#b0583a") for i in range(10))
    b += rect(1330, 250, 40, 160, "#d8ccac") + path("M1324 250 L1350 200 L1376 250 Z", "#b0583a")
    b += b7_ship(1000, 560, .7) + b7_ship(1300, 530, .45)
    b += rect(0, 700, W, 40, "#9a9484") + vgrad(0, 730, W, 170, "#b8b0a0", "#8a8474") + "".join(line(0, 780 + i * 40, W, 780 + i * 40, "#00000020", 3) for i in range(3))
    b += "".join(rect(x, 668, 30, 36, "#3a3028", 6) + ell(x + 15, 668, 18, 6, "#5a4a3a") for x in (260, 700, 1140))
    b += nikolai(480, 890, 1.7, 1, coat="#3a3a3e", arm=[(10, 60), (20, 96)], arm2=[(-10, 70), (-4, 110)], tilt=-4) + peasant(800, 890, 1.55, -1, coat="#5a4a3a", arm=[(-40, 30), (-80, 20)], arm2=[(-30, 40), (-70, 50)])
    return b


def b7_aged_parents():
    b = terrace_bg("dusk", 85)
    b += chair(400, 890, 1.6, "#4a2e1c", 1) + anna(400, 890, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(10, 70), (30, 90)], arm2=[(0, 64), (20, 90)], tilt=12) + b7_shawl(400, 890, 1.6, 1, "#6a5a72")
    b += nikolai(760, 884, 1.6, -1, arm=[(-16, 60), (-30, 100)], arm2=[(-8, 70), (-18, 112)], tilt=-6)
    b += woman(1180, 884, 1.5, -1, dress="#7a2a5a", hair="#3a2418", style="bun", wide=1.1, arm=[(-30, 30), (-70, 40)]) + circ(1170, 884 - 150 * 1.5 - 112 * 1.5 - 20, 4, GOLD)
    return b


def b7_uvar_far():
    b = vgrad(0, 0, W, 600, "#7a78b0", "#f0b078", "#f8dc98") + glow(1100, 500, 700, "#ffe0a0", .5) + hill(520, "#6a7a5a", 90, 20) + hill(580, "#4a5a42", 91, 16) + grass(600, ("#5a7a44", "#2e4a28"), 92, 50)
    b += path("M900 600 L960 600 L1500 900 L600 900 Z", "#bba982", e=op(.7))
    b += chair(520, 890, 1.9, "#4a2e1c", 1) + uvar(520, 890, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(40, 40), (110, 90)], arm2=[(20, 60), (80, 96)])
    b += g(table(0, 0, 260, 110, "#7a5a3a"), 900, 700, 1.0) + samovar(940, 696, .8) + cup(840, 700, 1.1) + tree(1480, 640, 480, seed=94) + tree(160, 640, 420, seed=95)
    return b


# ====================================================================== EXPORTS
SCENES_7 = [
    ("XXXII", 1, "701_doctor_and_trunks", b7_doctor),
    ("XXXII", 3, "702_anna_embraces_them", b7_anna_embrace),
    ("XXXII", 10, "703_bersenev_waits", b7_bersenev_waits),
    ("XXXII", 15, "704_sitting_down_to_part", b7_sit_down),
    ("XXXII", 18, "705_icon_and_champagne", b7_sledge_scene),
    ("XXXIII", 1, "706_gondola_on_the_lagoon", b7_gondola_lagoon),
    ("XXXIII", 3, "707_lido_shore", b7_lido_shore),
    ("XXXIII", 10, "708_austrian_officer", b7_austrian_officer),
    ("XXXIII", 19, "709_riva_dei_schiavoni", b7_riva),
    ("XXXIII", 21, "710_grand_canal", b7_grand_canal),
    ("XXXIII", 22, "711_the_opera_box", b7_opera_box),
    ("XXXIII", 27, "712_third_act", b7_third_act),
    ("XXXIII", 30, "713_moonlit_palaces", b7_moonlit_palaces),
    ("XXXIII", 31, "714_lagoon_at_night", b7_lagoon_night_view),
    ("XXXIII", 32, "715_elena_at_the_window", b7_night_room),
    ("XXXIII", 34, "716_insarov_asleep", b7_asleep),
    ("XXXIV", 1, "717_lupoyarov_arrives", b7_lup_arrives),
    ("XXXIV", 8, "718_lupoyarov_chatters", b7_lup_chatter),
    ("XXXIV", 9, "719_sofa_vigil", b7_sofa_vigil),
    ("XXXIV", 25, "720_dream_boat", b7_dream_boat),
    ("XXXIV", 26, "721_dream_snow", b7_dream_snow),
    ("XXXIV", 29, "722_i_am_dying", b7_dying),
    ("XXXIV", 35, "723_rendich_and_the_doctor", b7_rendich_doctor),
    ("XXXV", 1, "724_rendich_at_the_window", b7_rendich_window),
    ("XXXV", 19, "725_elena_kneels", b7_kneeling),
    ("XXXV", 20, "726_night_boat", b7_night_boat),
    ("XXXV", 21, "727_anna_reads_the_letter", b7_anna_letter),
    ("XXXV", 24, "728_nikolai_at_zara", b7_zara),
    ("XXXV", 25, "729_the_others_aged", b7_aged_parents),
    ("XXXV", 27, "730_uvar_gazes_afar", b7_uvar_far),
]

PART_ART_7 = {
    "XXXII": "702_anna_embraces_them",
    "XXXIII": "706_gondola_on_the_lagoon",
    "XXXIV": "722_i_am_dying",
    "XXXV": "724_rendich_at_the_window",
}

FIGURES_7 = [
    {"part": "XXXII", "after": 19, "art": "705_icon_and_champagne", "caption": "The last parental blessing in the snowy yard", "caption_ru": "Последнее родительское благословение во дворе, в снегу"},
    {"part": "XXXIII", "after": 9, "art": "707_lido_shore", "caption": "On the Lido: the wind blows from the east", "caption_ru": "На Лидо: ветер дует с востока"},
    {"part": "XXXIII", "after": 21, "art": "710_grand_canal", "caption": "Down the Grand Canal in April", "caption_ru": "По Большому каналу в апреле"},
    {"part": "XXXIII", "after": 30, "art": "713_moonlit_palaces", "caption": "Home again by moonlight", "caption_ru": "Домой при луне"},
    {"part": "XXXIV", "after": 25, "art": "720_dream_boat", "caption": "Elena's dream: the boat that moves of itself", "caption_ru": "Сон Елены: лодка, плывущая сама"},
    {"part": "XXXV", "after": 19, "art": "725_elena_kneels", "caption": "Elena beside the coffin", "caption_ru": "Елена у гроба"},
    {"part": "XXXV", "after": 22, "art": "727_anna_reads_the_letter", "caption": "Anna Vasilyevna receives the letter", "caption_ru": "Анна Васильевна получает письмо"},
]
