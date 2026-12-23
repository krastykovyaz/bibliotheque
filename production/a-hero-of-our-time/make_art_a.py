#!/usr/bin/env python3
"""Pictures of letter a: the Foreword and the tale Bela (A Hero of Our Time)."""
import os, math
from artlib import *
from scenery import *
from heroes import *

# ------------------------------------------------------------------ my own helpers
def ghost(frag, o=.35, col=None):
    return f'<g opacity="{o}">{frag}</g>'


def rider(fn, x, y, s=1.0, flip=1, col="#6a3c24", ps=.8, **k):
    """A horse with a rider (hero function fn) sitting on it; (x, y) = the horse's hooves."""
    sp = s * ps
    yp = y - 196 * s + 100 * sp
    return horse(x, y, s, flip, col) + fn(x - flip * 8 * s, yp, sp, flip, sit=True, **k)


def dog(x, y, s=1.0, flip=1, col="#6a5a4a"):
    b = ell(0, -40, 46, 22, col) + path("M-40 -50 q-34 -10 -44 -36", "none", col, 9) + ell(52, -64, 20, 14, col) + path("M64 -62 l22 6 l-4 8 Z", col) + path("M44 -76 l6 -18 l8 16 Z", INK)
    b += "".join(path(f"M{a} -30 L{a} 0", "none", col, 9) for a in (-30, -14, 24, 38)) + circ(60, -68, 2.4, INK)
    return g(b, x, y, s, flip)


def sheep(x, y, s=1.0, flip=1, col="#d8d0c0"):
    b = "".join(circ(i * 16 - 28 + (j % 2) * 6, -52 - (j % 2) * 8, 22, col) for j, i in enumerate(range(5))) + ell(-6, -42, 44, 24, col)
    b += ell(46, -50, 14, 12, "#3a2e28") + "".join(path(f"M{a} -30 L{a} 0", "none", "#3a2e28", 7) for a in (-30, -14, 14, 28))
    return g(b, x, y, s, flip)


def stool(x, y, w=110, h=70, col="#4a3424"):
    return rect(x - w / 2, y - h, w, h, col, 6) + rect(x - w / 2, y - h, w, 10, "#6a4c34", 4)


def felt(x, y, w, col="#6a3c30"):
    return ell(x, y, w, w * .12, col) + ell(x, y, w * .86, w * .09, "none", f'stroke="{GOLD}" stroke-width="3" opacity=".5"')


def torch(x, y, s=1.0):
    return glow(x, y - 120 * s, 200 * s, "#ffb050", .55) + g(rect(-4, -110, 8, 110, "#3a2418") + path("M0 -170 C18 -140 14 -118 0 -108 C-14 -118 -18 -140 0 -170 Z", "#ff9a30") + path("M0 -148 C8 -134 6 -122 0 -116 C-6 -122 -8 -134 0 -148 Z", "#ffe070"), x, y, s)


def lantern(x, y, s=1.0):
    return glow(x, y - 40 * s, 170 * s, "#ffc060", .6) + g(rect(-14, -60, 28, 44, "#ffd070", 3) + rect(-18, -66, 36, 8, "#2a1c14") + rect(-18, -18, 36, 8, "#2a1c14") + path("M-8 -66 q8 -22 16 0", "none", "#2a1c14", 3), x, y, s)


def pipe(x1, y1, x2, y2):
    return line(x1, y1, x2, y2, "#3a2418", 6) + circ(x2, y2, 8, "#2a1a10")


def bed(x, y, w=380, blanket="#8a7a8a", sheet="#e8e2d2"):
    b = rect(x - w / 2, y - 70, w, 70, "#4a3020", 6) + rect(x - w / 2 - 10, y - 140, 24, 140, "#3a2418", 4) + rect(x + w / 2 - 14, y - 100, 24, 100, "#3a2418", 4)
    b += rect(x - w / 2 + 8, y - 96, w - 16, 38, sheet, 14) + ell(x - w / 2 + 70, y - 106, 56, 22, "#f4f0e4") + path(f"M{x-w/2+120} {y-92} Q{x} {y-130} {x+w/2-12} {y-92} L{x+w/2-12} {y-50} L{x-w/2+120} {y-50} Z", blanket)
    return b


def sky_gradient(*cols, h=H):
    return vgrad(0, 0, W, h, *cols)


def tiny_mountain(y, col, seed, amp=120, snow=False):
    r = R(seed)
    pts = [(-40, y + 300)]
    x = -40
    while x < W + 80:
        x += r.uniform(90, 220)
        pts.append((x, y - r.uniform(.2, 1) * amp))
    pts.append((W + 100, y + 300))
    out = path("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z", col)
    if snow:
        for (a, b) in pts[1:-1]:
            if b < y - amp * .55:
                out += path(f"M{a-38:.0f} {b+54:.0f} L{a:.0f} {b:.0f} L{a+40:.0f} {b+60:.0f} L{a+10:.0f} {b+42:.0f} L{a-12:.0f} {b+62:.0f} Z", "#f6f4f0", e=op(.9))
    return out


def hut_interior(fire_x=800, fy=600, wallc="#2e211a"):
    """The dark inside of a mountain saklya: stone walls, roof beams, smoke hole, an earth floor, a fire with a tripod kettle (drawn before people)."""
    r = R(11)
    b = rect(0, 0, W, fy + 40, wallc)
    for _ in range(90):
        b += ell(r.uniform(0, W), r.uniform(60, fy + 30), r.uniform(30, 70), r.uniform(18, 34), r.choice(["#37281f", "#271a14", "#3b2c22"]), op(.6))
    b += rect(0, 0, W, 90, "#140d0a") + "".join(rect(x, 0, 28, 120, "#1d130e") for x in range(60, W, 260)) + rect(0, 80, W, 30, "#1c120d")
    b += ell(fire_x, 40, 150, 28, "#0a0605") + path(f"M{fire_x-30} 60 C{fire_x-80} 200 {fire_x+60} 320 {fire_x+30} 480", "none", "#6a5a50", 70, op(.18))
    b += vgrad(0, fy, W, H - fy, "#3c2a20", "#140c0a") + ell(fire_x, fy + 110, 360, 70, "#50382a", op(.8))
    return b


def hearth_fire(fire_x, fy, s=1.0, kettle=True):
    b = ell(fire_x, fy + 4, 90 * s, 18 * s, "#1a1010")
    b += "".join(ell(fire_x + i * 26 * s, fy, 20 * s, 12 * s, "#5a5048") for i in range(-3, 4))
    if kettle:
        b += line(fire_x - 70 * s, fy, fire_x, fy - 190 * s, "#2a1c14", 6) + line(fire_x + 70 * s, fy, fire_x, fy - 190 * s, "#2a1c14", 6) + line(fire_x, fy - 190 * s, fire_x, fy - 120 * s, "#2a1c14", 4)
        b += path(f"M{fire_x-40*s} {fy-120*s} L{fire_x+40*s} {fy-120*s} Q{fire_x+50*s} {fy-70*s} {fire_x+20*s} {fy-58*s} L{fire_x-20*s} {fy-58*s} Q{fire_x-50*s} {fy-70*s} {fire_x-40*s} {fy-120*s} Z", "#3a3a3e") + path(f"M{fire_x+40*s} {fy-110*s} l30 -14 l4 8 l-30 14 Z", "#3a3a3e")
        b += path(f"M{fire_x-20*s} {fy-130*s} q-14 -40 8 -70 M{fire_x+14*s} {fy-132*s} q14 -30 -6 -62", "none", "#cfc6bc", 6, op(.4))
    b += fire(fire_x, fy + 10, 1.25 * s)
    return b


def eyes_in_dark(x, y, s=1.0):
    return circ(x - 9 * s, y, 3 * s, "#f0e6c0", op(.8)) + circ(x + 9 * s, y, 3 * s, "#f0e6c0", op(.8))


def burka_man(fn, x, y, s=1.0, flip=1, col="#2a2018", **k):
    return fn(x, y, s, flip, cloak=col, **k)


