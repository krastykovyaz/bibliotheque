"""Drawing kit for "The Black Hen": a soft, bright, rounded picture-book style. Everybody has a round friendly face; nothing is sharp or dark.
Figures stand with their feet at (x, y); at s=1 a grown-up is about 340 units tall and Alyosha about 290."""
import math, random

SKIN, ROSE, INK, GOLD, BROWN, WHITE = "#ffdcbd", "#ff9c8c", "#4a3326", "#ffd36b", "#9a6a46", "#ffffff"
FAIR, HEN, HEN2 = "#eec468", "#35304a", "#4d4670"


def R(s): return random.Random(s)


def svg(body, c1="#bfe3ff", c2="#fff6e6", w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>'
            f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
            f'<radialGradient id="glow"><stop offset="0" stop-color="#fff6c0" stop-opacity=".95"/><stop offset="1" stop-color="#ffd36b" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def rect(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}" {extra}/>'


def circ(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" {extra}/>'


def ell(x, y, rx, ry, fill, extra=""):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" {extra}/>'


def path(d, fill="none", stroke=None, w=0, extra=""):
    s = f' stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'


def g(inner, x=0, y=0, s=1.0, flip=1, rot=0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})">{inner}</g>'


def glow(x, y, r, op=1.0): return circ(x, y, r, "url(#glow)", f'opacity="{op}"')


def star(x, y, k, col="#fff6c0"):
    return path(f"M{x:.0f} {y-k:.0f} L{x+k*.28:.0f} {y-k*.28:.0f} L{x+k:.0f} {y:.0f} L{x+k*.28:.0f} {y+k*.28:.0f} L{x:.0f} {y+k:.0f} L{x-k*.28:.0f} {y+k*.28:.0f} L{x-k:.0f} {y:.0f} L{x-k*.28:.0f} {y-k*.28:.0f} Z", col)


def sparkles(seed, n, x0=0, x1=1600, y0=0, y1=900, col="#fff6c0", kmax=18):
    r = R(seed)
    return "".join(star(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(7, kmax), col) for _ in range(n))


def snowflakes(seed, n=90):
    r = R(seed)
    return "".join(circ(r.uniform(0, 1600), r.uniform(0, 900), r.uniform(3, 8), "#fff", 'opacity=".9"') for _ in range(n))


def cloud(x, y, s=1.0, col="#fff"):
    return g(ell(0, 0, 90, 36, col) + ell(-48, -18, 48, 38, col) + ell(30, -28, 60, 48, col), x, y, s)


# ------------------------------------------------------------------ faces and people
def face(cx, cy, r, mood="smile"):
    cheeks = circ(cx - r*.55, cy + r*.22, r*.17, ROSE, 'opacity=".55"') + circ(cx + r*.55, cy + r*.22, r*.17, ROSE, 'opacity=".55"')
    eyes = circ(cx - r*.34, cy - r*.05, r*.095, INK) + circ(cx + r*.34, cy - r*.05, r*.095, INK)
    arc = lambda x0, y0, qx, qy, x1, y1, w=.08: path(f"M{x0:.1f} {y0:.1f} Q{qx:.1f} {qy:.1f} {x1:.1f} {y1:.1f}", "none", INK, round(r*w, 1))
    if mood == "sleep" or mood == "shut":
        eyes = arc(cx - r*.5, cy - r*.05, cx - r*.34, cy + r*.1, cx - r*.18, cy - r*.05, .07) + arc(cx + r*.18, cy - r*.05, cx + r*.34, cy + r*.1, cx + r*.5, cy - r*.05, .07)
        mouth = arc(cx - r*.18, cy + r*.42, cx, cy + r*.54, cx + r*.18, cy + r*.42, .07)
    elif mood == "sad":
        mouth = arc(cx - r*.22, cy + r*.52, cx, cy + r*.32, cx + r*.22, cy + r*.52)
        mouth += arc(cx - r*.52, cy - r*.2, cx - r*.34, cy - r*.34, cx - r*.18, cy - r*.32, .06) + arc(cx + r*.52, cy - r*.2, cx + r*.34, cy - r*.34, cx + r*.18, cy - r*.32, .06)
    elif mood == "cry":
        mouth = arc(cx - r*.22, cy + r*.52, cx, cy + r*.32, cx + r*.22, cy + r*.52)
        mouth += ell(cx - r*.42, cy + r*.2, r*.07, r*.12, "#7ac0ee") + ell(cx + r*.42, cy + r*.28, r*.07, r*.12, "#7ac0ee")
    elif mood == "open":
        mouth = ell(cx, cy + r*.42, r*.17, r*.21, "#b04a3a")
    elif mood == "stern":
        mouth = path(f"M{cx-r*.2:.1f} {cy+r*.45:.1f} H{cx+r*.2:.1f}", "none", INK, round(r*.08, 1))
        mouth += path(f"M{cx-r*.52:.1f} {cy-r*.34:.1f} L{cx-r*.18:.1f} {cy-r*.24:.1f} M{cx+r*.52:.1f} {cy-r*.34:.1f} L{cx+r*.18:.1f} {cy-r*.24:.1f}", "none", INK, round(r*.07, 1))
    elif mood == "proud":
        eyes = path(f"M{cx-r*.5:.1f} {cy-r*.06:.1f} H{cx-r*.18:.1f} M{cx+r*.18:.1f} {cy-r*.06:.1f} H{cx+r*.5:.1f}", "none", INK, round(r*.09, 1))
        mouth = arc(cx - r*.16, cy + r*.45, cx + r*.08, cy + r*.52, cx + r*.26, cy + r*.32)
    else:
        mouth = arc(cx - r*.28, cy + r*.32, cx, cy + r*.62, cx + r*.28, cy + r*.32)
    return eyes + mouth + cheeks


def arm(sx, sy, hx, hy, col, w=26):
    mx, my = (sx + hx) / 2 + (-14 if hx < sx else 14), (sy + hy) / 2 + 16
    return path(f"M{sx} {sy} Q{mx:.0f} {my:.0f} {hx} {hy}", "none", col, w) + circ(hx, hy, w*.55, SKIN)


def alyosha(x, y, s=1.0, outfit="day", mood="smile", lh=(-68, -92), rh=(68, -92), flip=1, hold=""):
    """The boy: long fair hair. outfit: day (green jacket), best (white, blue sash), coat (red fur coat, green cap), night (nightshirt)."""
    top, leg, shoe = {"day": ("#58a878", "#6a7fb0", "#7a4a34"), "best": ("#fffaf0", "#f4efe6", "#4a3a5a"),
                      "coat": ("#d8484a", "#6a7fb0", "#7a4a34"), "night": ("#fdf6ff", "#fdf6ff", SKIN)}[outfit]
    b = path("M-54 -234 Q-80 -150 -56 -104 Q-30 -96 -26 -150 L26 -150 Q30 -96 56 -104 Q80 -150 54 -234 Z", FAIR)
    if outfit == "night":
        b += ell(-22, -4, 20, 10, SKIN) + ell(22, -4, 20, 10, SKIN)
        b += path("M-36 -170 Q-58 -80 -60 -14 Q0 0 60 -14 Q58 -80 36 -170 Z", top, "#d9cdea", 4)
    else:
        b += rect(-34, -80, 28, 74, leg, 12) + rect(6, -80, 28, 74, leg, 12) + ell(-22, -4, 25, 12, shoe) + ell(22, -4, 25, 12, shoe)
        low = -50 if outfit == "coat" else -72
        b += path(f"M-38 -172 Q-56 -120 -54 {low} Q0 {low+12} 54 {low} Q56 -120 38 -172 Z", top, "#d9cdb8" if outfit == "best" else None, 3)
    if outfit == "best":
        b += rect(-52, -106, 104, 22, "#5a8fe0", 9) + path("M30 -96 q22 20 16 48 M38 -96 q30 14 36 42", "none", "#5a8fe0", 11)
        b += path("M-30 -170 Q0 -138 30 -170", "none", "#c9bfa8", 5)
    if outfit == "coat":
        b += path("M-54 -52 Q0 -40 54 -52", "none", "#f4ead8", 16) + path("M0 -170 V-48", "none", "#f4ead8", 14) + path("M-30 -172 Q0 -150 30 -172", "none", "#f4ead8", 18)
    if outfit == "day":
        b += path("M-24 -172 L0 -146 L24 -172 Z", "#fffaf0") + circ(0, -126, 5, GOLD) + circ(0, -104, 5, GOLD)
    b += arm(-34, -158, lh[0], lh[1], top, 24) + arm(34, -158, rh[0], rh[1], top, 24)
    b += circ(0, -218, 55, SKIN)
    b += path("M-57 -212 Q-62 -282 0 -280 Q62 -282 57 -212 Q40 -248 14 -252 Q8 -232 -22 -236 Q-46 -236 -57 -212 Z", FAIR)
    if outfit == "best":
        b += path("M-48 -200 Q-66 -140 -44 -104 M48 -200 Q66 -140 44 -104", "none", FAIR, 20)
    b += face(0, -212, 52, mood)
    if outfit == "coat":
        b += path("M-52 -256 Q-46 -304 0 -302 Q46 -304 52 -256 Z", "#3f8a62") + rect(-60, -266, 120, 24, "#7a5236", 12)
    return g(b + hold, x, y, s, flip)


def boy(x, y, s=1.0, coat="#8a6ab8", hair="#7a4a2a", mood="smile", lh=(-62, -86), rh=(62, -86), flip=1, hold=""):
    b = rect(-32, -78, 26, 72, "#5a6a8a", 11) + rect(6, -78, 26, 72, "#5a6a8a", 11) + ell(-20, -4, 24, 11, "#6a4030") + ell(20, -4, 24, 11, "#6a4030")
    b += path("M-36 -166 Q-52 -110 -50 -68 Q0 -58 50 -68 Q52 -110 36 -166 Z", coat) + path("M-22 -166 L0 -142 L22 -166 Z", "#fffaf0")
    b += arm(-32, -152, lh[0], lh[1], coat, 23) + arm(32, -152, rh[0], rh[1], coat, 23)
    b += circ(0, -208, 52, SKIN) + path("M-54 -204 Q-58 -270 0 -268 Q58 -270 54 -204 Q36 -244 0 -236 Q-34 -244 -54 -204 Z", hair)
    return g(b + face(0, -202, 49, mood) + hold, x, y, s, flip)


def cook(x, y, s=1.0, mood="smile", lh=(-105, -130), rh=(105, -130), flip=1, hold=""):
    b = ell(-34, -6, 30, 13, "#6a4030") + ell(34, -6, 30, 13, "#6a4030")
    b += path("M-52 -200 Q-110 -100 -112 -14 Q0 4 112 -14 Q110 -100 52 -200 Z", "#6a9fc8")
    b += path("M-40 -160 Q-70 -90 -68 -30 Q0 -16 68 -30 Q70 -90 40 -160 Z", "#fffaf0")
    b += arm(-48, -184, lh[0], lh[1], "#6a9fc8", 30) + arm(48, -184, rh[0], rh[1], "#6a9fc8", 30)
    b += circ(0, -250, 58, SKIN) + path("M-62 -250 Q-62 -322 0 -320 Q62 -322 62 -250 Q34 -290 0 -286 Q-34 -290 -62 -250 Z", "#e8685a")
    b += circ(54, -296, 18, "#e8685a") + face(0, -244, 52, mood)
    return g(b + hold, x, y, s, flip)


def teacher(x, y, s=1.0, mood="smile", lh=(-84, -110), rh=(84, -110), flip=1, hold="", coat="#47608c"):
    wig = "#ece8f0"
    b = rect(-36, -112, 30, 104, "#3c3a52", 12) + rect(6, -112, 30, 104, "#3c3a52", 12) + rect(-34, -58, 26, 50, "#f4efe6", 8) + rect(8, -58, 26, 50, "#f4efe6", 8)
    b += ell(-24, -5, 28, 12, "#2f2a3a") + ell(24, -5, 28, 12, "#2f2a3a")
    b += path("M-42 -232 Q-70 -150 -74 -62 L-34 -72 L0 -100 L34 -72 L74 -62 Q70 -150 42 -232 Z", coat)
    b += path("M-18 -232 L0 -168 L18 -232 Z", "#fffaf0") + circ(18, -150, 6, GOLD) + circ(18, -124, 6, GOLD)
    b += arm(-40, -214, lh[0], lh[1], coat, 27) + arm(40, -214, rh[0], rh[1], coat, 27)
    b += path("M42 -270 q44 36 26 92", "none", wig, 18) + ell(66, -224, 14, 10, "#3c3a52")
    b += circ(0, -280, 54, SKIN) + path("M-56 -276 Q-60 -346 0 -340 Q60 -346 56 -276 Q34 -318 0 -314 Q-34 -318 -56 -276 Z", wig)
    b += circ(-56, -266, 17, wig) + circ(56, -266, 17, wig) + circ(-56, -238, 14, wig)
    return g(b + face(0, -274, 50, mood) + hold, x, y, s, flip)


def wife(x, y, s=1.0, mood="smile", lh=(-90, -130), rh=(90, -130), flip=1, hold="", dress="#c86a96", tall=True):
    wig = "#f1ecf4"
    b = path("M-46 -222 Q-60 -170 -120 -12 Q0 8 120 -12 Q60 -170 46 -222 Z", dress)
    b += path("M-100 -52 Q0 -30 100 -52", "none", "#fbe0ec", 10) + path("M-20 -220 L0 -190 L20 -220 Z", "#fffaf0")
    b += arm(-42, -206, lh[0], lh[1], dress, 26) + arm(42, -206, rh[0], rh[1], dress, 26)
    if tall:
        b += ell(0, -352, 54, 80, wig) + circ(-50, -282, 24, wig) + circ(50, -282, 24, wig)
        for fx, fy, c in ((-24, -400, "#ff8fa8"), (22, -416, "#ffd36b"), (36, -366, "#8fb8ff"), (-36, -350, "#ff7a5a"), (4, -372, "#b78cff")):
            b += circ(fx, fy, 15, c) + circ(fx, fy, 6, "#fff6c0")
        b += star(-4, -428, 15, "#bfeaff") + star(26, -338, 13, "#bfeaff")
    b += circ(0, -270, 52, SKIN) + path("M-54 -266 Q-56 -332 0 -328 Q56 -332 54 -266 Q30 -306 0 -300 Q-30 -306 -54 -266 Z", wig)
    return g(b + face(0, -262, 49, mood) + hold, x, y, s, flip)


def director(x, y, s=1.0, mood="smile", lh=(-80, -100), rh=(80, -100), flip=1):
    b = rect(-34, -100, 28, 92, "#6a6a7e", 12) + rect(6, -100, 28, 92, "#6a6a7e", 12) + ell(-22, -5, 26, 12, "#2f2a3a") + ell(22, -5, 26, 12, "#2f2a3a")
    b += path("M-40 -206 Q-60 -130 -62 -56 L-30 -64 L0 -90 L30 -64 L62 -56 Q60 -130 40 -206 Z", "#a7a9b8")
    b += path("M-16 -206 L0 -150 L16 -206 Z", "#fffaf0") + circ(14, -134, 5, GOLD)
    b += arm(-38, -190, lh[0], lh[1], "#a7a9b8", 25) + arm(38, -190, rh[0], rh[1], "#a7a9b8", 25)
    b += circ(0, -252, 52, SKIN) + circ(-48, -250, 14, "#f1ecf4") + circ(48, -250, 14, "#f1ecf4") + circ(0, -310, 12, "#f1ecf4") + ell(-14, -286, 16, 7, "#fff", 'opacity=".6"')
    return g(b + face(0, -248, 49, mood), x, y, s, flip)


def doctor(x, y, s=1.0):
    glasses = circ(-17, -276, 16, "none", f'stroke="{INK}" stroke-width="4"') + circ(17, -276, 16, "none", f'stroke="{INK}" stroke-width="4"')
    bag = rect(66, -112, 70, 52, "#8a5236", 14) + path("M84 -112 q16 -26 34 0", "none", "#8a5236", 8)
    return g(teacher(0, 0, 1.0, coat="#5a7a6a", rh=(96, -112), hold=glasses + bag), x, y, s)


# ------------------------------------------------------------------ the hens, animals
def hen(x, y, s=1.0, col=HEN, wing=HEN2, flip=1, wings="down", mood="smile", tuft=True, rot=0, sleep=False):
    """A round friendly hen looking right; feet at (x, y), about 170 tall at s=1."""
    b = path("M-30 -26 V0 M-30 0 h-14 M-30 0 h16 M18 -26 V0 M18 0 h-12 M18 0 h18", "none", "#f0a63c", 8)
    b += path("M-66 -78 Q-128 -150 -86 -160 Q-78 -132 -58 -122 Q-96 -180 -48 -170 Q-40 -134 -22 -116 Z", wing)
    if wings == "up":
        b += path("M-46 -92 Q-130 -190 -80 -214 Q-72 -190 -56 -186 Q-52 -208 -28 -200 Q-30 -176 -12 -168 Q10 -130 4 -96 Z", wing)
    b += ell(-10, -76, 76, 58, col)
    b += circ(44, -128, 42, col) + path("M10 -120 Q14 -60 62 -82 Q80 -100 78 -122 Z", col)
    if tuft:
        b += circ(30, -170, 13, wing) + circ(46, -178, 15, wing) + circ(62, -170, 12, wing)
    b += circ(52, -172, 8, "#e8506a")
    if wings == "up":
        b += path("M0 -96 Q80 -190 106 -168 Q92 -158 98 -146 Q82 -142 84 -128 Q66 -126 62 -108 Q42 -76 4 -70 Z", wing)
    else:
        b += path("M-52 -90 Q0 -118 28 -82 Q16 -40 -36 -42 Q-34 -54 -48 -54 Q-44 -64 -62 -66 Z", wing)
    b += path("M80 -138 L112 -124 L80 -112 Z", "#f5b43c") + ell(80, -104, 7, 12, "#e8506a")
    if sleep:
        b += path("M44 -134 q12 12 24 0", "none", "#fff", 5)
    else:
        b += circ(56, -134, 13, "#fff") + circ(59, -133, 8, INK) + circ(62, -137, 3, "#fff")
        if mood == "cross":
            b += path("M42 -154 L70 -146", "none", "#f1ecf4", 5)
    b += ell(46, -112, 9, 6, ROSE, 'opacity=".65"')
    return g(b, x, y, s, flip, rot)


def parrot(x, y, s=1.0, mood="calm"):
    b = path("M-20 -10 Q-50 60 -34 86 Q-12 60 6 -4 Z", "#e8544a")
    b += ell(0, -52, 42, 58, "#aab2c2") + circ(8, -112, 34, "#c2c9d6") + path("M-34 -76 Q-6 -66 6 -6 Q-36 -14 -34 -76 Z", "#8e97aa")
    b += circ(18, -118, 12, "#fff") + circ(20, -117, 6, INK)
    b += path("M34 -118 Q66 -108 44 -86 Q38 -100 32 -100 Z", "#4a4a58")
    if mood == "shout":
        b += path("M34 -94 Q52 -86 40 -76 Q34 -84 28 -86 Z", "#4a4a58") + path("M-4 -148 l-8 -26 M14 -150 l2 -28 M32 -142 l18 -20", "none", "#aab2c2", 10)
    b += path("M-8 0 v12 M14 0 v12", "none", "#8a6a5a", 8)
    return g(b, x, y, s)


def cage(x, y, s=1.0, mood="calm"):
    bars = "".join(path(f"M{i} 0 V-190 Q{i} -260 0 -282", "none", "#f0c040", 7) for i in (-110, -70, 70, 110))
    b = rect(-8, 0, 16, 150, "#c99a30") + ell(0, 156, 80, 16, "#c99a30") + circ(0, -292, 16, "none", 'stroke="#f0c040" stroke-width="8"')
    b += rect(-86, -66, 172, 12, "#b07a40", 6) + parrot(0, -76, 1.15, mood) + bars + ell(0, 0, 122, 20, "#f0c040") + path("M-110 -190 Q0 -170 110 -190", "none", "#f0c040", 7)
    return g(b, x, y, s)


def cat(x, y, s=1.0, mood="calm", paw=False, flip=1):
    b = path("M40 -20 Q112 -20 96 -92", "none", "#a8a6b4", 24)
    b += ell(0, -52, 52, 60, "#b9b7c4") + ell(0, -34, 28, 36, "#eeecf4")
    b += path("M-46 -148 L-52 -200 L-12 -172 Z M46 -148 L52 -200 L12 -172 Z", "#b9b7c4") + path("M-40 -160 L-44 -186 L-22 -170 Z M40 -160 L44 -186 L22 -170 Z", ROSE)
    b += circ(0, -136, 48, "#b9b7c4")
    if mood == "meow":
        b += circ(-18, -144, 9, INK) + circ(18, -144, 9, INK) + ell(0, -112, 12, 15, "#c0546a")
    else:
        b += path("M-28 -142 q10 -10 20 0 M8 -142 q10 -10 20 0", "none", INK, 5) + path("M-12 -116 q6 8 12 0 q6 8 12 0", "none", INK, 4)
    b += path("M-5 -128 h10 l-5 6 Z", "#e86a7a") + path("M-24 -118 l-40 -6 M-24 -110 l-38 8 M24 -118 l40 -6 M24 -110 l38 8", "none", "#fff", 3)
    b += ell(-22, 2, 18, 12, "#eeecf4") + (path("M24 -50 Q48 -90 30 -108", "none", "#b9b7c4", 22) + circ(30, -108, 15, "#eeecf4") if paw else ell(22, 2, 18, 12, "#eeecf4"))
    return g(b, x, y, s, flip)


def critter(x, y, s=1.0, kind="rat", flip=1):
    """A round, cheerful rat / mole / ferret looking right."""
    col = {"rat": "#b9aeb8", "mole": "#7a6a86", "ferret": "#e0b27a"}[kind]
    b = path("M-60 -22 Q-120 -4 -112 -54", "none", ROSE if kind != "ferret" else col, 10 if kind != "ferret" else 28)
    b += ell(-8, -36, 62 if kind != "ferret" else 78, 38, col)
    b += circ(48, -52, 34, col) + path("M66 -68 Q108 -48 68 -32 Z", col) + circ(100, -50, 9, ROSE)
    if kind != "mole":
        b += circ(36, -88, 18, col) + circ(36, -88, 10, ROSE) + circ(62, -62, 7, INK) + circ(64, -64, 2.5, "#fff")
    else:
        b += path("M54 -62 q9 -8 18 0", "none", INK, 5)
    b += ell(-38, -2, 16, 9, ROSE) + ell(22, -2, 16, 9, ROSE) + path("M84 -42 l30 8 M84 -48 l34 -4", "none", "#fff", 3)
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ the underground people
def minister(x, y, s=1.0, mood="smile", lh=(-80, -100), rh=(80, -100), flip=1, chain=False):
    black = "#3b3552"
    b = rect(-32, -86, 26, 80, black, 11) + rect(6, -86, 26, 80, black, 11) + ell(-22, -4, 25, 11, "#26223a") + ell(22, -4, 25, 11, "#26223a")
    b += path("M-38 -178 Q-56 -110 -54 -62 Q0 -52 54 -62 Q56 -110 38 -178 Z", black)
    if chain:
        lh, rh = (-30, -108), (30, -108)
    b += arm(-34, -164, lh[0], lh[1], "#4a4368", 24) + arm(34, -164, rh[0], rh[1], "#4a4368", 24)
    if chain:
        b += "".join(ell(i, -98 + 20*math.cos(i/22), 11, 8, "none", f'stroke="{GOLD}" stroke-width="6"') for i in range(-26, 27, 13))
        b += rect(-44, -122, 26, 16, GOLD, 7) + rect(18, -122, 26, 16, GOLD, 7)
    b += circ(0, -224, 54, SKIN)
    b += face(0, -222, 50, mood)
    b += path("M-34 -182 Q0 -150 34 -182 L26 -160 L8 -164 L0 -142 L-8 -164 L-26 -160 Z", "#eaf2ff", "#b8ccf0", 3)
    cap = path("M-48 -262 L-54 -322 L-26 -298 L-6 -334 L16 -300 L46 -324 L46 -262 Q0 -282 -48 -262 Z", "#c0306a") + path("M-50 -264 Q0 -286 48 -264", "none", "#9a2254", 12)
    cap += circ(-54, -322, 7, GOLD) + circ(-6, -336, 7, GOLD) + circ(46, -324, 7, GOLD)
    b += f'<g transform="rotate(9 0 -270)">{cap}</g>'
    return g(b, x, y, s, flip)


def folk(x, y, s=1.0, coat="#4a90d0", hat="#7a4ab0", plume="#ff7a8a", mood="smile", lh=(-66, -92), rh=(66, -92), flip=1, beard=False, hold="", skirt=False):
    """One of the little people: a round Spanish hat with a feather."""
    if skirt:
        b = path("M-34 -164 Q-76 -60 -78 -10 Q0 6 78 -10 Q76 -60 34 -164 Z", coat)
    else:
        b = rect(-30, -74, 25, 68, "#5a5a82", 11) + rect(5, -74, 25, 68, "#5a5a82", 11) + ell(-20, -4, 24, 11, "#4a3040") + ell(20, -4, 24, 11, "#4a3040")
        b += path("M-36 -164 Q-54 -100 -52 -56 Q0 -46 52 -56 Q54 -100 36 -164 Z", coat) + rect(-48, -96, 96, 14, GOLD, 6)
    b += path("M-36 -164 Q0 -128 36 -164 Z", "#fffaf0")
    b += arm(-32, -150, lh[0], lh[1], coat, 22) + arm(32, -150, rh[0], rh[1], coat, 22)
    b += circ(0, -206, 52, SKIN)
    if beard:
        b += path("M-40 -190 Q-40 -126 0 -122 Q40 -126 40 -190 Q0 -160 -40 -190 Z", "#f1ecf4")
    b += face(0, -208, 48, mood)
    b += path("M-36 -262 Q-30 -300 0 -298 Q30 -300 36 -262 Z", hat) + ell(0, -256, 70, 16, hat)
    b += path("M22 -288 Q76 -340 98 -296 Q66 -312 40 -274 Z", plume)
    return g(b + hold, x, y, s, flip)


def king(x, y, s=1.0, mood="smile", lh=(-84, -110), rh=(84, -110), sit=False):
    robe = "#9fd89a"
    b = path("M-56 -180 Q-130 -90 -140 -6 Q0 16 140 -6 Q130 -90 56 -180 Z", robe)
    b += path("M-136 -14 Q0 8 136 -14", "none", "#c9c4cf", 26) + "".join(circ(i, -8 + 6*math.cos(i/60), 4, "#6a6478") for i in range(-120, 121, 34))
    b += path("M-36 -172 Q-46 -90 -44 -14 Q0 -6 44 -14 Q46 -90 36 -172 Z", "#d8486a") + rect(-44, -100, 88, 16, GOLD, 7)
    b += arm(-42, -166, lh[0], lh[1], robe, 28) + arm(42, -166, rh[0], rh[1], robe, 28)
    b += path("M-60 -178 Q0 -140 60 -178", "none", "#c9c4cf", 26)
    b += circ(0, -226, 56, SKIN) + path("M-42 -212 Q-44 -140 0 -134 Q44 -140 42 -212 Q0 -174 -42 -212 Z", "#d8a860") + face(0, -230, 50, mood)
    b += path("M-50 -266 L-58 -328 L-28 -300 L0 -340 L28 -300 L58 -328 L50 -266 Z", GOLD, "#e0a020", 4) + circ(0, -286, 10, "#e0364a") + circ(-28, -282, 8, "#4a90e0") + circ(28, -282, 8, "#4ac080")
    return g(b, x, y, s)


def knight(x, y, s=1.0, metal="#ccd6ea", plume="#e8506a", mood="smile", shield="#7ab8e8", flip=1, spear=True, face_on=True):
    edge = "#8a98b8" if metal != GOLD else "#d09a20"
    st = f'stroke="{edge}" stroke-width="5"'
    b = ""
    if spear:
        b += path("M78 -20 V-360", "none", "#a4743f", 12) + path("M78 -400 Q100 -366 78 -346 Q56 -366 78 -400 Z", "#e8eef8", edge, 4)
    b += rect(-38, -90, 30, 82, metal, 13, st) + rect(8, -90, 30, 82, metal, 13, st) + ell(-24, -5, 28, 13, metal, st) + ell(24, -5, 28, 13, metal, st)
    b += path("M-48 -200 Q-58 -130 -44 -78 Q0 -66 44 -78 Q58 -130 48 -200 Z", metal, edge, 5) + circ(0, -148, 14, GOLD if metal != GOLD else "#e8506a")
    b += path("M42 -182 Q78 -150 78 -150", "none", metal, 28) + circ(78, -150, 17, metal, st) + path("M-42 -182 Q-76 -156 -66 -130", "none", metal, 28)
    b += circ(0, -246, 56, metal, st)
    if face_on:
        b += circ(0, -238, 40, SKIN) + face(0, -240, 38, mood)
    else:
        b += rect(-38, -256, 76, 22, "#55607e", 11)
    b += path("M-8 -300 Q-30 -392 52 -372 Q24 -360 34 -340 Q60 -336 64 -318 Q28 -330 12 -298 Z", plume)
    b += path("M-110 -180 H-42 V-130 Q-48 -92 -76 -76 Q-104 -92 -110 -130 Z", shield, GOLD, 7) + star(-76, -134, 20)
    return g(b, x, y, s, flip)


def doll(x, y, s=1.0, col="#e8506a", mood="smile", tilt=0):
    b = path("M-30 -100 Q-62 -36 -58 -6 Q0 6 58 -6 Q62 -36 30 -100 Z", col, "#fff", 5) + circ(-20, -34, 8, "#fff") + circ(24, -50, 8, "#fff") + circ(6, -20, 8, "#fff")
    b += arm(-26, -86, -58, -52, col, 18) + arm(26, -86, 58, -52, col, 18)
    head = circ(0, -136, 40, "#fff3e6") + path("M-42 -134 Q-44 -182 0 -180 Q44 -182 42 -134 Q20 -162 0 -160 Q-20 -162 -42 -134 Z", "#2f2a42") + circ(0, -188, 17, "#2f2a42") + path("M-26 -192 L26 -184", "none", GOLD, 5) + face(0, -132, 36, mood)
    b += f'<g transform="rotate({tilt} 0 -100)">{head}</g>'
    return g(b, x, y, s)


# ------------------------------------------------------------------ things
def candle(x, y, s=1.0, stick="#d8dde8"):
    b = glow(0, -66, 46, .95) + ell(0, 0, 20, 7, stick) + rect(-5, -22, 10, 22, stick, 4) + ell(0, -22, 12, 5, stick)
    b += rect(-6, -52, 12, 30, "#fffaf0", 4) + path("M0 -80 Q14 -60 0 -52 Q-14 -60 0 -80 Z", "#ffb43c") + ell(0, -60, 4, 8, "#fff6c0")
    return g(b, x, y, s)


def chandelier(x, y, s=1.0):
    b = path("M0 -200 V-40", "none", "#d9b25a", 8) + glow(0, 0, 150, .8) + path("M-100 -10 Q-60 50 0 20 Q60 50 100 -10 M-56 18 Q0 70 56 18", "none", "#f0c860", 9) + ell(0, -34, 22, 30, "#f0c860")
    for i in (-100, -52, 0, 52, 100):
        b += candle(i, -8 if i else 16, .8, "#f0c860")
        b += path(f"M{i} {38 if abs(i) < 80 else 14} l9 20 l-9 14 l-9 -14 Z", "#d6f0ff", "#9ccbe8", 3)
    return g(b, x, y, s)


def window(x, y, w=240, h=300, sky="#2c3a6e", moon=True, snow=False, shutters=False, frame="#f4e6cc"):
    b = rect(x - 14, y - 14, w + 28, h + 28, frame, 16) + rect(x, y, w, h, sky, 6)
    if moon:
        b += glow(x + w*.68, y + h*.28, 74, .7) + circ(x + w*.68, y + h*.28, 30, "#fff3b0") + star(x + w*.22, y + h*.2, 11) + star(x + w*.36, y + h*.62, 8)
    if snow:
        r = R(int(x + y))
        b += "".join(circ(r.uniform(x + 8, x + w - 8), r.uniform(y + 8, y + h - 8), r.uniform(4, 8), "#fff") for _ in range(34))
    b += path(f"M{x+w/2} {y} V{y+h} M{x} {y+h*.45} H{x+w}", "none", frame, 10)
    if shutters:
        for sx in (x - 14 - w*.3, x + w + 14):
            b += rect(sx, y - 6, w*.3, h + 12, "#7aa8b8", 8) + "".join(path(f"M{sx+12:.0f} {y+30+i*46} h{w*.3-24:.0f}", "none", "#5a8898", 9) for i in range(int(h // 48)))
    return b


def room(wall="#fde3c4", floor="#c89264", y=690, stripes="#f8d6b0", boards="#b37e52"):
    b = rect(0, 0, 1600, y, wall) + "".join(rect(i, 0, 38, y, stripes, 0, 'opacity=".6"') for i in range(60, 1600, 150))
    b += rect(0, y, 1600, 900 - y, floor) + "".join(path(f"M0 {y+i} H1600", "none", boards, 4) for i in range(50, 900 - y, 62))
    return b + rect(0, y - 14, 1600, 22, boards, 4)


def night_room():
    return room("#6d74ae", "#8a6a76", 690, "#7a81bc", "#735766")


def moonbeam(x=1180, y=300):
    return path(f"M{x} {y-100} L{x+170} {y+40} L{x-320} 900 L{x-640} 900 Z", "#fff6c8", extra='opacity=".14"')


def bed(x, y, w=520, blanket="#8fc8b8", sheet="#fffdf6", hang=0, lift=False):
    """Side view; x = left end, y = floor. hang: length of the white sheet hanging down at the side (0 = tucked in)."""
    wood = "#b57a4a"
    b = rect(x - 22, y - 270, 34, 270, wood, 14) + rect(x + w - 12, y - 200, 34, 200, wood, 14) + circ(x - 5, y - 276, 26, wood) + circ(x + w + 5, y - 204, 22, wood)
    b += rect(x, y - 98, w, 34, wood, 10) + rect(x + 6, y - 140, w - 12, 48, sheet, 20)
    b += ell(x + 90, y - 158, 84, 34, sheet, 'stroke="#d8d2e4" stroke-width="4"')
    b += path(f"M{x+150} {y-140} Q{x+w*.5} {y-178} {x+w-6} {y-146} L{x+w-6} {y-84} Q{x+w*.55} {y-66} {x+150} {y-82} Z", blanket)
    if hang:
        up = 52 if lift else 0
        b += path(f"M{x+110} {y-96} Q{x+w*.5} {y-82} {x+w-40} {y-96} L{x+w-52} {y-96+hang-up} Q{x+w*.62} {y-110+hang-up*1.6} {x+w*.46} {y-92+hang-up} T{x+130} {y-100+hang} Z", sheet, "#d8d2e4", 5)
    return b


def lying(x, y, mood="sleep", hair=FAIR, long=True):
    """The head of a child resting on a pillow of bed(x_left, floor): call lying(x_left+96, floor-186)."""
    b = ""
    if long:
        b += path("M-50 -10 Q-86 40 -40 50 L0 20 Z", hair)
    b += circ(0, 0, 46, SKIN) + path("M-48 4 Q-54 -56 4 -52 Q50 -50 46 -6 Q24 -34 0 -30 Q-30 -30 -48 4 Z", hair) + face(0, 4, 43, mood)
    return g(b, x, y)


def table(x, y, w=700, cloth="#fffaf0", legs="#a8703f", trim="#8fb8ff"):
    """A table seen from the front; y = floor, the top is at y-190."""
    b = rect(x - w/2 + 30, y - 160, 30, 160, legs, 10) + rect(x + w/2 - 60, y - 160, 30, 160, legs, 10)
    b += path(f"M{x-w/2} {y-190} H{x+w/2} L{x+w/2+16} {y-86} Q{x} {y-62} {x-w/2-16} {y-86} Z", cloth)
    b += path(f"M{x-w/2-12} {y-100} Q{x} {y-76} {x+w/2+12} {y-100}", "none", trim, 10)
    return b + ell(x, y - 190, w/2, 20, cloth)


def book_open(x, y, s=1.0):
    b = path("M-70 0 Q-36 -20 0 0 Q36 -20 70 0 V-76 Q36 -96 0 -76 Q-36 -96 -70 -76 Z", "#fffdf2", "#b04a5a", 9) + path("M0 -76 V0", "none", "#b04a5a", 5)
    b += path("M-52 -60 q20 -8 38 0 M-52 -42 q20 -8 38 0 M-52 -24 q20 -8 38 0 M14 -60 q20 -8 38 0 M14 -42 q20 -8 38 0 M14 -24 q20 -8 38 0", "none", "#a89a8a", 4)
    return g(b, x, y, s)


def coin(x, y, r=30):
    return glow(x, y, r*2.6, .9) + circ(x, y, r, GOLD, 'stroke="#e0a020" stroke-width="6"') + star(x, y, r*.55, "#e0a020")


def seed(x, y, s=1.0):
    return glow(x, y, 80*s, .95) + ell(x, y, 22*s, 28*s, "#a8905a", 'stroke="#6a5832" stroke-width="4"') + path(f"M{x:.0f} {y-24*s:.0f} q{10*s:.0f} {24*s:.0f} 0 {48*s:.0f}", "none", "#e8d8a0", 4)


def horn_lamp(x, y, col="#ffd36b"):
    return path(f"M{x} {y-60} v34", "none", "#9a8a5a", 4) + glow(x, y, 46, .9) + ell(x, y, 15, 22, col) + rect(x - 10, y - 30, 20, 9, "#c99a30", 3)


# ------------------------------------------------------------------ places
def fence(y=640, top=300, x0=0, x1=1600, holes=True, snow=True, col="#c99a6a"):
    r, b, x = R(5), "", x0
    while x < x1:
        w = 96
        t = top + r.randint(-16, 16)
        b += rect(x, t, w - 6, y - t, col if (x // w) % 2 else "#bd8c5c", 14)
        if snow:
            b += ell(x + w/2 - 3, t + 6, w/2, 18, "#fff")
        if holes:
            for _ in range(r.randint(1, 3)):
                b += circ(x + r.randint(20, 70), t + r.randint(60, max(70, y - t - 40)), 9, "#6a4a34")
        x += w
    return b


def snow_ground(y=640):
    return path(f"M0 {y} Q400 {y-36} 800 {y} T1600 {y-8} V900 H0 Z", "#f4f8ff") + path(f"M0 {y+120} Q500 {y+80} 1000 {y+130} T1600 {y+100} V900 H0 Z", "#e2ecfb")


def henhouse(x, y, s=1.0, door=True):
    b = rect(-130, -190, 260, 190, "#e0a066", 12) + path("M-160 -180 L0 -300 L160 -180 Z", "#c45a52") + path("M-166 -180 L0 -306 L166 -180", "none", "#fff", 26)
    if door:
        b += path("M-46 0 V-80 Q-46 -124 0 -124 Q46 -124 46 -80 V0 Z", "#6a4434")
    return g(b + rect(-100, -160, 44, 40, "#ffe7a8", 8) + rect(56, -160, 44, 40, "#ffe7a8", 8), x, y, s)


def house(x, y, s=1.0, lit=False):
    pane = "#ffe7a8" if lit else "#bfe3ff"
    b = rect(-330, -430, 660, 430, "#f6d98a", 10) + path("M-380 -420 L-250 -580 H250 L380 -420 Z", "#d8685a")
    b += "".join(path(f"M{-350+i*50} -440 q25 26 50 0", "none", "#b84c44", 6) for i in range(14)) + "".join(path(f"M{-300+i*50} -500 q25 26 50 0", "none", "#b84c44", 6) for i in range(12))
    b += rect(150, -640, 52, 90, "#b84c44", 8) + ell(176, -644, 40, 14, "#fff") + path("M-250 -580 H250", "none", "#fff", 22)
    for wy in (-380, -200):
        for wx in (-285, -165, 105, 225):
            b += rect(wx, wy, 70, 100, "#fffaf0", 10) + rect(wx + 8, wy + 8, 54, 84, pane, 6) + path(f"M{wx+35} {wy+8} V{wy+92} M{wx+8} {wy+46} H{wx+62}", "none", "#fffaf0", 6)
    for wx in (-45,):
        b += rect(wx, -380, 90, 100, "#fffaf0", 10) + rect(wx + 8, -372, 74, 84, pane, 6) + path("M0 -372 V-288", "none", "#fffaf0", 6)
    b += rect(-70, -190, 140, 180, "#8a5a3a", 14) + circ(40, -100, 9, GOLD) + path("M-130 -190 L0 -262 L130 -190 Z", "#c99a6a") + path("M-136 -190 L0 -268 L136 -190", "none", "#fff", 14)
    b += rect(-120, -200, 18, 200, "#a8744a", 6) + rect(102, -200, 18, 200, "#a8744a", 6) + rect(-140, -14, 280, 20, "#a8744a", 6) + rect(-165, 4, 330, 20, "#8a5a3a", 6)
    return g(b, x, y, s)


def crystal_hall(floor="#c9b8e0", wall="#e6d8f6"):
    b = rect(0, 0, 1600, 900, wall)
    for x in (0, 400, 800, 1200):
        b += path(f"M{x+60} 690 V280 Q{x+200} 110 {x+340} 280 V690 Z", "#d6c4ee")
    b += rect(0, 690, 1600, 210, floor)
    for i in range(16):
        for j in range(4):
            if (i + j) % 2:
                b += rect(i*100, 690 + j*52, 100, 52, "#e4d8f2")
    return b


def brass_door(x, y, w=260, h=440):
    return (path(f"M{x-w/2-24} {y} V{y-h+w/2} Q{x} {y-h-100} {x+w/2+24} {y-h+w/2} V{y} Z", "#c9952c") +
            path(f"M{x-w/2} {y} V{y-h+w/2} Q{x} {y-h-56} {x+w/2} {y-h+w/2} V{y} Z", "#ffd76a") + path(f"M{x} {y-h+40} V{y}", "none", "#c9952c", 8) +
            circ(x - 30, y - 190, 14, "#c9952c") + circ(x + 30, y - 190, 14, "#c9952c") + star(x - w*.25, y - h*.72, 26, "#fff3b0") + star(x + w*.22, y - h*.4, 20, "#fff3b0"))


def gold_hall():
    """The little king's hall: marble walls, golden panels, tiny golden candlesticks."""
    r = R(11)
    b = rect(0, 0, 1600, 900, "#f6eee8")
    for _ in range(40):
        x, y = r.randint(0, 1600), r.randint(0, 640)
        b += path(f"M{x} {y} q{r.randint(20,80)} {r.randint(-30,30)} {r.randint(90,180)} {r.randint(-10,60)}", "none", "#e0d0d4", 5)
    for x in (80, 330, 1100, 1350):
        b += rect(x, 250, 170, 380, GOLD, 18) + rect(x + 18, 268, 134, 344, "#ffe39a", 12) + star(x + 85, 440, 34, "#e8b030")
    b += rect(0, 150, 1600, 34, "#e8b030", 8) + "".join(candle(x, 150, .9, "#e8b030") for x in range(60, 1600, 120))
    b += rect(0, 690, 1600, 210, "#e8c8a8") + "".join(path(f"M{i} 690 L{(i-800)*1.7+800:.0f} 900", "none", "#d4ac8c", 4) for i in range(0, 1601, 130))
    return b


def throne(x, y, s=1.0):
    b = path("M-210 -470 Q0 -610 210 -470 L190 -420 Q0 -500 -190 -420 Z", "#4aa870") + "".join(circ(i, -428 - 40*math.cos(i/130), 12, GOLD) for i in range(-190, 191, 47))
    b += path("M-190 -420 Q-150 -300 -200 -40 L-120 -60 L-110 -450 Z M190 -420 Q150 -300 200 -40 L120 -60 L110 -450 Z", "#4aa870")
    b += rect(-180, -40, 360, 46, "#d8486a", 12) + rect(-90, -330, 180, 260, "#ffd76a", 60) + rect(-66, -305, 132, 200, "#d8486a", 46)
    b += rect(-120, -150, 240, 40, "#ffd76a", 16) + rect(-110, -116, 30, 80, "#e8b030", 10) + rect(80, -116, 30, 80, "#e8b030", 10) + circ(0, -340, 20, "#e8b030")
    return g(b, x, y, s)


def moss_tree(x, y, h, col):
    r = R(int(x * 7 + h))
    b = rect(x - 14, y - h*.55, 28, h*.55, "#b89a8a", 12)
    for _ in range(34):
        a, d = r.uniform(0, 6.3), r.random() ** .5
        b += circ(x + math.cos(a)*d*h*.34, y - h*.7 + math.sin(a)*d*h*.28, r.uniform(h*.07, h*.12), col)
    for _ in range(6):
        b += circ(x + r.uniform(-.25, .25)*h, y - h*.7 + r.uniform(-.22, .18)*h, h*.02, "#fff", 'opacity=".6"')
    return b


def gem(x, y, k, col):
    return path(f"M{x-k:.0f} {y:.0f} L{x-k*.4:.0f} {y-k*.7:.0f} L{x+k*.5:.0f} {y-k*.65:.0f} L{x+k:.0f} {y:.0f} L{x+k*.3:.0f} {y+k*.55:.0f} L{x-k*.45:.0f} {y+k*.5:.0f} Z", col) + circ(x - k*.25, y - k*.25, k*.18, "#fff", 'opacity=".85"')


def corridor(c="#a89ac8"):
    b = rect(0, 0, 1600, 900, "#7d70a8")
    for i, col in enumerate(("#8a7cb4", "#9d8fc4", "#b3a5d4", "#cdbfe6", "#f2e4c8")):
        w, top = 760 - i*140, 40 + i*80
        b += path(f"M{800-w} {900-i*70} V{top+w*.5} Q800 {top-w*.4} {800+w} {top+w*.5} V{900-i*70} Z", col)
    return b + path("M0 900 L660 560 H940 L1600 900 Z", c)


def schoolroom(wall="#d6ecd8"):
    b = room(wall, "#c89264", 690, "#c6e2ca")
    b += window(110, 150, 220, 300, "#cfe8ff", False, True) + window(1270, 150, 220, 300, "#cfe8ff", False, True)
    b += rect(610, 160, 380, 250, "#a8744a", 12) + rect(628, 178, 344, 214, "#f6eeda", 6)
    b += path("M660 230 q60 -30 120 0 t120 10 M670 290 q50 -20 100 4 t150 -8 M700 345 h180", "none", "#8a9ac0", 8)
    return b


def desk(x, y, w=360, col="#a8703f"):
    return rect(x - w/2, y - 130, w, 30, col, 10) + rect(x - w/2 + 20, y - 104, 26, 104, "#8a5a34", 8) + rect(x + w/2 - 46, y - 104, 26, 104, "#8a5a34", 8) + rect(x - w/2 + 20, y - 96, w - 40, 34, "#bd8650", 6)
