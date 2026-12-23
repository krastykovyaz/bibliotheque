"""Drawing kit for "Mumu": a soft, rounded picture-book style (basic shapes after the kit of Kashtanka).
Figures stand with their feet at (x, y); at s=1 a grown-up is about 340 units tall, Gerasim 430, the dog about 220."""
import math, random

SKIN, ROSE, INK, GOLD, BROWN, WHITE = "#ffdcbd", "#ff9c8c", "#4a3326", "#ffd36b", "#9a6a46", "#ffffff"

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


def candle(x, y, s=1.0, stick="#d8dde8"):
    b = glow(0, -66, 46, .95) + ell(0, 0, 20, 7, stick) + rect(-5, -22, 10, 22, stick, 4) + ell(0, -22, 12, 5, stick)
    b += rect(-6, -52, 12, 30, "#fffaf0", 4) + path("M0 -80 Q14 -60 0 -52 Q-14 -60 0 -80 Z", "#ffb43c") + ell(0, -60, 4, 8, "#fff6c0")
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


def snow_ground(y=640):
    return path(f"M0 {y} Q400 {y-36} 800 {y} T1600 {y-8} V900 H0 Z", "#f4f8ff") + path(f"M0 {y+120} Q500 {y+80} 1000 {y+130} T1600 {y+100} V900 H0 Z", "#e2ecfb")

def _legs(col, shoe, h=96):
    return rect(-40, -h, 32, h - 6, col, 13) + rect(8, -h, 32, h - 6, col, 13) + ell(-26, -6, 30, 13, shoe) + ell(26, -6, 30, 13, shoe)

def person(x, y, s=1.0, coat="#7a6ab0", hat="top", mood="smile", flip=1, lh=(-80, -90), rh=(80, -90), skirt=False):
    """A passer-by (a 'customer')."""
    b = "" if skirt else _legs("#4a465a", "#35283a", 110)
    if skirt:
        b += ell(-24, -6, 26, 12, "#35283a") + ell(24, -6, 26, 12, "#35283a") + path("M-44 -230 Q-80 -100 -96 -12 Q0 6 96 -12 Q80 -100 44 -230 Z", coat)
    else:
        b += path("M-46 -230 Q-74 -140 -74 -70 Q0 -56 74 -70 Q74 -140 46 -230 Z", coat)
    b += path("M-34 -226 Q0 -196 34 -226", "none", "#f4ead8", 20) + arm(-42, -212, lh[0], lh[1], coat, 28) + arm(42, -212, rh[0], rh[1], coat, 28)
    b += circ(0, -276, 50, SKIN) + face(0, -270, 45, mood)
    if hat == "top":
        b += rect(-36, -384, 72, 70, "#3a3450", 8) + ell(0, -318, 62, 12, "#3a3450")
    elif hat == "cap":
        b += path("M-52 -300 Q-54 -352 0 -350 Q54 -352 52 -300 Q0 -316 -52 -300 Z", "#4a5a7a")
    elif hat == "scarf":
        b += path("M-56 -250 Q-70 -340 0 -338 Q70 -340 56 -250 Q40 -308 0 -306 Q-40 -308 -56 -250 Z", "#e8786a")
    else:
        b += path("M-52 -280 Q-54 -340 0 -332 Q54 -340 52 -280 Q24 -312 0 -308 Q-30 -312 -52 -280 Z", "#6a4030")
    return g(b, x, y, s, flip)

def head(x, y, s=1.0, hair="#6a4030", coat="#7a8ac0", mood="smile", hat=None):
    """Head and shoulders, for an audience."""
    b = path("M-64 70 Q-60 24 0 24 Q60 24 64 70 Z", coat) + circ(0, -10, 40, SKIN) + path("M-42 -10 Q-44 -58 0 -54 Q44 -58 42 -10 Q24 -38 0 -34 Q-24 -38 -42 -10 Z", hair) + face(0, -6, 36, mood)
    if hat == "top":
        b += rect(-24, -94, 48, 46, "#3a3450", 6) + ell(0, -48, 44, 9, "#3a3450")
    if hat == "scarf":
        b += path("M-46 4 Q-58 -66 0 -64 Q58 -66 46 4 Q32 -40 0 -38 Q-32 -40 -46 4 Z", hair)
    return g(b, x, y, s)

def armchair(x, y, s=1.0, col="#6a9a80"):
    b = rect(-130, -300, 260, 240, col, 70) + rect(-150, -130, 300, 90, col, 36) + rect(-178, -200, 70, 160, col, 32) + rect(108, -200, 70, 160, col, 32)
    b += rect(-110, -126, 220, 36, "#8ab8a0", 18) + rect(-130, -46, 24, 46, "#7a4a30", 8) + rect(106, -46, 24, 46, "#7a4a30", 8)
    return g(b, x, y, s)

def sofa(x, y, s=1.0, col="#b86a80"):
    b = rect(-300, -300, 600, 190, col, 70) + rect(-300, -160, 600, 90, "#cc8294", 34) + rect(-350, -230, 90, 170, col, 40) + rect(260, -230, 90, 170, col, 40) + rect(-320, -74, 640, 20, "#8a4a5a", 8)
    b += rect(-300, -60, 30, 60, "#7a4a30", 8) + rect(270, -60, 30, 60, "#7a4a30", 8)
    return g(b, x, y, s)

