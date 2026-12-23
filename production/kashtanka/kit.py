"""Drawing kit for "Kashtanka": a soft, rounded picture-book style (basic shapes after the kit of The Black Hen).
Figures stand with their feet at (x, y); at s=1 a grown-up is about 340 units tall and the dog about 220."""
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

# ------------------------------------------------------------------ Kashtanka
FOX, FOXD, CREAM = "#e38a3c", "#b9622a", "#ffeccf"


def _doghead(mood="smile"):
    """Head centred at (0,0), looking right, fox-like."""
    ear_back = path("M-50 -22 Q-72 -104 -40 -118 Q-8 -96 -6 -48 Z", FOXD)
    b = ear_back + circ(0, 0, 58, FOX)
    b += path("M20 -22 Q70 -6 112 10 Q122 20 108 30 Q70 56 20 50 Z", FOX)
    b += path("M-22 22 Q30 60 108 28 Q70 58 24 56 Q-10 54 -22 22 Z", CREAM) + ell(34, 34, 46, 22, CREAM)
    b += ell(113, 13, 13, 11, INK) + circ(117, 9, 3.5, "#fff")
    b += path("M4 -44 Q4 -120 40 -128 Q66 -96 52 -34 Z", FOX) + path("M17 -52 Q18 -100 38 -108 Q52 -86 43 -46 Z", "#ffc9a8")
    if mood in ("sleep", "shut"):
        b += path("M8 -10 q12 12 26 0", "none", INK, 5.5)
    else:
        b += ell(22, -10, 10, 12, INK) + circ(25, -15, 4, "#fff")
        if mood == "sad":
            b += path("M2 -28 Q18 -38 38 -36", "none", FOXD, 6)
        if mood == "cry":
            b += path("M2 -28 Q18 -38 38 -36", "none", FOXD, 6) + ell(14, 14, 5, 9, "#8fd0ff")
    if mood in ("bark", "howl"):
        b += path("M56 38 Q86 40 104 32 Q92 72 66 66 Q54 54 56 38 Z", "#a8444a") + ell(76, 60, 12, 7, ROSE)
    elif mood == "happy":
        b += path("M56 38 Q80 48 100 34", "none", INK, 5) + path("M68 44 Q74 68 88 56 Q90 46 86 42 Z", ROSE)
    elif mood in ("sad", "cry"):
        b += path("M62 46 Q78 34 98 42", "none", INK, 5)
    else:
        b += path("M58 36 Q78 48 102 32", "none", INK, 5)
    b += circ(-4, 22, 11, ROSE, 'opacity=".45"')
    return b


def kash(x, y, s=1.0, pose="stand", mood="smile", flip=1, tail="up", rot=0):
    """The ginger dachshund-mongrel. pose: stand | run | sit | lie | sleep | beg."""
    def leg(x0, y0, x1, y1, col=FOX):
        return path(f"M{x0} {y0} L{x1} {y1}", "none", col, 26) + ell(x1 + 8, y1 + 2, 20, 11, CREAM)
    def tl(x0, y0, kind):
        d = {"up": f"M{x0} {y0} q-50 -10 -52 -80", "low": f"M{x0} {y0} q-48 14 -62 54", "wag": f"M{x0} {y0} q-70 6 -78 -66", "flat": f"M{x0} {y0} q-40 36 -96 24"}[kind]
        tip = {"up": (x0 - 52, y0 - 80), "low": (x0 - 62, y0 + 54), "wag": (x0 - 78, y0 - 66), "flat": (x0 - 96, y0 + 24)}[kind]
        return path(d, "none", FOX, 24) + circ(tip[0], tip[1], 14, CREAM)
    b = ""
    if pose in ("stand", "run"):
        if pose == "run":
            b += tl(-84, -86, "wag") + leg(-60, -64, -112, -18, FOXD) + leg(64, -64, 116, -24, FOXD)
        else:
            b += tl(-84, -86, tail) + leg(-46, -60, -46, -8, FOXD) + leg(80, -60, 82, -8, FOXD)
        b += ell(0, -78, 100, 48, FOX) + path("M-60 -46 Q10 -22 82 -52 Q60 -36 10 -32 Q-34 -32 -60 -46 Z", CREAM)
        b += path("M56 -96 L96 -148 L128 -118 L88 -56 Z", FOX) + ell(86, -74, 22, 30, CREAM)
        if pose == "run":
            b += leg(-74, -62, -104, -4) + leg(52, -62, 100, -6)
        else:
            b += leg(-74, -60, -78, -8) + leg(52, -60, 52, -8)
        head = g(_doghead(mood), 112, -150 if mood != "howl" else -158, rot=-34 if mood == "howl" else (14 if mood in ("sad", "cry") else 0))
        b += head
    elif pose == "sit":
        b += tl(-52, -22, "flat") + ell(-30, -52, 56, 52, FOX)
        b += path("M-62 -50 Q-40 -170 28 -168 Q64 -110 50 -40 Q0 -20 -62 -50 Z", FOX) + ell(32, -96, 24, 54, CREAM)
        b += path("M20 -80 L22 -8", "none", FOXD, 24) + path("M50 -86 L56 -8", "none", FOX, 26) + ell(30, -6, 20, 11, CREAM) + ell(66, -6, 20, 11, CREAM) + ell(-34, -8, 34, 14, CREAM)
        b += g(_doghead(mood), 32, -190, rot=-34 if mood == "howl" else (16 if mood in ("sad", "cry") else 0))
    elif pose == "lie":
        b += tl(-96, -34, "flat") + ell(-14, -44, 104, 42, FOX) + ell(-62, -40, 46, 38, FOXD) + ell(-34, -8, 40, 14, CREAM)
        b += path("M40 -20 L128 -8", "none", FOX, 26) + ell(138, -8, 20, 12, CREAM) + ell(64, -42, 30, 34, CREAM)
        b += g(_doghead(mood), 82, -96, rot=-30 if mood == "howl" else (18 if mood in ("sad", "cry") else 0))
    elif pose == "sleep":
        b += ell(-6, -48, 112, 52, FOX) + ell(-56, -44, 52, 42, FOXD)
        b += g(_doghead("sleep"), 66, -46, .92, rot=22)
        b += path("M-108 -42 Q-110 8 -10 -2 Q40 -4 62 -14", "none", FOX, 26) + circ(66, -16, 15, CREAM)
    elif pose == "beg":
        b += tl(-40, -34, "flat") + ell(-18, -34, 40, 24, FOXD) + ell(24, -12, 36, 14, CREAM) + ell(-26, -10, 34, 14, CREAM)
        b += path("M-40 -34 Q-58 -190 6 -218 Q58 -200 46 -90 Q40 -30 -40 -34 Z", FOX) + ell(20, -128, 25, 76, CREAM)
        b += path("M24 -164 q42 8 50 -26", "none", FOXD, 24) + circ(74, -190, 13, CREAM) + path("M28 -138 q44 18 62 -8", "none", FOX, 24) + circ(90, -146, 13, CREAM)
        b += g(_doghead(mood), 6, -254, rot=-14)
    return g(b, x, y, s, flip, rot)


