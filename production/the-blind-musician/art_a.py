"""Pictures for chapters I-IV. Every function returns the body of a 1600x900 picture."""
from kit import *


# ================================ chapter I
def birth():
    b = room("#2c2440", "#241a22") + window(1160, 90, 260, 340, "#101a3a", curtain="#5a3a52") + moon(1330, 170, 24) + stars(1, 12, 300, 0 + 1)
    b += candle(300, 560, 100, 420) + table(200, 420, 560) + bed(560, 700, 640, "#7a3a4a")
    b += head_on_pillow(660, 566) + woman(1330, 850, 2.1, dress="#5a4a40", hair=GREY, scarf="#d8d0c0", apron="#f4f2ec", arms="hold") + baby(1290, 600, 1.5)
    return b


def head_on_pillow(x, y, hair=HAIR_A, eyes="closed"):
    e = path("M-14 0 q6 5 12 0 M6 0 q6 5 12 0", stroke=INK, sw=2.5) if eyes == "closed" else circ(-8, 0, 3.5, INK) + circ(12, 0, 3.5, INK)
    return f'<g transform="translate({x} {y}) scale(1.4)">' + ell(-12, 4, 44, 30, hair) + circ(2, 2, 24, SKIN) + path("M-24 0 Q-20 -30 8 -22 Q-8 -14 -18 8 Z", hair) + e + "</g>"


def cradle():
    b = room("#b89a86", "#6a4a36") + window(980, 90, 420, 470, "#bfe4f6", curtain="#efe6d2")
    b += beech(1090, 560, 330, "#4a7a42") + beech(1330, 560, 260, "#5a8a4a") + window_bars(980, 90, 420, 470)
    b += "".join(path(f"M1010 150 L{x} 900 L{x+120} 900 Z", "#fff1c4", o=.18) for x in (420, 600))
    b += path("M520 620 Q700 800 880 620 L900 600 L500 600 Z", WOOD) + path("M500 760 Q700 860 900 760", stroke=DWOOD, sw=18) + ell(700, 606, 190, 26, WHITE)
    b += baby(610, 590, 1.5, "open") + anna(370, 860, 2.4, arms="reach")
    return b


def window_bars(x, y, w, h):
    return rect(x, y, w, h, "none", extra=f'stroke="{DWOOD}" stroke-width="14"') + line(x + w / 2, y, x + w / 2, y + h, DWOOD, 10) + line(x, y + h * .42, x + w, y + h * .42, DWOOD, 10)


def doctor():
    b = room("#332a40", "#2a1e24") + window(100, 90, 220, 300, "#24305a")
    b += anna(560, 860, 2.4, arms="hold") + sitter(800, 860, 2.2, top="#4a3a66", low="#4a2e56", hair=HAIR_A, style="bun", skirt=True, arms="forward")
    b += baby(900, 560, 1.8, "open") + candle(1010, 560, 80, 380) + man(1160, 880, 2.6, coat="#1e1e28", hair=GREY, mous=GREY, arms="face", flip=True)
    b += circ(1085, 505, 20, "#c9d4e0") + rect(1078, 520, 14, 70, "#8a8f9a")
    return b


def contracts():
    r = R(31)
    b = sky("#8ab4d8", "#e8d8b8") + church(260, 520, 1.1) + thatch_house(1380, 520, 1.1)
    for x, c, d in ((120, "#c4503a", "#f4f0e8"), (520, "#3a6a8a", "#f4d27a"), (940, "#6a8a3a", "#f4f0e8"), (1300, "#a85a8a", "#f4d27a")):
        b += rect(x, 480, 240, 130, "#8a6038") + path(f"M{x-20} 480 L{x+260} 480 L{x+230} 400 L{x+10} 400 Z", c) + "".join(path(f"M{x+10+k*44} 400 L{x-20+k*56} 480 L{x+8+k*56} 480 L{x+32+k*44} 400 Z", d) for k in range(0, 5, 2))
    b += rect(0, 610, 1600, 290, "#b89a72")
    for i, x in enumerate(range(80, 1600, 150)):
        if 620 < x < 1000:
            continue
        b += (man(x, 780 + (i % 3) * 34, 1.5, coat=r.choice(("#3a4a5a", "#6a4a3a", "#4a5a3a")), cap=r.choice(("flat", "lamb", None)), mous=BROWN) if i % 3 else woman(x, 790, 1.5, dress=r.choice(("#8a3a4a", "#3a5a7a")), scarf=r.choice(("#e8d070", "#d86a4a"))))
    b += man(800, 880, 2.5, coat="#7a1e2a", hair=HAIR_P, mous=HAIR_P, arms="out")
    return b


