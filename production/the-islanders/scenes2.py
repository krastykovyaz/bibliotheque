"""Pictures for parts VIII-XVI of The Islanders"""
from art_lib import *
from scenes1 import lying_campbell, boxer, DAY1, DAY2


def s8_newspaper():
    d, b = room("#cdbf9a", "#d9cba6", "#6a4a38", 760)
    b += table(740, 120, 1480, "#7a4a34") + f'<rect x="330" y="120" width="940" height="640" fill="#ece4cc" transform="rotate(-2 800 440)"/>'
    b += '<g transform="rotate(-2 800 440)"><text x="800" y="220" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="64" fill="#17141c">THE JESMOND STAR</text><rect x="400" y="240" width="800" height="5" fill="#17141c"/>'
    b += '<text x="800" y="330" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="52" fill="#17141c">AN EXTRAORDINARY OCCURRENCE</text><text x="800" y="395" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="52" fill="#17141c">AT THE BOXING HALL!</text><text x="800" y="450" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="34" fill="#4a3a30">An Aristocrat Boxer</text>'
    b += "".join(f'<rect x="{410+(j%2)*405}" y="{490+(j//2)*24}" width="{380-(j%3)*40}" height="6" fill="#6a5a4a"/>' for j in range(14)) + '</g>'
    b += mrs(190, 820, 1.4) + vicar(1420, 830, 1.45, hat=False)
    return svg(b, d)


def s8_meeting():
    d, b = room("#cdbf9a", "#d8c9a2", "#6a4a38", 700)
    b += f'<rect x="560" y="80" width="480" height="420" fill="{WHITE}" stroke="#8a7a5a" stroke-width="6"/>' + "".join(f'<rect x="{600}" y="{120+j*22}" width="{380-(j%4)*40}" height="7" fill="#6a5a4a"/>' for j in range(16)) + table(640, 520, 1080, "#7a4a34")
    b += vicar(800, 700, 1.6) + mac(300, 810, 1.6) + lady_pink(150, 810, 1.5) + lady_pink(480, 810, 1.5, "#8fb0d8") + lady_pink(1180, 810, 1.5, "#8fb0d8") + mrs(1300, 810, 1.55, flip=-1) + lady(1470, 820, 1.4, flip=-1)
    b += f'<rect x="1260" y="470" width="90" height="12" fill="#cde2f4" transform="rotate(-20 1300 470)"/>'
    return svg(b, d)


def s9_pug_kiss():
    d, b = room("#cdb8a0", "#d9c8b0", "#7a4a38", 720)
    b += f'<rect x="120" y="160" width="360" height="580" fill="#7a5a74"/><rect x="140" y="180" width="320" height="30" fill="#a8863a"/>' + fireplace(1100, 240, False, 340)
    b += didi(520, 830, 2.0) + vicar(1120, 830, 1.8, hat=False) + pug(740, 560, .8, flip=-1) + f'<path d="M640 600 L760 540" stroke="{SKIN}" stroke-width="20" stroke-linecap="round"/>'
    b += '<path d="M1060 380 l-30 -30 M1180 380 l30 -30" stroke="#fff" stroke-width="3" opacity="0"/>'
    return svg(b, d)


def s9_bull():
    d, b = room("#a8a090", "#b8b0a0", "#6a5a48", 720)
    b += rwin(1180, 110, 260, 340) + f'<rect x="120" y="580" width="500" height="150" fill="#6a5a60"/>' + vicar(1130, 830, 1.8, flip=-1) + campbell(520, 830, 1.9, jacket="#5a4a3e") + '<path d="M300 440 q-60 20 -80 70 M770 560 l-90 20" stroke="#fff" stroke-width="6" opacity=".5" fill="none"/>'
    b += f'<g transform="translate(640 560) rotate(30)"><rect x="-26" y="-60" width="52" height="60" fill="{SKIN}"/><rect x="-30" y="-16" width="60" height="22" fill="{SKIN}"/></g>'
    return svg(b, d)


def s10_moon():
    d, b = sky("#0e1630", "#2a3a5a")
    b += stars(R(4), 50, 1600, 400) + f'<circle cx="1050" cy="230" r="150" fill="#f6efd0"/><circle cx="1090" cy="214" r="46" fill="none" stroke="{INK}" stroke-width="8"/><circle cx="1090" cy="214" r="36" fill="#fff" opacity=".35"/><path d="M1090 260 Q1160 400 1100 470" stroke="{INK}" stroke-width="4" fill="none"/>'
    b += f'<circle cx="1008" cy="214" r="10" fill="{INK}"/><circle cx="1090" cy="212" r="10" fill="{INK}"/><path d="M1000 300 Q1050 340 1100 300" stroke="#7a6a4a" stroke-width="7" fill="none"/>'
    b += '<rect y="640" width="1600" height="260" fill="#1a3a2a"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((180, 660, 200, 130, "#24503a"), (620, 700, 220, 120, "#1e4632"), (1180, 690, 240, 130, "#24503a"), (1500, 660, 200, 140, "#1e4632")))
    b += "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#e87a9a"/>' for x, y in ((140, 600), (230, 640), (1130, 630), (1250, 600), (1450, 620), (600, 650)))
    b += '<g fill="#0a0e18"><circle cx="760" cy="760" r="22"/><path d="M730 860 L740 790 Q760 780 780 790 L790 860Z"/><circle cx="830" cy="764" r="22"/><path d="M800 860 L810 794 Q830 784 850 794 L860 860Z"/></g>'
    return svg(b, d)


