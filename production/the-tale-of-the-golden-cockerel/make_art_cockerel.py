#!/usr/bin/env python3
"""Pictures and covers for the Golden Cockerel: a bright toy-like eastern-Russian city, round friendly people, a golden bird. The sad moments
of the tale are shown gently (horses grazing by two helmets, an empty carriage); nothing violent is drawn."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-tale-of-the-fisherman-and-the-fish"))
from kids_art import *

TSAR = "#c0392b"


def cockerel(x, y, s=1.0, flip=1, crow=False, glow=True):
    """The golden cockerel, facing right, feet at (x, y), about 220 tall."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    if glow: g += '<circle cx="0" cy="-110" r="150" fill="#fff0a0" opacity=".3"/>'
    for k, col in enumerate(("#e8a018", "#ffc831", "#ffb02a")):
        g += f'<path d="M-50 -90 Q{-170+k*16} {-230+k*40} {-130+k*8} {-60+k*18} Q{-110+k*10} {-130+k*30} -40 -60 Z" fill="{col}"/>'
    g += '<path d="M-20 -40 V0 M24 -40 V0 M-20 0 H-2 M24 0 H44" stroke="#d98a10" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g += '<ellipse cx="0" cy="-84" rx="76" ry="56" fill="#ffd34a"/><path d="M-44 -92 Q0 -40 44 -84 Q10 -112 -44 -92 Z" fill="#ffb82e"/>'
    g += '<path d="M20 -110 Q40 -180 62 -180 L78 -120 Q60 -90 40 -90 Z" fill="#ffd34a"/><circle cx="62" cy="-170" r="36" fill="#ffd34a"/>'
    g += '<path d="M36 -196 Q34 -232 56 -214 Q62 -244 76 -216 Q96 -232 92 -194 Z" fill="#e8443a"/><ellipse cx="82" cy="-136" rx="10" ry="18" fill="#e8443a"/>'
    g += f'<circle cx="72" cy="-176" r="8" fill="{INK}"/><circle cx="75" cy="-179" r="3" fill="#fff"/>'
    if crow:
        g += '<path d="M92 -178 L140 -194 L96 -162 Z M94 -160 L132 -146 L90 -150 Z" fill="#f08a18"/>'
    else:
        g += '<path d="M92 -176 L128 -162 L92 -150 Z" fill="#f08a18"/>'
    return g + '</g>'


def tower(x, y, w, h, wall="#fff0d8", dome="#4a8ac8"):
    g = f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="12" fill="{wall}"/>'
    g += f'<path d="M{x-w*.62} {y-h+8} Q{x-w*.7} {y-h-w*.7} {x} {y-h-w*1.0} Q{x+w*.7} {y-h-w*.7} {x+w*.62} {y-h+8} Z" fill="{dome}"/>'
    g += f'<path d="M{x} {y-h-w} V{y-h-w*1.3}" stroke="{GOLD}" stroke-width="8"/><rect x="{x-w*.16}" y="{y-h*.74}" width="{w*.32}" height="{h*.2}" rx="{w*.15}" fill="#8ac0e8"/>'
    return g


def city(y=760):
    b = tower(160, y, 110, 240, dome="#3a9a6a") + tower(330, y, 90, 190, "#ffe0c0", "#c0504a") + tower(1290, y, 100, 220, "#ffe0c0", "#8e5ac8") + tower(1460, y, 120, 280)
    b += f'<rect x="60" y="{y-110}" width="1480" height="130" fill="#f2c890"/>' + "".join(f'<rect x="{x}" y="{y-140}" width="50" height="36" rx="6" fill="#f2c890"/>' for x in range(66, 1530, 100))
    return b


def spire_tower(x, y, h=420, bird=True, crow=False, flip=1, s=1.0):
    g = tower(x, y, 150, h, "#fff4e0", "#c0504a") + f'<path d="M{x} {y-h-150} V{y-h-290}" stroke="#d9a020" stroke-width="14"/><circle cx="{x}" cy="{y-h-292}" r="12" fill="{GOLD}"/>'
    if bird: g += cockerel(x, y - h - 292, s, flip, crow)
    return g


