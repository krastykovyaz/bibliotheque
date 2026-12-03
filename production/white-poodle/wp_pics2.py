"""White Poodle pictures 29-52 (the shore talk, the lost dog, the night in the garden, the happy end) and the covers."""
from wp_kit import *

def beach_bg(r, sunx=1380):
    b = sun(sunx, 140, 70) + cloud(400, 130, 1.0) + mountains(330) + sea_band(330, 640, boats=True) + f'<path d="M-100 700 Q500 640 900 690 T1700 670 V900 H-100 Z" fill="#e8dcc0"/>'
    b += "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(760,885)}" rx="{r.randint(20,36)}" ry="{r.randint(10,16)}" fill="{r.choice(["#d8d0c0","#c8c0b0","#e8e0d0"])}"/>' for _ in range(20))
    return b

def oaks(r):
    return "".join(tree(x, y, h, "#4a9a58", trunk="#7a5a3a") for x, y, h in ((140, 700, 560), (1480, 700, 540), (820, 640, 360), (1180, 660, 330)))

def spring(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="170" ry="40" fill="#d8d0c0"/><ellipse cx="0" cy="-4" rx="150" ry="30" fill="#8fd6f5"/>'
            f'<path d="M-60 -2 q30 -12 60 0" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/><path d="M-120 -90 q20 60 60 80" stroke="#bfe9ff" stroke-width="12" fill="none" opacity=".8" stroke-linecap="round"/>'
            f'<path d="M150 6 Q300 30 420 20" stroke="#8fd6f5" stroke-width="22" fill="none" stroke-linecap="round"/></g>')

def night_sky(r, moonx=1300):
    return moon(moonx, 150, 74) + stars(r, 60, 360)

# ============================================================================================================================ IV
@art("29_shore_talk", "On the beach the big yard-keeper sits on the stones right beside Grandfather and talks and talks, poking the air with his fingers, while Grandfather calmly ties the belt of his trousers; Sergey frowns and Arto listens",
     [[.5, .62], [.3, .68], [.75, .65]], None)
def p29():
    r = R(29); b = beach_bg(r)
    b += f'<ellipse cx="640" cy="820" rx="260" ry="46" fill="#c8c0b0"/><ellipse cx="640" cy="790" rx="230" ry="46" fill="#d8d0c0"/>'
    b += yardkeeper(560, 800, .95, 1, "open", lh=(100, -120), rh=(130, -190)) + grandpa(790, 830, .95, -1, "smile", organ=None, coat="#8a7a58", lh=(-30, -100), rh=(40, -80))
    b += sergey(1100, 880, .8, -1, "sad", lh=(-60, -110), rh=(50, -110)) + poodle(1320, 890, .85, -1, "happy") + organ_box(230, 880, 1.1)
    b += f'<text x="360" y="480" font-family="Georgia, serif" font-size="54" font-style="italic" fill="#8a4a2a">Three hundred roubles!</text>'
    return svg(b, *SKY)

@art("30_sausage", "The yard-keeper pulls a piece of sausage out of his pocket and tosses it; Arto leaps up and catches it in the air, wagging his tail, while Grandfather listens with folded arms",
     [[.55, .55], [.3, .65], [.8, .6]], None)
def p30():
    r = R(30); b = beach_bg(r)
    b += yardkeeper(330, 890, 1.0, 1, "smile", lh=(-60, -90), rh=(160, -200)) + sausage(780, 520, 1.2, -18) + poodle(960, 880, 1.15, 1, "bark", pose="sit", tilt=-8)
    b += grandpa(1340, 900, .95, -1, "open", organ=None, lh=(-60, -120), rh=(10, -120)) + sparkles(r, 8, 700, 1100, 400, 700, "#fff6c0", 14)
    return svg(b, *SKY)

@art("31_friend", "Grandfather stands as tall as his bent back allows and asks the yard-keeper for how much he would sell his dearest friend; above him in a bubble shines the moon; the yard-keeper scratches his head, embarrassed",
     [[.35, .5], [.7, .6], [.5, .25]], None)
def p31():
    r = R(31); b = beach_bg(r)
    b += bubble(560, 230, 420, 220, (-30, 90)) + f'<circle cx="560" cy="226" r="70" fill="#fff6c8"/><circle cx="582" cy="204" r="12" fill="#f2e6a8"/><circle cx="534" cy="250" r="9" fill="#f2e6a8"/>' + sparkles(r, 6, 440, 700, 150, 300, "#ffd36b", 14)
    b += grandpa(500, 890, 1.3, 1, "smile", organ=None, coat="#7a8a58", lh=(-60, -140), rh=(110, -220)) + yardkeeper(1020, 890, 1.0, -1, "sad", lh=(-60, -80), rh=(-20, -280)) + sergey(1260, 890, .8, -1, "smile") + poodle(1430, 900, .8, -1, "happy", pose="sit")
    return svg(b, *SKY)

@art("32_yk_thinks", "The troupe trudges back up the road in the afternoon sun and Sergey looks over his shoulder: far below, the big yard-keeper stands thoughtfully scratching his head, a little sausage drawn in his thought",
     [[.25, .65], [.55, .5], [.85, .6]], None)
