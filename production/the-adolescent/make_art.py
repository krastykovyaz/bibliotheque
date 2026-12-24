#!/usr/bin/env python3
"""Pictures of The Adolescent: one for each part, and the two covers. Writes art/*.svg."""
import os, sys
sys.dont_write_bytecode = True
from artlib import *

YOUTH = dict(hair="#4a2c1a", style="short")


def embankment():
    """Part One: a September morning on a Petersburg canal; the young man walks with the letter sewn inside his coat."""
    r = R(11)
    b = vgrad(0, 0, 1600, 620, "#7e93a8", "#c3bfb8", "#e8c9a0") + glow(1220, 330, 380, "#ffe0a8", .7) + circ(1220, 330, 44, "#fbe8c4")
    # far bank
    x = -20
    while x < 1620:
        w, h = r.uniform(130, 230), r.uniform(150, 250)
        col = r.choice(["#8d7a74", "#a08c7c", "#7c7480", "#96806e"])
        b += rect(x, 560 - h, w, h, col) + rect(x - 4, 556 - h, w + 8, 12, "#5a4a4e")
        for row in range(int(h // 56)):
            for wx in range(int(x + 16), int(x + w - 24), 38):
                b += rect(wx, 560 - h + 26 + row * 52, 16, 30, "#f0cf90" if r.random() < .1 else "#4c4450")
        x += w + 6
    b += rect(700, 190, 90, 370, "#a8927c") + path("M690 196 Q745 90 800 196 Z", "#c79a4a") + rect(740, 62, 10, 90, "#c79a4a") + line(728, 82, 762, 82, "#c79a4a", 6)
    # canal with reflections
    b += rect(0, 560, 1600, 24, "#5a4e4a") + vgrad(0, 584, 1600, 150, "#6f7f8e", "#47566a")
    for _ in range(150):
        a, y = r.uniform(0, 1600), r.uniform(592, 726)
        b += line(a, y, a + r.uniform(20, 90), y, r.choice(["#e8c9a0", "#9fb0bc", "#8d7a74"]), 3, op(f"{r.uniform(.2,.6):.2f}"))
    # near embankment with iron railing
    b += rect(0, 730, 1600, 170, "#6e6260") + rect(0, 722, 1600, 20, "#8a7c76")
    b += "".join(line(a, 900, 800 + (a - 800) * .7, 742, "#5a4e4e", 3) for a in range(-200, 1900, 190))
    for a in range(30, 1600, 62):
        b += line(a, 728, a, 650, "#1e1a22", 7) + circ(a, 650, 6, "#1e1a22")
    b += line(0, 664, 1600, 664, "#1e1a22", 10) + "".join(path(f"M{a} 728 Q{a+31} 670 {a+62} 728", "none", "#1e1a22", 4) for a in range(30, 1600, 124))
    # street lamp
    b += line(330, 800, 330, 380, "#1e1a22", 12) + path("M300 380 L360 380 L348 320 L312 320 Z", "#f0e2b8", "#1e1a22", 6) + path("M296 320 L364 320 L330 296 Z", "#1e1a22")
    # the young man, a hand over the breast pocket
    b += ell(900, 868, 130, 16, "#000", op(.25)) + man(880, 866, 1.45, 1, coat="#2e3a52", trousers="#22202c", arm=[(44, 58), (8, 36)], **YOUTH)
    # a distant cab and passers-by
    b += g(horse(0, 0, .5, 1, "#3a2a24") + rect(-150, -100, 100, 46, "#24202a", 10) + circ(-120, -30, 30, "none", 'stroke="#1e1a22" stroke-width="7"') + man(-108, -70, .3, 1, sit=True), 1420, 790, 1.0)
    b += man(180, 772, .55, 1, coat="#3c3440", trousers="#2a2630") + woman(226, 772, .55, 1, dress="#6a4650", style="scarf", hair=DARK)
    # yellow leaves
    for _ in range(90):
        a, y = r.uniform(0, 1600), r.uniform(120, 895)
        b += ell(a, y, r.uniform(6, 11), r.uniform(3, 6), r.choice(["#c8862c", "#d9a63c", "#a85a24"]), f'transform="rotate({r.uniform(-60,60):.0f} {a:.0f} {y:.0f})"')
    return b


def roulette():
    """Part Two: the gaming house at night, the roulette wheel and the gold on the green cloth."""
    r = R(23)
    b = wall("#4a1e26", "#5e2a30", "#2a1814", 640)
    b += window(90, 130, 220, 330, ("#141a30", "#2a3454"), False, 5, "#7a3a24", False) + frame(1290, 150, 220, 170)
    for x in (480, 1120):
        b += glow(x, 180, 330, "#ffc873", .55) + line(x, 0, x, 140, "#1a1014", 6) + path(f"M{x-90} 190 Q{x} 90 {x+90} 190 Z", "#2e5a44") + ell(x, 190, 92, 12, "#fff0c0")
    # players behind the table
    b += man(330, 800, 1.25, 1, coat="#2a2a32", hair=GREY, moust=GREY) + man(1310, 800, 1.3, -1, coat="#26202c", hair=DARK, beard=(DARK, 40))
    b += woman(1150, 790, 1.2, -1, dress="#3e5a52", hair=DARK) + man(600, 770, 1.15, 1, coat="#3a2e28", hair="#8a5a30", style="bald", beard=("#8a5a30", 56))
    # the young man, well dressed, and his friend the prince
    b += man(800, 790, 1.35, 1, coat="#1e2a48", arm=[(52, 66), (104, 84)], **YOUTH)
    b += man(988, 790, 1.35, -1, coat="#5a5450", hair=FAIR, moust=FAIR)
    # table
    b += path("M230 640 L1370 640 L1480 900 L120 900 Z", "#4a2c1c") + path("M260 650 L1340 650 L1432 880 L170 880 Z", "#2f6a4a")
    for i in range(7):
        for j in range(3):
            x0 = 740 + i * 82 + j * 12
            y0 = 686 + j * 56
            b += path(f"M{x0} {y0} L{x0+76} {y0} L{x0+86} {y0+50} L{x0+10} {y0+50} Z", "#8a2a2a" if (i + j) % 2 else "#1a1418", "#d9cdb0", 3)
    # wheel
    cx, cy = 480, 760
    b += ell(cx, cy + 16, 200, 92, "#1a100c") + ell(cx, cy, 196, 88, "#7a4a26") + ell(cx, cy, 166, 74, "#c79a4a")
    import math
    for k in range(36):
        a0, a1 = math.radians(k * 10), math.radians(k * 10 + 10)
        col = "#3a7a4a" if k == 0 else ("#8a2a2a" if k % 2 else "#1a1418")
        b += path(f"M{cx} {cy} L{cx+156*math.cos(a0):.0f} {cy+70*math.sin(a0):.0f} L{cx+156*math.cos(a1):.0f} {cy+70*math.sin(a1):.0f} Z", col)
    b += ell(cx, cy, 90, 40, "#5a3420") + ell(cx, cy - 4, 56, 24, "#c79a4a") + line(cx, cy - 4, cx, cy - 52, "#d9b25a", 12) + circ(cx, cy - 56, 12, "#d9b25a") + circ(cx + 108, cy + 30, 10, "#f8f6ee")
    # gold and notes
    for bx, by, n in ((700, 850, 7), (762, 858, 4), (668, 866, 3), (1210, 846, 5)):
        for k in range(n):
            b += ell(bx, by - k * 9, 24, 9, "#e8bc4a", 'stroke="#8a6420" stroke-width="3"')
    for _ in range(26):
        b += ell(r.uniform(740, 1330), r.uniform(690, 866), 12, 5, "#e8bc4a", 'stroke="#8a6420" stroke-width="2"')
    b += rect(590, 826, 76, 34, "#d8cfae", 3, 'transform="rotate(-12 628 843)"')
    return b


def wanderer():
    """Part Three: the sickroom; the old pilgrim Makar Ivanovitch on his low bench in a ray of the setting sun."""
    b = wall("#8a7454", "#9a8462", "#4a3020", 660)
    b += window(150, 150, 300, 330, ("#e88a48", "#f6cc78"), False, 9, "#8a3a2c", False)
    b += glow(300, 330, 460, "#ffd27a", .6) + circ(300, 420, 40, "#fbe2a0") + rect(150, 430, 300, 50, "#6a4038")
    b += line(300, 150, 300, 480, "#2a1a14", 10) + line(150, 269, 450, 269, "#2a1a14", 8)
    # the slanting ray
    b += path("M170 200 L450 190 L1110 780 L700 830 Z", "#ffd27a", e=op(".30")) + path("M330 195 L450 190 L1060 740 L930 770 Z", "#fff0b8", e=op(".22"))
    # icon corner with its lamp
    b += rect(1420, 110, 110, 140, GOLD, 6) + rect(1434, 124, 82, 112, "#5a2a20") + ell(1475, 160, 22, 26, "#e4b89a") + path("M1448 236 Q1475 176 1502 236 Z", "#2c3a5a") + circ(1475, 160, 34, "none", f'stroke="{GOLD}" stroke-width="5"')
    b += line(1475, 260, 1475, 292, GOLD, 3) + glow(1475, 310, 110, "#ff7040", .7) + path("M1456 296 L1494 296 L1484 322 L1466 322 Z", "#a82a2a") + circ(1475, 290, 8, "#ffd04a")
    # sofa with a pillow and a blanket
    b += rect(1010, 540, 520, 150, "#5a2e2c", 26) + rect(1000, 640, 540, 90, "#70383a", 18) + ell(1470, 630, 70, 34, "#f0eadc") + line(1030, 730, 1030, 790, "#2a1a14", 20) + line(1510, 730, 1510, 790, "#2a1a14", 20)
    b += rug(760, 830, 430)
    # the old man on his bench
    b += rect(520, 724, 190, 22, "#6a4a2a", 6) + rect(532, 740, 16, 88, "#4a3020") + rect(682, 740, 16, 88, "#4a3020")
    b += man(610, 826, 1.3, 1, coat="#8a8478", trousers="#4a4450", hair="#eeeae0", style="long", beard=("#f4f0e6", 92), moust="#f4f0e6", sit=True,
             arm=[(30, 76), (84, 100)], arm2=[(4, 72), (64, 104)], wide=1.2, shirt="#e8e2d0")
    # the young man, listening, on a chair
    b += man(1050, 826, 1.3, -1, coat="#2e3a52", sit=True, seat="#3a2418", arm=[(30, 78), (80, 96)], **YOUTH)
    b += table(1300, 700, 190, 130) + cup(1270, 700, 1.3) + samovar(1340, 690, .8)
    return b


def cover(lang):
    S = 3000
    r = R(5)
    b = rect(0, 0, S, S, "#14182c")
    s = vgrad(0, 0, 1600, 1000, "#14182c", "#27304e", "#7a5064", "#d8905a") + circ(800, 860, 70, "#f8d498") + glow(800, 860, 520, "#ffb060", .6)
    x = -20
    while x < 1620:
        w, h = r.uniform(110, 210), r.uniform(90, 230)
        s += rect(x, 960 - h, w, h, "#181428") + path(f"M{x} {961-h} L{x+w/2:.0f} {925-h:.0f} L{x+w} {961-h} Z", "#181428")
        for wx in range(int(x + 16), int(x + w - 20), 40):
            for wy in range(int(960 - h + 22), 930, 52):
                if r.random() < .16:
                    s += rect(wx, wy, 14, 26, "#ffc873")
        x += w - 4
    s += rect(1150, 560, 14, 260, "#181428") + path("M1120 760 Q1157 660 1194 760 Z", "#181428") + rect(1122, 750, 70, 140, "#181428")
    s += vgrad(0, 950, 1600, 350, "#4a3a54", "#14101e")
    for _ in range(130):
        y = r.uniform(965, 1200)
        a = 800 + r.gauss(0, 40 + (y - 950) * .9)
        s += line(a, y, a + r.uniform(16, 70), y, "#ffc070", 4, op(f"{r.uniform(.2,.7):.2f}"))
    s += path("M-20 1230 L1620 1150 L1620 1700 L-20 1700 Z", "#100c16")
    s += line(300, 1330, 300, 820, "#08060c", 14) + glow(300, 790, 240, "#ffd27a", .7) + path("M266 820 L334 820 L320 756 L280 756 Z", "#ffe0a0", "#08060c", 7) + path("M260 756 L340 756 L300 726 Z", "#08060c")
    s += man(830, 1215, 1.9, 1, coat="#07060c", trousers="#07060c", hair="#07060c", shirt="#07060c", arm=[(42, 62), (8, 40)]).replace(SKIN, "#07060c").replace(SKIN2, "#07060c")
    b += g(s, 0, 520, S / 1600) + rect(0, 2900, S, 100, "#100c16")
    author, title, sub = ("ФЁДОР ДОСТОЕВСКИЙ", "Подросток", "РОМАН · 1875") if lang == "ru" else ("FYODOR DOSTOEVSKY", "The Adolescent", "A NOVEL · 1875")
    size = 420 if lang == "ru" else 340
    t = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="100" letter-spacing="24" fill="{GOLD}">{author}</text>'
    t += f'<text x="1500" y="700" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text><rect x="1270" y="{830 if lang == "ru" else 800}" width="460" height="6" fill="{GOLD}"/>'
    t += f'<text x="1500" y="940" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".9">{sub}</text>'
    if lang == "en":
        t += f'<text x="1500" y="1060" font-size="66" font-style="italic" fill="{CREAM}" opacity=".75">also known as A Raw Youth</text>'
    return svg(b + t + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    import artlib
    for name, fn in (("1_embankment", embankment), ("2_roulette", roulette), ("3_wanderer", wanderer)):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(svg(fn()))
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