def tsar(x, y, s=1.0, mood="smile", lh=(-70, -80), rh=(70, -80), flip=1, hold="", beard="#e8e8ee"):
    body = man(0, 0, 1.0, TSAR, "none", beard, mood, lh, rh, hold)
    body += crown(0, -222, 46, "crown")
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{body}</g>'


def sage(x, y, s=1.0, mood="smile", lh=(-70, -80), rh=(70, -80), flip=1, hold=""):
    robe = '<path d="M-60 -165 Q0 -188 60 -165 L84 -2 Q0 18 -84 -2 Z" fill="#4a4a9a"/><path d="M-84 -12 Q0 10 84 -12" stroke="#ffd36b" stroke-width="10" fill="none"/>'
    robe += "".join(f'<path d="M{a} {b-9} L{a+3} {b-3} L{a+9} {b} L{a+3} {b+3} L{a} {b+9} L{a-3} {b+3} L{a-9} {b} L{a-3} {b-3} Z" fill="#ffe9a0"/>' for a, b in ((-40, -100), (36, -60), (-20, -36), (30, -128)))
    head = f'<rect x="-11" y="-190" width="22" height="30" fill="{SKIN}"/><circle cx="0" cy="-226" r="46" fill="{SKIN}"/>'
    head += '<path d="M-46 -226 Q-52 -150 -20 -130 Q0 -110 20 -130 Q52 -150 46 -226 Q30 -192 0 -192 Q-30 -192 -46 -226 Z" fill="#f4f4f8"/>'
    head += face(0, -222, 46, mood)
    head += '<path d="M-48 -250 Q-40 -380 6 -386 Q44 -376 48 -250 Z" fill="#fff"/><rect x="-56" y="-262" width="112" height="22" rx="11" fill="#e8e8f0"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="6" rx="86" ry="12" fill="#000" opacity=".1"/>{robe}{hands(lh, rh, "#4a4a9a", 24)}{hold}{head}</g>'


def queen(x, y, s=1.0, mood="smile", lh=(-60, -80), rh=(60, -80), glow=True):
    g = f'<circle cx="{x}" cy="{y-170*s}" r="{220*s}" fill="#ffe0a8" opacity=".4"/>' if glow else ""
    return g + lady(x, y, s, robe="#e8508a", trim=GOLD, hair="#2a1a2a", hat="crown", mood=mood, lh=lh, rh=rh)


def captain(x, y, s=1.0, coat="#4a7ab8", mood="smile", beard="#7a4a2a", lh=(-70, -70), rh=(70, -70), flip=1):
    return man(x, y, s, coat, "hood", beard, mood, lh, rh, hatcol="#9ab0c8", flip=flip)


def tent(x, y, s=1.0):
    g = '<path d="M-260 0 Q-200 -150 0 -330 Q200 -150 260 0 Z" fill="#e8508a"/>'
    g += '<path d="M-150 0 Q-110 -150 0 -330 Q-50 -140 -50 0 Z M150 0 Q110 -150 0 -330 Q50 -140 50 0 Z" fill="#ffd36b"/>'
    g += '<path d="M-56 0 Q-50 -130 0 -170 Q50 -130 56 0 Z" fill="#8a2a60"/><path d="M0 -330 V-390" stroke="#d9a020" stroke-width="10"/><path d="M0 -390 L70 -370 L0 -348 Z" fill="#4a8ac8"/>'
    return at(x, y, s, g)


def mountains(sky="#b0a8e0"):
    b = ""
    for x, h, c in ((150, 460, "#9a90c8"), (520, 380, "#aea4d4"), (1100, 500, "#9a90c8"), (1480, 400, "#aea4d4")):
        b += f'<path d="M{x-420} 700 Q{x-60} {700-h-40} {x} {700-h} Q{x+60} {700-h-40} {x+420} 700 Z" fill="{c}"/><path d="M{x-90} {700-h+92} Q{x} {700-h-20} {x+90} {700-h+92} Q{x+40} {700-h+70} {x} {700-h+100} Q{x-40} {700-h+70} {x-90} {700-h+92} Z" fill="#fff"/>'
    return b


def day(): return cloud(300, 130, .8) + cloud(1180, 100, .6)


def kingdom(body, c1="#bfe3ff", c2="#fff3dc"):
    return svg(body, c1, c2)


