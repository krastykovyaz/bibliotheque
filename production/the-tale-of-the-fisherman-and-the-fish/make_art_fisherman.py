#!/usr/bin/env python3
"""Pictures and covers for the Fisherman and the Fish: soft bright sea, round friendly people, a smiling golden fish."""
from kids_art import *

SAND = "#f2d9a0"


def wave_band(y, amp, col, op=1.0, step=200, x0=-100, x1=1700):
    d = f"M{x0} {y}"
    x = x0
    while x < x1:
        d += f" q{step/4} {-amp} {step/2} 0 q{step/4} {amp} {step/2} 0"
        x += step
    return f'<path d="{d} V900 H{x0} Z" fill="{col}" opacity="{op}"/>'


SEAS = {"calm": ("#bfe6ff", "#fff3d6", "#4aa8e0", "#2f8acb", 10, 200), "ripple": ("#c4e4fb", "#fdeccd", "#46a0d8", "#2c80bc", 22, 190),
        "cloudy": ("#b8cfe4", "#e8e4da", "#5090c0", "#3a74a4", 34, 220), "restless": ("#a8bcd8", "#d8d6de", "#4a7cb0", "#345c8c", 50, 240),
        "black": ("#7a84ac", "#c0b4c8", "#34508a", "#243868", 66, 270), "storm": ("#585e8c", "#a898b4", "#34447c", "#222c58", 100, 330)}


def sea(kind, y=470, sun=True):
    c1, c2, w1, w2, amp, step = SEAS[kind]
    b = ""
    if sun and kind in ("calm", "ripple"):
        b += sun_face(1380, 150, 72)
    if kind in ("calm", "ripple"):
        b += cloud(300, 150, .8) + cloud(900, 100, .55)
    else:
        col = {"cloudy": "#f2f2f6", "restless": "#d4d4e2", "black": "#9a9ab8", "storm": "#7c7ca4"}[kind]
        b += cloud(260, 150, 1.3, col) + cloud(780, 100, 1.1, col) + cloud(1300, 170, 1.5, col)
    b += wave_band(y, amp * .5, w1, 1, step * .7) + wave_band(y + 80, amp * .8, w2, .75, step) + wave_band(y + 190, amp, w1, .8, step * 1.15)
    return b


def shore(y=740):
    return f'<path d="M-20 {y} Q400 {y-70} 800 {y+6} T1620 {y-20} V900 H-20 Z" fill="{SAND}"/>' + "".join(
        f'<ellipse cx="{x}" cy="{y+110+(x%3)*14}" rx="14" ry="8" fill="#dcbc80"/>' for x in range(90, 1600, 190))


def sky(c, body):
    return svg(body, SEAS[c][0], SEAS[c][1])


def fish(x, y, s=1.0, flip=1, mood="smile", crown_=False):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += '<circle cx="0" cy="0" r="130" fill="#fff0a0" opacity=".28"/>'
    g += '<path d="M-80 0 Q-170 -90 -160 -20 Q-130 0 -160 20 Q-170 90 -80 0 Z" fill="#ffa62b"/>'
    g += '<path d="M-20 -52 Q10 -108 50 -52 Z M-10 52 Q0 92 34 54 Z" fill="#ffa62b"/>'
    g += '<ellipse cx="0" cy="0" rx="100" ry="62" fill="#ffc831"/>'
    g += "".join(f'<path d="M{a} {b} q18 16 0 32" stroke="#f0a018" stroke-width="6" fill="none" stroke-linecap="round"/>' for a, b in ((-60, -16), (-34, -34), (-34, 4), (-8, -16)))
    g += f'<circle cx="48" cy="-14" r="19" fill="#fff"/><circle cx="53" cy="-13" r="11" fill="{INK}"/><circle cx="57" cy="-17" r="4" fill="#fff"/>'
    g += f'<ellipse cx="60" cy="20" rx="14" ry="9" fill="{ROSE}" opacity=".6"/>'
    g += f'<path d="M74 18 Q88 32 98 12" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>' if mood == "smile" else f'<path d="M74 28 Q86 18 98 24" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if crown_:
        g += f'<path d="M-6 -58 L-12 -100 L10 -80 L26 -110 L42 -80 L62 -100 L56 -56 Z" fill="{GOLD}" stroke="#d9a020" stroke-width="4"/>'
    return g + '</g>'


