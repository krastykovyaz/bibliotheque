"""Pictures 18-28 of "The Stories of Ushinsky": through the year (part III)."""
from ush_kit import *
from make_art_the_scarlet_flower import room, bed

SUMMER = ("#bfe9ff", "#fff6e6")


def berry(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 20 Q0 -10 30 20" stroke="#3f9a5e" stroke-width="6" fill="none"/><circle cx="0" cy="-30" r="22" fill="#fff"/><circle cx="0" cy="-30" r="8" fill="#ffd36b"/>'
            f'<path d="M30 10 q18 -4 18 20 q-8 18 -22 0 q-8 -14 4 -20 Z" fill="#e0364a"/><circle cx="36" cy="22" r="2" fill="#ffd36b"/><circle cx="42" cy="28" r="2" fill="#ffd36b"/></g>')


# -------------------------------------------------------------------------------------------------------------------- part III
@pic("18_les", "A sunny summer wood: tall red pines, a white birch, green firs and an oak, wild strawberries in the grass, a squirrel on a trunk, a grey hare, and lily-of-the-valley bells",
     [[.5, .45], [.25, .75], [.8, .55]])
def p18():
    r = R(18); b = glow(1200, 120, 400, .7) + f'<rect y="520" width="1600" height="380" fill="#7cc872"/>'
    b += "".join(pine(x, 640 + (x % 40), h, "#3f9a5e") for x, h in ((140, 600), (560, 520), (1060, 620), (1420, 560)))
    b += birch(340, 700, 560) + birch(880, 690, 500) + tree(1260, 700, 420, "#4aa968") + pine(760, 720, 420, "#2f8a52")
    b += f'<path d="M0 760 Q500 700 1000 770 T1600 740 V900 H0 Z" fill="#8cd070"/>' + flowers(r, 40, 0, 1600, 780, 890)
    b += berry(240, 820, 1.4) + berry(1030, 850, 1.5) + berry(1500, 830, 1.2) + "".join(f'<path d="M{x} 840 v-50" stroke="#3f9a5e" stroke-width="4"/><path d="M{x} 790 q-20 10 -22 28 M{x} 790 q12 6 16 26" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>' for x in (520, 560, 700, 1250))
    b += squirrel(420, 560, 1.3, 1) + hare(1130, 830, 1.2, -1, "#b8b0a8") + bird(1380, 430, 1.4, -1, "#8a8a9a", "#e8e0d0", song=True)
    return svg(b, "#cfeaff", "#e8f4d0")


@pic("19_luchi", "Sunrise over a meadow: the red smiling sun sends golden rays that wake a lark, a hare on the dewy meadow, the rooster in the henhouse and a little bee at the hive",
     [[.2, .2], [.55, .55], [.88, .65]])
def p19():
    r = R(19); b = f'<rect width="1600" height="900" fill="#ffe3b8"/>' + glow(200, 190, 600, .8) + hills(660, "#a8d878", "#8cc868", "#c4e8a0")
    beams = ((520, 250), (650, 700), (1010, 640), (1360, 640), (1500, 330))
    b += "".join(f'<path d="M200 190 L{tx-60} {ty-40} L{tx+60} {ty+40} Z" fill="#fff3b0" opacity=".38"/>' for tx, ty in beams)
    b += sun_face(200, 190, 84) + flowers(r, 50, 0, 1600, 760, 890)
    b += bird(520, 300, 1.7, 1, "#a8845a", "#f2dcb0", song=True) + "".join(f'<path d="M{540+i*22} {200-i*14} q4 -16 12 -4" stroke="#fff" stroke-width="5" fill="none"/>' for i in range(3))
    b += hare(660, 840, 1.5, 1, "#c8b8a0") + izba(1010, 700, 360, 200, .9) + hen(960, 800, 1.1, 1, "#d8883a", True) + hen(1180, 830, .9, -1, "#f0e0c0")
    b += f'<g transform="translate(1360 700)"><rect x="-60" y="-110" width="120" height="110" rx="10" fill="#e8c050"/><path d="M-60 -110 Q0 -170 60 -110 Z" fill="#c89a30"/><ellipse cx="0" cy="-60" rx="20" ry="26" fill="#3a2418"/><rect x="-70" y="0" width="140" height="14" rx="6" fill="#8a5a3a"/></g>' + bee(1440, 600, 1.4, -1)
    b += lbl(560, 140, "Ah, how good it is!", 54, "#c0642a")
    return svg(b, "#ffd9b0", "#fff0d8")


