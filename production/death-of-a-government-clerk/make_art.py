#!/usr/bin/env python3
"""The illustrations of The Death of a Government Clerk: art/*.svg (1600x900) and the two covers (3000x3000). The stalls of a summer theatre,
the general's reception room, and the sofa at home. Uses the drawing helpers of ../gooseberries/make_art.py. Run in this folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries"))
import importlib.util
_s = importlib.util.spec_from_file_location("gb", os.path.join(sys.path[0], "make_art.py")); gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
for _k in dir(gb):
    if not _k.startswith("__"):
        globals()[_k] = getattr(gb, _k)

UNIFORM, TAIL = "#2e4a44", "#27324c"
HEAD.update({"general": 30, "clerk": 25})
BUILD.update({"general": dict(sh=44, hip=40, leg=104, torso=112, belly=24), "clerk": dict(sh=28, hip=23, leg=116, torso=104, belly=0)})
_head = gb.head


def head(who, x=0, y=0, hat=None, eyes="open"):
    """The general: bald, grey side whiskers and heavy brows. The clerk: thin, brown hair brushed forward."""
    b = _head(who, x, y, hat, eyes)
    r = HEAD.get(who, 26)
    if who == "general":
        b += ell(x - 2, y - r * .66, r * .4, r * .18, "#f4d2ac", op(.9))
        b += path(f"M{x-r} {y-6} C{x-r-8} {y+14} {x-r*.4} {y+r+10} {x+6} {y+r+2} C{x-6} {y+12} {x-r*.3} {y+4} {x-r*.45} {y-10} Z", "#d5d2ca")
        b += path(f"M{x+r*.3} {y-13} q10 -6 20 -1", "none", "#b9b5aa", 6) + path(f"M{x+r*.5} {y+13} q10 -5 20 6", "none", "#c9c5bb", 6)
    if who == "clerk":
        b += path(f"M{x-r} {y+6} C{x-r-6} {y-r-12} {x+r} {y-r-14} {x+r+3} {y-r*.45} C{x+4} {y-r*.62} {x-r*.4} {y-r*.3} {x-r*.45} {y+r*.55} Z", "#6b4a32")
    return b


gb.head = head      # man() and seated() of the helpers look the head up there


def chair(x, y, flip=1):
    """A red theatre seat; the sitter faces right."""
    b = path("M-78 -82 C-92 -170 -84 -226 -52 -228 C-30 -226 -32 -170 -38 -92 Z", "#7a2430") + rect(-72, -96, 110, 26, "#8d2c38", 10)
    b += line(-60, -72, -66, 0, "#3a2414", 12) + line(24, -72, 30, 0, "#3a2414", 12) + path("M-70 -222 q14 -10 30 0", "none", GOLD, 5)
    return g(b, x, y, 1, flip)


def shadow(x, y, rx=70): return ell(x, y + 2, rx, 14, "#000", op(.3))


def spray(x, y, s=1.0):
    r = R(9)
    b = ""
    for _ in range(60):
        d, a = r.uniform(20, 190), r.uniform(-.36, .46)
        b += circ(d * math.cos(a), d * math.sin(a), r.uniform(2.5, 6.5), "#e8f4fa", op(f"{r.uniform(.6, .95):.2f}"))
    return g(b, x, y, s)


def footlights(x0, x1, y):
    return "".join(glow(x, y - 8, 46, "#ffe2a0", .8) + ell(x, y, 16, 8, "#ffe9b0") for x in range(x0, x1, 90))


def theatre():
    b = rect(0, 0, W, H, "#2a1c24")
    b += vgrad(1120, 110, 480, 500, "#35506a", "#8aa0a8", "#d8b878")                                   # the stage, a set of Corneville
    b += house(1350, 600, 1.3, "#b9a68a", "#7a3f33", win=3, wdt=200)
    for k, x in enumerate((1220, 1470)):
        b += rect(x - 6, 250, 12, 200, "#4a3626") + crown(x, 230, 66, 80, ("#4c662c", "#5f7a36"), k + 3, 30)
    for i, x in enumerate((1330, 1356)):                                                                # three small bells
        b += line(x + 60 * i, 110, x + 60 * i, 170, "#2e2118", 4) + path(f"M{x+60*i-24} 214 C{x+60*i-18} 150 {x+60*i+18} 150 {x+60*i+24} 214 Z", GOLD)
    b += path("M1080 60 L1600 60 L1600 190 C1500 130 1420 210 1340 130 C1270 200 1200 120 1150 210 C1170 400 1130 520 1160 640 L1080 640 Z", "#8a2430")
    b += rect(1060, 40, 540, 36, GOLD) + rect(1070, 600, 530, 40, "#4a2c18") + footlights(1110, 1600, 604)
    for x in (130, 430, 730):
        b += glow(x, 200, 190, "#ffc06a", .5) + rect(x - 8, 196, 16, 44, "#a9812f") + circ(x, 188, 18, "#ffe9b0")
    r = R(4)
    for row, y in ((0, 420), (1, 490)):                                                                 # the other spectators, far rows
        for x in range(40, 1040, 118):
            c = r.choice(("#4a3a48", "#3e4152", "#52423a"))
            b += ell(x + row * 55, y + 62, 52, 70, c) + circ(x + row * 55 + 6, y - 18, 24, r.choice(("#8a6650", "#76584a"))) + path(f"M{x+row*55-18} {y-26} q22 -34 46 -4", "none", "#241a1c", 14)
    b += rect(0, 560, W, H - 560, "#2a1c24", 0, op(.55)) + floor(800, "#43262a", "#2a161a")
    return b


def s_sneeze():
    b = theatre()
    b += shadow(880, 840, 130) + chair(880, 840) + seated(880, 840, 1.55, 1, "general", coat=UNIFORM, legs="#23262e", slippers="#141214")
    b += shadow(370, 850, 120) + chair(370, 850) + g(seated(0, 0, 1.0, 1, "clerk", coat=TAIL, legs="#23262e", arm="up", eyes="closed", slippers="#141214"), 370, 850, 1.55)
    b += spray(560, 500, 1.35)
    b += rect(494, 548, 46, 24, "#1d1a1c", 8) + circ(542, 560, 14, GOLD)                                  # the opera glass he has just lowered
    return b


def room(wall="#8a8f7a", dado="#5c6152"):
    b = rect(0, 0, W, 640, wall) + rect(0, 480, W, 160, dado) + rect(0, 474, W, 12, "#a9a48a")
    return b + floor(640, "#6a4a30", "#43301e")


def s_reception():
    b = room()
    b += window(140, 110, 250, 320, vgrad(140, 110, 250, 320, "#a8c0cc", "#e0ddd0"), curtain="#6d5a4a")
    b += portrait(620, 80, 200, 260, "general") + rect(1240, 110, 220, 530, "#4a3020", 6) + rect(1262, 134, 176, 220, "#5a3c28", 4) + rect(1262, 380, 176, 230, "#5a3c28", 4) + circ(1275, 400, 10, GOLD)
    b += shadow(230, 800) + woman(230, 800, 1.3, 1, dress="#3e3a4a", apron=None, scarf="#4a3a34", arm="down", old=True)
    b += shadow(410, 790) + man(410, 790, 1.3, 1, "peasant", coat="#7a5a3a", legs="#35302c")
    b += shadow(1000, 810, 90) + man(1000, 810, 1.5, -1, "general", coat=UNIFORM, legs="#23262e", arm="front", belt="#c79a4a")
    b += "".join(circ(1000 - 36, 810 - 290 + i * 34, 5, GOLD) for i in range(4))
    b += shadow(680, 820) + g('<g transform="rotate(12)">' + man(0, 0, 1, 1, "clerk", coat=TAIL, legs="#23262e", arm="front", shirt="#f2ecdc") + "</g>", 680, 820, 1.45)
    return b


def s_be_off():
    b = room("#7f6a62", "#54423e")
    b += rect(60, 90, 300, 550, "#4a3020", 6) + rect(90, 120, 240, 520, "#1e1614") + portrait(1260, 90, 180, 240, "general")
    b += rect(900, 560, 420, 40, "#5a3a22", 6) + rect(930, 600, 34, 180, "#4a2e1a") + rect(1260, 600, 34, 180, "#4a2e1a") + rect(1040, 540, 120, 22, "#efe9da")
    b += shadow(760, 830, 100) + man(760, 830, 1.75, -1, "general", coat=UNIFORM, legs="#23262e", arm="up", belt="#c79a4a", walk=True)
    hx, hy = 760 - 5 * 1.75, 830 - (104 + 112 + 26) * 1.75
    b += circ(hx, hy, 52, "#8a3a70", op(.45))                                                            # "suddenly purple"
    b += path(f"M{hx-90} {hy-60} l-34 -22 M{hx-96} {hy-6} l-46 -2 M{hx-84} {hy+44} l-36 24", "none", CREAM, 8)
    b += shadow(330, 820) + g('<g transform="rotate(-9)">' + man(0, 0, 1, 1, "clerk", coat=TAIL, legs="#23262e", arm="out", shirt="#f2ecdc", walk=True) + "</g>", 330, 820, 1.45)
    return b


def s_sofa():
    b = rect(0, 0, W, 640, "#3a3a48") + rect(0, 480, W, 160, "#2e2e3a") + floor(640, "#3e2c20", "#271b12")
    b += window(1150, 100, 270, 340, vgrad(1150, 100, 270, 340, "#1c2440", "#47506e") + circ(1345, 180, 30, "#e9e4c8"), curtain="#4a3440")
    b += portrait(330, 90, 150, 190, "lady", seed=2)
    b += shadow(690, 800, 430)
    b += path("M270 640 C250 450 330 440 380 520 L380 640 Z", "#5a3a2a") + rect(300, 500, 800, 140, "#6a4430", 40) + path("M1030 640 C1040 500 1150 500 1140 640 Z", "#5a3a2a")
    b += rect(290, 620, 840, 80, "#7d5238", 20) + "".join(line(x, 696, x, 790, "#2e1d12", 22) for x in (330, 1090))
    lying = man(0, 0, 1, 1, "clerk", coat=TAIL, legs="#23262e", arm="down", shirt="#f2ecdc", eyes="closed")
    b += ell(510, 590, 74, 36, "#d9d0bc") + f'<g transform="translate(905 590) rotate(-90) scale(1.55)">{lying}</g>'
    b += table(1330, 830, 1.0, w=200) + lamp(1330, 726, .9)
    return b


PICTURES = {"1_sneeze": s_sneeze, "2_reception": s_reception, "3_be_off": s_be_off, "4_sofa": s_sofa}


def cover(lines, author, sub, size):
    b = vgrad(0, 0, 3000, 3000, "#2a1c24", "#2a1c24", "#6a2630", "#43262a", "#2a161a")
    b += glow(1700, 1900, 1100, "#ffc06a", .45) + rect(0, 2620, 3000, 380, "#3a2024")
    for x, f in ((2160, chair), (660, chair)):
        b += g(f(0, 0), x, 2720, 4.2)
    b += g(seated(0, 0, 1.0, 1, "general", coat=UNIFORM, legs="#23262e", slippers="#141214"), 2160, 2720, 4.2)
    b += g(seated(0, 0, 1.0, 1, "clerk", coat=TAIL, legs="#23262e", arm="up", eyes="closed", slippers="#141214"), 660, 2720, 4.2)
    b += spray(1210, 1800, 3.4)
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="250" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    for i, l in enumerate(lines):
        t += f'<text x="1500" y="{560 + i * size * 1.12:.0f}" font-size="{size}" font-weight="700" fill="{CREAM}">{l}</text>'
    y = 560 + (len(lines) - 1) * size * 1.12
    t += rect(1270, y + 90, 460, 7, GOLD) + rect(1370, y + 122, 260, 3, GOLD) + f'<text x="1500" y="{y + 250:.0f}" font-size="88" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["The Death of a", "Government Clerk"], "ANTON CHEKHOV", "A STORY · 1883", 280)), ("cover_ru", (["Смерть", "чиновника"], "АНТОН ЧЕХОВ", "СЛУЧАЙ · 1883", 340))):
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
