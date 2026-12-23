#!/usr/bin/env python3
"""Illustrations and cover for "The Tale of the Dead Princess and the Seven Knights" as SVG (soft, bright picture-book style for children).
Characters and props are in art_chars.py. Writes art/<name>.svg."""
from art_chars import *

QUEEN = dict(robe="#7a5ad8", trim=GOLD, hair="#2a2a3a", hat="crown")
PRIN = dict(robe="#f4f0ff", trim="#e0564a", hair="#2a2030", hat="kokoshnik")
NIGHT = ("#3a4a8a", "#8a9ad0")


def a1():   # the queen waits at the window while snow falls
    r = R(1); b = room("#ffe2c0", "#c98a5a") + window(560, 120, 520, 470, "#cfe0f6", True, r)
    b += f'<rect x="540" y="580" width="560" height="34" rx="12" fill="#b57a4a"/>'
    b += f'<path d="M520 90 Q560 300 520 610 M1120 90 Q1080 300 1120 610" stroke="#d96a6a" stroke-width="36" fill="none" stroke-linecap="round" opacity=".85"/>'
    b += f'<rect x="1220" y="640" width="260" height="60" rx="14" fill="#b57a4a"/><rect x="1330" y="500" width="40" height="150" rx="10" fill="#e8d8a8"/><ellipse cx="1350" cy="480" rx="26" ry="42" fill="{GOLD}"/><circle cx="1350" cy="470" r="150" fill="{GOLD}" opacity=".15"/>'
    b += f'<rect x="740" y="620" width="300" height="190" rx="26" fill="#8a5a3a"/>' + lady(890, 860, 1.25, mood="sulk", lh=(-70, -50), rh=(30, -90), **QUEEN)
    b += f'<rect x="700" y="760" width="380" height="120" rx="26" fill="#a56a3a" opacity="0"/>'
    return svg(b + flakes(r, 18, 1600, 560, .5, 5), "#ffe2c0", "#ffe2c0")


def a2():   # the queen and the magic mirror
    r = R(2); b = room("#e8d8f8", "#b89ad8") + f'<rect x="0" y="0" width="1600" height="150" fill="#d6c0f0" opacity=".6"/>'
    b += "".join(f'<path d="M{x} 0 V150" stroke="{GOLD}" stroke-width="6" opacity=".7"/><circle cx="{x}" cy="160" r="14" fill="{GOLD}"/>' for x in (120, 360, 1240, 1480))
    b += mirror_obj(1060, 860, 1.2) + lady(520, 860, 1.4, mood="smile", lh=(-70, -70), rh=(80, -170), **QUEEN) + sparkles(r, 26, 700, 1500, 80, 760, "#fff6c8")
    return svg(b, "#e8d8f8", "#e8d8f8")


def a3():   # the young princess and Prince Yelisey in the garden
    r = R(3); b = f'<circle cx="1330" cy="170" r="90" fill="#fff3b0"/>' + hills() + meadow(660) + oak(200, 700, 420) + oak(1500, 700, 380) + flowers(r, 60, 700, 890)
    b += lady(520, 840, 1.3, mood="smile", lh=(-60, -50), rh=(60, -110), **PRIN)
    b += horse(1130, 840, .95, -1, rider=man(0, -128, .8, "#2a6ab8", "prince", None, "smile", hatcol="#c0392b", pants="#2a3a6a", lh=(-60, -60), rh=(50, -80)).replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1))
    b += f'<g transform="translate(700 600)"><circle r="14" fill="#ff9ec0"/><circle cx="26" cy="-10" r="14" fill="#ffd36b"/><circle cx="-24" cy="-12" r="14" fill="#fff"/><path d="M0 0 V80" stroke="#4fb04f" stroke-width="8"/></g>'
    return svg(b + sparkles(r, 16, 0, 1600, 60, 400, "#fff"), "#bfe9ff", "#f2fbe6")


