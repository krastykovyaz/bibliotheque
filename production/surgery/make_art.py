#!/usr/bin/env python3
"""The illustrations of Surgery: art/*.svg (1600x900) and the two covers (3000x3000). A country hospital surgery: the stout feldsher in a
tussore jacket with his cigar, the big old sexton in a brown cassock. Uses the drawing helpers of ../gooseberries/make_art.py. Run in this folder."""
import os, sys, math, importlib.util
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries", "make_art.py")
_s = importlib.util.spec_from_file_location("gb", _p); gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
for _k in dir(gb):
    if not _k.startswith("__"):
        globals()[_k] = getattr(gb, _k)


def shadow(x, y, rx=70, col="#3a2a18"): return ell(x, y + 2, rx, 14, col, op(.3))


def headpos(who, x, y, s, flip=1):
    """Where man() puts the head, in picture coordinates."""
    k = BUILD[who]
    return x + (8 if who == "burkin" else 5) * s * flip, y + (-(k["leg"] + k["torso"]) - HEAD[who] + 4) * s


def room(wall="#b9c2a4", floor="#8a6440", gy=640, dado="#8e9a7c"):
    b = rect(0, 0, W, gy, wall) + rect(0, gy - 190, W, 190, dado) + rect(0, gy - 196, W, 8, "#6d6a52")
    b += rect(0, gy, W, H - gy, floor)
    for k in range(-2, 20):
        b += line(k * 100, gy, k * 130 - 230, H, "#6e4e30", 3, op(.6))
    return b + rect(0, gy - 6, W, 10, "#5a4330")


def window(x, y, w=240, h=300, sky="#cfe0e4", frame="#f1ead6"):
    b = rect(x - 14, y - 14, w + 28, h + 28, frame, 4) + rect(x, y, w, h, sky)
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 9) + line(x, y + h * .4, x + w, y + h * .4, frame, 9)
    return b + rect(x - 24, y + h + 12, w + 48, 16, frame, 3)


def cover_frame(title, author, sub, size, art, bg, ground, light="#ffe2a0", title_fill=None):
    b = vgrad(0, 0, 3000, 3000, bg[0], bg[0], bg[1], ground, ground)
    b += glow(1500, 1900, 1100, light, .6) + rect(0, 2440, 3000, 560, ground) + ell(1500, 2660, 1000, 80, "#2a1c10", op(.22))
    b += art
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    lines = title.split("|")
    for i, l in enumerate(lines):
        t += f'<text x="1500" y="{680 + i * size * 1.02 - (90 if len(lines) > 1 else 0):.0f}" font-size="{size}" font-weight="700" fill="{title_fill or CREAM}">{l}</text>'
    yy = 800 + (len(lines) - 1) * size * 1.02 - (90 if len(lines) > 1 else 0)
    t += rect(1270, yy, 460, 7, GOLD) + rect(1370, yy + 32, 260, 3, GOLD) + f'<text x="1500" y="{yy + 170:.0f}" font-size="88" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


def write(pictures, covers):
    os.makedirs("art", exist_ok=True)
    for name, f in pictures.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, f in covers.items():
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(f())
    print(len(pictures), "pictures +", len(covers), "covers")

SILK, CASSOCK = "#d8c394", "#6b4630"


def cupboard(x, y, s=1.0):
    b = rect(-110, -330, 220, 330, "#7a5434", 6) + rect(-92, -312, 184, 200, "#cfe0dc", 3)
    for row in range(3):
        b += rect(-92, -250 + row * 66, 184, 6, "#5a3c22")
        for k in range(5):
            c = ("#5f8a6a", "#9a6a3a", "#d8d2c0", "#4a6a8a", "#8a4a3a")[(k + row) % 5]
            b += rect(-80 + k * 35, -290 + row * 66, 22, 40, c, 5) + rect(-75 + k * 35, -298 + row * 66, 12, 10, "#3a2a1a")
    b += line(0, -312, 0, -112, "#5a3c22", 7) + rect(-92, -96, 86, 80, "#6a472a", 4) + rect(6, -96, 86, 80, "#6a472a", 4) + circ(-18, -56, 6, GOLD) + circ(18, -56, 6, GOLD)
    return g(b, x, y, s)


