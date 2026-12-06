"""Pictures 13-23 of "Krylov's Fables for Children": the rest of part III and part IV."""
from krylov_kit import *
import krylov_kit as K
SUMMER = ("#bfe9ff", "#fff6e6")


@pic("13_lion_mouse", "A kind golden lion sits by his tree and a tiny mouse on a root politely asks if she may live in the hollow nearby", [[.35, .6], [.72, .75], [.5, .35]], "leaves")
def p13():
    r = R(13)
    b = sunny(r, y=620, trees=False) + U.forest(r, 560, n=10, hmin=300, hmax=420) + f'<path d="M0 700 Q800 650 1600 720 V900 H0 Z" fill="#9ad070"/>'
    b += f'<path d="M1000 800 Q1020 500 1060 380 L1160 380 Q1200 500 1220 800 Z" fill="#8a5a3a"/><ellipse cx="1110" cy="620" rx="40" ry="64" fill="#3a2a22"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#5fae6a"/>' for x, y, rr in ((1110, 330, 170), (960, 400, 120), (1260, 400, 120)))
    b += lion(420, 830, 2.3, 1) + mouse(880, 830, 2.3, 1) + flowers(r, 25, 0, 1600, 770, 890)
    return svg(b, *SUMMER)


@pic("14_mouse_rat", "A little mouse runs in with the news to a wise grey rat by a hole in a cosy cellar wall, and they talk it over together", [[.4, .7], [.7, .7], [.55, .4]], "flicker")
def p14():
    b = room("#f0dcc0", "#c8965a", 700, False)
    b += f'<path d="M0 0 H1600 V120 H0 Z" fill="#d8b890" opacity=".6"/><path d="M1100 700 Q1100 560 1230 560 Q1360 560 1360 700 Z" fill="#6a4a3a"/><path d="M1130 700 Q1130 590 1230 590 Q1330 590 1330 700 Z" fill="#2a1a12"/>'
    b += f'<g transform="translate(300 300)"><rect x="-70" y="-30" width="140" height="170" rx="12" fill="#c8864a"/><rect x="-60" y="-20" width="120" height="150" rx="8" fill="#ffe9a0"/><circle cx="0" cy="55" r="48" fill="#ffd36b"/></g>'
    b += mouse(520, 810, 3.0, 1) + rat(1000, 810, 2.6, -1) + cheese(240, 860, 1.6)
    b += glow(300, 360, 260, .6)
    return svg(b, "#f0dcc0", "#fff0d8")


@pic("15_wolf_crane", "A grey wolf sits with his mouth open politely and a tall crane gently reaches in with her long beak to help, in a green wood", [[.55, .45], [.25, .7], [.8, .6]], "leaves")
def p15():
    r = R(15)
    b = sunny(r, y=620, trees=False) + U.forest(r, 580, n=10, hmin=260, hmax=400) + f'<path d="M0 700 Q800 660 1600 720 V900 H0 Z" fill="#9ad070"/>'
    b += wolf(430, 830, 2.4, 1, "#9aa0b0", "smile") + crane(900, 850, 1.7, -1) + flowers(r, 25, 0, 1600, 760, 890) + sparkles(r, 6, 600, 900, 300, 600, "#fff6c0")
    return svg(b, *SUMMER)


@pic("16_siskin_dove", "A small yellow-green siskin looks out of a little net-covered box while a young grey dove stands beside it, chuckling and puffed up with pride", [[.4, .55], [.7, .6], [.5, .85]], "leaves")
def p16():
    r = R(16)
    b = meadow(r, 640)
    b += f'<g transform="translate(520 830)"><rect x="-140" y="-190" width="280" height="190" rx="22" fill="#e8c890" stroke="#8a5a2a" stroke-width="8"/>' + "".join(f'<path d="M{x} -190 V0" stroke="#8a5a2a" stroke-width="5"/>' for x in range(-100, 120, 40)) + "".join(f'<path d="M-140 {y} H140" stroke="#8a5a2a" stroke-width="4"/>' for y in (-140, -90, -40)) + '</g>'
    b += siskin(510, 790, 1.9, -1) + dove(1000, 850, 2.4, -1) + U.butterfly(1250, 420, 1.5)
    return svg(b, *SUMMER)