def a4():   # the queen stamps her foot, the mirror has a crack, the princess is shown fairer in the glass
    r = R(4); b = room("#e8d8f8", "#b89ad8") + mirror_obj(1100, 860, 1.2, True, True)
    b += lady(560, 860, 1.4, mood="sulk", lh=(-90, -190), rh=(90, -190), **QUEEN)
    b += f'<path d="M430 870 q-26 -10 -50 8 M470 880 q-20 -20 -44 -6" stroke="#9a7ac8" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="560" cy="500" r="190" fill="{RED}" opacity=".08"/>'
    b += f'<g transform="translate(1100 560) scale(.55)"><circle cx="0" cy="0" r="74" fill="#fff6dc"/></g>' + lady(1100, 640, .5, mood="smile", lh=(-40, -60), rh=(40, -60), **PRIN).replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1)
    return svg(b + sparkles(r, 12, 700, 1500, 100, 700, "#fff6c8"), "#e8d8f8", "#e8d8f8")


def a5():   # Chernavka leads the princess through the forest
    r = R(5); b = f'<rect width="1600" height="900" fill="#d6f0c0"/>' + "".join(f'<path d="M{x} 0 L{x+120} 900" stroke="#fff8c8" stroke-width="60" opacity=".25"/>' for x in (200, 600, 1000, 1300))
    b += "".join(oak(x, 640 + r.randint(0, 60), r.randint(480, 640), "#4f9e62", "#6cbf72") for x in (60, 330, 1180, 1420, 1560)) + "".join(fpine(x, 640 + r.randint(0, 40), r.randint(380, 520)) for x in (160, 1330, 480))
    b += meadow(700, "#8fd27c", "#76c070") + f'<path d="M520 900 Q760 780 1000 690" stroke="#e8d8a8" stroke-width="90" fill="none" stroke-linecap="round" opacity=".8"/>'
    b += lady(660, 860, 1.25, robe="#4a7ab8", trim="#fff", hair="#5a3a2a", hat="", mood="smile", lh=(-80, -50), rh=(110, -100)).replace("</g>", f'<path d="M-50 -258 Q0 -296 50 -258 L48 -226 Q0 -262 -48 -226 Z" fill="#e0564a"/></g>', 1) if False else ""
    b += lady(660, 860, 1.25, robe="#4a7ab8", trim="#fff", hair="#5a3a2a", hat="", mood="smile", lh=(-80, -50), rh=(120, -100))
    b += lady(940, 850, 1.2, mood="open", lh=(-120, -100), rh=(60, -60), **PRIN)
    b += flowers(r, 40, 760, 890)
    return svg(b + "".join(f'<path d="M{r.randint(100,1500)} {r.randint(80,500)} q20 -10 30 10 q-20 20 -30 -10" fill="#8ad486" opacity=".8"/>' for _ in range(14)), "#d6f0c0", "#d6f0c0")


def a6():   # Chernavka lets her go: she waves her on, the sun rises among the trees
    r = R(6); b = f'<rect width="1600" height="900" fill="#ffe8c0"/><circle cx="1180" cy="400" r="260" fill="#fff0a8" opacity=".5"/><circle cx="1180" cy="400" r="140" fill="#ffe27a"/>'
    b += "".join(oak(x, 640 + r.randint(0, 60), r.randint(480, 620), "#4f9e62", "#6cbf72") for x in (80, 380, 1500)) + "".join(fpine(x, 650, r.randint(360, 480)) for x in (1380, 240))
    b += meadow(700, "#8fd27c", "#76c070")
    b += lady(560, 860, 1.25, robe="#4a7ab8", trim="#fff", hair="#5a3a2a", hat="", mood="smile", lh=(-60, -110), rh=(120, -190), flip=1)
    b += lady(900, 850, 1.2, mood="smile", lh=(-40, -60), rh=(60, -60), flip=1, **PRIN) + f'<path d="M1100 860 Q1300 780 1500 840" stroke="#e8d8a8" stroke-width="80" fill="none" stroke-linecap="round" opacity=".8"/>'
    b += sparkles(r, 20, 0, 1600, 60, 500, "#fff6c8") + flowers(r, 40, 760, 890)
    return svg(b, "#ffe8c0", "#ffe8c0")


