"""Drawing kit for "What Men Live By": a soft, rounded picture-book style (basic shapes after the kit of Kashtanka).
Figures stand with their feet at (x, y); at s=1 a grown-up is about 340 units tall."""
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

# ------------------------------------------------------------------ people
def _legs(col, shoe, h=96):
    return rect(-40, -h, 32, h - 6, col, 13) + rect(8, -h, 32, h - 6, col, 13) + ell(-26, -6, 30, 13, shoe) + ell(26, -6, 30, 13, shoe)


FELT, FELTD = "#a89a90", "#8a7c74"          # felt boots
KAFTAN, KAFTAND = "#8a6446", "#6c4a32"


def felt_boots(x, y, s=1.0, rot=0):
    """A pair of old felt boots held by their tops, hanging from (x, y)."""
    def one(dx, tilt):
        return f'<g transform="translate({dx} 0) rotate({tilt})">' + rect(-18, 0, 36, 86, FELT, 14) + path("M-18 60 Q-18 96 16 96 L40 94 Q54 90 48 74 Q40 62 18 62 Z", FELT) + path("M-16 12 H16", "none", FELTD, 7) + "</g>"
    return g(one(-14, 8) + one(18, -10), x, y, s, rot=rot)


def semyon(x, y, s=1.0, wear="kaftan", mood="smile", lh=(-96, -112), rh=(96, -112), flip=1, cap=True, hold="", rot=0):
    """The shoemaker: bald on top, tufts at the sides, a short reddish-brown beard, freckles. wear: kaftan | jacket (his wife's short quilted
    jacket) | shirt (at work, with a leather apron)."""
    hair = "#a4663a"
    b = _legs("#5c566a", "#4a3020", 112)
    if wear == "kaftan":
        col = KAFTAN
        b += path("M-52 -232 Q-86 -150 -88 -50 Q0 -34 88 -50 Q86 -150 52 -232 Z", col) + path("M10 -228 L-6 -46", "none", KAFTAND, 8) + path("M-72 -132 Q0 -116 72 -132", "none", "#c0503c", 18)
    elif wear == "jacket":
        col = "#a86a86"
        b += path("M-48 -170 L48 -170 L58 -92 Q0 -80 -58 -92 Z", "#e8e0cc")
        b += path("M-50 -232 Q-70 -180 -68 -132 Q0 -116 68 -132 Q70 -180 50 -232 Z", col)
        b += "".join(path(f"M{i} -222 L{i} -130", "none", "#8c526c", 4) for i in (-34, -11, 12, 35))
    else:
        col = "#c8b080"
        b += path("M-50 -232 Q-74 -150 -70 -84 Q0 -70 70 -84 Q74 -150 50 -232 Z", col) + path("M-36 -180 L36 -180 L50 -62 Q0 -50 -50 -62 Z", "#8a5a38") + path("M-36 -180 L-20 -230 M36 -180 L20 -230", "none", "#8a5a38", 9)
    b += arm(-48, -214, lh[0], lh[1], col, 32) + arm(48, -214, rh[0], rh[1], col, 32)
    b += circ(0, -278, 55, SKIN) + path("M-55 -270 Q-60 -192 0 -190 Q60 -192 55 -270 Q30 -246 0 -248 Q-30 -246 -55 -270 Z", hair)
    b += path("M-56 -268 Q-76 -306 -50 -322 Q-52 -294 -42 -284 Z", hair) + path("M56 -268 Q76 -306 50 -322 Q52 -294 42 -284 Z", hair)
    b += face(0, -286, 48, mood) + circ(0, -272, 10, "#f08074") + path("M-24 -258 Q-10 -266 0 -256 Q10 -266 24 -258", "none", hair, 11)
    b += "".join(circ(i, j, 2.6, "#c98a5a") for i, j in ((-30, -276), (-22, -268), (-34, -264), (30, -276), (22, -268), (34, -264)))
    if cap:
        b += path("M-56 -308 Q-62 -362 0 -358 Q62 -362 56 -308 Q0 -326 -56 -308 Z", "#586078") + path("M-52 -310 Q0 -326 52 -310 Q44 -296 0 -306 Q-44 -296 -52 -310 Z", "#3c4256") + rect(14, -352, 18, 16, "#8a7a5a", 4)
    else:
        b += ell(-14, -318, 16, 7, "#fff", 'opacity=".55"')
    return g(b + hold, x, y, s, flip, rot)