@pic("17_donkey_nightingale", "A nightingale sings on a blossoming branch with golden notes drifting around, while a grey donkey listens with big ears, a shepherd and sheep nearby", [[.35, .35], [.7, .7], [.5, .8]], "leaves")
def p17():
    r = R(17)
    b = meadow(r, 620) + tree(420, 700, 720, "#ffb0c8") + tree(1500, 700, 520, "#6cc072")
    b += f'<path d="M360 360 q140 -10 250 20" stroke="#9a6a46" stroke-width="20" fill="none" stroke-linecap="round"/>' + nightingale(540, 372, 1.7, 1) + notes_(r, 10, 600, 1100, 220, 520)
    b += donkey(980, 840, 1.9, -1) + U.goat(1300, 840, 1.0, -1, "#fffaf0") + lamb(1200, 850, 1.1, -1)
    return svg(b, *SUMMER)


@pic("18_cat_cook", "In a cosy kitchen a round cook in a tall white hat wags a spoon at a grey cat, who sits happily with his chicken and listens to the long speech", [[.7, .6], [.3, .7], [.5, .35]], "flicker")
def p18():
    b = room("#fff0d8", "#d99a5e", 700, True, 140)
    b += f'<rect x="1000" y="470" width="520" height="40" rx="10" fill="#c8864a"/><rect x="1020" y="510" width="40" height="260" fill="#a8683a"/><rect x="1460" y="510" width="40" height="260" fill="#a8683a"/>'
    b += f'<ellipse cx="1240" cy="458" rx="90" ry="26" fill="#fff" stroke="#d8c8a8" stroke-width="5"/><ellipse cx="1240" cy="440" rx="62" ry="34" fill="#e8a45a"/><path d="M1190 452 q50 20 100 0" stroke="#c8782a" stroke-width="5" fill="none"/>'
    b += cat(1050, 860, 1.7, -1, "#a9b0bc") + person(420, 860, 1.7, "#fff", pants="#6a5040", hat="cap", hat_col="#fff", hair="#8a5a3a", mood="smile", lh=(-90, -130), rh=(96, -150), belt="#e0a020")
    b += f'<g transform="translate(520 690) rotate(-30)"><rect x="-6" y="-70" width="12" height="90" rx="6" fill="#c8864a"/><ellipse cx="0" cy="-86" rx="24" ry="30" fill="#c8864a"/></g>'
    b += f'<g transform="translate(1060 800)"><ellipse cx="0" cy="0" rx="60" ry="14" fill="#fff" stroke="#d8c8a8" stroke-width="4"/><ellipse cx="0" cy="-16" rx="42" ry="22" fill="#e8a45a"/></g>'
    return svg(b, "#fff0d8", "#fff6e6")


@pic("19_two_dogs", "A fluffy little white dog sits on a soft cushion in a window and a shaggy yard dog wags his tail outside by the fence, and they chat happily", [[.35, .45], [.7, .75], [.5, .8]], None)
def p19():
    r = R(19)
    b = cloud(300, 130, 1.1) + sun(1450, 130, 56) + f'<rect y="540" width="1600" height="360" fill="#9ad070"/>'
    b += f'<rect x="150" y="150" width="700" height="560" rx="14" fill="#e8b078"/>' + "".join(f'<path d="M150 {y} H850" stroke="#c8864a" stroke-width="5"/>' for y in range(190, 710, 40))
    b += f'<rect x="270" y="250" width="460" height="330" rx="16" fill="#bfe9ff" stroke="#fff" stroke-width="16"/><path d="M500 250 V580 M270 415 H730" stroke="#fff" stroke-width="8"/>'
    b += f'<rect x="240" y="570" width="520" height="30" rx="8" fill="#fff"/><ellipse cx="500" cy="556" rx="150" ry="30" fill="#ff9cac"/><ellipse cx="500" cy="548" rx="120" ry="20" fill="#ffc0c8"/>'
    b += U.dog(500, 560, 1.15, col="#fffdf6", spot="#e8e0d8", flip=1, mood="happy")
    b += fence(900, 1600, 760, 110) + U.dog(1180, 850, 1.7, col="#b08a5a", spot="#fff", flip=-1, mood="happy")
    b += flowers(r, 20, 0, 1600, 800, 890)
    return svg(b, *SUMMER)