def s10_picnic():
    d, b = room("#4a3438", "#6a4a48", "#2f6a4a", 640)
    b += fireplace(1160, 200, True, 340) + pug(1330, 180, 1.3) + glow(1330, 440, 420, .12) + '<ellipse cx="760" cy="790" rx="620" ry="90" fill="#3a8a58"/>'
    b += f'<ellipse cx="640" cy="780" rx="120" ry="18" fill="{WHITE}"/>' + "".join(f'<ellipse cx="{x}" cy="768" rx="30" ry="12" fill="#c9c8c0"/>' for x in (580, 640, 700)) + f'<rect x="780" y="690" width="40" height="90" fill="#3a6a3a"/><rect x="826" y="700" width="40" height="80" fill="#3a6a3a"/>'
    b += okelly(420, 800, 1.7) + f'<g transform="translate(950 820) rotate(-90)">{didi(0, 0, 1.4)}</g>' + campbell(1480, 840, 1.2, flip=-1) + f'<g transform="translate(120 800)"><path d="M-24 -130 Q0 -140 24 -130 L36 0 L-36 0 Z" fill="#f2b0b8"/><circle cx="0" cy="-152" r="18" fill="{SKIN}"/><path d="M-20 -156 Q-20 -184 0 -182 Q20 -184 20 -156Z" fill="#7a5238"/><rect x="26" y="-110" width="50" height="60" fill="{WHITE}"/></g>'
    return svg(b, d)


def s10_iron():
    d, b = sky("#c9b8d8", "#efe0e8")
    b += '<rect y="660" width="1600" height="240" fill="#d9d9e2"/><rect y="640" width="1600" height="40" fill="#bcbccb"/>'
    b += f'<path d="M300 540 Q420 380 900 380 L1280 380 Q1420 400 1440 560 L1440 600 L300 600Z" fill="#c9ccd6" stroke="#8a8a9a" stroke-width="6"/><path d="M300 600 H1440 L1480 660 H260Z" fill="#8a8aa2"/><path d="M560 380 Q640 250 800 250 Q960 250 1020 380" fill="none" stroke="#6a6a7a" stroke-width="30"/><path d="M360 520 Q600 440 900 460" stroke="#fff" stroke-width="22" opacity=".7" fill="none"/><circle cx="1300" cy="470" r="22" fill="#e8742a"/>'
    b += "".join(f'<path d="M{x} 650 l{18} -50 l{18} 50z" fill="#b8b8c8"/>' for x in (80, 140, 1520)) + f'<g transform="translate(180 700)"><rect x="-8" y="-60" width="16" height="60" fill="#8a8a9a" transform="rotate(-80 0 0)"/></g>'
    b += campbell(130, 790, .85) + '<path d="M1480 700 Q1560 640 1600 700" stroke="#aaa" stroke-width="3" fill="none"/>'
    return svg(b, d)


def s11_army():
    d, b = sky("#a8d0ee", "#f4f0d8")
    b += '<circle cx="1400" cy="120" r="80" fill="#f8e07a"/>' + terrace(560, 9, 8) + '<rect y="680" width="1600" height="220" fill="#b8b4a8"/>'
    b += "".join(f'<g transform="translate({x} 840)"><rect x="-16" y="-60" width="12" height="60" fill="#1c2c5a"/><rect x="4" y="-60" width="12" height="60" fill="#1c2c5a"/><path d="M-24 -60 L-18 -150 Q0 -160 18 -150 L24 -60Z" fill="#1c2c5a"/><circle cx="0" cy="-170" r="17" fill="{SKIN}"/><path d="M-22 -176 Q0 -208 22 -176Z" fill="#1c2c5a"/><rect x="-22" y="-180" width="44" height="6" fill="#c4372e"/></g>' for x in range(120, 760, 110))
    b += f'<rect x="750" y="480" width="8" height="360" fill="{WOOD}"/><path d="M758 490 H940 V600 H758Z" fill="#c4372e"/><path d="M820 520 l30 50 l30 -50" stroke="{GOLD}" stroke-width="8" fill="none"/>' + f'<circle cx="1000" cy="800" r="50" fill="#e8c14a" stroke="#8a6a2a" stroke-width="8"/>'
    b += f'<g transform="translate(1180 840)"><path d="M-22 -150 Q0 -160 22 -150 L40 0 L-40 0 Z" fill="#1c2c5a"/><circle cx="0" cy="-172" r="20" fill="{SKIN}"/><path d="M-34 -182 Q-34 -218 0 -208 Q34 -218 34 -182 Q10 -196 0 -192 Q-10 -196 -34 -182Z" fill="#1c2c5a"/><path d="M26 -110 L90 -150" stroke="{SKIN}" stroke-width="16"/><rect x="84" y="-170" width="40" height="30" fill="#6a4a34"/></g>'
    b += f'<rect x="1260" y="450" width="130" height="180" fill="#3a5a6a"/><circle cx="1330" cy="400" r="30" fill="{SKIN}"/><path d="M1290 396 Q1330 340 1370 396Z" fill="{WHITE}"/>'
    return svg(b, d)