MHAIR = "#e2a64a"


def _curls():
    return "".join(circ(i, j, k, MHAIR) for i, j, k in ((-48, -296, 22), (-56, -266, 19), (-54, -238, 17), (48, -296, 22), (56, -266, 19), (54, -238, 17), (-28, -322, 24), (4, -330, 26), (34, -318, 23)))


def _mhead(mood):
    b = circ(0, -278, 52, SKIN) + _curls()
    b += path("M-44 -294 Q-20 -322 8 -312 Q30 -304 44 -290 Q30 -330 0 -330 Q-34 -328 -44 -294 Z", MHAIR)
    return b + face(0, -276, 46, mood)


def mikhail(x, y, s=1.0, wear="shirt", mood="smile", lh=(-84, -108), rh=(84, -108), flip=1, hold="", rot=0, apron=False):
    """The young man: long fair curls, a gentle face. wear: kaftan (Semyon's, with the felt boots) | shirt (Semyon's old shirt and trousers) | white (the angel)."""
    if wear == "white":
        col = "#fdfaf0"
        b = ell(-22, -4, 24, 11, SKIN) + ell(22, -4, 24, 11, SKIN) + path("M-48 -232 Q-70 -110 -96 -12 Q0 8 96 -12 Q70 -110 48 -232 Z", col, "#e8d8a8", 4) + path("M-64 -134 Q0 -116 64 -134", "none", GOLD, 13)
    elif wear == "kaftan":
        col = KAFTAN
        b = rect(-44, -96, 36, 86, FELT, 14) + rect(8, -96, 36, 86, FELT, 14) + ell(-28, -9, 34, 15, FELT) + ell(28, -9, 34, 15, FELT)
        b += path("M-50 -232 Q-80 -150 -82 -70 Q0 -54 82 -70 Q80 -150 50 -232 Z", col) + path("M8 -228 L-6 -66", "none", KAFTAND, 8) + path("M-68 -136 Q0 -120 68 -136", "none", "#c0503c", 18)
    else:
        col = "#dce8e4"
        b = _legs("#6a7a94", "#e8c0a0", 112) + path("M-46 -232 Q-66 -160 -64 -92 Q0 -80 64 -92 Q66 -160 46 -232 Z", col) + path("M-60 -128 Q0 -114 60 -128", "none", "#b86a50", 11) + path("M0 -230 V-190", "none", "#b8c8c4", 6)
        if apron:
            b += path("M-36 -170 L36 -170 L48 -62 Q0 -50 -48 -62 Z", "#9a6a46") + path("M-36 -170 L-20 -228 M36 -170 L20 -228", "none", "#9a6a46", 9)
    b += arm(-44, -212, lh[0], lh[1], col, 30) + arm(44, -212, rh[0], rh[1], col, 30)
    return g(b + _mhead(mood) + hold, x, y, s, flip, rot)


def huddle(x, y, s=1.0, mood="shut", flip=1, tint=False):
    """The young man sitting curled up in the cold, knees drawn to his chest, arms round them (looking right)."""
    skin = "#ffe4d2" if tint else SKIN
    b = path("M-66 -16 Q-96 -120 -34 -170 L10 -150 Q-8 -70 -16 -14 Z", skin)                     # back
    b += g(_mhead(mood), -2, 66, 1.0, rot=0)
    b += path("M-30 -22 L48 -128 L86 -16", "none", "#f6cdae", 42) + ell(98, -10, 30, 14, "#f6cdae")   # far leg
    b += path("M-40 -22 L30 -140 L66 -14", "none", skin, 46) + ell(78, -9, 32, 15, skin)           # near leg
    b += path("M-44 -160 Q-4 -82 54 -104", "none", skin, 28) + circ(54, -104, 17, skin)
    b += ell(-34, -14, 48, 24, "#f2ead8")                                                           # a drift of snow-white round him
    return g(b, x, y, s, flip)


