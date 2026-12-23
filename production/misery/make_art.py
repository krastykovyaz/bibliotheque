#!/usr/bin/env python3
"""The illustrations of Misery: art/*.svg (1600x900) and the two covers (3000x3000). Run in this folder."""
from art_base import *
from art_base import _ids


# a young, beardless man: art_base has no such head, so the hair is drawn here over a plain face
HEAD["young"], BUILD["young"] = 25, dict(sh=34, hip=28, leg=118, torso=104, belly=0)


def young(x, y, s=1.0, flip=1, coat="#3a4a6a", legs="#2d2b30", arm="down", hair="#3a2418"):
    hy = -(BUILD["young"]["leg"] + BUILD["young"]["torso"]) - 21
    b = man(0, 0, 1, 1, "young", coat, legs, "#1d1a1c", arm)
    b += path(f"M-21 {hy+8} C-32 {hy-42} 34 {hy-46} 31 {hy-6} C20 {hy-22} 2 {hy-12} -2 {hy-4} C-8 {hy-10} -14 {hy} -21 {hy+8} Z", hair)
    return g(b, x, y, s, flip)


def snow(seed, n=420, w=W, h=H, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(2, 6) * k, "#f2f4f8", op(f"{r.uniform(.35, .95):.2f}")) for _ in range(n))


def houses(seed, base, w=W, col=("#262b3e", "#2e3248", "#22273a")):
    r = R(seed)
    x, out = -40, ""
    while x < w:
        bw, bh = r.uniform(150, 260), r.uniform(230, 400)
        out += rect(x, base - bh, bw, bh, r.choice(col)) + rect(x - 6, base - bh - 14, bw + 12, 16, "#dfe4ee")
        for wy in range(int(base - bh + 34), int(base - 60), 78):
            for wx in range(int(x + 24), int(x + bw - 40), 62):
                out += rect(wx, wy, 30, 46, "#f0bd66" if r.random() < .28 else "#161a28", 3)
        x += bw + 6
    return out


def lantern(x, y, s=1.0):
    b = glow(0, -300, 190, "#ffc873", .75) + line(0, 0, 0, -268, "#14151c", 12) + rect(-22, -330, 44, 58, "#ffe4a3", 6) + poly([(-30, -328), (0, -356), (30, -328)], "#14151c") + rect(-26, -276, 52, 10, "#14151c")
    return g(b, x, y, s)


def horse(x, y, s=1.0, flip=1, head_down=False, snowy=True, col="#6e5444"):
    """A small thin cab horse facing right; (x, y) on the ground under its middle."""
    dark = "#4a382e"
    b = "".join(line(a, -130, a + d, -6, c, 17) + rect(a + d - 12, -12, 26, 14, "#231b18", 3) for a, d, c in ((-92, -4, dark), (58, 4, dark), (-66, 2, col), (84, -2, col)))
    b += path("M-130 -176 C-164 -150 -158 -100 -150 -66", "none", "#2e241f", 20)
    b += ell(-8, -160, 122, 58, col)
    if head_down:
        b += path("M70 -200 L150 -130 L176 -74 L146 -62 L108 -116 L60 -134 Z", col) + ell(166, -66, 24, 34, col, 'transform="rotate(-32 166 -66)"') + circ(158, -86, 4, INK) + path("M140 -112 l-6 -26 l18 14 Z", dark)
        b += path("M72 -204 L140 -142", "none", "#2e241f", 14)
    else:
        b += path("M58 -190 L126 -292 L162 -274 L122 -140 Z", col) + path("M126 -296 C160 -308 196 -264 214 -236 C204 -214 180 -220 160 -238 L132 -256 Z", col) + circ(160, -268, 5, INK) + path("M132 -292 l-2 -36 l24 28 Z", dark)
        b += path("M64 -200 L128 -296", "none", "#2e241f", 16)
    if snowy:
        b += path("M-120 -192 C-70 -232 30 -228 82 -196 C40 -212 -60 -214 -120 -192 Z", "#eef1f6")
    return g(b, x, y, s, flip)