def throne_room():
    b = f'<rect width="1600" height="900" fill="#ffe2bc"/><rect y="700" width="1600" height="200" fill="#b8605a"/>'
    return b + "".join(f'<path d="M{x} 700 V260 Q{x+130} 90 {x+260} 260 V700" fill="#fff2da" stroke="#e0b050" stroke-width="16"/>' for x in (90, 1250))


def throne(x, y):
    return f'<rect x="{x-170}" y="{y-540}" width="340" height="500" rx="150" fill="#d9a020"/><rect x="{x-142}" y="{y-512}" width="284" height="470" rx="124" fill="#7a3a8a"/><rect x="{x-200}" y="{y-90}" width="400" height="90" rx="20" fill="#c89030"/>'


@art("1_dadon", "Old Tsar Dadon sits on his golden throne, yawning and wishing for a quiet life", [[0.5, 0.5], [0.5, 0.35], [0.14, 0.45]], "flicker")
def a1():
    return svg(throne_room() + throne(800, 760) + tsar(800, 800, 1.5, "open", lh=(-110, -90), rh=(40, -190)))


@art("1b_trouble", "The Tsar's captains point different ways: little boats and banners are coming from every side", [[0.5, 0.65], [0.14, 0.45], [0.86, 0.65]])
def a1b():
    flag = lambda x, y, c: f'<path d="M{x} {y} V{y-90}" stroke="#8a5a30" stroke-width="8"/><path d="M{x} {y-90} L{x+60} {y-72} L{x} {y-52} Z" fill="{c}"/>'
    b = day() + mountains() + meadow(660)
    b += "".join(flag(x, y, c) for x, y, c in ((80, 560, "#8e5ac8"), (160, 590, "#e08a2a"), (240, 570, "#3a9a6a"), (330, 600, "#8e5ac8")))
    b += '<path d="M1180 690 q60 -30 120 0 t120 0 t200 0 V900 H1180 Z" fill="#4aa8e0"/>'
    for x in (1270, 1450):
        b += f'<path d="M{x-80} 720 H{x+80} L{x+50} 760 H{x-50} Z" fill="#a86a3a"/><path d="M{x} 720 V600 L{x+70} 690 Z" fill="#fff" stroke="#8a5a30" stroke-width="6"/>'
    b += captain(560, 840, 1.1, "#4a7ab8", "open", lh=(-170, -190)) + captain(1010, 840, 1.1, "#3a9a6a", "open", rh=(170, -160), beard="#c8a060")
    return kingdom(b + tsar(790, 870, 1.2, "sulk", lh=(-40, -230), rh=(40, -230)))


@art("2_astrologer", "The wise stargazer in his tall white hat draws a golden cockerel out of his sack to show the Tsar", [[0.62, 0.45], [0.3, 0.55], [0.5, 0.75]], "flicker")
def a2():
    b = throne_room() + tsar(480, 850, 1.45, "open", lh=(-90, -150), rh=(90, -150))
    b += sage(1100, 850, 1.45, "smile", lh=(-140, -150), rh=(60, -60))
    b += '<path d="M1200 860 Q1170 720 1250 700 Q1330 720 1310 860 Z" fill="#c8a060"/><path d="M1220 716 H1290" stroke="#8a6a3a" stroke-width="12"/>'
    return svg(b + cockerel(880, 640, 1.25, -1) + sparkles(R(2), 12, 720, 1040, 340, 660, "#fff6b0"))


@art("3_spire", "The golden cockerel sits quietly on a tall spire above the peaceful city", [[0.5, 0.22], [0.25, 0.7], [0.75, 0.7]])
def a3():
    b = day() + sun_face(1380, 150, 70) + city(780) + spire_tower(800, 780, 220, True, False, 1, .9) + meadow(780)
    return kingdom(b + lady(450, 860, .8, robe="#3a8ac0", hat="kokoshnik") + man(1150, 860, .8, "#e08a2a", "cap", "#7a4a2a"))