def cat(x, y, s=1.0, mood="calm", flip=1, rot=0):
    """Fyodor Timofeyich, a white tom with a bored face. mood: calm (eyes shut) | open | yawn | hiss | night (green sparks)."""
    fur, line = "#fbf8f2", 'stroke="#c9c0d4" stroke-width="4"'
    b = path("M40 -20 Q116 -14 100 -96", "none", "#c9c0d4", 31) + path("M40 -20 Q116 -14 100 -96", "none", fur, 24)
    b += ell(0, -52, 54, 60, fur, line)
    b += path("M-46 -148 L-52 -202 L-12 -172 Z M46 -148 L52 -202 L12 -172 Z", fur, "#c9c0d4", 4) + path("M-40 -160 L-44 -186 L-22 -170 Z M40 -160 L44 -186 L22 -170 Z", ROSE)
    b += circ(0, -136, 48, fur, line)
    if mood in ("open", "hiss", "night"):
        eye = "#9be36a" if mood == "night" else "#b8d860"
        b += (glow(-18, -142, 30, .5) + glow(18, -142, 30, .5) if mood == "night" else "") + ell(-18, -142, 12, 11, eye) + ell(18, -142, 12, 11, eye) + ell(-18, -142, 4, 9, INK) + ell(18, -142, 4, 9, INK)
    else:
        b += path("M-30 -142 q11 9 22 0 M8 -142 q11 9 22 0", "none", INK, 5) + path("M-32 -150 h24 M8 -150 h24", "none", "#c9c0d4", 5)
    if mood == "yawn":
        b += ell(0, -108, 15, 19, "#b04a5a")
    elif mood == "hiss":
        b += path("M-16 -108 Q0 -126 16 -108 Q0 -100 -16 -108 Z", "#b04a5a")
    else:
        b += path("M-14 -112 q7 -6 14 0 q7 -6 14 0", "none", INK, 4)
    b += path("M-5 -128 h10 l-5 6 Z", "#e86a7a") + path("M-24 -118 l-42 -8 M-24 -110 l-40 8 M24 -118 l42 -8 M24 -110 l40 8", "none", "#b8b0c4", 3)
    b += ell(-22, 2, 19, 12, fur, line) + ell(22, 2, 19, 12, fur, line)
    return g(b, x, y, s, flip, rot)