def p32():
    r = R(32); b = coast(r, 400, 170, sunx=1380) + grass(560) + olive(1450, 640, 380) + f'<path d="M-100 780 Q500 700 900 740 T1700 700 V900 H-100 Z" fill="#f0d8a0"/>'
    b += f'<path d="M1000 640 q200 -40 500 20" stroke="#e8dcc0" stroke-width="40" fill="none"/>' + yardkeeper(1180, 640, .5, -1, "sad", lh=(-60, -80), rh=(-30, -280)) + bubble(1320, 420, 180, 110, (-60, 70)) + sausage(1320, 420, .8, -10)
    b += grandpa(300, 890, 1.0, 1, "sad", organ="back", lh=(-60, -80), rh=(70, -80)) + sergey(610, 890, .75, 1, "sad") + poodle(850, 895, .85, 1, "happy")
    return svg(b, *SKY)

# ============================================================================================================================ V
@art("33_lunch", "Lunch at a cool spring under crooked oaks: Grandfather breaks the loaf in three, and the three friends eat bread, red tomatoes and cheese by the stream; Arto holds his piece of bread under his paws",
     [[.5, .62], [.25, .62], [.8, .65]], "leaves")
def p33():
    r = R(33); b = f'<rect width="1600" height="900" fill="#cfeedc"/>' + mountains(380) + hills(560, "#7cc872", "#5aab6a", "#a8d8a0") + oaks(r) + spring(1100, 800, .9)
    b += f'<path d="M0 760 Q600 700 1100 740 T1700 720 V900 H0 Z" fill="#8cd078" opacity=".7"/>' + flowers(r, 14, 20, 1580, 800, 890)
    b += f'<rect x="360" y="800" width="560" height="26" rx="10" fill="#fff6e8" stroke="#e0d0b8" stroke-width="4"/>' + "".join(tomato(x, 786) for x in (450, 520, 760, 820)) + f'<ellipse cx="640" cy="788" rx="40" ry="18" fill="#f2d680"/><rect x="560" y="740" width="30" height="50" rx="8" fill="#6a8a3a"/>'
    b += grandpa(260, 880, 1.0, 1, "smile", organ=None, lh=(-50, -80), rh=(120, -90)) + sergey(1000, 890, .78, -1, "smile", rh=(-80, -90)) + poodle(760, 890, .85, 1, "happy", pose="sit") + organ_box(150, 890, 1.2)
    b += sparkles(r, 10, 200, 1400, 150, 450, "#fff6c0", 14)
    return svg(b, "#cfeedc", "#cfeedc")

@art("34_nap", "After lunch Grandfather and Sergey lie asleep on the grass in the shade of the oaks, jackets under their heads; in a dream bubble a boy in pink and gold tights takes a bow in a great circus; Arto, far off, is trotting away with a backward glance",
     [[.5, .35], [.3, .7], [.85, .62]], "leaves")
def p34():
    r = R(34); b = f'<rect width="1600" height="900" fill="#cfeedc"/>' + mountains(420) + hills(580, "#7cc872", "#5aab6a", "#a8d8a0") + oaks(r)
    b += f'<ellipse cx="740" cy="280" rx="520" ry="230" fill="#fff" opacity=".95"/><circle cx="520" cy="470" r="22" fill="#fff"/><circle cx="470" cy="520" r="13" fill="#fff"/>'
    b += f'<path d="M520 400 L740 110 L960 400 Z" fill="#e0364a"/><path d="M520 400 H960" stroke="#fff" stroke-width="10"/><circle cx="740" cy="110" r="14" fill="#ffd36b"/>' + "".join(f'<circle cx="{x}" cy="150" r="9" fill="#ffd36b"/>' for x in (650, 740, 830)) + f'<path d="M700 400 V320 H780 V400 Z" fill="#a8234a"/>'
    b += f'<g transform="translate(980 330) scale(.4)">' + person(0, 0, 1.0, "#ff8fc0", "#ff8fc0", hat=None, hair="#4a3326", mood="smile", lh=(-110, -220), rh=(110, -220)) + '</g>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#ffd36b"/>' for x, y in ((620, 250), (660, 210), (860, 230), (900, 270)))
    b += f'<g transform="translate(420 840) rotate(90) translate(-420 -840)">' + grandpa(420, 840, .9, 1, "sleep", organ=None, lh=(-30, -90), rh=(30, -90)) + '</g>'
    b += f'<g transform="translate(980 850) rotate(-90) translate(-980 -850)">' + sergey(980, 850, .75, 1, "sleep", lh=(-30, -90), rh=(30, -90)) + '</g>'
    b += f'<text x="540" y="640" font-family="Georgia, serif" font-size="46" font-style="italic" fill="#8a6a9a">Z z z</text>' + spring(1260, 780, .7)
    b += poodle(1450, 760, .6, -1, "happy") + organ_box(150, 890, 1.0)
    return svg(b, "#cfeedc", "#cfeedc")

@art("35_search", "Sergey runs up and down the stream bank and the white road, cupping his hands and whistling for Arto; the road is long and bright and empty, and Grandfather hurries after him with small, worried steps",
     [[.3, .6], [.6, .55], [.88, .55]], "leaves")