@pic("20_museum_elephant", "A cheerful man with a magnifying glass studies a tiny ladybird in a museum, while a big kind elephant stands right behind him and he does not notice", [[.4, .6], [.75, .55], [.3, .8]], None)
def p20():
    r = R(20)
    b = f'<rect width="1600" height="900" fill="#fdf1dc"/><rect y="700" width="1600" height="200" fill="#e8c890"/><path d="M0 700 H1600" stroke="#b07a42" stroke-width="8"/>'
    for x, c1, c2 in ((120, "#ff8fa8", "#ffd36b"), (370, "#8fd0f4", "#fff"), (620, "#c78cff", "#ffd36b")):
        b += f'<rect x="{x}" y="160" width="190" height="250" rx="12" fill="#fff" stroke="#c8864a" stroke-width="10"/>' + U.butterfly(x + 95, 300, 1.6, c1, c2)
    b += f'<rect x="880" y="190" width="600" height="210" rx="12" fill="#fff" stroke="#c8864a" stroke-width="10"/>' + U.bee(980, 300, 1.4, 1) + U.butterfly(1180, 300, 1.4) + U.bee(1380, 300, 1.4, -1)
    b += elephant(1120, 850, 1.2, -1) + person(520, 870, 1.4, "#4a8fd0", hat="fur", hat_col="#8a5a3a", beard="#d8d2c4", mood="smile", lh=(-20, -150), rh=(80, -140))
    b += f'<g transform="translate(640 700)"><circle cx="0" cy="0" r="40" fill="#e8f6ff" fill-opacity=".55" stroke="#6a5a4a" stroke-width="8"/><path d="M28 28 L70 70" stroke="#6a5a4a" stroke-width="12" stroke-linecap="round"/><circle cx="0" cy="4" r="14" fill="#e0364a"/><circle cx="-4" cy="0" r="3" fill="#2a1a12"/></g>'
    return svg(b, "#fdf1dc", "#fff6e6")


@pic("21_casket", "In a cosy room a wise mechanic with big glasses frowns over a pretty wooden casket, while a little girl simply presses the small catch and it opens", [[.4, .6], [.72, .65], [.55, .35]], "flicker")
def p21():
    b = room("#ffe9c9", "#d99a5e", 700, True, 1200)
    b += f'<rect x="520" y="560" width="520" height="34" rx="10" fill="#c8864a"/><rect x="560" y="594" width="34" height="200" fill="#a8683a"/><rect x="970" y="594" width="34" height="200" fill="#a8683a"/>'
    b += casket(780, 560, 2.0, True)
    b += person(280, 860, 1.4, "#7a5aa8", hat=None, hair="#8a6a4a", beard="#d8d2c4", mood="smile", lh=(40, -130), rh=(100, -150)) + glasses(290, 640, 1.2)
    b += person(1230, 860, .9, "#ff9cac", skirt=True, hat=None, hair="#b0804a", mood="smile", lh=(-60, -120), rh=(-70, -190)) + sparkles(R(21), 10, 650, 900, 330, 520, "#ffd36b")
    return svg(b, "#ffe9c9", "#fff0d8")


@pic("22_two_barrels", "Two friendly barrels travel along a country road, one bumping and clattering in a cloud of dust and the other rolling along quietly, and a passer-by steps aside", [[.35, .65], [.7, .65], [.5, .5]], None)
def p22():
    r = R(22)
    b = meadow(r, 600) + f'<path d="M-100 780 Q500 650 1000 720 T1700 700 V900 H-100 Z" fill="#e8c890"/>'
    b += f'<path d="M80 830 Q500 760 900 800" stroke="#fff" stroke-width="5" fill="none" opacity=".4"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#d8c090" opacity=".7"/>' for x, y, rr in ((260, 780, 40), (190, 800, 30), (140, 760, 26), (320, 740, 22)))
    b += barrel_(300, 830, 1.9, False, -8) + barrel_(900, 850, 1.9, True, 0) + person(1380, 860, 1.0, "#d8506a", skirt=True, hat="kerchief", hat_col="#fff6e6", flip=-1)
    b += f'<g fill="#ffb02e"><path d="M180 520 l30 -20 l-8 32 l36 -4 l-34 30 Z" opacity=".9"/></g>'
    return svg(b, *SUMMER)


@pic("23_kite_butterfly", "A paper kite with a smiling face soars high on its string above a field, and a little butterfly dances freely down below among the flowers", [[.65, .25], [.35, .75], [.75, .7]], "leaves")
def p23():
    r = R(23)
    b = cloud(300, 150, 1.2) + cloud(1000, 300, 1.0) + cloud(1400, 120, 1.0) + hills(650, "#a8d878", "#8cc868", "#c4e8a0") + flowers(r, 60, 0, 1600, 700, 890)
    b += f'<path d="M1160 270 Q1000 520 880 760" stroke="#8a6a3a" stroke-width="4" fill="none"/>' + kite_(1160, 230, 1.0, -14, True)
    b += person(860, 870, .7, "#4a8fd0", hat="cap", hat_col="#e0564a", mood="smile", lh=(40, -190), rh=(60, -200)) + U.butterfly(440, 640, 3.0, "#ff8fa8", "#ffd36b")
    b += f'<path d="M380 700 q-40 60 -10 120" stroke="#fff" stroke-width="4" fill="none" stroke-dasharray="10 10" opacity=".7"/>'
    return svg(b, *SUMMER)