def gander(x, y, s=1.0, pose="stand", mood="smile", flip=1, rot=0):
    """Ivan Ivanych, a grey gander looking right. pose: stand | talk | hiss | sit | back (lying on his back) | fly."""
    body, wing, beak = "#c7ccd8", "#a4abbd", "#f5a13c"
    feet = path("M-20 -34 V-4 M-20 -4 h-20 M-20 -4 h22 M26 -34 V-4 M26 -4 h-14 M26 -4 h28", "none", beak, 11)
    def head(hx, hy, open_=False, closed=False):
        h = circ(hx, hy, 32, body)
        if open_:
            h += path(f"M{hx+22} {hy-14} L{hx+74} {hy-12} L{hx+30} {hy+4} Z", beak) + path(f"M{hx+24} {hy+8} L{hx+66} {hy+24} L{hx+22} {hy+24} Z", beak)
        else:
            h += path(f"M{hx+22} {hy-12} Q{hx+62} {hy-6} {hx+72} {hy+6} Q{hx+46} {hy+18} {hx+22} {hy+14} Z", beak)
        h += path(f"M{hx-2} {hy-10} q9 8 18 0", "none", INK, 5) if closed else circ(hx + 8, hy - 9, 8, INK) + circ(hx + 11, hy - 12, 3, "#fff")
        return h + ell(hx + 4, hy + 11, 8, 5, ROSE, 'opacity=".6"')
    tail = path("M-62 -96 L-128 -124 L-104 -66 Z", body)
    if pose in ("stand", "talk"):
        b = feet + tail + ell(-8, -78, 80, 54, body) + path("M36 -90 Q66 -140 50 -200", "none", body, 36) + head(54, -208, pose == "talk", mood == "shut")
        b += path("M-60 -96 Q0 -122 40 -86 Q14 -46 -34 -50 Q-34 -62 -50 -62 Q-48 -74 -66 -76 Z", wing)
    elif pose == "hiss":
        b = feet + tail + path("M-40 -100 Q-120 -210 -64 -224 Q-60 -202 -42 -202 Q-36 -222 -14 -212 Q-18 -190 2 -182 Q18 -140 10 -100 Z", wing)
        b += ell(-8, -78, 80, 54, body) + path("M40 -86 Q100 -108 136 -66", "none", body, 36) + head(142, -60, True)
        b += path("M10 -96 Q10 -200 70 -210 Q66 -190 82 -184 Q64 -172 76 -158 Q54 -150 62 -132 Q40 -110 34 -84 Z", wing)
    elif pose == "sit":
        b = tail + ell(-8, -48, 90, 50, body) + path("M36 -62 Q76 -100 58 -148", "none", body, 36) + head(62, -154, mood == "tired", mood == "shut")
        b += path("M-60 -66 Q0 -92 40 -56 Q14 -16 -34 -20 Q-34 -32 -50 -32 Q-48 -44 -66 -46 Z", wing) + (path("M-70 -30 Q-130 -4 -150 -8 Q-110 -44 -60 -52 Z", wing) if mood == "tired" else "")
    elif pose == "back":
        b = path("M-26 -80 L-34 -150 M-34 -150 l-20 -12 M-34 -150 l2 -22 M-34 -150 l22 -12 M22 -80 L26 -150 M26 -150 l-20 -12 M26 -150 l2 -22 M26 -150 l22 -12", "none", beak, 11)
        b += path("M-70 -52 L-136 -26 L-96 -76 Z", body) + ell(-8, -54, 86, 52, body) + path("M54 -40 Q104 -18 130 -34", "none", body, 34) + head(136, -34, False, True)
        b += path("M-50 -30 Q10 -4 40 -44 Q8 -66 -40 -60 Z", wing)
    elif pose == "fly":
        b = tail + path("M-30 -90 Q-110 -230 -40 -250 Q-38 -228 -20 -228 Q-14 -250 8 -240 Q4 -216 22 -208 Q30 -150 10 -94 Z", wing)
        b += path("M-20 -40 q-10 26 -34 30 M22 -40 q-6 28 -28 34", "none", beak, 11) + ell(-8, -78, 82, 52, body)
        b += path("M44 -90 Q96 -118 106 -158", "none", body, 34) + head(110, -166, True)
        b += path("M-6 -90 Q40 -200 100 -214 Q94 -194 106 -188 Q86 -178 94 -164 Q74 -158 78 -142 Q52 -118 36 -76 Z", wing)
    return g(b, x, y, s, flip, rot)


def pig(x, y, s=1.0, flip=1, mood="smile"):
    """Khavronya Ivanovna: a round black pig looking right."""
    c, d, pink = "#4c4558", "#383246", "#f0a0a8"
    b = path("M-150 -130 q-40 -4 -30 -30 q12 -20 22 2 q6 20 -22 14", "none", c, 11)
    b += "".join(rect(i, -62, 36, 62, d, 14) for i in (-100, 36)) + ell(-14, -108, 148, 90, c) + "".join(rect(i, -58, 36, 58, c, 14) for i in (-62, 76))
    b += "".join(rect(i, -14, 36, 14, "#8a7a80", 6) for i in (-62, 76))
    b += circ(106, -138, 68, c) + path("M62 -184 Q50 -250 112 -232 Q112 -204 100 -196 Z M130 -200 Q150 -248 184 -210 Q168 -190 152 -184 Z", c) + path("M72 -196 Q68 -228 98 -222 Z", pink)
    b += ell(168, -124, 34, 40, pink) + ell(160, -124, 7, 11, "#a85a68") + ell(180, -124, 7, 11, "#a85a68")
    b += circ(112, -160, 13, "#fff") + circ(115, -159, 7, INK) + circ(118, -163, 3, "#fff")
    b += path("M112 -92 Q140 -76 160 -90", "none", "#fff", 5) + circ(98, -112, 13, pink, 'opacity=".5"')
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ people
def _legs(col, shoe, h=96):
    return rect(-40, -h, 32, h - 6, col, 13) + rect(8, -h, 32, h - 6, col, 13) + ell(-26, -6, 30, 13, shoe) + ell(26, -6, 30, 13, shoe)


