#!/usr/bin/env python3
"""The illustrations of Attalea princeps: art/*.svg (1600x900) and the two covers (3000x3000). Run in this folder."""
from art_base import *
from art_base import _ids

IRON = "#2c3a3e"


def frond(x, y, ang, ln, col, k=1.0):
    a = math.radians(ang)
    ex, ey = x + math.cos(a) * ln, y + math.sin(a) * ln + ln * .28
    cx, cy = x + math.cos(a) * ln * .55, y + math.sin(a) * ln * .75 - ln * .16
    out = path(f"M{x:.0f} {y:.0f} Q{cx:.0f} {cy:.0f} {ex:.0f} {ey:.0f}", "none", col, 9 * k)
    for i in range(1, 17):
        t = i / 17
        px = (1 - t) ** 2 * x + 2 * (1 - t) * t * cx + t * t * ex
        py = (1 - t) ** 2 * y + 2 * (1 - t) * t * cy + t * t * ey
        l = ln * .24 * math.sin(math.pi * (.12 + .83 * t))
        for d in (-1, 1):
            out += path(f"M{px:.0f} {py:.0f} q{math.cos(a)*l*.5+d*l*.12:.0f} {d*l*.25+l*.3:.0f} {math.cos(a)*l*.7+d*l*.3:.0f} {d*l*.3+l*.75:.0f}", "none", col, 6 * k)
    return out


def palm(x, base, top, s=1.0, cols=("#2f6a3a", "#3f8246", "#54954e")):
    """The tall palm: a ringed trunk from the ground (base) to the crown (top)."""
    b = path(f"M{x-24*s} {base} C{x-16*s} {(base+top)/2} {x-16*s} {(base+top)/2} {x-13*s} {top} L{x+13*s} {top} C{x+18*s} {(base+top)/2} {x+18*s} {(base+top)/2} {x+26*s} {base} Z", "#7a5c3c")
    y = base - 16
    while y > top + 10:
        b += path(f"M{x-19*s} {y} q{19*s} {10*s} {38*s} 0", "none", "#5a4028", 4)
        y -= 26 * s
    for i, (a, l) in enumerate(((-170, 250), (-140, 240), (-112, 200), (-68, 200), (-40, 240), (-10, 250), (20, 200), (160, 200), (-92, 170))):
        b += frond(x, top, a, l * s, cols[i % 3], s)
    return b + circ(x, top + 4, 22 * s, "#4f6b38")


def cactus(x, y, s=1.0):
    b = ell(0, -60, 56, 68, "#4f8a5a") + "".join(path(f"M{k} -120 C{k*1.7:.0f} -90 {k*1.7:.0f} -30 {k} 4", "none", "#3a6c46", 4) for k in (-28, 0, 28))
    b += "".join(line(px, py, px + 8, py - 7, "#e8e2c8", 2) for px in (-44, -18, 14, 40) for py in (-96, -66, -36)) + circ(8, -130, 12, "#d9556a")
    return g(b + poly([(-50, -6), (50, -6), (36, 50), (-36, 50)], "#a85a3a"), x, y, s)


def cycad(x, y, s=1.0):
    b = path("M-48 0 C-78 -50 -70 -120 -30 -130 L30 -130 C70 -120 78 -50 48 0 Z", "#8a6a44") + "".join(path(f"M-64 {-k} q64 18 128 0", "none", "#6a4e30", 5) for k in (30, 58, 86, 112))
    b += "".join(frond(0, -130, a, 130, "#557a3c", .7) for a in (-165, -130, -90, -50, -15))
    return g(b, x, y, s)


def fern(x, y, s=1.0):
    b = line(0, 0, 0, -190, "#5a4028", 18) + "".join(frond(0, -190, a, 140, "#6fa04e", .6) for a in (-175, -140, -105, -75, -40, -5))
    return g(b, x, y, s)


def bushy(x, y, s=1.0, col=("#3c6e3a", "#4f8444", "#2f5a32")):
    return g(line(0, 0, 0, -120, "#6a4a30", 12) + crown(0, -150, 80, 74, col, int(x) + 5, 50), x, y, s)


def herb(x, y, s=1.0, col="#b4c98a", climb=0):
    r = R(12)
    b = ""
    for _ in range(46):
        px, py = r.uniform(-90, 90), r.uniform(-26, 6)
        b += ell(px, py, r.uniform(11, 18), r.uniform(7, 10), r.choice((col, "#9fb878", "#c8d8a4")), f'transform="rotate({r.uniform(-40, 40):.0f} {px:.0f} {py:.0f})"')
    if climb:
        b += path(f"M0 0 " + " ".join(f"Q{(30 if i % 2 else -30)} {-i*climb/8+climb/16:.0f} 0 {-i*climb/8:.0f}" for i in range(1, 9)), "none", "#7f9a58", 6)
        b += "".join(ell((14 if i % 2 else -14), -i * climb / 16, 12, 7, col) for i in range(1, 16))
    return g(b, x, y, s)