@pic("20_lentyai", "A small boy sleeps late in his cosy bed in the nursery while a bright golden ray from the window shines right on his face, and the cat watches",
     [[.5, .6], [.25, .3], [.75, .7]])
def p20():
    b = room("#ffe9c9", "#d99a5e", 690, True, 160)
    b += f'<path d="M290 220 L640 520 L760 610 L560 700 Z" fill="#fff3b0" opacity=".45"/><rect x="560" y="560" width="760" height="200" rx="24" fill="#c8864a"/><rect x="560" y="520" width="60" height="320" rx="14" fill="#a8683a"/><rect x="1270" y="560" width="50" height="280" rx="14" fill="#a8683a"/>'
    b += f'<rect x="610" y="560" width="640" height="190" rx="20" fill="#4a9ac8"/><path d="M640 600 H1220 M640 650 H1220 M640 700 H1220" stroke="#8cc8ee" stroke-width="6"/><ellipse cx="700" cy="560" rx="100" ry="44" fill="#fff"/>'
    b += f'<circle cx="710" cy="530" r="64" fill="{SKIN}"/><path d="M650 520 Q660 456 710 460 Q770 460 770 520 Q740 490 710 490 Q680 490 650 520 Z" fill="#b0804a"/>' + face(710, 540, 62, "sleep")
    b += lbl(900, 400, "Z-z-z...", 70, "#7a9ab0") + cat(1100, 850, 1.1, -1, "#e8a860") + lbl(430, 140, "the fifth ray", 44, "#c0642a")
    return svg(b, "#ffe9c9", "#fff0d8")


@pic("21_pchelki", "In early spring little bees fly out of the hive and ask an apple tree and a cherry tree, both still in bud, whether they have a flower to share",
     [[.5, .45], [.2, .7], [.8, .5]])
def p21():
    r = R(21); b = cloud(300, 120, 1.2) + sun(1420, 120, 56) + hills(600, "#c8e090", "#b0d078", "#d8ecaa")
    b += tree(560, 700, 480, "#c8e8a0", fruit="#ffb0c0") + tree(1100, 700, 440, "#c8e8a0", fruit="#ffe0ec") + f'<path d="M0 740 Q800 700 1600 760 V900 H0 Z" fill="#a8d878"/>' + flowers(r, 40, 0, 1600, 780, 890, ("#fff", "#ffd36b"))
    b += f'<g transform="translate(160 760)"><rect x="-70" y="-120" width="140" height="120" rx="14" fill="#e8c050"/><path d="M-70 -120 Q0 -190 70 -120 Z" fill="#c89a30"/><ellipse cx="0" cy="-60" rx="22" ry="28" fill="#3a2418"/></g>'
    b += bee(330, 560, 1.6) + bee(440, 480, 1.4) + bee(300, 450, 1.2) + bee(720, 380, 1.3, -1) + bee(930, 340, 1.1)
    b += bubble(980, 200, 480, 120, (-300, 160)) + f'<text x="980" y="216" text-anchor="middle" font-family="Georgia, serif" font-size="40" fill="#8a6a3a">Any flower for hungry bees?</text>'
    return svg(b, "#d8f0ff", "#fff6e6")


@pic("22_fialka", "A modest little blue violet opens her cup to the bees, who drink and eat happily, while a closed red tulip nearby has nothing for them",
     [[.5, .6], [.3, .7], [.72, .55]])
