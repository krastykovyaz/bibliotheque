"""Pictures 29-40 of "The Stories of Ushinsky" (part IV: work and kindness) and the covers."""
from ush_kit import *
from make_art_the_scarlet_flower import house, ship, sea, palace
from pics1 import swim

SUMMER = ("#bfe9ff", "#fff6e6")


def wind_cloud(x, y, s=1.0, mood="cross"):
    return cloud(x, y, s, "#9aa8b8") + face(x + 30 * s, y - 30 * s, 46 * s, mood) + "".join(f'<path d="M{x-140*s+i*0} {y+40*s+i*34*s} q60 -26 120 0 t110 0 t100 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for i in range(3))


# -------------------------------------------------------------------------------------------------------------------- part IV
@pic("29_veter", "The angry North Wind, a grey cloud with puffed cheeks, blows rain and snow at a traveller who only wraps his purple cloak tighter and walks on along the road",
     [[.4, .3], [.7, .7], [.25, .55]], "snow")
def p29():
    r = R(29); b = f'<rect width="1600" height="900" fill="#b8c4d4"/>' + cloud(1200, 150, 1.3, "#d8e0ea") + hills(640, "#9ab890", "#88a880", "#aac4a0") + road(740, "#d0bc98")
    b += wind_cloud(360, 300, 2.4) + "".join(f'<path d="M{x} {y} h{l}" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".7"/>' for x, y, l in ((600, 330, 220), (640, 400, 300), (580, 470, 260), (700, 540, 200)))
    b += person(1000, 850, 1.45, "#7a5aa8", hat="fur", hat_col="#8a5a3a", scarf="#e0364a", beard="#d8d2c4", lh=(-30, -140), rh=(30, -140), mood="cross", flip=-1) + lbl(930, 200, "Whoo-oo-oo!", 70, "#5a6a8a")
    return svg(b, "#b8c4d4", "#dde4ec")


@pic("30_solntse", "The kind Sun looks out from behind the clouds, smiling and warm; the traveller happily takes off his cloak and folds it, with spring flowers all along the road",
     [[.25, .25], [.65, .65], [.5, .85]])
def p30():
    r = R(30); b = sun_face(380, 260, 130) + cloud(900, 150, 1.2) + cloud(1350, 260, 1.0) + hills(640, "#a8d878", "#8cc868", "#c4e8a0") + road(740, "#ead29a") + flowers(r, 60, 0, 1600, 700, 890)
    b += person(1020, 850, 1.45, "#4a8fd0", hat="fur", hat_col="#8a5a3a", beard="#d8d2c4", lh=(-90, -120), rh=(70, -100), mood="smile")
    b += f'<g transform="translate(1135 740) rotate(-12)"><rect x="-60" y="-40" width="120" height="76" rx="22" fill="#7a5aa8"/><path d="M-50 -10 H50" stroke="#9a7ac8" stroke-width="6"/></g>' + wind_cloud(1380, 760, .7, "sad") + lbl(1000, 210, "Kindness is stronger!", 56, "#c0642a")
    return svg(b, *SUMMER)


@pic("31_pluga", "Two ploughs from the same iron: one, shining like silver, works in the field; the other lies rusty and dusty in a shop and asks why the first one shines",
     [[.25, .6], [.75, .6], [.5, .5]])
def p31():
    b = f'<rect width="800" height="900" fill="#bfe9ff"/>' + sun(640, 130, 56) + cloud(200, 140, 1.0) + f'<path d="M0 560 Q400 500 800 570 V900 H0 Z" fill="#a8d878"/><path d="M0 700 Q400 650 800 710 V900 H0 Z" fill="#a8784a"/>' + "".join(f'<path d="M{x} 760 q60 -14 120 0" stroke="#7a4a2a" stroke-width="6" fill="none"/>' for x in (20, 300, 560))
    b += plough(400, 850, 1.7, "#d8dce4") + sparkles(R(31), 8, 200, 640, 460, 780, "#fff", 22) + f'<g transform="translate(130 840)"><rect x="0" y="0" width="0" height="0"/></g>'
    b += f'<rect x="800" width="800" height="900" fill="#e8d8b8"/><rect x="800" y="660" width="800" height="240" fill="#b8956a"/><rect x="860" y="120" width="320" height="24" rx="8" fill="#8a6a4a"/><rect x="1240" y="220" width="280" height="24" rx="8" fill="#8a6a4a"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="26" fill="#b08a5a"/>' for x, y in ((960, 100), (1060, 98), (1380, 200), (1470, 202))) + f'<path d="M820 20 Q900 80 880 160 M820 20 Q860 60 940 60" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/>'
    b += plough(1190, 850, 1.7, "#c8ccd4", True) + f'<path d="M1500 840 q-40 -60 -80 0" stroke="#c0a880" stroke-width="10" fill="none" opacity=".5"/><rect x="796" y="0" width="8" height="900" fill="#fff" opacity=".7"/>'
    b += face(1190 + 10 * 1.7, 850 - 48 * 1.7, 42, "sad") + face(400 + 10 * 1.7, 850 - 48 * 1.7, 42, "smile") + lbl(400, 190, "Work!", 80, "#4a7aa8") + lbl(1330, 420, "Why am I rusty?", 50, "#7a5a3a")
    return svg(b, *SUMMER)


