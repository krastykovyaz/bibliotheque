"""Block 4: chapters XII, XIII, XIV (the murids' room, Hadji Murat's tale to Loris-Melikov, Vorontsov's letter)."""
from hmlib import *

# ---------------------------------------------------------------- local helpers
def sh_(x, y, s=1.0, rx=70):
    return ell(x, y, rx * s, 11 * s, "#00000040")


def sitp(x, y, s, flip, hat="", deco="", dy=37, **k):
    """A seated man: the hat and the chest decoration are moved down to the seated head and shoulders."""
    return man(x, y, s, flip, sit=True, **k) + g(deco + hat, x, y + dy * s, s, flip)


def sit_hadji(x, y, s=1.0, flip=1, **k):
    return sitp(x, y, s, flip, papakha(.98), gazyrs(.98), coat="#3b2c24", trousers="#2a2220", hair="#5a3a22", style="short", beard=("#7a4a2a", 34), tall=.98, **k)


def sit_gamzalo(x, y, s=1.0, flip=1, **k):
    return sitp(x, y, s, flip, papakha(1.02, "#4a4642"), gazyrs(1.02), coat="#46403a", trousers="#2a2220", hair="#5a3a22", style="short", beard=("#b09064", 28), wide=.85, tall=1.02, **k)


def loris(x, y, s=1.0, flip=1, **k):
    return officer(x, y, s, flip, **{**dict(hair="#2a1c14", moust="#2a1c14"), **k})


def sit_loris(x, y, s=1.0, flip=1, **k):
    return sitp(x, y, s, flip, forage_cap(1.0), rect(-32, -258, 18, 7, "#cfd4d8") + rect(18, -258, 18, 7, "#cfd4d8"), dy=40, coat="#2e4034", trousers="#25282c",
                hair="#2a1c14", style="short", moust="#2a1c14", wide=.92, **k)


def sit_vorontsov(x, y, s=1.0, flip=1, **k):
    sh = -262 * 1.02
    d = rect(-34, sh + 6, 20, 8, GOLD) + rect(20, sh + 6, 20, 8, GOLD) + circ(10, sh + 52, 9, GOLD) + circ(-8, sh + 62, 6, "#c8d0e0")
    return sitp(x, y, s, flip, "", d, dy=38, coat="#2c3a30", trousers="#1e2428", hair="#e8e6e0", style="short", moust="#e8e6e0", wide=.82, tall=1.02, **k)