def horse(x, y, s=1.0, col="#b87a48", mane="#6a4028", flip=1):
    """A friendly horse looking right."""
    b = path("M-130 -190 q-70 20 -60 110", "none", mane, 32)
    b += "".join(rect(i, -110, 34, 108, "#a06838" if col == "#b87a48" else col, 14) + ell(i + 17, -6, 24, 11, "#4a3020") for i in (-110, 60))
    b += ell(-20, -150, 130, 74, col) + "".join(rect(i, -110, 34, 108, col, 14) + ell(i + 17, -6, 24, 11, "#4a3020") for i in (-70, 96))
    b += path("M50 -190 L112 -310 L168 -276 L110 -130 Z", col) + path("M60 -196 Q74 -300 130 -320", "none", mane, 30)
    b += ell(160, -296, 56, 40, col, 'transform="rotate(30 160 -296)"') + ell(192, -276, 30, 26, "#e8c8a8") + circ(198, -280, 5, INK) + path("M112 -318 L106 -372 L142 -330 Z", col)
    b += circ(152, -308, 10, INK) + circ(155, -311, 3.5, "#fff")
    return g(b, x, y, s, flip)

def bubble(inner, cx=1050, cy=300, rx=420, ry=230, tail=((680, 520), (600, 590))):
    """A thought cloud holding a little picture."""
    col = "#fdf4ff"
    b = ell(cx, cy, rx, ry, col)
    for k in range(14):
        a = k * math.tau / 14
        b += circ(cx + rx * .9 * math.cos(a), cy + ry * .9 * math.sin(a), 70, col)
    b += circ(tail[0][0], tail[0][1], 40, col) + circ(tail[1][0], tail[1][1], 22, col)
    return b + inner



# ------------------------------------------------------------------ Gerasim and Mumu
HAIR, RED, BOOT = "#8a5a30", "#d8503c", "#4a3020"


def gerasim(x, y, s=1.0, wear="red", mood="smile", lh=(-130, -170), rh=(130, -170), flip=1, hold="", rot=0):
    """The yard-keeper: very tall and broad, brown bowl-cut hair and beard. wear: red (peasant shirt) | smock (work shirt and apron) | coat (holiday kaftan)."""
    col = {"red": RED, "smock": "#7a92b0", "coat": "#3f5f8a"}[wear]
    b = rect(-62, -150, 52, 144, "#5a5470", 22) + rect(10, -150, 52, 144, "#5a5470", 22)
    b += rect(-68, -60, 62, 58, BOOT, 20) + rect(6, -60, 62, 58, BOOT, 20) + ell(-44, -8, 44, 17, BOOT) + ell(44, -8, 44, 17, BOOT)
    low = -62 if wear == "coat" else -112
    b += path(f"M-88 -306 Q-120 -220 -100 {low} Q0 {low+20} 100 {low} Q120 -220 88 -306 Q0 -336 -88 -306 Z", col)
    if wear == "smock":
        b += path("M-52 -230 L52 -230 L74 -100 Q0 -86 -74 -100 Z", "#e8d8b4") + path("M-52 -230 L-30 -306 M52 -230 L30 -306", "none", "#e8d8b4", 12)
    else:
        b += path("M-100 -178 Q0 -158 100 -178", "none", "#f0c050" if wear == "red" else RED, 22) + path("M40 -166 q14 28 6 58 M52 -168 q30 20 30 46", "none", "#f0c050" if wear == "red" else RED, 10)
        b += path("M-4 -308 V-236", "none", "#ffe9b8", 9) + circ(-4, -270, 5, "#a8742a") + circ(-4, -246, 5, "#a8742a")
    b += arm(-76, -284, lh[0], lh[1], col, 50) + arm(76, -284, rh[0], rh[1], col, 50)
    b += circ(0, -362, 66, SKIN) + path("M-72 -334 Q-92 -444 0 -442 Q92 -444 72 -334 L58 -340 Q62 -396 36 -392 Q0 -404 -36 -392 Q-62 -396 -58 -340 Z", HAIR)
    b += path("M-62 -354 Q-70 -262 0 -254 Q70 -262 62 -354 Q38 -322 0 -326 Q-38 -322 -62 -354 Z", HAIR)
    b += face(0, -368, 54, mood) + path("M-30 -336 Q-12 -348 0 -334 Q12 -348 30 -336", "none", HAIR, 13)
    return g(b + hold, x, y, s, flip, rot)


def gerasim_back(x, y, s=1.0, wear="coat", bowed=False, seated=False, arms=None):
    """Gerasim seen from behind (no face). seated=True: from the waist up, the base at (x, y)."""
    col = {"red": RED, "smock": "#7a92b0", "coat": "#3f5f8a"}[wear]
    b = ""
    if not seated:
        b += rect(-62, -150, 52, 144, "#5a5470", 22) + rect(10, -150, 52, 144, "#5a5470", 22) + rect(-68, -60, 62, 58, BOOT, 20) + rect(6, -60, 62, 58, BOOT, 20)
    lift = 0 if not seated else 100
    t = path("M-90 -306 Q-126 -210 -104 -92 Q0 -72 104 -92 Q126 -210 90 -306 Q0 -342 -90 -306 Z", col)
    t += path("M-104 -160 Q0 -140 104 -160", "none", RED if wear == "coat" else "#f0c050", 22) + path("M0 -300 V-172", "none", INK, 4, 'opacity=".25"')
    for (hx, hy), side in zip(arms or ((-124, -140), (124, -140)), (-1, 1)):
        t += arm(side * 78, -282, hx, hy, col, 50)
    hy = -346 if bowed else -366
    t += circ(0, hy, 68, SKIN) + ell(-68, hy + 8, 13, 18, SKIN) + ell(68, hy + 8, 13, 18, SKIN)
    t += path(f"M-74 {hy+28} Q-92 {hy-80} 0 {hy-78} Q92 {hy-80} 74 {hy+28} Q38 {hy+52} 0 {hy+46} Q-38 {hy+52} -74 {hy+28} Z", HAIR)
    t += path(f"M-40 {hy-30} q10 40 -2 66 M6 {hy-46} q8 50 2 82 M46 {hy-26} q-4 34 8 56", "none", "#74481f", 6)
    return g(b + g(t, 0, lift), x, y, s)