@art("3b_crow", "At sunrise the golden cockerel crows from the spire, while the Tsar lies comfortably on his side", [[0.34, 0.25], [0.72, 0.75], [0.3, 0.55]])
def a3b():
    b = sun_face(1260, 190, 90) + city(760) + spire_tower(520, 760, 200, True, True, 1, 1.0) + meadow(770)
    b += '<rect x="880" y="720" width="620" height="110" rx="40" fill="#8a4ab0"/><rect x="900" y="690" width="170" height="70" rx="34" fill="#fff4e0"/><rect x="880" y="820" width="30" height="60" fill="#a8683a"/><rect x="1470" y="820" width="30" height="60" fill="#a8683a"/>'
    b += '<circle cx="990" cy="690" r="52" fill="#ffdcbd"/><path d="M950 700 Q946 780 1010 776 Q1070 770 1036 702 Q1010 730 990 726 Q968 726 950 700 Z" fill="#e8e8ee"/>' + crown(990, 692, 52) + face(990, 694, 52, "sleep")
    b += '<path d="M1030 740 Q1200 660 1480 730 L1480 790 L1030 790 Z" fill="#c0392b"/>'
    b += "".join(f'<path d="M{x} {y} q30 -10 40 -40" stroke="#e8a018" stroke-width="10" fill="none" stroke-linecap="round"/>' for x, y in ((690, 170), (720, 230), (660, 110)))
    return kingdom(b, "#ffc8a8", "#fff0c8")


def night_room():
    return room("#8a8ac0", "#7a5a6a") + window(1100, 120, 340, 380, "#2c3a78") + moon_face(1230, 250, 50)


@art("4_wake", "By night the captain wakes the sleepy Tsar in his bed: the cockerel is crowing", [[0.34, 0.65], [0.62, 0.55], [0.8, 0.3]], "flicker")
def a4():
    b = night_room() + '<rect x="180" y="470" width="60" height="330" rx="26" fill="#c89030"/><rect x="200" y="700" width="760" height="110" rx="34" fill="#fff4e0"/>'
    b += at(470, 760, 1.35, man(0, 0, 1.0, "#f0f0ff", "none", "#e8e8ee", "open", (-100, -190), (80, -90)) + crown(0, -222, 46))
    b += '<path d="M260 700 Q600 640 980 700 L980 830 L260 830 Z" fill="#c0392b"/><path d="M260 710 Q600 650 980 710" stroke="#ffd36b" stroke-width="16" fill="none"/>'
    return svg(b + captain(1130, 860, 1.4, "#4a7ab8", "open", lh=(-170, -170), rh=(90, -190)))


@art("4b_window", "The Tsar looks out of the window and sees the cockerel on the spire flapping and facing east", [[0.55, 0.28], [0.2, 0.68], [0.8, 0.55]])
def a4b():
    b = day() + city(790) + spire_tower(880, 790, 220, True, True, 1, 1.0)
    b += "".join(f'<path d="M{a} {y} q{d} 20 0 60" stroke="#e8a018" stroke-width="10" fill="none" stroke-linecap="round"/>' for a, y, d in ((740, 130, -26), (700, 110, -30), (1070, 130, 26)))
    b += sun_face(1400, 200, 70) + '<rect x="0" y="330" width="520" height="570" fill="#e8b878"/><rect x="90" y="400" width="340" height="360" rx="150" fill="#6a3a50"/>'
    b += at(260, 800, 1.1, tsar(0, 0, 1.0, "open", (-100, -170), (130, -190))) + '<rect x="60" y="740" width="400" height="44" rx="16" fill="#c0392b"/>'
    return kingdom(b + meadow(800), "#ffd8b8", "#fff4d8")


def army(xs, y, s, flip=1):
    cols = ["#4a7ab8", "#c0392b", "#3a9a6a", "#8e5ac8", "#e08a2a", "#2a8aa0"]
    b = ""
    for i, x in enumerate(xs):
        b += f'<path d="M{x+44*s*flip} {y-20} V{y-380*s}" stroke="#a8783a" stroke-width="{9*s}"/><path d="M{x+44*s*flip} {y-380*s} L{x+(44+70)*s*flip} {y-350*s} L{x+44*s*flip} {y-320*s} Z" fill="{cols[(i+2)%6]}"/>'
        b += captain(x, y + (i % 2) * 14, s, cols[i % 6], "smile", ["#7a4a2a", "#c8a060", "#4a3326"][i % 3], flip=flip)
    return b