def sparks(seed, x, y, n=18):
    r = R(seed)
    return "".join(circ(x + r.uniform(-100, 100), y - r.uniform(20, 300), r.uniform(1.5, 3.2), "#ffd070", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))


PICTURES, META = {}, {}
def pic(name, alt, focus, fx=None):
    def deco(f):
        PICTURES[name] = f
        META[name] = {"alt": alt, "focus": focus, "fx": fx}
        return f
    return deco

# ================================================================== pictures
@pic("fw_preface_desk", "The author's study at night: a man writes by a candle at a desk loaded with journals, while shadowy stern gentlemen stand about the room.", [[.42, .6], [.5, .72], [.8, .45]], "flicker")
def fw_preface_desk():
    b = wall("#2c2430", "#372c3c", "#241812", 640)
    b += window(1170, 150, 260, 330, ("#0c1228", "#222c58"), rain=False, garden=False, curtain="#4a2430") + moon(1300, 250, 26)
    b += rect(80, 170, 300, 190, "#1f1820", 4) + rect(94, 184, 272, 162, "#3a2e3c") + "".join(rect(100 + i * 44, 190, 34, 150, c) for i, c in enumerate(["#6a3a3a", "#3a4a6a", "#5a4a2a", "#3a5a4a", "#6a5a4a", "#4a3a5a"]))
    b += rug(760, 800, 520, "#4a2430")
    # listening gentlemen: shadowy
    sh = ""
    for x, yy, s_, f, c in ((250, 700, 1.0, 1, "#20202c"), (1000, 640, .9, -1, "#1c1c28"), (1380, 760, 1.1, -1, "#22222e"), (140, 560, .8, 1, "#1a1a26")):
        sh += man(x, yy, s_, f, coat=c, trousers="#14141c", hair="#1a1a1e", shirt="#2a2a34", arm=[(14, 70), (30, 116)])
    b += ghost(sh, .55)
    b += table(800, 560, 640, 220, "#2e4a3e")
    for i, c in enumerate(["#e4dcc8", "#d8d0bc", "#c8c0a8"]):
        b += rect(980 + i * 3, 530 - i * 14, 150, 14, c, 2) + line(990, 523 - i * 14, 1120, 523 - i * 14, "#8a2a2a", 2)
    b += rect(560, 535, 150, 6, "#f2ecda", 1) + path("M580 530 q50 -8 100 0", "none", "#6a5a50", 2) + rect(740, 520, 70, 18, "#6a2a2a", 2) + ell(910, 534, 30, 7, "#1a1018")
    b += man(380, 760, 1.15, 1, coat="#3a3248", trousers="#20182a", hair="#2a1c18", style="short", moust="#2a1c18", sit=True, seat="#4a2a24", arm=[(50, 60), (120, 40)], arm2=[(30, 70), (80, 60)])
    b += candle(690, 540, 1.1) + lamp(1150, 500, .9, "#b8603c")
    b += light_pool(780, 600, 420, 40, "#ffd890", .18)
    return svg(b)

@pic("b01_koishaur_valley_dusk", "A post-cart with an Ossetian driver on a road in the Koishaur valley, red ivy-hung cliffs and golden snow peaks above, a silver river below.", [[.6, .7], [.3, .3], [.82, .5]])
def b01_koishaur_valley_dusk():
    b = sky_gradient("#6a78a8", "#f2c08a", "#f8dcb0") + sun(1150, 330, 40, "#fff0c0") + clouds(3, 4, 60, 200, "#f7d9c0", .5)
    b += tiny_mountain(330, "#8a8aae", 3, 230, True) + tiny_mountain(400, "#5e6490", 8, 200, True)
    b += mist(470, 90, "#f0d8c4", .35, 2)
    # river valley with silver thread
    b += path("M0 560 L1600 520 L1600 900 L0 900 Z", "#46583c") + path("M-20 560 C300 590 500 520 800 560 C1100 600 1300 530 1640 540", "none", "#d8e6f0", 9, op(.9))
    b += path("M-20 574 C300 604 500 534 800 574 C1100 614 1300 544 1640 554", "none", "#ffffff", 3, op(.7))
    # red cliffs with ivy left and right
    b += cliff(-40, 150, 520, 560, "#a2584a", 4) + cliff(1180, 90, 520, 620, "#9a5a48", 7)
    r = R(3)
    for _ in range(46):
        b += ell(r.uniform(0, 460) if r.random() < .5 else r.uniform(1220, 1600), r.uniform(240, 640), r.uniform(18, 34), r.uniform(14, 24), r.choice(["#3f6a3a", "#4e7a40", "#2f5a34"]), op(.9))
    b += chinar(130, 230, 260, 3) + chinar(330, 210, 220, 5) + chinar(1340, 180, 260, 8) + chinar(1490, 170, 220, 2)
    b += ground(700, "#6a7a44", "#2e3a28", 9) + road(900, 650, "#b49a70", 760, 1000, 260)
    b += conifer(60, 860, 360, seed=1) + conifer(1540, 880, 400, seed=3)
    b += cart(560, 800, 1.15) + horse(840, 810, .9) + horse(1010, 810, .9, 1, "#3a2a22")
    b += cossack(610, 760, .95, 1, hat="papakha", coat="#6a4a3a", arm=[(30, 60), (70, 40)])
    b += boulders(5, 8, 760, 880)
    return svg(b)

@pic("b03_ascent_conversation", "At dusk the young traveller and the grizzled staff-captain walk side by side up the mountain road behind oxen and carts, snow peaks behind.", [[.45, .65], [.7, .45], [.2, .5]])
def b03_ascent_conversation():
    b = sky_gradient("#3c4676", "#a87a8a", "#f0b890") + stars(4, 30, 220) + tiny_mountain(380, "#7a7aa0", 6, 260, True) + tiny_mountain(470, "#4c5280", 9, 220, True)
    b += mist(560, 110, "#e8c8c0", .4, 4)
    b += ground(660, "#4e5a42", "#222a22", 3) + path("M-200 900 C400 760 900 700 1300 560 L1380 580 C1000 740 700 860 500 900 Z", "#9a8664")
    b += conifer(1480, 700, 420, seed=2) + conifer(1360, 680, 320, seed=5) + conifer(70, 760, 380, seed=4)
    # oxen and carts ahead (up the road)
    b += ox(1100, 640, .45) + ox(1170, 622, .42) + cart(1280, 610, .5) + saklya(1450, 540, .5)
    b += ox(930, 700, .6, 1, "#52443a") + cart(1010, 690, .7)
    b += maxim(540, 820, 1.2, 1, coat="#59593e", arm=[(20, 64), (66, 40)]) + narrator(790, 800, 1.2, 1, hat="cap", cloak="#4a3a2c")
    b += boulders(7, 10, 780, 890)
    return svg(b)

@pic("b05_station_blizzard", "Night at the mountain station: cloaked travellers lead tired horses toward small stone saklyas with glimmering windows as wet snow falls in the gorge.", [[.74, .5], [.35, .72], [.55, .35]], "snow")
def b05_station_blizzard():
    b = sky_gradient("#0c1228", "#2c3858", "#4a5470") + tiny_mountain(330, "#2a3250", 4, 240, True) + tiny_mountain(430, "#1a2038", 12, 200, True)
    b += mist(560, 160, "#a8b4c8", .35, 6)
    b += ground(640, "#8a92a0", "#3a4254", 5, "#6a7280") + path("M-100 900 C300 760 700 700 1100 640 L1200 680 C800 760 500 860 400 900 Z", "#6a7080")
    b += saklya(1180, 640, 1.2, "#6a6458", "#4a4238", lit=True) + saklya(1420, 600, .95, "#625c52", "#3a342c", lit=True) + saklya(1010, 600, .7, "#5a564e", "#3a342c", lit=True)
    b += glow(1250, 540, 160, "#ffc060", .5) + glow(1470, 520, 120, "#ffc060", .4)
    b += conifer(60, 880, 420, ("#1c2c2c", "#243a36"), 1) + conifer(260, 820, 300, ("#1c2c2c", "#243a36"), 2)
    b += horse(560, 820, 1.0, 1, "#3a2a22") + horse(300, 780, .85, 1, "#4a3a30")
    b += maxim(780, 830, 1.2, 1, cloak="#2a2018") + narrator(930, 820, 1.2, 1, hat="bashlyk", cloak="#3a2c20")
    b += rect(0, 0, W, H, "#0a1020", 0, op(.12)) + snow(3, 220, .9)
    return svg(b)