def table(x, y, s=1.0, bread=False):
    b = rect(-120, -150, 240, 18, "#8a6440", 4) + line(-100, -132, -104, 0, "#5a3c22", 14) + line(100, -132, 104, 0, "#5a3c22", 14)
    b += rect(-86, -214, 46, 64, "#5f7f5a", 10) + rect(-74, -232, 22, 20, "#5f7f5a") + rect(-80, -196, 34, 24, "#efe6d2") + rect(-76, -188, 26, 4, "#8a2f2a")
    b += rect(-20, -184, 30, 34, "#9ab0bc", 5) + ell(56, -156, 40, 10, "#c8ccd0")
    if bread:
        b += ell(52, -168, 24, 14, "#d9a65a") + ell(52, -182, 17, 11, "#e7bd74")
    return g(b, x, y, s)


def tooth_chair(x, y, s=1.0, flip=1):
    b = path("M-74 -86 L-96 -268 L-54 -272 L-34 -100 Z", "#7a5434") + rect(-60, -100, 130, 22, "#8a6440", 6) + line(-48, -80, -62, 0, "#5a3c22", 13) + line(56, -80, 68, 0, "#5a3c22", 13)
    return g(b, x, y, s, flip)


def kuryatin(x, y, s=1.0, flip=1, arm="down", cigar=False, tool=False):
    b = man(0, 0, 1, 1, "fat", coat=SILK, legs="#4a4a50", arm=arm, long=False, belt=None, shirt="#f4efe4")
    hy = -(82 + 110) - 34 + 4
    b += path(f"M{22} {hy+17} q16 -7 30 3", "none", "#6b4a32", 7)
    b += "".join(circ(24, -168 + i * 26, 4, "#8a7246") for i in range(3))
    if cigar:     # held in the hand of the lowered arm
        b += line(14, -74, 58, -90, "#7a4a2a", 9) + circ(60, -91, 6, "#e86a2a")
        b += "".join(path(f"M{62+i*4} {-106-i*34} q18 -14 2 -30", "none", "#d8d8d0", 8 - i, op(f"{.7-i*.12:.2f}")) for i in range(4))
    if tool:      # forceps in the hand of the forward arm (hand at 82,-124)
        hh = -208 if arm == "up" else -124      # the forceps follow the hand
        b += path(f"M70 {hh-10} Q110 {hh-4} 138 {hh-16} M72 {hh+8} Q110 {hh+2} 138 {hh-12}", "none", "#5a6068", 8) + path(f"M138 {hh-16} l14 -8 m-14 12 l15 2", "none", "#5a6068", 7)
    return g(b, x, y, s, flip)


def sexton_features(hx, hy, r, open_mouth=False, pain=False, kerchief=False):
    b = path(f"M{hx-r} {hy-6} C{hx-r-12} {hy+20} {hx-r-10} {hy+52} {hx-r+2} {hy+62} C{hx-r+8} {hy+30} {hx-r+6} {hy+4} {hx-r*.4} {hy-r*.8} Z", "#c9c5ba")
    b += path(f"M{hx-r*.4} {hy+10} C{hx-10} {hy+r+50} {hx+r} {hy+r+56} {hx+r+8} {hy+12} C{hx+r*.6} {hy+22} {hx+6} {hy+24} {hx-r*.4} {hy+10} Z", "#d8d4c8")
    if open_mouth:
        b += ell(hx + r * .72, hy + 17, 10, 12, "#5a1c1c") + rect(hx + r * .6, hy + 7, 14, 5, "#f4ecd0")
    b += circ(hx + r * 1.14, hy - 3, 5.5, "#b06a5a")                # the wart on the nose
    b += ell(hx + r * .5, hy - 5, 6, 5, "#eef0ee") + circ(hx + r * .53, hy - 4, 1.6, "#9aa4a8") if not pain else path(f"M{hx+r*.25} {hy-9} l12 5 l-12 5", "none", INK, 3)
    if kerchief:    # a cloth tied round the jaw, knotted on the top of the head
        b += path(f"M{hx+r*.55} {hy+r*.75} C{hx-r*.1} {hy+r*.6} {hx-r*.15} {hy-r*.4} {hx-4} {hy-r+1}", "none", "#f4efe4", 12)
        b += path(f"M{hx-4} {hy-r} l-13 -12 l3 14 Z M{hx-2} {hy-r} l14 -11 l-3 14 Z", "#f4efe4")
    return b