def mumu(x, y, s=1.0, pose="sit", mood="smile", flip=1, rot=0, tail="up"):
    """The little spaniel: white with black spots, long ears, a bushy tail curled up. pose: sit | stand | run | lie | sleep | puppy."""
    W, SP, line = "#fffdf8", "#3c3440", 'stroke="#d4c8c0" stroke-width="4"'

    def head_(hx, hy, m=mood, k=1.0, tilt=0):
        h = path("M-34 -34 Q-86 -30 -74 46 Q-58 70 -38 46 Q-28 10 -16 -26 Z", SP)
        h += circ(0, 0, 52, W, line) + ell(30, 20, 38, 28, W, line) + path("M-6 -48 Q34 -58 44 -20 Q18 -6 -2 -18 Z", SP)
        h += ell(62, 12, 12, 10, INK) + circ(65, 8, 3.5, "#fff")
        if m in ("sleep", "shut"):
            h += path("M6 -10 q11 11 24 0", "none", INK, 5.5)
        else:
            h += ell(18, -10, 10, 12, INK) + circ(21, -15, 4, "#fff")
            if m == "sad":
                h += path("M0 -30 Q16 -40 34 -36", "none", "#a89890", 6)
        if m in ("bark", "growl"):
            h += path("M32 36 Q56 38 66 28 Q60 62 44 60 Q32 50 32 36 Z", "#a8444a") + ell(48, 54, 9, 6, ROSE)
            if m == "growl":
                h += path("M36 36 l6 9 l6 -9 l6 8 l6 -9", "none", "#fff", 4)
        elif m == "happy":
            h += path("M32 36 Q48 46 62 32", "none", INK, 5) + path("M42 40 Q46 62 58 52 Q60 44 56 38 Z", ROSE)
        elif m == "sad":
            h += path("M36 42 Q48 32 62 38", "none", INK, 5)
        else:
            h += path("M34 36 Q48 46 62 32", "none", INK, 5)
        h += path("M-22 -38 Q4 -52 8 -30 Q10 26 -14 44 Q-38 40 -34 4 Q-34 -24 -22 -38 Z", SP) + circ(6, 22, 9, ROSE, 'opacity=".4"')
        return g(h, hx, hy, k, rot=tilt)

    def tl(x0, y0, kind):
        d = {"up": f"M{x0} {y0} q-56 -14 -50 -78 q6 -34 34 -26", "wag": f"M{x0} {y0} q-76 -4 -86 -70", "low": f"M{x0} {y0} q-46 12 -62 52", "flat": f"M{x0} {y0} q-44 34 -100 22"}[kind]
        return path(d, "none", "#d4c8c0", 38) + path(d, "none", W, 31)

    def leg(x0, y0, x1, y1):
        return path(f"M{x0} {y0} L{x1} {y1}", "none", "#d4c8c0", 33) + path(f"M{x0} {y0} L{x1} {y1}", "none", W, 26) + ell(x1 + 7, y1 + 2, 20, 12, W, line)

    b = ""
    if pose in ("stand", "run"):
        b += tl(-82, -86, "wag" if pose == "run" else tail)
        b += (leg(-60, -64, -110, -18) + leg(60, -64, 112, -22)) if pose == "run" else (leg(-48, -60, -48, -8) + leg(74, -60, 76, -8))
        b += ell(0, -80, 96, 50, W, line) + ell(-30, -98, 40, 26, SP)
        b += path("M44 -94 L76 -146 L120 -126 L84 -60 Z", W)
        b += (leg(-74, -60, -100, -4) + leg(48, -62, 96, -6)) if pose == "run" else (leg(-74, -60, -78, -8) + leg(46, -60, 46, -8))
        b += head_(104, -148, tilt=14 if mood == "sad" else 0)
    elif pose == "sit":
        b += tl(-58, -28, "flat") + ell(-30, -52, 56, 52, W, line) + path("M-62 -50 Q-40 -166 28 -164 Q64 -108 50 -40 Q0 -20 -62 -50 Z", W, "#d4c8c0", 4)
        b += ell(-30, -70, 30, 34, SP) + leg(20, -80, 22, -8) + leg(50, -86, 56, -8) + ell(-34, -8, 34, 14, W, line)
        b += head_(30, -178, tilt=14 if mood == "sad" else 0)
    elif pose in ("lie", "sleep"):
        b += tl(-96, -34, "flat") + ell(-14, -44, 104, 42, W, line) + ell(-50, -56, 42, 26, SP) + ell(-34, -8, 40, 14, W, line)
        b += leg(40, -22, 128, -10)
        b += head_(80, -92) if pose == "lie" else head_(70, -44, "sleep", .95, 22)
    elif pose == "puppy":
        b += tl(-40, -36, "flat") + ell(-10, -42, 52, 38, W, line) + ell(-26, -56, 24, 18, SP) + leg(-34, -22, -40, -6) + leg(18, -24, 24, -6)
        b += head_(46, -76, k=1.05, tilt=18 if mood == "sad" else 0)
    return g(b, x, y, s, flip, rot)