def s11_armchair():
    d, b = room("#d6c8a0", "#e2d5ae", "#7a4a34", 700)
    b += f'<rect x="520" y="560" width="560" height="200" rx="40" fill="#7a3a3a"/><rect x="560" y="360" width="480" height="260" rx="60" fill="#8a4646"/>' + vicar(800, 700, 0.01)
    b += f'<g transform="translate(800 640)"><rect x="-52" y="-210" width="104" height="190" rx="20" fill="{INK}"/><path d="M-14 -210 L0 -170 L14 -210Z" fill="{WHITE}"/><ellipse cx="0" cy="-268" rx="28" ry="38" fill="{SKIN}"/><path d="M-12 -272 q6 -4 12 0 M0 -272 q6 -4 12 0" stroke="#4a3a2a" stroke-width="3" fill="none"/><path d="M-10 -250 Q0 -244 10 -250" stroke="#7a3a30" stroke-width="3" fill="none"/><rect x="-8" y="-248" width="16" height="4" fill="{GOLD}"/><rect x="-44" y="-20" width="36" height="20" fill="{INK}"/><rect x="8" y="-20" width="36" height="20" fill="{INK}"/></g>'
    b += rwin(180, 80, 340, 250, "#bcd6e8") + "".join(f'<circle cx="{R(3).randint(300,1500) if False else x}" cy="{y}" r="{r}" fill="#fff4b0" opacity=".85"/>' for x, y, r in ((660, 220, 20), (880, 300, 14), (1100, 180, 24), (1280, 330, 16), (1400, 220, 20), (1200, 470, 14), (420, 470, 22), (300, 560, 14), (1450, 520, 18), (700, 130, 12), (980, 120, 18), (1320, 130, 14)))
    return svg(b, d)


def s11_beach():
    d, b = sky("#8ecaf0", "#d8eef8")
    b += '<circle cx="1300" cy="140" r="90" fill="#f8e07a"/>' + '<rect y="360" width="1600" height="300" fill="#4aa89a"/>' + "".join(f'<path d="M0 {y} Q200 {y-30} 400 {y} T800 {y} T1200 {y} T1600 {y} V{y+60} H0Z" fill="{c}"/>' for y, c in ((440, "#3a9a8a"), (520, "#2f8a7e"), (600, "#e8f4f0")))
    b += '<path d="M0 660 Q400 620 800 670 T1600 650 V900 H0Z" fill="#ecd9a0"/>' + "".join(f'<g transform="translate({x} {y})"><circle r="28" fill="{SKIN}"/><path d="M-30 -2 Q0 -46 30 -2Z" fill="{c}"/></g>' for x, y, c in ((300, 500, "#f08a2a"), (520, 570, "#e86a98"), (1100, 480, "#7a4ac8"), (1350, 560, "#f08a2a"), (200, 600, "#7a4ac8")))
    b += f'<g transform="translate(820 540)"><circle r="40" fill="{SKIN}"/><path d="M-40 -6 Q0 -60 40 -6Z" fill="#7a4ac8"/><path d="M-14 -4 Q0 6 14 -4" stroke="#3a1a1a" stroke-width="4" fill="none"/></g>' + f'<g transform="translate(980 560)"><circle r="40" fill="{SKIN}"/><path d="M-44 -4 Q0 -64 44 -4Z" fill="#d0502a"/></g>'
    b += okelly(1180, 790, .9) + didi(1300, 800, 1.3, pj=False, coat="#2a6aa8")
    return svg(b, d)


def s11_cafe():
    d, b = room("#e8dcb8", "#f0e4c2", "#8a5a3a", 720)
    b += rwin(1100, 90, 360, 340, "#8ecaf0") + table(700, 160, 640, "#a8683a") + table(700, 960, 1440, "#a8683a")
    b += f'<rect x="300" y="660" width="80" height="40" fill="{WHITE}"/>' + mrs(260, 830, 1.65) + mac(540, 830, 1.65, flip=-1) + okelly(1050, 830, 1.65) + didi(1280, 830, 1.5, pj=False, coat="#2a6aa8", flip=-1)
    b += f'<rect x="1130" y="540" width="80" height="60" fill="#3a5a6a" transform="rotate(-14 1170 570)"/><path d="M1140 540 q30 -26 62 0" stroke="#3a5a6a" stroke-width="8" fill="none"/>'
    return svg(b, d)


