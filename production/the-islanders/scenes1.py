"""Pictures for parts I-VII of The Islanders"""
from art_lib import *
DAY1, DAY2 = "#bcd6e8", "#eef3f0"


def lying_campbell(x, y, s=1.0, boots=True):
    """Campbell in bed, seen from the side: a big head on the pillow, a blanket, the square boots sticking out"""
    b = f'<rect x="{x-20}" y="{y-34}" width="{440*s}" height="{70*s}" rx="14" fill="#d8dcea"/><rect x="{x}" y="{y-60}" width="{150*s}" height="{40*s}" rx="16" fill="#f4f0e4"/>'
    b += f'<rect x="{x+10}" y="{y-110*s}" width="{84*s}" height="{86*s}" rx="10" fill="{SKIN}"/><path d="M{x+6} {y-110*s} Q{x+50*s} {y-140*s} {x+98*s} {y-104*s} L{x+98*s} {y-90*s} Q{x+50*s} {y-110*s} {x+6} {y-92*s}Z" fill="#e8d28a"/>'
    b += f'<circle cx="{x+36*s}" cy="{y-70*s}" r="3.4" fill="{INK}"/><rect x="{x+70*s}" y="{y-56*s}" width="30" height="10" fill="#d8b090"/>'
    b += f'<rect x="{x+150*s}" y="{y-20*s}" width="{250*s}" height="{60*s}" rx="10" fill="#9fb0d4"/>'
    if boots: b += f'<rect x="{x+390*s}" y="{y-26*s}" width="{54*s}" height="{58*s}" fill="{INK}"/>'
    return b


