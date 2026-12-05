#!/usr/bin/env python3
"""Illustrations and cover for "The Tale of the Priest and of His Workman Balda" (Pushkin) as SVG: soft, bright, rounded picture-book style for children.
The devils are small, round and comic; nothing frightening. Characters and props: art_chars.py, art_props.py + the ones below. Writes art/<name>.svg."""
from art_props import *

PRIEST_COAT, DEV_OLD, DEV_IMP = "#8a6ab8", "#7f94d8", "#c79af2"


def priest(x, y, s=1.0, mood="smile", lh=(-70, -70), rh=(70, -70), flip=1, hold="", sweat=False, sparks=False):
    """A plump priest in a plum robe with a tall hat, a gold cross and a very shiny round forehead."""
    m = man(0, 0, 1.0, coat=PRIEST_COAT, hat="x", beard="#e2dad2", mood=mood, lh=lh, rh=rh, pants="#5a4a7a", hold=hold)
    ex = (f'<path d="M-44 -266 Q-46 -318 0 -318 Q46 -318 44 -266 Z" fill="#4a3a6a"/><rect x="-52" y="-276" width="104" height="16" rx="8" fill="#4a3a6a"/>'
          f'<path d="M0 -150 V-104 M-14 -134 H14" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>'
          f'<ellipse cx="-18" cy="-252" rx="14" ry="7" fill="#fff" opacity=".7"/>')
    if sweat: ex += f'<path d="M58 -262 q-8 16 0 24 q8 -8 0 -24 Z" fill="#8cc4ee"/><path d="M-62 -250 q-8 16 0 24 q8 -8 0 -24 Z" fill="#8cc4ee"/>'
    if sparks: ex += sparkles(R(7), 5, -70, 70, -330, -250, "#ffd36b")
    m = m[:-4] + ex + '</g>'
    return f'<g transform="translate({x} {y}) scale({s*1.2*flip} {s})">{m}</g>'


def balda(x, y, s=1.0, mood="smile", lh=(-70, -70), rh=(70, -70), flip=1, hold=""):
    """A strong cheerful young workman: mustard shirt, green cap, no beard."""
    m = man(0, 0, 1.0, coat="#f0a64a", hat="cap", hatcol="#4a9a6a", beard=None, mood=mood, lh=lh, rh=rh, pants="#6a5a8a", hold=hold, young=True)
    m = m[:-4] + '</g>'
    return f'<g transform="translate({x} {y}) scale({s*1.08*flip} {s*1.05})">{m}</g>'


def wife(x, y, s=1.0, mood="smile", lh=(-60, -80), rh=(60, -80), flip=1, hold=""):
    return lady(x, y, s, robe="#ee7a9a", trim=GOLD, hair="#6a4a2a", hat="kokoshnik", mood=mood, lh=lh, rh=rh, flip=flip, hold=hold)


def girl(x, y, s=.55, mood="smile", flip=1):
    return lady(x, y, s, robe="#8cc4ee", trim="#fff", hair="#c8903a", hat="", mood=mood, flip=flip)


def boy(x, y, s=.5, mood="smile", flip=1, lh=(-70, -70), rh=(70, -70)):
    return man(x, y, s, coat="#6cbf72", hat="cap", hatcol="#e0564a", beard=None, mood=mood, lh=lh, rh=rh, pants="#4a7ab8", young=True, flip=flip)