@pic("b06_hut_conversation_ossetians", "Inside a smoky stone saklya the narrator and the staff-captain sit by the fire with pipes and a hissing kettle while ragged hosts watch from the shadows.", [[.52, .6], [.3, .68], [.8, .5]], "flicker")
def b06_hut_conversation_ossetians():
    fx_, fy = 800, 640
    b = hut_interior(fx_, 560)
    b += ghost(old_woman(150, 600, 1.0, 1), .6) + ghost(servant(1450, 590, 1.0, -1, coat="#3a2e26", hat="papakha"), .6) + ghost(blind_boy(1320, 600, 1.0, -1, coat="#4a3a2a"), .5)
    b += eyes_in_dark(1450, 330) + eyes_in_dark(150, 340, .9)
    b += sheep(1240, 640, .8, -1, "#b0a898") + dog(330, 700, .9, 1)
    b += felt(560, 760, 190, "#5a2a28") + felt(1060, 770, 190, "#4a3a28")
    b += hearth_fire(fx_, fy, 1.0)
    b += stool(560, 770, 120, 66) + maxim(560, 770, 1.22, 1, sit=True, hat=None, coat="#59593e", arm=[(40, 60), (90, 50)])
    b += stool(1050, 780, 120, 66) + narrator(1070, 780, 1.22, -1, sit=True, coat="#6a5642", arm=[(36, 60), (70, 60)])
    b += pipe(655, 596, 690, 640) + cup(960, 770, 1.0) + cup(690, 780, 1.0)
    b += glow(fx_, fy - 40, 520, "#ff9a40", .32) + sparks(2, fx_, fy - 100, 12)
    return svg(b)

@pic("b08_fortress_new_officer", "In a small frontier fortress on an autumn day a young fair officer in a brand-new uniform reports to the grizzled staff-captain, a supply convoy in the yard.", [[.45, .62], [.7, .72], [.22, .5]])
def b08_fortress_new_officer():
    b = sky_gradient("#9ab0c4", "#e8dcc0") + clouds(5, 4, 60, 220, "#ffffff", .5)
    b += tiny_mountain(360, "#8a96ae", 7, 200, True) + hill(520, "#a08a52", 2, 30) + hill(560, "#7a7a44", 4, 26)
    b += fortress(600, 1100, 520) + wallhouse(1250, 590, 1.05, "#e6dcc0", "#8a4a3a") + gate_post(60, 640, 1.0)
    b += chinar(1480, 640, 330, 3).replace("#3d5a34", "#c0903a").replace("#4b6a3a", "#d0a040").replace("#2f4a2c", "#a87430")
    b += ground(660, "#a09058", "#5a5030", 6, "#7a6a38")
    b += cart(1030, 760, .8) + ox(1190, 760, .75, -1) + ox(1310, 770, .75, -1) + cossack(940, 790, 1.0, 1, arm=[(30, 60), (60, 70)])
    b += soldier(180, 800, 1.0, 1)
    b += maxim(660, 830, 1.3, 1, coat="#59593e", arm=[(30, 60), (70, 40)]) + pechorin(450, 830, 1.3, 1, hat="cap", coat="#26407a", arm=[(26, 70), (50, 30)], chain=True)
    b += rider(azamat, 1350, 700, .5, -1, "#2e2018", .9)
    return svg(b)


def lying(fn, x, y, s=1.0, flip=1, **k):
    """A person lying on the back, head to the left (flip=-1: head to the right); (x, y) = the feet on the mattress."""
    return f'<g transform="translate({x} {y}) scale({flip} 1) rotate(-86)">' + fn(0, 0, s, 1, **k) + '</g>'


def door(x, y, w=150, h=300, col="#4a3020", lock=True):
    b = rect(x - w / 2 - 12, y - h - 12, w + 24, h + 12, "#2a1a12", 4) + rect(x - w / 2, y - h, w, h, col, 3) + rect(x - w / 2 + 14, y - h + 24, w - 28, 100, "#00000026", 4) + rect(x - w / 2 + 14, y - h + 150, w - 28, 120, "#00000026", 4)
    if lock:
        b += rect(x + w / 2 - 38, y - h * .5, 20, 28, "#8a8a90", 3) + circ(x + w / 2 - 28, y - h * .5 - 6, 9, "none", 'stroke="#8a8a90" stroke-width="4"')
    return b


def sword(x, y, ln=170, flip=1):
    return line(x, y, x + flip * ln, y - 14, "#c8ccd4", 7) + line(x, y - 10, x - flip * 6, y + 16, "#c79a4a", 7) + circ(x - flip * 12, y + 22, 8, "#c79a4a")


def wattle(y, x0=0, x1=W, h=150, col="#6a5238"):
    b = ""
    for x in range(int(x0), int(x1), 34):
        b += rect(x, y - h, 8, h, "#4a3826")
    for k in range(5):
        yy = y - 22 - k * (h - 30) / 4
        b += path(f"M{x0} {yy:.0f} " + " ".join(f"q17 -12 34 0" if i % 2 == 0 else "q17 12 34 0" for i in range(int((x1 - x0) / 34))), "none", col, 8)
    return b


def night_hills(lit_x=1250, lit_y=560, seed=3, sk=("#080c1c", "#1c2848", "#34426a")):
    b = sky_gradient(*sk) + stars(seed, 90, 440) + tiny_mountain(430, "#161e38", seed, 170, False)
    b += mist(520, 90, "#6a789a", .3, seed) + hill(560, "#10162a", seed, 20) + saklya(lit_x, lit_y + 70, .9, "#3a3a46", "#24242e", lit=True) + saklya(lit_x + 200, lit_y + 100, .7, "#34343e", "#22222c", lit=True)
    b += glow(lit_x + 70, lit_y - 40, 220, "#ffc060", .55)
    return b


@pic("b10_aul_arrival", "Two Russian officers ride into a mountain village of flat-roofed stone saklyas at midday, led by a young Circassian guide while dogs bark and women hide behind walls.", [[.4, .7], [.7, .4], [.85, .6]])
def b10_aul_arrival():
    b = sky_gradient("#7fa8d0", "#d8e8f0") + clouds(2, 4, 50, 200, "#fff", .6) + tiny_mountain(300, "#8a9ab8", 5, 240, True) + tiny_mountain(380, "#5a6e66", 3, 160, False)
    b += hill(470, "#6a7a4a", 6, 30)
    # terraced aul climbing the slope on the right
    b += path("M520 900 L1000 560 L1600 400 L1600 900 Z", "#8a7a5a") + path("M0 700 C300 640 600 640 900 600 L1000 560 L520 900 L0 900 Z", "#6a7a46")
    for i, (x, yy, s_) in enumerate(((1450, 470, .6), (1250, 520, .72), (1050, 570, .8), (1380, 600, .85), (1180, 660, .95), (1520, 740, 1.05), (1320, 790, 1.1))):
        b += saklya(x, yy, s_, ["#b8a888", "#a89878", "#c4b494", "#b0a080"][i % 4])
    b += wall_block(900, 700, 300) + wall_block(1240, 610, 200)
    b += woman(1010, 720, .6, -1, dress="#8a3a4a", style="scarf", hat="kerchief") + woman(1470, 600, .5, -1, dress="#3a5a6a", style="scarf", hat="kerchief")
    b += road(900, 640, "#b09a76", 460, 900, 200)
    b += dog(1040, 800, .8, -1, "#8a7a5a") + dog(1160, 850, .7, -1, "#4a3a30") + dog(640, 870, .7, 1, "#6a5a4a")
    b += rider(azamat, 960, 800, .9, 1, "#2e2018", .95) + rider(maxim, 640, 840, 1.0, 1, "#6a3c24", .82, hat="papakha") + rider(pechorin, 300, 860, 1.0, 1, "#8a8a84", .82, hat="cap")
    return svg(b)


