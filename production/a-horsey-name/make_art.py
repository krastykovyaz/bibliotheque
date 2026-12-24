#!/usr/bin/env python3
"""The illustrations of A Horsey Name: art/*.svg (1600x900) and the two covers (3000x3000). A country estate: the stout general with his
bandaged cheek, the steward who cannot remember the name, and horses in everybody's thoughts. Uses the drawing helpers of
../gooseberries/make_art.py. Run in this folder."""
import os, sys, math, importlib.util
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries", "make_art.py")
_s = importlib.util.spec_from_file_location("gb", _p); gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
for _k in dir(gb):
    if not _k.startswith("__"):
        globals()[_k] = getattr(gb, _k)


def shadow(x, y, rx=70, col="#3a2a18"): return ell(x, y + 2, rx, 14, col, op(.3))


def headpos(who, x, y, s, flip=1):
    """Where man() puts the head, in picture coordinates."""
    k = BUILD[who]
    return x + (8 if who == "burkin" else 5) * s * flip, y + (-(k["leg"] + k["torso"]) - HEAD[who] + 4) * s


def room(wall="#b9c2a4", floor="#8a6440", gy=640, dado="#8e9a7c"):
    b = rect(0, 0, W, gy, wall) + rect(0, gy - 190, W, 190, dado) + rect(0, gy - 196, W, 8, "#6d6a52")
    b += rect(0, gy, W, H - gy, floor)
    for k in range(-2, 20):
        b += line(k * 100, gy, k * 130 - 230, H, "#6e4e30", 3, op(.6))
    return b + rect(0, gy - 6, W, 10, "#5a4330")


def window(x, y, w=240, h=300, sky="#cfe0e4", frame="#f1ead6"):
    b = rect(x - 14, y - 14, w + 28, h + 28, frame, 4) + rect(x, y, w, h, sky)
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 9) + line(x, y + h * .4, x + w, y + h * .4, frame, 9)
    return b + rect(x - 24, y + h + 12, w + 48, 16, frame, 3)


def cover_frame(title, author, sub, size, art, bg, ground, light="#ffe2a0", title_fill=None):
    b = vgrad(0, 0, 3000, 3000, bg[0], bg[0], bg[1], ground, ground)
    b += glow(1500, 1900, 1100, light, .6) + rect(0, 2440, 3000, 560, ground) + ell(1500, 2660, 1000, 80, "#2a1c10", op(.22))
    b += art
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    lines = title.split("|")
    for i, l in enumerate(lines):
        t += f'<text x="1500" y="{680 + i * size * 1.02 - (90 if len(lines) > 1 else 0):.0f}" font-size="{size}" font-weight="700" fill="{title_fill or CREAM}">{l}</text>'
    yy = 800 + (len(lines) - 1) * size * 1.02 - (90 if len(lines) > 1 else 0)
    t += rect(1270, yy, 460, 7, GOLD) + rect(1370, yy + 32, 260, 3, GOLD) + f'<text x="1500" y="{yy + 170:.0f}" font-size="88" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


def write(pictures, covers):
    os.makedirs("art", exist_ok=True)
    for name, f in pictures.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, f in covers.items():
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(f())
    print(len(pictures), "pictures +", len(covers), "covers")

UNIFORM, STEW = "#2f4c3c", "#3f4a66"


def bandage(hx, hy, r):
    b = path(f"M{hx+r*.55} {hy+r*.75} C{hx-r*.3} {hy+r+6} {hx-r*.5} {hy-r*.4} {hx-4} {hy-r+1}", "none", "#f4efe4", 13)
    return b + path(f"M{hx-4} {hy-r} l-15 -16 l2 17 Z M{hx-2} {hy-r} l16 -13 l-3 17 Z", "#f4efe4")


def general(x, y, s=1.0, flip=1, arm="down", night=False, pen=False):
    coat = "#ece8dc" if night else UNIFORM
    b = man(0, 0, 1, 1, "fat", coat=coat, legs="#ece8dc" if night else "#26304a", boots="#7a2e2a" if night else "#1d1a1c", arm=arm, long=night, belt=None)
    hy = -(82 + 110) - 34 + 4
    b += bandage(5, hy, 34)
    b += path(f"M{24} {hy+16} q14 -8 28 6", "none", "#8a8278", 8)
    if not night:
        b += ell(-26, -176, 20, 8, GOLD) + ell(36, -176, 18, 8, GOLD) + "".join(circ(24, -160 + i * 24, 4, GOLD) for i in range(4)) + line(-22, -82, -30, -14, "#a03a34", 6)
    else:
        b += path(f"M{-28} {hy-20} C{-34} {hy-70} {30} {hy-68} {34} {hy-22} L{-42} {hy-48} Z", "#c8d4e0") + circ(-44, hy - 46, 9, "#f4efe4")
    return g(b, x, y, s, flip)


