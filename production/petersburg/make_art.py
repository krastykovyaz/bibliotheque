#!/usr/bin/env python3
"""Draws the cover and one picture per part of Petersburg (art/*.svg) and renders art/png/*.png with headless Chrome."""
import os, random, math, subprocess
D = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
random.seed(1905)
INK, RED, GOLD, PALE = "#12131f", "#c32f2a", "#d9a94a", "#eadfae"


def lg(i, *stops, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in [(t + (1,))[:3] for t in stops])
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rg(i, c, a=1):
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{a}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'


def rect(x, y, w, h, f, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {extra}/>'


def circ(x, y, r, f, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {extra}/>'


def path(d, f="none", extra=""):
    return f'<path d="{d}" fill="{f}" {extra}/>'


def line(d, c, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def fog(y, w=1600, c="#cfcf9a", n=14, a=.09, spread=70):
    return "".join(f'<ellipse cx="{random.uniform(0, w):.0f}" cy="{y + random.uniform(-spread, spread):.0f}" rx="{random.uniform(w*.12, w*.3):.0f}" ry="{random.uniform(w*.008, w*.022):.0f}" fill="{c}" opacity="{a}"/>' for _ in range(n))


def city(base, c, x0=0, x1=1600, hmin=60, hmax=170, lit=.18):
    s, x = "", x0
    while x < x1:
        w, h = random.uniform(70, 170), random.uniform(hmin, hmax)
        s += rect(x, base - h, w + 1, h, c) + rect(x - 3, base - h - 6, w + 6, 8, c)
        for i in range(int(w // 24)):
            for j in range(int(h // 34)):
                if random.random() < lit:
                    s += rect(x + 10 + i * 24, base - h + 14 + j * 34, 8, 15, GOLD, 'opacity=".75"')
        x += w
    return s


def spire(x, base, s, c):
    return (rect(x - 40*s, base - 120*s, 80*s, 120*s, c) + rect(x - 26*s, base - 180*s, 52*s, 62*s, c)
            + path(f"M{x-28*s},{base-180*s} Q{x},{base-225*s} {x+28*s},{base-180*s}Z", c)
            + path(f"M{x-7*s},{base-205*s} L{x},{base-420*s} L{x+7*s},{base-205*s}Z", GOLD) + circ(x, base - 424*s, 6*s, GOLD))


def water(y, h, w=1600, c="#e9d98f", n=90):
    return "".join(line(f"M{(x := random.uniform(0, w)):.0f},{(yy := y + random.uniform(8, h)):.0f} h{random.uniform(14, 90):.0f}", c, 2.4, f'opacity="{random.uniform(.08, .4):.2f}"') for _ in range(n))


def man(x, y, s, c=INK, hat="bowler", coat=None):
    """A standing figure, feet at (x, y)."""
    o = path(f"M{x-34*s},{y-20*s} L{x-24*s},{y-150*s} Q{x},{y-172*s} {x+24*s},{y-150*s} L{x+36*s},{y-20*s}Z", coat or c)
    o += rect(x - 18*s, y - 24*s, 12*s, 24*s, c) + rect(x + 6*s, y - 24*s, 12*s, 24*s, c) + circ(x, y - 180*s, 20*s, c)
    if hat == "bowler":
        o += path(f"M{x-22*s},{y-188*s} Q{x},{y-232*s} {x+22*s},{y-188*s}Z", c) + rect(x - 32*s, y - 192*s, 64*s, 7*s, c)
    if hat == "top":
        o += rect(x - 18*s, y - 238*s, 36*s, 46*s, c) + rect(x - 32*s, y - 196*s, 64*s, 8*s, c)
    return o


def domino(x, y, s, c=RED):
    """The red domino: hooded cloak and black lace mask."""
    o = path(f"M{x},{y-250*s} C{x+46*s},{y-240*s} {x+40*s},{y-188*s} {x+34*s},{y-170*s} C{x+70*s},{y-120*s} {x+80*s},{y-50*s} {x+128*s},{y-6*s} Q{x+60*s},{y-30*s} {x+30*s},{y} Q{x},{y-26*s} {x-34*s},{y} Q{x-60*s},{y-24*s} {x-84*s},{y-2*s} C{x-64*s},{y-70*s} {x-62*s},{y-130*s} {x-34*s},{y-170*s} C{x-42*s},{y-196*s} {x-44*s},{y-240*s} {x},{y-250*s}Z", c)
    o += path(f"M{x},{y-232*s} C{x+26*s},{y-226*s} {x+22*s},{y-178*s} {x},{y-168*s} C{x-22*s},{y-178*s} {x-26*s},{y-226*s} {x},{y-232*s}Z", "#e8cdb4")
    o += path(f"M{x-24*s},{y-212*s} Q{x},{y-220*s} {x+24*s},{y-212*s} Q{x+20*s},{y-190*s} {x},{y-198*s} Q{x-20*s},{y-190*s} {x-24*s},{y-212*s}Z", INK)
    o += circ(x - 10*s, y - 206*s, 3.6*s, PALE) + circ(x + 10*s, y - 206*s, 3.6*s, PALE)
    return o + line(f"M{x-8*s},{y-150*s} Q{x-30*s},{y-80*s} {x-40*s},{y-20*s} M{x+12*s},{y-140*s} Q{x+28*s},{y-90*s} {x+62*s},{y-30*s}", "#7d1a1c", 5*s)


def bridge(y, w=1600, c=INK):
    o = path(f"M0,{y+40} Q{w/2},{y-60} {w},{y+40} L{w},{y+90} Q{w/2},{y-4} 0,{y+90}Z", c)
    for i in range(0, w + 1, 46):
        t = i / w
        yy = (1-t)**2*(y+40) + 2*(1-t)*t*(y-60) + t*t*(y+40)
        o += line(f"M{i},{yy} v-58", c, 7)
    return o + line(f"M0,{y-18} Q{w/2},{y-118} {w},{y-18}", c, 11)


def lamp(x, y, s=1, c=INK):
    return (circ(x, y - 250*s, 110*s, "url(#glow)") + rect(x - 5*s, y - 235*s, 10*s, 235*s, c)
            + path(f"M{x-18*s},{y-270*s} h{36*s} l{-8*s},{38*s} h{-20*s}Z", "#ffe9a0") + rect(x - 22*s, y - 280*s, 44*s, 11*s, c))


def cube_fog_sky(top="#1d2231", mid="#545c48", low="#b3aa6c"):
    return lg("sky", (0, top), (.6, mid), (1, low)) + rg("glow", "#ffe39a", .7)


def svg(name, body, defs, w=1600, h=900):
    open(f"{D}/art/{name}.svg", "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>')


BG = rect(0, 0, 1600, 900, "url(#sky)")

# prologue: the point on the map, from which books and circulars stream
b = rect(0, 0, 1600, 900, "#d8c690")
for i in range(0, 1600, 100):
    b += line(f"M{i},0 V900", "#9c8753", 1.2, 'opacity=".5"')
for i in range(0, 900, 100):
    b += line(f"M0,{i} H1600", "#9c8753", 1.2, 'opacity=".5"')
b += path("M-20,640 C300,600 420,700 620,520 C700,450 760,470 800,450 C920,400 1020,300 1180,330 C1330,360 1450,250 1620,250 L1620,340 C1450,340 1360,450 1180,420 C1040,400 960,520 840,540 C720,560 650,660 520,720 C360,790 180,700 -20,730Z", "#7f9a98")
for k in range(9):
    b += line(f"M{800+k*4},{450} L{1500+k*10},{40+k*26}", "#8a3b2c", 2, 'opacity=".35"') + line(f"M800,450 L{60+k*14},{80+k*30}", INK, 2, 'opacity=".25"')
b += circ(800, 450, 190, "none", f'stroke="{INK}" stroke-width="9"') + circ(800, 450, 118, "none", f'stroke="{INK}" stroke-width="6"') + circ(800, 450, 26, INK)
for i in range(46):
    ang = random.uniform(0, 6.283); r = random.uniform(230, 620)
    x, y = 800 + r*math.cos(ang)*1.25, 450 + r*math.sin(ang)*.7
    sc = .5 + r / 700
    b += f'<g transform="translate({x:.0f},{y:.0f}) rotate({random.uniform(-50,50):.0f}) scale({sc:.2f})">' + rect(-30, -21, 60, 42, "#f7efd6", f'stroke="{INK}" stroke-width="2.5"') + "".join(line(f"M-20,{j} h40", "#6b5a4a", 2.2) for j in (-10, 0, 10)) + (circ(14, 10, 8, RED) if i % 4 == 0 else "") + "</g>"
svg("p_point", b, "")

# I: the lacquered carriage on the prospect, the stranger with the little bundle
b = BG + fog(300) + city(640, "#2b3034", hmin=170, hmax=330, lit=.12) + fog(540, a=.14) + rect(0, 640, 1600, 260, "#1b1d22") + water(650, 230, c="#d8c27a", n=60)
b += spire(1310, 560, 1.15, "#3a4040") + fog(470, a=.12, n=8)
b += path("M330,430 Q340,372 420,368 L640,368 Q704,376 712,440 L712,610 Q700,652 640,652 L390,652 Q330,640 330,580Z", "#090a10")
b += rect(430, 410, 170, 122, "#e8c873", 'rx="14"') + path("M486,532 Q490,478 515,470 Q540,478 546,532Z", INK) + circ(515, 458, 27, INK) + path("M490,452 q-24,-22 -8,8 M540,452 q24,-22 8,8", INK)
b += line("M356,600 H690", GOLD, 5) + line("M712,500 L800,480 M712,560 L900,590", "#090a10", 10)
for cx, r in ((400, 74), (640, 92)):
    b += circ(cx, 690, r, "none", 'stroke="#090a10" stroke-width="16"') + "".join(line(f"M{cx},{690} l{r*math.cos(a):.0f},{r*math.sin(a):.0f}", "#090a10", 6) for a in [i*math.pi/6 for i in range(12)]) + circ(cx, 690, 14, GOLD)
b += path("M870,610 Q880,500 960,516 L1000,470 Q1012,430 1058,424 L1046,454 L1090,478 L1070,498 L1030,488 L1022,560 Q1052,590 1044,640 L1028,640 L1022,602 L990,588 L962,620 L984,736 L966,740 L932,636 L906,648 L880,736 L862,732 L880,640Z", "#090a10")
b += man(756, 440, .85, "#090a10", "top") + path("M700,430 L812,430 L800,500 L712,540Z", "#090a10") + lamp(1170, 800, 1.5) + man(1400, 830, 1.55, "#0b0c12")
b += path("M1322,672 q-34,6 -26,44 q30,20 58,0 q8,-34 -14,-44Z", "#6d5a3c") + line("M1322,672 q16,-16 28,0", "#6d5a3c", 7)
svg("1_carriage", b, cube_fog_sky())

# II: the red domino at the little bridge over the Winter Canal
b = BG + circ(1240, 200, 150, "url(#glow)") + circ(1240, 200, 56, "#efe2ad") + fog(230, c="#1d2231", a=.35, n=9) + city(560, "#171a2a", hmin=140, hmax=280) + rect(0, 560, 1600, 340, "url(#water)") + water(570, 320)
b += bridge(620) + domino(690, 566, 1.55) + lamp(250, 590, 1.1) + lamp(1380, 592, 1.1) + fog(520, a=.1, n=7)
b += "".join(path(f"M{690+random.uniform(-70,110):.0f},{720+i*16} h{random.uniform(20,90):.0f}", "none", f'stroke="{RED}" stroke-width="5" opacity="{.6-i*.05:.2f}"') for i in range(10))
svg("2_domino", b, lg("sky", (0, "#0d1026"), (.7, "#2c3150"), (1, "#6b5a62")) + lg("water", (0, "#1c2038"), (1, "#05060d")) + rg("glow", "#ffe39a", .6))

# III: the meeting
b = rect(0, 0, 1600, 900, "url(#sky)")
for x in (130, 450, 1150, 1470):
    b += path(f"M{x-85},600 V250 Q{x},130 {x+85},250 V600Z", "#e0a85a", 'opacity=".8"') + line(f"M{x},170 V600 M{x-85},330 H{x+85} M{x-85},460 H{x+85}", "#3a1f22", 9)
b += circ(800, 300, 420, "url(#glow)") + rect(700, 450, 200, 150, "#1a0f14") + man(800, 452, 1.35, "#10090d", None)
b += line("M838,262 L930,170", "#10090d", 22) + line("M560,500 V80 M1040,500 V110", "#10090d", 10)
b += path("M566,86 C650,60 690,140 790,104 L790,204 C690,240 650,160 566,190Z", RED) + path("M1034,116 C960,92 930,160 850,140 L850,226 C930,250 960,186 1034,210Z", "#a5262a")
for row, (y, s, c, n) in enumerate([(700, .55, "#3b2029", 30), (790, .75, "#25141c", 22), (920, 1.05, "#10090d", 16)]):
    for i in range(n):
        x = (i + .5) * 1600 / n + random.uniform(-18, 18); yy = y + random.uniform(-22, 22)
        b += man(x, yy, s, c, random.choice(["bowler", None, None, "cap"]))
        if random.random() < .18:
            b += line(f"M{x+18*s},{yy-140*s} L{x+52*s},{yy-240*s}", c, 14*s) + circ(x + 54*s, yy - 248*s, 11*s, c)
svg("3_meeting", b, lg("sky", (0, "#2a1620"), (1, "#6a2f2a")) + rg("glow", "#ffc56a", .55))

# IV: the Summer Garden, statues boarded up, rooks; the red domino passing
b = BG + circ(820, 620, 380, "url(#glow)") + fog(520, a=.12)


def tree(x, y, a, l, w, d):
    x2, y2 = x + l*math.cos(a), y + l*math.sin(a)
    o = line(f"M{x:.0f},{y:.0f} L{x2:.0f},{y2:.0f}", INK, w)
    if d:
        for k in (-.55, .1, .6):
            o += tree(x2, y2, a + k + random.uniform(-.2, .2), l*random.uniform(.62, .76), max(1.4, w*.6), d - 1)
    return o


for x, s in ((90, 1.15), (330, .7), (1290, .75), (1520, 1.2)):
    b += tree(x, 780, -math.pi/2, 250*s, 30*s, 4)
b += path("M660,640 L940,640 L1600,900 L0,900Z", "#8d7f55", 'opacity=".55"') + rect(0, 636, 660, 8, INK) + rect(940, 636, 660, 8, INK)
for x, y, s in ((520, 690, .75), (1080, 690, .75), (360, 780, 1.05), (1240, 780, 1.05)):
    w, h = 78*s, 250*s
    b += path(f"M{x-w/2},{y} V{y-h} L{x},{y-h-34*s} L{x+w/2},{y-h} V{y}Z", "#6e675a", f'stroke="{INK}" stroke-width="5"') + "".join(line(f"M{x-w/2+i*w/4},{y} V{y-h}", INK, 2.5) for i in (1, 2, 3))
for i in range(70):
    x, y, s = random.uniform(200, 1400), random.uniform(40, 360), random.uniform(.5, 1.2)
    b += line(f"M{x-18*s:.0f},{y:.0f} q{9*s:.0f},{-12*s:.0f} {18*s:.0f},0 q{9*s:.0f},{-12*s:.0f} {18*s:.0f},0", INK, 4*s)
b += domino(800, 760, .8)
svg("4_garden", b, cube_fog_sky("#343a48", "#7c7a63", "#d1bb78"))

# V: the sardine tin of dreadful contents, and the watch
b = rect(0, 0, 1600, 900, "url(#sky)") + circ(520, 330, 520, "url(#glow)")
for r in range(8):
    b += circ(900, 560, 190 + r*105, "none", f'stroke="{RED}" stroke-width="{6-r*.6:.1f}" opacity="{.55-r*.06:.2f}"')
b += path("M0,620 L1600,620 L1600,900 L0,900Z", "#3a1d16") + line("M0,622 H1600", "#8a5a34", 8)
b += rect(300, 250, 18, 372, "#171016") + path("M210,260 Q310,120 410,260Z", "#2f5a48") + rect(250, 604, 120, 20, "#171016")
b += '<ellipse cx="900" cy="690" rx="340" ry="34" fill="#140a09" opacity=".6"/>'
b += path("M620,520 V640 Q620,690 900,690 Q1180,690 1180,640 V520Z", "url(#tin)") + '<ellipse cx="900" cy="520" rx="280" ry="70" fill="#cfd2c8"/>' + '<ellipse cx="900" cy="520" rx="242" ry="55" fill="none" stroke="#7d8278" stroke-width="6"/>'
b += path("M780,500 q60,-34 130,-6 l52,-26 -12,32 12,30 -52,-24 q-70,30 -130,-6Z", "#7d8278") + circ(802, 498, 5, INK)
b += circ(1100, 470, 24, "none", 'stroke="#9a9d92" stroke-width="11"') + line("M1082,486 L1042,505", "#9a9d92", 12)
b += line("M1300,640 C1250,700 1120,560 1090,640", GOLD, 5) + circ(1370, 610, 104, GOLD) + circ(1370, 610, 86, "#f3e9c8") + rect(1356, 486, 28, 22, GOLD)
b += "".join(line(f"M{1370+68*math.cos(a):.0f},{610+68*math.sin(a):.0f} L{1370+80*math.cos(a):.0f},{610+80*math.sin(a):.0f}", INK, 5) for a in [i*math.pi/6 for i in range(12)])
b += line("M1370,610 L1370,544 M1370,610 L1420,636", INK, 8) + circ(1370, 610, 8, RED)
svg("5_tin", b, lg("sky", (0, "#12131f"), (1, "#3d2a2c")) + rg("glow", "#f4d58a", .5) + lg("tin", (0, "#4c5049"), (.35, "#dfe2d6"), (.6, "#7a7f74"), (1, "#3a3d37"), x2=1, y2=0))

# VI: the Bronze Horseman over the roofs
b = BG + circ(1120, 250, 420, "url(#glow)") + circ(1120, 250, 120, "#cfe0b4") + fog(330, c="#0d1a1c", a=.3, n=10) + city(900, "#0c1416", hmin=110, hmax=290) + spire(240, 660, .9, "#0c1416")
b += path("M590,760 L700,640 L820,610 L900,540 L1060,545 L1010,640 L1110,760Z", "#26302c")
G, E = "#2f5a4c", "#8fc7a4"
b += path("M720,470 C730,400 790,380 860,392 C910,398 930,350 950,296 C960,250 1000,232 1040,250 L1105,300 L1090,330 L1040,310 C1020,350 1030,420 990,462 C970,484 930,490 900,488 L880,560 L905,640 L868,640 L842,560 L820,500 L790,505 L752,560 L772,640 L736,640 L712,556 L736,500Z", G)
b += path("M958,388 L1030,420 L1072,388 L1090,410 L1038,462 L966,440Z", G) + path("M980,292 q-50,10 -62,80 q36,-20 52,-36Z", G)
b += path("M728,450 C660,440 610,480 580,560 C570,600 592,628 612,636 C604,590 630,540 672,520 C696,508 720,500 740,490Z", G)
b += path("M830,400 C820,330 836,280 868,262 C900,270 912,300 900,330 L1070,262 L1088,280 L920,372 C905,388 900,400 898,420Z", G) + circ(872, 232, 30, G)
b += path("M838,292 C780,300 720,350 686,402 C750,388 800,392 836,400Z", G) + path("M845,218 q26,-26 58,-4 l-18,6 -10,-10Z", E)
b += line("M862,262 C846,300 840,350 846,392 M950,300 C962,268 996,250 1036,258 M732,452 C760,400 800,396 850,400 M1070,262 L1110,240", E, 6, 'opacity=".85"')
b += circ(1064, 278, 6, E)
b += man(330, 886, .9, "#04080a", None) + fog(700, c="#9fc0a0", a=.07, n=9)
svg("6_horseman", b, lg("sky", (0, "#07121c"), (.65, "#1f4141"), (1, "#5d7a5c")) + rg("glow", "#d8efb8", .55))

# VII: cranes over the Neva; the city, and a great dial widening into the sky
b = BG
for r in range(1, 9):
    b += circ(800, 300, r*92, "none", f'stroke="{PALE}" stroke-width="2" opacity="{.42-r*.04:.2f}"')
b += "".join(line(f"M{800+232*math.cos(a):.0f},{300+232*math.sin(a):.0f} L{800+276*math.cos(a):.0f},{300+276*math.sin(a):.0f}", PALE, 7, 'opacity=".5"') for a in [i*math.pi/6 for i in range(12)])


def crane(x, y, s):
    return (path(f"M{x-10*s},{y} Q{x-50*s},{y-70*s} {x-120*s},{y-74*s} Q{x-70*s},{y-30*s} {x-36*s},{y+6*s} L{x-90*s},{y+22*s} L{x+10*s},{y+16*s} L{x+66*s},{y} L{x+94*s},{y+4*s} L{x+68*s},{y-8*s} L{x+22*s},{y-2*s} Q{x+40*s},{y-60*s} {x+10*s},{y-106*s} Q{x-6*s},{y-46*s} {x-10*s},{y}Z", INK))


for i in range(9):
    side = -1 if i % 2 else 1; k = (i + 1) // 2
    b += crane(960 - k*96, 250 + side*k*38 - k*4, .9 - k*.06)
b += city(690, "#232038", hmin=60, hmax=150, lit=.1) + spire(1220, 640, .95, "#232038") + rect(0, 688, 1600, 212, "url(#water)") + water(695, 200) + man(300, 880, 1.25, "#090a12", "cap")
b += rect(0, 868, 1600, 32, "#090a12")
svg("7_cranes", b, lg("sky", (0, "#232a4a"), (.55, "#76556a"), (1, "#e0a05e")) + lg("water", (0, "#5d4459"), (1, "#141425")))

# VIII: the lacquered house at night, one window bursting into light
b = BG + "".join(circ(random.uniform(0, 1600), random.uniform(0, 380), random.uniform(1, 2.6), PALE, f'opacity="{random.uniform(.3,.8):.2f}"') for _ in range(90))
b += rect(350, 290, 900, 500, "#1c1b2a") + path("M330,290 L800,150 L1270,290Z", "#11101c") + rect(330, 286, 940, 20, "#33304a") + rect(0, 790, 1600, 110, "#3b3f55") + fog(820, c="#e8e6f0", a=.18, n=12, spread=40)
for i in range(6):
    for j in range(3):
        x, y = 420 + i*140, 340 + j*150
        if not (i == 4 and j == 1):
            b += rect(x, y, 62, 100, "#0b0b14", 'stroke="#4a4666" stroke-width="6"') + line(f"M{x+31},{y} v100 M{x},{y+38} h62", "#4a4666", 4)
b += circ(1011, 540, 420, "url(#glow)") + rect(980, 490, 62, 100, "#ffd47a")
for k in range(26):
    a = random.uniform(-math.pi, math.pi); r0, r1 = random.uniform(60, 90), random.uniform(130, 340)
    b += line(f"M{1011+r0*math.cos(a):.0f},{540+r0*math.sin(a):.0f} L{1011+r1*math.cos(a):.0f},{540+r1*math.sin(a):.0f}", random.choice(["#ffd47a", "#ff9c4a", RED]), random.uniform(3, 9), 'opacity=".85"')
b += rect(730, 640, 140, 150, "#2c1a1c") + line("M800,640 v150", "#0b0b14", 5) + lamp(180, 830, 1.3) + man(1420, 850, 1.1, "#06060c", "top")
svg("8_window", b, lg("sky", (0, "#070a1c"), (1, "#39426a")) + rg("glow", "#ffb45a", .75))

# epilogue: Egypt, the pyramid and the Sphinx, a figure in a cork helmet
b = BG + circ(1220, 330, 330, "url(#glow)") + circ(1220, 330, 96, "#ffd98a")
b += path("M90,640 L470,200 L850,640Z", "#8a4f4a") + path("M470,200 L850,640 L600,640Z", "#6a3a44") + path("M760,640 L990,390 L1220,640Z", "#a06654")
b += path("M0,620 Q400,590 800,650 T1600,610 V900 H0Z", "url(#sand)")
S = "#5f3a34"
b += path("M880,760 Q900,700 980,700 L1020,640 Q1000,600 1010,560 L980,640 Q970,520 1010,470 Q1070,420 1140,470 Q1190,520 1170,640 L1140,560 Q1150,620 1130,650 L1160,700 L1380,712 Q1470,720 1480,760 L1300,768 L1300,790 L880,790Z", S)
b += line("M1000,500 Q1070,462 1150,500 M988,545 l30,6 M1132,551 l30,-6 M1045,545 h22 M1095,545 h22 M1082,556 v30 M1055,610 h52", "#e2a870", 6)
b += path("M330,830 q-40,-4 -40,-40 q10,-30 66,-20 l40,-70 q36,-30 62,8 l18,92 q-20,30 -146,30Z", "#1c1420") + circ(435, 668, 26, "#1c1420") + path("M398,664 q36,-58 76,0 l16,8 h-108Z", "#efe0b6")
b += line("M474,650 q60,10 90,44 q-40,-6 -70,12", "#efe0b6", 7)
svg("9_egypt", b, lg("sky", (0, "#4a3560"), (.55, "#c9665a"), (1, "#f4b866")) + lg("sand", (0, "#d99a5c"), (1, "#8a5338")) + rg("glow", "#ffe0a0", .7))

# covers (square)
for name, lang, author, title, sub in (("cover", "en", "ANDREI BELY", "PETERSBURG", "A NOVEL IN EIGHT CHAPTERS"),
                                       ("cover_ru", "ru", "АНДРЕЙ БЕЛЫЙ", "ПЕТЕРБУРГ", "РОМАН В ВОСЬМИ ГЛАВАХ")):
    random.seed(7)
    b = rect(0, 0, 3000, 3000, "url(#sky)") + circ(1500, 1180, 900, "url(#glow)")
    for r in range(1, 8):
        b += circ(1500, 1180, 150 + r*120, "none", f'stroke="{PALE}" stroke-width="3" opacity="{.3-r*.035:.2f}"')
    b += fog(1150, 3000, n=16, spread=300)
    b += spire(1500, 2000, 2.9, "#23282c") + city(2040, "#171b24", 0, 3000, 140, 330, .14) + fog(1900, 3000, a=.12, n=12, spread=90)
    b += rect(0, 2040, 3000, 960, "url(#water)") + water(2060, 620, 3000, n=170)
    b += f'<g transform="translate(0,1310) scale(1.875)">{bridge(620)}</g>'
    b += domino(980, 2372, 2.4) + lamp(2450, 2440, 2.6)
    f = 'font-family="Lora, Georgia, serif" text-anchor="middle"'
    b += f'<text x="1500" y="270" {f} font-size="118" letter-spacing="34" fill="{PALE}">{author}</text>'
    b += f'<text x="1500" y="560" {f} font-size="{268 if lang=="en" else 260}" font-weight="700" letter-spacing="16" fill="#f7edc4">{title}</text>'
    b += line("M1200,650 H1800", GOLD, 9) + f'<text x="1500" y="2860" {f} font-size="82" letter-spacing="18" fill="{PALE}">{sub}</text>'
    svg(name, b, lg("sky", (0, "#141829"), (.45, "#474f42"), (.68, "#b9ad68"), (1, "#3a3a30")) + lg("water", (0, "#33392f"), (1, "#0a0c12")) + rg("glow", "#f6e59a", .6), 3000, 3000)

os.makedirs(f"{D}/art/png", exist_ok=True)
wrap = f"{D}/art/png/_wrap.html"
for f in sorted(os.listdir(f"{D}/art")):
    if not f.endswith(".svg"):
        continue
    w, h = (3000, 3000) if f.startswith("cover") else (1600, 900)
    open(wrap, "w").write(f'<style>html,body{{margin:0;background:#000}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{D}/art/{f}">')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=5000",
                    f"--screenshot={D}/art/png/{f[:-4]}.png", f"--window-size={w},{h}", f"file://{wrap}"], check=True, capture_output=True, timeout=200)
os.remove(wrap)