def eastpost(x, y):
    return f'<rect x="{x-10}" y="{y-220}" width="20" height="220" fill="#a8783a"/><path d="M{x-80} {y-220} H{x+70} L{x+120} {y-185} L{x+70} {y-150} H{x-80} Z" fill="#fff0c8" stroke="#a8783a" stroke-width="8"/><path d="M{x-50} {y-185} H{x+60} M{x+30} {y-205} L{x+64} {y-185} L{x+30} {y-165}" stroke="#a8783a" stroke-width="10" fill="none"/>'


@art("5_march", "The old Tsar rides east on a white horse at the head of his army", [[0.7, 0.55], [0.28, 0.65], [0.85, 0.2]])
def a5():
    b = day() + hills() + eastpost(1480, 700) + army((150, 350, 550, 750), 800, .85)
    b += horse(1130, 860, 1.05, 1, rider=at(0, -120, .8, tsar(0, 0, 1.0, "sulk", (-50, -80), (90, -100))))
    return kingdom(b)


@art("5b_waiting", "The people stand by the city gate and look anxiously to the east for news", [[0.35, 0.7], [0.75, 0.45], [0.2, 0.3]])
def a5b():
    b = day() + hills() + at(0, 0, 1, city(700)) + '<rect x="700" y="580" width="200" height="140" rx="90" fill="#8a4a2a"/>' + meadow(730)
    b += tsar(360, 850, 1.1, "sulk", rh=(110, -240)) + lady(560, 860, .95, robe="#3a8ac0", hat="kokoshnik", mood="sulk") + man(760, 860, .95, "#e08a2a", "cap", "#7a4a2a", "sulk", rh=(100, -200))
    b += man(930, 870, .65, "#6cbf72", "none", None, "open", young=True) + eastpost(1330, 800)
    return kingdom(b, "#c8d8f4", "#fce8d8")


@art("6_mountains", "The tired army walks through high snowy mountains under an evening sky", [[0.3, 0.7], [0.7, 0.35], [0.6, 0.75]])
def a6():
    b = mountains() + meadow(690, "#b8c890", "#a4b880") + army((180, 400, 620, 840), 830, .8)
    return kingdom(b + horse(1230, 870, .9, 1, rider=at(0, -120, .8, tsar(0, 0, 1.0, "sulk"))), "#a8a8e0", "#ffd8c0")


@art("7_tent", "A bright silken tent stands quietly in a valley between tall mountains", [[0.55, 0.6], [0.2, 0.7], [0.75, 0.25]])
def a7():
    b = mountains() + meadow(690, "#a8d890", "#8cc47c") + tent(900, 820, 1.35) + horse(260, 850, .85, 1, rider=at(0, -120, .8, tsar(0, 0, 1.0, "open")))
    return kingdom(b + flowers(R(7), 30, 790, 890), "#b8b0e8", "#ffe0c8")


@art("7b_horses", "In the quiet evening valley two riderless horses graze beside two helmets resting on the grass", [[0.35, 0.65], [0.68, 0.68], [0.5, 0.3]])
def a7b():
    helmet = lambda x, y: f'<path d="M{x-60} {y} Q{x-56} {y-80} {x} {y-110} Q{x+56} {y-80} {x+60} {y} Z" fill="#b8c8dc"/><rect x="{x-68}" y="{y-10}" width="136" height="22" rx="11" fill="#ffd36b"/><path d="M{x} {y-110} Q{x+30} {y-170} {x+54} {y-130}" stroke="#e0564a" stroke-width="16" fill="none" stroke-linecap="round"/>'
    b = sparkles(R(71), 30, 0, 1600, 30, 300, "#fff6c8") + mountains() + meadow(680, "#98b898", "#80a488")
    b += horse(420, 800, .95, 1, "#f4f0ea") + horse(1220, 800, .95, -1, "#c89868", "#7a5030", "#4a7ab8") + helmet(730, 850) + helmet(910, 858)
    return kingdom(b + flowers(R(72), 40, 770, 890, ("#fff", "#c8a0f0")), "#6a6ab0", "#f0c0b8")