def splash(x, y, s=1.0):
    return at(x, y, s, "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#eaf8ff"/>' for dx, dy, r in ((-90, -30, 14), (-60, -76, 11), (0, -96, 15), (64, -70, 12), (94, -26, 15), (-30, -50, 8), (32, -52, 9))) +
              '<ellipse cx="0" cy="8" rx="120" ry="24" fill="#eaf8ff" opacity=".8"/>')


def oldman(x, y, s=1.0, mood="smile", lh=(-66, -60), rh=(66, -60), hold="", flip=1):
    return man(x, y, s, "#8a9aa8", "none", "#e8e8ee", mood, lh, rh, hold, flip, pants="#7a6a5a")


def oldwoman(x, y, s=1.0, mood="sulk", lh=(-70, -110), rh=(70, -110), flip=1, robe="#9a7a8a", hold=""):
    kerchief = ('<path d="M-52 -208 Q-58 -272 0 -272 Q58 -272 52 -208 Q40 -240 0 -240 Q-40 -240 -52 -208 Z" fill="#d86a5a"/>'
                '<path d="M-50 -204 Q-52 -160 -24 -154 L-34 -196 Z M50 -204 Q52 -160 24 -154 L34 -196 Z" fill="#d86a5a"/>')
    body = lady(0, 0, 1.0, robe=robe, trim="#e8d8b0", hair="#d8d8e0", hat="", mood=mood, lh=lh, rh=rh, hold=hold)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{body}{kerchief}</g>'


def dugout(x, y, s=1.0):
    g = f'<path d="M-230 0 Q-220 -210 0 -220 Q220 -210 230 0 Z" fill="#b89460"/><path d="M-230 0 Q-220 -210 0 -220 Q220 -210 230 0" stroke="#8fb866" stroke-width="40" fill="none" stroke-linecap="round"/>'
    g += '<rect x="-60" y="-120" width="120" height="120" rx="30" fill="#6a4a34"/><rect x="-46" y="-106" width="92" height="106" rx="22" fill="#8a6444"/>'
    g += f'<circle cx="26" cy="-52" r="8" fill="{GOLD}"/><circle cx="130" cy="-80" r="30" fill="#ffe9a0" stroke="#8a6444" stroke-width="10"/><rect x="-160" y="-250" width="34" height="76" fill="#8a6444"/>'
    return at(x, y, s, g)


def trough(x, y, s=1.0, broken=False):
    g = '<ellipse cx="0" cy="10" rx="150" ry="14" fill="#000" opacity=".1"/>'
    if broken:
        g += '<path d="M-150 -70 L-20 -66 L-40 -34 L-14 0 L-110 0 Z" fill="#a87848"/><path d="M150 -66 L12 -60 L-8 -30 L20 0 L108 0 Z" fill="#a87848"/>'
        g += '<path d="M-150 -70 L-20 -66 M150 -66 L12 -60" stroke="#d8a870" stroke-width="16" stroke-linecap="round"/>'
    else:
        g += '<path d="M-150 -70 H150 L108 0 H-108 Z" fill="#e0a860"/><path d="M-150 -70 H150" stroke="#ffd898" stroke-width="18" stroke-linecap="round"/><path d="M-130 -42 H130" stroke="#c08848" stroke-width="8"/>'
        g += "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fff" opacity=".9"/>' for a, b, r in ((-60, -84, 20), (-26, -94, 26), (16, -86, 22), (54, -80, 14)))
    return at(x, y, s, g)