def wall_block(x, y, w, h=70):
    return rect(x - w / 2, y - h, w, h, "#9a8a6a", 4) + "".join(rect(x - w / 2 + i * 44, y - h + 6, 40, 14, "#8a7a5a", 2) for i in range(int(w / 44)))


@pic("b12_bela_and_kazbich_portrait", "In the firelit guest room of the wedding a tall slender girl faces the young Russian officer, while in a dim corner a lean armed mountaineer stares at her.", [[.45, .55], [.72, .62], [.14, .55]], "flicker")
def b12_bela_and_kazbich_portrait():
    fx_ = 1230
    b = hut_interior(fx_, 600, "#35241c")
    b += "".join(ghost(man(260 + i * 100, 640 + (i % 2) * 16, .85, 1, coat=c, hat="papakha", arm=[(20, 70), (40, 40)]), .38) for i, c in enumerate(["#3a2c26", "#4a3a2c", "#2c2c34", "#3a2a2a"]))
    b += ghost(kazbich(110, 760, 1.12, 1, coat="#3a2c24"), .9) + eyes_in_dark(110, 400, 1.2)
    b += felt(800, 800, 480, "#4a2a30") + hearth_fire(fx_, 700, .9, False)
    b += stool(1010, 790, 130, 70, "#5a3a2a") + pechorin(1030, 790, 1.2, -1, sit=True, coat="#2f3850", arm=[(40, 66), (70, 50)])
    b += maxim(1400, 800, 1.1, -1, arm=[(20, 70), (40, 56)])
    b += bela(560, 820, 1.28, 1, dress="#7a3c78", arm=[(24, 60), (50, 70)])
    b += glow(fx_, 600, 560, "#ff9a40", .26)
    return svg(b)


@pic("b14_kazbich_tells_of_horse", "Behind a wattle fence at night a small lean mountaineer strokes the neck of his black horse while a slim boy listens eagerly; a lit saklya glows in the distance.", [[.3, .62], [.52, .52], [.82, .6]])
def b14_kazbich_tells_of_horse():
    b = night_hills(1280, 560, 4) + ground(640, "#162018", "#0a100e", 3, "#223226")
    b += rect(560, 520, 440, 120, "#2a2018", 0, op(.9)) + rect(540, 500, 480, 26, "#1c140e")  # horse shed
    b += horse(790, 800, 1.25, -1, "#16121a")
    b += kazbich(470, 810, 1.25, 1, coat="#3a2c24", arm=[(30, 60), (130, 22)])
    b += azamat(230, 810, 1.3, 1, arm=[(20, 70), (40, 40)])
    b += wattle(900, 0, W, 120) + glow(480, 600, 340, "#4a6aa8", .12)
    return svg(b)


@pic("b15_azamat_pleads", "A trembling boy begs a calm lean mountaineer who stands beside his black horse in the dark beside the fence, a distant saklya glowing under the stars.", [[.35, .55], [.62, .5], [.14, .6]])
def b15_azamat_pleads():
    b = sky_gradient("#0a1030", "#26386a", "#4a5a88") + stars(8, 110, 450) + moon(1330, 190, 30) + tiny_mountain(470, "#1a2240", 9, 190, False) + hill(560, "#10182a", 11, 16)
    b += saklya(220, 640, 1.0, "#3a3a46", "#24242e", lit=True) + glow(290, 560, 260, "#ffc060", .5) + ground(660, "#16221c", "#0a100e", 5, "#223226")
    b += azamat(560, 830, 1.7, 1, arm=[(34, 40), (80, 10)], arm2=[(30, 56), (84, 24)], tilt=-8)
    b += kazbich(980, 830, 1.5, -1, coat="#3a2c24", arm=[(20, 70), (-10, 90)])
    b += horse(1330, 830, 1.5, -1, "#16121a")
    b += wattle(900, 0, W, 70, "#5a4630")
    b += light_pool(780, 840, 520, 30, "#7a8ac0", .1)
    return svg(b)


@pic("b16_quarrel_song_chase", "In the torchlit yard outside the wedding saklya a lean horseman in mail wheels among shouting armed men while an officer quietly leads two saddled horses round the back.", [[.5, .6], [.8, .48], [.15, .45]], "flicker")
def b16_quarrel_song_chase():
    b = night_hills(1500, 520, 6)
    b += saklya(260, 700, 1.9, "#4a4440", "#2e2a28", lit=True) + glow(400, 560, 380, "#ffb050", .55) + rect(230, 560, 56, 160, "#ffc060")
    b += ground(700, "#2a2a28", "#12120f", 4, "#3a3a34")
    b += ghost(man(900, 770, 1.0, -1, coat="#2a2420", hat="papakha", arm=[(20, -30), (14, -90)]), .9) + ghost(man(1060, 760, .95, -1, coat="#3a2e26", hat="papakha", arm=[(30, -20), (40, -70)]), .9)
    b += ghost(man(560, 780, 1.05, 1, coat="#3a2e26", hat="papakha", arm=[(20, -50), (20, -110)]), .85)
    b += rider(kazbich, 740, 800, 1.2, -1, "#16121a", .8, coat="#3a3a40") 
    b += torch(480, 800, 1.2) + torch(1180, 790, 1.2) + torch(1380, 740, 1.0)
    b += horse(1480, 640, .55, -1, "#4a3a30") + horse(1400, 650, .55, -1, "#6a5848") + pechorin(1330, 665, .6, -1, hat="papakha", cloak="#2a2018")
    return svg(b)


@pic("b18_azamat_baited", "In a plain fortress room a young officer lounges and a flushed fifteen-year-old Tatar boy sits beside him with sweets, an older staff-captain nearby, talk turning to horses.", [[.3, .62], [.55, .68], [.8, .55]])
def b18_azamat_baited():
    b = wall("#8a7a62", "#9a8a72", "#4a3424", 600) + window(1130, 150, 260, 300, ("#a9c0d4", "#e4ebf0"), rain=False, garden=False, curtain=None)
    b += rect(120, 140, 220, 150, "#6a5a42", 4) + rect(132, 152, 196, 126, "#a89a7a") + path("M140 270 L220 190 L260 240 L300 200 L320 270 Z", "#7a6a4a")
    b += rug(660, 800, 560, "#5a3a2a")
    b += rect(220, 520, 420, 110, "#5a3a2a", 10) + rect(220, 470, 420, 60, "#7a5a3a", 10) + rect(240, 630, 20, 80, "#3a2418") + rect(600, 630, 20, 80, "#3a2418")  # divan
    b += pechorin(400, 600, 1.3, 1, sit=True, coat="#2f3850", arm=[(30, 70), (100, 44)])
    b += table(900, 600, 280, 200, "#6a4a30") + plate(900, 592, "#d8a0a8", 1.0) + plate(840, 596, "#e8c070", .8) + cup(970, 596)
    b += stool(760, 800, 110, 70) + azamat(770, 800, 1.45, -1, sit=True, arm=[(30, 80), (70, 76)])
    b += maxim(1230, 810, 1.3, -1, hat=None, coat="#59593e", arm=[(30, 60), (40, 70)])
    return svg(b)


@pic("b20_kazbich_loses_horse", "At dawn outside the fortress gate a sentry stands by an empty tethering post while far off on the road a lean mountaineer runs through dust as a boy gallops away on a black horse.", [[.5, .58], [.78, .5], [.22, .6]])
def b20_kazbich_loses_horse():
    b = sky_gradient("#6a5a88", "#f0a070", "#f8d8a8") + sun(1000, 520, 56, "#fff0c0") + tiny_mountain(430, "#8a7a98", 5, 190, True) + tiny_mountain(500, "#6a6a78", 7, 120, False)
    b += ground(560, "#6a6a3a", "#2e3224", 7, "#8a7a44") + road(900, 570, "#b49a74", 1000, 900, 160) + fortress(600, 800, 320) + gate_post(150, 700, 1.0)
    b += soldier(470, 730, .95, 1) + rect(468, 700, 4, 4, "#000")
    # dust cloud and runner
    b += ell(1060, 600, 150, 26, "#e8c8a0", op(.5)) + ell(1180, 585, 110, 20, "#e8c8a0", op(.4))
    b += rider(azamat, 1330, 590, .36, 1, "#16121a", .95) + kazbich(1040, 640, .42, 1, coat="#3a2c24", arm=[(24, -30), (50, -86)])
    b += wattle(900, 0, W, 130, "#6a5438") + rect(1000, 720, 24, 190, "#3a2a1c") + path("M1010 740 q-30 36 -4 70", "none", "#8a6a3a", 8)
    return svg(b)