def a7():   # Yelisey rides out at dawn
    r = R(7); b = f'<rect width="1600" height="900" fill="#ffd8b0"/><circle cx="1250" cy="460" r="240" fill="#fff0a8" opacity=".55"/><circle cx="1250" cy="460" r="130" fill="#ffd54a"/>' + hills("#a8d890", "#8ec878")
    b += f'<path d="M0 900 Q500 760 1000 700 T1600 640" stroke="#e8d8a8" stroke-width="120" fill="none" opacity=".9"/>'
    b += horse(640, 800, 1.35, 1, gallop=True, rider=man(0, -128, .8, "#2a6ab8", "prince", None, "smile", hatcol="#c0392b", pants="#2a3a6a", lh=(-60, -60), rh=(50, -80)).replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1))
    b += "".join(f'<path d="M{x} {y} q18 -22 36 0 q18 -22 36 0" stroke="#4a3a5a" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((300, 200), (420, 140), (1100, 220), (1380, 160)))
    return svg(b + cloud(260, 300, .8, "#fff0e0", .8) + cloud(1380, 330, .9, "#fff0e0", .8), "#ffd8b0", "#fff0d8")


def forest_bg(r, c="#cdeebc"):
    b = f'<rect width="1600" height="900" fill="{c}"/>' + "".join(f'<path d="M{x} 0 L{x+120} 900" stroke="#fff8c8" stroke-width="60" opacity=".22"/>' for x in (180, 700, 1180))
    b += "".join(oak(x, 640 + r.randint(0, 50), r.randint(460, 620), "#4f9e62", "#6cbf72") for x in (90, 420, 1500)) + "".join(fpine(x, 650, r.randint(360, 500)) for x in (230, 1330))
    return b + meadow(700, "#8fd27c", "#76c070")


def a8():   # the house in the forest, the dog Sokolko runs to the princess
    r = R(8); b = forest_bg(r) + terem(840, 760, 520, 330) + f'<rect x="1360" y="560" width="30" height="200" fill="#b57a4a"/>'
    b += lady(430, 850, 1.25, mood="smile", lh=(-60, -60), rh=(60, -80), **PRIN) + dog(780, 850, .9, -1, "smile") + flowers(r, 50, 760, 890)
    return svg(b, "#cdeebc", "#cdeebc")


def a9():   # inside: the princess sweeps and tidies, the stove glows, the dog watches
    r = R(9); b = room("#ffe8c8", "#c98a5a") + tilestove(280, 780, 1.1) + f'<rect x="760" y="520" width="520" height="30" rx="10" fill="#9a6a3a"/><rect x="800" y="550" width="40" height="200" rx="10" fill="#8a5a2a"/><rect x="1200" y="550" width="40" height="200" rx="10" fill="#8a5a2a"/>'
    b += f'<rect x="1380" y="160" width="140" height="190" rx="14" fill="#e8c05a" stroke="#9a6a3a" stroke-width="10"/><circle cx="1450" cy="255" r="40" fill="#c0392b" opacity=".8"/><ellipse cx="1450" cy="410" rx="18" ry="30" fill="{GOLD}"/><circle cx="1450" cy="410" r="80" fill="{GOLD}" opacity=".15"/>'
    b += f'<rect x="420" y="130" width="300" height="240" rx="20" fill="#bfe6ff" stroke="#9a6a46" stroke-width="14"/><path d="M570 130 V370" stroke="#9a6a46" stroke-width="8"/>'
    b += lady(900, 870, 1.3, mood="smile", lh=(-80, -30), rh=(70, -160), hold=f'<path d="M72 -158 L120 40" stroke="{BROWN}" stroke-width="12" stroke-linecap="round"/><path d="M110 20 L150 24 L124 56 Z" fill="#e8c05a"/>', **PRIN) + dog(1230, 860, .8, -1, "smile")
    b += f'<circle cx="300" cy="640" r="260" fill="{GOLD}" opacity=".13"/>'
    return svg(b, "#ffe8c8", "#ffe8c8")


def a10():  # the seven knights come in; the princess bows; a pie on the table
    r = R(10); b = room("#ffe8c8", "#c98a5a") + tilestove(1340, 770, .9) + f'<rect x="560" y="610" width="620" height="28" rx="10" fill="#9a6a3a"/><rect x="600" y="636" width="34" height="170" rx="10" fill="#8a5a2a"/><rect x="1100" y="636" width="34" height="170" rx="10" fill="#8a5a2a"/>'
    b += f'<ellipse cx="860" cy="596" rx="70" ry="28" fill="#e8a040"/><path d="M800 590 Q860 530 920 590 Z" fill="#f4c060"/><circle cx="860" cy="574" r="9" fill="#fff6dc"/>'
    b += lady(380, 880, 1.3, mood="smile", lh=(-40, -40), rh=(40, -40), **PRIN)
    b += knights_row(700, 850, 118, .92)
    return svg(b, "#ffe8c8", "#ffe8c8")


def a11():  # the days go by: the brothers ride out at dawn, the princess waves from the porch
    r = R(11); b = f'<circle cx="260" cy="420" r="260" fill="#fff0a8" opacity=".5"/><circle cx="260" cy="420" r="120" fill="#ffd54a"/>' + hills("#b2e29e", "#9ad088") + meadow(660)
    b += terem(1060, 780, 430, 280)
    cols = ["#4a7ab8", "#c0392b", "#3a9a6a", "#8e5ac8", "#e08a2a", "#2a8aa0", "#b0507a"]; hc = ["#fafafa", "#8a5a3a", "#d8c8a8", "#4a3a3a", "#fafafa", "#8a5a3a", "#c8a878"]
    for i in range(7):
        b += horse(520 - i * 75, 700 + (i % 3) * 36, .46, -1, col=hc[i], mane="#4a3a2a", saddle=cols[i], rider=man(0, -140, .6, cols[i], "cap", "#6a4a2a", "smile", hatcol=cols[(i + 3) % 7], pants="#3a3a5a").replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1))
    b += lady(1160, 870, 1.1, mood="smile", lh=(-60, -50), rh=(70, -170), **PRIN) + dog(1010, 870, .55, 1, "smile")
    b += "".join(f'<path d="M{x} {y} q14 -16 28 0 q14 -16 28 0" stroke="#7a7a8a" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((700, 180), (800, 130), (930, 200)))
    return svg(b + flowers(r, 40, 780, 890), "#ffe0b8", "#f2fbe6")


def a12():  # the proposal: the knights stand round the princess; she shakes her head gently
    r = R(12); b = room("#ffe8c8", "#c98a5a") + tilestove(1380, 770, .85) + f'<circle cx="760" cy="560" r="300" fill="{GOLD}" opacity=".12"/>'
    b += knights_row(80, 800, 110, .72, 3) + knights_row(1000, 800, 120, .72, 4, flip=-1).replace("scale(-", "scale(-")
    b += man(530, 880, .95, "#4a7ab8", "cap", "#a8a8a8", "smile", hatcol="#c0392b", lh=(-70, -80), rh=(60, -60))
    b += lady(800, 880, 1.3, mood="smile", lh=(-30, -90), rh=(40, -100), **PRIN)
    return svg(b, "#ffe8c8", "#ffe8c8")


def a13():  # the old nun at the gate, the dog barking; the princess spins at the window
    r = R(13); b = forest_bg(r, "#d8f0c8") + flowers(r, 30, 780, 890) + terem(760, 780, 640, 400) + f'<rect x="1090" y="360" width="220" height="190" rx="14" fill="#fff0c8" opacity="0"/>'
    b += f'<g transform="translate(1180 520)"><circle r="150" fill="{GOLD}" opacity="0"/></g>' + lady(913, 618, .4, mood="smile", lh=(-40, -50), rh=(40, -60), **PRIN).replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1)
    b += f''
    b += lady(340, 860, 1.25, robe="#3a3a4a", trim="#8a8a9a", hair="#cfcfd8", hat="", mood="smile", old=True, lh=(-80, -30), rh=(90, -180), hold=f'<path d="M90 -178 L110 30" stroke="{BROWN}" stroke-width="14" stroke-linecap="round"/>')
    b += dog(640, 860, .85, -1, "bark")
    return svg(b, "#d8f0c8", "#d8f0c8")