@art("8_queen", "The Queen of Shamakhan steps out of her tent, shining like the dawn, and the Tsar stares in wonder", [[0.62, 0.5], [0.25, 0.65], [0.7, 0.25]])
def a8():
    b = mountains() + meadow(690, "#a8d890", "#8cc47c") + sun_face(1420, 190, 80) + tent(960, 800, 1.5) + queen(920, 860, 1.25, "smile", rh=(90, -150))
    return kingdom(b + tsar(420, 860, 1.25, "open", lh=(-100, -180), rh=(100, -180)) + sparkles(R(8), 20, 700, 1140, 300, 700, "#fff6b0"), "#ffc0b0", "#fff0c0")


@art("9_feast", "Inside the silken tent the Tsar feasts with the queen at a table full of fruit and sweet things", [[0.5, 0.75], [0.3, 0.45], [0.7, 0.45]], "flicker")
def a9():
    b = '<rect width="1600" height="900" fill="#c8407a"/>' + "".join(f'<path d="M800 -80 L{x} 900 L{x+120} 900 Z" fill="#ffd36b" opacity=".7"/>' for x in range(-200, 1800, 360))
    b += '<rect y="700" width="1600" height="200" fill="#6a3a8a"/>' + tsar(480, 760, 1.4, "smile", rh=(110, -120)) + queen(1120, 760, 1.4, "smile", lh=(-100, -120), glow=False)
    b += '<rect x="330" y="640" width="940" height="46" rx="16" fill="#ffd36b"/><rect x="380" y="686" width="840" height="180" rx="12" fill="#e8508a"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="{c}"/>' for x, y, c in ((680, 610, "#e0564a"), (730, 612, "#ffb82e"), (706, 576, "#8cc45a"), (900, 612, "#8e5ac8"), (946, 610, "#8e5ac8"), (922, 578, "#8e5ac8")))
    b += '<path d="M780 640 Q770 540 800 520 Q830 540 820 640 Z" fill="#4a8ac8"/>'
    return svg(b)


def carriage(x, y, s=1.0, rider=""):
    g = rider
    g += '<path d="M-220 -200 H220 Q220 -60 120 -50 H-120 Q-220 -60 -220 -200 Z" fill="#ffd36b" stroke="#d9a020" stroke-width="10"/><path d="M-190 -150 Q0 -110 190 -150" stroke="#c0392b" stroke-width="16" fill="none"/>'
    for wx in (-140, 140):
        g += f'<circle cx="{wx}" cy="-50" r="64" fill="none" stroke="#a85a30" stroke-width="16"/>' + "".join(f'<path d="M{wx} -50 L{wx+60*math.cos(i*math.pi/4):.0f} {-50+60*math.sin(i*math.pi/4):.0f}" stroke="#a85a30" stroke-width="7"/>' for i in range(8))
    return at(x, y, s, g)


def pair():
    return at(-80, -140, .85, tsar(0, 0, 1.0, "smile", (-40, -80), (60, -190))) + at(90, -140, .85, queen(0, 0, 1.0, "smile", glow=False))


@art("10_return", "The Tsar and the queen ride home in a golden chariot while cheering people run to meet them", [[0.62, 0.55], [0.2, 0.65], [0.85, 0.35]])
def a10():
    b = day() + city(690) + meadow(700) + horse(1220, 840, .8, 1) + carriage(750, 860, 1.15, pair()) + '<path d="M1000 660 Q1100 640 1150 710" stroke="#a85a30" stroke-width="10" fill="none"/>'
    b += man(150, 870, .9, "#e08a2a", "cap", "#7a4a2a", "open", lh=(-100, -240), rh=(100, -240)) + lady(330, 880, .85, robe="#3a8ac0", hat="kokoshnik", mood="open", rh=(90, -230)) + man(1480, 880, .7, "#6cbf72", "none", None, "open", lh=(-100, -240))
    return kingdom(b + flowers(R(10), 50, 780, 890))


@art("11_sage", "The old wise man in his white hat stops the chariot and asks the Tsar to keep his promise", [[0.28, 0.55], [0.68, 0.55], [0.5, 0.25]])
def a11():
    b = day() + city(690) + meadow(700) + carriage(1080, 860, 1.2, pair())
    return kingdom(b + sage(420, 870, 1.5, "smile", rh=(150, -190)))