def p35():
    r = R(35); b = coast(r, 400, 150) + grass(540) + olive(130, 640, 380) + olive(1480, 620, 330) + f'<path d="M500 900 Q800 760 1000 640 T1250 470 L1300 470 Q1100 640 1000 700 T700 900 Z" fill="#f4e8c8"/><path d="M880 900 L1100 640 L1270 470" stroke="#fff" stroke-width="6" fill="none" opacity=".4"/>'
    b += f'<path d="M0 820 H640 V850 H0 Z" fill="#a8683a"/><rect x="40" y="850" width="20" height="50" fill="#8a5a3a"/><rect x="560" y="850" width="20" height="50" fill="#8a5a3a"/>' + f'<path d="M0 880 Q300 860 640 880" stroke="#8fd6f5" stroke-width="30" fill="none" opacity=".7"/>'
    b += sergey(300, 820, .95, 1, "open", lh=(-20, -230), rh=(20, -230)) + grandpa(1140, 640, .55, -1, "open", organ=None, lh=(-60, -150), rh=(60, -150))
    b += f'<text x="360" y="470" font-family="Georgia, serif" font-size="60" font-style="italic" fill="#c87a2a">Ar-to-o-o!</text>' + notes(r, 3, 400, 800, 480, 620, "#c87a2a")
    return svg(b, *SKY)

@art("36_sausage_clue", "Grandfather crouches in the white dust of the road and points with a shaking hand at a half-eaten end of sausage and a trail of paw prints; Sergey stands over him with a hard, angry look",
     [[.45, .75], [.3, .6], [.78, .6]], None)
def p36():
    r = R(36); b = coast(r, 400, 150) + grass(540) + olive(150, 640, 380) + cypress(1480, 640, 400) + f'<path d="M-100 700 Q500 630 900 680 T1700 650 V900 H-100 Z" fill="#f4e8c8"/>'
    b += sausage(560, 810, 1.1, -8) + paws(640, 800, 6, 1.0) + f'<g transform="translate(340 880) rotate(-10)">' + "" + '</g>'
    b += grandpa(330, 900, 1.0, 1, "sad", organ="back", lh=(100, -60), rh=(150, -30)) + sergey(1180, 900, .85, -1, "cross", lh=(-60, -110), rh=(60, -110))
    return svg(b, *SKY)

@art("37_passport", "Grandfather sits by the road and whispers his secret to Sergey: his passport belongs to someone else; a small thought bubble shows a little book with a stamp and a question mark; Sergey listens, sad and loyal",
     [[.4, .6], [.55, .25], [.8, .6]], None)
def p37():
    r = R(37); b = coast(r, 420, 150) + grass(560) + olive(1450, 640, 380) + road(790)
    b += bubble(520, 250, 420, 230, (-60, 130)) + f'<g transform="translate(520 250)"><rect x="-80" y="-76" width="160" height="150" rx="12" fill="#3a6ab8"/><rect x="-66" y="-62" width="132" height="122" rx="8" fill="none" stroke="#ffd36b" stroke-width="4"/><circle cx="0" cy="-14" r="26" fill="#ffd36b"/><text x="0" y="46" text-anchor="middle" font-family="Georgia, serif" font-size="26" fill="#ffd36b">PASSPORT</text></g><text x="640" y="190" font-family="Georgia, serif" font-size="90" font-weight="bold" fill="#e0364a">?</text>'
    b += grandpa(400, 890, 1.05, 1, "sad", organ="back", lh=(-30, -110), rh=(100, -130)) + sergey(900, 890, .85, -1, "sad", lh=(-60, -100), rh=(60, -100))
    b += organ_box(1220, 890, 1.0) + "".join(f'<path d="M{x} {y} q20 -20 40 0" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>' for x, y in ((620, 560), (720, 590)))
    return svg(b, *SKY)

@art("38_gate_dusk", "At dusk the two of them stand sadly in front of the tightly shut iron gate of Villa Friendship, hoping to see Arto or hear his bark; the garden behind the gate is quiet and the cypresses stand dark and still against a pink sky",
     [[.5, .5], [.25, .7], [.75, .65]], None)
def p38():
    r = R(38); b = f'<rect width="1600" height="900" fill="url(#sky)"/>' + sun(1300, 520, 60) + mountains(480) + sea_band(480, 620, "#e88aa0", "#f4b8b0", boats=False) + hills(620, "#8cb878", "#6aa068", "#a8c890") + cypress(220, 620, 560) + cypress(1380, 620, 560) + cypress(380, 620, 440) + cypress(1230, 620, 440)
    b += road(850) + iron_gate(800, 820, 600, 440) + grandpa(380, 910, 1.0, 1, "sad", organ="back", lh=(-60, -80), rh=(70, -80)) + sergey(1220, 910, .8, -1, "cross", lh=(-60, -110), rh=(60, -80))
    b += f'<g transform="translate(1030 790)"></g>'
    return svg(b, "#ffb88a", "#ffe0b8")

# ============================================================================================================================ VI
@art("39_coffeehouse", "Night in the Turkish coffee house “Yildiz” (it means “star”): workmen, stonecutters and wanderers sleep in rows on the benches and the floor in pale moonlight; Sergey tiptoes out in his acrobat suit while the sleepy owner Ibrahim holds the door",
     [[.3, .62], [.62, .55], [.88, .6]], "flicker")