def p22():
    r = R(22); b = cloud(300, 120, 1.0) + hills(520, "#c8e090", "#b0d078", "#d8ecaa") + f'<path d="M0 640 Q800 580 1600 650 V900 H0 Z" fill="#8cc868"/>' + flowers(r, 50, 0, 1600, 700, 890, ("#fff", "#ffd36b"))
    b += f'<g transform="translate(300 780)"><path d="M0 0 Q-10 -200 10 -300" stroke="#3f9a5e" stroke-width="14" fill="none"/><path d="M-10 -80 Q-90 -110 -100 -190 Q-30 -170 -10 -80" fill="#6cbf72"/><path d="M-30 -300 Q-50 -380 0 -400 Q50 -380 30 -300 Z" fill="#e0364a"/><path d="M-20 -300 Q0 -340 20 -300" stroke="#a02a2a" stroke-width="4" fill="none"/></g>'
    b += f'<g transform="translate(830 800)"><path d="M0 0 Q-20 -90 0 -190" stroke="#3f9a5e" stroke-width="12" fill="none"/><path d="M-10 -60 Q-100 -70 -130 -10 Q-60 -10 -10 -60 Z" fill="#5aae66"/><path d="M10 -40 Q90 -80 120 -20 Q60 -10 10 -40 Z" fill="#5aae66"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="52" ry="68" fill="#5a78d8" transform="rotate({a} {x} {y})"/>' for x, y, a in ((-62, -240, -50), (62, -240, 50), (-30, -300, -18), (30, -300, 18), (0, -228, 0))) + f'<circle cx="0" cy="-250" r="34" fill="#ffe27a"/><circle cx="0" cy="-250" r="14" fill="#f2a626"/></g>'
    b += bee(670, 440, 1.8) + bee(1020, 450, 1.7, -1) + bee(900, 330, 1.4) + butterfly(1300, 440, 1.2) + sparkles(r, 8, 650, 1050, 300, 560, "#fff", 16)
    b += lbl(1180, 200, "Thank you, little violet!", 54, "#5a78d8")
    return svg(b, "#d8f0ff", "#fff6e6")


@pic("23_mitya_zima", "Winter: rosy Mitya in a red scarf rides a sled down a snowy ice hill past snow-covered firs, and children skate on the frozen river below",
     [[.45, .5], [.75, .75], [.2, .75]], "snow")
def p23():
    r = R(23); b = cloud(300, 130, 1.2, "#f4f8fc") + snowfall_ground(560) + f'<path d="M1600 700 Q1100 600 640 460 Q460 410 300 440 L0 520 V900 H1600 Z" fill="#fff"/><path d="M1600 820 Q1100 720 640 560 Q400 500 0 600 V900 H1600 Z" fill="#e8f0fa"/>'
    b += pine(120, 620, 420, "#3f9a5e", True) + pine(330, 580, 340, "#4aa968", True) + pine(1500, 740, 360, "#3f9a5e", True) + f'<path d="M0 840 Q500 800 1000 850 T1600 830 V900 H0 Z" fill="#cfe6f4"/>'
    b += f'<g transform="rotate(14 860 640)"><rect x="760" y="640" width="190" height="22" rx="10" fill="#a8683a"/><path d="M750 678 H960" stroke="#8a8e96" stroke-width="8"/><path d="M780 662 v16 M930 662 v16" stroke="#8a8e96" stroke-width="6"/>' + person(860, 650, .8, "#e0364a", hat="fur", hat_col="#e8e0d0", scarf="#ffd36b", lh=(-70, -60), rh=(70, -60), legs=False) + '</g>'
    b += person(1180, 830, .55, "#4a8fd0", hat="fur", hat_col="#e8e0d0", scarf="#fff", mood="smile") + person(1320, 840, .5, "#6cbf72", hat="fur", hat_col="#e8e0d0", scarf="#e0364a")
    b += lbl(1050, 300, "How merry winter is!", 56, "#4a7aa8")
    return svg(b, *("#d8e8f4", "#f4f8fc"))


@pic("24_mitya_osen", "Golden autumn in the orchard: Mitya shows his father a basket of rosy apples and yellow pears, and his father holds up the little notebook with all his wishes",
     [[.5, .55], [.3, .45], [.8, .7]], "leaves")