@pic("32_roshcha", "Two children, a brother and a sister, have left their school books in the grass and walk into a lovely grove where a beetle, a bee, an ant, a squirrel and a dove are all busy",
     [[.5, .6], [.2, .5], [.8, .5]])
def p32():
    r = R(32); b = glow(1300, 100, 400, .6) + f'<rect y="380" width="1600" height="520" fill="#8cc868"/>' + birch(160, 700, 620) + birch(520, 690, 560) + birch(1100, 700, 600, "#7cc872") + birch(1480, 690, 560) + tree(820, 700, 400, "#4aa968")
    b += f'<path d="M0 760 Q500 700 1000 770 T1600 740 V900 H0 Z" fill="#9ad070"/>' + flowers(r, 60, 0, 1600, 780, 890)
    b += person(720, 870, .9, "#4a8fd0", hat="cap", hat_col="#c8864a", hair="#b0804a") + person(890, 870, .85, "#e0364a", skirt=True, hat="kerchief", hat_col="#ffd36b")
    b += "".join(f'<g transform="translate({x} 870) rotate({a})"><rect x="-26" y="-34" width="52" height="40" rx="6" fill="#e0364a"/><path d="M-20 -22 h40" stroke="#fff" stroke-width="3"/></g>' for x, a in ((560, -14), (1030, 12)))
    b += squirrel(570, 560, 1.0, -1) + bird(1060, 520, 1.3, -1, "#a0a8b8", "#d8dce8") + bee(1320, 640, 1.4, -1) + hare(1400, 860, 1.0, -1, "#b8b0a8")
    b += f'<ellipse cx="400" cy="860" rx="16" ry="11" fill="#d8a020"/><path d="M392 850 l-8 -10 M408 850 l8 -10" stroke="#8a6a2a" stroke-width="3"/><path d="M1180 830 q40 -4 70 -30" stroke="#4a3326" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="1180" cy="838" r="9" fill="#4a3326"/><circle cx="1250" cy="802" r="12" fill="#4a3326"/>'
    b += lbl(800, 150, "Will you play with us?", 60, "#4a7a3a")
    return svg(b, "#cfeaff", "#e8f4d0")


@pic("33_ruchey", "A busy brook runs through the grove past a little mill wheel and a boat; the children by the bank hear him gurgle that he has far too much work to play",
     [[.5, .6], [.25, .7], [.8, .55]])