# ------------------------------------------------------------------ the household
def mistress(x, y, s=1.0, mood="stern", lh=(-78, -128), rh=(78, -128), flip=1, hold="", sit=False):
    """The old lady: lace cap, grey curls, small spectacles, a wide plum-coloured dress."""
    c = "#8a5a9a"
    skirt = ("M-50 -190 Q-120 -120 -130 -40 L-124 -10 L124 -10 Q132 -60 120 -90 Q80 -120 50 -190 Z" if sit else "M-48 -220 Q-96 -110 -120 -10 Q0 12 120 -10 Q96 -110 48 -220 Z")
    b = ell(-30, -6, 24, 11, "#35283a") + ell(30, -6, 24, 11, "#35283a") + path(skirt, c)
    top = -190 if sit else -220
    t = path("M-52 -226 Q-66 -180 -52 -150 L52 -150 Q66 -180 52 -226 Q0 -250 -52 -226 Z", c) + path("M-40 -232 Q0 -186 40 -232", "none", "#fff8ee", 22) + circ(0, -200, 11, "#f0c050")
    t += arm(-44, -214, lh[0], lh[1], c, 30) + arm(44, -214, rh[0], rh[1], c, 30)
    t += circ(0, -276, 50, SKIN) + "".join(circ(sx * 48, -276 + dy, 17, "#e4e0ea") for sx in (-1, 1) for dy in (-14, 10, 32))
    t += face(0, -270, 45, mood) + "".join(circ(sx * 16, -272, 14, "none", 'stroke="#a8842a" stroke-width="3.5"') for sx in (-1, 1)) + path("M-2 -272 h4", "none", "#a8842a", 3.5)
    t += path("M-62 -300 Q-60 -362 0 -358 Q60 -362 62 -300 Q30 -326 0 -322 Q-30 -326 -62 -300 Z", "#fff8ee") + "".join(circ(i, -304 - (14 if abs(i) < 30 else 4), 9, "#fff8ee") for i in range(-56, 60, 22)) + path("M-30 -350 q30 -22 60 0", "none", "#c8486a", 12)
    return g(b + g(t + hold, 0, 30 if sit else 0), x, y, s, flip)


def gavrila(x, y, s=1.0, mood="calm", lh=(-84, -110), rh=(84, -110), flip=1, hold="", cap=False):
    """The head butler: little yellowish eyes, a duck's-bill nose, side whiskers, a dark green frock coat."""
    c, hair = "#4a7a62", "#b8a890"
    b = _legs("#4a465a", "#2f2a3a", 100)
    b += path("M-52 -230 Q-88 -150 -82 -66 Q0 -50 82 -66 Q88 -150 52 -230 Z", c) + path("M-22 -228 L0 -150 L22 -228 Z", "#fffaf0") + path("M-10 -222 l20 12 v-12 l-20 12 Z", "#c8486a")
    b += circ(0, -128, 6, GOLD) + circ(0, -102, 6, GOLD) + arm(-48, -212, lh[0], lh[1], c, 32) + arm(48, -212, rh[0], rh[1], c, 32)
    b += circ(0, -276, 52, SKIN) + path("M-52 -280 Q-56 -322 -24 -326 Q-40 -306 -40 -286 L-42 -244 Q-56 -252 -52 -280 Z M52 -280 Q56 -322 24 -326 Q40 -306 40 -286 L42 -244 Q56 -252 52 -280 Z", hair) + path("M-8 -328 q10 -18 22 -2", "none", hair, 7)
    b += face(0, -280, 44, mood) + circ(-15, -282, 6, "#d8a020") + circ(15, -282, 6, "#d8a020") + ell(0, -264, 22, 11, "#f4b890")
    if cap:
        b += path("M-50 -300 Q-52 -352 0 -350 Q52 -352 50 -300 Q0 -316 -50 -300 Z", "#2f4a3c") + path("M-46 -304 Q0 -320 46 -304 Q40 -290 0 -298 Q-40 -290 -46 -304 Z", "#22362c")
    return g(b + hold, x, y, s, flip)


def kapiton(x, y, s=1.0, mood="smile", lh=(-80, -110), rh=(80, -110), flip=1, hold="", rot=0):
    """The shoemaker: whitish hair sticking up, a pink nose, a ragged patched coat, boots with holes."""
    c, hair = "#b8925a", "#ecdcb0"
    b = _legs("#6a6478", "#5a4030", 100) + rect(-34, -66, 22, 20, "#c8786a", 4) + rect(14, -88, 22, 22, "#8aa080", 4) + ell(-38, -8, 10, 6, SKIN) + ell(38, -8, 8, 5, SKIN)
    b += path("M-46 -228 Q-76 -150 -72 -64 l22 -14 l20 18 l24 -16 l26 18 l22 -18 l26 12 Q80 -150 46 -228 Z", c) + rect(-56, -140, 30, 30, "#8a6a9a", 5) + rect(22, -190, 28, 26, "#7a9ab0", 5)
    b += arm(-42, -212, lh[0], lh[1], c, 28) + arm(42, -212, rh[0], rh[1], c, 28)
    b += circ(0, -274, 50, SKIN) + path("M-52 -280 L-76 -318 L-42 -312 L-50 -352 L-18 -324 L-4 -362 L12 -326 L42 -350 L40 -314 L72 -322 L52 -280 Q28 -312 0 -308 Q-30 -312 -52 -280 Z", hair)
    b += face(0, -270, 45, mood) + circ(0, -262, 11, "#f08074")
    return g(b + hold, x, y, s, flip, rot)