def stranger(x, y, s=1.0, wear="coat", mood="smile", lh=(-100, -100), rh=(100, -100), flip=1, hat=True, hold=""):
    """The clown out of costume: short, stout, plump clean-shaven face. wear: coat (fur coat, top hat) | robe (dressing gown) | vest (jacket)."""
    hair = "#7a5236"
    b = _legs("#55506a", "#2f2a3a", 80)
    if wear == "coat":
        b += path("M-62 -208 Q-112 -130 -104 -44 Q0 -26 104 -44 Q112 -130 62 -208 Z", "#8a5a42")
        b += path("M-26 -206 Q-40 -120 -34 -40 L34 -40 Q40 -120 26 -206 Z", "#f0e4c8") + path("M-24 -170 Q0 -130 24 -170 L18 -66 L-18 -66 Z", "#6a7ab0") + circ(0, -130, 5, GOLD) + circ(0, -104, 5, GOLD)
        b += path("M-40 -214 Q-52 -140 -38 -46 M40 -214 Q52 -140 38 -46", "none", "#c99a70", 22)
        col = "#8a5a42"
    elif wear == "robe":
        b += path("M-62 -208 Q-106 -110 -96 -30 Q0 -12 96 -30 Q106 -110 62 -208 Z", "#6a8fc8")
        b += path("M-28 -208 L0 -140 L28 -208 Z", "#fffaf0") + path("M-34 -210 L4 -132 L34 -210", "none", "#c8486a", 18) + path("M-88 -112 Q0 -88 88 -112", "none", "#c8486a", 20)
        b += path("M20 -100 q16 30 8 56 M24 -102 q36 20 34 48", "none", "#c8486a", 11)
        col = "#6a8fc8"
    else:
        b += path("M-60 -208 Q-92 -140 -84 -66 Q0 -50 84 -66 Q92 -140 60 -208 Z", "#7a9a78")
        b += path("M-28 -208 L0 -130 L28 -208 Z", "#fffaf0") + path("M-8 -190 l8 14 l8 -14 l-3 44 l-10 0 Z", "#c8486a") + circ(0, -112, 6, GOLD) + circ(0, -88, 6, GOLD)
        col = "#7a9a78"
    b += arm(-52, -192, lh[0], lh[1], col, 34) + arm(52, -192, rh[0], rh[1], col, 34)
    b += circ(0, -262, 64, SKIN) + ell(-62, -262, 13, 17, SKIN) + ell(62, -262, 13, 17, SKIN)
    b += path("M-62 -272 Q-62 -334 0 -330 Q62 -334 62 -272 Q40 -306 0 -302 Q-40 -306 -62 -272 Z", hair)
    b += face(0, -256, 58, mood)
    if wear == "coat" and hat:
        b += rect(-46, -396, 92, 84, "#332e42", 10) + rect(-46, -336, 92, 14, "#8a4a5a") + ell(0, -316, 76, 15, "#332e42")
    return g(b + hold, x, y, s, flip)