def s12_letter():
    r = R(12); d, b = sky("#6a7088", "#9a9eb0")
    b += '<rect y="660" width="1600" height="240" fill="#4a4048"/>' + rwin(1000, 80, 440, 520, "#aab0c0") + f'<ellipse cx="1220" cy="330" rx="260" ry="60" fill="#fff" opacity=".4"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="12" fill="#e8f0ff" opacity=".8"/>' for x, y in ((1050, 140), (1170, 220), (1300, 170), (1380, 280), (1100, 400), (1250, 480)))
    b += table(700, 100, 960, "#6a4a38") + f'<g transform="rotate(-8 420 690)"><rect x="240" y="580" width="360" height="130" fill="#b8d0f0"/><path d="M240 580 L420 660 L600 580" stroke="#6a8ab8" stroke-width="5" fill="none"/></g>' + f'<rect x="560" y="640" width="260" height="80" fill="{PAPER}" transform="rotate(6 690 680)"/>' + "".join(f'<rect x="580" y="{655+j*16}" width="{200-j*20}" height="4" fill="#8a7a62" transform="rotate(6 690 680)"/>' for j in range(3))
    b += campbell(1200, 820, 1.6, flip=-1) + fog(r, 8, 480, 880, "#f0f0f8", .15)
    return svg(b, d)


def s12_shop():
    d, b = room("#e0d0c0", "#ecdccb", "#7a5a44", 720)
    b += table(680, 560, 1500, "#8a5a3a") + "".join(f'<path d="M{x} 676 q40 -60 80 0 q10 -40 40 -34 q-6 34 -40 34Z" fill="{c}" opacity=".9"/>' for x, c in ((620, "#f4c8d0"), (780, "#f8e0e4"), (940, "#f0b8c8"), (1100, "#fbe8ec"), (1260, "#f4c8d0")))
    b += campbell(300, 830, 1.5) + f'<rect x="230" y="540" width="130" height="90" fill="#cfcfd6" stroke="#6a6a7a" stroke-width="4"/>' + f'<g transform="translate(500 830)"><path d="M-6 0" /></g>' + didi(540, 830, 1.5, pj=False, coat="#2a6aa8", flip=-1) + man(1430, 840, 1.6, "#3a3a46", False)
    b += f'<circle cx="290" cy="560" r="0"/>' + '<path d="M232 520 q-30 -20 0 -40" stroke="#e8505a" stroke-width="0"/>' + '<circle cx="260" cy="563" r="3" fill="#e8505a"/>'
    return svg(b, d)


def s12_birthday():
    d, b = room("#4a3438", "#6a4a48", "#5a3a34", 700)
    b += fireplace(1080, 200, True, 440) + pug(1200, 180, 1.3) + f'<rect x="1300" y="130" width="80" height="60" fill="#d8d8e8" stroke="#8a8aa0" stroke-width="5"/>'
    b += table(740, 160, 900, "#6a4a38") + f'<rect x="330" y="640" width="36" height="100" fill="#3a6a3a"/><rect x="380" y="650" width="36" height="90" fill="#3a6a3a"/><ellipse cx="600" cy="640" rx="50" ry="14" fill="#fff4b0" opacity=".9"/>'
    b += okelly(260, 840, 1.6) + f'<rect x="460" y="520" width="150" height="70" fill="#a8e0a8" transform="rotate(-10 530 550)"/>' + lady_pink(1280, 840, 1.5, "#8fb0d8") + didi(700, 840, 1.6, flip=-1) + campbell(940, 840, 1.15)
    b += "".join(f'<rect x="{x}" y="{y}" width="18" height="12" fill="{WHITE}" transform="rotate({a} {x} {y})"/>' for x, y, a in ((760, 700, 20), (800, 730, -30), (730, 760, 10), (840, 780, 40)))
    return svg(b, d)


def s13_lilies():
    r = R(13); d, b = sky("#3a3a5a", "#6a6a84")
    b += '<rect y="640" width="1600" height="260" fill="#2a2a38"/>' + building(0, 480, 140, "#3a2a34", 0, (), 4) + building(1120, 480, 200, "#322a3c", 0, (), 4) + lamp(800, 380, 300) + glow(800, 360, 360, .25)
    b += okelly(380, 840, 1.9) + f'<g transform="translate(280 700)"><path d="M0 0 q-10 -60 20 -110 q40 40 10 110z" fill="#f8f4ec" stroke="#d8d4c4" stroke-width="3"/><path d="M12 -100 q-6 -30 0 -50" stroke="{GOLD}" stroke-width="5" fill="none"/></g>' + vicar(1180, 840, 1.9, hat=True) + fog(r, 16, 480, 880, "#e8e8f8", .17)
    return svg(b, d)


def s13_vaulted():
    d, b = sky("#2a1e24", "#3a2a30")
    b += '<rect y="640" width="1600" height="260" fill="#2a1c1c"/>' + f'<path d="M0 640 V260 Q800 -80 1600 260 V640Z" fill="#4a342e" opacity=".55"/>' + frame(120, 160, 360, 460, "#6a5a3a", "#6a4a58") + frame(1120, 160, 360, 460, "#6a5a3a", "#4a5a6a")
    b += "".join(f'<g transform="translate({x} 80)"><rect x="-3" y="0" width="6" height="140" fill="#17141c"/><rect x="-24" y="140" width="48" height="60" rx="8" fill="{GOLD}"/><rect x="-30" y="130" width="60" height="12" fill="#17141c"/></g>' for x in (420, 1180))
    b += fireplace(620, 330, True, 360) + f'<rect x="60" y="740" width="1480" height="100" fill="#7a3a3a"/><rect x="60" y="700" width="1480" height="60" fill="#8a4646"/>' + f'<g transform="translate(900 770) rotate(-90)">{didi(0, 0, 1.5)}</g>' + okelly(1250, 780, 1.4, flip=-1)
    b += f'<g transform="translate(330 700)"><rect x="-26" y="-60" width="52" height="60" fill="#7a9ac8"/><path d="M-14 -60 q-30 -90 4 -110 q40 30 -4 110z" fill="#f8f4ec"/><path d="M8 -60 q-10 -70 24 -96 q20 40 -20 96z" fill="#f8f4ec"/></g>'
    return svg(b, d)