def tatyana(x, y, s=1.0, mood="calm", lh=(-62, -108), rh=(62, -108), flip=1, hold="", scarf="#fff4e4", rot=0):
    """The laundress: small and slight, fair hair under a kerchief, two moles on her left cheek, a blue sarafan."""
    c = "#6a90c0"
    b = ell(-24, -6, 24, 11, "#5a4030") + ell(24, -6, 24, 11, "#5a4030") + path("M-34 -222 Q-60 -110 -80 -12 Q0 6 80 -12 Q60 -110 34 -222 Z", c)
    b += path("M-34 -222 Q0 -196 34 -222 L30 -186 Q0 -170 -30 -186 Z", "#fff8ee") + path("M-28 -170 L28 -170 L46 -40 Q0 -28 -46 -40 Z", "#f4ead8")
    b += arm(-32, -208, lh[0], lh[1], "#fff0e4", 22) + arm(32, -208, rh[0], rh[1], "#fff0e4", 22)
    b += circ(0, -260, 46, SKIN) + path("M-46 -262 Q-40 -304 0 -300 Q40 -304 46 -262 Q22 -288 0 -286 Q-22 -288 -46 -262 Z", "#f0cc70")
    b += face(0, -256, 41, mood) + circ(26, -240, 3, "#8a5a3a") + circ(32, -250, 2.5, "#8a5a3a")
    b += path("M-52 -258 Q-62 -322 0 -318 Q62 -322 52 -258 Q40 -298 0 -296 Q-40 -298 -52 -258 Z", scarf, "#d8c8b0", 3) + path("M40 -238 l26 26 l-30 -4 Z", scarf, "#d8c8b0", 3)
    return g(b + hold, x, y, s, flip, rot)


def stepan(x, y, s=1.0, mood="smile", lh=(-80, -110), rh=(80, -110), flip=1, hold="", rot=0):
    """The footman: a strapping young fellow with ginger hair, a blue livery with gold buttons."""
    c, hair = "#6a62a8", "#d8782c"
    b = _legs("#4a465a", "#2f2a3a", 100)
    b += path("M-54 -230 Q-80 -150 -74 -76 Q0 -60 74 -76 Q80 -150 54 -230 Z", c) + path("M-30 -228 Q0 -200 30 -228", "none", "#f0c050", 16) + "".join(circ(sx * 18, j, 6, GOLD) for sx in (-1, 1) for j in (-180, -146, -112))
    b += arm(-48, -214, lh[0], lh[1], c, 32) + arm(48, -214, rh[0], rh[1], c, 32)
    b += circ(0, -276, 52, SKIN) + path("M-54 -276 Q-62 -340 0 -336 Q62 -340 54 -276 Q36 -314 6 -306 Q-28 -318 -54 -276 Z", hair) + face(0, -272, 47, mood)
    return g(b + hold, x, y, s, flip, rot)


def companion(x, y, s=1.0, col="#7a9a78", mood="smile", lh=(-66, -140), rh=(66, -140), flip=1):
    """One of the poor gentlewomen: a plain gown and a little cap."""
    b = person(0, 0, 1.0, col, "none", mood, 1, lh, rh, True)
    b += path("M-52 -290 Q-56 -344 0 -340 Q56 -344 52 -290 Q26 -318 0 -314 Q-26 -318 -52 -290 Z", "#8a6048")
    b += path("M-40 -322 Q-34 -356 0 -352 Q34 -356 40 -322 Q0 -336 -40 -322 Z", "#fff8ee")
    return g(b, x, y, s, flip)


def uncle(x, y, s=1.0, mood="calm", lh=(-70, -100), rh=(70, -100), flip=1):
    """Uncle Tail, the old pantryman: bald, with white whiskers."""
    c = "#8a7a6a"
    b = _legs("#4a465a", "#35283a", 100) + path("M-46 -230 Q-70 -140 -68 -70 Q0 -56 68 -70 Q70 -140 46 -230 Z", c) + path("M-30 -226 Q0 -200 30 -226", "none", "#fffaf0", 16)
    b += arm(-42, -212, lh[0], lh[1], c, 28) + arm(42, -212, rh[0], rh[1], c, 28) + circ(0, -276, 50, SKIN) + face(0, -274, 44, mood)
    b += "".join(circ(sx * 46, -262 + dy, 15, "#f0eef4") for sx in (-1, 1) for dy in (-18, 6)) + path("M-24 -250 Q-8 -260 0 -250 Q8 -260 24 -250", "none", "#f0eef4", 10) + path("M-10 -326 q10 -16 22 -2", "none", "#d8d4dc", 6)
    return g(b, x, y, s, flip)