def frames(broken=None, col=IRON, w=7):
    """The glass roof and walls: ribs of the vault and the bars."""
    b = path("M40 760 L40 380 C120 90 520 40 800 40 C1080 40 1480 90 1560 380 L1560 760", "none", col, 18)
    b += path("M40 380 C300 220 560 190 800 190 C1040 190 1300 220 1560 380", "none", col, w + 3)
    for x in range(160, 1500, 128):
        top = 40 + ((x - 800) / 760) ** 4 * 330
        b += line(x, top, x, 760, col, w)
        b += path(f"M{x} 420 q32 -54 64 -54 q32 0 64 54", "none", col, 4)
    b += line(40, 420, 1560, 420, col, w) + line(40, 580, 1560, 580, col, w)
    return b


def house(sky):
    return sky + rect(0, 760, W, 140, "#6a5236") + rect(0, 752, W, 16, "#8a7048")


def warm_sky():
    return vgrad(0, 0, W, H, "#c9dccb", "#dfe8cc", "#efe4bc")


def sunset():
    b = vgrad(0, 0, W, H, "#4a4a7a", "#d46a5a", "#f4b060") + glow(1200, 560, 420, "#ffd080", .8) + rect(0, 760, W, 140, "#4a5a3a")
    shape = "M300 760 L300 420 C350 200 600 160 800 160 C1000 160 1250 200 1300 420 L1300 760 Z"
    b += path(shape, "#c2503a", e=op(.55)) + palm(800, 760, 330, .9, ("#4a2a32", "#5a3038", "#3e222a")) + bushy(480, 760, 1.4, ("#4a2a32", "#5a3038", "#3e222a")) + bushy(1100, 760, 1.6, ("#4a2a32", "#5a3038", "#3e222a"))
    b += path("M300 760 L300 420 C350 200 600 160 800 160 C1000 160 1250 200 1300 420 L1300 760", "none", IRON, 14) + "".join(line(x, 200 if 500 < x < 1100 else 280, x, 760, IRON, 6) for x in range(380, 1260, 84)) + line(300, 430, 1300, 430, IRON, 8) + line(300, 590, 1300, 590, IRON, 6)
    b += "".join(line(x, 300, x, 160, IRON, 5) for x in (800,)) + weeds(3, 0, 1600, 880, 80, (20, 60))
    return b


def weeds(seed, x0, x1, y, n, h=(40, 100), cols=("#647a46", "#7d8f55", "#4d6238")):
    r = R(seed)
    return "".join(path(f"M{(x := r.uniform(x0, x1)):.0f} {y+r.uniform(-8, 14):.0f} q{r.uniform(-20, 20):.0f} {-(ht := r.uniform(*h))*.6:.0f} {r.uniform(-30, 30):.0f} {-ht:.0f}", "none", r.choice(cols), 5) for _ in range(n))


def plants():
    return fern(130, 790, 1.25) + bushy(330, 780, 1.3) + cycad(1180, 790, 1.2) + bushy(1420, 780, 1.6) + cactus(470, 760, 1.2)


def among_plants():
    b = house(warm_sky()) + frames() + plants() + palm(800, 790, 250, 1.0) + herb(800, 800, 1.2, climb=120)
    return b


def the_brazilian():
    b = house(warm_sky()) + frames() + fern(150, 800, 1.3) + bushy(1450, 790, 1.5) + palm(820, 800, 220, 1.1) + herb(820, 806)
    b += man(660, 868, 1.35, 1, "ivan", "#e6dcc0", "#8a7c5c", arm="up", hat="hat")
    # the director in his little glass cabin with a microscope
    b += rect(1040, 380, 320, 440, "#cfe4e0", 6, op(.45)) + rect(1040, 380, 320, 440, "none", 6, f'stroke="{IRON}" stroke-width="12"') + poly([(1020, 384), (1200, 316), (1380, 384)], IRON) + line(1200, 384, 1200, 820, IRON, 6)
    b += seated(1130, 812, 1.05, 1, "doctor", "#2f3b4c", "#2d2b30", "up") + rect(1200, 668, 140, 16, "#5a3a22") + line(1270, 684, 1270, 818, "#3a2414", 12)
    b += path("M1262 668 l26 -58 l18 8 l-24 56 Z", "#3a3a40") + rect(1248, 658, 54, 12, "#3a3a40") + circ(1300, 604, 10, GOLD)
    return b


def the_quarrel():
    b = house(warm_sky()) + frames() + palm(800, 790, 200, 1.0)
    b += cactus(330, 790, 2.1) + cycad(1250, 800, 1.7) + fern(560, 800, 1.5) + bushy(1050, 790, 1.6) + bushy(120, 790, 1.5) + bushy(1500, 790, 1.3) + herb(800, 806, 1.3, climb=90)
    return b