def a14():  # the golden apple: the princess at the window with the apple; the dog looks up, worried
    r = R(14); b = room("#fff0d0", "#c98a5a") + window(1000, 110, 480, 420, "#bfe6ff") + f'<rect x="980" y="520" width="520" height="30" rx="10" fill="#b57a4a"/>'
    b += f'<path d="M1010 120 Q1120 40 1230 120" fill="#fff" opacity="0"/>'
    b += lady(760, 880, 1.45, mood="smile", lh=(-50, -90), rh=(40, -200), hold=f'', **PRIN)
    b += apple(850, 640, 1.5) + dog(330, 870, 1.0, 1, "worry") + sparkles(r, 12, 600, 1000, 380, 700, "#ffe27a")
    return svg(b, "#fff0d0", "#fff0d0")


def a15():  # the princess sleeps on the bench; the brothers stand with bowed heads; the dog rests beside
    r = R(15); b = room("#e8e0f8", "#b8a0d0") + f'<rect x="200" y="540" width="1000" height="60" rx="22" fill="#b57a4a"/><rect x="230" y="590" width="40" height="200" rx="12" fill="#8a5a2a"/><rect x="1130" y="590" width="40" height="200" rx="12" fill="#8a5a2a"/>'
    b += f'<rect x="240" y="470" width="920" height="80" rx="38" fill="#f4f0ff"/><ellipse cx="320" cy="500" rx="80" ry="38" fill="#fff"/>'
    b += f'<g transform="translate(330 470)"><circle r="52" fill="{SKIN}"/><ellipse cx="-34" cy="6" rx="64" ry="42" fill="#2a2030" transform="rotate(-8)"/>{face(0, 0, 52, "sleep")}</g>'
    b += f'<path d="M370 470 Q700 420 1100 480 L1100 520 Q700 540 370 520 Z" fill="#f4f0ff"/><path d="M380 480 Q700 450 1090 490" stroke="#e0564a" stroke-width="12" fill="none"/>'
    b += apple(1280, 800, .8, False) + dog(1380, 880, .6, -1, lying=True)
    b += knights_row(120, 850, 150, .8, 4).replace('translate(', 'translate(', 1)
    b += "".join(man(x, 860, .8, c, "cap", bd, "sleep", hatcol=hc, lh=(-50, -60), rh=(50, -60)) for x, c, bd, hc in ((1050, "#e08a2a", "#3a2a2a", "#2a6ab8"), (1190, "#2a8aa0", "#d8b878", "#c0392b")))
    b += f'<circle cx="330" cy="470" r="180" fill="#fff" opacity=".18"/>'
    return svg(b + sparkles(r, 14, 200, 900, 100, 440, "#fff"), "#e8e0f8", "#e8e0f8")