def goose(x, y, s=1.0, flip=1, body="#fbf8f2"):
    """A white goose looking right."""
    line = 'stroke="#d0c8d4" stroke-width="4"'
    b = path("M-18 -34 V-4 M-18 -4 h-18 M-18 -4 h22 M26 -34 V-4 M26 -4 h-12 M26 -4 h26", "none", "#f5a13c", 11)
    b += path("M-62 -96 L-126 -122 L-102 -66 Z", body) + ell(-8, -78, 80, 52, body, line) + path("M36 -90 Q66 -140 50 -196", "none", body, 34)
    b += circ(54, -204, 30, body) + path("M76 -216 Q116 -210 124 -198 Q100 -188 76 -192 Z", "#f5a13c") + circ(62, -212, 7, INK) + circ(64, -215, 2.5, "#fff")
    b += path("M-60 -96 Q0 -122 40 -86 Q14 -46 -34 -50 Q-34 -62 -50 -62 Q-48 -74 -66 -76 Z", "#e6e0ea")
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ places and things
SUMMER, DAY, DUSK, EVE, NIGHT, DAWN = ("#a8d8ff", "#fff4dc"), ("#bfe3ff", "#fff6e6"), ("#8e96cc", "#ffd0b0"), ("#7a86bc", "#f8c8a8"), ("#27305e", "#6e6aa6"), ("#9ab0e0", "#ffd8c0")


def tree(x, y, s=1.0, col="#7ab868", birch=False):
    trunk = rect(-16, -170, 32, 170, "#f4f0e8" if birch else "#9a6a46", 10)
    if birch:
        trunk += "".join(path(f"M{-16 if i % 2 else 4} {-30-i*28} h14", "none", "#4a4450", 7) for i in range(5))
    return g(trunk + circ(0, -230, 92, col) + circ(-66, -180, 62, col) + circ(66, -184, 66, col) + circ(14, -292, 62, col), x, y, s)


def meadow(y=620, col="#a8d478", col2="#8cc462"):
    return path(f"M0 {y} Q400 {y-50} 800 {y} T1600 {y-14} V900 H0 Z", col) + path(f"M0 {y+130} Q500 {y+80} 1000 {y+140} T1600 {y+110} V900 H0 Z", col2)


def tufts(seed, n, y0, y1, col="#6aa84c", x0=0, x1=1600, flowers=True):
    r, b = R(seed), ""
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        b += path(f"M{x:.0f} {y:.0f} q-4 -18 -12 -24 M{x:.0f} {y:.0f} q0 -22 2 -30 M{x:.0f} {y:.0f} q6 -16 14 -22", "none", col, 5)
        if flowers and i % 4 == 0:
            b += circ(x + 26, y - 6, 8, r.choice(("#fff", "#ffd84a", "#ff9ab0", "#9ab8ff"))) + circ(x + 26, y - 6, 3, "#e8a030")
    return b


def izba(x, y, s=1.0, lit=False):
    wood, dark = "#c08a56", "#9a683e"
    b = rect(-170, -210, 340, 210, wood, 8) + "".join(path(f"M-170 {-i} H170", "none", dark, 6) for i in range(30, 210, 36))
    b += path("M-210 -200 L0 -350 L210 -200 Z", "#d8a858") + path("M-170 -214 L0 -334 L170 -214", "none", "#b8883c", 10)
    b += rect(-62, -150, 124, 100, "#f4e6cc", 12) + rect(-50, -138, 100, 76, "#ffd878" if lit else "#7a9ac0", 6) + path("M0 -138 v76 M-50 -100 h100", "none", "#f4e6cc", 7) + path("M-80 -158 h160", "none", "#c8486a", 14)
    return g(b, x, y, s)


def onion(x, y, s=1.0, col="#e8c050"):
    b = rect(-40, -130, 80, 130, "#fff4e4", 6) + path("M-50 -130 Q-76 -190 0 -250 Q76 -190 50 -130 Z", col) + path("M0 -250 v-40 M-14 -276 h28", "none", "#c89a30", 6) + rect(-14, -90, 28, 50, "#8a9ac0", 12)
    return g(b, x, y, s)


