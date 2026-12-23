#!/usr/bin/env python3
"""Tolstoy, "Childhood", episode 2: eight extra scenes (use helpers from ep2.py). Run from the book folder: python3 art_src/ep2x.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep2 import *


def x10_gentleman():
    d, b = sky("#f4e8cc", "#fbf2dc")
    b += wall("#e8dcc0", "#d8c8a0", 650, "#b08a58", "#8a6a3a")
    b += "".join(window(x, 80, 180, 360, "#bcd0e8", "#f4ecd8", curtain="#8a4a5a") for x in (130, 1290))
    b += '<rect x="560" y="90" width="480" height="340" fill="#c89a3a"/><rect x="580" y="110" width="440" height="300" fill="#d8e4ec"/><path d="M580 410 L1020 110 V150 L620 410Z" fill="#fff" opacity=".5"/>'  # gilt mirror
    b += f'<path d="M800 0 V60" stroke="#c89a3a" stroke-width="5"/><path d="M720 90 Q800 124 880 90" stroke="#c89a3a" stroke-width="8" fill="none"/>'
    # Papa in the middle, tall, admired
    b += hum(800, 800, 2.3, "man", BROWN, hair="#6a4a2e", arms=[(-70, -130), (60, -150)])
    for x, flipf, c, h in ((420, False, "#3a4a6a", "#2a1d1a"), (560, False, "#4a4a3a", "#8a8a8a"), (1040, True, "#2a3a5a", "#4a3426"), (1180, True, "#5a3a4a", "#2a1d1a")):
        b += hum(x, 820, 1.7, "man", c, hair=h, flip=flipf, arms=[(-26, -80), (30, -70)])
    for x, c, f in ((300, "#c8788a", False), (1300, "#7a9ac0", True), (1440, "#8aa860", True)):
        b += hum(x, 840, 1.7, "woman", c, hair="#3a2a22", flip=f, arms=[(-28, -84), (30, -70)])
    return svg(b, d)


def x11_karl_closeup():
    d, b = sky("#4a3428", "#5a4030")
    b += wall("#6a4838", "#7a5444", 700, "#4a3024") + window(1150, 60, 320, 420, "#2c3a66", "#c8b898")
    b += glow(500, 420, 700, .35)
    b += hum(560, 900, 5.0, "man", BLUE, hair="#9a9a9a", arms=[(-14, -112), (42, -52)])
    b += '<path d="M470 400 q18 14 6 54" stroke="#9ac4e8" stroke-width="7" fill="none"/>' + f'<g transform="translate(900 560) rotate(-8)"><rect x="-120" y="-90" width="240" height="190" fill="{PAPER}"/>' + "".join(f'<rect x="-96" y="{-62+i*28}" width="{150-i*8}" height="7" fill="#8a7a62"/>' for i in range(6)) + '<rect x="30" y="76" width="50" height="8" fill="#8a7a62"/></g>'
    b += hum(1200, 900, 4.0, "man", BROWN, hair="#3a2a22", flip=True, arms=[(-30, -70), (-70, -96)])
    return svg(b, d)


def x12_grisha_sobs():
    d, b = sky("#0e1428", "#1a2240")
    b += '<rect width="1600" height="900" fill="#1c1e32"/><rect y="560" width="1600" height="340" fill="#2a2018"/>' + "".join(f'<rect y="{y}" width="1600" height="3" fill="#1a1410"/>' for y in range(600, 900, 50))
    b += '<polygon points="480,0 1020,0 1400,900 300,900" fill="#dfe7ff" opacity=".13"/>'
    # Grisha prostrate, forehead on the floor
    b += '<g transform="translate(800 760)"><path d="M-200 0 Q-180 -150 -60 -180 Q60 -200 150 -120 Q200 -70 220 0Z" fill="#ece6d8"/><circle cx="-190" cy="-20" r="46" fill="#e8c9a5"/><path d="M-240 -30 Q-236 -80 -190 -70 Q-150 -66 -160 -30Q-190 -50 -240 -30Z" fill="#8a8a8a"/><path d="M-100 -150 Q-170 -60 -150 10" stroke="#ece6d8" stroke-width="40" stroke-linecap="round" fill="none"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{-120-abs(x+10)*.2}" rx="11" ry="6" fill="none" stroke="#5a5a62" stroke-width="3"/>' for x in (-60, -30, 0, 30, 60)) + '<circle cx="-168" cy="30" r="5" fill="#9ac4e8"/></g>'
    b += '<rect x="560" y="770" width="12" height="150" fill="#6a4a2e" transform="rotate(80 560 770)"/>' + '<g transform="translate(1180 800)"><rect x="-12" y="-30" width="24" height="30" fill="#c89a3a"/><path d="M0 -70 q-12 20 0 38 q12 -14 0 -38" fill="#ffd068"/></g>' + glow(1180, 740, 300, .5)
    b += '<polygon points="1560,0 1600,0 1600,900 1480,900" fill="#05060b"/><g transform="translate(1520 900)"><circle cx="0" cy="-350" r="44" fill="#05060b"/><path d="M-60 -250 Q-60 -310 0 -310 Q60 -310 60 -250 L70 0 H-70Z" fill="#05060b"/></g>'
    b += '<rect width="1600" height="12" fill="#05060b"/>'
    return svg(b, d)


def x13_freedom_paper():
    d, b = sky("#e8dcc0", "#f0e6cc")
    b += wall("#c8b48a", "#d4c098", 660, "#8a6a48", "#6a4a34") + window(1150, 80, 300, 400, "#bcd0e8", "#f4ecd8", curtain="#b8505a")
    b += icons(200, 190, 1.4, False)
    b += '<rect x="560" y="500" width="260" height="22" fill="#6a3f2e"/><rect x="580" y="522" width="18" height="138" fill="#5a3420"/><rect x="780" y="522" width="18" height="138" fill="#5a3420"/>'.replace('y="522"', 'y="522"')
    b += hum(560, 800, 2.1, "woman", PALE, hair="#3a2a22", arms=[(-70, -150), (-50, -120)]) + f'<rect x="438" y="640" width="70" height="90" fill="{PAPER}" stroke="#b9a98a" stroke-width="3" transform="rotate(-8 470 680)"/><circle cx="478" cy="700" r="10" fill="#c43a2a"/>'.replace('x="438" y="640"', 'x="448" y="600"').replace('cx="478" cy="700"', 'cx="486" cy="660"')
    # the door slams: Natalya leaving angrily
    b += f'<rect x="1000" y="190" width="170" height="470" fill="#5a3a2c"/><rect x="1016" y="206" width="138" height="200" fill="#6a4a38"/><rect x="1016" y="426" width="138" height="200" fill="#6a4a38"/>'
    b += hum(900, 800, 2.1, "old", "#5a4a68", hat=("scarf", "#e8e0d0"), apron="#e8e0d0", arms=[(-50, -120), (40, -140)], flip=False)
    b += '<g stroke="#8a7a62" stroke-width="5" fill="none" opacity=".7"><path d="M1190 380 l30 -10 M1190 420 l36 0 M1190 460 l30 10"/></g>'
    return svg(b, d)


def x14_coachmen():
    d, b = sky("#a8c4d8", "#f0e4c4")
    b += hills(430, "#b8b070", 31, 50) + ground(560, "#a89a5a", "#8e8248") + '<rect y="560" width="1600" height="340" fill="#c8b48a" opacity=".6"/>'
    b += '<rect x="0" y="260" width="400" height="300" fill="#ecdcb4"/><polygon points="-20,260 200,170 420,260" fill="#8a4a38"/>' + "".join(f'<rect x="{x}" y="320" width="76" height="110" fill="#46628a"/>' for x in (60, 250))
    b += carriage(700, 820, 1.7, "#34508c")
    b += '<rect x="880" y="740" width="320" height="10" fill="#5a3a2c" transform="rotate(-4 880 740)"/>'
    # old coachman with the shaft, young coachman with whip
    b += hum(1000, 880, 1.9, "man", "#6a5a46", pants="#4a3a2a", hair="#d8d8d0", hat=("cap", "#3a2a22"), arms=[(-60, -110), (-76, -80)])
    b += hum(1320, 880, 2.0, "man", "#f4f0e4", pants="#3a2e2a", hair="#e0c48a", hat=("top", "#1a1412"), arms=[(-52, -90), (60, -60)]) + '<path d="M1384 800 q60 20 40 80" stroke="#c8a060" stroke-width="5" fill="none"/>'
    b += '<rect x="1240" y="760" width="26" height="14" fill="#c4432e" transform="rotate(20 1250 767)"/>'
    b += horse(1480, 820, .6, "#6a4228", flip=True)
    b += "".join(hum(x, 560 + (i % 2) * 30, .8, k, c, hat=("scarf", "#c8505a") if k == "woman" else None) for i, (x, k, c) in enumerate(((90, "man", "#6a5a4a"), (160, "woman", "#9a5a4a"), (230, "man", "#4a5a4a"), (300, "woman", "#5a6a8a"))))
    b += "".join(hum(x, 600, .55, "boy", "#8a6a5a") for x in (350, 400))
    return svg(b, d)


def x14_inside_carriage():
    d, b = sky("#2a2018", "#3a2a20")
    b += '<rect width="1600" height="900" fill="#3a2820"/><rect y="640" width="1600" height="260" fill="#4a3226"/>' + "".join(f'<rect x="{x}" y="0" width="4" height="900" fill="#2a1c16"/>' for x in range(60, 1600, 120))
    # opening in the hood: bright porch beyond
    b += '<path d="M360 80 Q800 -20 1240 80 L1180 640 L420 640Z" fill="#b8d0e0"/><path d="M360 80 Q800 -20 1240 80" stroke="#1a1210" stroke-width="30" fill="none"/>'
    b += '<rect x="600" y="300" width="400" height="340" fill="#ecdcb4"/><rect x="740" y="400" width="120" height="240" fill="#5a3a2c"/><polygon points="570,300 800,210 1030,300" fill="#8a4a38"/>'
    b += hum(800, 640, 1.9, "woman", PALE, hair="#3a2a22", arms=[(-30, -100), (30, -100)]) + '<path d="M785 500 q-6 30 -2 50" stroke="#5a8ad0" stroke-width="10" fill="none"/>'
    b += '<path d="M0 0 H440 Q380 300 400 640 L0 900Z M1600 0 H1160 Q1220 300 1200 640 L1600 900Z" fill="#1a1210"/>'
    # boy huddled in scarf at the back seat, seen from behind
    b += '<g transform="translate(260 900)"><path d="M-170 0 Q-170 -180 0 -200 Q170 -180 170 0Z" fill="#5a4a38"/><circle cx="0" cy="-250" r="64" fill="#8a5a30"/><path d="M-110 -200 Q0 -150 110 -200 L120 -170 Q0 -110 -120 -170Z" fill="#c8506a"/></g>'
    b += '<rect x="0" y="780" width="1600" height="120" fill="#2a1c16"/><rect x="1180" y="620" width="300" height="280" rx="20" fill="#6a4a38"/>'
    return svg(b, d)


def x16_shirtfront():
    d, b = sky("#e8dcc0", "#f0e6cc")
    b += wall("#c8b48a", "#d4c098", 680, "#8a6a48", "#6a4a34")
    # classroom behind: desk, map, blackboard
    b += '<rect x="120" y="120" width="360" height="260" fill="#2e4a3a"/><rect x="120" y="120" width="360" height="260" fill="none" stroke="#6a4a30" stroke-width="12"/><path d="M180 200 H400 M180 250 H340 M180 300 H380" stroke="#e8e8e0" stroke-width="4" opacity=".6"/>'
    b += '<rect x="580" y="560" width="420" height="22" fill="#6a3f2e"/><rect x="600" y="582" width="18" height="118" fill="#5a3420"/><rect x="960" y="582" width="18" height="118" fill="#5a3420"/>' + book(660, 560, 120, 28, "#3a5a6a") + book(820, 560, 100, 24)
    # carried blue frock
    b += '<g transform="translate(850 420)"><path d="M-50 0 L-30 -80 Q0 -96 30 -80 L50 0 L36 160 L-36 160Z" fill="#34508c"/><path d="M-30 -80 L-60 -40 M30 -80 L60 -40" stroke="#34508c" stroke-width="16"/></g>'.replace("translate(850 420)", "translate(850 300)")
    # door leading down with the maid and starched shirt-front
    b += '<rect x="1150" y="140" width="260" height="540" fill="#5a3a2c"/><rect x="1166" y="156" width="228" height="520" fill="#1a1410"/><rect x="1166" y="520" width="228" height="156" fill="#2a2018"/>' + "".join(f'<rect x="{1166+i*40}" y="{600+i*10}" width="190" height="10" fill="#5a4a3a"/>' for i in range(3))
    b += hum(1280, 800, 2.1, "woman", "#6a6a82", hair="#5a3a22", hat=("scarf", "#e8e0d0"), apron="#f1e6cc", arms=[(-70, -66), (-64, -82)]) + '<g transform="translate(1136 650) rotate(-6)"><rect x="-40" y="-50" width="80" height="110" fill="#fff"/><circle cx="0" cy="-20" r="6" fill="#c89a3a"/><circle cx="0" cy="10" r="6" fill="#c89a3a"/><circle cx="0" cy="40" r="6" fill="#c89a3a"/></g>'
    b += hum(900, 820, 1.7, "boy", "#6a4430", hair="#8a5a30", arms=[(-30, -70), (-60, -90)]) + "".join(f'<circle cx="{900+dx}" cy="{820-70*1.7}" r="3.5" fill="#c89a3a"/>' for dx in (-6, 6)) + '<path d="M870 700 V800" stroke="#c89a3a" stroke-width="0"/>'
    return svg(b, d)


def x16_reading_poem():
    d, b = sky("#e8dcc0", "#f4ead4")
    b += wall("#d8c8a0", "#c8b88a", 640, "#a87a48", "#8a6a3a") + window(130, 70, 240, 420, "#bcd0e8", "#f4ecd8", curtain="#b8505a") + window(1230, 70, 240, 420, "#bcd0e8", "#f4ecd8", curtain="#b8505a")
    b += icons(800, 160, 1.3)
    # grandmother in the Voltaire armchair reading
    b += '<g transform="translate(800 820)"><rect x="-190" y="-300" width="380" height="300" rx="40" fill="#7a3a42"/><rect x="-230" y="-460" width="460" height="330" rx="60" fill="#8a4650"/><rect x="-250" y="-190" width="70" height="190" rx="20" fill="#6a2e38"/><rect x="180" y="-190" width="70" height="190" rx="20" fill="#6a2e38"/></g>'
    b += bust(800, 700, 2.2, "#2a2a32", "#d8d8d0", hat=("scarf", "#f4efe4"), arms=[(-52, -70), (52, -70)], woman=False) + f'<g transform="translate(800 590) rotate(-4)"><rect x="-70" y="-30" width="140" height="100" fill="{PAPER}"/>' + "".join(f'<rect x="-52" y="{-12+i*16}" width="{100-i*10}" height="4" fill="#8a7a62"/>' for i in range(5)) + '</g>'
    # the boy facing her, hunched, seen from behind; Papa smiling and others
    b += hum(560, 890, 2.2, "boy", "#6a4430", hair="#8a5a30", arms=[(-26, -60), (26, -60)])
    b += hum(300, 840, 1.9, "man", BROWN, hair="#3a2a22", arms=[(-26, -84), (40, -90)]) + hum(1060, 840, 1.9, "man", BLUE, hair="#9a9a9a", flip=True) + hum(1230, 860, 1.5, "boy", "#6a4430", hair="#8a5a30", flip=True)
    return svg(b, d)

FILES = {"10x1_old_gentleman": x10_gentleman, "11x1_karl_bill": x11_karl_closeup, "12x1_grisha_sobs": x12_grisha_sobs, "13x1_free_paper": x13_freedom_paper,
         "14x1_coachmen": x14_coachmen, "14x2_inside_carriage": x14_inside_carriage, "16x1_starched_shirtfront": x16_shirtfront, "16x2_poem_read": x16_reading_poem}

if __name__ == "__main__":
    for n, f in FILES.items():
        open(os.path.join(OUT, n + ".svg"), "w").write(f())
    print(len(FILES), "pictures")