def devil(x, y, s=1.0, kind="imp", mood="smile", flip=1, arms="down", sweat=False, tongue=False, beard=True):
    """A round, comic little devil: lilac (imp) or blue-violet with a seaweed beard (old). Horns are small stubs, the tail is a curl with a heart."""
    c = DEV_IMP if kind == "imp" else DEV_OLD
    cl = "#e6d2fb" if kind == "imp" else "#bccaf2"
    hr = 56 if kind == "imp" else 66
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<ellipse cx="0" cy="6" rx="80" ry="12" fill="#000" opacity=".1"/>'
    g += f'<path d="M-50 -60 Q-130 -70 -110 -140 Q-100 -170 -80 -150" stroke="{c}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-80 -150 q-14 -14 -2 -24 q10 -8 16 4 q10 -10 18 2 q4 18 -32 18 Z" fill="#ff7a9a"/>'
    g += f'<rect x="-44" y="-60" width="30" height="62" rx="14" fill="{c}"/><rect x="14" y="-60" width="30" height="62" rx="14" fill="{c}"/><ellipse cx="-34" cy="-2" rx="26" ry="12" fill="#6a4a8a"/><ellipse cx="34" cy="-2" rx="26" ry="12" fill="#6a4a8a"/>'
    g += f'<ellipse cx="0" cy="-110" rx="68" ry="72" fill="{c}"/><ellipse cx="0" cy="-100" rx="42" ry="48" fill="{cl}"/>'
    if arms == "up":
        g += f'<path d="M-58 -130 Q-92 -180 -70 -240" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M58 -130 Q92 -180 70 -240" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    elif arms == "wave":
        g += f'<path d="M-58 -100 Q-90 -80 -84 -50" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M58 -130 Q96 -170 88 -220" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<path d="M-58 -110 Q-94 -86 -80 -54" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M58 -110 Q94 -86 80 -54" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-{hr-6} -206 L-{hr+40} -250 L-{hr-26} -176 Z" fill="{c}"/><path d="M{hr-6} -206 L{hr+40} -250 L{hr+26} -176 Z" fill="{c}"/>'
    g += f'<circle cx="0" cy="-196" r="{hr}" fill="{c}"/>'
    tp = 196 + hr
    g += f'<path d="M-34 -{tp-8} L-46 -{tp+36} L-10 -{tp-2} Z" fill="#fff0c8"/><path d="M34 -{tp-8} L46 -{tp+36} L10 -{tp-2} Z" fill="#fff0c8"/>'
    if kind == "old":
        if beard: g += f'<path d="M-52 -176 Q-60 -110 -20 -96 Q0 -80 20 -96 Q60 -110 52 -176 Q30 -150 0 -154 Q-30 -150 -52 -176 Z" fill="#6cc0a8"/><path d="M-30 -112 q-4 20 6 28 M0 -102 q0 24 8 30 M26 -112 q6 18 -2 28" stroke="#4aa088" stroke-width="6" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M-40 -246 Q-26 -254 -12 -246 M12 -246 Q26 -254 40 -246" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round"/>'
    g += face(0, -196, hr, mood)
    if tongue: g += f'<path d="M-10 -160 Q0 -128 12 -160 Z" fill="#ff7a9a"/>'
    if sweat: g += f'<path d="M{hr+8} -226 q-9 18 0 28 q9 -10 0 -28 Z" fill="#8cc4ee"/><path d="M-{hr+14} -214 q-9 18 0 28 q9 -10 0 -28 Z" fill="#8cc4ee"/>'
    return g + '</g>'


def hare(x, y, s=1.0, flip=1, mood="smile"):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<ellipse cx="0" cy="6" rx="70" ry="10" fill="#000" opacity=".1"/>'
    g += f'<circle cx="-62" cy="-50" r="20" fill="#fff"/><ellipse cx="0" cy="-48" rx="64" ry="46" fill="#d8c0a8"/><ellipse cx="14" cy="-38" rx="40" ry="28" fill="#f4e8d8"/>'
    g += f'<ellipse cx="30" cy="-6" rx="30" ry="12" fill="#d8c0a8"/><ellipse cx="-28" cy="-6" rx="26" ry="12" fill="#d8c0a8"/>'
    g += f'<ellipse cx="34" cy="-120" rx="14" ry="48" fill="#d8c0a8" transform="rotate(-8 34 -120)"/><ellipse cx="34" cy="-120" rx="6" ry="36" fill="#ffb0b8" transform="rotate(-8 34 -120)"/>'
    g += f'<ellipse cx="60" cy="-124" rx="14" ry="48" fill="#d8c0a8" transform="rotate(14 60 -124)"/><ellipse cx="60" cy="-124" rx="6" ry="36" fill="#ffb0b8" transform="rotate(14 60 -124)"/>'
    g += f'<circle cx="48" cy="-72" r="34" fill="#d8c0a8"/><circle cx="60" cy="-78" r="5" fill="{INK}"/><ellipse cx="78" cy="-66" rx="8" ry="6" fill="#ff8a9a"/><circle cx="46" cy="-62" r="8" fill="{ROSE}" opacity=".5"/>'
    return g + '</g>'