def matryona(x, y, s=1.0, mood="smile", lh=(-80, -110), rh=(80, -110), flip=1, hold="", scarf="#c8505a", rot=0):
    """Semyon's wife: thin, a red kerchief, a blue sarafan and a white apron."""
    dress, blouse = "#5a74a8", "#f4ead8"
    b = ell(-22, -6, 26, 12, "#4a3020") + ell(22, -6, 26, 12, "#4a3020")
    b += path("M-34 -228 Q-60 -110 -80 -14 Q0 2 80 -14 Q60 -110 34 -228 Z", dress) + path("M-26 -170 L26 -170 L44 -40 Q0 -28 -44 -40 Z", "#fffaf0") + path("M-30 -172 H30", "none", "#c8505a", 9)
    b += arm(-34, -212, lh[0], lh[1], blouse, 26) + arm(34, -212, rh[0], rh[1], blouse, 26)
    b += path("M-34 -228 Q0 -210 34 -228", "none", blouse, 16) + circ(0, -272, 48, SKIN)
    b += path("M-46 -282 Q-20 -318 0 -304 Q20 -318 46 -282 Q40 -330 0 -328 Q-40 -330 -46 -282 Z", "#8a5230") + face(0, -268, 44, mood)
    b += path("M-52 -278 Q-66 -344 0 -340 Q66 -344 52 -278 Q30 -316 0 -314 Q-30 -316 -52 -278 Z", scarf) + path("M44 -300 l34 18 l-24 6 l18 24 l-34 -18 Z", scarf)
    b += "".join(circ(i, j, 4, "#fff") for i, j in ((-34, -316), (-10, -328), (18, -326), (38, -312)))
    return g(b + hold, x, y, s, flip, rot)


def child(x, y, s=1.0, shirt="#d8685a", hair="#c9862f", girl=False, mood="smile", lh=(-62, -78), rh=(62, -78), flip=1, shawl=None, coat=False, lame=False, rot=0):
    """A child about 270 units tall at s=1. shawl: a flowered woollen kerchief (the twins), coat: a little fur coat."""
    b = ell(-24, -6, 26, 12, "#5a3828") + (ell(34, -8, 24, 12, "#5a3828", 'transform="rotate(-24 34 -8)"') if lame else ell(24, -6, 26, 12, "#5a3828"))
    b += rect(-34, -64, 26, 58, "#5a6a8a", 11) + (path("M20 -60 Q10 -34 30 -12", "none", "#5a6a8a", 26) if lame else rect(8, -64, 26, 58, "#5a6a8a", 11))
    if girl:
        b += path("M-34 -160 Q-52 -100 -68 -46 Q0 -32 68 -46 Q52 -100 34 -160 Z", shirt)
    else:
        b += path("M-38 -160 Q-56 -100 -52 -58 Q0 -46 52 -58 Q56 -100 38 -160 Z", shirt) + path("M-50 -88 H50", "none", "#8a4a34", 11)
    if coat:
        b += path("M-52 -62 Q0 -48 52 -62 M0 -156 V-56", "none", "#fff0d8", 13)
    b += arm(-32, -146, lh[0], lh[1], shirt, 24) + arm(32, -146, rh[0], rh[1], shirt, 24)
    b += circ(0, -206, 54, SKIN) + path("M-56 -200 Q-60 -268 0 -264 Q60 -268 56 -200 Q36 -236 4 -232 Q-28 -242 -56 -200 Z", hair)
    b += face(0, -200, 50, mood) + circ(-30, -188, 12, ROSE, 'opacity=".55"') + circ(30, -188, 12, ROSE, 'opacity=".55"')
    if shawl:
        b += path("M-60 -186 Q-76 -276 0 -272 Q76 -276 60 -186 Q50 -248 0 -250 Q-50 -248 -60 -186 Z", shawl) + path("M-46 -166 Q0 -138 46 -166 Q26 -150 14 -120 L0 -146 L-14 -120 Q-26 -150 -46 -166 Z", shawl)
        b += "".join("".join(circ(i + 6 * math.cos(a), j + 6 * math.sin(a), 4.5, "#fff6c0") for a in (0, 1.57, 3.14, 4.71)) + circ(i, j, 3, "#e8506a") for i, j in ((-42, -240), (0, -262), (42, -240)))
    return g(b, x, y, s, flip, rot)