def p33():
    r = R(33); b = f'<rect y="380" width="1600" height="520" fill="#8cc868"/>' + birch(140, 640, 560) + birch(1460, 650, 580) + pine(1250, 640, 420, "#3f9a5e") + tree(420, 650, 340, "#4aa968")
    b += f'<path d="M-40 760 Q400 640 800 700 T1700 640 V760 Q1100 800 800 780 T-40 860 Z" fill="#7ac4e8"/><path d="M0 800 Q400 700 800 740 T1600 700" stroke="#fff" stroke-width="5" fill="none" opacity=".6"/>' + flowers(r, 40, 0, 1600, 800, 890)
    b += f'<g transform="translate(1000 700)"><rect x="-80" y="-170" width="140" height="170" rx="10" fill="#c8864a"/><path d="M-90 -170 L-10 -240 L70 -170 Z" fill="#a8683a"/><circle cx="-110" cy="-70" r="70" fill="none" stroke="#8a5a3a" stroke-width="14"/><path d="M-110 -140 V0 M-180 -70 H-40 M-160 -120 L-60 -20 M-160 -20 L-60 -120" stroke="#8a5a3a" stroke-width="7"/></g>'
    b += f'<g transform="translate(560 760)"><path d="M-70 -20 H70 L50 20 H-50 Z" fill="#e0364a"/><path d="M0 -20 V-110 L50 -30 Z" fill="#fff6e6"/></g>' + person(280, 880, .95, "#4a8fd0", hat="cap", hat_col="#c8864a", mood="smile") + person(440, 890, .9, "#e0364a", skirt=True, hat="kerchief", hat_col="#ffd36b")
    b += bubble(860, 200, 520, 130, (-200, 200)) + f'<text x="860" y="216" text-anchor="middle" font-family="Georgia, serif" font-size="44" fill="#4a7aa8">I work day and night!</text>'
    return svg(b, "#cfeaff", "#e8f4d0")


@pic("34_malinovka", "A tiny robin with an orange breast sits on a green branch above her nest of little chicks and gently scolds the two children, who look down ashamed",
     [[.65, .35], [.35, .75], [.8, .7]])
def p34():
    r = R(34); b = glow(1300, 100, 400, .6) + f'<rect y="440" width="1600" height="460" fill="#8cc868"/>' + birch(120, 700, 600) + tree(1480, 700, 480, "#4aa968")
    b += f'<path d="M1500 280 Q1100 260 760 340" stroke="#7a5a3a" stroke-width="34" fill="none" stroke-linecap="round"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="52" ry="24" fill="#6cc072" transform="rotate({a} {x} {y})"/>' for x, y, a in ((1240, 250, -20), (1350, 300, 20), (900, 310, -10), (1000, 340, 30)))
    b += f'<g transform="translate(1180 300)"><ellipse cx="0" cy="10" rx="130" ry="40" fill="#b88a50"/><ellipse cx="0" cy="0" rx="100" ry="26" fill="#d8b070"/>' + chick(-50, 10, 1.6, 1, "#c8b8a0") + chick(10, 10, 1.6, 1, "#c8b8a0") + chick(60, 10, 1.4, -1, "#c8b8a0") + '</g>'
    b += bird(860, 340, 3.2, -1, "#b8845a", "#f08a4a", song=True) + person(500, 870, 1.0, "#4a8fd0", hat="cap", hat_col="#c8864a", mood="sad", lh=(-60, -60), rh=(60, -60)) + person(690, 870, .95, "#e0364a", skirt=True, hat="kerchief", hat_col="#ffd36b", mood="sad")
    b += lbl(380, 200, "Go where you were sent!", 56, "#7a4a2a") + flowers(r, 40, 0, 1600, 790, 890)
    return svg(b, "#cfeaff", "#e8f4d0")


@pic("35_vineta", "The rich old Slavic seaside town of Vineta with its tall houses and ships on the blue sea; in front, merchant Usedom in a red coat proudly pats his swift horse Catch-the-Wind",
     [[.7, .6], [.3, .4], [.5, .75]])
def p35():
    b = cloud(300, 130, 1.2) + sun(1440, 120, 58) + sea(420) + ship(300, 520, .9) + ship(1100, 480, .7) + f'<path d="M0 560 Q500 520 1000 580 T1600 560 V900 H0 Z" fill="#e8d098"/>'
    for x, w, h, c in ((80, 220, 260, "#d88a5a"), (320, 200, 300, "#e8b050"), (540, 220, 240, "#c8684a"), (1180, 240, 300, "#d8a060"), (1400, 200, 260, "#c8684a")):
        b += f'<g transform="translate({x} 650)"><rect width="{w}" height="-{h}" /></g>' if False else f'<rect x="{x}" y="{650-h}" width="{w}" height="{h}" rx="10" fill="{c}"/><path d="M{x-14} {650-h} L{x+w/2} {650-h-110} L{x+w+14} {650-h} Z" fill="#8a5a3a"/><rect x="{x+w/2-28}" y="{650-h+50}" width="56" height="70" rx="26" fill="#ffe9a8"/>'
    b += f'<path d="M0 740 Q800 690 1600 760 V900 H0 Z" fill="#c8b078"/>' + horse(520, 840, 1.9, 1, "#8a5a3a", "#2a1a12", True) + person(1000, 850, 1.3, "#c0364a", hat="fur", hat_col="#ffd36b", beard="#8a6a4a", lh=(-70, -110), rh=(-120, -170))
    b += lbl(800, 200, "Vineta, long ago", 60, "#7a5a3a")
    return svg(b, *SUMMER)