@pic("b21_maxim_visits_pechorin", "In the fortress quarters by day a young officer lies on a bed with a cold pipe while the visiting staff-captain sits at its edge; a locked door hides the inner room and a sword lies on a table.", [[.62, .6], [.42, .62], [.15, .55]])
def b21_maxim_visits_pechorin():
    b = wall("#7a7260", "#8a8270", "#4a3424", 620) + window(1240, 160, 230, 290, ("#b0c8d8", "#e8eef0"), rain=False, garden=False, curtain=None)
    b += door(300, 620, 160, 320) + frame(700, 150, 170, 120, "#6a7a6a")
    b += rug(760, 820, 520, "#4a2a28")
    b += bed(1000, 720, 520, "#5a6a7a", "#e8e2d2") + lying(pechorin, 1190, 628, 1.0, -1, coat="#2f3850") + pipe(1080, 590, 1030, 600)
    b += table(420, 700, 220, 130, "#6a4a30") + sword(350, 690, 160, 1)
    b += stool(690, 790, 110, 70) + maxim(700, 790, 1.3, 1, sit=True, hat=None, arm=[(30, 70), (70, 80)])
    b += servant(150, 840, 1.1, 1, coat="#6a5a46", arm=[(30, 40), (80, 28)])
    return svg(b)

_cid = [0]
def clipped(frag, x, y, w, h):
    _cid[0] += 1
    i = f"cl{_cid[0]}"
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{frag}</g>'


def tambourine(x, y, r=40):
    return circ(x, y, r, "#c79a4a") + circ(x, y, r * .78, "#e8dcc0") + "".join(circ(x + r * math.cos(a), y + r * math.sin(a), 5, "#f0d060") for a in [i * math.pi / 4 for i in range(8)])


def silks(x, y, s=1.0):
    cols = ["#b83a4a", "#d8a830", "#3a6aa8", "#e8dcc0", "#5a8a58", "#8a3a8a"]
    b = "".join(path(f"M{-110+i*10} {-i*10} Q{-10} {-i*10-26} {120-i*8} {-i*10} L{120-i*8} {-i*10+22} Q0 {-i*10+4} {-110+i*10} {-i*10+22} Z", c) for i, c in enumerate(cols))
    b += path("M-90 -66 Q-20 -90 70 -64", "none", "#f0d070", 4)
    return g(b, x, y, s)


def post_cart_team(x, y, s=1.0, flip=1, n=2, cols=("#6a4a34", "#7a6a58", "#4a3a30")):
    b = ""
    for i in range(n):
        b += horse(x + flip * (230 + i * 190) * s, y - i * 6 * s, s * .8, flip, cols[i % 3])
    b += cart(x, y, s, flip)
    return b


@pic("b23_hut_bela_question_window", "In the small chamber of the fortress a young officer stands before a veiled Circassian girl who sits bowed on a couch in late light, while an old officer glances in through the low window.", [[.4, .6], [.68, .45], [.22, .5]])
def b23_hut_bela_question_window():
    b = wall("#6a5a4a", "#7a6a58", "#3a2418", 640)
    b += rect(1090, 190, 330, 270, "#2a1a14", 4)
    b += vgrad(1100, 200, 310, 250, "#8a98b0", "#f0c898")
    out = rect(1100, 200, 310, 250, "#e8c898") + wallhouse(1260, 440, .9, "#e0d4b8", "#8a4a3a") + maxim(1250, 700, 1.0, -1, hat="papakha", arm=[(20, 70), (40, 56)])
    b += clipped(out, 1100, 200, 310, 250) + line(1255, 200, 1255, 450, "#2a1a14", 10) + rect(1070, 456, 370, 22, "#3a261c")
    b += rect(150, 160, 190, 260, "#4a3a30") + rect(160, 170, 170, 240, "#8a6a4a")  # rug on wall
    b += "".join(path(f"M{170+i*30} 175 l10 100 l10 -100", "none", "#c8a060", 3) for i in range(5))
    b += rug(640, 800, 560, "#5a3030")
    b += rect(300, 540, 460, 120, "#6a3a3a", 12) + rect(300, 500, 460, 60, "#8a4a4a", 12) + rect(320, 660, 20, 70, "#3a2418") + rect(720, 660, 20, 70, "#3a2418")
    b += bela(500, 590, 1.3, 1, sit=True, dress="#7a3c78", tilt=14, arm=[(20, 70), (60, 80)])
    b += pechorin(900, 800, 1.3, -1, coat="#2f3850", arm=[(20, 60), (-10, 80)])
    b += glow(1250, 420, 520, "#ffb060", .22)
    return svg(b)


@pic("b25_the_wager", "In a fortress room by day a young officer paces with folded arms while the old staff-captain shakes his head, and lengths of Persian silk and brocade are heaped on a table.", [[.45, .6], [.2, .62], [.8, .55]])
def b25_the_wager():
    b = wall("#8a7a5a", "#9a8a6a", "#4a3424", 620) + window(180, 170, 260, 300, ("#9ec0dc", "#e8f0f0"), rain=False, garden=False, curtain=None)
    b += path("M180 460 L440 460 L760 900 L-100 900 Z", "#fff0c0", e=op(.14))
    b += rug(800, 810, 560, "#3a2a40")
    b += table(1250, 580, 360, 240, "#4a3220") + silks(1180, 566, 1.3) + silks(1330, 562, 1.0)
    b += path("M1140 540 q60 -60 130 -20", "none", "#d8a830", 10)
    b += stool(420, 800, 120, 70) + maxim(430, 800, 1.3, 1, sit=True, hat=None, arm=[(40, 70), (80, 60)], tilt=-5)
    b += pechorin(820, 840, 1.35, 1, coat="#2f3850", arm=[(10, 70), (55, 42)], arm2=[(30, 56), (-6, 44)])
    return svg(b)


@pic("b27_hut_the_prince_killed", "In the smoky saklya the young traveller leans eagerly toward the staff-captain hunched over the embers; through the open door a dusk road with a bush at its bend shows the tale.", [[.4, .62], [.62, .6], [.88, .35]], "flicker")
def b27_hut_the_prince_killed():
    fx_ = 800
    b = hut_interior(fx_, 600)
    dusk = sky_gradient("#3c3c6a", "#e08a58", h=360) + hill(260, "#241e28", 3, 14) + path("M80 400 L100 250 Q130 230 170 300 L200 400 Z", "#4a4036") + ell(190, 280, 40, 26, "#1c2a1c") + circ(60, 120, 3, "#f0e8d0")
    b += rect(1250, 170, 240, 400, "#0a0605") + clipped(g(dusk, 1250, 190, 1.0, 1), 1250, 200, 240, 360) + rect(1236, 156, 14, 414, "#1c120d") + rect(1490, 156, 14, 414, "#1c120d") + rect(1236, 150, 268, 22, "#1c120d")
    b += felt(800, 820, 520, "#4a2a28")
    b += hearth_fire(fx_, 700, 1.2)
    b += stool(380, 850, 130, 80) + maxim(400, 850, 1.45, 1, sit=True, hat=None, arm=[(44, 70), (110, 90)], tilt=12, coat="#59593e")
    b += stool(1180, 850, 130, 80) + narrator(1200, 850, 1.45, -1, sit=True, arm=[(40, 70), (90, 60)], tilt=-8)
    b += sheep(120, 760, .8, 1, "#b0a898") + glow(fx_, 680, 640, "#ff9a40", .3) + sparks(7, fx_, 620, 14)
    return svg(b)