@art("11b_quarrel", "The Tsar frowns and shakes his head, and the wise man holds up one finger to remind him", [[0.3, 0.45], [0.7, 0.45], [0.5, 0.75]])
def a11b():
    b = cloud(300, 130, 1.0, "#dcdcea") + cloud(1200, 110, 1.2, "#dcdcea") + city(690) + meadow(700)
    b += sage(460, 870, 1.55, "sulk", lh=(-70, -80), rh=(110, -250)) + tsar(1120, 870, 1.55, "sulk", lh=(-140, -200), rh=(70, -80))
    return kingdom(b, "#c0c4e0", "#ecdcd8")


@art("12_flight", "The golden cockerel takes wing from the spire and flies down towards the golden chariot", [[0.52, 0.35], [0.7, 0.68], [0.16, 0.3]])
def a12():
    b = day() + city(720) + spire_tower(250, 720, 300, False) + meadow(730) + carriage(1120, 870, 1.1, pair())
    b += f'<path d="M270 130 Q620 60 880 290" stroke="#ffd36b" stroke-width="12" stroke-dasharray="4 34" stroke-linecap="round" fill="none"/>'
    b += at(870, 420, 1.25, cockerel(0, 0, 1.0, 1, True)) + '<path d="M850 280 Q740 130 720 270 Q790 250 850 320 Z" fill="#ffb82e"/>'
    return kingdom(b)


@art("13_vanished", "The golden chariot stands empty in a swirl of sparkles: the queen has vanished as if she had never been", [[0.5, 0.65], [0.5, 0.35], [0.2, 0.7]])
def a13():
    b = sparkles(R(13), 40, 0, 1600, 20, 360, "#fff6c8") + city(690) + meadow(700, "#98b898", "#80a488") + carriage(800, 860, 1.25)
    b += '<path d="M860 600 Q760 520 880 450 Q1000 380 870 300 Q780 240 860 170" stroke="#ffd8ec" stroke-width="26" fill="none" opacity=".7" stroke-linecap="round"/>'
    b += sparkles(R(14), 36, 700, 1000, 160, 620, "#fff0f8") + at(745, 642, 1.3, crown(0, 60, 46))
    return kingdom(b, "#7a78b8", "#f4c8b8")


@art("14_lesson", "The golden cockerel perches on a fence at sunrise while two children listen to the tale's lesson", [[0.55, 0.45], [0.2, 0.7], [0.85, 0.25]])
def a14():
    b = sun_face(1340, 200, 90) + hills() + city(640) + meadow(700)
    b += "".join(f'<rect x="{x}" y="640" width="30" height="170" rx="8" fill="#c89050"/>' for x in range(620, 1060, 70)) + '<rect x="600" y="660" width="460" height="24" rx="8" fill="#a8703a"/>'
    b += cockerel(830, 662, 1.5, -1, True)
    b += man(320, 860, .9, "#4a8fd0", "none", None, "smile", young=True) + lady(480, 870, .8, robe="#e0564a", hat="", hair="#8a5a2a")
    return kingdom(b + flowers(R(15), 50, 780, 890), "#ffd8b8", "#fff4d0")


def cover(ru=False):
    b = sparkles(R(99), 70, 0, 3000, 60, 1500, "#fff6c8")
    b += at(-30, 1260, 1.9, city(790)) + at(1500, 2930, 2.3, spire_tower(0, 0, 220, False)) + cockerel(1500, 2930 - 512 * 2.3 + 6, 3.0, 1, True)
    b += '<path d="M-20 2760 Q800 2640 1500 2780 T3020 2720 V3000 H-20 Z" fill="#8cc47c"/>'
    b += at(560, 2960, 2.5, tsar(0, 0, 1.0, "open", (-90, -140), (110, -230))) + at(2440, 2960, 2.5, sage(0, 0, 1.0, "smile", rh=(40, -80), lh=(-110, -190)))
    if ru:
        return cover_svg(b, "АЛЕКСАНДР ПУШКИН", ["Сказка о золотом", "петушке"], "#2a2f6e", "#e8a860", size=240)
    return cover_svg(b, "ALEXANDER PUSHKIN", ["The Tale of the", "Golden Cockerel"], "#2a2f6e", "#e8a860", size=240)


if __name__ == "__main__":
    write()
    for n, fn in (("cover", cover), ("cover_ru", lambda: cover(True))):
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    render()