def clown(x, y, s=1.0, mood="smile", lh=(-110, -130), rh=(110, -130), flip=1, hold="", rot=0):
    """Monsieur George: wide chintz trousers (one leg brown, one yellow) up to the armpits, scalloped collar, tufted wig, green shoes."""
    brown, yellow = "#a8703f", "#ffe48a"
    b = rect(-52, -66, 30, 56, "#5aa8d8", 12) + rect(22, -66, 30, 56, "#e86a7a", 12) + ell(-50, -8, 46, 17, "#4aa86a") + ell(50, -8, 46, 17, "#4aa86a")
    b += path("M0 -230 L-76 -226 Q-136 -140 -96 -48 Q-50 -36 -8 -54 L0 -104 Z", brown) + path("M0 -230 L76 -226 Q136 -140 96 -48 Q50 -36 8 -54 L0 -104 Z", yellow)
    for fx, fy, c in ((-62, -180, "#ffb0a0"), (-86, -112, "#ffe48a"), (-44, -86, "#b8e0a0"), (58, -184, "#e86a7a"), (88, -116, "#6a9fd8"), (46, -92, "#e89ac8"), (-30, -144, "#ffb0a0"), (30, -140, "#e86a7a")):
        b += "".join(circ(fx + 11 * math.cos(a), fy + 11 * math.sin(a), 8, c) for a in (0, 1.26, 2.51, 3.77, 5.03)) + circ(fx, fy, 6, "#fff6c0")
    b += arm(-62, -222, lh[0], lh[1], "#c8486a", 36) + arm(62, -222, rh[0], rh[1], "#c8486a", 36)
    b += path("M-70 -238 Q0 -220 70 -238 L62 -196 Q0 -180 -62 -196 Z", "#c8486a")
    b += path("M-82 -232 l20 30 l18 -22 l20 30 l24 -28 l24 28 l20 -30 l18 22 l20 -30 Q0 -262 -82 -232 Z", "#fffaf0", "#c8b8d8", 4)
    b += circ(0, -298, 62, "#fffdf8", 'stroke="#d8cce0" stroke-width="4"')
    b += path("M-60 -306 Q-96 -372 -78 -396 Q-52 -372 -38 -352 Q-16 -372 -2 -352 Q16 -372 38 -352 Q52 -372 78 -396 Q96 -372 60 -306 Q40 -346 4 -340 L0 -352 L-4 -340 Q-40 -346 -60 -306 Z", "#e8603c")
    b += path("M-38 -330 q16 -16 30 -4 M8 -334 q14 -12 30 4", "none", INK, 6) + face(0, -296, 54, mood) + circ(0, -282, 12, "#e8404a")
    b += path("M-28 -270 q14 -12 28 0 q14 -12 28 0", "none", "#7a4a3a", 7) + circ(-34, -280, 12, "#ff7a7a", 'opacity=".75"') + circ(34, -280, 12, "#ff7a7a", 'opacity=".75"')
    return g(b + hold, x, y, s, flip, rot)


def luka(x, y, s=1.0, mood="smile", lh=(-92, -110), rh=(92, -110), flip=1, hold="", cap=True, rot=0):
    """The joiner: brown beard, red nose, peaked cap, dark coat, apron."""
    hair, coat = "#8a5a34", "#5a7090"
    b = _legs("#4a465a", "#4a3020", 110)
    b += path("M-50 -230 Q-82 -150 -76 -66 Q0 -50 76 -66 Q82 -150 50 -230 Z", coat) + path("M-34 -170 L34 -170 L48 -64 Q0 -52 -48 -64 Z", "#e8d4b0") + path("M-34 -170 L-20 -226 M34 -170 L20 -226", "none", "#e8d4b0", 9)
    b += arm(-48, -212, lh[0], lh[1], coat, 32) + arm(48, -212, rh[0], rh[1], coat, 32)
    b += circ(0, -278, 54, SKIN) + path("M-54 -272 Q-62 -190 0 -184 Q62 -190 54 -272 Q30 -246 0 -248 Q-30 -246 -54 -272 Z", hair)
    b += face(0, -284, 48, mood) + circ(0, -272, 11, "#f08074") + path("M-26 -258 Q-10 -266 0 -256 Q10 -266 26 -258", "none", hair, 11)
    b += path("M-56 -304 Q-60 -362 0 -358 Q60 -362 56 -304 Q0 -322 -56 -304 Z", "#46506a") if cap else path("M-56 -284 Q-58 -346 0 -340 Q58 -346 56 -284 Q30 -318 0 -314 Q-30 -318 -56 -284 Z", hair)
    if cap:
        b += path("M-52 -306 Q0 -322 52 -306 Q44 -290 0 -300 Q-44 -290 -52 -306 Z", "#2f364a")
    return g(b + hold, x, y, s, flip, rot)


def fedya(x, y, s=1.0, mood="smile", lh=(-70, -80), rh=(70, -80), flip=1, cap=False, hold=""):
    """Fedyushka: a chubby rosy boy; cap=True: in his father's cap, too big for him."""
    shirt, hair = "#d8685a", "#c9862f"
    b = _legs("#5a6a8a", "#6a4030", 74)
    b += path("M-40 -164 Q-60 -100 -56 -60 Q0 -48 56 -60 Q60 -100 40 -164 Z", shirt) + rect(-54, -88, 108, 13, "#8a4a34", 6) + path("M-12 -162 V-120", "none", "#fffaf0", 7)
    b += arm(-36, -150, lh[0], lh[1], shirt, 26) + arm(36, -150, rh[0], rh[1], shirt, 26)
    b += circ(0, -212, 58, SKIN) + path("M-60 -208 Q-64 -278 0 -274 Q64 -278 60 -208 Q40 -244 6 -240 Q-30 -250 -60 -208 Z", hair)
    b += face(0, -206, 54, mood) + circ(-34, -194, 13, ROSE, 'opacity=".6"') + circ(34, -194, 13, ROSE, 'opacity=".6"')
    if cap:
        b += path("M-70 -240 Q-74 -310 0 -306 Q74 -310 70 -240 Q0 -262 -70 -240 Z", "#46506a") + path("M-64 -242 Q0 -262 64 -242 Q54 -222 0 -234 Q-54 -222 -64 -242 Z", "#2f364a")
    return g(b + hold, x, y, s, flip)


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