def s13_dining():
    d, b = room("#cdbf9a", "#d6c8a0", "#7a4a34", 700)
    b += frame(650, 100, 300, 380, "#8a6a2a", "#4a4a5a") + f'<g transform="translate(800 420)"><rect x="-50" y="-230" width="100" height="120" fill="{SKIN}"/><path d="M-70 -230 Q0 -310 70 -230 Q70 -250 0 -280 Q-70 -250 -70 -230Z" fill="#eee"/><rect x="-90" y="-100" width="180" height="100" fill="#2a2a38"/></g>'
    b += table(690, 360, 1240, "#7a3a2c") + f'<path d="M620 650 q-30 -50 0 -70 h40 q30 20 0 70z" fill="#4a78c0"/>' + lady(300, 830, 1.7) + vicar(560, 830, 1.65) + mac(1360, 830, 1.5, flip=-1) + mrs(1130, 830, 1.5, flip=-1) + campbell(900, 790, 1.0)
    b += f'<rect x="0" y="0" width="1600" height="900" fill="#fff4c8" opacity=".08"/>'
    return svg(b, d)


def s13_lane_door():
    r = R(14); d, b = sky("#141a2a", "#2a3248")
    b += f'<polygon points="0,0 560,0 520,900 0,900" fill="#2a2630"/><polygon points="1600,0 1040,0 1080,900 1600,900" fill="#322a34"/>' + '<polygon points="560,0 1040,0 1080,900 520,900" fill="#1c2236"/>'
    b += f'<rect x="680" y="300" width="240" height="440" fill="#3a2a22"/><rect x="700" y="320" width="200" height="400" fill="#4a3a30" stroke="#8a8a98" stroke-width="6"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#8a8a98"/>' for x in (720, 800, 880) for y in (360, 450, 540, 630)) + f'<rect x="740" y="120" width="40" height="110" fill="{GOLD}"/>' + glow(760, 175, 300, .3)
    b += vicar(1010, 880, 1.6, hat=True) + mac(430, 880, 1.45) + campbell(780, 900, 1.15) + f'<g transform="translate(580 600) rotate(-20)"><rect x="-6" y="-50" width="12" height="100" fill="#4a4a52"/><circle cx="0" cy="-60" r="20" fill="none" stroke="#4a4a52" stroke-width="10"/></g>' + mrs(1290, 880, 1.4, flip=-1) + fog(r, 14, 520, 880, "#e8e8f8", .18)
    return svg(b, d)


def s14_waterman():
    d, b = room("#cdbf9a", "#d8cbA6", "#6a4a38", 740)
    b += rwin(1120, 100, 300, 360, "#cfd8e0") + frame(180, 120, 240, 320, "#6a4a2a", "#d8dce4") + f'<g transform="translate(300 330)"><rect x="-40" y="-80" width="80" height="110" rx="10" fill="{SKIN}"/><rect x="-36" y="-90" width="72" height="22" fill="#e8d28a"/><circle cx="-14" cy="-40" r="4" fill="{INK}"/><circle cx="14" cy="-40" r="4" fill="{INK}"/></g>'
    b += table(700, 360, 1240, "#7a4a34") + f'<g transform="translate(560 690)"><path d="M0 0 H110 V-14 H40 V-34 H8 V-14 H0Z" fill="#2a2a32"/><rect x="30" y="-42" width="12" height="12" fill="#2a2a32" transform="rotate(30 36 -36)"/></g>' + f'<g transform="translate(880 690) rotate(-8)"><rect x="0" y="-12" width="230" height="12" rx="6" fill="#17141c"/><rect x="20" y="-14" width="90" height="16" fill="{GOLD}" opacity=".9"/></g>'
    b += f'<rect x="720" y="650" width="120" height="44" fill="{PAPER}" transform="rotate(4 780 672)"/><path d="M740 662 l80 12 M760 650 l50 40" stroke="#8a7a62" stroke-width="3"/>' + campbell(1140, 830, 1.5, flip=-1)
    return svg(b, d)