@pic("36_les_skachka", "Catch-the-Wind gallops through the evening forest with the merchant on his back, leaving a few clumsy rough fellows in shaggy caps tumbling far behind",
     [[.6, .55], [.25, .6], [.85, .65]])
def p36():
    r = R(36); b = f'<rect width="1600" height="900" fill="#f0c890"/>' + glow(1300, 300, 700, .6) + "".join(pine(x, 700 + (x % 50), h, c) for x, h, c in ((60, 640, "#2f7a52"), (300, 520, "#3f8a5e"), (1500, 700, "#2f7a52"), (1250, 560, "#3f8a5e"), (700, 440, "#4a9a68")))
    b += f'<path d="M0 760 Q600 700 1100 770 T1600 740 V900 H0 Z" fill="#7aa858"/><path d="M0 820 Q600 780 1600 830 V900 H0 Z" fill="#c8a070"/>'
    b += f'<g transform="rotate(-6 800 800)">' + horse(900, 830, 1.9, 1, "#8a5a3a", "#2a1a12", True) + person(930, 660, .8, "#c0364a", hat="fur", hat_col="#ffd36b", beard="#8a6a4a", legs=False, lh=(-70, -110), rh=(80, -120)) + '</g>'
    b += f'<path d="M470 700 h-130 M460 770 h-170 M500 830 h-140" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".7"/>'
    b += f'<g transform="rotate(75 190 800)">' + person(190, 850, .55, "#8a6a4a", hat="fur", hat_col="#5a4030", mood="cross") + '</g>' + person(110, 780, .5, "#6a5040", hat="fur", hat_col="#5a4030", mood="cross") + f'<g transform="rotate(-60 330 800)">' + person(330, 850, .5, "#7a6a4a", hat="fur", hat_col="#5a4030", mood="cross") + '</g>'
    b += lbl(800, 200, "Faster than the wind!", 62, "#8a4a2a")
    return svg(b, "#f4b88a", "#ffe9c0")


@pic("37_domoy", "Home at last: Usedom pats the tired horse at the gate, his sides heaving and foam on his coat, while his wife and children run out of the big house to greet him",
     [[.4, .6], [.75, .55], [.2, .7]])
def p37():
    b = cloud(300, 130, 1.2) + sun(1440, 130, 58) + hills(600, "#a8d878", "#8cc868", "#c4e8a0") + house(1080, 700, 560, 340, 1.0) + f'<path d="M0 760 Q800 720 1600 780 V900 H0 Z" fill="#d8c080"/>'
    b += horse(420, 850, 1.9, 1, "#8a5a3a", "#2a1a12", True) + "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#fff" opacity=".9"/>' for x, y, k in ((330, 640, 16), (470, 660, 14), (560, 740, 12), (260, 700, 12)))
    b += person(720, 860, 1.3, "#c0364a", hat="fur", hat_col="#ffd36b", beard="#8a6a4a", lh=(-70, -110), rh=(-120, -170)) + person(1150, 850, 1.0, "#8a5aa8", skirt=True, hat="kerchief", hat_col="#ffd36b") + person(1280, 860, .6, "#4a8fd0", hat="cap", hat_col="#c8864a") + person(1380, 860, .55, "#e0364a", skirt=True, hat="kerchief", hat_col="#fff6e6")
    b += lbl(420, 250, "My good horse!", 62, "#c0364a")
    return svg(b, *SUMMER)


@pic("38_vorota_sneg", "Night and soft snow: the blind horse stands outside the town gate with his head bowed, tired and hungry, with lit windows far off and a wisp of straw on a roof",
     [[.45, .6], [.75, .5], [.2, .4]], "snow")