def cabby(x, y, s=1.0, flip=1, snowy=True, bent=True):
    """Iona on the box, bent nearly double; (x, y) on the seat."""
    d = 30 if bent else 0
    b = path(f"M-44 4 C-58 -70 {-30+d} {-132+d} {20+d} {-122+d} C{62+d} {-108+d} 52 -40 46 4 Z", "#33405e") + path("M10 -6 L96 -2 L104 56", "none", "#2b3348", 28) + ell(112, 60, 26, 13, "#1d1a1c")
    b += path(f"M{8+d} {-86+d} L58 -38 L104 -48", "none", "#3c4a6c", 22) + circ(108, -48, 12, SKIN)
    hx, hy = 34 + d, -138 + d
    b += circ(hx, hy, 24, SKIN) + path(f"M{hx-10} {hy+10} C{hx-6} {hy+56} {hx+34} {hy+50} {hx+24} {hy+8} Z", "#c9c6c0") + circ(hx + 11, hy - 2, 2.6, INK)
    b += path(f"M{hx-30} {hy-10} C{hx-30} {hy-54} {hx+30} {hy-52} {hx+30} {hy-10} Z", "#3a2e28") + rect(hx - 32, hy - 16, 64, 12, "#54423a", 5)
    if snowy:
        b += path(f"M-40 -74 C{-20} {-128+d} {0+d} {-134+d} {18+d} {-124+d} C-4 {-112+d} -28 -96 -40 -74 Z", "#eef1f6") + ell(hx, hy - 44, 24, 9, "#eef1f6")
    return g(b, x, y, s, flip)


def sledge(x, y, s=1.0, flip=1):
    """A light Petersburg sledge; (x, y) on the snow under its middle. The box is at (110, -118)."""
    b = path("M-170 -6 L150 -6 C200 -8 214 -40 190 -60", "none", "#1d1a1c", 10)
    b += line(-110, -8, -100, -50, "#2a2024", 9) + line(90, -8, 80, -50, "#2a2024", 9)
    b += path("M-160 -150 C-176 -60 -130 -42 -60 -46 L120 -46 C150 -52 158 -86 150 -108 L90 -106 L76 -82 L-80 -80 C-116 -88 -126 -130 -124 -158 Z", "#6e2a2c") + rect(84, -118, 60, 14, "#3a2418", 5)
    b += path("M-150 -146 C-154 -90 -130 -62 -80 -60", "none", GOLD, 5)
    return g(b, x, y, s, flip)


def rig(x, y, s=1.0, flip=1, rider="", bent=True):
    b = horse(250, 0, 1.0) + line(40, -86, 330, -180, "#3a2418", 7) + path("M300 -230 C330 -300 392 -276 372 -210", "none", "#8a5a30", 12)
    b += sledge(-40, 0) + rider + cabby(62, -118, 1.0, 1, True, bent) + path("M160 -166 Q260 -210 410 -262", "none", "#241a16", 4)
    return g(b, x, y, s, flip)


def officer(x, y, s=1.0):
    b = path("M-48 0 C-52 -90 -30 -130 6 -130 C44 -128 56 -80 52 0 Z", "#5d6470") + path("M-30 -118 C-56 -150 -38 -198 4 -198 C40 -196 50 -160 34 -128 Z", "#4a505c") + circ(8, -156, 23, SKIN) + circ(18, -160, 2.6, INK)
    b += path("M6 -146 q14 -6 26 4", "none", "#5a3a28", 6) + rect(-14, -192, 46, 16, "#2f3a52", 4)
    return g(b, x, y, s)


def street():
    return vgrad(0, 0, W, H, "#1c2240", "#3a3f62", "#6a6478") + houses(3, 640) + rect(0, 640, W, 260, "#c8cfe0") + "".join(ell(x, 660 + (x % 7) * 9, 190, 26, "#dfe4ee") for x in range(0, 1700, 230))


def dusk():
    return street() + lantern(230, 720, 1.25) + lantern(1420, 700, 1.1) + rig(560, 824, 1.15) + snow(5)


def officer_fare():
    b = street() + lantern(1480, 700, 1.1) + lantern(120, 690, .9)
    b += rig(590, 830, 1.2, 1, officer(-90, -76, 1.05), False) + snow(8, 300)
    return b