def p24():
    r = R(24); b = glow(1300, 130, 380, .6) + hills(600, "#e0c868", "#c8b050", "#e8d890") + tree(260, 700, 520, "#e8943a", fruit="#e0364a") + tree(1330, 700, 480, "#e0b040", fruit="#ffe27a")
    b += f'<path d="M0 760 Q800 710 1600 780 V900 H0 Z" fill="#c8b058"/>' + autumn_trees(r, 640, (700, 960), 200, 280)
    b += person(780, 850, 1.2, "#6a8a5a", hat="fur", hat_col="#8a5a3a", beard="#d8d2c4", lh=(-70, -150), rh=(80, -160)) + person(1050, 850, .75, "#4a8fd0", hat="cap", hat_col="#c8864a", lh=(-60, -60), rh=(60, -60))
    b += f'<g transform="translate(870 705) rotate(-6)"><rect x="-34" y="-44" width="68" height="88" rx="6" fill="#e8c050"/><path d="M-20 -28 h40 M-20 -10 h40 M-20 8 h30" stroke="#8a6a3a" stroke-width="4"/></g>'
    b += f'<g transform="translate(1180 850)"><path d="M-80 -60 Q0 -10 80 -60 L60 0 H-60 Z" fill="#c8864a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="24" fill="{c}"/>' for x, y, c in ((-40, -66, "#e0364a"), (0, -76, "#ffe27a"), (40, -66, "#e0364a"), (-18, -52, "#ffe27a"), (22, -54, "#e0364a"))) + '</g>'
    b += lbl(880, 230, "Autumn is the best!", 56, "#c0642a")
    return svg(b, *("#ffe3b8", "#fff0d8"))


@pic("25_len_seyat", "In a brown field Tanya's father scatters tiny shining flax seeds by the handful while little Tanya in a red dress watches and asks him what he is doing",
     [[.5, .55], [.3, .6], [.75, .5]])
def p25():
    r = R(25); b = cloud(300, 130, 1.2) + sun(1420, 130, 58) + hills(560, "#a8d878", "#8cc868", "#c4e8a0") + izba(260, 580, 330, 190, .8)
    b += f'<path d="M0 640 Q800 590 1600 650 V900 H0 Z" fill="#a8784a"/><path d="M0 760 Q800 710 1600 770 V900 H0 Z" fill="#8a5a3a"/>' + "".join(f'<path d="M{x} 700 q60 -14 120 0" stroke="#7a4a2a" stroke-width="6" fill="none"/>' for x in range(40, 1600, 260))
    b += person(860, 800, 1.35, "#6a8a5a", hat="fur", hat_col="#8a5a3a", beard="#8a6a4a", lh=(-70, -120), rh=(120, -150)) + sparkles(r, 24, 940, 1240, 540, 780, "#ffe27a", 14)
    b += person(520, 860, .85, "#e0364a", skirt=True, hat="kerchief", hat_col="#ffd36b") + f'<g transform="translate(1000 830)"><path d="M-50 0 Q-60 -60 -30 -80 H30 Q60 -60 50 0 Z" fill="#d8c090"/><path d="M-30 -80 H30" stroke="#8a6a3a" stroke-width="6"/></g>'
    b += bubble(520, 270, 400, 130, (30, 210)) + f'<text x="520" y="286" text-anchor="middle" font-family="Georgia, serif" font-size="46" fill="#8a6a3a">What are you doing, Daddy?</text>'
    return svg(b, *SUMMER)


@pic("26_len_tsvetet", "The flax has grown into a field of green stalks with tiny sky-blue flowers; Tanya stands among them dreaming of a little blue shirt, while her mother weeds",
     [[.5, .6], [.3, .5], [.78, .55]])