def s14_shot():
    d, b = room("#bfb090", "#cdc09e", "#6a4a38", 700)
    b += rwin(180, 100, 280, 340, "#aab4c0") + table(630, 520, 1150, "#7a4a34") + "".join(f'<rect x="{x}" y="{y}" width="120" height="16" fill="{PAPER}" transform="rotate({a} {x} {y})"/>' for x, y, a in ((650, 620, -6), (840, 610, 8), (980, 620, 2)))
    b += f'<g transform="translate(820 560) rotate(14)"><circle cx="0" cy="-40" r="50" fill="{SKIN}"/><path d="M-50 -46 Q-50 -98 0 -94 Q50 -98 50 -46 Q30 -66 0 -60 Q-30 -66 -50 -46Z" fill="#d0502a"/><rect x="-70" y="10" width="140" height="130" rx="30" fill="#6a5a4e"/></g>'
    b += campbell(1330, 840, 1.6, flip=-1) + f'<path d="M1210 600 l-110 -26" stroke="#2a2a32" stroke-width="14"/><circle cx="1090" cy="572" r="5" fill="#fff4b0"/><path d="M1078 560 l-30 -20 M1084 586 l-40 20 M1072 572 l-50 0" stroke="#e8c14a" stroke-width="4"/>' + lady_pink(160, 830, 1.2, "#8fb0d8") + lady_pink(330, 840, 1.3)
    return svg(b, d)


def s14_walk():
    r = R(15); d, b = sky("#8a90a8", "#c0c4d0")
    b += f'<polygon points="0,0 640,260 640,640 0,900" fill="#9a9aa8"/><polygon points="1600,0 960,260 960,640 1600,900" fill="#a8a8b4"/><polygon points="640,260 960,260 960,640 640,640" fill="#d8dae4"/><polygon points="0,900 640,640 960,640 1600,900" fill="#6a6a78"/>'
    b += campbell(660, 860, 1.5, flip=1) + bobby(900, 850, 1.55) + fog(r, 10, 300, 700, "#f4f4fc", .22)
    return svg(b, d)


def s15_prison():
    r = R(16); d, b = sky("#10142a", "#2a2c44")
    b += '<g fill="#5a5a6a"><path d="M-40 0 Q400 260 800 90 Q1200 -60 1640 120 L1640 240 Q1200 140 800 230 Q400 340 -40 140Z"/></g><g fill="#3a3a4a"><path d="M200 60 Q500 220 800 120 Q1100 20 1400 90 L1400 150 Q1100 80 800 180 Q500 280 200 120Z"/></g>'
    b += '<rect y="620" width="1600" height="280" fill="#1a1a28"/><rect x="620" y="260" width="360" height="380" fill="#d8d4c8"/><rect x="760" y="420" width="90" height="220" fill="#3a2a24"/><rect x="620" y="250" width="360" height="22" fill="#a8a498"/>' + lamp(1060, 360, 260) + glow(1060, 340, 420, .3)
    b += "".join(f'<path d="M{x-30} 890 Q{x} 650 {x+30} 890Z" fill="{c}"/><circle cx="{x}" cy="{y}" r="26" fill="#d8bda0"/><path d="M{x-28} {y-6} Q{x} {y-50} {x+28} {y-6}Z" fill="#2a2830"/>' for x, y, c in ((120, 700, "#3a3a50"), (260, 730, "#4a3a3a"), (400, 700, "#3a4a50"), (560, 740, "#4a4a58"), (1200, 700, "#3a3a50"), (1340, 735, "#4a3a3a"), (1480, 700, "#3a4a50"), (700, 790, "#3a3a50"), (900, 800, "#4a3a3a")))
    b += mac(1100, 880, 1.5) + f'<rect x="130" y="560" width="160" height="70" fill="{WHITE}"/><text x="210" y="610" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="30" fill="#c4372e">DOWN WITH SIRS</text>' + fog(r, 8, 700, 880, "#ccd", .12)
    return svg(b, d)


def s15_bedroom():
    d, b = sky("#0c0c18", "#1c1a2a")
    b += '<rect y="700" width="1600" height="200" fill="#1a141c"/>' + f'<rect x="100" y="560" width="620" height="200" fill="#3a2a3a"/><rect x="110" y="580" width="600" height="130" rx="20" fill="#e0e0ea"/><rect x="110" y="520" width="140" height="70" rx="22" fill="#d0d0e0"/>'
    b += f'<circle cx="180" cy="510" r="32" fill="{SKIN}"/><path d="M146 504 Q180 450 216 504L216 520 L146 520Z" fill="#f4f4fc"/><path d="M280 590 l60 40 M340 590 l-60 40" stroke="{SKIN}" stroke-width="18" stroke-linecap="round"/><circle cx="168" cy="506" r="3" fill="{INK}"/><circle cx="194" cy="506" r="3" fill="{INK}"/>'
    b += f'<rect x="860" y="560" width="620" height="200" fill="#3a2a3a"/><rect x="870" y="580" width="600" height="130" rx="20" fill="#e0e0ea"/><rect x="1320" y="520" width="140" height="70" rx="22" fill="#d0d0e0"/>'
    b += f'<g transform="translate(1180 580)"><path d="M-30 0 Q-30 -100 0 -110 Q30 -100 30 0Z" fill="#c9c9dc"/><circle cx="0" cy="-130" r="34" fill="{SKIN}"/><path d="M-34 -134 Q-34 -180 0 -176 Q34 -180 34 -134 Q18 -156 0 -150 Q-18 -156 -34 -134Z" fill="#7a5238"/><circle cx="-12" cy="-132" r="4" fill="{INK}"/><circle cx="12" cy="-132" r="4" fill="{INK}"/><ellipse cx="0" cy="-106" rx="10" ry="14" fill="#6a2a34"/><path d="M-40 -60 l-26 -50 M40 -60 l26 -50" stroke="{SKIN}" stroke-width="16" stroke-linecap="round"/></g>'
    b += stars(R(6), 30, 1600, 360) + '<circle cx="1260" cy="200" r="0"/>'
    return svg(b, d)