def breaking():
    b = vgrad(0, 0, W, H, "#56606e", "#8a929a", "#b8bcb8") + clouds(5, 24, 0, 400) + rect(0, 760, W, 140, "#6a5236")
    b += frames() + plants() + palm(800, 790, 130, 1.05)
    r = R(21)
    for _ in range(34):
        x, y = r.uniform(560, 1040), r.uniform(10, 300)
        b += poly([(x, y), (x + r.uniform(12, 40), y + r.uniform(-10, 24)), (x + r.uniform(-6, 18), y + r.uniform(20, 46))], "#e8f4f4", op(f"{r.uniform(.6, .95):.2f}"))
    b += path("M660 56 l60 34 l26 -30 M940 58 l-52 40 l-24 -22", "none", IRON, 12) + herb(800, 806, 1.2, climb=340)
    return b


def snow(seed, n=420, w=W, h=H, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(2, 5) * k, "#f2f4f8", op(f"{r.uniform(.35, .9):.2f}")) for _ in range(n))


def above_the_roof():
    b = vgrad(0, 0, W, H, "#4c5462", "#79818c", "#a8acac") + clouds(31, 36, 0, 560)
    b += "".join(rect(x, 620 - (x * 7) % 130, 90, 400, "#5a5e68", e=op(.7)) for x in range(0, 1600, 112)) + fir(150, 780, 2.0, "#26403a") + fir(1470, 770, 1.7, "#26403a")
    b += path("M140 900 L140 780 C300 600 560 570 800 570 C1040 570 1300 600 1460 780 L1460 900 Z", "#a8c4bc", e=op(.75))
    b += "".join(path(f"M800 570 C{x} 590 {x} 700 {x} 900", "none", IRON, 8) for x in range(200, 1500, 130)) + path("M140 780 C300 600 560 570 800 570 C1040 570 1300 600 1460 780", "none", IRON, 14) + line(140, 800, 1460, 800, IRON, 8)
    b += palm(800, 600, 300, 1.15) + path("M720 560 l40 30 M880 560 l-40 30", "none", IRON, 10) + snow(32)
    return b


def the_back_yard():
    b = vgrad(0, 0, W, H, "#59626e", "#8b949b", "#bfc3c0") + clouds(41, 20, 0, 300) + rect(0, 520, W, 380, "#5a4a3c")
    b += rect(100, 260, 620, 300, "#a8c0bc", e=op(.6)) + poly([(80, 262), (410, 140), (740, 262)], "#7d9a98") + "".join(line(x, 250, x, 560, IRON, 7) for x in range(100, 730, 78))
    b += fir(1430, 600, 1.6, "#26403a") + "".join(ell(x, y, 160, 26, "#e4e8ee") for x, y in ((180, 660), (1180, 640), (520, 860), (1420, 830)))
    b += path("M180 744 L1060 700 L1062 744 L186 800 Z", "#7a5c3c") + "".join(line(x, 800 - (x - 186) * .06, x + 14, 744 - (x - 180) * .05, "#5a4028", 5) for x in range(220, 1040, 50))
    b += "".join(frond(1060, 722, a, 330, c, 1.0) for a, c in ((-60, "#66763e"), (-28, "#7a7a44"), (0, "#5e6e3a"), (26, "#8a7a48")))
    b += herb(720, 706, 1.3, "#c8c47a") + ell(400, 772, 120, 16, "#eef1f6") + ell(1180, 790, 150, 18, "#eef1f6") + snow(42, 380)
    return b


PICTURES = {"01_sunset": sunset, "02_plants": among_plants, "03_brazilian": the_brazilian, "04_quarrel": the_quarrel, "05_breaking": breaking, "06_above": above_the_roof, "07_yard": the_back_yard}


def cover(title, author, sub, size):
    b = vgrad(0, 0, 3000, 3000, "#1a2444", "#3a4a6a", "#8a7a80") + snow(51, 500, 3000, 2400, 2.0)
    b += g(path("M140 900 L140 780 C300 600 560 570 800 570 C1040 570 1300 600 1460 780 L1460 900 Z", "#a8c4bc", e=op(.75))
           + "".join(path(f"M800 570 C{x} 590 {x} 700 {x} 900", "none", IRON, 8) for x in range(200, 1500, 130)) + path("M140 780 C300 600 560 570 800 570 C1040 570 1300 600 1460 780", "none", IRON, 14), -640, 1110, 2.68) + rect(0, 3000 - 100, 3000, 100, "#2c2a30")
    b += palm(1500, 2660, 1760, 2.1)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="640" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 740, 460, 7, GOLD) + rect(1370, 772, 260, 3, GOLD) + f'<text x="1500" y="900" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Attalea princeps", "VSEVOLOD GARSHIN", "A TALE · 1880", 290)), ("cover_ru", ("Attalea princeps", "ВСЕВОЛОД ГАРШИН", "СКАЗКА · 1880", 290))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