def p26():
    r = R(26); b = cloud(300, 130, 1.2) + sun(1420, 130, 58) + hills(540, "#a8d878", "#8cc868", "#c4e8a0") + f'<path d="M0 600 Q800 560 1600 620 V900 H0 Z" fill="#7cc872"/>'
    for i in range(260):
        x, y = r.uniform(0, 1600), r.uniform(620, 900); k = (y - 600) / 300
        b += f'<path d="M{x:.0f} {y:.0f} v{-60*k:.0f}" stroke="#4aa968" stroke-width="3"/><circle cx="{x:.0f}" cy="{y-60*k:.0f}" r="{6+7*k:.0f}" fill="{r.choice(["#6ab0f0", "#8cc8ff", "#5a9ae0"])}"/><circle cx="{x:.0f}" cy="{y-60*k:.0f}" r="{2+2*k:.0f}" fill="#fff"/>'
    b += person(840, 880, 1.3, "#e0364a", skirt=True, hat="kerchief", hat_col="#ffd36b") + person(1250, 870, 1.05, "#8a5aa8", skirt=True, hat="kerchief", hat_col="#e8d8c0")
    b += think(470, 270, 330, 220, (360, 260)) + shirt(470, 270, 1.3, "#8cc8ff", "#5a9ae0")
    return svg(b, *SUMMER)


@pic("27_len_tkut", "A winter evening in the cottage: the sisters spin flax into thread at their wheels, Father weaves cloth on the loom, and Tanya watches the little shuttle run",
     [[.55, .55], [.2, .65], [.85, .65]])
def p27():
    r = R(27); b = f'<rect width="1600" height="900" fill="#ffe0b0"/>' + "".join(f'<rect x="{x}" y="0" width="4" height="900" fill="#d8a868" opacity=".4"/>' for x in range(0, 1600, 120)) + f'<rect y="700" width="1600" height="200" fill="#c88a50"/>'
    b += window(1240, 100, 240, 280, "#1f2f5a") + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>' for x, y in ((1290, 160), (1350, 240), (1420, 180), (1320, 320), (1440, 300))) + glow(780, 360, 520, .35)
    b += f'<rect x="560" y="260" width="520" height="480" rx="14" fill="none" stroke="#8a5a3a" stroke-width="26"/>' + "".join(f'<path d="M{x} 280 V560" stroke="#fffaf0" stroke-width="4"/>' for x in range(600, 1050, 26)) + f'<rect x="590" y="560" width="460" height="150" fill="#f4ecd8"/><path d="M590 600 H1050 M590 640 H1050 M590 680 H1050" stroke="#d8c8a8" stroke-width="3"/>'
    b += f'<ellipse cx="830" cy="560" rx="70" ry="12" fill="#a8683a"/>' + person(830, 830, 1.0, "#6a8a5a", hat=None, beard="#8a6a4a", hair="#8a6a4a", lh=(-80, -150), rh=(80, -150))
    for x in (230, 1180):
        b += f'<g transform="translate({x} 830)"><circle cx="90" cy="-90" r="80" fill="none" stroke="#8a5a3a" stroke-width="14"/><path d="M90 -170 V-10 M10 -90 H170 M34 -146 L146 -34 M34 -34 L146 -146" stroke="#8a5a3a" stroke-width="6"/><rect x="60" y="-20" width="12" height="20" fill="#8a5a3a"/></g>'
    b += person(250, 840, .95, "#c0648a", skirt=True, hat="kerchief", hat_col="#e8d8c0", lh=(-40, -110), rh=(100, -110)) + person(1330, 840, .95, "#4a9ac8", skirt=True, hat="kerchief", hat_col="#ffd36b", lh=(-40, -110), rh=(100, -110))
    b += person(650, 860, .6, "#e0364a", skirt=True, hat="kerchief", hat_col="#ffd36b", mood="smile")
    return svg(b, "#ffe0b0", "#fff0d8")


@pic("28_rubashki", "At Christmas Tanya and little Vasya stand in the snow in their new shirts, white as snow, beside a decorated fir tree, while Mother and the sisters smile proudly",
     [[.5, .55], [.3, .6], [.75, .5]], "snow")