def city(y=520, seed=4, s=.6, cols=("#d8b0a0", "#e8cc98", "#b8c8d0", "#c8b8d8", "#d0bca0")):
    """Old Moscow far away: low houses and a few church domes."""
    r, b, x = R(seed), "", -20
    while x < 1600:
        w, h = r.randint(90, 170), r.randint(60, 150)
        b += rect(x, y - h, w - 8, h, r.choice(cols), 4) + path(f"M{x-8} {y-h+4} L{x+w/2-4} {y-h-34} L{x+w} {y-h+4} Z", r.choice(("#a86a5a", "#7a9a80", "#8a7a9a")))
        b += "".join(rect(x + 18 + k * 42, y - h + 24, 22, 30, "#7a8ab0", 3) for k in range((w - 30) // 42))
        x += w
    return b + onion(300, y - 60, s) + onion(1150, y - 90, s * 1.2) + onion(1215, y - 50, s * .7, "#7aa8d8")


def mansion(x, y, s=1.0, lit=False):
    """The grey house with white columns, an attic storey and a crooked balcony; (x, y) is the middle of its foot."""
    gl = "#ffd878" if lit else "#8aa0c4"
    b = rect(-430, -330, 860, 330, "#c4c4cc", 8) + path("M-460 -326 L-420 -380 H420 L460 -326 Z", "#8a8a9a") + rect(-210, -480, 420, 110, "#c4c4cc", 6) + path("M-244 -472 L0 -560 L244 -472 Z", "#8a8a9a")
    b += "".join(rect(i, -456, 56, 60, "#fff8ee", 8) + rect(i + 7, -449, 42, 46, gl, 4) for i in (-150, -28, 94))
    for i in (-390, -300, 244, 334):
        b += rect(i, -280, 62, 100, "#fff8ee", 8) + rect(i + 8, -272, 46, 84, gl, 4) + rect(i, -140, 62, 90, "#fff8ee", 8) + rect(i + 8, -132, 46, 74, gl, 4)
    b += "".join(rect(i, -300, 40, 290, "#fffdf8", 12) + rect(i - 10, -316, 60, 22, "#fffdf8", 8) + rect(i - 10, -18, 60, 20, "#fffdf8", 8) for i in (-190, -76, 40, 154))
    b += rect(-30, -140, 60, 140, "#8a5a3c", 12) + circ(14, -68, 6, GOLD)
    bal = path("M-112 -200 L-92 -178 M112 -200 L92 -178", "none", "#6a6a7c", 12) + rect(-130, -214, 260, 22, "#e4e2ea", 6) + "".join(path(f"M{i} -214 q-9 -20 0 -40", "none", "#5a5a6c", 5) for i in range(-112, 120, 16)) + rect(-130, -264, 260, 12, "#5a5a6c", 6)
    b += f'<g transform="rotate(4 0 -220)">{bal}</g>'
    return g(b, x, y, s)


def fence(x0, x1, y, h=170, col="#b88a5a"):
    b = rect(x0, y - h * .72, x1 - x0, 16, "#9a6e42") + rect(x0, y - h * .3, x1 - x0, 16, "#9a6e42")
    return b + "".join(path(f"M{i} {y} V{y-h+20} L{i+18} {y-h} L{i+36} {y-h+20} V{y} Z", col) for i in range(int(x0), int(x1) - 30, 52))


def yard(sky_lit=False, ground="#d8c4a0"):
    """The courtyard: the back of the house, a wooden wing with a stair up to the little room, a fence."""
    b = mansion(520, 610, .86, sky_lit) + fence(940, 1180, 620, 170)
    wing = rect(1160, 240, 440, 380, "#c89a68") + "".join(path(f"M1160 {i} H1600", "none", "#a87a4c", 5) for i in range(280, 620, 44)) + path("M1130 250 L1200 160 H1600 V250 Z", "#a85a48")
    wing += rect(1320, 290, 96, 140, "#8a5a38", 10) + circ(1394, 366, 6, GOLD) + rect(1470, 300, 80, 80, "#f4e6cc", 8) + rect(1480, 310, 60, 60, "#ffd878" if sky_lit else "#7a9ac0", 4)
    wing += "".join(rect(1318 - i * 34, 430 + i * 32, 100 if i == 0 else 56, 16, "#9a6a42", 5) for i in range(6)) + path("M1330 372 L1140 552 M1146 552 V620", "none", "#8a5a38", 9)
    b += wing + rect(0, 610, 1600, 290, ground) + "".join(ell(x, y, 26, 9, "#c4ae88") for x, y in ((120, 700), (420, 780), (700, 690), (980, 820), (1280, 720), (1480, 840), (260, 860), (840, 870)))
    return b


def broom(x, y, s=1.0, rot=0):
    b = rect(-8, -300, 16, 220, "#b88a52", 7) + path("M-12 -96 L-46 0 Q0 16 46 0 L12 -96 Z", "#e0b860") + path("M-24 -4 L-6 -84 M0 6 V-84 M24 -4 L6 -84", "none", "#c09a44", 5) + rect(-18, -102, 36, 20, "#a8604a", 7)
    return g(b, x, y, s, 1, rot)


def barrel(x, y, s=1.0, rot=0):
    b = path("M-90 -190 Q-122 -95 -90 0 H90 Q122 -95 90 -190 Z", "#b87a48") + ell(0, -190, 90, 24, "#8a5a34") + ell(0, -190, 74, 17, "#7ab0d8") + path("M-104 -146 H104 M-104 -48 H104", "none", "#5a6070", 14) + path("M-34 -186 V-2 M34 -186 V-2", "none", "#9a6438", 5)
    return g(b, x, y, s, 1, rot)


def wheel(x, y, r):
    return circ(x, y, r, "none", 'stroke="#7a4a2c" stroke-width="16"') + "".join(path(f"M{x} {y} L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}", "none", "#7a4a2c", 8) for a in [i * math.pi / 4 for i in range(8)]) + circ(x, y, r * .2, "#5a3820")


def cart(x, y, s=1.0):
    b = path("M-190 -170 H190 L160 -70 H-160 Z", "#b8824e") + path("M-176 -140 H176 M-168 -108 H168", "none", "#92623a", 7) + wheel(-110, -52, 56) + wheel(120, -52, 56)
    return g(b, x, y, s)


def bed(x, y, s=1.0, blanket="#b8586a"):
    """Gerasim's giant oak bed on four blocks."""
    b = rect(-300, -76, 76, 76, "#7a4a28", 10) + rect(224, -76, 76, 76, "#7a4a28", 10) + rect(-330, -130, 660, 62, "#a8703c", 12) + rect(-330, -260, 44, 140, "#a8703c", 12) + rect(286, -220, 44, 100, "#a8703c", 12)
    b += rect(-292, -172, 580, 50, blanket, 22) + rect(-280, -200, 150, 44, "#fff4e4", 22)
    return g(b, x, y, s)


def stool(x, y, s=1.0):
    return g(rect(-58, -106, 116, 26, "#a8703c", 10) + rect(-46, -84, 22, 84, "#8a5a30", 8) + rect(24, -84, 22, 84, "#8a5a30", 8) + rect(-11, -84, 22, 74, "#7a4a28", 8), x, y, s)


def chest(x, y, s=1.0):
    return g(rect(-120, -110, 240, 110, "#5a8a80", 18) + rect(-80, -110, 20, 110, "#8a8a98") + rect(60, -110, 20, 110, "#8a8a98") + rect(-16, -74, 32, 28, GOLD, 6), x, y, s)


def table(x, y, s=1.0, w=520, cloth=None):
    b = rect(-w / 2 + 24, -190, 34, 190, "#8a5a34", 10) + rect(w / 2 - 58, -190, 34, 190, "#8a5a34", 10) + rect(-w / 2, -214, w, 40, "#b8824e", 12)
    if cloth:
        b += path(f"M{-w/2} -214 H{w/2} L{w/2-10} -150 H{-w/2+10} Z", cloth)
    return g(b, x, y, s)


def bowl(x, y, s=1.0, soup="#e89040", steam=True, col="#f4ece0"):
    b = path("M-60 -44 Q-52 4 0 4 Q52 4 60 -44 Z", col) + ell(0, -44, 60, 15, col) + ell(0, -44, 48, 10, soup) + path("M-46 -18 H46", "none", "#c8486a", 6)
    if steam:
        b += path("M-22 -62 q-16 -22 0 -42 M12 -62 q16 -26 0 -50", "none", "#fff", 7, 'opacity=".8"')
    return g(b, x, y, s)


def samovar(x, y, s=1.0):
    b = path("M-50 -20 Q-76 -80 -44 -140 H44 Q76 -80 50 -20 Z", "#e8b848") + rect(-34, -24, 68, 24, "#c89830", 8) + rect(-22, -164, 44, 28, "#c89830", 8) + path("M-62 -100 h-26 v26 M62 -100 h26 v26", "none", "#c89830", 12) + rect(-10, -50, 20, 24, "#c89830", 5) + ell(-20, -96, 10, 30, "#ffe9a0")
    return g(b, x, y, s)


def room_w(wall, floor="#c08a5c", stripe=None, sky="#cfe8ff", win=(120, 120), moon=False):
    stripe = stripe or wall
    b = room(wall, floor, 650, stripe, "#a87448")
    if win:
        b += window(win[0], win[1], 240, 290, sky, moon, False, False)
    return b


def parlour(night=False):
    """The drawing room: striped wallpaper, tall windows with curtains, a parquet floor, a portrait."""
    wall, st = ("#5a5c8c", "#666896") if night else ("#cfe4d8", "#bcd8c8")
    floor, line = ("#7a5a58", "#654a48") if night else ("#d8a868", "#bc8a4c")
    b = rect(0, 0, 1600, 620, wall) + "".join(rect(i, 0, 36, 620, st) for i in range(40, 1600, 130)) + rect(0, 620, 1600, 280, floor)
    b += "".join(path(f"M{i} 620 L{800+(i-800)*1.7:.0f} 900", "none", line, 4) for i in range(-200, 1900, 150)) + path("M0 690 H1600 M0 790 H1600", "none", line, 4) + rect(0, 606, 1600, 22, "#fff4e0", 4)
    for wx in (130, 1210):
        b += window(wx, 90, 240, 380, "#2c3a6e" if night else "#bfe3ff", night, False)
        b += path(f"M{wx-40} 70 H{wx+90} Q{wx+30} 260 {wx-30} 500 L{wx-40} 500 Z M{wx+280} 70 H{wx+150} Q{wx+210} 260 {wx+270} 500 L{wx+280} 500 Z", "#c8586a") + rect(wx - 56, 56, 352, 28, "#e8b848", 12)
    b += ell(800, 240, 112, 140, "#e8b848") + ell(800, 240, 92, 120, "#f8e8d0") + head(800, 262, 1.5, "#d8d4dc", "#5a6a9a", "stern")
    return b


def boat(x, y, s=1.0, rider="", front=True):
    """A little rowing boat seen from the side; (x, y) is the middle of its waterline."""
    back = path("M-260 -70 Q0 -44 260 -70 L236 -52 Q0 -28 -236 -52 Z", "#7a4a2a")
    hull = path("M-280 -76 Q0 -34 280 -76 Q230 26 150 30 H-150 Q-230 26 -280 -76 Z", "#b87a44") + path("M-262 -52 Q0 -10 262 -52 M-228 -20 Q0 14 228 -20", "none", "#92582c", 8) + path("M-280 -76 Q0 -34 280 -76", "none", "#d89a5c", 14)
    return g(back + rider + hull, x, y, s)


def water(y=480, col="#7ab8e0", col2="#5a9acc", seed=3, n=60):
    r = R(seed)
    b = rect(0, y, 1600, 900 - y, col) + path(f"M0 {y+190} Q400 {y+150} 800 {y+190} T1600 {y+180} V900 H0 Z", col2)
    for _ in range(n):
        x, yy, w = r.uniform(0, 1560), r.uniform(y + 18, 890), r.uniform(30, 90)
        b += path(f"M{x:.0f} {yy:.0f} q{w/2:.0f} {-12} {w:.0f} 0", "none", "#d8f0ff", 6, 'opacity=".7"')
    return b