def wheel(x, y, s=1.0):
    g = '<circle cx="0" cy="-90" r="72" fill="none" stroke="#a87848" stroke-width="14"/>' + "".join(f'<path d="M0 -90 L{72*math.cos(i*math.pi/4):.0f} {-90+72*math.sin(i*math.pi/4):.0f}" stroke="#a87848" stroke-width="6"/>' for i in range(8))
    g += '<path d="M-60 0 L0 -90 L60 0" stroke="#8a5a34" stroke-width="12" fill="none"/><ellipse cx="112" cy="-110" rx="26" ry="38" fill="#fff4e0"/><path d="M112 -72 V0" stroke="#8a5a34" stroke-width="10"/>'
    return at(x, y, s, g)


def net(x, y, s=1.0):
    g = "".join(f'<path d="M0 0 Q{dx*.6} {40+abs(dx)*.1} {dx} 190" stroke="#8a6a4a" stroke-width="5" fill="none"/>' for dx in range(-200, 201, 50))
    g += "".join(f'<path d="M{-k} {k*.95} Q0 {k*1.25} {k} {k*.95}" stroke="#8a6a4a" stroke-width="5" fill="none"/>' for k in (50, 100, 150, 200))
    g += "".join(f'<circle cx="{dx}" cy="196" r="10" fill="#c88a50"/>' for dx in range(-200, 201, 50))
    return at(x, y, s, g)


@art("1_hut", "The old fisherman mends his net and the old woman spins beside their little dugout by the blue sea", [[0.3, 0.62], [0.62, 0.75], [0.85, 0.25]])
def a1():
    b = sea("calm") + shore(690) + dugout(330, 770, 1.15) + wheel(840, 830, 1.0) + oldwoman(730, 840, 1.0, "smile", lh=(-40, -90), rh=(80, -100))
    return sky("calm", b + net(1220, 640, .9) + oldman(1330, 850, 1.05, "smile", lh=(-90, -130), rh=(40, -90)))


@art("2_net", "The old man stands on the shore and casts his net into the blue sea", [[0.3, 0.6], [0.65, 0.65], [0.85, 0.2]])
def a2():
    b = sea("calm") + net(1000, 450, 1.25) + shore(760) + oldman(430, 850, 1.25, "smile", lh=(40, -190), rh=(110, -170))
    b += '<path d="M570 640 Q800 360 1000 450" stroke="#8a6a4a" stroke-width="7" fill="none"/>'
    return sky("calm", b)


@art("3_goldfish", "The golden fish leaps in a bright splash and talks to the surprised old man", [[0.66, 0.5], [0.24, 0.62], [0.5, 0.4]])
def a3():
    b = sea("calm") + shore(760) + net(960, 610, .8) + splash(1060, 640, 1.3) + fish(1060, 440, 1.9, -1)
    b += oldman(380, 850, 1.3, "open", lh=(-100, -190), rh=(100, -150)) + sparkles(R(3), 14, 800, 1330, 250, 600, "#fff6b0")
    return sky("calm", b)


@art("4_scold", "The old woman scolds beside the cracked wash trough while the old man shrugs", [[0.62, 0.55], [0.3, 0.6], [0.5, 0.85]])
def a4():
    b = sea("calm") + shore(660) + dugout(230, 750, 1.0) + trough(800, 850, 1.2, True)
    return sky("calm", b + oldwoman(1130, 850, 1.25, "sulk", lh=(-130, -170), rh=(70, -90)) + oldman(470, 850, 1.2, "sulk", lh=(-90, -90), rh=(90, -90)))


def calling(kind, fy=520, mood="smile"):
    b = sea(kind) + shore(770) + splash(1050, fy + 150, 1.0) + fish(1050, fy, 1.4, -1, mood)
    return sky(kind, b + oldman(430, 860, 1.3, "smile" if kind in ("calm", "ripple") else "sulk", lh=(-40, -60), rh=(120, -150)))