def three_young_men():
    b = street() + lantern(140, 720, 1.2)
    b += rig(500, 830, 1.1, 1, "", True)
    b += young(1130, 862, 1.15, -1, "#2f3444", arm="up") + young(1290, 868, 1.15, -1, "#4a3a34", arm="front", hair="#8a5a2e")
    hunch = man(0, 0, 1, 1, "burkin", "#5a4a5e", arm="up", hat="hat") + ell(-26, -158, 36, 40, "#5a4a5e")
    b += g(hunch, 1440, 870, 1.0, -1)
    return b + snow(11, 340)


def the_yard():
    b = rect(0, 0, W, H, "#2e2420") + floor(720, "#40301f", "#241a10")
    b += rect(90, 200, 430, 520, "#d3c7ad", 18) + rect(70, 170, 470, 40, "#b9ab8e", 8) + rect(170, 470, 190, 160, "#1c1210", 60) + glow(265, 590, 190, "#ff9a3c", .8) + "".join(circ(x, 608, 20, c) for x, c in ((225, "#d7452f"), (262, "#f0892a"), (300, "#f6b23a")))
    for x, y, c in ((230, 172, "#5d6478"), (860, 790, "#6a5540"), (1180, 830, "#4f5c48")):
        b += ell(x + 60, y - 16, 150, 34, c) + circ(x - 76, y - 30, 30, SKIN) + path(f"M{x-102} {y-44} C{x-96} {y-74} {x-52} {y-70} {x-50} {y-40} Z", "#4a3222")
    b += rect(1000, 640, 460, 26, "#5a3a22", 6) + rect(1020, 660, 20, 80, "#3a2414") + rect(1420, 660, 20, 80, "#3a2414")
    b += lamp(1360, 540, .8) + rect(1300, 540, 130, 12, "#5a3a22")
    b += seated(660, 830, 1.5, 1, "peasant", "#33405e", "#2b3348", "down", slippers="#1d1a1c") + path("M652 582 C650 640 710 646 706 590 Z", "#c9c6c0")
    return b


def stable():
    b = rect(0, 0, W, H, "#2c2119") + "".join(rect(x, 0, 8, 700, "#1c140e") for x in range(0, 1600, 130)) + floor(700, "#5a4626", "#3a2c16")
    b += window(1240, 120, 220, 220, vgrad(1240, 120, 220, 220, "#101a3a", "#40587a") + snow(31, 60, 1600, 400, .6), "#6a5438")
    r = R(32)
    b += "".join(line(x := r.uniform(0, 1600), y := r.uniform(720, 890), x + r.uniform(-60, 60), y - r.uniform(2, 26), r.choice(("#c9a24a", "#a8843a", "#dcbc64")), 4) for _ in range(520))
    b += glow(720, 420, 520, "#ffb45a", .5) + rect(690, 250, 40, 62, "#ffe4a3", 8) + line(710, 0, 710, 250, "#14110e", 5) + poly([(678, 252), (710, 228), (742, 252)], "#14110e")
    b += horse(900, 852, 2.0, -1, False, False)
    # Iona stands by the horse's head and lays his hand on it
    b += man(330, 862, 1.6, 1, "peasant", "#33405e", "#2b3348", arm="up", eyes="open")
    return b


PICTURES = {"01_dusk": dusk, "02_officer": officer_fare, "03_young_men": three_young_men, "04_yard": the_yard, "05_stable": stable}


def cover(title, author, sub, size):
    b = vgrad(0, 0, 3000, 3000, "#121833", "#2a3054", "#5a5672") + g(houses(3, 640), 0, 960, 1.9) + rect(0, 2176, 3000, 824, "#c8cfe0") + rect(0, 2560, 3000, 440, "#dfe4ee")
    b += lantern(380, 2600, 3.2) + rig(1180, 2700, 3.0) + snow(41, 900, 3000, 3000, 2.0)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Misery", "ANTON CHEKHOV", "A STORY · 1886", 360)), ("cover_ru", ("Тоска", "АНТОН ЧЕХОВ", "РАССКАЗ · 1886", 360))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