def steward(x, y, s=1.0, flip=1, arm="down", eyes="open", shirt_only=False):
    b = man(0, 0, 1, 1, "peasant", coat="#ece4d0" if shirt_only else STEW, legs="#38302a", arm=arm, long=not shirt_only, belt="#8a5a3a", eyes=eyes)
    if not shirt_only:
        b += path("M14 -198 l14 8 l-10 52 Z", "#e9e2d0")
    return g(b, x, y, s, flip)


def nag(x, y, s=1.0, flip=1, col="#8a5a34"):
    return horse(x, y, s, flip, col, droop=False) + g(circ(146, -238, 4, INK), x, y, s, flip)


def bubble(x, y, rx, ry, inner, tail=None):
    b = ""
    if tail:
        tx, ty = tail
        for k, r in ((.25, 10), (.5, 16), (.72, 22)):
            b += circ(tx + (x - tx) * k, ty + (y - ty) * k, r, "#fbf6ea")
    return b + ell(x, y, rx, ry, "#fbf6ea") + inner


def ask(x, y, size=90, col="#a03a34"):
    return text(x, y, "?", size, col, 'font-weight="700" text-anchor="middle"')


def study():
    b = room("#a86a52", "#7a5434", dado="#6e4636")
    b += window(90, 110, 220, 320, sky="#d4e4e4")
    b += rect(1180, 120, 200, 170, GOLD, 6) + rect(1194, 134, 172, 142, "#cfdcc8") + nag(1262, 258, .42, 1, "#5a3a24")
    b += "".join(circ(x, y, 5, "#c28468", op(.7)) for x in range(420, 1600, 90) for y in range(60, 420, 90) if not (1150 < x < 1420 and y < 320))
    return b


def desk(x, y, s=1.0):
    b = rect(-170, -150, 340, 24, "#6a452a", 5) + rect(-154, -126, 110, 126, "#5a3a22") + line(150, -126, 154, 0, "#5a3a22", 16)
    b += rect(-30, -160, 90, 12, "#f4efe4") + rect(74, -178, 28, 28, "#2a2a3a", 5) + line(88, -178, 112, -226, "#f4efe4", 6)
    return g(b, x, y, s)


def s_advice():
    b = study() + armchair(520, 830, 1.5, 1, "#8a3a34")
    b += shadow(540, 830, 120) + general(540, 830, 1.65, arm="up")
    b += shadow(1060, 835, 90) + steward(1060, 835, 1.6, -1, arm="front")
    b += path("M420 440 l-40 -20 M430 390 l-24 -36 M490 360 l0 -44", "none", "#f4d27a", 9)
    return b


def s_telegram():
    b = study() + shadow(380, 815) + woman(380, 815, 1.5, 1, "#8a6a9a", apron=None, arm="down", old=False)
    b += shadow(700, 835, 100) + general(700, 835, 1.55, arm="front") + desk(900, 840, 1.15)
    b += shadow(1330, 835, 80) + steward(1330, 835, 1.55, -1, arm="up", eyes="closed")
    b += bubble(1110, 190, 180, 130, nag(1090, 280, .65) + ask(1225, 190), tail=(1300, 440))
    return b


def s_household():
    b = vgrad(0, 0, W, 600, "#a8cce0", "#e8eedc") + clouds(5, 8, 0, 160, cols=("#ffffff", "#eef2ee"), k=.7)
    b += house(800, 600, 2.4, "#e6d3a8", "#8d4a3a", cols=True, win=5, wdt=300) + poplar(120, 640, 1.3, 3) + poplar(1500, 640, 1.2, 5)
    b += rect(0, 596, W, H - 596, "#a9bc6c") + stubble(9, 620, 890, 90, "#8aa050")
    b += shadow(230, 810) + woman(230, 810, 1.35, 1, "#8a4a44", scarf="#d8b04a", arm="down", old=True)
    b += shadow(560, 830) + man(560, 830, 1.35, 1, "nikolai", coat="#f1ede2", legs="#55504a", arm="up")
    b += shadow(880, 820, 50) + man(880, 820, 1.5, -1, "boy", coat="#c05a3a", legs="#3a4a5a", arm="up")
    b += shadow(1090, 835) + steward(1090, 835, 1.45, -1, arm="up", eyes="closed")
    b += shadow(1370, 820) + general(1370, 820, 1.35, -1, arm="up")
    b += bubble(300, 250, 130, 90, nag(285, 312, .45, col="#4c3326"), tail=(270, 480))
    b += bubble(700, 180, 120, 85, path("M660 205 C650 130 750 130 740 205", "none", "#6a6e74", 20) + "".join(circ(x, y, 4, "#fbf6ea") for x, y in ((668, 180), (680, 158), (720, 158), (732, 180))), tail=(600, 500))
    b += bubble(1010, 280, 115, 80, nag(1000, 335, .38, -1, "#b8862f"), tail=(1060, 480))
    b += bubble(1330, 170, 110, 80, ask(1330, 202, 110), tail=(1340, 400))
    return b