@art("5_calling", "The old man calls the golden fish on a gently rippling sea", [[0.65, 0.58], [0.27, 0.65], [0.5, 0.25]])
def a5():
    return calling("ripple")


@art("5b_cloudy", "The old man calls the golden fish while the sea turns cloudy", [[0.65, 0.58], [0.27, 0.65], [0.5, 0.2]])
def a5b():
    return calling("cloudy")


@art("5c_restless", "The golden fish listens to the old man while restless waves roll under a grey sky", [[0.65, 0.58], [0.27, 0.65], [0.5, 0.2]])
def a5c():
    return calling("restless")


@art("9b_black", "The sea has turned dark blue, and the golden fish looks up at the worried old man", [[0.65, 0.58], [0.27, 0.65], [0.5, 0.2]])
def a9b():
    return calling("black", 500, "worry")


@art("6_newtrough", "A new wash trough full of soap bubbles, and the old woman still frowning", [[0.5, 0.82], [0.7, 0.55], [0.3, 0.6]])
def a6():
    b = sea("ripple") + shore(660) + dugout(230, 750, 1.0) + trough(820, 840, 1.35)
    return sky("ripple", b + oldwoman(1170, 850, 1.25, "sulk", lh=(-90, -90), rh=(110, -150)) + oldman(480, 850, 1.15, "open"))


def meadowbg(y=640):
    return cloud(300, 130, .8) + cloud(1150, 110, .6) + meadow(y)


@art("7_cottage", "A fine new cottage with a bright upper room, a white chimney and oak gates, and the old woman at the window", [[0.5, 0.45], [0.58, 0.68], [0.2, 0.75]], "leaves")
def a7():
    b = meadowbg(660) + '<rect x="1000" y="130" width="70" height="200" fill="#fff4ea"/><rect x="990" y="120" width="90" height="26" rx="6" fill="#c86a4a"/>'
    b += terem(520, 760, 600, 340) + '<rect x="720" y="150" width="200" height="140" rx="14" fill="#e0a870"/><path d="M690 164 L820 70 L950 164 Z" fill="#c0392b"/><rect x="770" y="180" width="100" height="80" rx="30" fill="#ffe9a0" stroke="#7a4a2a" stroke-width="8"/>'
    b += at(975, 640, .5, oldwoman(0, 0, 1.0, "sulk"))
    b += "".join(f'<rect x="{x}" y="640" width="34" height="140" rx="8" fill="#b07a42"/>' for x in range(1180, 1580, 44)) + '<rect x="1170" y="680" width="420" height="18" fill="#8a5a30"/>'
    return svg(b + oldman(260, 850, 1.1, "open", lh=(-90, -150), rh=(90, -150)) + flowers(R(7), 40, 780, 890), "#bfe3ff", "#fff6e6")


@art("8_lady", "The old woman, now a noble lady in furs, pearls and red boots, stands on the porch of a tall mansion", [[0.5, 0.55], [0.22, 0.65], [0.75, 0.3]])
def a8():
    b = meadowbg(680) + terem(900, 730, 560, 480, "#e8a060", "#8a4ab0") + '<rect x="340" y="700" width="560" height="40" rx="10" fill="#c8864a"/><rect x="320" y="740" width="600" height="40" rx="10" fill="#b07440"/>'
    pearls = "".join(f'<circle cx="{x}" cy="{-150+ (900-x*x)*.02:.0f}" r="8" fill="#fff"/>' for x in range(-30, 31, 12))
    boots = '<ellipse cx="-28" cy="8" rx="24" ry="14" fill="#d8362c"/><ellipse cx="28" cy="8" rx="24" ry="14" fill="#d8362c"/>'
    b += at(620, 695, 1.35, lady(0, 0, 1.0, robe="#6a4030", trim=GOLD, hair="#d8d8e0", hat="kokoshnik", mood="sulk", lh=(-90, -100), rh=(90, -190), hold=pearls) + boots)
    b += man(190, 850, .95, "#3a9a6a", "none", None, "open") + man(1260, 860, .95, "#e08a2a", "none", None, "open")
    return svg(b + oldman(1030, 870, 1.0, "sulk", lh=(-70, -70), rh=(60, -60)), "#c8e6ff", "#fff0da")