def divan(x, y, w, col="#8a4a3a", col2="#a05a46"):
    """A low divan (tahta) with cushions; y = top of the seat."""
    return rect(x, y - 90, w, 100, col, 22) + rect(x - 14, y, w + 28, 76, col2, 14) + rect(x - 14, y + 70, w + 28, 14, "#00000030") + \
        "".join(rect(x + 30 + k * 150, y - 70, 110, 66, ["#c9a468", "#3a4a6a", "#a8483a"][k % 3], 18, op(.9)) for k in range(max(1, int(w // 150))))


def saddle(x, y, s=1.0):
    return g(path("M-70 0 C-60 -50 -20 -64 0 -50 C20 -64 60 -50 70 0 Z", "#6a3a22") + path("M-46 -4 L46 -4", "none", "#8a5a3a", 6) + rect(-8, 0, 16, 90, "#4a2c1a", 4) + ell(0, 96, 30, 14, "#3a2a1c") +
             rect(-76, -6, 30, 12, "#2a2a2e", 3) + path("M-30 -70 Q0 -90 30 -70", "none", "#3a2a1c", 6), x, y, s)


def nail_wall(x, y):
    return circ(x, y, 7, "#2a2018")


def papers(x, y, w=150, s=1.0):
    return g(rect(0, 0, w, 10, "#f2ecda", 2) + rect(10, -8, w - 24, 10, "#e9e2cd", 2) + rect(4, -16, w - 14, 10, "#f6f1e2", 2), x, y, s)


def pot(x, y, s=1.0):
    return g(ell(0, 0, 54, 14, "#2a2220") + path("M-54 0 C-60 -70 60 -70 54 0 Z", "#3a3230") + ell(0, -42, 54, 12, "#1c1614") + path("M-62 -36 q-16 4 -4 18 M62 -36 q16 4 4 18", "none", "#2a2220", 8), x, y, s)


def tiflis_roofs(y, seed=3, n=16, col="#4a4254", col2="#6a5a60"):
    r = R(seed)
    out = ""
    for k in range(n):
        x = k * (W / n) + r.uniform(-20, 20)
        w, h = r.uniform(90, 160), r.uniform(50, 100)
        out += rect(x, y - h, w, h, r.choice([col, col2, "#5a5060"])) + path(f"M{x-10:.0f} {y-h:.0f} L{x+w/2:.0f} {y-h-r.uniform(26, 46):.0f} L{x+w+10:.0f} {y-h:.0f} Z", "#7a4a3a") + \
            rect(x + w * .3, y - h * .6, 14, 20, "#ffc873" if r.random() < .4 else "#2a2230")
    return out


# ================================================================ XII
def p401():
    """Hadji Murat listens to Vorontsov's gift watch strike; Loris-Melikov waits."""
    b = wall("#cdbd9a", "#bfae88", "#4a2c22", fy=650)
    b += rect(36, 190, 118, 460, "#4a3424", 6) + circ(130, 420, 7, GOLD) + carpet_wall(220, 170, 300, 230)
    b += window(1130, 110, 270, 320, sky=("#aeb8c2", "#dfe2e0"), rain=False, garden=False, curtain="#5a2a34")
    b += rug(800, 780, 540, "#6e2a2c") + divan(900, 570, 620) + glow(1270, 270, 420, "#fff2d0", .22)
    b += sh_(1230, 715, 1.4, 70)
    b += sit_loris(1230, 712, 1.45, -1, arm=[(34, 64), (64, 84)], arm2=[(10, 58), (30, 96)])
    b += g(rect(-22, 0, 52, 36, "#f2ecda", 3) + rect(-22, 0, 4, 36, "#8a3a30"), 1150, 700, 1.2)
    b += table(430, 600, 180, 150, "#6a3a2a") + samovar(430, 600, .5) + cup(500, 590, .9)
    b += sh_(650, 800, 1.6, 70)
    b += hadji(650, 800, 1.55, 1, arm=[(20, 54), (-12, -20)], tilt=7, burka=True)
    sh = -256.8
    b += g(circ(-12, sh - 14, 15, GOLD) + circ(-12, sh - 14, 10, "#f2e8c8") + path(f"M-12 {sh-14} L-12 {sh-20} M-12 {sh-14} L-7 {sh-12}", "none", "#3a2a1c", 2) + path(f"M-12 {sh+1} Q-26 {sh+40} -30 {sh+60}", "none", GOLD, 3), 650, 800, 1.55)
    return b


def p402():
    """The murids' room: Gamzalo and Khan-Magoma argue about Shamil, Loris-Melikov listens."""
    b = saklya_wall(640) + window(110, 150, 230, 260, sky=("#aeb8c2", "#dfe2e0"), rain=False, garden=False, curtain=None)
    b += rugs_floor(640) + saddle(1480, 420, 1.1) + nail_wall(1480, 372) + path("M1400 330 q30 40 60 0", "none", "#2a2018", 5)
    b += kinzhal_on_wall(840, 220) + glow(300, 300, 380, "#fff2d0", .22)
    # felt bench under the window, Gamzalo seated, braiding a bridle
    b += rect(120, 615, 290, 160, "#6a4a30", 8) + rect(110, 600, 310, 36, "#a8483a", 10) + rect(110, 600, 310, 8, "#d8b868")
    b += sh_(260, 800, 1.8, 60)
    b += sit_gamzalo(262, 760, 1.5, 1, arm=[(34, 70), (70, 112)], arm2=[(14, 66), (50, 120)])
    b += path("M356 600 C420 640 470 660 520 700", "none", "#5a3a22", 7) + path("M356 604 C410 660 430 690 440 740", "none", "#3a2a1c", 5)
    b += sh_(690, 800, 1.5)
    b += magoma(690, 800, 1.5, -1, arm=[(-30, 54), (-60, 24)], arm2=[(-4, 54), (-18, 100)])
    b += sh_(1000, 800, 1.5)
    b += loris(1010, 800, 1.5, -1, arm=[(-12, 62), (-34, 40)], arm2=[(-4, 60), (-4, 110)])
    b += g(rect(-64, -190, 30, 5, "#f2ecda") + circ(-64, -190, 3, "#ff9a3a"), 1010, 800, 1.5)
    b += sh_(1260, 800, 1.5)
    b += eldar(1250, 800, 1.5, 1, arm=[(30, 50), (70, 6)], arm2=[(20, 54), (56, 22)])
    b += path("M1330 640 q40 20 80 -4", "none", "#e8e2d0", 8)
    return b


def p403():
    """Loris-Melikov watches Hanefi bring the rice; the hearth, Gamzalo glaring from the corner."""
    b = saklya_wall(640) + hearth(1260, 640, 1.5) + pot(1180, 560, 1.0) + glow(1260, 540, 520, "#ff9a3a", .28)
    b += rect(120, 150, 210, 250, "#2a2230", 10) + rect(110, 140, 230, 16, "#3a2a1c") + rect(110, 396, 230, 16, "#3a2a1c") + glow(225, 270, 200, "#ffd8a0", .25)
    b += rect(200, 560, 400, 150, "#6a4a30", 8) + rect(190, 545, 420, 36, "#7a3a34", 10)
    b += sh_(400, 800, 1.3, 70) + sit_gamzalo(380, 700, 1.3, 1, arm=[(34, 70), (70, 112)])
    b += path("M440 596 C500 640 540 650 580 690", "none", "#5a3a22", 6)
    b += g(path("M0 0 L54 -14 L52 -24 L2 -10 Z", "#8a8478"), 380, 560, 1.0)
    b += sh_(680, 810, 1.6)
    b += loris(660, 810, 1.6, 1, arm=[(20, 54), (50, 30)], arm2=[(-4, 60), (-6, 112)])
    b += sh_(1000, 810, 1.7, 80)
    b += khanefi(1010, 810, 1.7, -1, arm=[(-30, 56), (-56, 74)], arm2=[(-6, 64), (-30, 100)])
    b += g(ell(-60, -190, 46, 12, "#e8e2d0") + path("M-100 -190 C-96 -150 -24 -150 -20 -190 Z", "#dfe3ea") + ell(-60, -196, 36, 8, "#f6efd8"), 1010, 810, 1.7)
    b += smoke(1240, 360, 4, 6, "#d8d4cc", .4)
    return b


# ================================================================ XIII
def p404():
    """The tale begins: Hadji Murat on the divan, Loris-Melikov with his notebook, evening lamp."""
    b = wall("#bfae86", "#b09e78", "#3a2218", fy=650) + carpet_wall(150, 150, 330, 230)
    b += window(1120, 100, 260, 330, sky=("#4a4a78", "#e8a070"), rain=False, garden=False, curtain="#5a2a34") + rug(800, 790, 560, "#6e2a2c")
    b += divan(180, 560, 640) + sh_(520, 690, 1.5)
    b += sit_hadji(520, 665, 1.55, 1, arm=[(34, 40), (70, 12)], arm2=[(10, 64), (46, 106)], burka=False) if False else sit_hadji(520, 665, 1.55, 1, arm=[(34, 40), (70, 12)], arm2=[(10, 64), (46, 106)])
    b += table(930, 640, 150, 130, "#4a2c22") + lamp(930, 640, .8) + papers(870, 636, 120, .5)
    b += sh_(1250, 800, 1.2) + g(rect(-60, -100, 120, 14, "#5a3a2a", 6) + rect(-50, -86, 12, 86, "#3a2418") + rect(36, -86, 12, 86, "#3a2418"), 1250, 800, 1.2)
    b += sit_loris(1250, 700, 1.2, -1, arm=[(-4, 60), (-30, 96)], arm2=[(-12, 62), (-34, 106)])
    b += g(rect(-60, -30, 48, 34, "#f2ecda", 3) + rect(-60, -30, 4, 34, "#6a3a30"), 1250, 700, 1.2) if False else ""
    b += g(rect(-48, -10, 44, 32, "#f2ecda", 3) + rect(-48, -10, 4, 32, "#6a3a30"), 1215, 700, 1.0)
    return b


def p405():
    """Hadji Murat riding to Tselmes, Avars following; the aul on the ridge."""
    b = sky("day") + mountains(540, seed=4) + hill(600, "#8a8a62", 5, 24) + aul(1180, 650, 1.0, seed=9) + hill(690, "#6e7a4e", 7, 20)
    b += mist(560, 80, .3, 3)
    b += forest(700, 8, 5, h0=170, x0=0, x1=300)
    b += tufts(4, 700, 880, 40, "#4e5c3a")
    b += sh_(300, 840, 2.4, 90) + rider(300, 840, 1.25, 1, hadji, "#5a3a26", arm=[(14, 58), (60, 30)])
    b += rider(640, 790, .95, 1, murid, "#3a2a22", beard=("#16100c", 36)) + rider(880, 760, .8, 1, eldar, "#2a2220")
    b += smoke(150, 840, 3, 4, "#cfc2a0", .3)
    return b


def p406():
    """The yellowed letters of General Klugenau: Loris-Melikov reads by candle, Hadji Murat stands by."""
    b = wall("#a8987a", "#9a8a6c", "#2e1c14", fy=650) + rect(1180, 150, 300, 420, "#2a2230", 8) + glow(1330, 360, 260, "#f2e0b0", .12)
    b += rug(800, 800, 520, "#5a2a2a")
    b += g(rect(-70, -20, 140, 22, "#2a1a14", 8) + path("M-60 -20 C-50 -70 50 -70 60 -20 Z", "#7a5a3a") + circ(0, -58, 6, GOLD), 300, 820, 1.2)
    b += table(900, 560, 300, 190, "#3a2a22") + candle(960, 556, 1.2) + papers(850, 546, 100, .8)
    b += sh_(560, 800, 1.4, 70)
    b += sit_loris(560, 800, 1.4, 1, seat="#3a2418", arm=[(44, 40), (88, -6)], arm2=[(22, 58), (60, 80)])
    b += g(rect(80, -318, 70, 92, "#f2ecda", 2) + circ(116, -240, 8, "#a8302a") + rect(80, -318, 70, 6, "#d8cfb4"), 560, 800, 1.4)
    b += sh_(1230, 810, 1.7, 80) + hadji(1230, 810, 1.7, -1, arm=[(-20, 60), (-40, 90)], arm2=[(-10, 60), (-10, 108)])
    b += g(rect(-46, -150, 44, 56, "#efe6cc", 2) + circ(-24, -96, 6, "#a8302a"), 1280, 810, 1.7) if False else ""
    return b


def p407():
    """Hadji Murat's band galloping along a ridge at dawn: the raids."""
    b = sky("dawn") + glow(1100, 420, 520, "#ffe0a0", .6) + mountains(560, ("#8a7a9a", "#6a6288", "#4a4670"), seed=6) + hill(660, "#5a5a4a", 4, 24) + forest(700, 7, 6, h0=150, x0=700, x1=1600)
    b += hill(760, "#6a6a46", 9, 20) + tufts(6, 790, 890, 50, "#4a5030")
    b += mist(640, 60, .35, 2)
    b += rider(1180, 735, .7, -1, murid, "#2a2220", beard=("#16100c", 36)) + rider(980, 765, .85, -1, eldar, "#3a2a22") + rider(760, 790, 1.0, -1, gamzalo, "#6a4a30")
    b += sh_(430, 845, 2.6, 90) + rider(430, 850, 1.3, -1, hadji, "#4a2e1e", arm=[(14, 58), (60, 30)])
    b += smoke(900, 790, 4, 2, "#cfc2a0", .35) + smoke(1200, 750, 3, 5, "#cfc2a0", .3)
    return b


# ================================================================ XIV
def p408():
    """Vorontsov writes his French letter to the minister at his desk on a December night."""
    b = wall("#3a3a46", "#32323e", "#2a1a14", fy=650) + rect(120, 100, 460, 380, "#e8dcb8", 6) + "".join(rect(120, 120 + k * 60, 460, 4, "#00000012") for k in range(6))
    b += path("M180 380 C220 320 300 360 360 300 C420 260 480 300 520 220 L540 400 L180 440 Z", "#a8b08a") + path("M230 220 C300 180 380 200 440 160 L500 240 C420 260 360 250 300 290 Z", "#8a7a6a") + circ(380, 300, 7, "#a8302a")
    b += rect(104, 84, 492, 14, "#4a3424") + rect(104, 484, 492, 14, "#4a3424")
    b += window(1160, 90, 250, 340, sky=("#0e1426", "#2a3558"), rain=False, garden=False, curtain="#4a2430") + stars(5, 20, 400) * 0
    b += rug(800, 810, 600, "#4a2226") + rect(650, 562, 600, 28, "#3a2418", 6) + rect(670, 590, 560, 220, "#2e1a12") + rect(690, 610, 240, 170, "#3a2418") + rect(960, 610, 240, 170, "#3a2418")
    b += papers(780, 560, 220, 1.0) + lamp(1090, 562, .95) + g(path("M0 0 L30 -90 L24 -96 L-6 -6 Z", "#f2ecda"), 1150, 560, .7)
    b += g(rect(-60, -110, 120, 14, "#4a2a22", 6) + rect(-56, -100, 12, 100, "#2a1a14") + rect(44, -100, 12, 100, "#2a1a14") + rect(-62, -300, 14, 200, "#4a2a22", 6), 480, 800, 1.3)
    b += sh_(500, 800, 1.5)
    b += sit_vorontsov(500, 790, 1.25, 1, arm=[(46, 70), (110, 78)], arm2=[(26, 74), (80, 92)], tilt=10)
    return b


def p409():
    """Hadji Murat before Vorontsov in the study: the family in Shamil's hands."""
    b = wall("#c8b88e", "#baa87c", "#4a2c22", fy=650)
    b += window(1180, 100, 270, 330, sky=("#aeb8c2", "#dfe2e0"), rain=False, garden=False, curtain="#4a2430")
    b += rect(150, 120, 380, 300, "#e8dcb8", 6) + path("M180 360 C230 300 300 340 360 290 C420 250 470 290 500 220 L506 380 L180 400 Z", "#a8b08a") + path("M220 210 C290 170 380 190 440 150 L490 230 C410 250 350 240 290 280 Z", "#8a7a6a")
    b += rect(136, 106, 408, 14, "#4a3424") + rect(136, 420, 408, 14, "#4a3424")
    b += rug(800, 800, 640, "#6e2a2c") + rect(300, 600, 440, 24, "#3a2418", 6) + rect(320, 624, 400, 160, "#2e1a12") + papers(430, 598, 200, 1.0)
    b += sh_(520, 790, 1.4) + g(rect(-60, -110, 120, 14, "#4a2a22", 6) + rect(-56, -100, 12, 100, "#2a1a14") + rect(44, -100, 12, 100, "#2a1a14") + rect(-62, -300, 14, 200, "#4a2a22", 6), 330, 790, 1.2)
    b += sit_vorontsov(330, 780, 1.2, 1, arm=[(40, 66), (96, 70)], arm2=[(16, 68), (60, 96)])
    b += sh_(1000, 820, 1.7, 80) + hadji(1000, 830, 1.75, -1, arm=[(-14, 60), (-4, 20)], arm2=[(-10, 62), (-26, 108)])
    b += sh_(1370, 820, 1.4) + loris(1380, 820, 1.4, -1, arm=[(-10, 62), (-22, 96)])
    return b


def p410():
    """Vorontsov at the window at dusk, thinking of the responsibility; the roofs of Tiflis."""
    b = rect(0, 0, W, H, "#2e2a38") + rect(760, 80, 760, 580, "#2a1a14", 10) + vgrad(786, 106, 708, 528, "#4a4a78", "#e8a070") + glow(1140, 480, 300, "#ffd8a0", .45)
    b += g(mountains(330, ("#6a6a8c", "#54547a", "#3e3c64"), seed=2, amp=80, w=708), 786, 106) if False else ""
    b += path("M786 520 L900 400 L1020 470 L1140 380 L1280 460 L1400 400 L1494 470 L1494 634 L786 634 Z", "#4a4670") + path("M786 560 L960 480 L1120 540 L1300 490 L1494 550 L1494 634 L786 634 Z", "#3a3660")
    b += g(tiflis_roofs(130, 4, 9), 786, 504, .78)
    b += line(1140, 106, 1140, 634, "#2a1a14", 12) + line(786, 330, 1494, 330, "#2a1a14", 10) + rect(740, 640, 780, 22, "#3a261c", 6)
    b += path("M700 70 C740 300 740 460 720 700 L600 700 C640 460 640 300 600 70 Z", "#4a2430") + path("M1580 70 C1540 300 1540 460 1560 700 L1680 700 C1640 460 1640 300 1680 70 Z", "#4a2430")
    b += rect(0, 700, W, 200, "#2a1814") + rug(600, 810, 620, "#4a2226")
    b += rect(80, 620, 380, 26, "#3a2418", 6) + rect(100, 646, 340, 200, "#2e1a12") + papers(150, 616, 200, 1.0) + lamp(400, 618, .8) + glow(500, 440, 520, "#ffc873", .2)
    b += sh_(830, 830, 1.6) + vorontsov(820, 835, 1.8, 1, arm=[(-4, 66), (-24, 96)], arm2=[(-2, 66), (-30, 100)])
    return b


def p411():
    """Hadji Murat, Loris-Melikov and the Cossack escort riding out of Tiflis on the road east."""
    b = sky("grey") + mountains(480, ("#8a94a8", "#6e7890", "#566078"), seed=8, amp=150) + hill(520, "#8a8466", 3, 24) + mist(520, 70, .35, 5)
    b += path("M-40 640 C300 600 600 560 900 600 C1200 640 1400 660 1700 640 L1700 900 L-40 900 Z", "#9a926e") + path("M-40 700 C300 650 700 640 1000 670 C1300 700 1500 720 1700 700 L1700 790 C1400 790 1000 780 700 790 C300 800 0 800 -40 790 Z", "#b6ac86")
    b += tufts(8, 660, 880, 40, "#6a7048")
    for k in range(6):
        b += rider(1500 - k * 130, 700 + k * 4, .55, -1, cossack, "#3a2a22")
    b += sh_(590, 840, 2.4, 90) + rider(590, 845, 1.15, -1, loris, "#6a4a30", hat=None)
    b += sh_(330, 855, 2.6, 90) + rider(330, 860, 1.3, -1, hadji, "#4a2e1e")
    b += smoke(1650, 700, 3, 2, "#cfc2a0", .3)
    return b


# ---------------------------------------------------------------- extra figures for the PDF
def p412():
    b = rect(0, 0, W, H, "#4a2a26") + vgrad(0, 0, W, 500, "#5a3a30", "#3a2420") + glow(800, 420, 700, "#ffd8a0", .3)
    b += path("M0 560 L1600 540 L1600 900 L0 900 Z", "#6e2a2c") + path("M0 560 L1600 540", "none", GOLD, 6)
    b += path("M600 560 C650 700 760 720 800 640 C830 720 950 700 1000 560", "none", GOLD, 6)
    b += circ(800, 600, 150, GOLD) + circ(800, 600, 128, "#f2e8c8") + circ(800, 600, 128, "none", f'stroke="#8a6a30" stroke-width="5"')
    for k in range(12):
        a = k * math.pi / 6
        b += line(800 + 108 * math.cos(a), 600 + 108 * math.sin(a), 800 + 120 * math.cos(a), 600 + 120 * math.sin(a), "#3a2a1c", 5)
    b += line(800, 600, 800, 510, "#2a2018", 7) + line(800, 600, 856, 628, "#2a2018", 5) + circ(800, 600, 9, "#2a2018")
    b += rect(780, 430, 40, 24, GOLD, 6) + circ(800, 410, 22, "none", f'stroke="{GOLD}" stroke-width="9"')
    b += g(path("M0 0 L90 -16 L88 -26 L2 -10 Z", "#cfd4d8") + rect(-34, -12, 40, 14, "#5a3a22", 4) + rect(2, -16, 8, 20, GOLD), 300, 800, 1.6)
    b += candle(1260, 640, 1.4)
    return b


def p413():
    b = saklya_wall(640) + rugs_floor(640) + glow(800, 300, 520, "#ffc873", .2)
    b += saddle(560, 330, 1.7) + nail_wall(560, 270) + g(path("M0 0 C-30 60 -10 130 -30 200 M0 0 C30 60 10 130 30 200", "none", "#3a2a1c", 8) + circ(0, 0, 34, "none", 'stroke="#3a2a1c" stroke-width="8"') + circ(0, 210, 10, GOLD), 830, 290, 1.1)
    b += nail_wall(830, 286) + kinzhal_on_wall(1060, 330) + kinzhal_on_wall(1090, 250) + carpet_wall(1220, 150, 280, 200)
    b += rect(500, 640, 560, 70, "#6a4a30", 8) + g(path("M-70 0 C-60 -50 70 -50 80 0 Z", "#2a2220") + path("M-40 -30 L40 -30", "none", GOLD, 5), 780, 660, 1.4)
    return b


def p414():
    b = rect(0, 0, W, H, "#2a1c1c") + glow(900, 500, 700, "#ffc873", .3) + path("M0 540 L1600 520 L1600 900 L0 900 Z", "#3a2418")
    b += path("M380 640 L560 360 L1180 340 L1260 660 Z", "#f2ecda") + path("M380 640 L560 360 L1180 340 L1260 660 Z", "none", "#d8cfb4", 4)
    for k in range(7):
        b += path(f"M{590 + k * 8} {400 + k * 36} Q{860} {394 + k * 36} {1150 - k * 4} {392 + k * 38}", "none", "#8a8070", 3, op(.6))
    b += circ(1010, 590, 26, "#a8302a") + circ(1010, 590, 16, "none", 'stroke="#7a1c1c" stroke-width="3"')
    b += g(path("M0 0 L260 -160 L270 -148 L16 14 Z", "#efe6cc") + path("M260 -160 L330 -230 L300 -140 Z", "#d8cfb4") + path("M-4 4 L-20 10 L0 16 Z", "#2a2018"), 1100, 800, 1.0)
    b += candle(1380, 560, 1.6) + g(rect(-24, -50, 48, 50, "#2a2230", 6) + ell(0, -50, 24, 7, "#0e0a10") + rect(-6, -80, 12, 36, "#2a2018"), 330, 560, 1.0)
    return b


# ---------------------------------------------------------------- contract
SCENES = [
    ("XII", 1, "401_watch_prayer"), ("XII", 13, "402_murids_room"), ("XII", 34, "403_hanefi_rice"),
    ("XIII", 1, "404_tale_begins"), ("XIII", 12, "405_ride_to_tselmes"), ("XIII", 19, "406_klugenau_letters"), ("XIII", 26, "407_raids_ridge"),
    ("XIV", 1, "408_vorontsov_writes"), ("XIV", 3, "409_before_vorontsov"), ("XIV", 4, "410_vorontsov_doubts"), ("XIV", 7, "411_escort_east"),
]
FUNCS = {"401_watch_prayer": p401, "402_murids_room": p402, "403_hanefi_rice": p403, "404_tale_begins": p404, "405_ride_to_tselmes": p405, "406_klugenau_letters": p406,
         "407_raids_ridge": p407, "408_vorontsov_writes": p408, "409_before_vorontsov": p409, "410_vorontsov_doubts": p410, "411_escort_east": p411,
         "412_watch_still": p412, "413_saddle_wall": p413, "414_letter_desk": p414}
ALT = {
    "401_watch_prayer": "Hadji Murat holds Vorontsov's gold watch to his ear and smiles as it chimes, while Loris-Melikov waits on the divan in the sunlit guest room.",
    "402_murids_room": "In the murids' room Gamzalo braids a bridle on a bench, Khan-Magoma laughs, Eldar cleans a saddle, and Loris-Melikov listens, cigarette in hand.",
    "403_hanefi_rice": "By the hearth the hairy Hanefi carries a bowl of rice to the room while Loris-Melikov questions him and Gamzalo watches darkly from his bench.",
    "404_tale_begins": "Hadji Murat sits on the divan in the evening lamplight telling his story, gesturing, while Loris-Melikov sits opposite with a notebook on his knee.",
    "405_ride_to_tselmes": "Hadji Murat on a brown horse leads two Avar riders along a mountain track toward a hill village under snowy peaks in clear daylight.",
    "406_klugenau_letters": "By candlelight Loris-Melikov reads a yellowed letter with a red seal at a table while Hadji Murat stands by in silence beside a leather saddlebag.",
    "407_raids_ridge": "At dawn Hadji Murat and four horsemen gallop along a ridge toward the low sun, dust rising behind them, mountains in violet haze.",
    "408_vorontsov_writes": "Old Count Vorontsov in uniform writes a letter at his desk by lamplight at night, a map of the Caucasus on the wall behind him.",
    "409_before_vorontsov": "In Vorontsov's study Hadji Murat stands before the seated count, hand on his chest, pleading about his family, with Loris-Melikov beside him.",
    "410_vorontsov_doubts": "Count Vorontsov stands alone at a tall window at dusk, hands at his sides, looking over the roofs of Tiflis and distant mountains, deep in thought.",
    "411_escort_east": "Hadji Murat and Loris-Melikov ride at the head of a column of Cossacks along a winter road leaving Tiflis, grey hills and pale mountains beyond.",
    "412_watch_still": "A gold pocket watch with a chain lies on a red cloth beside a dagger, candle glowing, the gift from Vorontsov that Hadji Murat loved.",
    "413_saddle_wall": "A saddle, a bridle and two daggers hang on the stone wall of the murids' room above a felt rug and a bundle of cloaks.",
    "414_letter_desk": "A folded letter with a red wax seal and a quill pen lie on a dark desk in candlelight, the letter the old count wrote.",
}
FX = {"404_tale_begins": "flicker", "406_klugenau_letters": "flicker", "408_vorontsov_writes": "flicker", "403_hanefi_rice": "flicker", "414_letter_desk": "flicker"}
FOCUS = {
    "401_watch_prayer": [[.42, .4], [.76, .55], [.28, .3]],
    "402_murids_room": [[.17, .62], [.43, .5], [.78, .55]],
    "403_hanefi_rice": [[.62, .5], [.42, .55], [.25, .72]],
    "404_tale_begins": [[.33, .55], [.58, .6], [.78, .6]],
    "405_ride_to_tselmes": [[.2, .6], [.72, .45], [.45, .7]],
    "406_klugenau_letters": [[.43, .62], [.8, .6], [.62, .55]],
    "407_raids_ridge": [[.27, .65], [.7, .45], [.5, .7]],
    "408_vorontsov_writes": [[.33, .65], [.7, .6], [.28, .35]],
    "409_before_vorontsov": [[.62, .55], [.22, .65], [.85, .6]],
    "410_vorontsov_doubts": [[.52, .6], [.72, .4], [.25, .6]],
    "411_escort_east": [[.2, .62], [.37, .6], [.8, .55]],
}
PART_ART = {"XII": "402_murids_room", "XIII": "404_tale_begins", "XIV": "408_vorontsov_writes"}
FIGS = [("412_watch_still", "Vorontsov's gift: the watch that chimed", "Подарок Воронцова: часы, которые били"),
        ("413_saddle_wall", "The murids' wall: saddle, bridle, daggers", "Стена мюридов: седло, уздечка, кинжалы"),
        ("414_letter_desk", "The letter at the desk", "Письмо на столе")]