def p39():
    r = R(39); b = f'<rect width="1600" height="900" fill="#3a3f7a"/><rect y="640" width="1600" height="260" fill="#6a5a7a"/><path d="M0 640 H1600" stroke="#4a3a5a" stroke-width="10"/>' + stars(r, 0)
    b += "".join(f'<path d="M{x} 0 V640" stroke="#2c3066" stroke-width="3" opacity=".5"/>' for x in range(0, 1600, 160))
    for x in (260, 800):
        b += f'<rect x="{x}" y="120" width="360" height="400" rx="190" fill="#1e2a5e" stroke="#c8864a" stroke-width="14"/><path d="M{x+180} 120 V520 M{x} 330 H{x+360}" stroke="#c8864a" stroke-width="10"/>' + moon(x + 180, 220, 50)
        b += f'<path d="M{x+40} 640 L{x+360} 900 L{x+720} 900 L{x+360} 640 Z" fill="#c8d0ff" opacity=".13"/>'
    for i, (x, c) in enumerate(((220, "#d8643a"), (520, "#4a8aa0"), (840, "#6a9a5a"), (1120, "#b8a050"))):
        b += f'<g transform="translate({x} 740) rotate(88) translate({-x} -740)">' + person(x, 740, .62, c, hat=("cap" if i % 2 else None), hat_col="#7a6048", hair="#3a2a2a", mood="sleep", lh=(-30, -90), rh=(30, -90)) + '</g>'
    b += f'<g transform="translate(1320 880) rotate(92) translate(-1320 -880)">' + grandpa(1320, 880, .85, 1, "sleep", organ=None, lh=(-30, -90), rh=(30, -90)) + '</g>' + organ_box(1180, 880, 1.0)
    b += ibrahim(560, 900, .9, 1, "open", lh=(-40, -90), rh=(60, -190)) + sergey(380, 900, .78, 1, "smile", outfit="leotard", lh=(-30, -90), rh=(40, -110))
    b += f'<text x="640" y="500" font-family="Georgia, serif" font-size="40" font-style="italic" fill="#c8d0ff">Zzz</text>' + sparkles(r, 6, 100, 1500, 60, 300, "#fff6c0", 10)
    return svg(b, "#3a3f7a", "#3a3f7a")

@art("40_night_road", "A silvery night: Sergey runs along the white road under the big moon, his own short shadow running ahead; the sea shines with a silver path, Mount Ai-Petri stands like a cut-out of silver paper, and a little bird in the bush sings, “I'm sleeping”",
     [[.25, .65], [.55, .6], [.8, .5]], None)
def p40():
    r = R(40); b = night_sky(r, 1180) + ai_petri(760, 560, 1.7, True) + sea_band(540, 700, night=True)
    b += f'<path d="M1050 540 L1130 700 L1000 700 Z" fill="#fff6c8" opacity=".35"/>' + hills(640, "#2e5a6a", "#27506a", "#3a6a7a") + cypress(160, 700, 460, "#1f4a4a") + cypress(1450, 690, 420, "#1f4a4a") + bush(1250, 780, 1.1, "#27606a") + bush(430, 780, .9, "#27606a")
    b += f'<path d="M-100 880 Q500 760 900 800 T1700 760 V900 H-100 Z" fill="#aab0e0"/><path d="M-100 900 Q500 800 900 830 T1700 800" stroke="#fff" stroke-width="5" fill="none" opacity=".3"/>'
    b += bubble(1250, 640, 190, 80, (-20, 40)) + f'<text x="1250" y="652" text-anchor="middle" font-family="Georgia, serif" font-size="30" font-style="italic" fill="#6a5a9a">I\'m sleeping...</text><circle cx="1270" cy="760" r="20" fill="#ffd36b"/><circle cx="1284" cy="754" r="3" fill="#2a2a3a"/><path d="M1288 760 l12 4 l-12 4z" fill="#e8843a"/>'
    b += f'<ellipse cx="520" cy="860" rx="60" ry="9" fill="#2a2a5a" opacity=".5"/>' + sergey(540, 850, .85, 1, "open", outfit="leotard", lh=(-60, -110), rh=(50, -50))
    return svg(b, *NIGHT)

@art("41_gate_night", "Sergey stands before the tall iron lace gate at night; the water under the wooden bridge is dark, wisteria curls around the gate, and moonlight lies on it in soft glowing patches; he whispers that he will climb it anyway",
     [[.5, .45], [.2, .7], [.8, .7]], None)
def p41():
    r = R(41); b = night_sky(r, 1280) + hills(560, "#2e5a6a", "#27506a", "#3a6a7a") + cypress(160, 640, 600, "#1f4a4a") + cypress(1450, 640, 600, "#1f4a4a")
    b += f'<rect x="0" y="780" width="1600" height="120" fill="#4a5a8a"/><path d="M0 800 H400 V830 H0 Z" fill="#8a6a4a"/><path d="M0 860 Q200 840 400 860" stroke="#3a6ab8" stroke-width="30" fill="none"/>' + iron_gate(800, 790, 600, 480, "#2a2a3a", night=True)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#b78cff" opacity=".8"/>' for x, y, k in ((560, 330, 14), (610, 380, 12), (1030, 340, 14), (990, 400, 12), (700, 300, 11))) + "".join(f'<path d="M{x} 270 Q{x+30} 360 {x} 440" stroke="#7a9a6a" stroke-width="5" fill="none"/>' for x in (560, 610, 1030))
    b += sergey(420, 890, .9, 1, "smile", outfit="leotard", lh=(-60, -110), rh=(90, -190)) + f'<text x="260" y="560" font-family="Georgia, serif" font-size="46" font-style="italic" fill="#c8d0ff">I will climb!</text>'
    return svg(b, *NIGHT)