@art("9_angry", "The old woman in her finery points toward the sea while the old man clasps his hands", [[0.6, 0.55], [0.3, 0.62], [0.85, 0.35]])
def a9():
    b = room("#f8dcc0", "#c98a5a") + window(1200, 130, 300, 360, "#9cc4e0")
    b += f'<path d="M1210 420 q50 -26 100 0 t100 0 t80 0 V480 H1210 Z" fill="#4a7cb0"/>'
    b += at(850, 860, 1.5, lady(0, 0, 1.0, robe="#7a3a6a", trim=GOLD, hair="#d8d8e0", hat="kokoshnik", mood="sulk", lh=(-80, -90), rh=(140, -190)))
    return svg(b + oldman(380, 860, 1.4, "sulk", lh=(20, -120), rh=(40, -120)))


def palace(wall="#ffe6c0"):
    b = f'<rect width="1600" height="900" fill="{wall}"/><rect y="680" width="1600" height="220" fill="#c86a6a"/>'
    b += "".join(f'<path d="M{x} 680 V260 Q{x+140} 80 {x+280} 260 V680" fill="#fff4dc" stroke="#e0b050" stroke-width="18"/>' for x in (80, 660, 1240))
    return b


@art("10_tsaritsa", "The old woman sits as tsaritsa at a golden table with honey-cakes, with lords and guards around her", [[0.5, 0.5], [0.5, 0.82], [0.14, 0.55]], "flicker")
def a10():
    b = palace()
    axe = lambda x: f'<rect x="{x-8}" y="250" width="16" height="520" rx="8" fill="#a8783a"/><path d="M{x} 260 Q{x+86} 290 {x} 350 Z" fill="#c8d4e0"/>'
    b += man(200, 800, 1.15, "#c0392b", "cap", "#4a3326") + axe(300) + man(1400, 800, 1.15, "#c0392b", "cap", "#7a4a2a") + axe(1300)
    b += man(490, 740, 1.05, "#3a9a6a", "cap", "#c8a060", rh=(96, -120)) + man(1110, 740, 1.05, "#4a7ab8", "cap", "#8a8a8a", lh=(-96, -120))
    b += '<rect x="670" y="240" width="260" height="460" rx="120" fill="#d9a020"/><rect x="694" y="266" width="212" height="430" rx="96" fill="#b04050"/>'
    b += at(800, 730, 1.4, lady(0, 0, 1.0, robe="#8a2a8a", trim=GOLD, hair="#d8d8e0", hat="crown", mood="sulk"))
    b += '<rect x="520" y="640" width="560" height="44" rx="14" fill="#ffd36b"/><rect x="560" y="684" width="480" height="170" fill="#e0564a"/>'
    b += "".join(f'<rect x="{x}" y="600" width="74" height="42" rx="14" fill="#b8743a"/><circle cx="{x+37}" cy="620" r="10" fill="#ffe0a0"/>' for x in (580, 680, 860))
    b += '<path d="M990 642 L980 570 H1030 L1020 642 Z" fill="#d83a60"/>'
    return svg(b)