# ------------------------------------------------------------------ things and places
def lamp(x, y, s=1.0, lit=True):
    b = (glow(0, -430, 150, .85) if lit else "") + rect(-12, -400, 24, 400, "#4a5070", 8) + rect(-30, -22, 60, 26, "#4a5070", 8)
    b += path("M-36 -466 L36 -466 L26 -400 L-26 -400 Z", "#ffe9a0" if lit else "#cfe0f0", "#4a5070", 9) + path("M-46 -466 L0 -502 L46 -466 Z", "#4a5070")
    return g(b + ell(0, -502, 30, 9, "#fff"), x, y, s)


def houses(y=620, seed=3, lit=True, cols=("#c98a7a", "#d8b070", "#8aa8b8", "#a890b8", "#b8a088")):
    r, b, x, i = R(seed), "", -40, 0
    while x < 1600:
        w, h = r.randint(230, 330), r.randint(300, 440)
        b += rect(x, y - h, w - 12, h, cols[(i + seed) % len(cols)], 6) + rect(x - 8, y - h - 26, w + 4, 30, "#fff", 14)
        for wy in range(int(y - h + 46), int(y - 150), 110):
            for wx in range(int(x + 34), int(x + w - 80), 90):
                on = lit and r.random() < .6
                b += rect(wx, wy, 50, 68, "#fff0d8", 6) + rect(wx + 6, wy + 6, 38, 56, "#ffd878" if on else "#7a8ab8", 3) + path(f"M{wx+25} {wy+6} v56", "none", "#fff0d8", 4)
        x, i = x + w, i + 1
    return b


def street(y=620, sky=("#7a86bc", "#e8c8c8"), seed=3, lit=True, snow=70):
    """(background, sky colours): houses, a snowy pavement and road."""
    b = houses(y, seed, lit) + rect(0, y, 1600, 900 - y, "#eef2fc") + path(f"M0 {y+130} H1600", "none", "#c8d4ec", 14) + rect(0, y + 150, 1600, 900, "#dbe4f6")
    return b


def snowfall(seed, n=110):
    return snowflakes(seed, n)


def workshop():
    """The joiner's room: plank walls, workbench with tools, shavings, a siskin in its cage."""
    b = room("#e8bc84", "#a8744a", 660, "#dfae74", "#8a5a38") + window(1180, 130, 250, 280, "#cfe8ff", False, True)
    b += rect(90, 150, 520, 20, "#8a5a34", 6)
    b += path("M140 175 v110 l-20 40 h40 l-20 -40", "none", "#8a8a9a", 12) + path("M230 175 h110 l20 60 h-130 Z", "#c8ccd8") + rect(214, 170, 26, 66, "#c9604a", 8) + rect(420, 175, 30, 90, "#c99a30", 10) + rect(395, 260, 80, 34, "#8a8a9a", 8) + rect(520, 172, 40, 70, "#7a9a78", 12)
    cage = ell(0, 60, 70, 14, "#c99a30") + ell(0, 8, 26, 22, "#a8c850") + circ(16, -8, 15, "#a8c850") + circ(20, -11, 4, INK) + path("M28 -8 l16 4 l-16 7 Z", "#e8a030")
    cage += "".join(path(f"M{i} 60 V-20 Q{i} -66 0 -76", "none", "#c99a30", 5) for i in (-66, -34, 34, 66)) + path("M0 -76 V-130", "none", "#c99a30", 5)
    return b + g(cage, 820, 220)


def bench(x, y, w=620):
    top = "#c08a52"
    b = rect(x - w / 2 + 30, y - 250, 44, 250, "#9a683c", 10) + rect(x + w / 2 - 74, y - 250, 44, 250, "#9a683c", 10) + rect(x - w / 2, y - 280, w, 48, top, 12)
    b += rect(x - 200, y - 322, 130, 44, "#d86a4a", 16) + circ(x - 160, y - 328, 16, "#8a4a34") + path(f"M{x+40} {y-282} h180", "none", "#8a8a9a", 16) + rect(x + 190, y - 302, 80, 26, "#8a4a34", 10)
    return b


def shavings(seed, x0, x1, y0, y1, n=60):
    r, b = R(seed), ""
    for _ in range(n):
        x, y, k = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(12, 24)
        b += path(f"M{x:.0f} {y:.0f} q{k:.0f} {-k*1.4:.0f} {k*2:.0f} 0 q{-k*.4:.0f} {k:.0f} {-k:.0f} {k*.3:.0f} q{-k*.2:.0f} {-k*.7:.0f} {k*.4:.0f} {-k*.5:.0f}", "none", r.choice(("#f4d49a", "#ffe6b8", "#e8bc78")), 7)
    return b