def p38():
    r = R(38); b = f'<rect width="1600" height="900" fill="#26335e"/>' + sparkles(r, 40, 0, 1600, 20, 380, "#fff6c0", 14) + f'<circle cx="1330" cy="150" r="70" fill="#fff6d0"/><circle cx="1360" cy="130" r="62" fill="#26335e"/>' + snowfall_ground(640)
    for x, w, h in ((100, 240, 200), (420, 220, 260), (1100, 260, 230), (1380, 200, 190)):
        b += f'<rect x="{x}" y="{620-h}" width="{w}" height="{h}" rx="8" fill="#6a5a7a"/><path d="M{x-14} {620-h} L{x+w/2} {620-h-90} L{x+w+14} {620-h} Z" fill="#f4f8ff"/><rect x="{x+w/2-26}" y="{620-h+40}" width="52" height="60" rx="8" fill="#ffd36b"/>' + glow(x + w / 2, 620 - h + 70, 120, .5)
    b += f'<path d="M1230 470 l50 -30 M1250 480 l60 -10" stroke="#e8c050" stroke-width="5" stroke-linecap="round"/>' + f'<rect x="620" y="440" width="26" height="320" fill="#8a6a4a"/><rect x="940" y="440" width="26" height="320" fill="#8a6a4a"/><rect x="600" y="420" width="390" height="40" rx="10" fill="#a8825a"/>'
    b += horse(800, 850, 1.7, 1, "#8a5a3a", "#2a1a12", False, "smile", True) + f'<path d="M700 700 Q800 670 900 700 Q900 730 800 720 Q700 730 700 700 Z" fill="#fff" opacity=".95"/>'
    return svg(b, "#26335e", "#3f4f80")


@pic("39_kolokol", "In the town square the old blind horse pulls the bell rope with his teeth and the great bell rings; townspeople in colourful coats hurry across the snow to see who calls for their help",
     [[.5, .45], [.2, .7], [.85, .7]], "snow")
def p39():
    r = R(39); b = cloud(300, 120, 1.2, "#f4f8fc") + snowfall_ground(620) + church(1330, 700, 1.0) + izba(130, 640, 340, 190, .85)
    b += f'<rect x="560" y="260" width="28" height="500" fill="#8a5a3a"/><rect x="1010" y="260" width="28" height="500" fill="#8a5a3a"/><rect x="540" y="240" width="520" height="40" rx="10" fill="#a8683a"/>'
    b += f'<path d="M700 280 Q690 400 640 440 H960 Q910 400 900 280 Z" fill="#e8b830"/><ellipse cx="800" cy="442" rx="160" ry="20" fill="#c89a20"/><circle cx="800" cy="470" r="22" fill="#a87a10"/><path d="M800 470 V620" stroke="#c8a870" stroke-width="10"/>'
    b += horse(700, 870, 1.5, 1, "#8a5a3a", "#2a1a12", False, "smile", True) + f'<path d="M620 760 Q700 740 800 760 Q800 790 700 780 Q620 790 620 760 Z" fill="#fff" opacity=".95"/>'
    cols = ["#e0364a", "#4a8fd0", "#6cbf72", "#e0a020", "#8a5aa8", "#2fa5a0"]
    for i, (x, s, sk) in enumerate(((1020, 1.0, False), (1130, .9, True), (1240, 1.05, False), (1350, .8, True), (360, .9, False), (470, .85, True))):
        b += person(x, 870 + (i % 2) * 10, s, cols[i % 6], skirt=sk, hat="kerchief" if sk else "fur", hat_col="#ffd36b" if sk else "#8a5a3a", beard=None if sk else "#d8d2c4", mood="smile", lh=(-70, -130), rh=(70, -80))
    b += lbl(800, 160, "Ding-dong! Ding-dong!", 66, "#8a6a2a")
    return svg(b, "#d8e8f4", "#f4f8fc")


@pic("40_kamen", "A happy ending: Catch-the-Wind eats his oats in a warm stable yard, the merchant brings a sack of the best oats, and the townspeople stand beside a stone carved with the veche's decision",
     [[.4, .6], [.75, .55], [.15, .6]])