def s16_sun():
    d, b = sky("#8ecaf0", "#fff0c8")
    b += '<circle cx="1260" cy="190" r="170" fill="#fff4a8"/><circle cx="1260" cy="190" r="120" fill="#ffe46a"/>' + "".join(f'<path d="M1260 190 L{1260+int(math.cos(a/10*math.pi)*520)} {190+int(math.sin(a/10*math.pi)*520)}" stroke="#ffe46a" stroke-width="10" opacity=".35"/>' for a in range(20))
    b += '<rect y="660" width="1600" height="240" fill="#b8b2a2"/><rect x="60" y="210" width="640" height="460" fill="#d8d0c0"/><rect x="60" y="200" width="640" height="24" fill="#a8a090"/><rect x="330" y="420" width="100" height="250" fill="#3a2a24"/>'
    b += f'<g transform="translate(380 820)"><rect x="-14" y="-50" width="10" height="50" fill="{INK}"/><rect x="4" y="-50" width="10" height="50" fill="{INK}"/><path d="M-26 -50 L-22 -140 Q0 -150 22 -140 L26 -50Z" fill="#6a4a3a"/><circle cx="0" cy="-162" r="22" fill="#f0c8b0"/><path d="M-22 -170 Q0 -190 22 -170Z" fill="#f4f4f4"/><circle cx="-8" cy="-162" r="3" fill="{INK}"/><circle cx="8" cy="-162" r="3" fill="{INK}"/><path d="M-8 -148 Q0 -140 8 -148" stroke="#a04a44" stroke-width="3" fill="none"/></g>'
    b += crowd(740, 1560, 800, 20, 11, 18, 1.8) + vicar(1000, 860, 1.5) + mrs(1130, 860, 1.5)
    b += "".join(f'<g transform="translate({x} 700)"><circle r="20" fill="{GOLD}" stroke="#8a6a2a" stroke-width="5"/><path d="M0 0 V-12 M0 0 L8 5" stroke="{INK}" stroke-width="3"/></g>' for x in (880, 1240, 1400))
    return svg(b, d)


def s16_bell():
    d, b = sky("#8ecaf0", "#fff0c8")
    b += '<circle cx="220" cy="150" r="130" fill="#ffe46a"/>' + '<rect y="720" width="1600" height="180" fill="#b8b2a2"/><rect x="640" y="60" width="320" height="30" fill="#6a4a2a"/>' + f'<path d="M700 90 Q690 300 620 400 H980 Q910 300 900 90Z" fill="#c9962a" stroke="#8a6a1a" stroke-width="8"/><circle cx="800" cy="420" r="30" fill="#6a4a1a"/><path d="M700 160 Q720 280 690 360" stroke="#f6d88a" stroke-width="12" fill="none" opacity=".7"/>'
    b += "".join(f'<path d="M{x} {y} q-10 24 0 36 q10 -12 0 -36" fill="#c9962a"/>' for x, y in ((560, 500), (1040, 470), (800, 520), (660, 600), (940, 600)))
    b += "".join(f'<g transform="translate({x} 840)"><path d="M-26 0 Q-24 -80 0 -86 Q24 -80 26 0Z" fill="{c}"/><circle cx="0" cy="-104" r="17" fill="{SKIN}"/><path d="M-18 -108 Q0 -134 18 -108Z" fill="#2a2830"/></g>' for x, c in ((140, "#3a3a50"), (300, "#4a3a3a"), (460, "#3a4a50"), (1140, "#3a3a50"), (1300, "#4a3a3a"), (1460, "#3a4a50")))
    b += mrs(680, 860, 1.7, pince=False) + f'<ellipse cx="662" cy="706" rx="9" ry="14" fill="#6a2a34"/>' + vicar(930, 860, 1.7)
    return svg(b, d)