def p28():
    r = R(28); b = cloud(300, 130, 1.2, "#f4f8fc") + snowfall_ground(580) + pine(220, 690, 440, "#3f9a5e", True) + pine(1420, 700, 460, "#4aa968", True) + izba(1030, 640, 320, 180, .85)
    b += pine(800, 770, 520, "#2f8a52") + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x, y, c in ((760, 520, "#e0364a"), (840, 560, "#ffd36b"), (780, 610, "#4a8fd0"), (850, 650, "#e0364a"), (730, 660, "#ffd36b"))) + f'<path d="M800 260 l12 30 l32 2 l-26 20 l10 32 l-28 -18 l-28 18 l10 -32 l-26 -20 l32 -2 Z" fill="#ffd36b"/>'
    b += person(560, 850, .9, "#f4f6ff", skirt=True, hat="kerchief", hat_col="#e0364a", hair="#6a3f24", belt="#e0364a") + person(1000, 860, .7, "#f4f6ff", hat="cap", hat_col="#e0364a", belt="#e0364a", pants="#6a5040")
    b += person(300, 860, 1.0, "#8a5aa8", skirt=True, hat="kerchief", hat_col="#e8d8c0") + person(1300, 860, .95, "#c0648a", skirt=True, hat="kerchief", hat_col="#ffd36b")
    b += lbl(800, 160, "Merry Christmas!", 66, "#c0364a")
    return svg(b, "#d8e8f4", "#f4f8fc")


@pic("23a_mitya_vesna", "Spring: Mitya runs through a green meadow full of flowers after bright butterflies, a bunch of picked flowers in his hand",
     [[.45, .55], [.7, .35], [.25, .7]])
def p23a():
    r = R(231); b = cloud(300, 130, 1.2) + sun(1420, 130, 58) + hills(540, "#b0e090", "#98d078", "#cceaa8") + f'<path d="M0 640 Q800 590 1600 650 V900 H0 Z" fill="#8cd070"/>' + flowers(r, 120, 0, 1600, 660, 890)
    b += tree(160, 640, 380, "#c8e8a0", fruit="#ffb0c0") + tree(1480, 650, 340, "#c8e8a0", fruit="#ffe0ec")
    b += person(700, 850, 1.3, "#4a8fd0", hat="cap", hat_col="#c8864a", lh=(-90, -150), rh=(80, -100)) + "".join(butterfly(x, y, k, c, c2) for x, y, k, c, c2 in ((960, 480, 1.4, "#ff8fa8", "#ffd36b"), (1130, 380, 1.1, "#8cc8ff", "#fff"), (880, 360, 1.0, "#ffd36b", "#ff8fa8"), (1260, 560, 1.3, "#b78cff", "#ffd36b")))
    b += lbl(500, 250, "How lovely spring is!", 56, "#4a8a3a")
    return svg(b, *SUMMER)


@pic("23b_mitya_leto", "Summer haymaking: Mitya tumbles in sweet-smelling hay beside round haystacks while his father mows, and a river with a fishing rod shines nearby",
     [[.5, .6], [.25, .6], [.8, .5]])
def p23b():
    r = R(232); b = cloud(300, 130, 1.2) + sun(1420, 130, 70) + hills(540, "#e8d870", "#d8c458", "#e8e090") + f'<path d="M0 640 Q800 590 1600 650 V900 H0 Z" fill="#e0cc68"/>'
    b += f'<path d="M0 560 Q400 520 800 560 T1600 540 V620 Q1100 650 800 620 T0 640 Z" fill="#7ac4e8"/>' + haystacks(r, ((260, 800, 1.5), (1380, 780, 1.4), (1000, 830, 1.1))) + flowers(r, 30, 0, 1600, 700, 890, ("#fff", "#ff8fa8"))
    b += f'<g transform="rotate(-18 780 840)">' + person(780, 860, .8, "#4a8fd0", hat="cap", hat_col="#c8864a", lh=(-80, -140), rh=(80, -140)) + '</g>' + person(560, 850, 1.3, "#6a8a5a", hat="fur", hat_col="#e8d8a0", beard="#d8d2c4", lh=(-90, -120), rh=(100, -60))
    b += f'<path d="M1240 560 L1300 380" stroke="#8a5a3a" stroke-width="7"/><path d="M1300 380 Q1340 440 1330 540" stroke="#fff" stroke-width="3" fill="none"/>' + lbl(800, 250, "Today I had the best fun ever!", 56, "#c0642a")
    return svg(b, *SUMMER)