def a16():  # the crystal coffin on chains in the mountain; the brothers bow
    r = R(16); b = f'<rect width="1600" height="900" fill="#4a4a8a"/><rect width="1600" height="900" fill="url(#sky)" opacity=".3"/>' + sparkles(r, 30, 0, 1600, 20, 360, "#fff6c8")
    b += f'<path d="M0 900 V420 Q200 160 520 140 Q800 90 1100 140 Q1420 160 1600 420 V900 Z" fill="#5a4a7a"/><path d="M180 900 V470 Q300 260 600 230 Q800 200 1000 230 Q1300 260 1420 470 V900 Z" fill="#6a5a92"/>'
    b += "".join(f'<rect x="{x}" y="200" width="46" height="560" rx="18" fill="#cfc8e8"/><rect x="{x-6}" y="190" width="58" height="30" rx="10" fill="#e8e0f8"/>' for x in (330, 560, 1000, 1230))
    b += f'<path d="M600 190 V400 M1000 190 V400" stroke="#aab0c8" stroke-width="10" stroke-dasharray="26 8"/>'
    b += f'<g transform="translate(800 450)"><rect x="-290" y="-60" width="580" height="130" rx="36" fill="#d8f4ff" stroke="#fff" stroke-width="8" opacity=".92"/><path d="M-250 -40 L-150 40 M-60 -50 L20 20" stroke="#fff" stroke-width="8" opacity=".7"/>'
    b += f'<g transform="translate(-150 0)"><circle r="40" fill="{SKIN}"/><path d="M-44 0 Q-60 50 -20 58 Z" fill="#2a2030"/><path d="M0 0 L220 10 L220 40 L0 36 Z" fill="#f4f0ff"/>{face(0, 0, 40, "sleep")}</g><circle cx="0" cy="0" r="320" fill="#fff" opacity=".12"/></g>'
    b += knights_row(250, 850, 160, .85, 7).replace("<g transform", "<g transform", 1)
    b += f'<path d="M0 860 Q800 800 1600 860 V900 H0 Z" fill="#4a3a6a"/>'
    return svg(b + sparkles(r, 20, 400, 1200, 300, 640, "#fff"), *NIGHT)