@art("42_climb", "High on the stone arch above the gate, Sergey hangs on by his fingertips with his legs dangling on the garden side, feeling for a foothold in the moonlight; the garden below is dark and quiet",
     [[.5, .4], [.35, .6], [.7, .65]], None)
def p42():
    r = R(42); b = night_sky(r, 1300) + hills(620, "#2e5a6a", "#27506a", "#3a6a7a") + cypress(150, 700, 600, "#1f4a4a") + cypress(1450, 700, 600, "#1f4a4a")
    b += f'<rect x="0" y="700" width="1600" height="200" fill="#34506a"/><rect x="380" y="430" width="840" height="60" rx="12" fill="#d8dcf4"/><rect x="380" y="430" width="90" height="470" fill="#d8dcf4"/><rect x="1130" y="430" width="90" height="470" fill="#d8dcf4"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffd36b" opacity=".8"/>' for x, y in ((600, 600), (900, 640), (760, 700), (1000, 560)))
    b += f'<g transform="translate(800 490)">' + person(0, 0, .8, "#cdbfae", SKIN, hat=None, hair="#4a3326", mood="open", lh=(-50, -280), rh=(50, -280)) + '</g>' + f'<rect x="560" y="470" width="480" height="30" rx="10" fill="#d8dcf4"/>'
    b += f'<text x="1010" y="690" font-family="Georgia, serif" font-size="42" font-style="italic" fill="#c8d0ff">where is the ledge?</text>'
    return svg(b, *NIGHT)

@art("43_night_garden", "A garden at night, fairy-tale beautiful: flowers lean together and whisper, slim cypresses nod their sharp tops, fireflies glow, and a tired little bird on a bush keeps saying “I'm sleeping”; Sergey stands small on the gravel",
     [[.5, .6], [.25, .55], [.78, .5]], None)
def p43():
    r = R(43); b = night_sky(r, 1280) + hills(560, "#2e5a6a", "#27506a", "#3a6a7a") + "".join(cypress(x, 700, h, "#1f4a4a") for x, h in ((140, 620), (360, 500), (1240, 520), (1460, 640)))
    b += f'<path d="M-100 900 Q500 780 900 800 T1700 770 V900 Z" fill="#aab0e0" opacity=".85"/>'
    for x in range(120, 1500, 150):
        b += f'<g transform="translate({x} 840) rotate({r.choice([-12,12,-8,8])})"><path d="M0 0 V-80" stroke="#4a8a6a" stroke-width="6"/><circle cx="0" cy="-90" r="22" fill="{r.choice(["#ff9acb","#ffd36b","#b78cff","#fff"])}"/><circle cx="-6" cy="-94" r="3" fill="#4a3326"/><circle cx="6" cy="-94" r="3" fill="#4a3326"/><path d="M-6 -82 q6 6 12 0" stroke="#4a3326" stroke-width="2.5" fill="none"/></g>'
    b += "".join(f'<circle cx="{r.randint(100,1500)}" cy="{r.randint(420,780)}" r="{r.choice([5,6,8])}" fill="#fff6a0"/>' + glow(r.randint(100, 1500), r.randint(420, 780), 18, .6) for _ in range(14))
    b += bush(1130, 790, 1.0, "#27606a") + bubble(1160, 590, 180, 70, (-20, 60)) + f'<text x="1160" y="600" text-anchor="middle" font-family="Georgia, serif" font-size="28" font-style="italic" fill="#6a5a9a">I\'m sleeping...</text><circle cx="1150" cy="716" r="18" fill="#ffd36b"/><circle cx="1162" cy="710" r="3" fill="#2a2a3a"/>'
    b += sergey(640, 890, .85, 1, "open", outfit="leotard", lh=(-60, -100), rh=(60, -80)) + sparkles(r, 10, 100, 1500, 100, 500, "#fff6c0", 12)
    return svg(b, *NIGHT)

@art("44_dark_house", "The big sleeping villa at night with all its windows dark; Sergey, very small in front of it, wonders where to look for Arto; the moon shines on the roof and the front door",
     [[.5, .5], [.3, .75], [.75, .3]], None)
def p44():
    r = R(44); b = night_sky(r, 1300) + hills(620, "#2e5a6a", "#27506a", "#3a6a7a") + villa(250, 800, 1100, 520, False, True) + cypress(120, 800, 600, "#1f4a4a") + cypress(1480, 800, 600, "#1f4a4a")
    b += f'<rect x="0" y="780" width="1600" height="120" fill="#aab0e0" opacity=".9"/>' + "".join(f'<path d="M{x} 520 V590 M{x-30} 555 H{x+30}" stroke="#fff6c8" stroke-width="3" opacity=".5"/>' for x in (480, 1120))
    b += sergey(800, 900, .7, 1, "open", outfit="leotard", lh=(-60, -100), rh=(50, -90)) + f'<text x="840" y="560" font-family="Georgia, serif" font-size="70" font-weight="bold" fill="#c8d0ff">?</text>'
    return svg(b, *NIGHT)