def sack(x, y, s=1.0, open_=False, flip=1):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="6" rx="90" ry="12" fill="#000" opacity=".1"/>'
    g += f'<path d="M-80 0 Q-110 -90 -50 -150 L50 -150 Q110 -90 80 0 Q0 16 -80 0 Z" fill="#d8a868"/><path d="M-44 -150 Q-60 -190 -36 -204 L36 -204 Q60 -190 44 -150 Z" fill="#c89858"/>'
    g += f'<path d="M-48 -158 Q0 -142 48 -158" stroke="#9a6a3a" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-40 -60 Q0 -40 40 -60" stroke="#b88848" stroke-width="6" fill="none"/>'
    g += f'<circle cx="0" cy="-90" r="30" fill="{GOLD}" stroke="#d9a020" stroke-width="5"/><circle cx="0" cy="-90" r="18" fill="none" stroke="#d9a020" stroke-width="4"/>'
    if open_: g += "".join(f'<circle cx="{cx}" cy="{cy}" r="18" fill="{GOLD}" stroke="#d9a020" stroke-width="4"/>' for cx, cy in ((-24, -214), (10, -224), (36, -208), (-4, -196)))
    return g + '</g>'


def rope_coil(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-12" rx="70" ry="22" fill="#e0b878" stroke="#b88848" stroke-width="6"/><ellipse cx="0" cy="-22" rx="52" ry="15" fill="#e8c888" stroke="#b88848" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-30" rx="32" ry="9" fill="#f0d898" stroke="#b88848" stroke-width="5"/></g>')


def stall(x, y, w, col, goods="#e0564a"):
    g = f'<rect x="{x}" y="{y-150}" width="{w}" height="150" fill="#d8a868"/><rect x="{x}" y="{y-60}" width="{w}" height="14" fill="#b88848"/>'
    n = int(w // 40)
    g += "".join(f'<path d="M{x+i*w/n:.0f} {y-240} h{w/n:.0f} v50 q-{w/n/2:.0f} 26 -{w/n:.0f} 0 Z" fill="{col if i%2==0 else "#fff"}"/>' for i in range(n))
    g += "".join(f'<circle cx="{x+30+k*34}" cy="{y-76}" r="16" fill="{goods}"/>' for k in range(int((w - 40) // 34)))
    return g


def beach(y=600, h=900):
    return (f'<path d="M0 {y} Q400 {y-30} 800 {y+10} T1600 {y-10} V{h} H0 Z" fill="#f6e2b0"/><path d="M0 {y+120} Q500 {y+80} 900 {y+130} T1600 {y+100} V{h} H0 Z" fill="#efd498" opacity=".8"/>'
            + "".join(f'<circle cx="{(i*173)%1600}" cy="{y+60+(i*53)%220}" r="{3+i%4}" fill="#e4c488"/>' for i in range(30)))


def surf(y=600):
    return f'<path d="M0 {y} Q100 {y-18} 200 {y} T400 {y} T600 {y} T800 {y} T1000 {y} T1200 {y} T1400 {y} T1600 {y}" stroke="#fff" stroke-width="12" fill="none" opacity=".85" stroke-linecap="round"/>'


def stick(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-150" width="16" height="300" rx="8" fill="#a8743a"/><path d="M0 -90 l28 -26" stroke="#a8743a" stroke-width="9" stroke-linecap="round"/></g>'


def notes(x, y):
    return f'<g fill="#e0564a" opacity=".8"><circle cx="{x}" cy="{y}" r="9"/><path d="M{x+8} {y} v-34 q14 4 16 20" stroke="#e0564a" stroke-width="5" fill="none"/><circle cx="{x+44}" cy="{y-30}" r="8"/><path d="M{x+52} {y-30} v-30" stroke="#e0564a" stroke-width="5"/></g>'


def shore(r, sea_y=470):
    return sea(sea_y, "#7cc4ee", "#5aa8e0", r) + beach(sea_y + 130) + surf(sea_y + 124)


def waves_front(x0, x1, y):
    """A strip of water drawn in front of a devil standing in the sea, so that it looks half hidden."""
    return f'<path d="M{x0} {y} Q{(x0+x1)/2} {y-26} {x1} {y} L{x1} {y+60} Q{(x0+x1)/2} {y+86} {x0} {y+60} Z" fill="#7cc4ee" opacity=".92"/><path d="M{x0} {y} Q{(x0+x1)/2} {y-26} {x1} {y}" stroke="#fff" stroke-width="10" fill="none" opacity=".85" stroke-linecap="round"/>'


SKYBG = '<rect width="1600" height="900" fill="url(#sky)"/>'


# ------------------------------------------------------------------------------------------------------------------------------------------
def s1():   # the market: the priest meets Balda
    r = R(1); b = SKYBG + sun_face(1380, 150, 70) + cloud(300, 130, .9) + cloud(900, 90, .6)
    b += f'<rect y="640" width="1600" height="260" fill="#e8d4a8"/><path d="M0 640 H1600" stroke="#c8a870" stroke-width="8"/>'
    b += "".join(f'<path d="M{x} 700 q40 -16 80 0 M{x+30} 780 q40 -16 80 0" stroke="#d8c090" stroke-width="6" fill="none"/>' for x in range(0, 1600, 220))
    b += stall(60, 640, 360, "#ee7a9a", "#e0564a") + stall(1180, 640, 380, "#6cbf72", "#ffc83a") + stall(620, 640, 340, "#8cc4ee", "#ff9c3a")
    b += f'<path d="M0 60 Q400 120 800 60 T1600 60" stroke="#8a6a4a" stroke-width="6" fill="none"/>' + "".join(f'<path d="M{x} {64 + (18 if i % 2 else 0)} l24 0 l-12 40 Z" fill="{c}"/>' for i, (x, c) in enumerate(zip(range(60, 1560, 100), ("#ee7a9a", "#ffd36b", "#6cbf72", "#8cc4ee") * 5)))
    b += priest(420, 880, 1.15, "smile", lh=(-80, -60), rh=(70, -110)) + balda(1100, 880, 1.2, "smile", lh=(-60, -150), rh=(70, -60), flip=-1)
    b += sparkles(r, 8, 100, 1500, 120, 420, "#fff6c8")
    return svg(b, "#bfe6ff", "#fff3d6")


def s2():   # Balda does everything: the whole family likes him
    r = R(2); b = room("#ffe8c8", "#d9a56a") + window(1060, 110, 360, 300, "#bfe6ff") + tilestove(260, 690, 1.0, True)
    b += f'<ellipse cx="260" cy="270" rx="70" ry="40" fill="#fff" opacity=".6"/><ellipse cx="300" cy="200" rx="50" ry="30" fill="#fff" opacity=".5"/>'
    b += f'<rect x="560" y="640" width="440" height="40" rx="12" fill="#b57a4a"/><rect x="590" y="680" width="26" height="140" fill="#9a6a3a"/><rect x="944" y="680" width="26" height="140" fill="#9a6a3a"/>'
    b += f'<ellipse cx="700" cy="620" rx="64" ry="20" fill="#fff"/><path d="M640 616 Q700 560 760 616 Z" fill="#fff"/><circle cx="720" cy="600" r="16" fill="#fff" stroke="#e8d8b8" stroke-width="4"/>'
    b += balda(780, 880, 1.25, "smile", lh=(-80, -90), rh=(60, -110), hold=f'<ellipse cx="62" cy="-124" rx="18" ry="22" fill="#fffaf0" stroke="#e8d8b8" stroke-width="4"/>')
    b += wife(1230, 880, 1.15, "smile", lh=(-60, -120), rh=(70, -140)) + girl(1440, 880, .9, "smile") + boy(560, 880, .85, "smile", lh=(60, -110), rh=(30, -50))
    b += notes(1400, 520) + sparkles(r, 7, 500, 1000, 140, 500, "#ffd36b")
    return svg(b, "#ffe8c8", "#ffe8c8")


def s3():   # evening: the priest worries and his wife whispers a plan
    r = R(3); b = room("#f6dcc0", "#c98a5a") + window(120, 110, 400, 360, "#3a4a8a")
    b += "".join(f'<circle cx="{r.randint(140, 500)}" cy="{r.randint(130, 450)}" r="{r.uniform(2, 5):.1f}" fill="#fff6c8"/>' for _ in range(14)) + moon_face(380, 230, 50)
    b += f'<rect x="640" y="640" width="360" height="30" rx="10" fill="#b57a4a"/><rect x="670" y="670" width="24" height="150" fill="#9a6a3a"/><rect x="950" y="670" width="24" height="150" fill="#9a6a3a"/>'
    b += f'<rect x="800" y="590" width="30" height="52" rx="8" fill="#fff6dc"/><ellipse cx="815" cy="574" rx="14" ry="22" fill="{GOLD}"/><circle cx="815" cy="570" r="70" fill="{GOLD}" opacity=".22"/>'
    b += f'<ellipse cx="1500" cy="860" rx="140" ry="30" fill="#e8c878"/>' + balda(1470, 800, .45, "sleep", flip=-1) + f'<text x="1420" y="560" font-family="Georgia,serif" font-size="46" fill="#7a6a9a" opacity=".8">z z</text>'
    b += priest(520, 880, 1.2, "sulk", lh=(-70, -40), rh=(80, -60), sweat=True) + wife(1060, 880, 1.2, "smile", lh=(-60, -60), rh=(40, -170))
    b += sparkles(R(4), 6, 1000, 1180, 300, 480, "#ffe27a")
    return svg(b, "#f6dcc0", "#f6dcc0")


def s4():   # Balda sits at the sea and dips his rope; the old devil climbs out
    r = R(4); b = shore(r, 470) + sun_face(220, 150, 70) + cloud(900, 120, .8) + cloud(1350, 200, .6)
    b += devil(1100, 640, 1.15, "old", "open", sweat=True) + waves_front(880, 1340, 580)
    b += f'<path d="M520 740 Q700 700 780 650 Q860 610 940 640" stroke="#e0b878" stroke-width="14" fill="none" stroke-linecap="round"/>'
    b += balda(420, 880, 1.2, "smile", lh=(40, -70), rh=(80, -80)) + rope_coil(250, 880, .9)
    b += sparkles(r, 8, 1000, 1500, 100, 330, "#fff")
    return svg(b, "#bfe6ff", "#fff3d6")


def s5():   # the little imp suggests a race; the devils pack a sack in the waves
    r = R(5); b = shore(r, 440) + sun_face(1400, 140, 66) + cloud(500, 120, .8)
    b += devil(1200, 590, .7, "old", "smile") + sack(1040, 600, .8) + devil(1380, 590, .55, "imp", "smile", arms="wave") + waves_front(960, 1500, 540)
    b += devil(470, 860, 1.25, "imp", "smile", arms="wave") + balda(1040, 880, 1.25, "smile", lh=(-40, -90), rh=(30, -90), flip=-1)
    b += sparkles(r, 6, 200, 800, 160, 380, "#fff6c8")
    return svg(b, "#bfe6ff", "#fff3d6")


def s6():   # the little brother hare; the tired imp arrives and sees Balda stroking the other hare
    r = R(6); b = shore(r, 420) + sun_face(220, 140, 66) + cloud(800, 100, .7)
    b += oak(1440, 640, 380) + fpine(1290, 640, 300) + hare(1370, 690, .45, -1) + flowers(r, 14, 700, 880)
    b += balda(1000, 880, 1.25, "smile", lh=(-30, -50), rh=(-70, -30), flip=-1) + hare(850, 860, .95, -1)
    b += devil(330, 880, 1.2, "imp", "open", arms="down", sweat=True, tongue=True)
    b += f'<path d="M180 840 q10 -20 0 -40 M470 850 q8 -18 0 -36" stroke="#8cc4ee" stroke-width="7" fill="none" stroke-linecap="round"/>' + sparkles(r, 5, 700, 1000, 380, 520, "#ffb0c8")
    return svg(b, "#bfe6ff", "#fff3d6")


def s7():   # the stick and the cloud
    r = R(7); b = shore(r, 480) + cloud(1050, 150, 1.5, "#fff", 1) + cloud(300, 220, .7)
    b += devil(1180, 650, 1.0, "old", "open", sweat=True) + waves_front(920, 1440, 590)
    b += balda(520, 880, 1.35, "smile", lh=(-30, -170), rh=(80, -250), hold=stick(86, -270, .55, 40)) + devil(1010, 860, 1.05, "imp", "open", arms="up", sweat=True)
    b += sparkles(r, 10, 700, 1400, 60, 300, "#fff6c8")
    return svg(b, "#bfe6ff", "#fff3d6")


def s8():   # the imp lifts the grey mare; Balda laughs
    r = R(8); b = SKYBG + sun_face(1380, 140, 66) + cloud(300, 120, .9) + hills("#b8e6a4", "#a2d890") + meadow(660, "#9edb8a", "#7fc774") + flowers(r, 40, 700, 880)
    b += oak(120, 700, 340) + fpine(1520, 700, 320)
    b += horse(780, 600, .78, 1, "#b8bcc8", "#7a7a98", GOLD) + devil(760, 870, 1.0, "imp", "open", arms="up", sweat=True)
    b += balda(1260, 880, 1.25, "smile", lh=(-60, -60), rh=(40, -130), flip=-1) + f'<path d="M640 880 q-20 -14 -40 0 M920 880 q20 -14 40 0" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>'
    b += sparkles(r, 8, 500, 1100, 120, 340, "#fff")
    return svg(b, "#bfe6ff", "#fff3d6")


def s9():   # the devils load the sack of rent on Balda's back
    r = R(9); b = shore(r, 440) + sun_face(1380, 150, 66) + cloud(400, 120, .8)
    b += devil(1180, 840, 1.1, "old", "smile", arms="up") + devil(1380, 860, .7, "imp", "smile", arms="wave", flip=-1) + devil(1480, 800, .5, "imp", "smile", arms="up", flip=-1)
    b += balda(700, 880, 1.3, "smile", lh=(-60, -60), rh=(60, -60)) + sack(930, 740, 1.15, True) + notes(560, 420)
    b += sparkles(r, 14, 760, 1100, 480, 700, "#ffd36b")
    return svg(b, "#bfe6ff", "#fff3d6")


def s10():  # at the priest's house: the priest hides behind his wife
    r = R(10); b = SKYBG + sun_face(180, 130, 60) + cloud(700, 100, .8) + meadow(640, "#9edb8a", "#7fc774") + flowers(r, 30, 700, 880)
    b += terem(900, 700, 520, 420) + fpine(120, 700, 300) + oak(1540, 700, 340)
    b += balda(380, 880, 1.35, "smile", lh=(-30, -40), rh=(70, -100)) + sack(640, 880, 1.0, True)
    b += priest(1260, 880, 1.15, "open", lh=(-70, -100), rh=(-30, -150), sweat=True) + wife(1130, 880, 1.2, "smile", lh=(-70, -60), rh=(70, -60)) + boy(1470, 880, .6, "smile", flip=-1)
    b += sparkles(r, 8, 500, 800, 480, 680, "#ffd36b")
    return svg(b, "#bfe6ff", "#fff3d6")


def s11():  # three little flicks: the priest hops up to the ceiling, dizzy and funny
    r = R(11); b = room("#ffe8c8", "#d9a56a") + window(1160, 110, 340, 300, "#bfe6ff") + tilestove(200, 690, .9, True)
    b += priest(740, 520, 1.15, "open", lh=(-100, -150), rh=(100, -150), sparks=True) + f'<path d="M620 560 q-30 40 0 90 M860 560 q30 40 0 90" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>'
    b += balda(520, 880, 1.3, "smile", lh=(-30, -30), rh=(110, -280)) + f'<circle cx="632" cy="600" r="18" fill="#fff" opacity=".9"/><path d="M632 570 l0 -26 M606 582 l-20 -18 M658 582 l20 -18" stroke="#ffd36b" stroke-width="9" stroke-linecap="round"/>'
    b += wife(1010, 880, 1.15, "open", lh=(-40, -150), rh=(30, -160)) + girl(1230, 880, .9, "open") + boy(1380, 880, .85, "smile", lh=(60, -110), rh=(-60, -110))
    b += sparkles(r, 10, 560, 960, 280, 520, "#ffd36b")
    return svg(b, "#ffe8c8", "#ffe8c8")


def cover(ru=False):
    r = R(99); b = sparkles(r, 70, 0, 3000, 40, 1500, "#fff6c8") + sun_face(2700, 1180, 170) + cloud(500, 760, 1.8) + cloud(1800, 900, 1.2)
    b += f'<path d="M0 1500 Q700 1380 1500 1480 T3000 1420 V3000 H0 Z" fill="#9edb8a"/><path d="M0 2000 Q900 1900 1700 2000 T3000 1940 V3000 H0 Z" fill="#7fc774"/>'
    b += flowers(r, 80, 2100, 2950)
    b += f'<g transform="translate(1250 2800) scale(4.3)">{balda(0, 0, 1.0, "smile", lh=(-60, -150), rh=(70, -60))}</g>'
    b += f'<g transform="translate(2400 2780) scale(3.8)">{devil(0, 0, 1.0, "imp", "smile", arms="wave", flip=-1)}</g>'
    b += f'<g transform="translate(480 2760) scale(3.3)">{priest(0, 0, 1.0, "open", lh=(-70, -110), rh=(70, -60), sweat=True)}</g>'
    b += f'<g transform="translate(1900 2900) scale(2.6)">{sack(0, 0, 1.0, True)}</g>'
    T = ("АЛЕКСАНДР ПУШКИН", ["Сказка о попе", "и о работнике его Балде"]) if ru else ("ALEXANDER PUSHKIN", ["The Priest and", "His Workman Balda"])
    fs = 190 if ru else 220
    b += f'<text x="1500" y="270" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#8a5a1a">{T[0]}</text>'
    b += "".join(f'<text x="1500" y="{600 + i*270}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#4a3a7a" stroke="#fff" stroke-width="10" paint-order="stroke">{t}</text>' for i, t in enumerate(T[1]))
    b += f'<rect x="1200" y="1180" width="600" height="10" rx="5" fill="{GOLD}"/>'
    return svg(b, "#cdeffd", "#fff2cc", 3000, 3000)


FILES = {"1_market": s1, "2_work": s2, "3_plan": s3, "4_rope": s4, "5_imp_race": s5, "6_hares": s6, "7_stick": s7, "8_mare": s8, "9_sack": s9,
         "10_priest_hides": s10, "11_flicks": s11, "cover": cover, "cover_ru": lambda: cover(True)}
REG = FILES
if __name__ == "__main__":
    import sys
    for n, fn in FILES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