def a17():  # Yelisey asks the sun
    r = R(17); b = f'<rect width="1600" height="900" fill="#ffe8a8"/>' + sun_face(1050, 300, 170, "smile") + cloud(260, 220, 1.0, "#fff") + cloud(1450, 560, .9, "#fff") + hills("#b2e29e", "#9ad088")
    b += horse(520, 840, 1.25, 1, rider=man(0, -128, .8, "#2a6ab8", "prince", None, "open", hatcol="#c0392b", pants="#2a3a6a", lh=(-60, -60), rh=(70, -170)).replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1))
    return svg(b + sparkles(r, 12, 0, 1600, 40, 500, "#fff"), "#ffe8a8", "#fff6d8")


def a18():  # Yelisey asks the moon
    r = R(18); b = f'<rect width="1600" height="900" fill="#2c3a78"/><rect width="1600" height="900" fill="url(#sky)" opacity=".5"/>' + sparkles(r, 50, 0, 1600, 20, 560, "#fff6c8") + moon_face(1100, 280, 160)
    b += f'<path d="M0 700 Q400 600 800 680 T1600 640 V900 H0 Z" fill="#3a5a7a"/><path d="M0 780 Q500 700 900 770 T1600 740 V900 H0 Z" fill="#2c4a68"/>' + fpine(180, 760, 360, "#2f7a62") + fpine(1480, 770, 330, "#2f7a62")
    b += horse(560, 850, 1.2, 1, rider=man(0, -128, .8, "#2a6ab8", "prince", None, "open", hatcol="#c0392b", pants="#2a3a6a", lh=(-60, -60), rh=(70, -170)).replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1))
    return svg(b, "#2c3a78", "#5a6aa8")