def p40():
    r = R(40); b = cloud(300, 130, 1.2) + sun(1440, 130, 60) + hills(600, "#a8d878", "#8cc868", "#c4e8a0") + f'<path d="M0 740 Q800 700 1600 760 V900 H0 Z" fill="#d8c080"/>' + flowers(r, 30, 0, 1600, 780, 890)
    b += f'<g transform="translate(250 800)"><path d="M-110 0 Q-130 -180 -60 -260 Q0 -300 70 -250 Q130 -170 110 0 Z" fill="#9a9aa8"/><path d="M-50 -170 H50 M-50 -130 H50 M-50 -90 H30" stroke="#6a6a78" stroke-width="7" stroke-linecap="round"/><path d="M-20 -230 Q0 -250 30 -226 L24 -200 H-18 Z" fill="#6a6a78"/></g>'
    b += horse(780, 850, 1.8, 1, "#8a5a3a", "#2a1a12", False, "smile", True) + f'<g transform="translate(985 850)"><path d="M-60 0 Q-70 -70 -40 -96 H40 Q70 -70 60 0 Z" fill="#c8864a"/><path d="M-50 -96 Q0 -130 50 -96" fill="#f2c84a"/></g>'
    b += person(1230, 860, 1.25, "#c0364a", hat="fur", hat_col="#ffd36b", beard="#8a6a4a", lh=(-70, -80), rh=(-30, -110)) + f'<g transform="translate(1180 770)"><path d="M-50 0 Q-60 -60 -30 -80 H30 Q60 -60 50 0 Z" fill="#d8c090"/></g>'
    b += person(1420, 860, 1.05, "#4a8fd0", hat="fur", hat_col="#8a5a3a", beard="#d8d2c4", mood="smile") + person(520, 870, .9, "#8a5aa8", skirt=True, hat="kerchief", hat_col="#ffd36b") + bird(1000, 460, 1.4, 1, "#c8a070", "#fff0d0", song=True)
    b += lbl(780, 220, "Fed for life, with thanks.", 58, "#4a7a3a")
    return svg(b, *SUMMER)


# -------------------------------------------------------------------------------------------------------------------- covers
def cover(ru=False):
    r = R(99); b = sparkles(r, 40, 0, 3000, 40, 1500, "#fff6c0", 40) + glow(2500, 560, 900, .5) + sun_face(2520, 520, 150).replace('r="150"', 'r="150"')
    b += f'<path d="M0 2060 Q700 1920 1400 2030 T3000 1980 V3000 H0 Z" fill="#a8d878"/><path d="M0 2420 Q900 2300 1700 2420 T3000 2360 V3000 H0 Z" fill="#8cc868"/>'
    b += tree(220, 2150, 900, "#58b36a", fruit="#e0364a") + tree(2800, 2140, 860, "#6cc072", fruit="#ffd36b") + cloud(600, 1020, 3, "#fff") + cloud(2300, 1160, 2.6, "#fff")
    b += fence(380, 2640, 2200, 170) + f'<g transform="translate(1500 2220) scale(3.4)">{hen(0, 0, 1.0, 1, "#d8883a", True)[:-0] if False else ""}</g>' + hen(1500, 2190, 4.6, 1, "#d8883a", True)
    b += fox(820, 2830, 3.4, 1, "smile", True) + cat(2160, 2830, 3.2, -1, "#a9b0bc") + hare(1500, 2900, 2.8, 1, "#f4f0e8") + chick(1120, 2900, 4.2) + chick(1900, 2910, 4.0, -1) + goose(380, 2640, 1.8, 1)
    b += "".join(bee(x, y, 3.2, f_) for x, y, f_ in ((620, 1700, 1), (2450, 1760, -1), (1000, 1500, 1))) + butterfly(2300, 1500, 3.0) + flowers(r, 60, 0, 3000, 2500, 2980)
    T = ("КОНСТАНТИН УШИНСКИЙ", "Рассказы", "Ушинского", 300) if ru else ("KONSTANTIN USHINSKY", "The Stories", "of Ushinsky", 290)
    b += (f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="24" fill="#7a4a2a">{T[0]}</text>'
          f'<text x="1500" y="640" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]}" fill="#c0642a">{T[1]}</text>'
          f'<text x="1500" y="{640 + T[3]*.95:.0f}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]}" fill="#c0642a">{T[2]}</text>'
          f'<rect x="1200" y="{640 + T[3]*.95 + 80:.0f}" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#bfe4f6", "#fff2d6", 3000, 3000)


FILES = {}
