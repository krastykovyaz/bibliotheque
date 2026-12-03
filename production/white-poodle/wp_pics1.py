"""White Poodle pictures 01-28 (parts I-III up to the beach)."""
from wp_kit import *
# ============================================================================================================================ I
@art("01_path", "A little troupe walks along a narrow path above the blue sea: Arto the white poodle runs in front, twelve-year-old Sergey carries a rolled carpet and a bird cage, and old Grandfather comes last with a barrel organ on his back",
     [[.2, .66], [.55, .66], [.82, .62]], "leaves")
def p01():
    r = R(1); b = coast(r, 400, 170) + grass(560) + olive(150, 640, 380) + olive(1480, 600, 320) + olive(1260, 560, 230)
    b += f'<path d="M-100 860 Q500 700 900 760 T1700 700 V900 H-100 Z" fill="#f0d8a0"/><path d="M-100 880 Q500 730 900 790 T1700 740" stroke="#fff" stroke-width="5" fill="none" opacity=".35"/>'
    b += flowers(r, 16, 20, 1580, 800, 890, ("#ffd36b", "#fff", "#ff9c8c")) + trio_walk(240, 790, 1.0) + notes(r, 3, 1100, 1450, 300, 420)
    return svg(b, *SKY)

@art("02_organ", "Close to the old barrel organ: its wooden box with two shiny pipes, one of them silent, and Grandfather Lodyzhkin smiling at it and shaking his head; Arto and Sergey wait beside him",
     [[.5, .45], [.3, .6], [.76, .62]], None)
def p02():
    r = R(2); b = f'<rect width="1600" height="900" fill="#fff0d4"/><rect y="700" width="1600" height="200" fill="#e0b070"/><path d="M0 700 H1600" stroke="#b07a42" stroke-width="10"/>'
    b += glow(800, 400, 560, .55)
    b += organ_box(800, 640, 3.1) + notes(r, 7, 380, 1260, 90, 260)
    b += f'<circle cx="720" cy="188" r="16" fill="none" stroke="#c89030" stroke-width="6"/><path d="M700 180 l40 16 M700 196 l40 -16" stroke="#c89030" stroke-width="5"/>'
    b += grandpa(220, 880, 1.15, 1, "smile", organ=None, lh=(-60, -80), rh=(80, -130)) + poodle(1330, 880, 1.15, -1, "happy") + sergey(1130, 880, .85, -1, "smile")
    return svg(b, "#fff0d4", "#fff0d4")

@art("03_trio", "The three friends at rest in a green olive grove: Grandfather strokes Arto, and Sergey sits next to them with the little goldfinch cage",
     [[.5, .6], [.3, .65], [.78, .6]], "leaves")
def p03():
    r = R(3); b = coast(r, 420, 150) + grass(560) + olive(120, 690, 420) + olive(1490, 680, 400) + olive(1000, 560, 240) + road(780)
    b += flowers(r, 20, 20, 1580, 800, 890, ("#ffd36b", "#fff", "#ff9c8c"))
    b += grandpa(560, 860, 1.05, 1, "smile", organ=None, lh=(-60, -80), rh=(110, -60)) + poodle(930, 870, 1.1, -1, "happy") + sergey(1160, 870, .8, -1, "smile") + bird_cage(1320, 850, 1.1)
    b += sparkles(r, 10, 300, 1300, 150, 420, "#fff6c0", 14)
    return svg(b, *SKY)

# ============================================================================================================================ II
@art("04_olive_path", "On a hot day the path winds under hundred-year-old olive trees above the sea; Sergey waits and mops his face while Grandfather catches up, and Arto pants with his pink tongue out; little cicadas sing in the grass",
     [[.25, .6], [.55, .62], [.85, .6]], "leaves")