def a19():  # Yelisey asks the wind
    r = R(19); b = f'<rect width="1600" height="900" fill="#bfe0f8"/>' + cloud(300, 220, 1.1, "#fff") + cloud(1300, 180, 1.0, "#f2f8ff")
    b += f'<g transform="translate(1000 320)">' + cloud(0, 0, 1.4, "#e8f2ff") + face(0, 20, 120, "open") + '</g>'
    b += "".join(f'<path d="M{x} {y} q80 -50 160 0 q70 40 120 -20 q-20 -50 -70 -30" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>' for x, y in ((560, 360), (600, 470), (700, 250), (1250, 620)))
    b += f'<path d="M0 760 Q200 720 400 760 T800 760 T1200 760 T1600 760 V900 H0 Z" fill="#6aa8e0"/><path d="M0 820 Q200 790 400 820 T800 820 T1200 820 T1600 820 V900 H0 Z" fill="#4a8ad0"/>'
    b += f'<path d="M0 640 Q300 560 700 640 V780 H0 Z" fill="#9ad088"/>' + horse(340, 700, 1.0, 1, rider=man(0, -128, .8, "#2a6ab8", "prince", None, "open", hatcol="#c0392b", pants="#2a3a6a", lh=(-60, -60), rh=(70, -170)).replace('<ellipse cx="0" cy="6"', '<ellipse style="display:none" cx="0" cy="6"', 1))
    return svg(b, "#bfe0f8", "#e8f4ff")


def a20():  # the cave: the coffin is broken, the princess wakes, Yelisey holds her hand
    r = R(20); b = f'<rect width="1600" height="900" fill="#6a5a92"/><path d="M0 900 V300 Q200 60 600 60 Q1000 60 1400 100 Q1600 200 1600 300 V900 Z" fill="#7a6aa2"/><path d="M1200 900 V240 Q1300 120 1600 160 V900 Z" fill="#5a4a7a"/>'
    b += f'<path d="M300 0 V300 M1100 0 V300" stroke="#aab0c8" stroke-width="10" stroke-dasharray="26 8"/><path d="M420 330 H980" stroke="#aab0c8" stroke-width="4"/>'
    b += f'<g transform="translate(700 520)"><path d="M-330 40 L-250 -60 L-120 -20 L-60 -80 L-20 30 L-330 80 Z" fill="#d8f4ff" opacity=".85" stroke="#fff" stroke-width="5"/><path d="M60 -60 L150 -90 L260 -50 L320 40 L60 80 Z" fill="#d8f4ff" opacity=".85" stroke="#fff" stroke-width="5"/></g>'
    b += f'<path d="M0 880 Q800 840 1600 880 V900 H0 Z" fill="#4a3a6a"/>' + lady(780, 800, 1.35, mood="open", lh=(-70, -40), rh=(100, -100), **PRIN) + man(1060, 850, 1.1, "#2a6ab8", "prince", None, "smile", hatcol="#c0392b", pants="#2a3a6a", lh=(-90, -100), rh=(60, -60))
    b += f'<circle cx="800" cy="560" r="400" fill="{GOLD}" opacity=".12"/>' + sparkles(r, 40, 300, 1300, 100, 800, "#fff")
    b += f'<path d="M1300 900 L1500 0" stroke="#fff6c8" stroke-width="140" opacity=".14"/>'
    return svg(b, "#6a5a92", "#8a7ab2")


def a21():  # the wedding feast
    r = R(21); b = room("#fff0d0", "#c98a5a") + "".join(f'<path d="M{x} 0 q50 80 100 0 M{x+100} 0 q50 80 100 0" stroke="#e0564a" stroke-width="10" fill="none"/>' for x in range(0, 1600, 200)) + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' for x, y, c in ((100, 80, GOLD), (300, 80, "#6cbf72"), (500, 80, RED), (900, 80, GOLD), (1100, 80, "#6cbf72"), (1300, 80, RED), (1500, 80, GOLD)))
    b += f'<rect x="60" y="610" width="1480" height="40" rx="14" fill="#fff"/><rect x="100" y="650" width="40" height="230" rx="10" fill="#e8d8b8"/><rect x="1460" y="650" width="40" height="230" rx="10" fill="#e8d8b8"/>'
    b += "".join(f'<circle cx="{x}" cy="590" r="{rr}" fill="{c}"/>' for x, rr, c in ((200, 30, "#e8a040"), (330, 24, "#ffc83a"), (1260, 30, "#e8a040"), (1390, 24, "#6cbf72"), (540, 22, "#ffc83a"), (1060, 22, "#ffc83a")))
    b += knights_row(110, 780, 150, .72, 3).replace("<g", "<g", 1) + knights_row(990, 780, 120, .72, 4)
    b += lady(640, 810, 1.15, robe="#fff", trim=GOLD, hair="#2a2030", hat="kokoshnik", mood="smile", lh=(-50, -50), rh=(50, -50)) + man(920, 840, 1.0, "#2a6ab8", "prince", None, "smile", hatcol="#c0392b", pants="#2a3a6a", lh=(-60, -60), rh=(-20, -60))
    b += dog(780, 890, .5, 1, "smile")
    return svg(b + sparkles(r, 30, 0, 1600, 100, 560, "#ffe27a"), "#fff0d0", "#fff0d0")