def gentleman(x, y, s=1.0, mood="proud", lh=(-150, -120), rh=(150, -120), flip=1, coat=True, hat=True, hold="", rot=0):
    """The big, round, red-faced gentleman (comic, not frightening)."""
    c = "#6a4a3a" if coat else "#4a6a5a"
    b = rect(-76, -120, 58, 112, "#3c3850", 24) + rect(18, -120, 58, 112, "#3c3850", 24) + ell(-52, -8, 48, 18, "#2c2430") + ell(52, -8, 48, 18, "#2c2430")
    b += path("M-80 -268 Q-166 -180 -140 -66 Q0 -34 140 -66 Q166 -180 80 -268 Z", c)
    if coat:
        b += path("M-46 -270 Q-34 -170 -6 -60 M46 -270 Q34 -170 6 -60", "none", "#d8b48a", 30)
    else:
        b += path("M-34 -266 L0 -170 L34 -266 Z", "#fffaf0") + "".join(circ(0, j, 8, GOLD) for j in (-150, -120, -90)) + path("M-60 -140 Q0 -110 60 -140", "none", GOLD, 6)
    b += arm(-86, -238, lh[0], lh[1], c, 46) + arm(86, -238, rh[0], rh[1], c, 46)
    b += ell(0, -270, 66, 28, "#f4a890") + circ(0, -322, 66, "#ffbfa0") + circ(-40, -306, 20, "#f08074", 'opacity=".65"') + circ(40, -306, 20, "#f08074", 'opacity=".65"')
    b += face(0, -326, 54, mood) + path("M-34 -296 Q-14 -312 0 -298 Q14 -312 34 -296", "none", "#5a3a2a", 13)
    if hat:
        b += path("M-70 -356 Q-76 -426 0 -424 Q76 -426 70 -356 Q0 -374 -70 -356 Z", "#8a6a52") + ell(0, -362, 74, 16, "#d8b48a")
    else:
        b += path("M-64 -336 Q-68 -388 0 -386 Q68 -388 64 -336 Q40 -368 0 -366 Q-40 -368 -64 -336 Z", "#5a3a2a")
    return g(b + hold, x, y, s, flip, rot)


def lad(x, y, s=1.0, mood="smile", lh=(-76, -100), rh=(76, -100), flip=1, hold=""):
    """The gentleman's young servant: red sash, round fur cap."""
    c = "#3f7a78"
    b = _legs("#3c3850", "#2c2430", 112) + path("M-46 -232 Q-70 -140 -74 -70 Q0 -56 74 -70 Q70 -140 46 -232 Z", c) + path("M-64 -136 Q0 -120 64 -136", "none", "#d8584a", 18)
    b += arm(-42, -212, lh[0], lh[1], c, 28) + arm(42, -212, rh[0], rh[1], c, 28) + circ(0, -276, 50, SKIN) + path("M-52 -270 Q-54 -330 0 -326 Q54 -330 52 -270 Q30 -304 0 -300 Q-30 -304 -52 -270 Z", "#8a5a34")
    b += face(0, -270, 45, mood) + path("M-52 -302 Q-56 -356 0 -354 Q56 -356 52 -302 Q0 -318 -52 -302 Z", "#5a4638") + ell(0, -308, 56, 11, "#8a7058")
    return g(b + hold, x, y, s, flip)