@pic("b29_ascent_to_gud_gora", "Early on a cold morning five lean post-horses drag two carts up the winding Gud-Gora road while the two travellers walk behind, setting stones under the wheels; a grey cloud lies on the summit.", [[.4, .7], [.7, .4], [.2, .8]])
def b29_ascent_to_gud_gora():
    b = sky_gradient("#9aa4b8", "#e8d4c8", "#f4e4d0") + tiny_mountain(250, "#aab0c4", 3, 160, True)
    b += ell(1100, 190, 380, 80, "#9a9aa4", op(.9)) + ell(1260, 230, 260, 50, "#b0b0ba", op(.8)) + ell(900, 250, 220, 44, "#a8a8b4", op(.8))
    b += path("M0 520 C300 440 700 360 1100 250 L1600 230 L1600 900 L0 900 Z", "#9ca6b0") + path("M0 640 C400 520 800 470 1200 330 L1600 300 L1600 900 L0 900 Z", "#c8cdd4")
    b += path("M-100 900 C200 800 400 780 700 700 C1000 620 900 560 1200 470 C1350 420 1450 400 1700 380 L1700 430 C1400 450 1300 520 1100 600 C900 680 1000 760 650 840 C500 880 300 900 100 900 Z", "#8a8478")
    b += boulders(5, 16, 600, 880, ("#7a7a82", "#6a6a74", "#8a8a92")) + tufts(4, 640, 880, 10, "#8a8068")
    b += post_cart_team(720, 790, .8, 1, 3) + cart(1000, 520, .38, 1) + horse(1130, 518, .3, 1) + horse(1200, 514, .3, 1)
    b += maxim(330, 860, 1.3, 1, coat="#59593e", arm=[(20, 90), (50, 150)], tilt=10) + narrator(540, 850, 1.25, 1, hat="cap", cloak="#4a3a2c")
    b += ellipse_stone(250, 880) 
    b += mist(700, 120, "#f0ece4", .4, 8)
    return svg(b)


def ellipse_stone(x, y):
    return ell(x, y, 26, 14, "#6a6a70") + ell(x - 6, y - 4, 12, 6, "#8a8a90")


@pic("b31_descent_gud_gora", "On the steep descent road from Gud-Gora a cart with chains under its wheels is held back by men on the bridle, a cliff on one side and on the other an abyss with a tiny village far below; the driver sits unconcerned.", [[.5, .62], [.18, .6], [.75, .3]])
def b31_descent_gud_gora():
    b = sky_gradient("#7aa4d0", "#e4eef0") + clouds(9, 4, 80, 300, "#fff", .6) + tiny_mountain(400, "#8a9ab4", 4, 200, True)
    b += path("M0 560 C200 540 400 580 700 620 L700 900 L0 900 Z", "#4e6a56") + path("M0 700 C200 680 500 700 700 740 L700 900 L0 900 Z", "#3a5446")
    b += wallhouse(180, 700, .18, "#d8ccb0", "#6a4a3a") + wallhouse(250, 706, .15, "#d8ccb0", "#6a4a3a") + wallhouse(120, 716, .15, "#d8ccb0", "#6a4a3a") + path("M60 730 Q200 750 360 740", "none", "#8aa0b0", 6)
    b += path("M700 900 L700 480 C900 420 1200 300 1600 260 L1600 900 Z", "#6a625a") + cliff(1000, 200, 600, 700, "#5a544c", 6)
    b += path("M640 900 C700 760 800 700 960 640 C1100 590 1300 500 1600 440 L1600 520 C1350 570 1200 640 1050 700 C900 760 860 860 800 900 Z", "#a29272")
    b += path("M640 900 C700 760 800 700 960 640 C1100 590 1300 500 1600 440", "none", "#6a6258", 8)
    b += boulders(6, 10, 600, 880, ("#6a625a", "#7a7268", "#5a544c"))
    b += carriage(1000, 720, 1.0, -1, "#4a5a3a", "#8a6a3a", False, True) + horse(640, 790, .9, -1, "#6a4a34") + horse(450, 810, .9, -1, "#4a3a30")
    b += servant(1090, 596, .85, -1, sit=True, coat="#8a4a3a", arm=[(30, 70), (60, 74)])
    b += soldier(760, 850, 1.1, 1, hat="cap", arm=[(30, 40), (110, 20)]) + maxim(860, 860, 1.2, 1, arm=[(30, 40), (120, 10)])
    b += line(930, 790, 960, 800, "#3a3a3e", 6) + circ(945, 780, 5, "#8a8a90")
    return svg(b)


@pic("b33_cross_mountain_road", "A white hill crowned by a black stone cross, a narrow icy track curving round it, Ossetian helpers hanging on the carts' wheels under gathering storm clouds, a torrent in a cleft below.", [[.55, .3], [.4, .72], [.15, .6]], "snow")
def b33_cross_mountain_road():
    b = sky_gradient("#3a4250", "#6a7480", "#aab0b8") + ell(300, 120, 420, 90, "#2e343e", op(.8)) + ell(900, 90, 520, 90, "#262c36", op(.85)) + ell(1400, 150, 360, 80, "#343a46", op(.8))
    b += tiny_mountain(400, "#7a8494", 3, 200, True)
    b += path("M300 900 C400 600 600 360 800 340 C1000 330 1200 560 1400 900 Z", "#f0f2f4") + path("M300 900 C420 640 640 420 800 400 C960 400 1100 600 1250 900 Z", "#dfe3e8")
    b += rect(792, 230, 16, 120, "#16141a") + rect(762, 258, 76, 14, "#16141a") + ell(800, 346, 30, 8, "#16141a")
    b += path("M-100 880 C300 800 500 780 700 700 C900 620 700 560 900 520 C1050 500 1250 560 1380 600 L1380 640 C1200 620 1050 570 920 580 C800 600 950 680 740 760 C560 840 300 900 100 900 Z", "#b8bcc2") + path("M-100 880 C300 800 500 780 700 700", "none", "#8a96a6", 5)
    b += path("M0 520 L220 700 L260 900 L0 900 Z", "#2a2e38") + path("M30 720 C80 780 60 840 110 900", "none", "#8ab0c8", 12, op(.8))
    b += boulders(8, 12, 640, 880, ("#6a707a", "#7a808a", "#5a606a"))
    b += cart(560, 830, .9, 1) + horse(820, 820, .85, 1, "#5a4a3a")
    b += cossack(430, 860, 1.0, 1, coat="#5a4a3a", hat="papakha", arm=[(20, 70), (40, 120)]) + cossack(660, 880, .95, -1, coat="#4a3a34", arm=[(30, 80), (30, 120)]) + cossack(520, 780, .8, 1, coat="#6a5a4a") + cossack(1100, 760, .6, -1, coat="#4a3a34")
    b += rain(3, 70, .5, "#ffffff") + snow(2, 90, .8)
    return svg(b)


@pic("b34_blizzard_to_kobi", "In a blinding snowstorm on the mountain road carts struggle with failing horses, drivers cursing and cracking whips, the old staff-captain shouting; a dark smudge of saklyas shows on a slope far to the left.", [[.5, .62], [.18, .45], [.78, .6]], "snow")
def b34_blizzard_to_kobi():
    b = sky_gradient("#7a8494", "#b4bcc4", "#d4d8dc") + ell(500, 500, 700, 160, "#e0e4e8", op(.5)) + ell(1200, 330, 600, 120, "#cfd4da", op(.5))
    b += path("M0 560 C200 520 400 540 600 600 L600 900 L0 900 Z", "#c8ccd2") + saklya(210, 560, .5, "#4a463e", "#2a2620") + saklya(320, 584, .4, "#4a463e", "#2a2620")
    b += path("M0 680 C400 620 900 640 1600 560 L1600 900 L0 900 Z", "#e8ecee") + path("M-100 900 C400 780 900 720 1700 640 L1700 720 C1000 780 500 860 300 900 Z", "#c0c6cc")
    b += cart(1100, 730, .95, 1) + horse(1360, 730, .85, 1, "#6a5a4a") + horse(1480, 740, .8, 1, "#4a3e36")
    b += cart(520, 800, .8, 1) + horse(760, 800, .74, 1, "#5a4a3a")
    b += cossack(950, 800, 1.1, 1, coat="#5a4a3a", cloak="#4a3a2c", arm=[(30, -20), (60, -60)]) + cossack(380, 820, 1.0, 1, coat="#4a4038", arm=[(30, 40), (80, 30)])
    b += maxim(700, 880, 1.3, 1, cloak="#3a3228", arm=[(30, -30), (60, -90)], tilt=6)
    b += rect(0, 0, W, H, "#e8ecf0", 0, op(.22)) + snow(5, 300, 1.0) + rain(7, 80, .6, "#ffffff")
    return svg(b)