def sexton(x, y, s=1.0, flip=1, arm="front", bread=False, **kw):
    b = man(0, 0, 1, 1, "alyokhin", coat=CASSOCK, legs="#3a2c22", arm=arm, long=True, belt=None)
    b += path("M-46 -96 L54 -96 L64 -34 Q4 -20 -54 -34 Z", CASSOCK) + path("M-40 -122 Q4 -108 52 -124", "none", "#2a1c14", 20) + rect(2, -126, 18, 18, "#a9812f", 3)
    hy = -(114 + 118) - 27 + 4
    b += sexton_features(5, hy, 27, **kw)
    if bread:
        b += path("M62 -172 q28 -24 56 0 l-4 22 q-24 12 -48 0 Z", "#b4342c") + ell(90, -184, 22, 13, "#d9a65a") + ell(90, -196, 15, 9, "#e7bd74")
    return g(b, x, y, s, flip)


def hospital(seed=1):
    b = room("#c6ccb0", "#94704a")
    b += window(1240, 90, 220, 280) + rect(720, 130, 170, 210, "#efe6d2", 4)
    for i in range(7):
        b += line(742, 164 + i * 24, 868 - (i % 3) * 20, 164 + i * 24, "#7a6a58", 5, op(.7))
    return b


def s_room():
    b = hospital() + cupboard(170, 650, 1.25) + table(560, 700, 1.1)
    b += shadow(830, 830, 100) + kuryatin(830, 830, 1.6, cigar=True)
    b += rect(1150, 230, 230, 410, "#3a2a1c") + path("M1160 240 L1270 270 L1270 640 L1160 640 Z", "#8a6440")
    b += shadow(1270, 835, 100) + sexton(1270, 835, 1.55, -1, bread=True)
    return b


def s_mouth():
    b = hospital() + cupboard(1430, 655, 1.2) + table(180, 700, 1.0, bread=True)
    b += shadow(640, 830, 130) + tooth_chair(600, 830, 1.5)
    b += seated(640, 830, 1.5, 1, "alyokhin", coat=CASSOCK, legs="#3a2c22", slippers="#1d1a1c", arm="down")
    top = -92 - 118
    b += g(sexton_features(6, top - 27 + 6, 27, open_mouth=True), 640, 830, 1.5)
    b += shadow(1010, 835, 100) + kuryatin(905, 835, 1.6, -1, arm="up", tool=True)
    return b


def s_pull():
    b = hospital() + cupboard(1440, 650, 1.1)
    b += shadow(560, 830, 140) + g(tooth_chair(0, 0), 520, 830, 1.5, 1, 'transform-origin="0 0"')
    sx, sy, k = 560, 800, 1.5
    body = seated(0, 0, 1, 1, "alyokhin", coat=CASSOCK, legs="#3a2c22", slippers="#1d1a1c", arm="up")
    body += g(sexton_features(6, -92 - 118 - 27 + 6, 27, open_mouth=True, pain=True), 0, 0)
    b += g(body, sx, sy, k, 1, 'transform="rotate(-6)"') if False else g(body, sx, sy, k)
    b += path("M720 380 l30 -30 M760 560 l40 20 M330 440 l-44 -22 M316 510 l-50 0", "none", "#8a3a2a", 9)
    b += shadow(905, 835, 100) + kuryatin(905, 835, 1.6, -1, arm="up", tool=True)
    b += path("M1060 410 q30 -10 40 14 M1080 480 q34 2 36 30", "none", "#5a6a70", 7)
    b += "".join(ell(x, y, 7, 11, "#a8d0e4") for x, y in ((905, 300), (1180, 350), (480, 380)))
    return b


def s_leaving():
    b = hospital() + rect(1220, 130, 270, 510, "#4a3626") + rect(1236, 146, 238, 494, "#dfe8dc")
    b += cupboard(300, 650, 1.3)
    b += shadow(1180, 835, 100) + sexton(1180, 835, 1.55, 1, arm="pipe", kerchief=True, pain=True)
    b += shadow(560, 830, 100) + kuryatin(560, 830, 1.55, -1, arm="front", tool=True)
    b += table(820, 720, 1.0)
    return b


PICTURES = {"1_room": s_room, "2_mouth": s_mouth, "3_pull": s_pull, "4_leaving": s_leaving}


def cover(title, author, sub, size):
    art = sexton(1010, 2660, 4.2, 1, arm="down", kerchief=True, pain=True) + kuryatin(2040, 2660, 4.3, -1, arm="front", tool=True)
    return cover_frame(title, author, sub, size, art, ("#2f4a44", "#cbb983"), "#9a7a50")


if __name__ == "__main__":
    write(PICTURES, {"cover": lambda: cover("Surgery", "ANTON CHEKHOV", "A SKETCH · 1884", 380), "cover_ru": lambda: cover("Хирургия", "АНТОН ЧЕХОВ", "СЦЕНКА · 1884", 390)})