def p04():
    r = R(4); b = sun(1380, 130, 90) + coast(r, 410, 190, cloudy=False) + grass(560) + olive(180, 650, 520) + olive(1420, 640, 480) + olive(760, 560, 260)
    b += f'<path d="M-100 860 Q500 740 900 780 T1700 720 V900 H-100 Z" fill="#f0d8a0"/>'
    b += "".join(f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="0" rx="18" ry="8" fill="#6a9a4a"/><circle cx="14" cy="-4" r="6" fill="#6a9a4a"/><path d="M-4 -6 q10 -18 24 -8" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/></g>' for x, y, k in ((300, 840, 1.2), (900, 850, 1.0), (1250, 835, 1.1)))
    b += notes(r, 5, 200, 1400, 220, 380, "#6a9a4a")
    b += sergey(430, 800, .7, 1, "open", lh=(-60, -90), rh=(40, -190)) + poodle(760, 850, .9, 1, "pant") + grandpa(1080, 840, .85, -1, "smile")
    return svg(b, *SKY)

@art("05_fountain", "Sergey presses his face to the railing of a rich garden and points at golden fish swimming in a fountain, with peach trees and roses all around; Grandfather smiles beside him",
     [[.36, .55], [.55, .6], [.82, .55]], "leaves")
def p05():
    r = R(5); b = coast(r, 360, 130) + hills(560, "#8cd078", "#74c070", "#b8e8a0")
    b += tree(150, 640, 380, "#58b36a", fruit="#ff9a60") + tree(1450, 650, 400, "#58b36a", fruit="#ff9a60") + roses(r, 40, 1560, 700, 7)
    b += fountain(870, 700, 1.7) + f'<ellipse cx="870" cy="690" rx="190" ry="36" fill="#8fd0f4" opacity=".6"/>'
    b += "".join(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="22" ry="11" fill="#ffb02e"/><path d="M-20 0 l-16 -12 v24z" fill="#ff9a1e"/><circle cx="12" cy="-3" r="3" fill="#4a3326"/></g>' for x, y in ((780, 700), (900, 712), (960, 686), (830, 722)))
    b += f'<rect x="0" y="780" width="1600" height="120" fill="#e8dcc0"/>' + "".join(f'<rect x="{x}" y="640" width="14" height="160" fill="#4a4a5a"/><circle cx="{x+7}" cy="636" r="9" fill="{GOLD}"/>' for x in range(20, 1600, 70))
    b += f'<rect x="0" y="700" width="1600" height="12" fill="#4a4a5a"/><rect x="0" y="770" width="1600" height="12" fill="#4a4a5a"/>'
    b += sergey(520, 890, .85, 1, "open", lh=(-50, -150), rh=(100, -170)) + grandpa(1120, 890, .95, -1, "smile")
    return svg(b, *SKY)

@art("06_south_dreams", "Grandfather tells Sergey about the warm south; in a big thought bubble stand tall palm trees, oranges and lemons, a ship and a sunny harbour",
     [[.5, .35], [.25, .65], [.8, .65]], "leaves")
def p06():
    r = R(6); b = coast(r, 450, 160, cloudy=False) + hills(600, "#a8d878", "#8cc868", "#c8e8a0") + olive(130, 700, 380) + road(790)
    bx, by = 800, 290
    b += f'<ellipse cx="{bx}" cy="{by}" rx="520" ry="250" fill="#fff" opacity=".95"/><circle cx="560" cy="500" r="26" fill="#fff"/><circle cx="500" cy="560" r="16" fill="#fff"/><circle cx="460" cy="600" r="9" fill="#fff"/>'
    b += f'<g clip-path="inset(0)">'
    b += f'<rect x="420" y="190" width="760" height="260" rx="130" fill="#cdeaff"/><rect x="420" y="360" width="760" height="90" rx="40" fill="#f6dba0"/><path d="M430 340 H1170" stroke="#4fb0ea" stroke-width="40" opacity=".8"/>'
    b += palm(560, 440, 250) + palm(700, 440, 200) + palm(1060, 440, 240)
    b += "".join(orange(x, y, 20) for x, y in ((900, 420), (940, 400), (975, 425), (860, 400))) + f'<g transform="translate(930 430)"><path d="M-70 0 Q0 -90 70 0" fill="#4aa968"/></g>'
    b += f'<path d="M780 330 l60 -50 l60 50 z" fill="#fff6e6"/><rect x="780" y="330" width="120" height="26" rx="8" fill="#b8693a"/>' + "</g>"
    b += grandpa(520, 870, 1.0, 1, "smile", organ=None, lh=(-60, -80), rh=(110, -190)) + sergey(1000, 870, .8, -1, "open") + poodle(1250, 880, .9, -1, "happy")
    return svg(b, *SKY)

@art("07_coppers", "Grandfather jingles a few small coins in his pocket and counts them cheerfully on the road outside a villa gate; Sergey holds out his hat and Arto sits by",
     [[.45, .6], [.2, .55], [.8, .6]], "leaves")
def p07():
    r = R(7); b = coast(r, 400, 150) + grass(540) + wall_white(0, 560, 760, 250) + cypress(120, 520, 420) + cypress(440, 520, 400) + road(800)
    b += iron_gate(1220, 780, 440, 330) + cypress(900, 560, 340)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#e8a03a" stroke="#c07a1a" stroke-width="4"/>' for x, y in ((700, 560), (740, 520), (790, 550), (830, 505), (860, 560)))
    b += grandpa(640, 880, 1.05, 1, "smile", organ="back", lh=(-60, -80), rh=(80, -120)) + sergey(930, 890, .78, -1, "smile", rh=(70, -90)) + poodle(1280, 905, .8, -1, "happy")
    return svg(b, *SKY)

@art("08_lady_balcony", "A kind-looking lady in a hat leans over her balcony and drops one small white coin into Sergey's hat; Grandfather and Arto look up, hoping for something good",
     [[.55, .3], [.3, .65], [.75, .6]], "leaves")
def p08():
    r = R(8); b = coast(r, 330, 120, cloudy=False) + hills(480, "#8cd078", "#74c070", "#b8e8a0") + villa(560, 760, 860, 460) + roses(r, 40, 1500, 790, 7)
    b += lady(1080, 470, .5, 1, "smile", gown="#f0a8c0", lh=(-60, -90), rh=(-90, -60))
    b += f'<circle cx="980" cy="560" r="12" fill="#fff" stroke="#ddd" stroke-width="3"/>'
    b += grandpa(260, 890, 1.05, 1, "smile", organ="back", lh=(-60, -80), rh=(90, -190)) + sergey(480, 890, .78, 1, "open", lh=(-40, -90), rh=(40, -170), hold='<ellipse cx="40" cy="-170" rx="34" ry="10" fill="#8a5a3a"/>') + poodle(1380, 900, .8, -1, "happy", pose="sit")
    return svg(b, *SKY)

@art("09_gate", "A lace-like iron gate with a sign, “Villa Friendship”; behind it a gardener waters roses with a long hose and the sun makes a rainbow in the spray; Sergey reads the sign to Grandfather",
     [[.5, .5], [.28, .65], [.75, .7]], "leaves")
def p09():
    r = R(9); b = coast(r, 330, 120, cloudy=True) + hills(470, "#8cd078", "#74c070", "#b8e8a0") + cypress(180, 560, 520) + cypress(1420, 560, 520) + cypress(330, 560, 440) + cypress(1270, 560, 440)
    b += f'<rect x="440" y="520" width="720" height="260" fill="#8cd078"/>' + roses(r, 480, 1120, 700, 5) + gardener(800, 740, .62, 1, "smile", rh=(120, -100))
    b += f'<path d="M870 650 Q990 560 1060 640" stroke="#6ab0e8" stroke-width="9" fill="none" opacity=".8"/>'
    for i, c in enumerate(("#ff5a5a", "#ffb02e", "#ffe27a", "#6cbf72", "#4a8fd0", "#b78cff")):
        b += f'<path d="M930 {470+i*10} Q1020 {380+i*10} 1100 {500+i*10}" stroke="{c}" stroke-width="9" fill="none" opacity=".75"/>'
    b += road(850) + iron_gate(800, 800, 640, 420)
    b += f'<rect x="440" y="360" width="150" height="70" rx="8" fill="#8a5a3a"/><text x="515" y="404" text-anchor="middle" font-family="Georgia, serif" font-size="25" fill="#fff6e6">VILLA</text><text x="515" y="426" text-anchor="middle" font-family="Georgia, serif" font-size="19" fill="#fff6e6">FRIENDSHIP</text>'
    b += grandpa(240, 890, 1.0, 1, "smile", organ="back", rh=(70, -100)) + sergey(440, 890, .72, 1, "smile", lh=(-40, -80), rh=(60, -150)) + poodle(1440, 905, .8, -1, "happy")
    return svg(b, *SKY)

# ============================================================================================================================ III
@art("10_garden", "Inside the garden of Villa Friendship: crunchy gravel paths, pink seashells, bright flowers, a fountain and two shiny mirror balls in which the little troupe looks upside down; the villa terrace is far behind",
     [[.5, .55], [.25, .65], [.8, .55]], "leaves")
def p10():
    r = R(10); b = coast(r, 300, 100, cloudy=True) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(430, 560, 740, 330)
    b += cypress(200, 560, 440) + cypress(1400, 560, 440) + fountain(220, 700, 1.0) + f'<path d="M-100 900 Q500 640 800 640 T1700 900 Z" fill="#f0dcb0"/>' + roses(r, 40, 1560, 770, 8)
    for x in (360, 1240):
        b += f'<rect x="{x-24}" y="660" width="48" height="150" fill="#e8dcc8"/><circle cx="{x}" cy="630" r="54" fill="#cfe8f8" stroke="#fff" stroke-width="6"/><ellipse cx="{x-14}" cy="610" rx="14" ry="22" fill="#fff" opacity=".7"/><g transform="translate({x} 650) scale(.16 -.16)"><circle cx="0" cy="-100" r="40" fill="#8a7a58"/><rect x="-30" y="-60" width="60" height="120" rx="20" fill="#d49a4a"/></g>'
    b += "".join(f'<path d="M{x} 840 q40 -26 84 0 q-40 10 -84 0" fill="#ffc8d0" stroke="#ff9aa8" stroke-width="3"/>' for x in (100, 1380, 1480))
    b += grandpa(700, 900, .95, 1, "open", organ="back", rh=(70, -100)) + sergey(900, 900, .7, 1, "open", lh=(-40, -90), rh=(50, -120)) + poodle(1060, 905, .75, -1, "sheepish")
    return svg(b, *SKY)

@art("11_tantrum", "Out onto the sunny terrace burst Trilly, a curly-haired boy in a sailor suit, shouting and kicking on the floor, while a footman, two maids, a governess, his mother and a doctor all crowd around him",
     [[.38, .62], [.62, .6], [.88, .55]], None)
def p11():
    r = R(11); b = f'<rect width="1600" height="900" fill="#d8f0ff"/><rect y="600" width="1600" height="300" fill="#e8d8b8"/>' + villa(-60, 640, 1780, 560, True)
    b += f'<rect y="620" width="1600" height="280" fill="#f0e0c0"/><path d="M0 620 H1600" stroke="#c8b088" stroke-width="10"/>' + "".join(f'<rect x="{x}" y="500" width="22" height="120" rx="8" fill="#fff"/>' for x in range(20, 1600, 60)) + f'<rect y="480" width="1600" height="26" rx="10" fill="#fff"/>'
    b += f'<g transform="translate(560 790) rotate(-84) translate(-560 -790)">' + trilly(560, 790, .85, 1, "open", lh=(-100, -190), rh=(90, -190)) + '</g>'
    b += footman(330, 890, .85, 1, "sad", lh=(-30, -110), rh=(30, -110)) + governess(1090, 880, .78, -1, "open") + lady(1280, 880, .8, -1, "sad", lh=(-70, -190), rh=(-40, -210)) + doctor(1470, 900, .82, -1, "open")
    b += f'<path d="M820 640 q30 -50 60 0 M880 640 q30 -50 60 0" stroke="#e0364a" stroke-width="6" fill="none" opacity="0"/>'
    b += "".join(f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-size="{k}" font-weight="bold" fill="#e0364a" opacity=".85">{t}</text>' for x, y, k, t in ((640, 470, 60, "Ai-yai-yai!"), (330, 520, 40, "!!"), (860, 380, 44, "!")))
    return svg(b, "#d8f0ff", "#d8f0ff")

@art("12_lady_kneels", "Trilly's mother kneels on the terrace in her pale-blue gown with a medicine spoon, begging him gently while he rolls on the floor; the doctor spreads his hands and the footman holds a little tray",
     [[.4, .6], [.7, .5], [.2, .6]], None)
def p12():
    r = R(12); b = f'<rect width="1600" height="900" fill="#d8f0ff"/>' + villa(-60, 640, 1780, 560, True) + f'<rect y="640" width="1600" height="260" fill="#f0e0c0"/><path d="M0 640 H1600" stroke="#c8b088" stroke-width="10"/>'
    b += f'<g transform="translate(900 800) rotate(-84) translate(-900 -800)">' + trilly(900, 800, .78, 1, "open", lh=(-100, -190), rh=(90, -190)) + '</g>'
    b += lady(560, 860, .95, 1, "sad", lh=(110, -150), rh=(130, -100), hold='<rect x="100" y="-120" width="30" height="16" rx="6" fill="#cfe8ff"/>')
    b += doctor(1260, 880, .85, -1, "smile", lh=(-100, -150), rh=(100, -150)) + footman(1450, 890, .78, -1, "sad", lh=(-60, -110), rh=(-70, -130))
    b += f'<g transform="translate(1360 800)"><rect x="-60" y="-4" width="120" height="10" rx="5" fill="#d8d8e0"/><rect x="-14" y="-40" width="28" height="36" rx="8" fill="#ff9acb"/><rect x="-8" y="-52" width="16" height="14" rx="4" fill="#fff"/></g>'
    b += sparkles(r, 8, 300, 1300, 200, 500, "#fff6c0", 12)
    return svg(b, "#d8f0ff", "#d8f0ff")

@art("13_whisper", "Sergey whispers to Grandfather as they stand at the edge of the terrace and watch the commotion; Arto sits between them with his head tilted, and the garden is bright around them",
     [[.3, .55], [.55, .6], [.8, .55]], "leaves")
def p13():
    r = R(13); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(750, 620, 900, 400, True)
    b += f'<rect x="750" y="590" width="900" height="26" fill="#e8d8b8"/><rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>' + cypress(140, 640, 460) + roses(r, 40, 700, 770, 5)
    b += "".join(f'<g transform="translate({x} 590) scale({k})">' + person(0, 0, 1.0, c, hat=None, hair=h, mood="open", lh=(-60, -190), rh=(60, -150)) + '</g>' for x, k, c, h in ((900, .26, "#f48aa8", "#c89a60"), (980, .3, "#34344a", "#aaa"), (1100, .26, "#5a7ad0", "#e0703a"), (1240, .3, "#e8dcc0", "#ffdcbd")))
    b += grandpa(330, 890, 1.05, 1, "open", organ="back", lh=(-60, -150), rh=(70, -70)) + sergey(560, 890, .78, -1, "open", lh=(-40, -80), rh=(-60, -190)) + poodle(740, 895, .8, 1, "sheepish")
    b += f'<text x="520" y="520" font-family="Georgia, serif" font-size="46" font-style="italic" fill="#8a6a9a">psst...</text>'
    return svg(b, *SKY)

@art("14_footman", "The fat old footman, with long grey side-whiskers and his eyes wide, comes rolling down from the terrace with his arms stretched out to shoo the organ-grinder away; Grandfather steps back, holding his organ",
     [[.35, .6], [.65, .58], [.9, .6]], "leaves")
def p14():
    r = R(14); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(-120, 620, 900, 400, True)
    b += f'<rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>' + cypress(1500, 640, 470) + roses(r, 700, 1450, 770, 5)
    b += footman(560, 900, 1.05, 1, "open", lh=(-120, -150), rh=(130, -160)) + grandpa(1110, 900, 1.0, -1, "open", organ="stick", lh=(-60, -90), rh=(60, -110)) + sergey(1360, 900, .7, -1, "sad") + poodle(1480, 905, .65, -1, "sheepish")
    b += f'<text x="660" y="400" font-family="Georgia, serif" font-size="60" font-style="italic" fill="#8a4a2a">March!</text>'
    return svg(b, *SKY)

@art("15_called_back", "The round footman hurries after the players across the garden, bouncing like a rubber ball with his side-whiskers flying, calling them back; Grandfather, Sergey and Arto turn around in surprise",
     [[.3, .62], [.55, .6], [.82, .62]], "leaves")
def p15():
    r = R(15); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(900, 620, 800, 400, True) + cypress(120, 640, 480)
    b += f'<path d="M-100 900 Q500 700 900 760 T1700 760 V900 Z" fill="#f0dcb0"/>' + roses(r, 40, 700, 780, 4)
    b += f'<ellipse cx="560" cy="885" rx="70" ry="14" fill="#000" opacity=".08"/><g transform="translate(0 -40)">' + footman(560, 880, 1.0, -1, "open", lh=(-120, -190), rh=(130, -190)) + '</g>'
    b += "".join(f'<path d="M{x} {y} h-60" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for x, y in ((780, 780), (800, 840)))
    b += grandpa(420, 900, .95, 1, "open", organ="back", lh=(-60, -150), rh=(70, -80)) + sergey(260, 890, .68, 1, "open") + poodle(120, 905, .7, 1, "bark")
    b += f'<text x="620" y="360" font-family="Georgia, serif" font-size="54" font-style="italic" fill="#8a4a2a">Come back!</text>'
    return svg(b, *SKY)

@art("16_audience", "The whole household gathers at the terrace railing to watch the show: Trilly, his mother, the doctor, the gardener with his hose, and the big bearded yard-keeper in a pink shirt with black dots; Grandfather turns the organ in front",
     [[.7, .45], [.5, .62], [.25, .6]], None)
def p16():
    r = R(16); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(620, 600, 980, 420, True)
    b += f'<rect x="620" y="520" width="980" height="22" fill="#fff"/>' + f'<rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>' + cypress(140, 640, 460)
    b += trilly(820, 540, .42, 1, "smile") + lady(960, 545, .46, 1, "smile") + doctor(1100, 548, .48, 1, "smile") + governess(1230, 548, .44, 1, "smile") + footman(1380, 548, .46, 1, "smile")
    b += gardener(500, 830, .72, 1, "smile") + yardkeeper(700, 850, .78, 1, "smile")
    b += grandpa(250, 905, 1.0, 1, "smile", organ="stick", lh=(-60, -90), rh=(70, -110)) + poodle(1000, 900, .7, -1, "sheepish") + sergey(1150, 900, .66, -1, "smile")
    return svg(b, *SKY)

@art("17_acrobat", "Sergey the acrobat in his patched suit performs on his little carpet, juggling bottle, candles and balls and tossing kisses to the audience on the terrace while Grandfather turns the crank",
     [[.5, .45], [.3, .62], [.78, .55]], None)
def p17():
    r = R(17); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(720, 620, 880, 400, True) + cypress(150, 640, 440)
    b += f'<rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>' + carpet(640, 840, 460)
    b += sergey(620, 850, .95, 1, "open", lh=(-70, -210), rh=(80, -210), outfit="leotard")
    b += "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}"/>' for x, y, c in ((520, 380, "#e0364a"), (590, 330, "#ffd36b"), (700, 350, "#4a8fd0"), (760, 410, "#6cbf72")))
    b += f'<path d="M620 340 Q650 280 690 340" fill="#b78cff"/><rect x="630" y="340" width="6" height="40" fill="#4a3326"/>' + f'<g transform="translate(440 330) rotate(20)"><rect x="-10" y="-34" width="20" height="70" rx="8" fill="#4a8a5a"/></g>'
    b += grandpa(1000, 900, .95, -1, "smile", organ="stick", lh=(-60, -90), rh=(-60, -110)) + poodle(250, 900, .75, 1, "happy") + notes(r, 5, 900, 1400, 250, 400)
    b += sparkles(r, 10, 400, 900, 200, 500, "#ffd36b", 18)
    b += "".join(f'<g transform="translate({x} {y}) scale(.34)">' + person(0, 0, 1.0, c, hat=None, hair=h, mood="smile", lh=(-60, -190), rh=(60, -100)) + '</g>' for x, y, c, h in ((1000, 600, "#f48aa8", "#c89a60"), (1120, 604, "#34344a", "#aaa"), (1260, 600, "#e8dcc0", "#ffdcbd")))
    return svg(b, *SKY)

@art("18_arto_tricks", "Arto the poodle stands up on his hind legs and dances for the audience while Grandfather holds a thin whip over his head and Sergey takes over the organ",
     [[.5, .5], [.28, .6], [.78, .6]], None)
def p18():
    r = R(18); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(760, 620, 840, 400, True) + cypress(120, 640, 440)
    b += f'<rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>'
    b += poodle(640, 880, 1.35, 1, "bark", pose="up") + grandpa(300, 900, 1.0, 1, "smile", organ=None, lh=(-60, -90), rh=(130, -200), hold='<path d="M130 -200 L240 -250" stroke="#6a4a2a" stroke-width="7" stroke-linecap="round"/>')
    b += f'<g transform="translate(1000 900)">' + organ_box(80, -100, .95) + '<rect x="76" y="-70" width="10" height="72" fill="#6a4a2a"/>' + '</g>' + sergey(1020, 900, .75, -1, "smile", rh=(-50, -130))
    b += notes(r, 5, 560, 1100, 220, 380) + "".join(f'<path d="M{x} {y} q14 -30 28 0" stroke="#fff" stroke-width="6" fill="none" opacity=".8"/>' for x, y in ((520, 640), (860, 600), (900, 700)))
    return svg(b, *SKY)

@art("19_wants_dog", "A loud scream from the terrace: little Trilly stamps his feet and points at Arto, who has dropped Grandfather's cap and hides behind his master's legs",
     [[.6, .45], [.3, .62], [.85, .55]], None)
def p19():
    r = R(19); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(300, 640, 1300, 420, True)
    b += f'<rect x="300" y="540" width="1300" height="22" fill="#fff"/><rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>' + cypress(120, 640, 440)
    b += trilly(1000, 548, .9, -1, "open", lh=(-80, -200), rh=(100, -200)) + lady(1220, 560, .66, -1, "sad", lh=(-60, -190), rh=(-30, -150)) + doctor(1420, 560, .66, -1, "open")
    b += f'<g transform="translate(440 880) rotate(14)"><path d="M-40 0 Q-38 -40 0 -40 Q38 -40 40 0 Z" fill="#7a6048"/><ellipse cx="0" cy="0" rx="48" ry="9" fill="#7a6048"/></g>'
    b += grandpa(700, 910, 1.0, 1, "open", organ="back", lh=(-60, -150), rh=(70, -150)) + poodle(560, 905, .8, -1, "sad") + sergey(870, 900, .72, -1, "open", lh=(-60, -150), rh=(60, -140))
    b += f'<text x="760" y="320" font-family="Georgia, serif" font-size="64" font-weight="bold" fill="#e0364a">I want the dog!</text>'
    return svg(b, *SKY)

@art("20_bargain", "The lady, the doctor and the footman lean over the railing and offer money for the dog, while Grandfather stands below with his cap in his hand, looking puzzled and Arto sits at his side",
     [[.7, .45], [.4, .6], [.18, .55]], None)
def p20():
    r = R(20); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(560, 640, 1050, 420, True)
    b += f'<rect x="560" y="540" width="1050" height="22" fill="#fff"/><rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>' + cypress(130, 640, 440)
    b += lady(1010, 560, .72, 1, "smile", lh=(-60, -190), rh=(80, -170), hold='<ellipse cx="90" cy="-170" rx="24" ry="14" fill="#f0f0f8" stroke="#ddd" stroke-width="3"/>') + doctor(1210, 566, .72, -1, "smile", lh=(-100, -150), rh=(100, -150)) + trilly(1390, 566, .62, -1, "open") + footman(820, 568, .68, 1, "smile")
    b += grandpa(520, 905, 1.05, 1, "open", organ="back", lh=(-60, -150), rh=(100, -190), hat=False) + poodle(300, 905, .8, 1, "sit" if False else "happy", pose="sit") + sergey(150, 905, .68, 1, "smile")
    b += f'<g transform="translate(500 330)"><path d="M-44 0 Q-40 -46 0 -46 Q40 -46 44 0 Z" fill="#7a6048"/><ellipse cx="0" cy="0" rx="52" ry="10" fill="#7a6048"/></g>' if False else ""
    b += f'<text x="710" y="450" font-family="Georgia, serif" font-size="60" font-weight="bold" fill="#c89030">? ? ?</text>'
    return svg(b, *SKY)

@art("21_not_for_sale", "Grandfather puts his cap back on and stands tall and proud: he does not sell dogs; Sergey and Arto stand close beside him, and the yard-keeper waits in the background",
     [[.45, .5], [.3, .6], [.65, .6]], None)
def p21():
    r = R(21); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + villa(900, 620, 800, 400, True) + cypress(140, 640, 460)
    b += f'<rect x="0" y="780" width="1600" height="120" fill="#f0dcb0"/>' + glow(560, 520, 420, .5)
    b += yardkeeper(1230, 880, .8, -1, "smile") + grandpa(600, 910, 1.2, 1, "smile", organ="back", lh=(-60, -150), rh=(70, -140)) + sergey(380, 900, .85, 1, "smile") + poodle(870, 905, .95, -1, "happy", pose="sit")
    b += f'<text x="360" y="300" font-family="Georgia, serif" font-size="58" font-style="italic" fill="#8a4a2a">Not for sale!</text>' + sparkles(r, 12, 300, 900, 200, 600, "#ffd36b", 16)
    return svg(b, *SKY)

@art("22_uproar", "A hubbub on the terrace: Trilly splashes a glass of water at his governess, the lady holds her head, the doctor hums like a bumblebee, and the yard-keeper starts walking toward the players",
     [[.6, .5], [.3, .6], [.85, .6]], None)
def p22():
    r = R(22); b = f'<rect width="1600" height="900" fill="#d8f0ff"/>' + villa(-60, 660, 1780, 560, True) + f'<rect y="640" width="1600" height="260" fill="#f0e0c0"/><path d="M0 640 H1600" stroke="#c8b088" stroke-width="10"/>'
    b += trilly(780, 860, .85, 1, "open", lh=(-90, -190), rh=(110, -150)) + governess(1010, 880, .8, -1, "sad") + lady(300, 880, .8, 1, "sad", lh=(-30, -220), rh=(30, -230)) + doctor(1230, 900, .8, -1, "open") + footman(540, 900, .78, 1, "sad")
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#8fd0f4" opacity=".8"/>' for x, y, k in ((880, 720, 12), (920, 700, 9), (940, 740, 8), (960, 690, 7)))
    b += yardkeeper(1470, 910, .8, -1, "smile") + notes(r, 4, 700, 1100, 200, 350, "#b04a3a")
    b += "".join(f'<path d="M{x} {y} l16 -24 l16 24" stroke="#e0364a" stroke-width="5" fill="none" opacity=".6"/>' for x, y in ((600, 470), (700, 430), (1090, 460), (1190, 430)))
    return svg(b, "#d8f0ff", "#d8f0ff")

@art("23_chased_out", "The players hurry out through the garden toward the gate, Arto running in front with his tail between his legs, while the big yard-keeper walks behind them, shooing them along",
     [[.5, .6], [.25, .62], [.8, .55]], "leaves")
def p23():
    r = R(23); b = coast(r, 300, 100) + hills(430, "#8cd078", "#74c070", "#b8e8a0") + cypress(120, 640, 440) + cypress(1500, 640, 440) + f'<path d="M-100 900 Q500 720 900 760 T1700 760 V900 Z" fill="#f0dcb0"/>' + roses(r, 40, 1560, 770, 8) + iron_gate(1330, 790, 380, 330)
    b += poodle(960, 890, .8, 1, "sheepish") + sergey(700, 900, .74, 1, "sad") + grandpa(500, 910, 1.0, 1, "open", organ="back", lh=(-60, -110), rh=(70, -90)) + yardkeeper(180, 915, .95, 1, "smile", rh=(120, -130))
    b += "".join(f'<path d="M{x} {y} h-70" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for x, y in ((880, 780), (840, 840)))
    return svg(b, *SKY)

@art("24_laughing_walk", "Out on the road in the sunshine Grandfather and Sergey look at each other and burst out laughing; Arto trots between them wagging his fluffy tail",
     [[.5, .55], [.25, .6], [.78, .6]], "leaves")
def p24():
    r = R(24); b = coast(r, 390, 160) + grass(540) + olive(150, 680, 400) + olive(1450, 660, 360) + road(790) + flowers(r, 14, 20, 1580, 800, 890, ("#ffd36b", "#fff", "#ff9c8c"))
    b += grandpa(420, 880, 1.05, 1, "open", organ="back", lh=(-60, -80), rh=(70, -110)) + poodle(830, 890, .85, 1, "happy") + sergey(1090, 890, .8, -1, "open", lh=(-60, -150), rh=(60, -100))
    b += f'<text x="640" y="390" font-family="Georgia, serif" font-size="56" font-style="italic" fill="#c87a2a">Ha-ha-ha!</text>' + sparkles(r, 10, 300, 1300, 200, 500, "#fff6c0", 14)
    return svg(b, *SKY)

@art("25_shore", "A quiet pebble beach: the sea splashes softly on smooth round stones, dolphins roll in the water far out, and little pink-sailed fishing boats stand still on the horizon; the troupe comes down the sandy path",
     [[.5, .5], [.25, .7], [.8, .45]], None)
def p25():
    r = R(25); b = sun(1300, 150, 80) + cloud(300, 150, 1.1) + mountains(360) + sea_band(360, 700) + f'<path d="M0 700 Q400 640 800 690 T1600 680 V900 H0 Z" fill="#e8dcc0"/>'
    b += "".join(f'<path d="M{x} {y} q30 -50 70 -10 q-20 24 -70 10 Z" fill="#4a8ac8"/><path d="M{x+10} {y-24} l14 -20" stroke="#4a8ac8" stroke-width="6"/>' for x, y in ((700, 520), (1000, 600), (860, 570)))
    b += "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(730,880)}" rx="{r.randint(24,46)}" ry="{r.randint(12,22)}" fill="{r.choice(["#d8d0c0","#c8c0b0","#e8e0d0","#bcb0a0"])}"/>' for _ in range(36))
    b += f'<path d="M-100 700 Q150 520 360 480 L520 520 Q320 620 200 900 H-100 Z" fill="#c8a870"/><path d="M-100 800 Q150 600 360 560" stroke="#a88850" stroke-width="5" fill="none" opacity=".4"/>' + olive(110, 560, 300)
    b += grandpa(560, 860, .95, 1, "smile", organ="back") + sergey(780, 870, .7, 1, "smile") + poodle(980, 880, .8, 1, "happy")
    return svg(b, *SKY)

@art("26_swim", "Sergey splashes in the sea, turning a somersault in the foam, while Grandfather wades in up to his knees with a happy groan and Arto barks anxiously on the beach",
     [[.55, .55], [.3, .7], [.82, .75]], None)
def p26():
    r = R(26); b = sun(1380, 140, 70) + cloud(500, 130, 1.0) + mountains(330) + sea_band(330, 900, "#4fb0ea", "#a0e0f8", boats=False)
    b += f'<path d="M-100 780 Q500 700 900 740 T1700 720 V900 H-100 Z" fill="#e8dcc0"/>' + "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(800,885)}" rx="{r.randint(20,36)}" ry="{r.randint(10,16)}" fill="{r.choice(["#d8d0c0","#c8c0b0","#e8e0d0"])}"/>' for _ in range(20))
    b += f'<g transform="translate(980 520) rotate(-160)">' + sergey(0, 0, .85, 1, "open", lh=(-70, -130), rh=(70, -130), outfit="bare") + '</g>'
    b += "".join(f'<path d="M{x} {y} q30 -40 60 0 q-30 -12 -60 0" fill="#fff" opacity=".9"/>' for x, y in ((860, 560), (1060, 540), (960, 600), (1100, 620), (880, 520)))
    b += grandpa(450, 700, .75, 1, "open", organ=None, bald=True, lh=(-60, -130), rh=(60, -90)) + f'<ellipse cx="450" cy="716" rx="120" ry="22" fill="#9fdcf8" opacity=".8"/>'
    b += poodle(250, 880, .9, 1, "bark") + f'<g transform="translate(120 860)"><rect x="0" y="-70" width="76" height="64" rx="6" fill="#d49a4a"/><rect x="90" y="-40" width="60" height="38" rx="6" fill="#c0aa80"/></g>'
    b += f'<text x="660" y="340" font-family="Georgia, serif" font-size="56" font-style="italic" fill="#fff">Whoo-oosh!</text>'
    return svg(b, *SKY)

@art("27_arto_shakes", "Sergey has thrown Arto into the sea and the wet poodle scrambles out and shakes himself, sending a cloud of sparkling drops all over Grandfather and Sergey, who laugh",
     [[.5, .55], [.25, .7], [.8, .6]], None)
def p27():
    r = R(27); b = sun(1380, 140, 70) + cloud(500, 130, 1.0) + mountains(340) + sea_band(340, 620, boats=False) + f'<path d="M-100 700 Q500 620 900 670 T1700 650 V900 H-100 Z" fill="#e8dcc0"/>'
    b += "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(760,885)}" rx="{r.randint(20,36)}" ry="{r.randint(10,16)}" fill="{r.choice(["#d8d0c0","#c8c0b0","#e8e0d0"])}"/>' for _ in range(20))
    b += poodle(800, 850, 1.2, 1, "pant", wet=True) + "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#bfe9ff" stroke="#fff" stroke-width="2"/>' for x, y, k in ((620, 600, 10), (560, 680, 8), (1100, 560, 12), (1200, 640, 9), (1000, 480, 8), (700, 500, 7), (1280, 720, 10), (480, 760, 9)))
    b += grandpa(280, 880, .95, 1, "open", organ=None, bald=True, coat="#e8d8b0", lh=(-70, -190), rh=(70, -190)) + sergey(1330, 880, .8, -1, "open", outfit="bare", lh=(-80, -190), rh=(60, -160))
    return svg(b, *SKY)

@art("28_yk_comes", "A big figure in a pink shirt with black dots hurries down the sandy path toward the beach, waving both arms; Grandfather and Sergey look up from the pebbles with puzzled faces, and Arto looks too",
     [[.7, .35], [.4, .7], [.2, .65]], None)
def p28():
    r = R(28); b = sun(1380, 140, 70) + cloud(400, 130, 1.0) + mountains(330) + sea_band(330, 640, boats=False) + f'<path d="M-100 700 Q500 640 900 690 T1700 670 V900 H-100 Z" fill="#e8dcc0"/>'
    b += f'<path d="M1700 80 Q1400 300 1200 500 L1380 560 Q1500 400 1700 330 Z" fill="#c8a870"/><path d="M1700 80 Q1400 300 1200 500" stroke="#a88850" stroke-width="5" fill="none"/>' + olive(1480, 330, 240)
    b += yardkeeper(1280, 560, .5, 1, "open", lh=(-120, -190), rh=(120, -190)) + "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(760,885)}" rx="{r.randint(20,36)}" ry="{r.randint(10,16)}" fill="{r.choice(["#d8d0c0","#c8c0b0","#e8e0d0"])}"/>' for _ in range(20))
    b += grandpa(480, 890, 1.0, 1, "open", organ=None, coat="#8a7a58", lh=(-60, -150), rh=(100, -190)) + sergey(780, 890, .76, 1, "open", lh=(-40, -150), rh=(60, -100)) + poodle(1000, 900, .85, 1, "bark") + f'<g transform="translate(150 880)"><rect x="0" y="-60" width="70" height="60" rx="6" fill="#d49a4a"/></g>'
    b += organ_box(300, 880, 1.1)
    b += f'<text x="1000" y="360" font-family="Georgia, serif" font-size="54" font-style="italic" fill="#8a4a2a">Oh-ho-ho!</text>'
    return svg(b, *SKY)

