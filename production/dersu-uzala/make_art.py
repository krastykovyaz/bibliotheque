#!/usr/bin/env python3
"""Draws art/*.svg for Dersu Uzala (13 scenes and the two covers). Run, then render with render_art.py."""
import base64, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "art")
FONTS = os.path.join(HERE, "..", "pipeline", "fonts")
os.makedirs(ART, exist_ok=True)
R = random.Random(7)
W, H = 1600, 900


def grad(i, *stops, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rect(x, y, w, h, c, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def circle(x, y, r, c, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=""):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" {extra}/>'


def path(d, c="none", extra=""):
    return f'<path d="{d}" fill="{c}" {extra}/>'


def line(x1, y1, x2, y2, c, w, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def ridge(base, amp, c, step=80, width=W, bottom=H, extra=""):
    pts, y = [(0, bottom)], base
    x = 0
    while x <= width + step:
        pts.append((x, base + R.uniform(-amp, amp)))
        x += step
    pts.append((width + step, bottom))
    return poly(pts, c, extra)


def fir(x, y, h, c, extra=""):
    """A spruce or fir: stacked jagged tiers, foot at (x, y)."""
    w = h * 0.34
    n = 7
    left, right = [], []
    for i in range(n):
        t = i / n
        yy = y - h * 0.1 - (h * 0.9) * t
        ww = w * (1 - t) * R.uniform(0.85, 1.1) + h * 0.02
        right += [(x + ww, yy), (x + ww * 0.35, yy - h * 0.085)]
        left += [(x - ww, yy), (x - ww * 0.35, yy - h * 0.085)]
    return rect(x - h * 0.018, y - h * 0.14, h * 0.036, h * 0.14, c, extra) + poly(right + [(x, y - h)] + left[::-1], c, extra)


def cedar(x, y, h, c="#1c2b22", trunk="#2a1d16"):
    """Korean pine: tall bare trunk, heavy rounded crown of needle pads."""
    s = poly([(x - h * 0.028, y), (x - h * 0.012, y - h * 0.82), (x + h * 0.012, y - h * 0.82), (x + h * 0.03, y)], trunk)
    for i in range(9):
        t = i / 8
        yy = y - h * (0.46 + 0.52 * t)
        span = h * (0.24 - 0.17 * t)
        for side in (-1, 1):
            cx = x + side * span * R.uniform(0.45, 0.75)
            cy = yy + R.uniform(-h * 0.02, h * 0.02)
            s += line(x, cy + h * 0.035, cx, cy, trunk, h * 0.008)
            s += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{span * 0.68:.0f}" ry="{h * 0.038:.0f}" fill="{c}"/>'
    s += f'<ellipse cx="{x:.0f}" cy="{y - h:.0f}" rx="{h * 0.06:.0f}" ry="{h * 0.045:.0f}" fill="{c}"/>'
    return s


def forest(y, n, h0, h1, c, x0=0, x1=W, jitter=20, extra=""):
    s = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(n - 1, 1) + R.uniform(-30, 30)
        s += fir(x, y + R.uniform(-jitter, jitter), R.uniform(h0, h1), c, extra)
    return s


def man(x, y, s, c="#17120f", gun=True, pack=True, hat="cap", flip=False, walk=False):
    """A standing man, feet at (x, y), height about 100*s. hat: cap (the Gold's soft hat) or peak (the officer)."""
    g = ""
    if walk:
        g += line(-4, -40, -17, 0, c, 9) + line(5, -40, 16, -1, c, 9)
    else:
        g += line(-6, -40, -10, 0, c, 9.5) + line(6, -40, 10, 0, c, 9.5)
    g += path("M-15,-38 Q-17,-70 -9,-76 Q2,-81 11,-75 Q18,-65 15,-38 Z", c)
    g += circle(2, -86, 10, c)
    if hat == "cap":
        g += path("M-10,-89 Q2,-103 14,-89 Q2,-93 -10,-89 Z", c)
    else:
        g += path("M-9,-91 Q1,-102 12,-92 L20,-89 L-10,-89 Z", c)
    if pack:
        g += path("M-12,-74 Q-32,-72 -30,-52 Q-28,-40 -13,-44 Z", c)
    g += line(8, -68, 22, -52, c, 7)
    if gun:
        g += line(-8, -36, 36, -96, c, 3.6)
    f = f"scale({-s},{s})" if flip else f"scale({s})"
    return f'<g transform="translate({x},{y}) {f}">{g}</g>'


def fire(x, y, s):
    g = circle(0, -10, 130, "url(#glow)")
    g += line(-30, 4, 28, -8, "#3a2316", 9) + line(-28, -8, 30, 4, "#2c1a10", 9)
    g += path("M-22,-2 Q-30,-30 -8,-42 Q-12,-24 0,-30 Q-4,-56 12,-70 Q8,-44 22,-34 Q32,-16 20,-2 Z", "#e8742c")
    g += path("M-10,-2 Q-14,-20 0,-28 Q0,-18 8,-22 Q4,-32 10,-38 Q20,-16 10,-2 Z", "#ffd46a")
    for _ in range(14):
        g += circle(R.uniform(-30, 34), R.uniform(-130, -55), R.uniform(1, 2.6), "#ffb35a")
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


GLOW = ('<radialGradient id="glow"><stop offset="0" stop-color="#ffb04a" stop-opacity=".75"/>'
        '<stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>')


def stars(n, ymax, c="#f4ead0"):
    return "".join(circle(R.uniform(0, W), R.uniform(0, ymax), R.uniform(0.7, 2.2), c, f'opacity="{R.uniform(.35, .95):.2f}"') for _ in range(n))


def snow(n, c="#ffffff", r=(1.2, 4.2), h=H):
    return "".join(circle(R.uniform(0, W), R.uniform(0, h), R.uniform(*r), c, f'opacity="{R.uniform(.35, .9):.2f}"') for _ in range(n))


def save(name, defs, body, w=W, h=H):
    open(os.path.join(ART, name + ".svg"), "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{GLOW}{defs}</defs>{body}</svg>')


def cedars_dawn():
    b = rect(0, 0, W, H, "url(#sky)") + circle(1130, 330, 95, "#ffe7b0")
    b += ridge(430, 60, "#9aa6a0", 130) + ridge(520, 55, "#6f8478", 100) + rect(0, 500, W, 90, "#f1e3c4", 'opacity=".35"')
    b += ridge(620, 30, "#47604f", 90) + forest(650, 34, 90, 190, "#33493b")
    b += ridge(760, 20, "#26382c", 120) + forest(790, 14, 150, 280, "#223328", 420, 1100)
    b += cedar(210, 880, 800) + cedar(1420, 900, 700) + cedar(1280, 870, 520, "#223329")
    b += path("M560,900 Q760,800 830,760 Q880,730 860,700 Q900,735 880,765 Q820,830 840,900 Z", "#8a7453")
    b += man(800, 812, 1.15, walk=True) + man(720, 850, 1.35, hat="peak", gun=False, walk=True)
    save("00_cedars", grad("sky", (0, "#c9a67e"), (.45, "#ecd3a4"), (1, "#c7ccb8")), b)


def boat(x, y, s):
    c = "#0d1220"
    g = poly([(-150, -18), (165, -26), (125, 14), (-135, 14)], c) + rect(-60, -46, 90, 28, c)
    g += rect(-20, -92, 22, 48, c) + rect(30, -78, 18, 40, c) + line(-90, -20, -90, -135, c, 5) + line(95, -22, 95, -110, c, 4)
    for lx in (-45, -22, 1):
        g += circle(lx, -32, 4.5, "#ffd98a")
    g += circle(-90, -138, 6, "#ffd98a")
    g += line(-130, 28, 120, 28, "#8b96b4", 3, 'opacity=".45"') + line(-90, 46, 60, 46, "#8b96b4", 2.5, 'opacity=".3"')
    for k in range(6):
        g += circle(-5 - k * 15, -105 - k * 13, 12 + k * 4, "#2a3350", f'opacity="{.7 - k * .1:.2f}"')
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def bay_night():
    b = rect(0, 0, W, H, "url(#sky)") + stars(230, 500) + circle(1260, 190, 62, "#f3ebd2") + circle(1288, 175, 56, "#182246")
    b += ridge(520, 45, "#131b31", 110, bottom=600) + rect(0, 560, W, 340, "url(#sea)")
    for _ in range(170):
        x, y = R.uniform(0, W), R.uniform(580, 890)
        b += line(x, y, x + R.uniform(14, 70), y, "#8d9cc4", 2, f'opacity="{R.uniform(.1, .4):.2f}"')
    b += boat(1120, 620, 0.62) + boat(560, 725, 1.35)
    b += path("M0,900 L0,690 Q120,700 190,790 Q260,850 420,900 Z", "#090d17") + forest(770, 5, 90, 170, "#090d17", 0, 170)
    save("01_bay", grad("sky", (0, "#0e1634"), (.6, "#2b3a66"), (1, "#57618a")) + grad("sea", (0, "#28345a"), (1, "#0c1224")), b)


def deer(x, y, s, c="#6b4a33", flip=False):
    g = f'<ellipse cx="0" cy="-70" rx="52" ry="26" fill="{c}"/>'
    for a, bx in ((-36, -42), (-22, -18), (24, 26), (38, 44)):
        g += line(a, -60, bx, 0, c, 7)
    g += path("M30,-84 Q48,-110 56,-132 L72,-128 Q66,-100 52,-66 Z", c)
    g += f'<ellipse cx="72" cy="-135" rx="20" ry="11" fill="{c}" transform="rotate(14 72 -135)"/>'
    g += path("M60,-142 L48,-166 L68,-146 Z", c) + path("M68,-144 L72,-170 L77,-142 Z", c)
    g += f'<ellipse cx="-49" cy="-76" rx="11" ry="14" fill="#efe3cc"/>' + circle(76, -138, 2.4, "#1a120c")
    f = f"scale({-s},{s})" if flip else f"scale({s})"
    return f'<g transform="translate({x},{y}) {f}">{g}</g>'


def fog_deer():
    b = rect(0, 0, W, H, "url(#sky)") + circle(420, 240, 80, "#f6f0df", 'opacity=".8"')
    b += ridge(430, 50, "#a9b5b2", 120) + forest(560, 30, 100, 220, "#93a29e") + rect(0, 430, W, 200, "url(#fog)")
    b += forest(660, 20, 160, 300, "#697b76") + rect(0, 540, W, 190, "url(#fog)")
    b += ridge(730, 22, "#77805f", 110) + deer(900, 750, 1.35) + deer(1130, 712, 0.95, "#75533b", True)
    b += forest(880, 4, 340, 520, "#2f403a", 0, 280) + forest(890, 3, 300, 480, "#2f403a", 1380, 1600)
    b += ridge(850, 18, "#4b5540", 90)
    for _ in range(260):
        x = R.uniform(0, W)
        y = R.uniform(820, 900)
        b += line(x, y, x + R.uniform(-9, 9), y - R.uniform(14, 40), "#5d6848", 2.4)
    b += man(330, 850, 1.55, c="#1b201c", gun=True) + rect(0, 620, W, 120, "url(#fog)", 'opacity=".5"')
    save("02_fog", grad("sky", (0, "#c4cecb"), (1, "#e3e5da")) + grad("fog", (0, "#e8ebe4"), (1, "#e8ebe4"))
         .replace('offset="0" stop-color="#e8ebe4"', 'offset="0" stop-color="#e8ebe4" stop-opacity="0"')
         .replace('offset="1" stop-color="#e8ebe4"', 'offset="1" stop-color="#e8ebe4" stop-opacity=".75"'), b)


def flood():
    b = rect(0, 0, W, H, "url(#sky)") + ridge(350, 90, "#45545a", 140) + forest(520, 36, 110, 230, "#2e4042")
    b += rect(0, 500, W, 400, "url(#water)")
    for x, y, h in ((140, 640, 420), (330, 570, 260), (1270, 600, 340), (1470, 700, 500), (1110, 545, 190)):
        b += fir(x, y, h, "#1c2c2b")
    for _ in range(190):
        x, y = R.uniform(-60, W), R.uniform(515, 895)
        b += path(f"M{x:.0f},{y:.0f} q 30,-{R.uniform(4, 12):.0f} 64,0", "none",
                  f'stroke="#c9d2c4" stroke-width="{R.uniform(1.5, 4):.1f}" opacity="{R.uniform(.2, .6):.2f}"')
    b += line(520, 720, 930, 680, "#3b2b20", 34) + line(600, 712, 560, 650, "#3b2b20", 13) + line(830, 690, 885, 610, "#3b2b20", 11)
    b += path("M560,840 Q760,800 1050,815 L1090,900 L520,900 Z", "#35322a")
    b += man(760, 822, 1.25) + man(860, 832, 1.3, hat="peak", gun=False, flip=True)
    for _ in range(520):
        x, y = R.uniform(-100, W), R.uniform(-40, H)
        b += line(x, y, x + 18, y + 54, "#dbe4e6", 1.5, f'opacity="{R.uniform(.15, .45):.2f}"')
    save("03_flood", grad("sky", (0, "#39454f"), (1, "#8b9799")) + grad("water", (0, "#788274"), (1, "#424a3f")), b)


def comet():
    b = rect(0, 0, W, H, "url(#sky)") + stars(380, 560)
    b += path("M1180,170 Q820,200 500,400 Q850,270 1185,195 Z", "url(#tail)") + circle(1184, 182, 13, "#fff6dc") + circle(1184, 182, 30, "#fff6dc", 'opacity=".25"')
    b += rect(0, 560, W, 340, "url(#sea)")
    for _ in range(100):
        x, y = R.uniform(0, W), R.uniform(575, 700)
        b += line(x, y, x + R.uniform(20, 80), y, "#93a3c8", 2, f'opacity="{R.uniform(.1, .35):.2f}"')
    b += path("M0,900 L0,660 Q300,690 620,730 Q1000,700 1600,745 L1600,900 Z", "#1a1612")
    b += path("M1330,760 Q1380,560 1480,520 Q1530,470 1600,480 L1600,780 Z", "#11131c") + forest(540, 4, 90, 160, "#11131c", 1470, 1590, 10)
    b += fire(760, 800, 1.35)
    b += man(620, 830, 1.5, c="#0c0907", gun=False) + man(920, 828, 1.35, c="#0c0907", hat="peak", gun=False, pack=False, flip=True)
    save("04_comet", grad("sky", (0, "#080d24"), (1, "#2d3b64")) + grad("sea", (0, "#24325a"), (1, "#0b1020"))
         + '<linearGradient id="tail" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2cc" stop-opacity=".85"/><stop offset="1" stop-color="#fff2cc" stop-opacity="0"/></linearGradient>', b)


def fanza():
    b = rect(0, 0, W, H, "url(#sky)") + circle(330, 400, 70, "#ffd79a")
    b += ridge(420, 90, "#8c6f76", 160) + ridge(520, 60, "#5f5662", 120) + forest(640, 36, 100, 220, "#38414a")
    b += path("M0,900 L0,640 Q500,610 900,660 Q1300,640 1600,650 L1600,900 Z", "#5c4d37")
    b += cedar(1420, 740, 560, "#233028")
    # the house
    b += rect(720, 520, 440, 210, "#8a6a48") + rect(720, 520, 440, 20, "#6a4f36")
    b += path("M660,535 Q700,520 770,420 L1110,420 Q1180,520 1225,535 Z", "#3d3326")
    for k in range(26):
        x = 700 + k * 19
        b += line(x, 532, 790 + k * 12, 424, "#6b5b3d", 3)
    b += rect(900, 600, 80, 130, "#2a1c12") + rect(760, 590, 96, 72, "#f7b45a") + rect(1026, 590, 96, 72, "#f7b45a")
    for x0 in (760, 1026):
        for k in range(1, 4):
            b += line(x0 + k * 24, 590, x0 + k * 24, 662, "#5a3b22", 3)
        b += line(x0, 626, x0 + 96, 626, "#5a3b22", 3)
    b += line(1180, 730, 1180, 470, "#4a3726", 22) + line(1160, 730, 1180, 730, "#4a3726", 20)
    for k in range(7):
        b += circle(1182 - k * 16, 440 - k * 36, 16 + k * 7, "#c9bdbb", f'opacity="{.55 - k * .06:.2f}"')
    for r in range(4):
        for k in range(16):
            x, y = 130 + k * 34 + r * 14, 760 + r * 32
            b += line(x, y, x, y - 34, "#6f7a3a", 4) + line(x, y - 20, x + 13, y - 32, "#8b9447", 4) + line(x, y - 15, x - 13, y - 27, "#8b9447", 4)
    # the old man on a log by the door
    b += line(1000, 772, 1100, 772, "#33251a", 22)
    b += path("M1040,762 Q1030,715 1052,702 Q1076,704 1078,762 Z", "#1c1512") + circle(1052, 688, 15, "#1c1512")
    b += path("M1033,682 Q1052,664 1072,682 Z", "#1c1512") + line(1046, 752, 1022, 764, "#1c1512", 13) + line(1022, 764, 1020, 796, "#1c1512", 11)
    b += line(1050, 725, 1024, 736, "#1c1512", 9) + line(1024, 736, 996, 720, "#1c1512", 3)
    save("05_fanza", grad("sky", (0, "#544a6b"), (.5, "#c17a68"), (1, "#f2c586")), b)


def raft():
    b = rect(0, 0, W, H, "url(#sky)") + ridge(300, 90, "#7f968c", 150) + ridge(400, 60, "#54705f", 100) + forest(500, 40, 90, 200, "#2f4838")
    b += path("M0,900 L0,500 Q800,450 1600,510 L1600,900 Z", "url(#water)")
    for _ in range(230):
        x, y = R.uniform(-80, W), R.uniform(500, 895)
        L = R.uniform(30, 130)
        b += path(f"M{x:.0f},{y:.0f} q {L / 2:.0f},{R.uniform(-9, 14):.0f} {L:.0f},8", "none",
                  f'stroke="#eef5ef" stroke-width="{R.uniform(1.5, 5):.1f}" opacity="{R.uniform(.2, .7):.2f}"')
    # the leaning tree from the bank, and the man on it
    b += path("M1600,330 Q1330,470 960,610 L975,640 Q1340,520 1600,420 Z", "#3c2c1f")
    for x, y in ((1010, 605), (1060, 575), (1130, 560), (1180, 525)):
        b += line(x, y + 22, x - 40, y - 20, "#3c2c1f", 9)
    b += man(1150, 556, 1.2, gun=False, flip=True)
    b += f'<g transform="rotate(-7 620 720)">' + "".join(
        rect(390, 690 + k * 26, 470, 24, ["#7a5a3a", "#6a4c30"][k % 2], 'rx="12"') + circle(398, 702 + k * 26, 11, "#b08a5e") for k in range(4))
    b += rect(450, 682, 20, 116, "#4d3622") + rect(780, 682, 20, 116, "#4d3622") + "</g>"
    b += man(560, 700, 1.25, hat="peak", gun=False, pack=False) + man(730, 684, 1.2, gun=False, pack=False, flip=True)
    b += line(590, 635, 480, 790, "#3a2a1c", 8) + line(704, 620, 900, 735, "#3a2a1c", 8)
    for _ in range(110):
        x = R.uniform(360, 920)
        b += circle(x, R.uniform(770, 830), R.uniform(3, 13), "#f2f7f2", f'opacity="{R.uniform(.3, .85):.2f}"')
    save("06_raft", grad("sky", (0, "#aebfc4"), (1, "#dfe3d4")) + grad("water", (0, "#5f8a82"), (1, "#22474a")), b)


def waterfall():
    b = rect(0, 0, W, H, "url(#sky)") + ridge(240, 70, "#8ba19a", 130)
    b += path("M0,900 L0,150 L260,120 L420,210 L590,190 L700,260 L720,700 L560,900 Z", "#3f4a45")
    b += path("M1600,900 L1600,110 L1330,170 L1160,130 L990,240 L880,255 L860,700 L1040,900 Z", "#48544e")
    for _ in range(90):
        x = R.choice([R.uniform(10, 660), R.uniform(920, 1590)])
        y = R.uniform(260, 760)
        b += line(x, y, x + R.uniform(-20, 20), y + R.uniform(30, 90), "#252e2b", R.uniform(3, 9), 'opacity=".65"')
    b += forest(215, 8, 90, 180, "#22362b", 0, 420, 25) + forest(215, 8, 90, 200, "#22362b", 1150, 1600, 30)
    b += path("M706,262 Q790,240 876,256 L925,760 L668,760 Z", "url(#fall)")
    for _ in range(70):
        x = R.uniform(712, 870)
        y = R.uniform(260, 600)
        b += line(x, y, x + (x - 790) * .2, y + R.uniform(60, 160), "#ffffff", R.uniform(2, 6), f'opacity="{R.uniform(.35, .9):.2f}"')
    b += path("M0,900 L0,760 Q400,720 640,760 Q800,735 980,760 Q1300,730 1600,770 L1600,900 Z", "#2b4a4a")
    for _ in range(190):
        x = R.gauss(795, 110)
        b += circle(x, R.gauss(752, 36), R.uniform(5, 30), "#f4f9f8", f'opacity="{R.uniform(.15, .55):.2f}"')
    b += path("M180,900 Q260,780 420,790 Q520,800 560,900 Z", "#1b2420") + man(360, 798, 1.45, c="#0f1512") + man(455, 812, 1.3, c="#0f1512", hat="peak", gun=False)
    save("07_waterfall", grad("sky", (0, "#b9cdd2"), (1, "#e8e6d2")) + grad("fall", (0, "#d8ebea"), (1, "#a9cdd0")), b)


def squirrel():
    b = rect(0, 0, W, H, "url(#sky)") + forest(720, 26, 180, 420, "#8fa08c") + forest(820, 16, 260, 520, "#5f7563")
    b += ridge(830, 20, "#3d4a34", 100)
    b += poly([(1010, 0), (1190, 0), (1230, 900), (960, 900)], "#4a3324")
    for _ in range(90):
        x, y = R.uniform(1005, 1185), R.uniform(0, 860)
        b += line(x, y, x + R.uniform(-8, 8), y + R.uniform(30, 80), "#2e1f16", R.uniform(3, 8))
    b += path("M1030,520 Q780,500 500,560 Q330,590 180,560 L185,585 Q340,625 505,595 Q780,560 1035,590 Z", "#4a3324")
    for x, y in ((250, 560), (330, 588), (430, 575), (210, 572)):
        for a in range(-70, 71, 14):
            b += line(x, y, x + 80 * math.sin(math.radians(a)), y + 80 * math.cos(math.radians(a)) * .8, "#2f4a32", 3)
    # the squirrel, scolding
    g = path("M-10,0 Q-130,10 -120,-90 Q-110,-190 -20,-175 Q-80,-140 -70,-90 Q-60,-40 0,-30 Z", "#5a3b29")
    g += f'<ellipse cx="15" cy="-42" rx="46" ry="38" fill="#7a4b2e" transform="rotate(-25 15 -42)"/>'
    g += f'<ellipse cx="30" cy="-32" rx="21" ry="27" fill="#e8d5b4" transform="rotate(-25 30 -32)"/>'
    g += circle(52, -90, 27, "#7a4b2e") + path("M36,-112 L30,-148 L52,-116 Z", "#7a4b2e") + path("M58,-117 L70,-148 L72,-108 Z", "#7a4b2e")
    g += circle(62, -95, 5, "#120b07") + circle(64, -97, 1.6, "#fff") + circle(78, -86, 4, "#2a1a10")
    g += line(35, -50, 70, -46, "#6a4028", 10) + line(5, -12, 28, 2, "#6a4028", 13) + path("M70,-46 q 14,-10 22,4 q -10,12 -22,4 Z", "#8c5a2c")
    b += f'<g transform="translate(640,556) scale(1.45)">{g}</g>'
    b += man(1430, 862, 2.3, c="#1b211a", flip=True)
    save("08_squirrel", grad("sky", (0, "#d9e0cc"), (1, "#f0e9cf")), b)


def coast():
    b = rect(0, 0, W, H, "url(#sky)") + circle(1150, 420, 60, "#ffeccb") + rect(0, 470, W, 430, "url(#sea)")
    for _ in range(220):
        x, y = R.uniform(0, W), R.uniform(485, 890)
        b += line(x, y, x + R.uniform(18, 90), y, "#e9eee8", R.uniform(1.5, 3.5), f'opacity="{R.uniform(.12, .5):.2f}"')
    b += poly([(0, 900), (0, 150), (130, 140), (230, 250), (330, 270), (420, 420), (520, 450), (640, 640), (720, 660), (860, 900)], "#4c4641")
    b += poly([(0, 260), (160, 320), (200, 520), (360, 620), (380, 900), (0, 900)], "#37322e")
    b += forest(170, 5, 70, 150, "#28332c", 10, 180, 12) + forest(285, 3, 60, 100, "#28332c", 250, 340, 8)
    b += poly([(1350, 470), (1420, 350), (1470, 370), (1500, 300), (1560, 330), (1600, 310), (1600, 480)], "#5a5a62")
    b += path("M760,900 Q900,800 1150,815 Q1400,800 1600,760 L1600,900 Z", "#8d8170")
    for _ in range(130):
        x, y = R.uniform(800, 1600), R.uniform(815, 898)
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(6, 22):.0f}" ry="{R.uniform(4, 11):.0f}" fill="{R.choice(["#6f665a", "#a59a87", "#59534a"])}"/>'
    b += man(1180, 838, 1.8) + line(890, 690, 930, 700, "#222", 1)
    for x, y in ((720, 250), (800, 215), (610, 310), (905, 300)):
        b += path(f"M{x - 24},{y} q 12,-13 24,0 q 12,-13 24,0", "none", 'stroke="#3b3f47" stroke-width="4" stroke-linecap="round"')
    save("09_coast", grad("sky", (0, "#7f8fa6"), (1, "#f0cfa8")) + grad("sea", (0, "#7990a0"), (1, "#2b4252")), b)


def sled(x, y, s):
    c = "#2a1b12"
    g = path("M-70,0 L60,0 Q85,0 90,-22", "none", f'stroke="{c}" stroke-width="7" stroke-linecap="round"')
    for k in (-55, -15, 30):
        g += line(k, 0, k, -24, c, 5)
    g += line(-65, -24, 70, -24, c, 7) + path("M-55,-27 Q-45,-62 -5,-55 Q40,-70 55,-27 Z", "#6d5138")
    g += line(-25, -55, -20, -27, c, 3) + line(22, -58, 25, -27, c, 3)
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def sledges():
    b = rect(0, 0, W, H, "url(#sky)") + circle(1280, 260, 55, "#fff3d6")
    b += ridge(360, 100, "#b4c3d6", 150) + ridge(450, 70, "#8fa2bb", 110) + forest(560, 40, 80, 190, "#4c6070")
    b += path("M0,900 L0,540 Q400,590 900,560 Q1300,540 1600,590 L1600,900 Z", "#eef2f6")
    b += path("M0,800 Q350,700 700,720 Q1050,720 1600,610 L1600,680 Q1100,800 700,800 Q350,800 0,900 Z", "#c5d3e3")
    for x, y, s in ((420, 752, 1.45), (800, 744, 1.2), (1130, 706, .98), (1390, 655, .78)):
        b += sled(x - 115 * s, y + 4, s) + man(x + 40 * s, y, 1.25 * s, walk=True, gun=False, pack=False) + line(x - 34 * s, y - 24 * s, x + 36 * s, y - 62 * s, "#3b2a1d", 2.5)
    b += man(1530, 632, .8, walk=True)
    b += forest(900, 3, 320, 470, "#22352f", 0, 190) + forest(560, 3, 100, 170, "#22352f", 30, 250)
    b += snow(150)
    save("10_sledges", grad("sky", (0, "#8fa9cc"), (1, "#f3ddc6")), b)


def tiger_g(x, y, s):
    o, k, cream = "#c96f27", "#1d130c", "#f1e2c4"
    g = path("M-190,-105 Q-290,-110 -300,-40 Q-302,-5 -265,-8", "none", f'stroke="{o}" stroke-width="30" stroke-linecap="round"')
    for px, py in ((-245, -96), (-288, -66), (-298, -30)):
        g += line(px - 10, py - 12, px + 12, py + 10, k, 9)
    for hx, fx, w in ((-150, -175, 34), (-100, -88, 30), (80, 105, 30), (130, 185, 32)):
        g += line(hx, -90, fx, -8, o, w) + f'<ellipse cx="{fx + 8}" cy="-6" rx="25" ry="12" fill="{o}"/>'
    g += path("M-200,-100 Q-200,-160 -120,-158 Q-30,-130 60,-160 Q140,-185 185,-130 Q190,-75 120,-68 Q20,-55 -100,-66 Q-195,-55 -200,-100 Z", o)
    g += path("M-130,-72 Q0,-48 120,-74 Q40,-86 -130,-72 Z", cream)
    for px, l in ((-165, 55), (-125, 75), (-85, 50), (-45, 72), (-5, 55), (35, 80), (75, 60), (115, 82), (150, 50)):
        top = -150 if -60 < px < 20 else -160
        g += path(f"M{px},{top} q 20,{l * .5} 2,{l} q -4,-{l * .5} -18,-{l}", k)
    hx, hy = 215, -140
    g += circle(hx - 40, hy - 48, 19, o) + circle(hx + 28, hy - 52, 19, o) + circle(hx - 40, hy - 46, 8, k) + circle(hx + 28, hy - 50, 8, k)
    g += circle(hx, hy, 58, o) + f'<ellipse cx="{hx + 8}" cy="{hy + 24}" rx="38" ry="26" fill="{cream}"/>'
    g += circle(hx - 17, hy - 9, 8, "#f4d25a") + circle(hx + 25, hy - 9, 8, "#f4d25a") + circle(hx - 16, hy - 9, 3.6, k) + circle(hx + 26, hy - 9, 3.6, k)
    g += path(f"M{hx - 4},{hy + 10} h24 l-12,12 Z", k) + line(hx + 8, hy + 22, hx + 8, hy + 34, k, 3) + line(hx - 8, hy + 38, hx + 24, hy + 38, k, 3)
    for dx in (-12, 0, 12):
        g += line(hx + dx * 1.4, hy - 52, hx + dx, hy - 30, k, 6)
    for side in (-1, 1):
        for dy in (-4, 10):
            g += line(hx + side * 30, hy + dy, hx + side * 54, hy + dy - 5, k, 5)
            g += line(hx + 8 + side * 22, hy + 26 + dy / 3, hx + 8 + side * 76, hy + 20 + dy, "#fff", 1.6)
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def tiger():
    b = rect(0, 0, W, H, "url(#sky)") + forest(620, 34, 150, 330, "#56687a") + forest(700, 18, 220, 440, "#34465a")
    b += path("M0,900 L0,640 Q400,600 800,680 Q1200,640 1600,660 L1600,900 Z", "#dfe7ef")
    b += path("M0,900 L0,770 Q500,720 900,800 Q1300,760 1600,790 L1600,900 Z", "#c3d0df")
    b += cedar(1500, 800, 700, "#1d2c2c") + tiger_g(1000, 765, 1.25)
    for k in range(7):
        b += f'<ellipse cx="{760 - k * 70}" cy="{792 + (k % 2) * 22 + k * 4}" rx="20" ry="10" fill="#93a4b9"/>'
    b += man(230, 845, 2.0, c="#161b22") + snow(360)
    save("11_tiger", grad("sky", (0, "#5b6c86"), (1, "#c4ced9")), b)


def grave():
    b = rect(0, 0, W, H, "url(#sky)") + circle(800, 270, 90, "#fff0c4") + circle(800, 270, 190, "url(#glow)")
    b += ridge(500, 60, "#a2b3b3", 140) + forest(650, 34, 90, 200, "#6e857c")
    b += path("M0,900 L0,640 Q400,610 800,660 Q1200,620 1600,650 L1600,900 Z", "#7f7c58")
    for _ in range(24):
        x, y = R.uniform(0, W), R.uniform(670, 880)
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(40, 130):.0f}" ry="{R.uniform(8, 22):.0f}" fill="#eef1f0" opacity=".85"/>'
    b += path("M430,900 Q560,800 720,790 Q860,785 990,900", "none", 'stroke="#a9c5cf" stroke-width="20" stroke-linecap="round" opacity=".8"')
    b += cedar(520, 735, 690) + cedar(1085, 740, 720, "#1b2a21")
    b += path("M680,735 Q730,650 810,652 Q890,655 940,735 Z", "#4b3726")
    for _ in range(60):
        x = R.uniform(700, 920)
        b += circle(x, R.uniform(690, 730), R.uniform(3, 8), R.choice(["#5d452f", "#3b2a1c", "#6c5238"]))
    b += line(980, 778, 1014, 720, "#4a3526", 7)
    # nuthatch on a bush
    for dx, dy in ((-60, -80), (-10, -110), (50, -90), (20, -60)):
        b += line(1290, 800, 1290 + dx, 800 + dy, "#4a3526", 5)
    b += f'<g transform="translate(1278,676) scale(1.5)"><ellipse cx="0" cy="0" rx="26" ry="17" fill="#6f8aa3"/><ellipse cx="6" cy="6" rx="18" ry="10" fill="#e3b98a"/>' \
         + circle(22, -10, 12, "#6f8aa3") + path("M31,-13 L50,-10 L31,-6 Z", "#2b2b2b") + line(12, -12, 34, -10, "#1d1d1d", 4) + circle(24, -12, 2, "#000") + path("M-24,-2 L-46,6 L-22,8 Z", "#55708a") + "</g>"
    b += '<g transform="translate(690,520) rotate(-14) scale(1.5)">' + path("M0,0 Q-34,-36 -40,-8 Q-36,8 0,2 Q-26,8 -22,24 Q-8,30 0,6 Z", "#e7a62f") + path("M0,0 Q34,-36 40,-8 Q36,8 0,2 Q26,8 22,24 Q8,30 0,6 Z", "#e7a62f") + line(0, -10, 0, 16, "#3a2410", 4) + "</g>"
    b += man(290, 838, 1.9, hat="peak", gun=False, pack=False, c="#1a1d1a")
    save("12_grave", grad("sky", (0, "#86b0cf"), (1, "#f3e4bd")), b)


def fonts():
    css = ""
    for f, rng in (("lora-latin-700-normal", "U+0000-00FF,U+2000-206F"), ("lora-cyrillic-wght-normal", "U+0400-04FF")):
        data = base64.b64encode(open(os.path.join(FONTS, f + ".woff2"), "rb").read()).decode()
        css += f"@font-face{{font-family:L;src:url(data:font/woff2;base64,{data}) format('woff2');font-weight:400 700;unicode-range:{rng}}}"
    return f"<style>{css} text{{font-family:L,Georgia,serif;font-weight:700}}</style>"


def cover(name, title, author, sub):
    R.seed(11)
    w = 1600
    b = rect(0, 0, w, w, "url(#sky)") + stars(130, 420) + circle(800, 800, 190, "#f8dca0") + circle(800, 800, 420, "url(#glow)", 'opacity=".6"')
    b += ridge(860, 80, "#7d6a72", 130, w, w) + ridge(960, 60, "#545463", 110, w, w) + forest(1100, 36, 110, 240, "#33414a", 0, w)
    b += ridge(1150, 30, "#24332f", 100, w, w) + forest(1240, 22, 120, 260, "#1d2b27", 0, w)
    b += path("M0,1600 L0,1250 Q400,1200 800,1255 Q1200,1200 1600,1240 L1600,1600 Z", "#131a17")
    b += cedar(170, 1400, 920, "#16211b", "#1c130f") + cedar(1440, 1420, 860, "#16211b", "#1c130f")
    b += fire(960, 1330, 1.25) + man(760, 1350, 2.5, c="#080706") + rect(0, 1420, w, 180, "#101512")
    b += f'<text x="800" y="150" text-anchor="middle" font-size="50" letter-spacing="10" fill="#d9b56a">{author}</text>'
    for i, t in enumerate(title):
        b += f'<text x="800" y="{330 + i * 165}" text-anchor="middle" font-size="160" fill="#f7ecd2">{t}</text>'
    b += f'<text x="800" y="1522" text-anchor="middle" font-size="40" letter-spacing="8" fill="#cdb98e">{sub}</text>'
    save(name, fonts() + grad("sky", (0, "#141b33"), (.3, "#2c3354"), (.55, "#c9805a"), (1, "#c9805a")), b, w, w)


for f in (cedars_dawn, bay_night, fog_deer, flood, comet, fanza, raft, waterfall, squirrel, coast, sledges, tiger, grave):
    R.seed(sum(map(ord, f.__name__)))
    f()
cover("cover", ["DERSU", "UZALA"], "VLADIMIR ARSENYEV", "IN THE TAIGA OF THE USSURI")
cover("cover_ru", ["ДЕРСУ", "УЗАЛА"], "ВЛАДИМИР АРСЕНЬЕВ", "ПО УССУРИЙСКОЙ ТАЙГЕ")