def bright_room(wall="#ffe9c8", floor="#c89264"):
    """The stranger's room: bare and bright, an armchair or two, a lamp and a rug."""
    return room(wall, floor, 640, "#ffdfb4", "#b07a4e") + window(160, 130, 260, 300, "#3a4a80", True, True) + ell(800, 780, 520, 100, "#c8687a") + ell(800, 780, 430, 74, "#e8949c") + ell(800, 780, 300, 48, "#f4c0b8")


def armchair(x, y, s=1.0, col="#6a9a80"):
    b = rect(-130, -300, 260, 240, col, 70) + rect(-150, -130, 300, 90, col, 36) + rect(-178, -200, 70, 160, col, 32) + rect(108, -200, 70, 160, col, 32)
    b += rect(-110, -126, 220, 36, "#8ab8a0", 18) + rect(-130, -46, 24, 46, "#7a4a30", 8) + rect(106, -46, 24, 46, "#7a4a30", 8)
    return g(b, x, y, s)


def sofa(x, y, s=1.0, col="#b86a80"):
    b = rect(-300, -300, 600, 190, col, 70) + rect(-300, -160, 600, 90, "#cc8294", 34) + rect(-350, -230, 90, 170, col, 40) + rect(260, -230, 90, 170, col, 40) + rect(-320, -74, 640, 20, "#8a4a5a", 8)
    b += rect(-300, -60, 30, 60, "#7a4a30", 8) + rect(270, -60, 30, 60, "#7a4a30", 8)
    return g(b, x, y, s)


def floor_lamp(x, y, s=1.0):
    b = glow(0, -420, 220, .8) + rect(-8, -400, 16, 400, "#c99a30") + ell(0, -2, 70, 14, "#c99a30") + path("M-80 -380 L-46 -470 H46 L80 -380 Z", "#ffcf7a")
    return g(b, x, y, s)


def mattress(x, y, s=1.0, col="#7aa8c8"):
    b = rect(-190, -46, 380, 58, col, 28) + "".join(path(f"M{i} -40 V8", "none", "#fff", 7, 'opacity=".55"') for i in range(-140, 160, 56))
    return g(b, x, y, s)


def dirty_room(night=False):
    """The little room with the dirty wallpaper."""
    wall, mark, floor, boards = ("#6a6e9c", "#5c608c", "#7a6070", "#654e5c") if night else ("#d8d4a8", "#c4bc8c", "#b88a60", "#9c724c")
    b = rect(0, 0, 1600, 640, wall)
    for i in range(70, 1600, 160):
        for j in range(60, 620, 130):
            b += "".join(circ(i + 14 * math.cos(a), j + 14 * math.sin(a), 10, mark) for a in (0, 1.57, 3.14, 4.71))
    r = R(21)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(80, 600), r.uniform(30, 70), r.uniform(18, 44), "#8a7a50", 'opacity=".16"') for _ in range(14))
    b += path("M1040 0 l-16 70 l30 40 l-20 60", "none", mark, 6)
    b += rect(0, 640, 1600, 260, floor) + "".join(path(f"M0 {640+i} H1600", "none", boards, 4) for i in range(50, 260, 62)) + rect(0, 626, 1600, 22, boards, 4)
    return b


def trough(x, y, s=1.0, food=True):
    b = path("M-120 -60 L120 -60 L96 0 L-96 0 Z", "#a8744a") + ell(0, -60, 120, 18, "#7a5030")
    if food:
        r = R(4)
        b += "".join(circ(r.uniform(-92, 92), r.uniform(-68, -54), 11, "#a8c850") for _ in range(24)) + rect(-30, -82, 46, 22, "#a87a4a", 9) + rect(40, -76, 38, 18, "#8a603c", 8)
    return g(b, x, y, s)


def gallows_p(x, y, s=1.0, bell=True, ring=False, bang=False):
    """The wooden П with a bell and a toy pistol."""
    wood = "#c08a52"
    b = rect(-250, -440, 40, 440, wood, 10) + rect(210, -440, 40, 440, wood, 10) + rect(-290, -470, 580, 44, "#a8744a", 12) + rect(-290, -14, 120, 20, "#a8744a", 8) + rect(170, -14, 120, 20, "#a8744a", 8)
    if bell:
        tilt = -20 if ring else 0
        bb = path("M-96 -426 v30", "none", "#8a5a3a", 8) + path("M-146 -300 Q-140 -390 -96 -396 Q-52 -390 -46 -300 Z", "#f0c040", "#c99a20", 6) + ell(-96, -300, 52, 12, "#c99a20") + circ(-96, -284, 15, "#a87a20")
        b += f'<g transform="rotate({tilt} -96 -426)">{bb}</g>'
        if ring:
            b += path("M-182 -350 q-26 30 -6 62 M-212 -366 q-38 48 -10 96 M-10 -350 q26 30 6 62 M20 -366 q38 48 10 96", "none", "#fff", 10)
    b += path("M80 -426 v64", "none", "#8a5a3a", 8) + rect(60, -368, 100, 32, "#7a7a90", 14) + path("M76 -340 l-18 46 h34 l12 -42 Z", "#a8744a")
    if bang:
        b += glow(200, -352, 110, 1) + star(206, -352, 70, "#ffd84a") + star(206, -352, 40, "#ff8a5a") + "".join(circ(206 + 96 * math.cos(a), -352 + 96 * math.sin(a), 10, c) for a, c in zip((0, .9, 1.9, 2.8, 3.8, 4.7, 5.6), ("#e8506a", "#5aa8e8", "#8ac85a", "#ffd36b", "#b78cff", "#ff8a5a", "#5ac8b8")))
    return g(b, x, y, s)