@art("45_cellar", "Behind the villa Sergey presses his face to a small square vent of a stone cellar and whistles softly; from inside a fluffy white nose and a paw peep out and a happy, tearful bark echoes round the moonlit garden",
     [[.55, .6], [.3, .6], [.8, .5]], None)
def p45():
    r = R(45); b = night_sky(r, 1250) + hills(600, "#2e5a6a", "#27506a", "#3a6a7a") + cypress(1500, 760, 560, "#1f4a4a")
    b += f'<rect x="0" y="560" width="1600" height="340" fill="#5a5a7a"/><rect x="220" y="540" width="900" height="360" rx="12" fill="#8a8aaa"/>' + "".join(f'<path d="M220 {y} H1120" stroke="#7a7a9a" stroke-width="4"/>' for y in (620, 700, 780, 860))
    for x in (380, 640, 900):
        b += f'<rect x="{x}" y="720" width="90" height="70" rx="6" fill="#1a1a3a"/>'
    b += f'<ellipse cx="685" cy="760" rx="34" ry="28" fill="#fffaf0"/><ellipse cx="685" cy="778" rx="12" ry="9" fill="#3a2a2a"/><circle cx="672" cy="750" r="5" fill="#2a2a3a"/><circle cx="700" cy="750" r="5" fill="#2a2a3a"/>' + f'<ellipse cx="660" cy="790" rx="16" ry="10" fill="#fffaf0"/>'
    b += "".join(f'<path d="M{x} {y} q30 -30 60 0" stroke="#fff6c8" stroke-width="6" fill="none" opacity=".85" stroke-linecap="round"/>' for x, y in ((760, 690), (800, 650), (840, 700)))
    b += f'<text x="780" y="620" font-family="Georgia, serif" font-size="44" font-weight="bold" fill="#fff6c8">Woof!</text>'
    b += sergey(1180, 900, 1.0, -1, "open", outfit="leotard", lh=(-120, -140), rh=(-80, -170)) + f'<text x="1000" y="640" font-family="Georgia, serif" font-size="42" font-style="italic" fill="#c8d0ff">Arto! Little Arto!</text>'
    return svg(b, *NIGHT)

@art("46_arto_out", "The cellar door bangs open and out jumps Arto like a white bouncing ball with a bit of rope dangling from his neck; the big yard-keeper in his white nightshirt stands in the doorway with his arms up, and Sergey, frozen with surprise, opens his mouth to cry out",
     [[.3, .6], [.62, .62], [.85, .55]], None)
def p46():
    r = R(46); b = night_sky(r, 1300) + hills(620, "#2e5a6a", "#27506a", "#3a6a7a") + cypress(1500, 760, 560, "#1f4a4a")
    b += f'<rect x="0" y="600" width="1600" height="300" fill="#5a5a7a"/><rect x="120" y="360" width="520" height="440" rx="14" fill="#8a8aaa"/><rect x="230" y="470" width="300" height="330" rx="20" fill="#ffe6a8"/>' + glow(380, 640, 260, .5)
    b += yardkeeper(380, 800, .95, 1, "open", lh=(-120, -190), rh=(120, -200), night=True)
    b += poodle(930, 870, 1.05, 1, "bark", rope=True, tilt=-6) + sergey(1280, 900, .95, -1, "open", outfit="leotard", lh=(-70, -200), rh=(70, -200))
    b += sparkles(r, 8, 700, 1200, 500, 800, "#fff6c0", 16)
    return svg(b, *NIGHT)

@art("47_run", "Sergey and Arto race along a narrow moonlit lane between a high white wall and a row of cypresses, the cypress needles brushing their faces; far behind, the yard-keeper tramps after them",
     [[.55, .6], [.25, .6], [.85, .55]], None)
def p47():
    r = R(47); b = night_sky(r, 1300) + f'<rect x="0" y="260" width="1600" height="360" fill="#d8dcf4"/><rect x="0" y="240" width="1600" height="30" rx="8" fill="#c0c6e8"/><rect x="0" y="620" width="1600" height="280" fill="#7a80b0"/>'
    b += "".join(f'<path d="M{x} 270 V620" stroke="#c0c6e8" stroke-width="4"/>' for x in range(100, 1600, 220))
    b += "".join(cypress(x, 780, 700 - (x % 3) * 40, "#1f4a4a", 120) for x in (80, 380, 700, 1020, 1340, 1620))
    b += f'<path d="M0 840 H1600" stroke="#9aa0d0" stroke-width="3"/>' + yardkeeper(180, 780, .45, 1, "open", night=True)
    b += poodle(1090, 880, 1.0, 1, "pant", rope=True, tilt=-5) + sergey(760, 900, 1.0, 1, "open", outfit="leotard", lh=(-60, -170), rh=(80, -60))
    b += "".join(f'<path d="M{x} {y} h-90" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".5"/>' for x, y in ((640, 760), (600, 820), (960, 800)))
    return svg(b, *NIGHT)