def marya(x, y, s=1.0, mood="smile", lh=(-82, -108), rh=(82, -108), flip=1, hold="", shawl=True, rot=0):
    """The woman with the twins: a merchant's-mill wife, neat plum coat and a green flowered shawl."""
    c = "#8a527a"
    b = ell(-24, -6, 28, 12, "#4a3020") + ell(24, -6, 28, 12, "#4a3020") + path("M-42 -230 Q-76 -110 -94 -14 Q0 4 94 -14 Q76 -110 42 -230 Z", c) + path("M-90 -34 Q0 -16 90 -34", "none", "#f0e0c8", 14)
    b += arm(-40, -212, lh[0], lh[1], c, 30) + arm(40, -212, rh[0], rh[1], c, 30)
    b += circ(0, -274, 52, SKIN) + path("M-50 -280 Q-22 -322 0 -306 Q22 -322 50 -280 Q44 -334 0 -332 Q-44 -334 -50 -280 Z", "#6a4030") + face(0, -270, 47, mood)
    if shawl:
        b += path("M-58 -262 Q-76 -350 0 -346 Q76 -350 58 -262 Q40 -318 0 -318 Q-40 -318 -58 -262 Z", "#3f8a6a") + path("M-54 -238 Q0 -206 54 -238 L40 -196 Q20 -214 0 -190 Q-20 -214 -40 -196 Z", "#3f8a6a")
        b += "".join(circ(i, j, 5, "#ffd36b") for i, j in ((-38, -320), (-8, -334), (24, -330), (46, -306), (-22, -210), (22, -210)))
    return g(b + hold, x, y, s, flip, rot)


def baby(x, y, s=1.0, col="#f4c8c0", rot=0, mood="shut"):
    b = path("M-26 -14 Q-40 40 0 66 Q40 40 26 -14 Z", col) + path("M-28 16 Q0 32 28 16", "none", "#fff", 6) + circ(0, -22, 28, SKIN) + face(0, -20, 26, mood) + path("M-30 -22 Q-32 -58 0 -56 Q32 -58 30 -22 Q18 -44 0 -44 Q-18 -44 -30 -22 Z", "#fff")
    return g(b, x, y, s, rot=rot)


def wings(x, y, s=1.0, op=1.0, col="#fffdf4", edge="#e8d49a", spread=1.0):
    """A pair of soft wings joined at (x, y)."""
    one = path("M0 0 Q60 -190 250 -210 Q232 -176 238 -150 Q206 -140 210 -108 Q176 -104 178 -70 Q142 -68 142 -36 Q96 -30 92 -2 Q50 6 0 30 Z", col, edge, 5)
    one += path("M30 -20 Q90 -130 190 -170 M48 -8 Q100 -84 168 -112", "none", edge, 5)
    return f'<g opacity="{op}">' + g(f'<g transform="scale({spread} 1)">{one}</g><g transform="scale({-spread} 1)">{one}</g>', x, y, s) + "</g>"


def feather(x, y, s=1.0, rot=0, col="#fffdf4"):
    return g(path("M0 -44 Q24 -14 4 40 Q-22 4 0 -44 Z", col, "#e8d49a", 3) + path("M0 -40 Q8 0 2 52", "none", "#d8c080", 3), x, y, s, rot=rot)


def angel(x, y, s=1.0, mood="smile", lh=(-84, -118), rh=(84, -118), flip=1, spread=1.0, halo=True, hold="", rot=0):
    b = (glow(0, -250, 280, .85) if halo else "") + wings(0, -196, 1.0, spread=spread)
    b += mikhail(0, 0, 1.0, "white", mood, lh, rh)
    return g(b + hold, x, y, s, flip, rot)


# ------------------------------------------------------------------ things and places
def stick(x, y, s=1.0, rot=0):
    return g(path("M0 0 Q8 100 -4 210", "none", "#7a5234", 14) + path("M2 40 l16 -14", "none", "#7a5234", 8), x, y, s, rot=rot)


def boot(x, y, s=1.0, col="#6a3a28", flip=1):
    """A tall gentleman's boot standing on its sole."""
    b = path("M-30 -150 L30 -150 L28 -44 Q70 -40 78 -14 Q78 0 60 0 L-30 0 Z", col) + rect(-32, -8, 112, 14, "#2c2028", 6) + rect(-32, -160, 64, 18, "#8a5a40", 7)
    return g(b, x, y, s, flip)


def slipper(x, y, s=1.0, flip=1, col="#a86a44"):
    """A soft slipper without a hard sole."""
    b = path("M-60 -4 Q-70 -44 -30 -42 Q-6 -42 6 -26 Q58 -30 66 -8 Q66 6 40 8 L-40 8 Q-60 8 -60 -4 Z", col) + ell(-32, -36, 24, 9, "#6a3a28") + path("M2 -22 Q24 -16 34 -4", "none", "#fff0d8", 4, 'stroke-dasharray="6 7"')
    return g(b, x, y, s, flip)