def cover(ru=False):
    r = R(99); b = sparkles(r, 80, 0, 3000, 40, 1500, "#fff6c8")
    b += f'<circle cx="2400" cy="1550" r="250" fill="#fff0a8" opacity=".35"/><circle cx="2400" cy="1550" r="160" fill="#fff0a8"/><circle cx="2480" cy="1510" r="140" fill="#3a4a8a"/>'
    b += f'<path d="M0 2300 Q600 2150 1200 2260 T3000 2200 V3000 H0 Z" fill="#6a8ad0"/><path d="M0 2600 Q900 2480 1700 2620 T3000 2560 V3000 H0 Z" fill="#4a6ab8"/>'
    cols = ["#4a7ab8", "#c0392b", "#3a9a6a", "#8e5ac8", "#e08a2a", "#2a8aa0", "#b0507a"]
    beards = ["#7a4a2a", "#4a3326", "#c8a060", "#8a8a8a", "#a05a2a", "#3a2a2a", "#d8b878"]
    xs = [960, 700, 440, 180, 2040, 2300, 2560]
    for i, x in enumerate(xs):
        b += f'<g transform="translate({x} {2900 - (i % 2) * 40}) scale(2.7)">{man(0, 0, .78, cols[i], "cap", beards[i], "smile", hatcol=cols[(i + 3) % 7], lh=(-66, -50), rh=(66, -50))}</g>'
    b += f'<g transform="translate(2830 2930) scale(2.6)">{dog(0, 0, .8, -1, "smile")}</g>'
    b += f'<g transform="translate(1500 2960) scale(4.0)">{lady(0, 0, 1.0, **PRIN, mood="smile", lh=(-50, -50), rh=(40, -90))}</g>'
    b += f'<g transform="translate(1660 2540) scale(2.2)">{apple(0, 0, 1.0)}</g>'
    T = ("АЛЕКСАНДР ПУШКИН", ["Сказка о мёртвой", "царевне и о семи", "богатырях"]) if ru else ("ALEXANDER PUSHKIN", ["The Tale of the", "Dead Princess", "and the Seven Knights"])
    fs = 235 if ru else 215
    b += f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#fff6c8">{T[0]}</text>'
    b += "".join(f'<text x="1500" y="{640 + i*250}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#fff">{t}</text>' for i, t in enumerate(T[1]))
    b += f'<rect x="1200" y="1450" width="600" height="10" rx="5" fill="{GOLD}"/>'
    return svg(b, "#2c3a78", "#8a9ad8", 3000, 3000)


FILES = {"1_window": a1, "2_mirror": a2, "3_betrothed": a3, "4_shatter": a4, "5_forest": a5, "6_letgo": a6, "7_yelisey": a7, "8_house": a8, "9_inside": a9,
         "10_welcome": a10, "11_days": a11, "12_proposal": a12, "13_beggar": a13, "14_apple": a14, "15_asleep": a15, "16_coffin": a16, "17_sun": a17,
         "18_moon": a18, "19_wind": a19, "20_cave": a20, "21_wedding": a21, "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    import sys
    for n, fn in FILES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