@pic("b36_bela_dancing_memory", "By the refuge fire the staff-captain stares into the embers; in the glow a memory shows a laughing young Circassian girl in a bright dress dancing the lezginka with a tambourine.", [[.3, .6], [.74, .5], [.52, .75]], "flicker")
def b36_bela_dancing_memory():
    fx_ = 700
    b = hut_interior(fx_, 640)
    b += rect(1030, 0, 570, 700, "#3a2438", 0, op(.5)) + glow(1260, 420, 460, "#ffb070", .45)
    b += rug(1290, 760, 300, "#7a2a38") + ghost(bela(1290, 770, 1.45, 1, dress="#c84a6a", arm=[(30, -20), (40, -100)], arm2=[(20, -10), (60, -90)]), .95) + tambourine(1350, 300, 36)
    b += ghost(pechorin(1500, 770, 1.1, -1, coat="#2f3850", arm=[(14, 60), (-20, 70)]), .7)
    b += felt(500, 820, 380, "#4a2a28") + hearth_fire(fx_, 720, 1.1)
    b += stool(420, 860, 130, 80) + maxim(440, 860, 1.5, 1, sit=True, hat=None, arm=[(40, 70), (100, 70)], tilt=10, coat="#59593e") + pipe(560, 700, 620, 700)
    b += glow(fx_, 700, 640, "#ff9a40", .28) + sparks(3, fx_, 640, 12)
    return svg(b)

def bundle(x, y, s=1.0, flip=1):
    """A woman wrapped in a cloak held across a saddle: a long pale bundle with a dark head of hair."""
    b = path("M-60 0 C-70 -30 -40 -52 0 -50 L70 -40 C86 -30 80 -6 60 4 Z", "#a89a88") + path("M-60 0 C-30 -10 20 -8 60 4", "none", "#7a6a5a", 4) + ell(-66, -22, 18, 16, "#15101a") + circ(-58, -26, 12, SKIN)
    return g(b, x, y, s, flip)


@pic("b38_bela_comforted", "In a small bright room an old officer sits beside a pale young Circassian girl in a black silk beshmet who holds a tambourine in her lap and sits proudly upright.", [[.55, .45], [.36, .5], [.5, .78]])
def b38_bela_comforted():
    b = wall("#a89a80", "#b8aa90", "#5a4030", 640) + window(180, 150, 290, 330, ("#a8d0ec", "#f4f0dc"), rain=False, garden=False, curtain="#b8a888")
    b += path("M180 480 L470 480 L1000 900 L-200 900 Z", "#fff0c0", e=op(.16))
    b += rect(1040, 160, 220, 260, "#5a4a3a", 4) + rect(1052, 172, 196, 236, "#8a7a62") + path("M1060 380 L1150 230 L1240 380 Z", "#6a5a46")
    b += rug(800, 820, 600, "#6a3a30")
    b += bed(860, 700, 620, "#6a5a7a", "#efe9dc")
    b += bela(1010, 640, 1.5, -1, sit=True, dress="#1c1a24", arm=[(20, 70), (-40, 76)], tilt=-4) + tambourine(930, 520, 40)
    b += stool(560, 800, 120, 76) + maxim(570, 800, 1.45, 1, sit=True, hat=None, arm=[(44, 70), (130, 40)], coat="#59593e", tilt=6)
    return svg(b)


@pic("b40_sentry_shoots_at_kazbich", "On a sunny rampart corner a sentry with a musket and a Circassian girl clinging to the old officer's arm look across a narrow river at a lone horseman on a grey horse.", [[.5, .6], [.85, .38], [.3, .62]])
def b40_sentry_shoots_at_kazbich():
    b = sky_gradient("#86b0d4", "#e4ecee") + clouds(6, 4, 40, 200, "#fff", .6) + tiny_mountain(330, "#7a8ca8", 8, 230, True) + tiny_mountain(400, "#4a6a58", 4, 140, False)
    b += hill(480, "#5e7a46", 3, 24) + path("M0 560 C300 540 700 580 1000 560 C1200 550 1400 570 1600 560 L1600 600 C1300 600 800 620 500 600 L0 620 Z", "#6a98b0")
    b += "".join(ell(300 + i * 200, 610 + (i % 2) * 14, 70, 26, "#3a5a32") for i in range(7))
    b += rider(kazbich, 330, 600, .42, -1, "#a8a8a8", .95, coat="#3a2c24")
    b += ground(620, "#7a9050", "#4e6a34", 5) + path("M-60 900 L-60 700 C300 640 900 650 1700 720 L1700 900 Z", "#7a6a48") + path("M-60 780 C400 700 1000 720 1700 790 L1700 900 L-60 900 Z", "#8a7a56")
    b += maxim(1020, 860, 1.4, -1, hat=None, arm=[(20, 70), (36, 50)], arm2=[(20, 60), (50, 90)])
    b += bela(830, 880, 1.4, -1, dress="#7a3c78", arm=[(-20, 60), (-50, 30)], arm2=[(20, 60), (-30, 20)])
    b += soldier(1330, 850, 1.45, -1, hat="cap", arm=[(30, 60), (60, 60)]) + line(1236, 880, 1236, 560, "#3a2418", 7) + path("M1236 560 l-6 -40 l12 0 Z", "#c8ccd4")
    return svg(b)


@pic("b43_pechorin_confession", "In the candlelight of a plain fortress room a young officer in a loose coat speaks quietly with his pipe to the plain old staff-captain across the table.", [[.34, .55], [.56, .62], [.74, .52]], "flicker")
def b43_pechorin_confession():
    b = wall("#4a4048", "#564c54", "#2e1c14", 640) + window(1220, 170, 220, 290, ("#0c1228", "#2a3560"), rain=False, garden=False, curtain="#3a2430") + stars(7, 14, 300)[:0]
    b += rect(190, 190, 180, 130, "#3a2e2a", 4) + rect(200, 200, 160, 110, "#6a5a48")
    b += rug(790, 830, 560, "#4a2430")
    b += table(800, 600, 360, 230, "#5a3c28") + candle(800, 590, 1.3) + cup(690, 596) + cup(920, 596)
    b += stool(470, 830, 120, 80) + pechorin(480, 830, 1.4, 1, sit=True, coat="#4a4258", arm=[(40, 70), (100, 50)], tilt=8) + pipe(610, 655, 660, 622)
    b += stool(1130, 830, 120, 80) + maxim(1130, 830, 1.4, -1, sit=True, hat=None, coat="#59593e", arm=[(40, 70), (80, 70)])
    b += light_pool(800, 800, 460, 40, "#ffd890", .2) + glow(800, 520, 520, "#ffb060", .22)
    return svg(b)