def leather(x, y, w=260, h=130, col="#a86a44"):
    return path(f"M{x-w/2} {y} Q{x-w*.4} {y-h*.5} {x-w*.12} {y-h*.34} Q{x+w*.2} {y-h*.7} {x+w/2} {y-h*.3} Q{x+w*.38} {y} {x+w*.46} {y+h*.24} Q{x} {y+h*.4} {x-w*.46} {y+h*.22} Z", col, "#8a4a30", 5)


def bread(x, y, s=1.0):
    return g(path("M-70 0 Q-72 -66 0 -66 Q72 -66 70 0 Z", "#a8662c") + path("M-60 -6 Q-60 -52 0 -54 Q60 -52 60 -6 Z", "#c8843c") + path("M36 -60 L72 0 L36 0 Z", "#f4dcaa") + path("M-34 -44 q10 -12 22 -4 M-4 -50 q10 -12 22 -2", "none", "#a8662c", 6), x, y, s)


def bowl(x, y, s=1.0, steam=True):
    b = path("M-70 -34 Q-60 14 0 14 Q60 14 70 -34 Z", "#c86a3c") + ell(0, -34, 70, 14, "#e8c080") + path("M-62 -14 H62", "none", "#ffe0a0", 7)
    if steam:
        b += path("M-24 -52 q-16 -22 0 -40 q16 -18 0 -38 M20 -52 q-16 -22 0 -40 q16 -18 0 -38", "none", "#fff", 7, 'opacity=".7"')
    return g(b, x, y, s)


def table(x, y, w=560, h=190):
    """A plank table; (x, y) is the middle of the floor under it. The top is at y-h."""
    return rect(x - w / 2 + 40, y - h, 34, h, "#8a5a34", 9) + rect(x + w / 2 - 74, y - h, 34, h, "#8a5a34", 9) + rect(x - w / 2, y - h - 12, w, 40, "#c08a52", 12) + path(f"M{x-w/2+20} {y-h+6} h{w-40}", "none", "#a8744a", 5)


def bench(x, y, w=460, h=110):
    return rect(x - w / 2 + 24, y - h, 30, h, "#7a4c2c", 8) + rect(x + w / 2 - 54, y - h, 30, h, "#7a4c2c", 8) + rect(x - w / 2, y - h - 8, w, 32, "#b07c48", 10)


def stool(x, y, s=1.0):
    return g(path("M-40 -76 L-52 0 M40 -76 L52 0", "none", "#7a4c2c", 18) + rect(-66, -96, 132, 28, "#b07c48", 10), x, y, s)


def logwall(y=660, col="#c89260", dark="#a8744a", floor="#9c6c46", boards="#855a38"):
    b = rect(0, 0, 1600, y, col)
    for j in range(0, int(y), 82):
        b += path(f"M0 {j+78} H1600", "none", dark, 9) + path(f"M{(j*7)%500+90} {j+36} q60 -8 130 2 M{(j*11)%700+760} {j+48} q50 8 110 -2", "none", dark, 4)
    b += rect(0, y, 1600, 900 - y, floor) + "".join(path(f"M0 {y+i} H1600", "none", boards, 5) for i in range(56, 900 - int(y), 66))
    return b


def stove(x, y, s=1.0, fire=True):
    """The big whitewashed stove with a sleeping place on top; (x, y) is the bottom left corner."""
    w = "#f6efe2"
    b = rect(0, -430, 330, 430, w, 22) + rect(-20, -450, 370, 40, "#e8dcc8", 12) + rect(220, -700, 90, 270, w, 8) + rect(0, -130, 330, 14, "#e0d2bc")
    b += path("M70 -170 V-262 Q70 -330 165 -330 Q260 -330 260 -262 V-170 Z", "#4a2c28")
    if fire:
        b += glow(165, -200, 130, .9) + path("M110 -176 Q106 -240 140 -250 Q138 -222 158 -218 Q150 -272 186 -290 Q180 -246 206 -232 Q232 -214 218 -176 Z", "#ff9a3c") + path("M140 -176 Q138 -214 166 -230 Q196 -210 190 -176 Z", "#ffd36b")
    b += "".join(rect(i, -80, 46, 30, "#c8687a", 5) + circ(i + 23, -65, 8, "#ffd36b") for i in (46, 142, 238))
    return g(b, x, y, s)