@art("48_rest_tree", "Out of breath, Sergey sits under a tree with his arms round his knees and his eyes shut, and Arto whimpers softly with his muzzle in the boy's knees; behind the branches a big dark shape is looking for them",
     [[.45, .7], [.7, .4], [.2, .6]], None)
def p48():
    r = R(48); b = night_sky(r, 1300) + hills(600, "#2e5a6a", "#27506a", "#3a6a7a") + f'<rect x="0" y="780" width="1600" height="120" fill="#7a80b0"/>' + cypress(1430, 760, 640, "#1f4a4a", 150) + cypress(1150, 760, 520, "#1f4a4a", 120)
    b += f'<rect x="120" y="520" width="1000" height="26" fill="#d8dcf4" opacity="0"/><path d="M-100 800 Q500 720 900 760 T1700 740 V900 H-100 Z" fill="#9aa0d0"/>'
    b += tree(560, 800, 640, "#2a6a5a", trunk="#5a4a3a") + f'<g transform="translate(1280 840)"><ellipse cx="0" cy="-80" rx="90" ry="120" fill="#1a1a3a" opacity=".5"/><circle cx="0" cy="-200" r="50" fill="#1a1a3a" opacity=".5"/></g>'
    b += sergey(700, 870, 1.0, -1, "sleep", outfit="leotard", lh=(40, -60), rh=(40, -60)) + poodle(960, 880, .95, -1, "sad")
    b += "".join(f'<path d="M{x} {y} q14 -26 28 0" stroke="#fff" stroke-width="5" fill="none" opacity=".6"/>' for x, y in ((1140, 640), (1180, 600)))
    return svg(b, *NIGHT)

@art("49_wall", "Sergey lifts Arto onto a low white wall; the clever poodle scrambles up, wagging his tail and barking in triumph, and Sergey climbs up after him as a big figure peeks through the parting cypress branches; on the road beyond lies the silver moonlight",
     [[.5, .55], [.3, .6], [.78, .55]], None)
def p49():
    r = R(49); b = night_sky(r, 1280) + hills(520, "#2e5a6a", "#27506a", "#3a6a7a") + f'<path d="M-100 900 Q500 760 900 780 T1700 740 V900 H-100 Z" fill="#aab0e0"/>'
    b += f'<rect x="0" y="560" width="1600" height="120" fill="#d8dcf4"/><rect x="0" y="545" width="1600" height="26" rx="6" fill="#c0c6e8"/>' + "".join(f'<path d="M{x} 548 l12 -18 l12 18 M{x+60} 548 l-8 -22 l18 22" stroke="#7ad0e8" stroke-width="5" fill="none"/>' for x in range(100, 1600, 240))
    b += cypress(1400, 560, 560, "#1f4a4a", 170) + f'<g transform="translate(1260 560)"><ellipse cx="0" cy="-60" rx="80" ry="110" fill="#1a1a3a" opacity=".55"/><circle cx="0" cy="-170" r="46" fill="#1a1a3a" opacity=".55"/></g>'
    b += poodle(700, 560, 1.1, 1, "bark") + sergey(980, 566, .9, -1, "open", outfit="leotard", lh=(-60, -130), rh=(40, -50))
    b += f'<text x="620" y="320" font-family="Georgia, serif" font-size="56" font-weight="bold" fill="#fff6c8">Woof! Woof!</text>'
    return svg(b, *NIGHT)

@art("50_run_home", "Free at last, Sergey and Arto race together down the white moonlit road between dark bushes, Arto bouncing up to lick Sergey's face, his ears and the bit of rope flying",
     [[.5, .6], [.25, .65], [.78, .6]], None)
def p50():
    r = R(50); b = night_sky(r, 1250) + ai_petri(500, 560, 1.4, True) + hills(620, "#2e5a6a", "#27506a", "#3a6a7a") + bush(160, 770, 1.3, "#27606a") + bush(1440, 770, 1.3, "#27606a") + cypress(1000, 640, 400, "#1f4a4a")
    b += f'<path d="M-100 880 Q500 770 900 800 T1700 770 V900 H-100 Z" fill="#aab0e0"/>' + sergey(640, 880, 1.0, 1, "smile", outfit="leotard", lh=(-60, -170), rh=(80, -60)) + poodle(980, 840, 1.15, -1, "happy", rope=True, tilt=8)
    b += sparkles(r, 14, 300, 1300, 120, 700, "#fff6c0", 16) + "".join(f'<path d="M{x} {y} q14 -26 28 0" stroke="#fff6c0" stroke-width="5" fill="none"/>' for x, y in ((820, 560), (860, 520)))
    return svg(b, *NIGHT)

@art("51_spring_drink", "At the cool spring where they had lunch, the boy and the white poodle drink side by side, pushing each other away and coming back for more; the dawn is just starting to turn the sky pale gold behind the oaks",
     [[.5, .65], [.25, .55], [.8, .5]], "leaves")