def s1_library():
    d, b = room("#cdb98e", "#d9c9a0", "#5a3a2c", 680)
    b += f'<rect x="60" y="80" width="520" height="560" fill="#4a3226"/>' + "".join(book(80 + (i % 7) * 70, 150 + (i // 7) * 120, 62, 90 - (i % 3) * 8, ["#6a3a32", "#3a5a6a", "#7a6a32", "#4a3a5a"][i % 4]) for i in range(21))
    for i, (x, y) in enumerate([(640, 90), (860, 90), (1080, 90), (1300, 90), (640, 270), (860, 270), (1080, 270), (1300, 270)]):
        b += f'<rect x="{x}" y="{y}" width="190" height="150" fill="{WHITE}" stroke="#8a7a5a" stroke-width="4"/>' + "".join(f'<rect x="{x+16}" y="{y+22+j*20}" width="{158-(j%3)*26}" height="5" fill="#6a5a4a"/>' for j in range(6)) + f'<circle cx="{x+95}" cy="{y-4}" r="7" fill="#b03a30"/>'
    b += table(690, 700, 1500) + f'<rect x="1000" y="610" width="90" height="80" fill="{GOLD}"/><circle cx="1045" cy="650" r="30" fill="#f4f0e4"/><path d="M1045 650 V628 M1045 650 L1062 660" stroke="{INK}" stroke-width="4"/>'
    b += vicar(380, 700, 1.9, brows=False) + book(1180, 690, 130, 40, "#2a4a6a") + paper(1330, 690, 150, 18, -3)
    return svg(b, d)


def s1_street():
    d, b = sky(DAY1, DAY2)
    b += '<circle cx="1400" cy="150" r="70" fill="#f6e08a"/>' + terrace(640, 9, 4) + '<rect y="740" width="1600" height="160" fill="#6a6a72"/><rect y="730" width="1600" height="20" fill="#cfcabc"/>'
    b += f'<rect x="760" y="700" width="330" height="90" rx="22" fill="#c4372e"/><rect x="830" y="650" width="190" height="60" rx="12" fill="#c4372e"/><rect x="846" y="660" width="70" height="40" fill="#bcd6e8"/><rect x="930" y="660" width="76" height="40" fill="#bcd6e8"/><circle cx="830" cy="796" r="34" fill="{INK}"/><circle cx="1030" cy="796" r="34" fill="{INK}"/>'
    b += f'<g transform="translate(560 780) rotate(-90)">{campbell(0, 0, .8)}</g>' + f'<rect x="640" y="770" width="64" height="60" fill="{INK}"/><rect x="640" y="700" width="64" height="60" fill="{INK}" transform="rotate(-20 670 730)"/>'
    b += vicar(250, 790, 1.5, hat=True) + okelly(1250, 800, 1.1) + bobby(1420, 790, 1.0) + crowd(1130, 1560, 790, 20, 5, 6, .9)
    return svg(b, d)


def s1_spare_bed():
    d, b = room("#bfc3cc", "#d2d4da", "#9aa0aa", 690)
    b += rwin(1180, 120, 260, 340) + f'<rect x="120" y="560" width="760" height="180" fill="#5a4a46"/>' + lying_campbell(210, 640, 1.0)
    b += f'<rect x="100" y="600" width="30" height="170" fill="#3a2a26"/><rect x="870" y="600" width="30" height="170" fill="#3a2a26"/>'
    b += mrs(1000, 800, 1.5, flip=-1) + f'<rect x="946" y="640" width="60" height="50" fill="{WHITE}"/>' + vicar(1250, 800, 1.55) + f'<path d="M1160 700 l-40 -60" stroke="{INK}" stroke-width="3"/>'
    b += f'<g transform="translate(1000 810)"><circle cx="40" cy="-174" r="0"/></g>' + man(1150, 800, 1.25, "#3a3a46", False) + f'<rect x="1100" y="720" width="52" height="38" fill="#4a3226"/>'
    b += '<path d="M200 760 q14 24 34 14 q-10 -18 -34 -14" fill="#a02a2a"/><circle cx="240" cy="770" r="9" fill="#a02a2a"/>'
    return svg(b, d)


def s1_night_beds():
    d, b = sky("#141a30", "#26304e")
    b += stars(R(2), 40, 1600, 300) + '<rect y="690" width="1600" height="210" fill="#2a2430"/>' + f'<circle cx="1330" cy="190" r="90" fill="#f1e6cc"/><circle cx="1360" cy="170" r="84" fill="#141a30" opacity=".15"/>'
    b += f'<rect x="1220" y="80" width="260" height="360" fill="none" stroke="#6a6a88" stroke-width="12"/>'
    for x, occ in ((140, True), (800, False)):
        b += f'<rect x="{x}" y="520" width="560" height="190" fill="#5a4a5a"/><rect x="{x+10}" y="540" width="540" height="130" rx="20" fill="#e8e8f0"/><rect x="{x+10}" y="480" width="150" height="70" rx="22" fill="#d8d8e8"/>'
        if occ: b += f'<circle cx="{x+90}" cy="470" r="34" fill="{SKIN}"/><path d="M{x+52} 462 Q{x+90} 410 {x+130} 462 L{x+130} 480 L{x+52} 480Z" fill="#f4f4fc"/><circle cx="{x+78}" cy="466" r="5" fill="#fff"/><circle cx="{x+78}" cy="466" r="2.4" fill="{INK}"/><circle cx="{x+104}" cy="466" r="5" fill="#fff"/><circle cx="{x+104}" cy="466" r="2.4" fill="{INK}"/><path d="M{x+210} 560 l60 40 M{x+270} 560 l-60 40" stroke="{SKIN}" stroke-width="18" stroke-linecap="round"/>'
    b += f'<circle cx="760" cy="300" r="62" fill="{PAPER}"/><circle cx="760" cy="300" r="52" fill="#f8f0dc"/><path d="M760 300 V262 M760 300 L788 316" stroke="{INK}" stroke-width="5"/><path d="M706 300 H726 M794 300 H814 M760 246 V256" stroke="{INK}" stroke-width="3"/>'
    return svg(b, d)


def s2_pince_nez():
    d, b = sky("#2a3050", "#4a3a54")
    b += rwin(980, 90, 420, 520, "#7a6a96") + '<g fill="#d8cfe6" opacity=".85"><ellipse cx="1090" cy="250" rx="110" ry="60"/><ellipse cx="1230" cy="360" rx="140" ry="70"/><ellipse cx="1140" cy="470" rx="100" ry="50"/></g>'
    b += '<rect y="700" width="1600" height="200" fill="#3a2a34"/>' + mrs(1190, 700, 2.2, pince=False, flip=-1) + table(720, 100, 900)
    b += f'<g transform="translate(420 700)"><circle cx="-90" cy="-30" r="70" fill="#dff1ff" opacity=".55" stroke="#e8f4ff" stroke-width="7"/><circle cx="90" cy="-30" r="70" fill="#dff1ff" opacity=".55" stroke="#e8f4ff" stroke-width="7"/><path d="M-22 -34 Q0 -50 22 -34" stroke="#e8f4ff" stroke-width="6" fill="none"/><path d="M-130 -60 l24 -24 M60 -60 l24 -24" stroke="#fff" stroke-width="5" opacity=".7"/></g>'
    return svg(b, d)


def s2_bedside():
    d, b = room("#8a7a6a", "#a8957a", "#5a4a3a", 700)
    b += f'<rect y="0" width="1600" height="700" fill="#d8b878" opacity=".15"/>' + rwin(1080, 100, 300, 380, "#d8b878") + f'<rect x="100" y="560" width="900" height="200" fill="#6a5a50"/>' + lying_campbell(180, 650, 1.1)
    b += f'<rect x="960" y="540" width="20" height="240" fill="#3a2a26"/>' + mrs(1190, 800, 1.7, pince=False, flip=-1) + f'<rect x="1280" y="660" width="170" height="14" fill="{WOOD}"/><rect x="1300" y="674" width="12" height="130" fill="{DWOOD}"/>' + glow(430, 640, 420, .14)
    return svg(b, d)


def s2_okelly_doctor():
    d, b = room("#c8b890", "#d6c8a0", "#7a5a44", 700)
    b += rwin(1240, 110, 240, 330) + f'<rect x="120" y="590" width="720" height="170" fill="#6a5a50"/>' + lying_campbell(180, 650, 1.0) + mrs(900, 800, 1.6, flip=-1)
    b += man(1050, 800, 1.5, "#3a3a46", False) + f'<rect x="1000" y="800" width="86" height="56" fill="#4a3226" transform="rotate(-14 1040 820)"/>' + okelly(1230, 800, 1.5, flip=-1)
    b += '<path d="M1090 690 l-14 -22 M1112 700 l8 -26" stroke="#bbb" stroke-width="5"/>'
    return svg(b, d)


def s3_doorsteps():
    d, b = sky(DAY1, "#f3efe0")
    b += '<circle cx="200" cy="140" r="64" fill="#f6e08a"/>' + terrace(560, 9, 5) + '<rect y="660" width="1600" height="240" fill="#a8a8a8"/>' + "".join(f'<rect x="{i*190+52}" y="650" width="86" height="22" fill="{WHITE}"/>' for i in range(9))
    b += "".join(man(110 + i * 150, 840 - (i % 2) * 30, 1.6 - (i % 2) * .25, "#222028", True, "#f0d8c0") for i in range(10))
    b += '<g fill="#f4f4f4">' + "".join(f'<rect x="{x}" y="820" width="30" height="10" rx="3"/>' for x in range(90, 1500, 150)) + '</g>'
    return svg(b, d)


def s3_window_clouds():
    d, b = room("#cfc7b0", "#d8d0b8", "#6a5a48", 740)
    b += rwin(520, 90, 560, 520, "#a8c8e6") + '<g fill="#fff" opacity=".95"><ellipse cx="700" cy="250" rx="130" ry="60"/><ellipse cx="860" cy="330" rx="160" ry="70"/><ellipse cx="760" cy="440" rx="110" ry="50"/><ellipse cx="960" cy="220" rx="90" ry="46"/></g>'
    b += mrs(1280, 800, 2.2, flip=-1) + book(1180, 830, 140, 34, "#6a3a32") + f'<rect x="1130" y="600" width="12" height="200" fill="#8a6a4a"/>'
    return svg(b, d)


def s3_drawing_room():
    d, b = room("#cdb990", "#d9c8a0", "#6a4a3a", 700)
    b += f'<rect x="1060" y="120" width="300" height="560" fill="#4a3226"/><rect x="1120" y="200" width="180" height="480" fill="#c9bb98"/>' + lady(1210, 700, 1.65) + campbell(1440, 800, .95, flip=-1)
    b += vicar(560, 800, 1.55) + lady_pink(250, 800, 1.5) + lady_pink(380, 800, 1.5, "#8fb0d8") + lady_pink(120, 800, 1.5, "#8fb0d8") + mac(760, 800, 1.6) + mrs(980, 800, 1.55, flip=-1)
    b += fireplace(60, 200, False, 260) + f'<rect x="1140" y="215" width="140" height="100" fill="{INK}" opacity=".0"/>'
    return svg(b, d)


def s3_supper():
    d, b = room("#bfa880", "#cdb98e", "#6a4a3a", 700)
    b += table(560, 60, 1540, "#7a4a34") + f'<rect x="60" y="540" width="1480" height="24" fill="{WHITE}"/>' + "".join(f'<circle cx="{x}" cy="528" r="26" fill="{WHITE}" stroke="#bbb" stroke-width="3"/>' for x in range(190, 1500, 190)) + candle(800, 530, 90) + glow(800, 440, 380, .12)
    b += mac(300, 780, 1.7) + okelly(1210, 780, 1.55, flip=-1) + vicar(800, 700, 1.5) + lady_pink(520, 780, 1.55, "#8fb0d8") + lady_pink(1040, 780, 1.55) + mrs(1460, 780, 1.5, flip=-1)
    b += f'<rect x="1390" y="420" width="130" height="80" rx="12" fill="#3a5a6a"/><path d="M1405 420 q60 -40 120 0" stroke="#3a5a6a" stroke-width="10" fill="none"/>'
    return svg(b, d)


def s3_candle_door():
    d, b = room("#4a3a40", "#6a5058", "#3a2a2a", 720)
    b += f'<rect x="780" y="120" width="360" height="620" fill="#6a4a34"/><rect x="800" y="140" width="320" height="580" fill="#8a6244"/><circle cx="1080" cy="470" r="14" fill="{GOLD}"/>'
    b += campbell(1280, 800, 1.2, flip=-1) + mrs(600, 800, 1.6) + candle(700, 560, 70) + glow(700, 480, 480, .3) + f'<rect x="680" y="580" width="40" height="10" fill="#b03030"/>'
    return svg(b, d)


def s4_office():
    d, b = room("#cdc2a8", "#d8cfb8", "#7a6a58", 700)
    b += rwin(1180, 110, 300, 340, "#7aa0c8") + f'<rect x="40" y="140" width="480" height="30" fill="#6a5a48"/>'
    for i, x in enumerate((130, 420, 710, 1000)):
        b += table(640, x - 80, x + 200, "#5a4a3a") + f'<rect x="{x-20}" y="560" width="120" height="80" fill="#2a2a32"/><rect x="{x}" y="590" width="80" height="14" fill="#cfcfd6"/>' + f'<circle cx="{x+30}" cy="500" r="30" fill="{SKIN}"/><path d="M{x} 480 Q{x+30} 440 {x+62} 480Z" fill="{["#e8d28a","#7a5238","#c9a058","#241a1e"][i]}"/><rect x="{x-10}" y="528" width="80" height="40" fill="{["#f4f0e4","#e8a0a8","#8fb0d8","#e8c14a"][i]}"/>'
    b += f'<path d="M{130} 470 q30 -60 80 -4 l-10 12 q-30 -34 -60 8z" fill="#e8c8e8"/>' + okelly(1300, 820, 1.6, flip=-1) + campbell(1060, 830, .95, flip=-1) + f'<rect x="1130" y="590" width="120" height="14" fill="{SKIN}" transform="rotate(-8 1130 590)"/>'
    return svg(b, d)


def s4_theatre():
    d, b = sky("#2a1a2a", "#4a2a3a")
    b += f'<rect x="300" y="60" width="1000" height="450" fill="#1a1020"/><rect x="520" y="90" width="560" height="380" fill="#fff4dc"/><circle cx="800" cy="170" r="24" fill="{INK}" opacity=".85"/><path d="M780 190 Q800 360 770 420 M820 190 Q830 340 850 400 M770 250 L720 320 M830 250 L880 320" stroke="{INK}" stroke-width="22" stroke-linecap="round" fill="none" opacity=".85"/>'
    b += f'<rect x="300" y="470" width="1000" height="40" fill="#8a2a30"/><rect x="40" y="120" width="200" height="300" fill="#6a2a3a"/><rect x="1360" y="120" width="200" height="300" fill="#6a2a3a"/>' + mrs(1460, 330, 1.2, flip=-1)
    b += crowd(80, 1520, 640, 20, 18, 9, 1.5, ("#3a2434", "#2a1a2c", "#4a2a40")) + '<rect y="740" width="1600" height="160" fill="#2a1420"/>' + campbell(520, 900, 1.5) + okelly(1000, 900, 1.5, flip=-1) + didi(1230, 900, 1.5, coat="#3a3a50")
    return svg(b, d)


def s5_pug():
    d, b = room("#4a3438", "#6a4a48", "#5a3a34", 680)
    b += fireplace(540, 180, True, 520) + pug(800, 160, 1.7) + f'<rect x="130" y="320" width="280" height="340" fill="#3a2a30"/>' + frame(1260, 150, 200, 260, "#a8863a", "#6a4a58")
    b += f'<rect x="100" y="700" width="1400" height="180" fill="#7a3a3a"/>' + campbell(300, 790, 1.2) + '<g fill="#f1e6cc" opacity=".9"><rect x="440" y="740" width="150" height="16" transform="rotate(-12 440 740)"/><rect x="560" y="780" width="130" height="16" transform="rotate(8 560 780)"/></g>'
    b += didi(1160, 800, 1.6, flip=-1) + glow(800, 440, 520, .16)
    return svg(b, d)


def s5_church_lane():
    d, b = sky("#c8d8e8", "#f0dcb8")
    b += f'<rect x="1260" y="120" width="260" height="600" fill="#8a7a6a"/><path d="M1240 130 L1390 -40 L1540 130Z" fill="#5a4a4a"/><rect x="1330" y="200" width="120" height="180" fill="#2a2a34"/><circle cx="1390" cy="290" r="40" fill="{GOLD}"/>'
    b += '<rect y="700" width="1600" height="200" fill="#a8a89c"/><rect x="0" y="690" width="1600" height="14" fill="#6a6a60"/>' + "".join(f'<rect x="{x}" y="590" width="10" height="110" fill="#5a4a3a"/>' for x in range(20, 700, 70)) + '<rect x="20" y="600" width="690" height="10" fill="#5a4a3a"/>'
    b += "".join(f'<g transform="translate({60+i*120} 800)"><rect x="-14" y="-40" width="10" height="40" fill="{INK}"/><rect x="4" y="-40" width="10" height="40" fill="{INK}"/><path d="M-18 -100 H18 L20 -42 H-20Z" fill="#6a6a88"/><circle cx="0" cy="-118" r="16" fill="{SKIN}"/><path d="M-12 -112 H12 V-100 H-12Z" fill="{WHITE}"/><path d="M-17 -124 Q0 -146 17 -124Z" fill="#7a5238"/></g>' for i in range(5))
    b += vicar(860, 810, 1.6, hat=True) + mrs(1000, 810, 1.45) + mac(1120, 810, 1.3) + campbell(530, 810, .9) + didi(210, 640, 1.1) + f'<rect x="282" y="600" width="6" height="120" fill="{WOOD}"/>'
    return svg(b, d)


def s5_pug_floor():
    d, b = room("#3a2a30", "#4a343a", "#4a2a2a", 700)
    b += fireplace(1000, 200, False, 360) + f'<path d="M1090 450 q40 -30 80 -4 q30 -10 60 10 q-60 20 -140 0z" fill="#8a8a9a" opacity=".8"/>' + '<path d="M1120 450 q10 -30 -4 -50 M1160 450 q-12 -34 6 -60" stroke="#aaa" stroke-width="5" opacity=".5" fill="none"/>'
    b += f'<rect x="100" y="760" width="1400" height="140" fill="#6a3030"/>' + f'<g transform="translate(560 820) rotate(-90)">{didi(0, 0, 1.6, True)}</g>' + pug(800, 850, 1.3) + '<circle cx="838" cy="810" r="3" fill="#7fc0ff"/><path d="M838 814 q-4 10 0 18" stroke="#7fc0ff" stroke-width="4" fill="none"/>'
    b += campbell(260, 820, 1.4) + f'<rect x="200" y="140" width="210" height="640" fill="#2a1a22"/>' + campbell(260, 820, 1.4)
    return svg(b, d)


def s6_blue_vase():
    d, b = room("#cdbf9a", "#d6c8a0", "#7a4a34", 700)
    b += f'<rect y="0" width="1600" height="700" fill="#8a7a50" opacity=".18"/>' + "".join(f'<rect x="{x}" y="80" width="260" height="420" fill="#c9b27a"/>' + "".join(f'<rect x="{x}" y="{y}" width="260" height="14" fill="#a8925a"/>' for y in range(84, 500, 36)) for x in (90, 1120))
    b += frame(660, 110, 280, 360, "#8a6a2a", "#4a4a5a") + f'<g transform="translate(800 400)"><rect x="-50" y="-230" width="100" height="120" fill="{SKIN}"/><rect x="-60" y="-150" width="120" height="48" fill="{SKIN}"/><path d="M-70 -230 Q0 -310 70 -230 Q70 -250 0 -280 Q-70 -250 -70 -230Z" fill="#eee"/><rect x="-90" y="-100" width="180" height="110" fill="#2a2a38"/></g>'
    b += table(700, 480, 1120, "#7a3a2c") + f'<path d="M780 640 q-30 -50 0 -70 h40 q30 20 0 70z" fill="#4a78c0"/><path d="M800 574 q-20 -50 -6 -86 M800 574 q18 -44 4 -80" stroke="#d96a8a" stroke-width="6" fill="none"/><circle cx="794" cy="482" r="14" fill="#d96a8a"/><circle cx="806" cy="488" r="14" fill="#f4a0b0"/>'
    b += f'<circle cx="1000" cy="420" r="52" fill="#c9a24a" stroke="#8a6a2a" stroke-width="8"/><circle cx="1000" cy="420" r="16" fill="#8a6a2a"/>' + lady(1330, 800, 1.65, flip=-1) + f'<path d="M0 0 H1600 V160 H0Z" fill="#a8996a" opacity=".0"/>' + f'<rect x="0" y="0" width="1600" height="60" fill="#8a7a50" opacity=".5"/>'
    return svg(b, d)


def s6_dinner():
    d, b = room("#b8a478", "#c9b88a", "#6a4a34", 700)
    b += frame(650, 100, 280, 340, "#8a6a2a", "#4a4a5a") + table(580, 220, 1380, "#8a3a2c") + f'<rect x="220" y="560" width="1160" height="22" fill="{WHITE}"/>' + "".join(f'<ellipse cx="{x}" cy="548" rx="46" ry="12" fill="{WHITE}" stroke="#aaa" stroke-width="3"/>' for x in (420, 700, 980, 1220))
    b += f'<rect x="760" y="440" width="26" height="110" fill="#3a6a3a"/><rect x="800" y="446" width="26" height="104" fill="#3a6a3a"/>' + lady(260, 820, 1.55) + okelly(1280, 820, 1.55, flip=-1) + campbell(760, 700, 1.0) + mrs(1000, 700, 0.01)
    b += f'<g transform="translate(1030 800)"><path d="M-22 -140 Q0 -150 22 -140 L40 0 L-40 0 Z" fill="#6a6a78"/><circle cx="0" cy="-164" r="18" fill="#cbb08c"/><path d="M-20 -170 Q0 -196 20 -170 Z" fill="#ddd"/><circle cx="-36" cy="-90" r="12" fill="{WHITE}"/><circle cx="34" cy="-90" r="12" fill="{WHITE}"/><rect x="-60" y="-96" width="22" height="10" fill="#6a6a78" transform="rotate(14 -50 -90)"/><rect x="46" y="-96" width="22" height="10" fill="#6a6a78" transform="rotate(-14 56 -90)"/><path d="M-36 -64 H36" stroke="#d8d8e8" stroke-width="12"/></g>'
    return svg(b, d)


def s6_fire_letter():
    d, b = room("#4a3438", "#6a4a48", "#5a3a34", 700)
    b += fireplace(1040, 200, True, 440) + pug(1260, 180, 1.4) + '<rect x="80" y="300" width="260" height="400" fill="#3a2a30"/>' + '<rect x="100" y="740" width="1400" height="160" fill="#2f6a4a"/>'
    b += '<g fill="#f1e6cc">' + "".join(f'<rect x="{x}" y="{y}" width="120" height="14" transform="rotate({a} {x} {y})"/>' for x, y, a in ((560, 780, -14), (700, 830, 9), (850, 790, -4))) + '</g>'
    b += f'<g transform="translate(900 820) rotate(-90)">{didi(0, 0, 1.5)}</g>' + okelly(620, 830, 1.35) + campbell(1480, 830, 1.1, flip=-1) + glow(1260, 500, 560, .15)
    return svg(b, d)


def s7_taxi():
    d, b = sky("#10142a", "#2a2a4a")
    b += stars(R(7), 30, 1600, 260) + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="6" fill="{GOLD}" opacity=".7"/>' for x, y, w in ((60, 150, 400), (540, 210, 600), (1200, 120, 300), (200, 330, 700), (1000, 380, 500), (60, 500, 260)))
    b += '<rect y="680" width="1600" height="220" fill="#1a1a28"/>' + "".join(f'<rect x="{x}" y="770" width="180" height="8" fill="#e8e0b0" opacity=".6"/>' for x in range(-40, 1700, 300))
    b += f'<g transform="translate(800 690) rotate(-3)"><rect x="-340" y="-130" width="680" height="150" rx="40" fill="#1a1a1a"/><rect x="-250" y="-250" width="470" height="140" rx="30" fill="#1a1a1a"/><rect x="-232" y="-232" width="430" height="108" fill="#f4e8b0" opacity=".9"/><circle cx="-210" cy="30" r="52" fill="{INK}"/><circle cx="220" cy="30" r="52" fill="{INK}"/><circle cx="-210" cy="30" r="22" fill="#6a6a78"/><circle cx="220" cy="30" r="22" fill="#6a6a78"/><rect x="330" y="-80" width="40" height="22" fill="{GOLD}"/></g>'
    b += f'<circle cx="640" cy="560" r="36" fill="{SKIN}"/><path d="M606 552 Q640 500 676 552Z" fill="#e8d28a"/><circle cx="780" cy="570" r="30" fill="{SKIN}"/><path d="M752 570 Q752 520 810 540 L810 560Z" fill="#d0502a"/><circle cx="900" cy="570" r="28" fill="{SKIN}"/><path d="M874 566 Q880 530 920 548Z" fill="#241a1e"/>'
    return svg(b, d)


def ring_bg(r):
    d, b = sky("#1a1a2a", "#2a2a40")
    b += '<polygon points="0,0 1600,0 1600,900 0,900" fill="#1a1a2a"/><polygon points="0,440 1600,440 1600,900 0,900" fill="#2a2030"/>' + "".join(f'<circle cx="{x}" cy="40" r="26" fill="#fff4c8" opacity=".9"/><path d="M{x} 40 L{x-180} 560 L{x+180} 560Z" fill="#fff4c8" opacity=".06"/>' for x in (300, 800, 1300))
    b += crowd(0, 1600, 480, 20, 26, 11, 1.4, ("#2a2434", "#3a2a34", "#2a3040", "#4a3a2a")) + crowd(0, 1600, 560, 20, 24, 12, 1.6, ("#3a2a34", "#2a2434"))
    b += '<polygon points="120,640 1480,640 1560,820 40,820" fill="#c8a870"/>' + "".join(f'<path d="M{x1} {y} L{x2} {y}" stroke="#c4372e" stroke-width="8"/>' for x1, x2, y in ((140, 1460, 590), (160, 1440, 540)))
    b += '<rect x="130" y="470" width="14" height="200" fill="#e0e0e0"/><rect x="1456" y="470" width="14" height="200" fill="#e0e0e0"/>'
    return d, b


def boxer(x, y, s, trunks, torso=SKIN, arm=(60, -40), flip=1, head="#e8d28a"):
    b = f'<rect x="-26" y="-110" width="22" height="110" fill="{torso}"/><rect x="4" y="-110" width="22" height="110" fill="{torso}"/><rect x="-32" y="-130" width="64" height="50" fill="{trunks}"/><rect x="-36" y="-250" width="72" height="130" rx="14" fill="{torso}"/>'
    b += f'<circle cx="0" cy="-286" r="30" fill="{SKIN}"/><path d="M-30 -292 Q0 -332 30 -292Z" fill="{head}"/><path d="M-26 -230 L{-60} -190 L{-30} -170" stroke="{torso}" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M26 -236 L{arm[0]+30} {arm[1]-190} " stroke="{torso}" stroke-width="24" stroke-linecap="round"/><circle cx="{arm[0]+34}" cy="{arm[1]-192}" r="22" fill="#b02a2a"/><circle cx="-62" cy="-172" r="22" fill="#b02a2a"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def s7_boxing():
    d, b = ring_bg(1)
    b += boxer(520, 790, 1.7, "#3a8ad0", head="#e8d28a") + boxer(1080, 790, 1.7, INK, flip=-1, head="#241a1e") + f'<g transform="translate(800 790) scale(1.4)"><rect x="-14" y="-60" width="11" height="60" fill="{INK}"/><rect x="3" y="-60" width="11" height="60" fill="{INK}"/><path d="M-22 -60 L-17 -148 Q0 -158 17 -148 L22 -60Z" fill="{WHITE}"/><circle cx="0" cy="-168" r="16" fill="{SKIN}"/><path d="M-20 -178 H20 M-16 -178 Q0 -190 16 -178" stroke="#bbb" stroke-width="6"/><rect x="-14" y="-206" width="28" height="30" fill="{INK}"/></g>'
    return svg(b, d)


def s7_campbell_ring():
    d, b = ring_bg(2)
    b += campbell(560, 800, 1.7, bare=True) + boxer(1080, 800, 1.7, "#3a8ad0", flip=-1, arm=(-70, -50)) + f'<g transform="translate(830 800) scale(1.4)"><path d="M-22 -60 L-17 -148 Q0 -158 17 -148 L22 -60Z" fill="{WHITE}"/><rect x="-14" y="-60" width="11" height="60" fill="{INK}"/><rect x="3" y="-60" width="11" height="60" fill="{INK}"/><circle cx="0" cy="-168" r="16" fill="{SKIN}"/><path d="M14 -140 L56 -190" stroke="{WHITE}" stroke-width="12"/><circle cx="58" cy="-194" r="8" fill="{SKIN}"/></g>'
    b += didi(230, 640, 1.3, coat="#3a3a50") + okelly(1440, 700, 1.1, flip=-1) + '<g fill="#c4372e"><circle cx="520" cy="560" r="10"/><circle cx="600" cy="640" r="9"/><circle cx="590" cy="520" r="8"/></g>'
    return svg(b, d)


def s7_night_room():
    d, b = room("#1e2440", "#2e3456", "#2a2028", 700)
    b += f'<circle cx="1260" cy="230" r="120" fill="#f1e6cc" opacity=".9"/><rect x="1160" y="90" width="300" height="420" fill="none" stroke="#4a4a6a" stroke-width="14"/><path d="M1310 90 V510 M1160 300 H1460" stroke="#4a4a6a" stroke-width="10"/>'
    b += fireplace(120, 260, False, 360) + pug(300, 240, 1.4) + '<circle cx="332" cy="208" r="4" fill="#f1e6cc"/>' + f'<rect x="520" y="620" width="760" height="150" fill="#5a4a6a"/>' + f'<rect x="540" y="540" width="620" height="110" rx="26" fill="#d8dcea"/>' + lying_campbell(560, 650, .95)
    b += didi(1330, 810, 1.8, flip=-1) + f'<path d="M1180 640 q-40 10 -60 6" stroke="{SKIN}" stroke-width="22" stroke-linecap="round" fill="none"/>'
    return svg(b, d)