def polati(x, y, w=620):
    """The sleeping shelf under the ceiling (its front edge at y)."""
    return rect(x, y, w, 40, "#8a5a34", 8) + path(f"M{x+30} {y} V0 M{x+w-30} {y} V0", "none", "#8a5a34", 18)


def pot(x, y, s=1.0):
    return g(path("M-50 -70 Q-72 -24 -38 0 L38 0 Q72 -24 50 -70 Z", "#4c4658") + ell(0, -70, 54, 12, "#6a6478"), x, y, s)


def rushlight(x, y, s=1.0):
    return candle(x, y, s, "#a8744a")


def izba(x, y, s=1.0, wall="#b57e50", lit=True, snow=False):
    """A log hut with a steep roof; (x, y) is the middle of its foot."""
    b = rect(-170, -230, 340, 230, wall, 8) + "".join(path(f"M-170 {-j} H170", "none", "#8a5a38", 6) for j in range(38, 230, 38))
    b += rect(70, -400, 40, 100, "#a8584a", 6) + path("M-200 -214 L0 -390 L200 -214 Z", "#f6f9ff" if snow else "#8a6a5a") + path("M-200 -214 L0 -390 L200 -214", "none", "#fff" if snow else "#6a4a3e", 24)
    for wx in (-110, 40):
        b += rect(wx - 12, -168, 94, 100, "#7ab0c0", 8) + rect(wx, -156, 70, 76, "#ffd878" if lit else "#5a6a90", 4) + path(f"M{wx+35} -156 v76 M{wx} -118 h70", "none", "#f4ead8", 6)
    return g(b, x, y, s)


def fence(x, y, n=8, snow=False):
    b = path(f"M{x-10} {y-60} H{x+n*52}", "none", "#9a6a46", 14)
    b += "".join(rect(x + i * 52, y - 104, 20, 104, "#b07c52", 8) + (ell(x + i * 52 + 10, y - 104, 14, 7, "#fff") if snow else "") for i in range(n))
    return b


def tree(x, y, s=1.0, leaves="#e8a040", snow=False):
    """An autumn birch; snow=True: bare, with snow."""
    b = path("M-12 0 L-8 -250 L10 -250 L16 0 Z", "#f0ece4") + "".join(path(f"M{-9 + (i % 2) * 8} {-30 - i*34} h14", "none", "#5a5058", 7) for i in range(7))
    b += path("M0 -190 L-66 -280 M2 -210 L62 -300 M0 -250 L-10 -350", "none", "#d8d0c8", 12)
    if snow:
        b += "".join(ell(i, j, 34, 12, "#fff") for i, j in ((-62, -282), (60, -302), (-10, -354)))
    else:
        r = R(int(x * 3 + y))
        b += "".join(circ(r.uniform(-90, 90), r.uniform(-390, -240), r.uniform(26, 46), r.choice((leaves, "#f0c050", "#d8783c") if leaves == "#e8a040" else (leaves, "#c0e088", "#90c060") if leaves != "#f0a8b8" else (leaves, "#ffc8d4", "#fff0f4")), 'opacity=".93"') for _ in range(20))
    return g(b, x, y, s)


def fir(x, y, s=1.0, col="#4c7a6a", snow=True):
    b = rect(-12, -40, 24, 40, "#7a5234") + "".join(path(f"M0 {-h-130} L{w} {-h} Q0 {-h+22} {-w} {-h} Z", col) for h, w in ((30, 96), (100, 78), (164, 60)))
    if snow:
        b += "".join(path(f"M0 {-h-130} L{w*.5:.0f} {-h-66} Q0 {-h-84} {-w*.5:.0f} {-h-66} Z", "#fff") for h, w in ((30, 96), (100, 78), (164, 60)))
    return g(b, x, y, s)