@pic("b44_hut_byron_drinkers", "Back at the refuge fire the narrator sets down his glass while the staff-captain shakes his head with a sly smile; a rifle and hunting gear hang on the stone wall.", [[.32, .62], [.62, .62], [.9, .3]], "flicker")
def b44_hut_byron_drinkers():
    fx_ = 400
    b = hut_interior(fx_, 600, "#32241c")
    b += rect(1180, 130, 260, 300, "#241812") + clipped(sky_gradient("#6a7ab0", "#f0c8a0", h=900), 1196, 146, 228, 268)
    b += path("M1000 200 L1000 440", "none", "#6a4a30", 10) + line(1000, 160, 1130, 330, "#3a2418", 12) + line(1000, 160, 1130, 330, "#8a8a92", 4) + path("M1020 330 q40 40 80 -10", "none", "#c79a4a", 6) + rect(1030, 340, 40, 70, "#5a3a28", 6)
    b += felt(800, 830, 520, "#4a2a28") + hearth_fire(fx_, 720, 1.0)
    b += stool(790, 860, 130, 76) + maxim(800, 860, 1.5, 1, sit=True, arm=[(40, 70), (100, 80)], tilt=-8, hat="papakha") + cup(1000, 880)
    b += stool(1230, 860, 130, 76) + narrator(1250, 860, 1.5, -1, sit=True, arm=[(40, 70), (50, 90)], tilt=6)
    b += rect(1060, 840, 16, 36, "#5a8a58", 3)
    b += glow(fx_, 680, 620, "#ff9a40", .3) + sparks(5, fx_, 600, 14)
    return svg(b)


@pic("b46_chase_across_steppe", "On a wide plain below the fortress ramparts two Russian horsemen race after a distant mountaineer on a lathered horse who holds a pale bundle across his saddle, dust and brushwood around.", [[.3, .72], [.76, .55], [.1, .48]])
def b46_chase_across_steppe():
    b = sky_gradient("#9ab8d4", "#f0e6c8") + clouds(11, 6, 50, 280, "#fff", .6) + tiny_mountain(330, "#8a98b0", 3, 150, True)
    b += hill(430, "#9a9456", 5, 18) + ground(470, "#a8a05a", "#6a6a3a", 4, "#8a8240") + fortress(510, 380, 190)
    b += tufts(8, 560, 880, 24, "#7a7236") + boulders(3, 6, 700, 880, ("#8a7a62", "#9a8a72"))
    b += "".join(ell(1000 + i * 70, 640, 70 - i * 6, 20, "#e8d8b0", op(.5)) for i in range(5)) + rider(kazbich, 1440, 640, .5, 1, "#8a6a44", .95, coat="#3a2c24") + bundle(1470, 520, .3, 1)
    b += "".join(ell(300 + i * 90, 790 + (i % 2) * 14, 110 - i * 8, 26, "#e8d8b0", op(.55)) for i in range(4))
    b += rider(pechorin, 840, 820, 1.2, 1, "#4a3a30", .78, hat="cap") + rider(maxim, 520, 860, 1.2, 1, "#6a3c24", .78)
    b += rect(0, 700, W, 200, "#c8a860", 0, op(.08))
    return svg(b)


def sick_girl(x, y):
    """A pale girl lying on pillows, head to the right, under a blanket (the hair spread on the pillow)."""
    b = ell(x + 20, y - 6, 80, 30, "#f0ece0") + f'<g transform="translate({x} {y-24}) rotate(-78)">' + head(0, 0, "#15101a", "long") + '</g>'
    b += path(f"M{x-60} {y-14} Q{x-300} {y-70} {x-420} {y-20} L{x-420} {y+30} L{x-60} {y+30} Z", "#6a6086") + path(f"M{x-60} {y-14} Q{x-300} {y-70} {x-420} {y-20}", "none", "#8a80a8", 6)
    return b


@pic("b47_ride_back_with_wounded_bela", "At dusk a crowd of soldiers waits at the fortress gate as two riders return slowly, one carrying a girl wrapped in a torn cloak before him on the saddle.", [[.62, .58], [.2, .6], [.5, .3]], "flicker")
def b47_ride_back_with_wounded_bela():
    b = sky_gradient("#2a2a58", "#a86a7a", "#f0a878") + tiny_mountain(430, "#3a3a62", 4, 160, True) + hill(520, "#2a2a38", 3, 16)
    b += fortress(600, 1000, 380, True) + ground(640, "#3a3a36", "#16161a", 4, "#2e2e28") + path("M280 900 L400 620 L760 620 L1100 900 Z", "#6a5a54", e=op(.8))
    b += lantern(250, 760, 1.4) + torch(560, 720, 1.2) + glow(380, 600, 300, "#ffb060", .4)
    for i, (xx, yy) in enumerate(((120, 810), (260, 830), (420, 800), (560, 830), (700, 810))):
        b += soldier(xx, yy, 1.1, 1, arm=[(20, 70), (30, 116)]) if i % 2 == 0 else cossack(xx, yy, 1.1, 1, arm=[(20, 70), (30, 116)])
    b += rider(maxim, 1360, 830, 1.0, -1, "#6a3c24", .8) + rider(pechorin, 1010, 850, 1.2, -1, "#3a2a24", .78, hat="papakha", cloak="#2a2018") + bundle(960, 700, 1.0, -1)
    return svg(b)


@pic("b49_bela_second_day_night", "In the sickroom at night a pale girl with huge eyes lies on the pillows, a young officer sits bowed beside the bed and a drained old staff-captain sits near a dim candle.", [[.3, .68], [.55, .6], [.8, .56]], "flicker")
def b49_bela_second_day_night():
    b = wall("#2c242c", "#382c38", "#1c1210", 640) + window(1220, 170, 220, 290, ("#050810", "#141c3a"), rain=False, garden=False, curtain="#2a1a24") + moon(1330, 270, 18)
    b += door(240, 620, 150, 320, "#3a2418", False) + rug(700, 850, 600, "#3a1c24")
    b += bed(560, 740, 640, "#4a4260", "#d8d2c4") + sick_girl(760, 690)
    b += stool(1000, 850, 110, 70) + pechorin(1000, 850, 1.45, -1, sit=True, coat="#2f3850", arm=[(30, 80), (60, 20)], tilt=16, arm2=[(20, 70), (70, 4)])
    b += table(1320, 720, 240, 160, "#4a3220") + candle(1320, 708, 1.2) + cup(1250, 714)
    b += stool(1440, 850, 110, 70) + maxim(1440, 850, 1.4, -1, sit=True, hat=None, arm=[(30, 70), (40, 90)], coat="#59593e", tilt=10)
    b += glow(1320, 700, 520, "#ffb060", .2) + rect(0, 0, W, H, "#0a0814", 0, op(.2))
    return svg(b)


@pic("b51_after_the_death_rampart", "Late in the day in the shade of the fortress rampart the old staff-captain stands with hands behind his back beside the young officer who sits on the ground drawing in the sand with a stick.", [[.4, .68], [.62, .62], [.3, .3]])
def b51_after_the_death_rampart():
    b = sky_gradient("#8a8ab0", "#f0b890", "#f8d8a8") + sun(1250, 470, 50, "#fff0c0") + tiny_mountain(400, "#6a6a98", 3, 220, True) + tiny_mountain(470, "#4a5070", 6, 140, False)
    b += hill(540, "#5a6a46", 3, 20) + path("M1000 540 C1200 540 1500 560 1700 580 L1700 640 L1000 640 Z", "#4a6a8a", e=op(.7))
    b += fortress(640, 700, 1180) + ground(700, "#6a7040", "#2e3224", 5, "#4a5230")
    b += path("M-100 900 L-100 730 C300 690 900 700 1700 760 L1700 900 Z", "#6a5a42") + path("M-100 900 L-100 800 C400 760 1000 780 1700 830 L1700 900 Z", "#5a4a36")
    b += rect(0, 700, W, 200, "#1c1830", 0, op(.2)) + ell(700, 880, 420, 22, "#2a1c28", op(.45))
    b += maxim(1020, 860, 1.45, -1, hat="papakha", arm=[(-4, 70), (-24, 90)], arm2=[(-4, 70), (-28, 100)])
    b += stool(640, 886, 150, 84, "#6a6258") + pechorin(640, 880, 1.4, 1, sit=True, coat="#2f3850", arm=[(40, 90), (110, 120)], tilt=18) + line(750, 900, 840, 876, "#5a3a22", 6)
    b += path("M780 890 q30 -14 60 4 q30 12 60 -6", "none", "#a08a64", 4, op(.7))
    b += conifer(70, 760, 330, ("#1c3024", "#264030"), 3) + conifer(1520, 740, 280, ("#1c3024", "#264030"), 4)
    return svg(b)
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())