def cover(ru=False):
    r = R(1917); d, b = sky("#2a3050", "#8a7a96", 3000, 3000)
    b += stars(r, 70, 3000, 700) + '<g transform="translate(0 420)"><circle cx="2350" cy="780" r="280" fill="#f6efd0"/><circle cx="2430" cy="740" r="84" fill="none" stroke="#17141c" stroke-width="12"/><circle cx="2430" cy="740" r="68" fill="#fff" opacity=".3"/><path d="M2430 824 Q2520 1000 2450 1100" stroke="#17141c" stroke-width="7" fill="none"/></g>'
    b += '<rect y="2300" width="3000" height="700" fill="#3a2a34"/>' + "".join(f'<g transform="translate({i*330} 0)"><rect x="40" y="1500" width="300" height="1000" fill="#7a3f34"/><rect x="40" y="1490" width="300" height="30" fill="#5a2a26"/>' + "".join(f'<rect x="{80+jx*120}" y="{1560+jy*180}" width="64" height="100" fill="{GOLD if (i+jx+jy)%3 else "#2a3048"}"/>' for jx in range(2) for jy in range(3)) + f'<rect x="120" y="2250" width="140" height="250" fill="#3a5a6a"/><rect x="100" y="2490" width="180" height="26" fill="#f4f0e4"/></g>' for i in range(10))
    b += '<g transform="translate(1100 2500) scale(3.6)">' + "".join(f'<g>{x}</g>' for x in [f'<rect x="-34" y="-30" width="30" height="30" fill="#17141c"/><rect x="4" y="-30" width="30" height="30" fill="#17141c"/>']) + '<rect x="-44" y="-200" width="88" height="106" rx="8" fill="#5a4a3e"/><rect x="-22" y="-286" width="44" height="58" fill="#e0bd9c"/><rect x="-26" y="-250" width="52" height="30" fill="#e0bd9c"/><path d="M-24 -286 Q0 -312 24 -286 L24 -270 Q0 -282 -24 -270Z" fill="#e8d28a"/></g>'
    b += f'<g transform="translate(2000 2500) scale(3.2)">{pug(0, 0, 1)}</g>'
    T = ("ЕВГЕНИЙ ЗАМЯТИН", "Островитяне") if ru else ("YEVGENY ZAMYATIN", "The Islanders")
    size = 250 if ru else 250
    b += (f'<text x="1500" y="320" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="26" fill="#e3c27a">{T[0]}</text>'
          f'<text x="1500" y="680" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{size}" fill="{PAPER}">{T[1]}</text>'
          f'<rect x="1200" y="780" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="810" width="340" height="5" fill="#e3c27a"/>')
    return svg(b, d, 3000, 3000)


def s3_okelly_enters():
    d, b = room("#cdb990", "#d9c8a0", "#6a4a3a", 700)
    b += f'<rect x="640" y="140" width="320" height="560" fill="#4a3226"/><rect x="670" y="170" width="260" height="530" fill="#9a8a6a"/>' + okelly(800, 800, 1.9) + '<g fill="#fff" opacity=".9"><circle cx="750" cy="560" r="5"/><circle cx="830" cy="600" r="4"/><circle cx="790" cy="640" r="5"/></g>'
    b += mac(260, 810, 1.7) + lady_pink(120, 810, 1.5) + lady_pink(430, 810, 1.5, "#8fb0d8") + vicar(1160, 810, 1.7) + lady(1380, 820, 1.55, flip=-1)
    return svg(b, d)


def s4_didi_waiting():
    d, b = room("#cdc2a8", "#d8cfb8", "#7a6a58", 700)
    b += rwin(180, 110, 300, 340, "#7aa0c8") + f'<rect x="900" y="560" width="500" height="150" rx="30" fill="#6a3a3a"/><rect x="900" y="470" width="500" height="120" rx="30" fill="#7a4646"/>'
    b += didi(1150, 700, 1.8, pj=False, coat="#c4372e") + '<rect x="1200" y="525" width="60" height="6" fill="#f4f0e4" transform="rotate(-20 1200 525)"/><path d="M1260 510 q10 -30 -4 -50 q16 -10 6 -40" stroke="#ccc" stroke-width="5" fill="none" opacity=".7"/>'
    b += table(690, 120, 700, "#6a5a48") + paper(360, 690, 260, 24, -2) + campbell(520, 840, 1.5, flip=-1) + okelly(300, 840, 1.45)
    return svg(b, d)


def s6_milly():
    d, b = room("#b8a478", "#c9b88a", "#6a4a34", 700)
    b += f'<rect x="1150" y="100" width="260" height="600" fill="#4a3226"/><rect x="1175" y="130" width="210" height="570" fill="#8a7a58"/>' + lady(1000, 830, 1.8, flip=-1)
    b += f'<g transform="translate(900 640)"><ellipse cx="0" cy="0" rx="46" ry="30" fill="{WHITE}"/><circle cx="-34" cy="-20" r="22" fill="{WHITE}"/><path d="M-46 -36 l6 -20 l12 16 M-26 -38 l10 -18 l8 20" fill="{WHITE}"/><circle cx="-40" cy="-22" r="3" fill="{INK}"/><path d="M40 0 q40 -10 30 -50" stroke="{WHITE}" stroke-width="12" fill="none"/></g>'
    b += okelly(350, 830, 1.8) + f'<rect x="170" y="560" width="120" height="14" fill="#cdbf9a" opacity="0"/>' + '<path d="M150 600 q50 -80 100 -40 M520 560 q30 -50 80 -20" stroke="#17141c" stroke-width="0"/>' + campbell(620, 830, 1.35)
    return svg(b, d)


def s10_okelly_visit():
    d, b = room("#4a3438", "#6a4a48", "#5a3a34", 700)
    b += fireplace(1000, 220, True, 440) + pug(1220, 200, 1.5) + glow(1220, 460, 520, .14) + rwin(120, 120, 280, 340, "#2a3a5a")
    b += okelly(1000, 840, 1.9, flip=-1) + campbell(420, 840, 1.6) + f'<rect x="720" y="640" width="150" height="16" fill="{PAPER}" transform="rotate(-6 720 640)"/>' + didi(720, 840, 1.4)
    return svg(b, d)