def s_night():
    b = vgrad(0, 0, W, 640, "#101a38", "#2a3a62", "#4a5a7a") + glow(260, 160, 260, "#cfe0ff", .55) + circ(260, 160, 56, "#f4f0d8")
    r = R(4)
    b += "".join(circ(r.uniform(0, W), r.uniform(10, 330), r.uniform(1.5, 3.2), "#f4f0d8") for _ in range(90))
    b += rect(0, 636, W, H - 636, "#2f3c38") + rect(840, 170, 760, 600, "#6a5138") + poly([(800, 182), (890, 90), (1600, 90), (1600, 182)], "#4a2e28")
    b += "".join(line(840, y, W, y, "#54402c", 4) for y in range(230, 760, 58))
    b += glow(1200, 440, 330, "#ffc86a", .7) + rect(1070, 310, 270, 300, "#e9dcc0", 4) + rect(1088, 328, 234, 264, "#ffd98a")
    b += shadow(1215, 590, 60) + g(man(0, 0, 1, 1, "peasant", coat="#ece4d0", legs="#38302a", arm="down", long=False, eyes="open"), 1230, 720, 1.4, -1, 'clip-path="url(#w)"')
    b += '<defs><clipPath id="w"><rect x="-200" y="-400" width="500" height="292"/></clipPath></defs>'
    b += line(1205, 328, 1205, 592, "#e9dcc0", 10) + line(1088, 430, 1322, 430, "#e9dcc0", 10) + rect(1046, 610, 318, 18, "#e9dcc0", 3)
    b += shadow(800, 830, 100) + general(800, 830, 1.7, arm="up", night=True)
    b += path("M1020 420 q18 -22 10 -48 M1048 440 q30 -18 32 -54", "none", "#f4f0d8", 7)
    return b


def s_oats():
    b = vgrad(0, 0, W, 520, "#9cc4dc", "#f1ead0") + clouds(12, 9, 0, 170, cols=("#ffffff", "#f4f1e8"), k=.7) + hill(500, "#c9b45e", 3)
    b += windmill(1480, 505, .8) + rect(0, 560, W, H - 560, "#d8bb62") + stubble(3, 570, 700, 160, "#a8862f")
    b += path("M0 790 C500 740 1000 760 1600 700 L1600 900 L0 900 Z", "#b59466")
    b += shadow(470, 800, 190) + nag(720, 800, 1.15, 1) + cart(440, 800, 1.6) + line(600, 720, 690, 660, "#4a3628", 9)
    b += seated(400, 735, 1.1, 1, "ivan", coat="#3a3a44", legs="#2d2b30", slippers="#1d1a1c", arm="down", hat="hat") + rect(286, 696, 300, 46, "#5a4332", 6)
    b += shadow(1210, 830, 90) + steward(1210, 830, 1.65, -1, arm="up")
    b += bubble(1150, 190, 215, 120, text(1150, 222, "Овсов!", 100, "#a03a34", 'font-weight="700" text-anchor="middle"'), tail=(1180, 440)) if False else ""
    b += bubble(1150, 200, 190, 125, "".join(path(f"M{x} 270 Q{x+6} 200 {x+14} 150", "none", "#a8862f", 6) + "".join(ell(x + 14 + d, y, 7, 16, "#d9b446", f'transform="rotate({d*2} {x+14+d} {y})"') for d, y in ((-12, 165), (12, 150), (-10, 135), (8, 122))) for x in (1070, 1135, 1200)), tail=(1180, 440))
    b += path("M1350 420 l44 -30 M1370 480 l52 -6 M1330 370 l24 -44", "none", "#a03a34", 10)
    return b


PICTURES = {"1_advice": s_advice, "2_telegram": s_telegram, "3_household": s_household, "4_night": s_night, "5_oats": s_oats}


def cover(title, author, sub, size):
    art = general(780, 2660, 4.2, arm="down") + nag(2000, 2660, 4.3, -1)
    art += bubble(2450, 1560, 240, 190, ask(2450, 1630, 230), tail=(2000, 1750))
    return cover_frame(title, author, sub, size, art, ("#6e3a30", "#d8b878"), "#8a7048")


if __name__ == "__main__":
    write(PICTURES, {"cover": lambda: cover("A Horsey|Name", "ANTON CHEKHOV", "A SKETCH · 1885", 340), "cover_ru": lambda: cover("Лошадиная|фамилия", "АНТОН ЧЕХОВ", "СЦЕНКА · 1885", 330)})