def battle():
    r = R(32)
    b = sky("#5a5068", "#e0a070") + hills(560, "#6a7a5a", 60, 3) + hills(700, "#56603e", 40, 5)
    for x, y, s in ((200, 380, 120), (480, 330, 90), (1250, 360, 130), (1450, 420, 90), (880, 300, 70)):
        b += "".join(circ(x + r.randint(-90, 90), y + r.randint(-40, 40), r.randint(s // 2, s), "#d8d0cc", .5) for _ in range(6))
    for x in (160, 300, 440):
        b += man(x, 720, 1.4, coat="#b0302a", cap="flat", arms="forward", extra=line(30, -140, 100, -190, INK, 7))
    for x, y in ((1180, 640), (1400, 690)):
        b += horse(x, y, 1.4, "#3a3438", flip=True) + man(x + 6, y - 90, 1.0, coat="#e8e4d8", cap="flat", arms="up", extra=line(52, -190, 100, -290, "#dfe6f0", 7))
    b += f'<g transform="translate(860 790) rotate(28)">' + horse(0, 0, 2.0, "#7a5236") + "</g>"
    b += f'<g transform="translate(560 830) rotate(-62)">' + man(0, 0, 1.9, coat="#b0302a", hair=BROWN, mous=BROWN, arms="out") + "</g>"
    return b


def library():
    b = room("#4a3a34", "#3a281e") + bookcase(60, 130, 360, 560, 5) + bookcase(1180, 130, 360, 560, 9) + window(640, 110, 300, 360, "#9ac0d8", curtain="#6a3a32")
    b += table(900, 1240, 640) + books(940, 640, 5, 3) + books(1100, 640, 3, 7)
    b += rect(520, 640, 300, 40, "#6a2e2a", rx=18) + rect(500, 520, 60, 360, "#6a2e2a", rx=24) + maxim(640, 870, 2.7, sit=True)
    b += "".join(smoke(x, y, s, .3) for x, y, s in ((820, 380, 1.4), (900, 300, 1.0), (760, 240, .8)))
    return b


def needlework():
    b = room("#a8867a", "#6a4a36") + window(120, 90, 340, 420, "#cfe8f4", curtain="#efe6d2") + beech(290, 480, 240, "#5a8a4a") + window_bars(120, 90, 340, 420)
    b += rect(930, 140, 220, 170, "#b08a48") + rect(944, 154, 192, 142, "#5a7a5a") + table(560, 900, 650, cloth="#d8ceb4")
    b += anna(470, 870, 2.6, sit=True, arms="forward") + ell(640, 590, 84, 84, "#f4f0e8") + circ(640, 590, 84, "none") + f'<circle cx="640" cy="590" r="88" fill="none" stroke="{WOOD}" stroke-width="10"/>' + flowers(2, 590, 640, 6, x0=590, x1=690)
    b += maxim(1180, 880, 2.6, flip=True, sit=True)
    return b


def fingers_face():
    b = sky("#e8b878", "#8a5a58") + glow(800, 330, 700, .5)
    b += face(1010, 420, 1.9, HAIR_A, "closed", "bun", "#5a3a66", SKIN, mouth="smile", turn=-6)
    b += face(520, 560, 1.45, HAIR_P, "blind", "short", "#f4f2ec", mouth="calm", turn=8)
    b += hand(780, 560, .85, 62, cuff="#f4f2ec")
    return b


def wall_fly():
    b = rect(0, 0, 1600, 900, "#c9b48a") + "".join(path(f"M{x} {y} q18 -26 36 0 q-18 26 -36 0 Z", "#a8925e") for x in range(20, 1600, 130) for y in range(60, 640, 120))
    b += rect(0, 700, 1600, 200, "#6a4a36") + rect(1180, 60, 220, 480, DWOOD, rx=20) + circ(1290, 180, 90, PAPER) + line(1290, 180, 1290, 120, INK, 8) + line(1290, 180, 1336, 200, INK, 8)
    b += line(1290, 290, 1250, 470, "#b08a48", 6) + circ(1250, 480, 30, "#d8b058")
    b += ell(800, 330, 12, 8, INK) + ell(786, 318, 16, 7, "#dfe8f0", .8, -35) + ell(814, 318, 16, 7, "#dfe8f0", .8, 35) + path("M820 332 q60 30 40 80 q-20 40 50 60", stroke=INK, sw=3, o=.4)
    b += rings(800, 330, 3, 46, "#7a5a30", .8) + boy(520, 880, 2.7, arms="reach")
    return b


def spring_window():
    b = room("#9a7a72", "#6a4a36") + rect(560, 40, 780, 620, "#d4ecfa") + sun(1180, 160, 70) + beech(1180, 660, 420, "#d4ecfa", "#5a4a40")
    for k in range(9):
        x = 640 + k * 80
        b += path(f"M{x} 60 l16 {60+(k*37)%70} l16 {-(60+(k*37)%70)} Z", "#eaf6ff") + circ(x + 16, 190 + (k * 53) % 150, 6, "#8ac4e8")
    b += path("M560 660 q200 -90 380 -20 q200 -80 400 -10 L1340 660 Z", WHITE) + line(1180, 420, 1060, 300, "#5a4a40", 12) + line(1190, 360, 1270, 260, "#5a4a40", 10)
    b += window_bars(560, 40, 780, 620) + path("M580 60 L200 900 L620 900 Z", PALE, o=.22)
    b += anna(380, 880, 2.6, arms="reach") + boy(560, 880, 1.9, arms="face")
    return b


def hillock_climb():
    b = sky("#8ac4ee", "#e4f2e8") + sun(260, 150) + water(520, "#5a8ab0", seed=7) + hills(520, "#7a9a6a", 20, 2, 560)
    b += path("M0 900 L0 760 Q500 700 900 500 Q1180 420 1600 520 L1600 900 Z", "#7aa648") + grass(7, 660, 890, 170, "#92bc54") + flowers(8, 740, 880, 40)
    b += birch(1420, 600, 360) + anna(720, 760, 1.9, arms="reach") + boy(880, 710, 1.35, arms="out") + maxim(430, 850, 2.0)
    return b


def flood_panorama():
    r = R(12)
    b = sky("#6ab0ea", "#e8f4f0")
    for x, y in ((240, 130), (760, 90), (1260, 170)):
        b += "".join(ell(x + r.randint(-90, 90), y + r.randint(-20, 20), 90, 40, WHITE, .95) for _ in range(5))
    b += hills(420, "#5a7aa0", 30, 4, 470) + rect(0, 440, 1600, 120, "#3e3228") + "".join(path(f"M{x} 560 Q{x+60} 480 {x+160} 440", stroke="#5a4a38", sw=5) for x in range(0, 1600, 70))
    b += water(520, "#6a9ec4", seed=9) + "".join(ell(x, y, 80, 20, WHITE, .7) for x, y in ((300, 580), (900, 560), (1300, 600)))
    for x, y in ((220, 640), (620, 690), (1100, 630), (1400, 700)):
        b += path(f"M{x} {y} l70 -16 l60 18 l-40 22 l-80 -4 Z", "#eef8fc")
    b += thatch_house(1240, 455, .45) + thatch_house(1380, 465, .4) + thatch_house(180, 450, .4) + church(1470, 450, .5)
    b += path("M0 900 L0 780 Q300 700 640 740 Q900 780 1000 900 Z", "#6f9a42") + grass(13, 760, 890, 60) + anna(180, 850, 1.7) + boy(330, 840, 1.3) + maxim(500, 880, 1.7)
    return b


def faint():
    b = sky("#8ac4ee", "#f4f0d8") + sun(800, 170, 110) + rings(800, 170, 6, 120, "#fff6c8", .9) + hills(560, "#6a92aa", 30, 6) + hills(640, "#7aa648", 40, 7)
    b += grass(14, 660, 890, 200, "#92bc54") + flowers(15, 700, 880, 60)
    b += f'<g transform="translate(560 790) rotate(84)">' + boy(0, 0, 2.2, eyes="closed", arms="out") + "</g>"
    b += anna(1040, 850, 2.4, arms="reach", flip=True) + maxim(1360, 870, 2.2, flip=True) + birch(120, 660, 420)
    return b


def books_lamp():
    b = room("#241e30", "#1c1418") + bookcase(80, 60, 300, 520, 14) + window(1240, 80, 220, 300, "#0e1634") + stars(5, 8, 200)
    b += table(380, 1280, 660) + lamp(660, 660, "#3f7a52", 520) + books(940, 660, 7, 4) + books(1120, 660, 4, 6) + books(420, 660, 3, 11)
    b += path("M700 662 L820 626 L940 662 L820 650 Z", WHITE)
    b += maxim(780, 900, 2.7, sit=True)
    return b


def stork_porch():
    b = sky("#7ab8ee", "#f6ecc8") + sun(200, 130) + manor(1220, 640, .85) + rect(0, 640, 1600, 260, "#7a9a48") + grass(16, 680, 890, 110, "#92b054")
    b += rect(330, 200, 24, 480, DWOOD) + f'<ellipse cx="342" cy="200" rx="110" ry="22" fill="none" stroke="{DWOOD}" stroke-width="14"/>' + ell(342, 192, 100, 20, "#8a6a40") + stork(342, 190, 1.3) + rings(342, 80, 3, 60, "#fff", .8)
    b += anna(760, 850, 2.2, arms="reach", flip=True) + boy(600, 855, 1.7, arms="out") + maxim(980, 880, 2.2, flip=True)
    return b


# ================================ chapter II
def crag():
    b = sky("#8ab8e0", "#f0e8d0") + hills(520, "#6a8a9a", 40, 8) + water(640, "#4a7a9a", seed=11) + hills(630, "#7a9a5a", 10, 9, 660)
    b += path("M0 900 L0 380 L560 360 L700 420 L660 520 L760 640 L720 900 Z", "#8a7a68") + path("M0 380 L560 360 L700 420 L0 460 Z", "#6f9a42") + line(660, 520, 560, 700, "#6a5a4a", 8) + line(500, 460, 440, 640, "#6a5a4a", 8)
    b += "".join(circ(x, y, rr, "#9a8a76") for x, y, rr in ((730, 480, 14), (770, 560, 10), (800, 650, 12), (790, 740, 8))) + rings(830, 800, 3, 40, "#fff", .9)
    b += anna(330, 420, 1.7, arms="reach") + boy(480, 412, 1.2, arms="left") + pine(80, 420, 300) + pine(180, 400, 220)
    return b


def yard_stick():
    b = sky("#a8cce8", "#f0e4c8") + manor(420, 620, .9) + stable(1320, 640, 1.0, False) + rect(0, 620, 1600, 280, "#c2a874") + grass(18, 650, 890, 50, "#9a9a54")
    b += "".join(rect(x, 560, 14, 90, DWOOD) for x in range(860, 1080, 40)) + rect(850, 580, 240, 10, DWOOD) + birch(1050, 640, 400)
    b += boy(780, 860, 2.5, arms="forward") + line(920, 590, 1040, 868, DWOOD, 11) + rings(1042, 868, 4, 45, "#7a5a30", .9)
    return b


def night_window():
    b = room("#232a4a", "#1c1a2a") + rect(520, 40, 900, 620, "#1a2656") + stars(19, 60, 400, 1400) + moon(1220, 160, 56)
    b += stable(760, 640, .8) + thatch_house(1160, 640, .8) + beech(1360, 660, 420, "#10242a", "#10242a") + rect(520, 620, 900, 40, "#14242a")
    b += window_bars(520, 40, 900, 620) + notes(20, 700, 260, 400, 200, 7) + bed(80, 760, 520, "#3a4a7a")
    b += head_on_pillow(190, 628, HAIR_P, "open")
    return b


def garden_pipe():
    b = sky("#0e1636", "#2a3a5a") + stars(21, 90, 420) + moon(1340, 150) + stable(1180, 700, 1.2)
    b += beech(120, 780, 640, "#132a2c", "#1c2224") + beech(420, 760, 460, "#173032", "#1c2224") + rect(0, 700, 1600, 200, "#14262a") + grass(22, 720, 890, 90, "#24403a")
    b += notes(23, 720, 300, 420, 300, 12) + anna(520, 860, 2.4, arms="face", shawl="#c9c0b0")
    return b


def tavern():
    b = room("#6a3a2e", "#4a2e22") + "".join(rect(0, y, 1600, 10, DWOOD, .7) for y in (60, 130)) + window(100, 200, 200, 240, "#1a2450")
    b += candle(480, 330, 70, 300) + candle(1130, 330, 70, 300) + rect(430, 330, 100, 14, DWOOD) + rect(1080, 330, 100, 14, DWOOD)
    b += iokhim(660, 860, 2.5, arms="face") + f'<g transform="translate(700 510) rotate(18)">' + ell(0, 0, 80, 40, "#9a4a22") + rect(50, -9, 120, 18, DWOOD) + line(-70, 0, 170, 0, PAPER, 2) + "</g>" + line(600, 430, 830, 560, "#e8dcc0", 7)
    b += man(1330, 860, 2.3, coat="#26222c", hair=GREY, beard=GREY, cap="flat", arms="forward") + ell(1440, 640, 90, 150, "#7a3a1e") + rect(1430, 280, 20, 220, DWOOD) + line(1440, 290, 1440, 740, PAPER, 3)
    for x, f in ((190, False), (990, True)):
        b += man(x, 850, 1.8, coat="#e8e0cc", legs="#7a2a2a", cap="lamb", mous=BROWN, arms="up", flip=f) + woman(x + 150, 855, 1.7, dress="#2e5a4a", apron="#b03a32", scarf="#e8b840", arms="out")
    return b + notes(25, 300, 80, 1000, 200, 12)


def willow_pipe():
    b = sky("#a8d4f0", "#e8f0d0") + hills(430, "#7a9a7a", 40, 10) + water(560, "#3e6a68", "#a8d0c0", 26)
    b += "".join(ell(x, y, 52, 17, "#4a8a4a") + (circ(x + 10, y - 10, 16, WHITE) + circ(x + 10, y - 10, 6, GOLD) if i % 2 == 0 else "") for i, (x, y) in enumerate(((140, 660), (330, 760), (520, 640), (260, 850), (640, 800), (80, 800))))
    b += willow(330, 600, 620) + path("M760 900 Q820 640 1100 640 L1600 620 L1600 900 Z", "#6a8a3c") + grass(27, 660, 890, 60)
    b += iokhim(1110, 840, 2.5, sit=True, arms="hold", flip=True, seat="rock") + pipe_flute(1070, 590, 1.3, -20) + line(1000, 560, 940, 520, "#c8d0da", 10)
    return b


def stable_moon():
    b = rect(0, 0, 1600, 900, "#1e1620") + "".join(rect(x, 0, 6, 900, "#000", .35) for x in range(60, 1600, 110)) + rect(0, 700, 1600, 200, "#2e2018")
    b += rect(90, 120, 360, 600, "#22325e") + stars(28, 20, 500, 440) + moon(300, 240, 40) + path("M90 120 L450 120 L1100 880 L430 880 Z", "#dfe8ff", o=.2)
    b += grass(29, 720, 890, 90, STRAW) + horse(1380, 720, 1.5, "#3a2a24", flip=True) + rect(1150, 560, 450, 22, DWOOD) + rect(820, 660, 420, 34, WOOD)
    b += iokhim(960, 866, 2.2, sit=True, arms="hold") + pipe_flute(1050, 640, 1.2, -12) + boy(560, 868, 2.0, arms="forward", shirt="#e8ecf8")
    return b


def boarding_piano():
    b = room("#8a9a98", "#5a4a40") + window(160, 100, 260, 360, "#d4e8f0") + rect(1280, 130, 200, 240, DWOOD) + rect(1296, 146, 168, 208, "#c9c0a8")
    b += piano(820, 760, 1.5) + girl_pupil(740, 880) + woman(1220, 880, 2.7, dress="#26262e", hair="#8a8a86", style="bun", arms="left")
    b += line(1040, 520, 940, 560, DWOOD, 8)
    return b


def girl_pupil(x, y):
    return sitter(x, y, 1.9, top="#4a5a4a", low="#3a4a3a", hair=HAIR_A, style="braid", skirt=True, arms="forward")


def piano_cart():
    b = sky("#a8cce8", "#f0e4c8") + manor(1180, 600, .85) + rect(0, 600, 1600, 300, "#c2a874")
    b += horse(220, 760, 1.5, "#6a4a36", flip=True) + ox_cart(620, 780, 1.8, DWOOD) + f'<g transform="rotate(-7 760 640)">' + piano(740, 660, .95, False) + "</g>"
    for x, f in ((470, False), (1010, True), (1130, True)):
        b += man(x, 850, 1.8, coat="#e8e0cc", legs="#4a4a3a", cap="straw" if x > 1100 else None, mous=BROWN, arms="forward", flip=f)
    return b + boy(1400, 870, 2.0)


def playing():
    b = room("#7a5a6a", "#4a3028") + window(80, 90, 280, 400, "#cfe4f0", curtain="#8a3a4a") + piano(620, 780, 1.35)
    b += anna(560, 880, 2.4, sit=True, arms="forward") + notes(40, 340, 60, 700, 240, 20)
    b += rect(980, 640, 440, 90, "#6a2e2a", rx=30) + rect(1390, 520, 70, 330, "#6a2e2a", rx=28) + maxim(1290, 880, 2.1, sit=True, flip=True) + boy(1080, 870, 1.8, sit=True, flip=True, arms="face")
    return b + iokhim(1540, 870, 2.0, cap=False, flip=True)


def window_evening():
    b = sky("#2a3a78", "#c8808a") + stars(41, 20, 200) + beech(1380, 800, 560, "#16283a", "#16283a") + stable(1060, 720, 1.0) + rect(0, 720, 1600, 180, "#1c2a34")
    b += rect(0, 0, 640, 900, "#3a2a40") + rect(150, 140, 360, 500, "#1a1226") + rect(130, 620, 400, 34, DWOOD) + anna(360, 780, 2.5, arms="lap", shawl="#d8ccb8")
    b += rect(0, 654, 640, 246, "#3a2a40") + rect(130, 620, 400, 34, DWOOD) + window_frame(150, 140, 360, 500) + notes(42, 700, 300, 460, 220, 10)
    return b


def window_frame(x, y, w, h):
    return rect(x, y, w, h, "none", extra=f'stroke="{DWOOD}" stroke-width="22"')


def carried():
    b = sky("#0e1636", "#2a3a5a") + stars(43, 80, 380) + moon(200, 140) + manor(1060, 700, 1.25, lit=(3, 4, 5)) + glow(1380, 560, 300, .5)
    b += rect(0, 700, 1600, 200, "#14262a") + beech(80, 800, 540, "#132a2c", "#1c2224") + flowers(44, 760, 890, 30, ("#c8d0e8", "#8a94c0"))
    b += iokhim(560, 860, 2.6, arms="hold") + boy(620, 640, 1.2, arms="out", shirt="#e8ecf8") + notes(45, 840, 240, 500, 220, 14)
    return b


def child_keys():
    b = room("#4a3a56", "#33221e") + window(90, 100, 240, 360, "#8aa8c8") + piano(800, 800, 1.7) + boy(700, 890, 2.1, arms="forward")
    b += rect(1280, 0, 320, 900, "#241a28") + rect(1280, 120, 220, 600, "#d8b070", .5) + anna(1390, 724, 2.2, arms="face")
    return b + rings(740, 520, 4, 90)


def stable_maxim():
    b = rect(0, 0, 1600, 900, "#4a3428") + "".join(rect(x, 0, 6, 900, "#000", .3) for x in range(40, 1600, 120)) + rect(0, 700, 1600, 200, "#3a281c") + grass(46, 710, 890, 110, STRAW)
    b += rect(1180, 140, 300, 560, "#d88a58") + horse(300, 700, 1.7, "#6a4630") + rect(60, 540, 480, 24, DWOOD) + rect(80, 540, 22, 240, DWOOD)
    b += iokhim(700, 870, 2.6, arms="hold", cap=False) + pipe_flute(712, 600, 1.5, -8) + maxim(1080, 880, 2.7, flip=True)
    return b


def song_hay():
    b = rect(0, 0, 1600, 900, "#2c2020") + "".join(rect(x, 0, 6, 900, "#000", .3) for x in range(40, 1600, 120)) + rect(0, 710, 1600, 190, "#32241a")
    b += lantern(840, 240) + path("M0 900 Q140 520 420 640 Q600 700 640 900 Z", STRAW) + grass(47, 700, 890, 120, "#d8bc6a")
    b += maxim(240, 800, 2.0, sit=True) + boy(470, 790, 1.7, sit=True, seat=None) + rect(900, 660, 580, 40, WOOD) + rect(930, 700, 24, 150, DWOOD) + rect(1430, 700, 24, 150, DWOOD)
    b += f'<g transform="translate(1440 640) rotate(-90)">' + iokhim(0, 0, 2.3, cap=False) + "</g>"
    return b + notes(48, 780, 300, 560, 200, 12)


def lantern(x, y):
    return line(x, 0, x, y - 50, INK, 5) + glow(x, y, 420, .55) + rect(x - 32, y - 40, 64, 84, GOLD, rx=10) + rect(x - 42, y - 54, 84, 16, INK) + rect(x - 40, y + 42, 80, 12, INK)


def cossacks():
    b = sky("#4a3a6a", "#f0a050", mid="#d8605a") + sun(1180, 340, 90, "#ffd890") + path("M0 520 Q300 300 700 360 Q950 400 1100 560 L1600 640 L1600 900 L0 900 Z", "#6a7a30")
    for x, y in ((220, 440), (380, 390), (540, 380), (690, 400)):
        b += man(x, y, .8, coat="#f4ecd8", cap="straw", arms="forward") + path(f"M{x+36} {y-90} q44 -6 40 34", stroke="#dfe6f0", sw=6)
    b += "".join(line(x, y, x + 6, y - 34, "#e8c060", 5) for x in range(120, 900, 22) for y in (460, 500))
    b += path("M0 640 Q500 600 900 690 T1600 660 L1600 900 L0 900 Z", "#2a2a3a")
    for i, x in enumerate((150, 430, 710, 990, 1270, 1500)):
        b += horse(x, 840, 1.2, "#171420") + man(x - 6, 736, .95, coat="#171420", legs="#171420", hair="#171420", cap="lamb", skin="#3a2a34", arms="forward", extra=line(34, -112, 60, -330, "#171420", 6) + path("M60 -330 l40 12 l-38 16 Z", "#a8302a"))
    return b


def khvedko():
    b = sky("#c8804a", "#5a3440") + glow(760, 300, 600, .5) + "".join(rect(x, 0, 7, 900, "#000", .18) for x in range(40, 1600, 130))
    b += face(1000, 400, 2.0, GREY, "closed", "short", "#6a4a3a", "#d0a482", mous=WHITE, mouth="calm") + "".join(path(f"M{x} {y} q12 30 0 38 q-12 -8 0 -38 Z", "#bfe4f6") for x, y in ((932, 470), (1088, 490)))
    b += face(450, 600, 1.35, HAIR_P, "blind", "short", "#f4f2ec", turn=10) + hand(740, 600, .8, 55, cuff="#f4f2ec")
    return b


# ================================ chapter III
def horse_ride():
    b = sky("#8ac4ee", "#f4ecd0") + sun(1400, 130) + manor(360, 560, .8) + rect(0, 560, 1600, 340, "#86a84a") + path("M0 720 Q800 640 1600 760 L1600 860 Q800 740 0 820 Z", "#c8ac78")
    b += horse(800, 800, 2.1, "#e8e4da", "#b8b0a0") + boy(786, 650, 1.4, sit=True, arms="forward") + iokhim(1130, 840, 2.1, flip=True, arms="forward") + line(1030, 600, 1060, 480, DWOOD, 5)
    return b + maxim(240, 850, 2.0) + birch(1480, 620, 400)


def steppe_pipe():
    b = sky("#8a7ac0", "#f8c878", mid="#e89a80") + sun(1250, 500, 80, "#ffd890") + hills(580, "#9a8a4a", 24, 11) + hills(700, "#7a7a34", 30, 12) + grass(49, 600, 890, 380, "#c8b45a")
    b += boy(650, 820, 2.5, arms="face") + pipe_flute(668, 462, 1.4, 14) + notes(50, 760, 200, 500, 240, 12)
    return b


def boys_garden():
    b = sky("#8ac4ee", "#e8f4e0") + beech(180, 640, 520, "#3a6a38") + beech(1450, 620, 500, "#4a7a40") + beech(760, 560, 340, "#5a8a4a") + rect(0, 600, 1600, 300, "#7aa646") + flowers(51, 700, 890, 50)
    for x, y, c, a in ((230, 780, "#e8e0cc", "up"), (480, 740, "#c8503a", "out"), (740, 800, "#e8d070", "reach"), (960, 720, "#5a7a9a", "up")):
        b += man(x, y, 1.5, coat=c, legs="#4a4a5a", hair=BROWN, arms=a)
    b += circ(610, 540, 34, "#c4432e") + boy(1260, 860, 2.4, arms="hold") + rings(1236, 436, 3, 40, "#fff", .9)
    return b


def yaskulsky_cottage():
    b = room("#e4dac2", "#8a6a46", dado=False) + window(680, 160, 260, 280, "#bfe0c8", curtain="#b84a3a") + icon(1330, 80, 130, 170) + icon(1190, 110, 90, 120)
    b += path("M1170 70 Q1300 20 1490 90", stroke="#4a8a4a", sw=10) + "".join(ell(1180 + k * 34, 62 + (k % 3) * 8, 13, 7, "#4a8a4a", 1, k * 20) for k in range(10))
    b += "".join(line(x, 0, x, 90, DWOOD, 3) + path(f"M{x-22} 90 L{x+22} 90 L{x+12} 190 L{x-12} 190 Z", c) for x, c in ((150, "#8a9a4a"), (250, "#a8a060"), (350, "#7a8a40"), (450, "#9a8a50")))
    b += table(560, 1060, 660, cloth=WHITE) + candle(810, 660, 100, 240)
    b += man(430, 880, 2.4, coat="#5a5a6a", hair=GREY, mous=GREY, arms="forward") + woman(1230, 880, 2.4, dress="#6a5a4a", hair=GREY, scarf="#d8d0c0", apron="#f4f2ec", flip=True)
    return b


def evelina_doll():
    b = sky("#8ac8ee", "#f8f0d0") + sun(1380, 140) + beech(160, 600, 440, "#4a7a40") + rect(0, 580, 1600, 320, "#86ac4e") + path("M600 900 Q760 660 840 580 L880 580 Q900 700 1100 900 Z", "#cfb47e") + flowers(52, 620, 890, 110)
    b += thatch_house(1300, 590, .7) + girl(800, 840, 2.7, arms="hold")
    b += f'<g transform="translate(742 546)">' + circ(0, 0, 26, "#f0cdb4") + path("M-24 26 L24 26 L38 120 L-38 120 Z", "#c4432e") + circ(-8, -2, 3, INK) + circ(8, -2, 3, INK) + path("M-26 -8 Q0 -40 26 -8", stroke="#8a5a30", sw=9) + "</g>"
    return b + flowers(53, 590, 610, 9, x0=830, x1=910)


def _hillock(sunx=300, suny=420, c1="#6a5aa0", c2="#f8b068"):
    b = sky(c1, c2, mid="#e8808a") + sun(sunx, suny, 84, "#ffd890") + hills(560, "#4a5a78", 22, 13) + water(610, "#7a7aa8", "#ffd8a0", 54, 700) + hills(690, "#5a6a40", 12, 14)
    b += path("M0 900 L0 800 Q500 740 800 580 Q1000 520 1220 640 Q1400 760 1600 780 L1600 900 Z", "#5f7a34") + grass(55, 760, 890, 120, "#8aa04a")
    return b


def girl_hillock():
    b = _hillock()
    b += f'<g transform="translate(900 566) rotate(10)">' + boy(0, 0, 1.7, sit=True, arms="face", seat="rock") + "</g>" + pipe_flute(1070, 590, 1.0, 22) + girl(380, 840, 2.0, arms="hold") + flowers(56, 690, 700, 8, x0=330, x1=420)
    return b + "".join(ell(x, y, 30, 16, "#2a2a3a") + ell(x + 28, y - 10, 12, 9, "#2a2a3a") for x, y in ((1300, 660), (1420, 650))) + notes(57, 960, 250, 300, 150, 6)


def touch_face():
    b = sky("#d86a50", "#6a3a5a") + glow(300, 300, 700, .6)
    b += face(500, 560, 1.4, HAIR_P, "blind", "short", "#f4f2ec", turn=8)
    b += face(1040, 480, 1.55, HAIR_E, "wide", "braid", "#5a84b4", SKIN, eyec="#2a5a9a", mouth="open")
    b += hand(800, 560, .8, 58, cuff="#f4f2ec")
    return b


def sunset_two():
    b = _hillock(800, 520, "#4a3a78", "#f89858")
    b += hills(560, "#34406a", 14, 15, 590) + boy(870, 590, 1.35, sit=True, seat="rock") + girl(730, 596, 1.35, sit=True, arms="reach", seat="rock")
    b += "".join(ell(x, y, 220, 14, "#e8dcf0", .28) for x, y in ((300, 640), (1300, 660), (700, 690)))
    return b


def iokhim_calls():
    b = sky("#1c2456", "#c87878") + stars(58, 30, 240) + hills(620, "#2a3450", 30, 16) + path("M0 900 L0 780 Q600 720 1100 420 Q1300 360 1600 470 L1600 900 Z", "#242c24")
    b += iokhim(1240, 424, 1.9, arms="up") + notes(59, 980, 120, 200, 160, 4)
    b += boy(430, 800, 1.7, flip=False) + girl(280, 812, 1.7, arms="reach") + "".join(ell(x, y, 260, 20, "#e8e4f8", .22) for x, y in ((500, 650), (1100, 700), (200, 720)))
    return b


def yard_handshake():
    b = sky("#a8d4f0", "#f8ecc8") + sun(180, 140) + manor(1090, 640, 1.05) + rect(0, 640, 1600, 260, "#c2a874") + grass(60, 660, 890, 60, "#9a9a54") + birch(110, 660, 460)
    b += girl(640, 860, 1.9, arms="reach") + maxim(900, 880, 2.4, flip=True) + anna(1230, 850, 1.9) + boy(1380, 855, 1.55)
    return b


def yaskulsky_speech():
    b = room("#9a8a76", "#5a4030") + window(1180, 100, 260, 340, "#cfe4f0", curtain="#7a3a32") + bookcase(80, 150, 240, 520, 21) + table(1000, 1500, 650)
    b += maxim(1150, 880, 2.4, sit=True, flip=True) + man(560, 880, 2.6, coat="#5a5a6a", hair=GREY, mous=GREY, arms="left")
    b += girl(780, 875, 1.7) + path("M628 530 Q690 560 765 600", stroke="#5a5a6a", sw=30)
    return b


def storm_cloud():
    r = R(61)
    b = sky("#2a2c44", "#a8a0a0", mid="#5a5870")
    b += "".join(ell(900 + r.randint(-520, 520), 200 + r.randint(-90, 90), r.randint(130, 240), r.randint(70, 120), r.choice(("#1c1e30", "#26283c", "#32344a"))) for _ in range(22))
    b += path("M1240 300 L1190 430 L1236 430 L1170 560", stroke="#fff6c8", sw=9) + hills(620, "#3a4a5a", 30, 17) + path("M0 900 L0 720 Q300 560 640 600 L760 700 L720 900 Z", "#4a5a34")
    b += boy(330, 650, 1.7, sit=True, seat="rock") + girl(520, 630, 1.9, arms="up") + pipe_flute(300, 700, 1.0, 12) + grass(62, 700, 890, 100, "#7a8a48")
    return b


# ================================ chapter IV
def swan_pond():
    b = sky("#bcd8e8", "#f4ecd8") + beech(1440, 560, 480, "#6a9a68") + willow(150, 560, 500) + water(520, "#8ab4c8", WHITE, 63) + swan(1000, 660, 1.5)
    b += ell(1000, 710, 130, 18, WHITE, .3) + path("M0 900 L0 720 Q400 660 760 760 L860 900 Z", "#7a9a4a") + flowers(64, 760, 890, 30, x1=700)
    return b + boy(330, 800, 1.9, sit=True, seat="rock") + girl(520, 815, 1.9, sit=True, flip=True, seat="rock")


def morning_dream():
    b = room("#d4b4a0", "#8a6a4a") + window(1050, 80, 340, 440, "#ffe8b0", curtain=WHITE) + sun(1220, 220, 60) + window_bars(1050, 80, 340, 440)
    b += bed(80, 740, 540, "#7a9ac0") + path("M1050 120 L520 900 L900 900 Z", PALE, o=.35)
    b += anna(980, 880, 2.6, flip=True, arms="reach") + boy(750, 880, 2.1, arms="up", shirt="#f8f6f0")
    return b


def stork_piano():
    b = room("#8a9aa8", "#5a4034") + window(110, 90, 280, 400, "#cfe8f4", curtain="#efe6d2") + piano(840, 740, 1.25)
    b += rect(520, 780, 160, 30, "#8a3a3a", rx=10) + boy(570, 866, 2.0, sit=True, arms="reach") + stork(760, 868, 1.7)
    b += anna(990, 880, 2.3, sit=True, arms="forward") + notes(65, 640, 120, 420, 200, 9)
    b += rect(1320, 90, 220, 610, "#2e2028") + maxim(1430, 790, 2.2, flip=True)
    return b


def closed_piano():
    b = room("#6a4a58", "#3a2820") + window(1160, 90, 300, 420, "#e8a870", curtain="#4a2838") + piano(480, 760, 1.35, False)
    b += anna(800, 880, 2.5, sit=True, arms="lap") + maxim(1180, 880, 2.6, sit=True, flip=True, pipe=False)
    return b


def bright_window():
    b = rect(0, 0, 1600, 900, "#15121e") + glow(800, 300, 760, .55, "#fff1c4") + rect(580, 40, 440, 640, "#fff6d8") + window_bars(580, 40, 440, 640)
    b += path("M580 680 L1020 680 L1300 900 L300 900 Z", "#fff1c4", o=.16) + boy(800, 880, 2.8, arms="hold", shirt="#c8bcb0")
    b += "".join(path(f"M{x} {y} q80 -60 150 0 q-50 90 -150 0 Z", "#0c0a14", o=.85) for x, y in ((60, 220), (260, 560), (1280, 180), (1360, 520), (140, 760)))
    return b


def kurgan():
    r = R(66)
    b = sky("#7a8294", "#d8d0c0") + "".join(ell(r.randint(0, 1600), r.randint(60, 260), r.randint(160, 300), r.randint(40, 80), "#aab0bc", .7) for _ in range(10))
    b += hills(640, "#8a8a5a", 20, 18) + path("M250 720 Q600 360 900 420 Q1150 480 1360 720 Z", "#6f7a3a") + hills(710, "#7a8040", 14, 19) + grass(67, 560, 890, 360, "#b8b064")
    b += boy(790, 520, 1.6, sit=True, arms="face", seat="rock") + pipe_flute(824, 345, 1.0, 12)
    b += "".join(path(f"M{r.randint(0,1400)} {r.randint(260,620)} q70 -24 150 0", stroke=WHITE, sw=4, o=.5) for _ in range(9))
    return b


def meteor():
    b = sky("#080c24", "#2a3460") + stars(68, 170, 520) + path("M260 60 L780 300", stroke="#fff6d8", sw=7, o=.9) + path("M520 180 L780 300", stroke="#fff6d8", sw=15) + circ(786, 304, 14, WHITE) + glow(786, 304, 130, .7, "#fff6d8")
    b += rect(980, 330, 620, 450, "#2a2430") + "".join(rect(x, 330, 26, 450, "#b8b0a0") for x in (1000, 1240, 1480)) + path("M960 340 L1620 340 L1620 260 L1040 260 Z", "#3a2a2e") + rect(1100, 440, 100, 180, GOLD, .9) + glow(1150, 540, 280, .5)
    b += rect(0, 780, 1600, 120, "#1c1c28") + rect(560, 760, 1040, 30, "#6a5a4a") + leaves(69, 18, ("#a8683a", "#8a5030"))
    b += boy(620, 860, 1.9, arms="up") + anna(770, 860, 2.0, arms="reach", flip=True) + girl(460, 862, 1.8) + maxim(1060, 862, 2.0, sit=True, flip=True) + man(1250, 860, 1.9, coat="#3a3a4a", hair=GREY, mous=GREY) + man(1400, 860, 1.9, coat="#4a3a30", hair=BROWN)
    return b


FILES_A = {f.__name__: f for f in (
    birth, cradle, doctor, contracts, battle, library, needlework, fingers_face, wall_fly, spring_window, hillock_climb, flood_panorama, faint, books_lamp, stork_porch,
    crag, yard_stick, night_window, garden_pipe, tavern, willow_pipe, stable_moon, boarding_piano, piano_cart, playing, window_evening, carried, child_keys, stable_maxim,
    song_hay, cossacks, khvedko,
    horse_ride, steppe_pipe, boys_garden, yaskulsky_cottage, evelina_doll, girl_hillock, touch_face, sunset_two, iokhim_calls, yard_handshake, yaskulsky_speech, storm_cloud,
    swan_pond, morning_dream, stork_piano, closed_piano, bright_window, kurgan, meteor)}
