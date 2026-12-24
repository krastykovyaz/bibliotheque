#!/usr/bin/env python3
"""Pictures of Humiliated and Insulted: one per part (and the epilogue) and the covers EN / RU. artlib.py is the helper library of Crime and Punishment."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *

def dog(x, y, s=1.0, col="#8a7a68", flip=-1):
    b = path("M-50 -62 L-54 0 M-30 -60 L-26 0 M34 -60 L30 0 M52 -62 L58 0", "none", col, 9)
    b += path("M-62 -72 C-40 -92 30 -84 56 -74 C62 -60 44 -50 20 -52 C-6 -46 -44 -46 -60 -58 Z", col)
    b += path("M46 -74 C62 -82 70 -74 78 -56 C90 -48 102 -38 100 -30 L82 -28 C68 -34 56 -50 46 -60 Z", col) + path("M70 -66 C62 -52 62 -36 72 -34 C80 -42 80 -58 70 -66 Z", "#5e5044")
    b += path("M-60 -68 C-76 -56 -78 -34 -76 -16", "none", col, 6) + circ(84, -50, 3, INK)
    return g(b, x, y, s, flip)

def old_man_and_dog():
    b = vgrad(0, 0, W, 700, "#2c3054", "#7a5a68", "#e09a5a", "#f4c878") + glow(1180, 470, 520, "#ffd890", .55)
    r = R(2)
    x = 0
    while x < W:                                                        # the far side of the Prospect
        w, h = r.uniform(130, 230), r.uniform(230, 380)
        b += rect(x, 700 - h, w + 2, h, r.choice(["#4a3a42", "#55404a", "#41343e"])) + rect(x - 4, 700 - h, w + 10, 14, "#2c222c")
        b += "".join(rect(x + 20 + c * 46, 700 - h + 40 + j * 62, 22, 36, "#f2b860" if r.random() < .16 else "#2a2230") for c in range(int((w - 30) // 46)) for j in range(int((h - 80) // 62)))
        x += w
    b += rect(70, 250, 520, 470, "#6a4a3a") + rect(56, 236, 548, 24, "#3a261e")
    for wx in (110, 250, 390): b += rect(wx, 300, 90, 120, "#2a2230") + line(wx + 45, 300, wx + 45, 420, "#4a3028", 6)
    b += rect(110, 480, 440, 46, "#2e1c16", 4) + "".join(circ(140 + i * 36, 503, 7, GOLD) for i in range(12))
    b += rect(130, 540, 280, 170, "#ffd27a") + line(223, 540, 223, 710, "#4a2a1c", 8) + line(316, 540, 316, 710, "#4a2a1c", 8) + glow(270, 620, 330, "#ffc868", .6)
    for px in (170, 265, 360): b += ell(px, 660, 30, 10, "#f8f0dc") + path(f"M{px-22} 658 Q{px} 610 {px+22} 658 Z", "#b86a3a") + circ(px, 622, 6, "#c4432e")
    b += rect(440, 540, 90, 180, "#3a241a") + circ(455, 630, 6, GOLD)
    b += rect(0, 700, W, 40, "#8a7a74") + vgrad(0, 740, W, 160, "#4a4048", "#201c26")
    b += "".join(line(x, 740 + j * 40, x + 60, 740 + j * 40, "#2e2832", 4) for x in range(0, W, 110) for j in range(4))
    b += path("M720 812 L330 880 L560 884 L800 820 Z", "#000", None, 0, op(".28"))
    b += man(850, 815, 1.25, -1, "#3c342c", "#27221f", "#d8d2c4", "long", ("#cfc9bc", 46), None, tall=1.12, wide=.82, arm=[(22, 62), (52, 108)], tilt=14)
    b += line(786, 580, 746, 815, "#2a1a10", 8) + ell(848, 380, 42, 9, "#1c1714") + path("M824 380 C824 346 874 344 872 380 Z", "#2a2420")
    b += dog(990, 815, 1.25)
    b = b
    b += rect(1420, 330, 14, 470, "#17131a") + path("M1400 300 L1454 300 L1442 345 L1412 345 Z", "#17131a") + rect(1412, 306, 30, 30, "#ffd880") + glow(1427, 320, 120, "#ffd880", .5)
    return b

def natasha_window():
    b = wall("#3a3448", "#484058", "#2e2024", 690)
    b += rect(520, 70, 560, 520, "#1e1418") + vgrad(540, 90, 520, 480, "#141a34", "#2e3a5e", "#6a6e8e")
    r = R(9)
    b += "".join(rect(x, 420 - h, 74, h + 60, "#1c2038") for x, h in ((540, 70), (616, 130), (692, 60), (770, 100), (850, 40), (924, 150), (986, 90)))
    b += "".join(rect(r.uniform(550, 1040), r.uniform(320, 440), 10, 16, "#f4c870") for _ in range(16))
    b += rect(540, 478, 520, 92, "#aab4cc") + path("M540 508 L1060 494 L1060 540 L540 556 Z", "#1a2242") + "".join(line(x, 478, x, 500, "#20263c", 6) for x in range(560, 1060, 46)) + line(540, 478, 1060, 478, "#20263c", 7)
    b += "".join(circ(r.uniform(545, 1055), r.uniform(95, 470), r.uniform(2, 4.5), "#f4f6ff", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(150))
    b += line(800, 90, 800, 570, "#1e1418", 14) + line(540, 250, 1060, 250, "#1e1418", 10) + rect(500, 570, 600, 30, "#4a3026")
    for x0, d in ((500, 1), (1100, -1)):
        b += path(f"M{x0-d*20} 40 L{x0+d*130} 40 C{x0+d*110} 240 {x0+d*20} 320 {x0+d*70} 640 L{x0-d*40} 640 Z", "#6e2a3a")
    b += rect(450, 36, 700, 22, GOLD, 6)
    b += candle(690, 570, 1.35) + glow(690, 500, 340, "#ffc873", .4)
    b += woman(930, 790, 1.6, -1, "#31405e", DARK, "bun", arm=[(30, 56), (76, 34)], arm2=[(10, 58), (44, 60)])
    b += rect(120, 600, 250, 20, "#4a3026") + rect(140, 620, 18, 150, "#2e1c16") + rect(330, 620, 18, 150, "#2e1c16") + samovar(245, 600, .9) + cup(330, 594)
    b += frame(150, 170, 190, 230) + rect(1240, 120, 120, 160, GOLD, 4) + rect(1250, 130, 100, 140, "#6a3a22") + circ(1300, 180, 24, "#e8c070") + path("M1270 260 Q1300 190 1330 260 Z", "#8a3a2a") + candle(1300, 350, .5)
    return b

def courtyard():
    b = vgrad(0, 0, W, H, "#10121e", "#22222e", "#161218")
    for x, w, c in ((0, 520, "#3a3430"), (1090, 510, "#342e2c")):
        b += rect(x, 0, w, 760, c)
        r = R(x + 4)
        b += "".join(rect(x + 60 + i * 150, 60 + j * 170, 70, 100, "#e8a850" if (i, j) == (1, 1) and x else "#16141c") + line(x + 95 + i * 150, 60 + j * 170, x + 95 + i * 150, 160 + j * 170, c, 5) for i in range(3) for j in range(3))
    b += rect(520, 90, 570, 670, "#2a2628") + "".join(rect(560 + i * 140, 140 + j * 150, 54, 80, "#141218") for i in range(4) for j in range(2))
    b += path("M690 760 L690 500 C690 420 900 420 900 500 L900 760 Z", "#1a1014") + path("M712 760 L712 512 C712 448 878 448 878 512 L878 760 Z", "#c8863c") + glow(795, 600, 300, "#ffb860", .65)
    b += path("M712 760 L712 520 L752 540 L752 748 Z", "#4a2c1c")
    b += vgrad(0, 760, W, 140, "#34303a", "#141218") + path("M712 760 L878 760 L1010 900 L590 900 Z", "#e8a850", None, 0, op(".22"))
    r = R(11)
    b += "".join(ell(r.uniform(0, W), r.uniform(780, 890), r.uniform(20, 80), 5, "#8a90a8", op(".22")) for _ in range(22))
    b += g(woman(0, 0, 1, 1, "#7a3a3e", DARK, "long", arm=[(8, 58), (22, 96)]), 795, 772, .72)
    b += man(1050, 830, 1.38, -1, "#2a3448", "#1e1c28", BROWN, "short", arm=[(52, 44), (112, 66)])
    b += rect(250, 620, 160, 140, "#4a3426", 6) + "".join(line(250, y, 410, y, "#2a1c14", 8) for y in (650, 700, 740)) + rect(1220, 660, 90, 110, "#3a2a20", 30)
    return b + rain(4, 520, .42)

def locket():
    b = wall("#5a3a32", "#6a463a", "#3a251c", 700) + rect(80, 110, 260, 320, "#1c2038") + line(210, 110, 210, 430, "#2a1a14", 10) + line(80, 220, 340, 220, "#2a1a14", 8) + rect(60, 430, 300, 20, "#3a261c")
    b += path("M50 90 L150 90 C130 230 90 300 110 470 L50 470 Z", "#8a4a3a") + path("M370 90 L270 90 C290 230 330 300 310 470 L370 470 Z", "#8a4a3a")
    b += frame(1260, 130, 200, 250) + glow(800, 300, 700, "#ffc873", .3)
    b += man(330, 800, 1.45, 1, "#4a4038", "#2c2620", "#cfc9c0", "bald", ("#cfc9c0", 44), None, sit=True, seat="#3a2016", arm=[(34, 66), (92, 70)])
    b += woman(1290, 800, 1.45, -1, "#4f5a6e", "#cfc9c0", "scarf", sit=True, seat="#3a2016", arm=[(30, 62), (84, 66)])
    b += g(woman(0, 0, 1, 1, "#8a3a42", DARK, "long", arm=[(16, 56), (52, 70)]), 640, 700, 1.05)
    b += table(810, 600, 760, 270) + lamp(990, 596, 1.1) + samovar(780, 590, 1.0) + cup(590, 604, 1.2) + cup(1140, 604, 1.2)
    b += path("M640 628 C660 660 720 672 762 650", "none", GOLD, 4) + ell(790, 640, 34, 26, GOLD) + ell(790, 640, 25, 19, "#f4e6cc") + circ(790, 634, 8, "#e2b45c") + path("M778 654 Q790 638 802 654 Z", "#8a3a42")
    b += ell(848, 632, 30, 23, "#8a6a2a") + ell(848, 632, 22, 16, "#b58a42")
    return b

def garden():
    b = vgrad(0, 0, W, 520, "#7fb0d8", "#cfe4ea", "#f8ecc8") + glow(1250, 140, 420, "#fff0b0", .8)
    b += rect(0, 330, W, 200, "#b08a62") + "".join(line(x, 330, x, 530, "#8a6a48", 5) for x in range(0, W, 46)) + rect(0, 322, W, 16, "#7a5a3c")
    b += rect(1180, 190, 420, 340, "#d9cdb0") + path("M1150 200 L1390 90 L1620 200 Z", "#3f6a4a") + "".join(rect(x, 260, 80, 110, "#5a6a80") + line(x + 40, 260, x + 40, 370, "#efe9dc", 7) for x in (1240, 1420))
    b += vgrad(0, 500, W, 400, "#7a9a4a", "#3f5a30")
    b += tree(150, 640, 560, seed=1) + tree(520, 560, 430, seed=4) + tree(1060, 560, 400, seed=7)
    b += path("M300 900 C520 760 760 700 1190 500 L1250 510 C960 700 700 790 520 900 Z", "#d8c090") + path("M1320 900 C1100 770 760 660 380 530 L430 520 C820 620 1180 730 1520 900 Z", "#cdb484")
    r = R(8)
    for cx, cy in ((330, 540), (880, 520)):
        for _ in range(90):
            b += circ(cx + r.gauss(0, 55), cy + r.gauss(0, 32), r.uniform(8, 16), r.choice(["#4e6a3a", "#3f5a34", "#a888c0", "#c4a8d8"]))
    b += "".join(circ(r.uniform(1100, 1560), r.uniform(720, 880), 7, "#c4432e") + ell(r.uniform(1100, 1560), r.uniform(720, 880), 18, 10, "#3f6a34") for _ in range(30))
    b += tufts(3, 620, 890, 90, "#8aaa54")
    b += path("M668 632 L700 632 L716 800 L900 800 L900 830 L690 830 Z", "#8a5a34") + rect(716, 826, 16, 46, "#6a4226") + rect(872, 826, 16, 46, "#6a4226")
    b += woman(760, 868, 1.4, 1, "#f2efe6", DARK, "long", sit=True, arm=[(20, 62), (58, 92)]) + path("M756 722 C820 700 900 716 930 860 L770 866 Z", "#8aa0c0") + rect(870, 728, 70, 14, "#8a5a34", 6)
    b += circ(850, 724, 10, "#c4432e") + circ(866, 718, 9, "#f0d060")
    return b

S = 3000

def cover(lang):
    k = S / 1600
    s = vgrad(0, 0, 1600, 1600, "#10142a", "#26304e", "#8a5a5a", "#d89a60", "#4a3440")
    s += glow(800, 1060, 620, "#ffd090", .55)
    r = R(21)
    for x, w, h in ((0, 190, 520), (180, 150, 420), (320, 170, 330), (1100, 170, 340), (1260, 150, 450), (1400, 200, 540)):
        s += rect(x, 1240 - h, w, h, r.choice(["#2a2230", "#322736", "#241e2c"])) + rect(x - 6, 1240 - h, w + 12, 16, "#18131f")
        s += "".join(rect(x + 26 + i * 48, 1280 - h + j * 74, 24, 42, "#f6c060" if r.random() < .14 else "#16121e") for i in range(int((w - 30) // 48)) for j in range(int((h - 90) // 74)))
    s += rect(560, 1110, 480, 130, "#3a2c3a") + rect(770, 990, 60, 130, "#3a2c3a") + path("M756 1000 C756 940 800 915 800 915 C800 915 844 940 844 1000 Z", "#2e2430") + rect(796, 880, 8, 40, "#2e2430")
    s += path("M560 1230 L1040 1230 L1500 1600 L100 1600 Z", "#3e333c") + path("M0 1230 L560 1230 L100 1600 L0 1600 Z", "#1e1a24") + path("M1600 1230 L1040 1230 L1500 1600 L1600 1600 Z", "#1e1a24")
    s += "".join(line(800 + (x - 800) * .32, 1232, x, 1600, "#221c26", 4) for x in range(140, 1500, 150)) + path("M770 1470 L520 1600 L720 1600 L820 1480 Z", "#000", None, 0, op(".3"))
    s += man(770, 1475, 1.35, 1, "#17131a", "#121016", "#cfc9bc", "long", ("#bdb6a8", 44), None, tall=1.14, wide=.82, tilt=14, arm=[(24, 62), (56, 108)])
    s += ell(778, 992, 48, 10, "#0e0b10") + path("M752 992 C752 954 806 952 804 992 Z", "#151118") + line(846, 1218, 884, 1478, "#0e0b10", 9) + dog(645, 1478, 1.2, "#6a5a50", 1)
    for x in (260, 1340):
        s += rect(x - 6, 1060, 12, 380, "#100d14") + path(f"M{x-28} 1020 L{x+28} 1020 L{x+16} 1066 L{x-16} 1066 Z", "#100d14") + rect(x - 15, 1026, 30, 32, "#ffd880") + glow(x, 1042, 160, "#ffd880", .65)
    b = g(s, 0, 0, k)
    i = artlib._id()
    b += f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a14" stop-opacity=".85"/><stop offset=".7" stop-color="#0a0a14" stop-opacity=".4"/><stop offset="1" stop-color="#0a0a14" stop-opacity="0"/></linearGradient></defs><rect width="{S}" height="1550" fill="url(#{i})"/>'
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Униженные", 330), ("и оскорблённые", 270)], "РОМАН · 1861"
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("Humiliated", 370), ("and Insulted", 320)], "A NOVEL · 1861"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="300" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 660
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 30
    txt += f'<rect x="1270" y="{y - 180}" width="460" height="6" fill="{GOLD}"/><text x="1500" y="{y - 60}" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

PICS = {"1_old_man": old_man_and_dog, "2_natasha_window": natasha_window, "3_courtyard": courtyard, "4_locket": locket, "5_garden": garden}
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, fn in PICS.items():
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(svg(fn()))
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