def hoop(x, y, r=140, front=False):
    """front=True: only the near half, drawn over a jumper."""
    d = f"M{x} {y-r} A{r*.5} {r} 0 0 {1 if front else 0} {x} {y+r}"
    return path(d, "none", "#e8506a", 20) + path(d, "none", "#fff", 20, 'stroke-dasharray="30 34"')


def sugar(x, y):
    return glow(x, y, 54, .9) + rect(x - 20, y - 20, 40, 40, "#fff", 8, 'stroke="#c8d8f0" stroke-width="4"')


def suitcase(x, y, s=1.0, open_=False):
    c, d = "#a8603c", "#7a4228"
    b = ""
    if open_:
        b += path("M-150 -120 L-120 -290 L180 -290 L150 -120 Z", d) + path("M-126 -134 L-102 -270 L156 -270 L132 -134 Z", "#e8949c")
    b += rect(-150, -130, 300, 130, c, 24) + rect(-90, -130, 24, 130, d) + rect(66, -130, 24, 130, d) + circ(-78, -66, 11, GOLD) + circ(78, -66, 11, GOLD)
    if not open_:
        b += path("M-46 -130 q0 -46 46 -46 q46 0 46 46", "none", d, 18)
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


def elephant(x, y, s=1.0, flip=1):
    c, d = "#a8b0c8", "#8e96b0"
    b = "".join(rect(i, -150, 76, 150, d, 26) for i in (-190, 40)) + ell(-40, -230, 220, 150, c) + "".join(rect(i, -150, 76, 150, c, 26) for i in (-120, 96))
    b += circ(160, -300, 112, c) + ell(70, -300, 74, 108, d) + ell(70, -300, 48, 78, "#d8a8b8")
    b += path("M232 -296 Q292 -230 272 -150 Q262 -100 306 -96", "none", c, 56) + path("M196 -226 Q214 -166 262 -170 M244 -228 Q270 -190 314 -190", "none", "#fff8e8", 20)
    b += circ(190, -330, 15, "#fff") + circ(194, -329, 9, INK) + circ(198, -333, 3, "#fff") + circ(172, -276, 18, ROSE, 'opacity=".45"')
    return g(b, x, y, s, flip)


def ring(seed=5, spot=True):
    """The circus ring seen from inside: tiers full of faces, the barrier and the sand."""
    r = R(seed)
    b = rect(0, 0, 1600, 900, "#8a3a5a")
    b += "".join(path(f"M800 -60 L{i} 150 L{i+160} 150 Z", "#f4d8c8" if (i // 160) % 2 else "#d8586a") for i in range(-160, 1700, 160))
    for row, (y, col) in enumerate(((200, "#6a3050"), (330, "#7a3a58"), (460, "#8a4460"))):
        b += rect(0, y + 26, 1600, 104, col)
        for i in range(0, 1600, 104):
            b += head(i + 52 + (row % 2) * 26 - 10, y + 24, .82, r.choice(("#6a4030", "#c9862f", "#3a2a2a", "#d8c8b0")), r.choice(("#7a8ac0", "#c8687a", "#7aa880", "#c9a050", "#9a7ab8")), r.choice(("smile", "open", "smile")), r.choice((None, None, "top", "scarf")))
        b += rect(0, y + 82, 1600, 18, "#e8b850")
    b += rect(0, 560, 1600, 40, "#d8486a") + "".join(rect(i, 560, 80, 40, "#fff0d8") for i in range(40, 1600, 160))
    b += rect(0, 600, 1600, 300, "#e8c078") + ell(800, 800, 760, 190, "#f6d898")
    if spot:
        b += path("M600 0 L260 840 H940 Z", "#fff8d0", extra='opacity=".16"') + path("M1000 0 L660 840 H1340 Z", "#fff8d0", extra='opacity=".16"')
    return b


def bubble(inner, cx=1050, cy=300, rx=420, ry=230, tail=((680, 520), (600, 590))):
    """A thought cloud holding a little picture."""
    col = "#fdf4ff"
    b = ell(cx, cy, rx, ry, col)
    for k in range(14):
        a = k * math.tau / 14
        b += circ(cx + rx * .9 * math.cos(a), cy + ry * .9 * math.sin(a), 70, col)
    b += circ(tail[0][0], tail[0][1], 40, col) + circ(tail[1][0], tail[1][1], 22, col)
    return b + inner