@art("10b_door", "The old man is shown out of the palace doors while the people laugh", [[0.45, 0.65], [0.78, 0.65], [0.18, 0.45]])
def a10b():
    b = '<rect width="1600" height="900" fill="#cfe6ff"/>' + cloud(1200, 140, .9)
    b += '<rect x="0" y="120" width="620" height="660" fill="#ffe2b0"/><path d="M-20 130 L310 -40 L640 130 Z" fill="#c0392b"/><path d="M170 780 V420 Q310 260 450 420 V780 Z" fill="#8a4a2a"/>'
    b += meadow(760)
    b += man(240, 780, 1.0, "#3a9a6a", "cap", "#c8a060", rh=(110, -150)) + oldman(640, 860, 1.25, "sulk", lh=(-90, -150), rh=(90, -150), flip=-1)
    b += man(1100, 850, 1.0, "#e08a2a", "cap", "#7a4a2a", "open", lh=(-100, -170)) + lady(1300, 860, 1.0, robe="#3a8ac0", hat="kokoshnik", mood="open") + man(1480, 850, .9, "#8e5ac8", "cap", None, "open", young=True)
    return svg(b)


@art("11_storm", "Big dark blue waves roll under a stormy sky while the old man calls from the shore", [[0.62, 0.55], [0.22, 0.65], [0.7, 0.2]], "rain")
def a11():
    b = sea("storm", 440) + shore(790) + splash(1080, 660, 1.5) + fish(1080, 490, 1.35, -1, "worry")
    return sky("storm", b + oldman(330, 870, 1.2, "sulk", lh=(-50, -70), rh=(110, -170)))


@art("12_gone", "The golden fish flicks her tail and swims away into the deep sea without a word", [[0.65, 0.6], [0.2, 0.68], [0.5, 0.3]])
def a12():
    b = sea("black", 430) + splash(1180, 580, 1.6)
    b += at(1180, 590, 1.6, '<path d="M0 0 Q-8 -60 -80 -110 Q-30 -100 0 -66 Q30 -100 80 -110 Q8 -60 0 0 Z" fill="#ffb62b"/>')
    return sky("black", b + shore(780) + oldman(340, 870, 1.25, "sulk", lh=(-40, -50), rh=(40, -50)))


@art("13_trough", "The old woman sits quietly on the step of the old dugout with the broken trough before her, and the old man beside her", [[0.55, 0.72], [0.35, 0.55], [0.8, 0.3]])
def a13():
    b = sea("calm") + shore(660) + dugout(520, 760, 1.3)
    sit = oldwoman(0, 0, 1.0, "sulk", lh=(-30, -90), rh=(30, -90))
    b += at(560, 790, 1.05, sit) + '<rect x="430" y="780" width="260" height="34" rx="10" fill="#a87848"/>' + trough(850, 860, 1.25, True)
    return sky("calm", b + oldman(1190, 850, 1.2, "smile", lh=(-80, -70), rh=(60, -60)))


def cover(ru=False):
    b = sparkles(R(9), 50, 0, 3000, 60, 1300, "#fff6c8")
    b += wave_band(1850, 60, "#3a9ad8", 1, 420, -200, 3200).replace("V900", "V3000") + wave_band(2200, 80, "#2a80c0", 1, 480, -200, 3200).replace("V900", "V3000")
    b += at(1840, 1980, 1.0, splash(0, 0, 3.2)) + fish(1850, 1580, 3.9, -1, "smile", True)
    b += '<path d="M-20 2680 Q700 2480 1500 2700 T3020 2620 V3000 H-20 Z" fill="#f2d9a0"/>' + at(620, 2830, 2.9, oldman(0, 0, 1.0, "open", lh=(-70, -100), rh=(110, -190)))
    b += at(2450, 2900, 1.9, trough(0, 0, 1.0, True))
    if ru:
        return cover_svg(b, "АЛЕКСАНДР ПУШКИН", ["Сказка о рыбаке", "и рыбке"], "#17487c", "#7cc4e8", size=240)
    return cover_svg(b, "ALEXANDER PUSHKIN", ["The Tale of the", "Fisherman", "and the Fish"], "#17487c", "#7cc4e8")


REG_COVERS = {"cover": cover, "cover_ru": lambda: cover(True)}

if __name__ == "__main__":
    write()
    for n, fn in REG_COVERS.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    render()