def p51():
    r = R(51); b = f'<rect width="1600" height="900" fill="url(#sky)"/>' + sun(800, 520, 70) + mountains(470) + hills(580, "#6aa068", "#58a066", "#8cc08c") + oaks(r) + spring(900, 830, 1.5)
    b += sergey(640, 840, 1.05, 1, "smile", outfit="leotard", lh=(40, -60), rh=(110, -50)) + poodle(1180, 850, 1.1, -1, "happy") + f'<path d="M620 760 q20 20 40 0" stroke="#8fd6f5" stroke-width="5" fill="none"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#bfe9ff"/>' for x, y in ((820, 790), (850, 780), (980, 800), (1010, 782))) + sparkles(r, 8, 400, 1300, 200, 500, "#fff6c0", 14)
    return svg(b, "#9ab8e8", "#ffe2b8")

@art("52_reunion", "Back in the coffee house Arto finds Grandfather among the sleepers and licks his cheeks, eyes, nose and mouth with joyful squeals; Grandfather wakes, sees the rope on the poodle's neck and the dusty boy asleep beside him with arms flung wide, and understands everything",
     [[.45, .6], [.7, .6], [.2, .55]], "flicker")
def p52():
    r = R(52); b = f'<rect width="1600" height="900" fill="#4a4a8a"/><rect y="620" width="1600" height="280" fill="#7a6a8a"/><path d="M0 620 H1600" stroke="#4a3a5a" stroke-width="10"/>'
    for x in (200, 1000):
        b += f'<rect x="{x}" y="100" width="340" height="380" rx="170" fill="#2a3a7a" stroke="#c8864a" stroke-width="14"/><path d="M{x+170} 100 V480" stroke="#c8864a" stroke-width="10"/>' + moon(x + 170, 200, 46) + f'<path d="M{x+40} 620 L{x+300} 900 L{x+700} 900 L{x+360} 620 Z" fill="#c8d0ff" opacity=".12"/>'
    b += glow(640, 640, 380, .35)
    b += f'<g transform="translate(560 830) rotate(-10) translate(-560 -830)">' + grandpa(560, 830, 1.1, 1, "smile", organ=None, hat=False, lh=(-70, -160), rh=(130, -230)) + '</g>'
    b += poodle(830, 850, 1.2, -1, "happy", rope=True, tilt=-4) + f'<g transform="translate(1180 880) rotate(-90) translate(-1180 -880)">' + sergey(1180, 880, .85, 1, "sleep", outfit="leotard", lh=(-70, -190), rh=(70, -190)) + '</g>'
    b += f'<path d="M1020 700 q20 -30 40 0" stroke="#fff" stroke-width="5" fill="none"/>' + sparkles(r, 12, 400, 1100, 300, 700, "#fff6c0", 16) + organ_box(240, 880, 1.0)
    b += f'<text x="440" y="470" font-family="Georgia, serif" font-size="58" font-style="italic" fill="#fff6c8">Arto!</text>'
    return svg(b, "#4a4a8a", "#4a4a8a")

# ============================================================================================================================ covers
def cover(ru=False):
    r = R(99); b = sparkles(r, 40, 0, 3000, 40, 1500, "#fff6c0", 40) + glow(1500, 1300, 1200, .55)
    b += f'<rect x="0" y="1500" width="3000" height="500" fill="#4fb0ea"/>' + "".join(f'<path d="M{-40*(i%2)} {1540+i*70} ' + "".join('q60 -30 120 0 t120 0 ' for _ in range(14)) + f'" stroke="#fff" stroke-width="8" fill="none" opacity=".4"/>' for i in range(7))
    b += f'<path d="M0 2060 Q600 1900 1200 2020 T3000 1980 V3000 H0 Z" fill="#a8d878"/><path d="M0 2380 Q900 2240 1700 2380 T3000 2320 V3000 H0 Z" fill="#8cc868"/>'
    b += f'<g transform="translate(300 2500) scale(3)">{olive(0, 0, 400)}</g><g transform="translate(2750 2480) scale(3)">{cypress(0, 0, 380)}</g><g transform="translate(2450 2500) scale(2.4)">{cypress(0, 0, 360)}</g>'
    b += f'<g transform="translate(1180 2900) scale(3.8)">{poodle(0, 0, 1.0, 1, "happy")}</g>'
    b += f'<g transform="translate(1900 2930) scale(3.3)">{sergey(0, 0, .8, -1, "smile")}</g>'
    b += f'<g transform="translate(700 2950) scale(3.4)">{grandpa(0, 0, .85, 1, "smile")}</g>'
    b += f'<g transform="translate(2300 900) scale(1.2)">{sun(0, 0, 110)}</g>' + "".join(f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-size="{k}" fill="#e0a020" opacity=".9">&#9834;</text>' for x, y, k in ((1500, 1300, 120), (1700, 1200, 100), (900, 1250, 90), (2100, 1380, 110)))
    T = ("АЛЕКСАНДР КУПРИН", "Белый пудель") if ru else ("ALEXANDER KUPRIN", "White Poodle")
    fs = 300 if ru else 330
    b += (f'<text x="1500" y="430" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#7a4a2a">{T[0]}</text>'
          f'<text x="1500" y="790" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#2a5a9a">{T[1]}</text>'
          f'<rect x="1200" y="900" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#cfeaff", "#fff0d0", 3000, 3000)