def chapel(x, y, s=1.0, snow=False):
    """A little white roadside chapel with a blue dome; (x, y) is the middle of its foot."""
    b = rect(-140, -330, 280, 330, "#f2ead8", 10) + rect(-150, -30, 300, 30, "#c8bca8", 6)
    b += path("M-170 -318 L0 -450 L170 -318 Z", "#7a5a52") + path("M-170 -318 L0 -450 L170 -318", "none", "#f8fbff" if snow else "#5f443e", 20)
    b += rect(-42, -490, 84, 78, "#f2ead8", 8) + path("M-52 -486 Q-70 -556 0 -584 Q70 -556 52 -486 Z", "#5a7ab8") + path("M0 -584 V-650 M-22 -628 H22", "none", GOLD, 10)
    b += path("M-46 -30 V-170 Q-46 -218 0 -218 Q46 -218 46 -170 V-30 Z", "#8a5a38", "#6a4228", 6) + rect(12, -112, 22, 28, "#3c3440", 6)
    b += circ(0, -270, 26, "#5a7ab8") + path("M0 -296 V-244 M-26 -270 H26", "none", "#f2ead8", 6)
    return g(b, x, y, s)


def hills(y=600, col="#c8a868", col2="#b89050"):
    return path(f"M0 {y} Q300 {y-90} 640 {y-20} T1180 {y-40} T1600 {y-30} V900 H0 Z", col) + path(f"M0 {y+60} Q420 {y} 900 {y+60} T1600 {y+40} V900 H0 Z", col2)


def road(y=640, col="#c9a880", frost=True, seed=2):
    """A country road running across the picture, with frozen lumps."""
    b = path(f"M0 {y+110} Q500 {y+60} 900 {y+110} T1600 {y+90} V900 H0 Z", col)
    r = R(seed)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(y + 150, 890), r.uniform(10, 30), r.uniform(6, 13), "#eef2fa" if frost and i % 3 == 0 else "#a88a68") for i in range(60))
    return b


def sleigh_box(x, y, s=1.0, flip=1):
    """A covered winter sleigh (vozok); (x, y) is the middle of its runners."""
    b = path("M-190 -6 H150 Q230 -10 226 -80", "none", "#4a3040", 18) + path("M-130 -6 V-60 M110 -6 V-60", "none", "#4a3040", 14)
    b += path("M-170 -60 V-250 Q-170 -300 -110 -300 H80 Q140 -300 150 -240 L170 -60 Z", "#8a3a4a") + path("M-178 -270 Q-20 -330 160 -258", "none", "#fff", 18)
    b += rect(-80, -250, 140, 190, "#a84a56", 20) + rect(-52, -224, 84, 70, "#ffd878", 12) + circ(38, -140, 9, GOLD) + path("M-172 -96 H170", "none", GOLD, 8)
    return g(b, x, y, s, flip)


def horse(x, y, s=1.0, col="#b87a48", mane="#6a4028", flip=1):
    """A friendly horse looking right."""
    b = path("M-130 -190 q-70 20 -60 110", "none", mane, 32)
    b += "".join(rect(i, -110, 34, 108, col, 14) + ell(i + 17, -6, 24, 11, "#4a3020") for i in (-110, 60))
    b += ell(-20, -150, 130, 74, col) + "".join(rect(i, -110, 34, 108, col, 14) + ell(i + 17, -6, 24, 11, "#4a3020") for i in (-70, 96))
    b += path("M50 -190 L112 -310 L168 -276 L110 -130 Z", col) + path("M60 -196 Q74 -300 130 -320", "none", mane, 30)
    b += ell(160, -296, 56, 40, col, 'transform="rotate(30 160 -296)"') + ell(192, -276, 30, 26, "#e8c8a8") + circ(198, -280, 5, INK) + path("M112 -318 L106 -372 L142 -330 Z", col)
    b += circ(152, -308, 10, INK) + circ(155, -311, 3.5, "#fff")
    return g(b, x, y, s, flip)


def bell(x, y, s=1.0):
    return g(path("M-20 14 Q-20 -22 0 -24 Q20 -22 20 14 Z", "#f0c040", "#b88820", 4) + circ(0, 18, 7, "#b88820"), x, y, s)
