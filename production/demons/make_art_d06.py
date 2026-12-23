#!/usr/bin/env python3
"""Demons, pictures d06: 2.IX, 2.X, 3.I. Run: python3 make_art_d06.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def crowd_back(seed, n, x0, x1, y0, y1, s0=.3, s1=.5, cols=None):
    """Rows of small figures seen from behind/side; deeper rows are higher and smaller."""
    r = R(seed); cols = cols or ["#4a4a52", "#6a5a4a", "#3a4452", "#7a6a5a", "#5a4048", "#8a7a68", "#3c3c44"]
    pts = sorted(((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    out = ""
    for x, y in pts:
        k = (y - y0) / max(1, (y1 - y0)); s = s0 + (s1 - s0) * k
        c = r.choice(cols); hair = r.choice(["#2a1c14", "#5a3a24", "#b8b0a0", "#e2b45c", "#16121a"])
        if r.random() < .35:
            out += woman(x, y, s, r.choice([1, -1]), dress=c, hair=hair, style=r.choice(["bun", "bun", "short"]))
        else:
            out += man(x, y, s, r.choice([1, -1]), coat=c, hair=hair, style=r.choice(["short", "short", "bald"]))
    return out

def peasants(seed, n, x0, x1, y0, y1, s0=.28, s1=.5):
    r = R(seed); out = ""
    pts = sorted(((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    for x, y in pts:
        k = (y - y0) / max(1, (y1 - y0)); s = s0 + (s1 - s0) * k
        out += peasant(x, y, s, r.choice([1, -1]), coat=r.choice(["#7a746a", "#6a665c", "#5a5a58", "#8a7e6a", "#4a4640"]))
    return out

def column(x, y0, y1, w=44, col="#e6dcc4"):
    return rect(x - w / 2, y0, w, y1 - y0, col) + rect(x - w / 2 - 8, y0, w + 16, 20, "#d2c6a8") + rect(x - w / 2 - 8, y1 - 20, w + 16, 20, "#d2c6a8") + rect(x + w * .15, y0 + 20, w * .22, y1 - y0 - 40, "#00000018")

def chandelier(x, y, s=1.0):
    b = line(0, -200, 0, 0, "#6a5a3a", 4) + ell(0, 6, 70, 12, GOLD)
    for dx in (-60, -30, 0, 30, 60):
        b += rect(dx - 3, -22, 6, 26, "#f4efe2") + circ(dx, -30, 6, "#ffd27a")
    b += path("M-70 6 Q0 70 70 6", "none", GOLD, 4) + circ(0, 40, 8, GOLD)
    return glow(x, y, 220 * s, "#ffd890", .5) + g(b, x, y, s)

def fete_hall(sky_a="#cfe0ee", sky_b="#e6eef0", floor_a="#b8935a", floor_b="#7a5a34", wall_="#efe6cf"):
    b = rect(0, 0, W, 560, wall_) + rect(0, 520, W, 60, "#d8cdb0") + vgrad(0, 560, W, 340, floor_a, floor_b)
    for i in range(-6, 22):
        b += line(800 + (i * 150 - 800) * .35, 560, i * 150, 900, "#00000030", 3)
    for x in (270, 640, 960, 1330):                              # tall windows
        b += rect(x - 70, 100, 140, 330, "#b09a6a", 6) + vgrad(x - 58, 112, 116, 306, sky_a, sky_b) + line(x, 112, x, 418, "#b09a6a", 8) + line(x - 58, 230, x + 58, 230, "#b09a6a", 8)
        b += path(f"M{x-70} 94 Q{x} 40 {x+70} 94 Z", "#c8b888")
    return b

def platform(x0, x1, y, col="#6a4a2c"):
    return rect(x0, y, x1 - x0, 46, col) + rect(x0, y, x1 - x0, 10, "#8a6a40") + rect(x0 - 14, y + 46, x1 - x0 + 28, 14, "#3a2818")

def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def shelves(x, y, w, h, seed=2):
    r = R(seed)
    b = rect(x, y, w, h, "#3a281c")
    for k in range(4):
        yy = y + k * h / 4
        b += rect(x, yy, w, 12, "#6a4a2c")
        for j in range(int(w // 70)):
            cx = x + 20 + j * 70 + r.uniform(-6, 6)
            b += rect(cx, yy - r.uniform(34, 62), r.uniform(38, 58), 52, r.choice(["#8a7a5a", "#6a5a4a", "#9a6a4a", "#7a8a8a", "#a89870"]), 4) if k > 0 else ""
    return b


def shrine(x, y, s=1.0, lit=True):
    """The icon-case with its little red lamp; (x, y) = bottom centre."""
    b = rect(-110, -330, 220, 330, "#3a2414", 8) + rect(-96, -316, 192, 290, "#5a3a1c")
    for i, (ix, iy) in enumerate(((-52, -270), (52, -270), (0, -170))):
        b += rect(ix - 38, iy - 10, 76, 100, "#c8a050", 6) + rect(ix - 30, iy - 2, 60, 84, "#6a4a30") + circ(ix, iy + 30, 14, "#d8b090") + path(f"M{ix-26} {iy+84} C{ix-20} {iy+50} {ix+20} {iy+50} {ix+26} {iy+84} Z", "#2a3a6a")
    b += line(0, -330, 0, -380, "#8a6a30", 3) + path("M-14 -378 L14 -378 L8 -352 L-8 -352 Z", "#a02830") + circ(0, -362, 5, "#ffd070")
    return (glow(x, y - 360 * s, 280 * s, "#ff7a50", .45) if lit else "") + g(b, x, y, s)


# ------------------------------------------------------------ pictures
def stepan_samovar():
    b = wall("#8a7a5a", "#7a6a4a", "#4a3020", 640)
    b += window(130, 150, 250, 330, sky=("#8a949c", "#b6bcc0"), rain=False, curtain="#5a2c34")
    b += shelves(1200, 110, 360, 420, 5)
    b += shrine(960, 600, .82)                                    # icon-case with the little red lamp, just lit
    b += rug(760, 800, 520, "#5a2a2c")
    b += sofa(620, 690, 460, "#4a3a56")
    b += table(1370, 640, 260, 160, "#7a5a3a") + samovar(1340, 640, 1.0) + cup(1440, 636, 1.0)
    b += stepan(590, 690, 1.45, -1, sit=True, arm=[(-20, 60), (-40, 20)], arm2=[(10, 70), (-10, 110)])   # lying back, a wet towel to the head
    b += ell(560, 400, 38, 14, "#f0ece0", op(.9))                  # the towel
    b += baba(1150, 700, 1.5, -1, arm=[(10, -40), (30, -110)])      # Nastasya on tiptoe by the lamp
    b += man(280, 700, 1.45, 1, coat="#3a4a5a", hair="#5a3a24", arm=[(24, 70), (50, 100)])
    return b

def workmen_square():
    b = vgrad(0, 0, W, 520, "#8e98a2", "#b6bcbc", "#d6d2c2")
    b += ell(260, 130, 220, 44, "#ffffff", op(.5)) + ell(1180, 90, 260, 40, "#ffffff", op(.45))
    b += hill(470, "#7e8a70", 3, 14) + rect(0, 480, W, 420, "#a8a08a")
    b += tree(120, 520, 240, seed=4, leaf=("#6a7a4a", "#7a8a52", "#5a6a40")) + tree(1500, 520, 260, seed=7, leaf=("#6a7a4a", "#7a8a52", "#5a6a40"))
    b += house(800, 500, 1.9, "#e2d6b4", "#4a7a5a") + rect(740, 470, 120, 30, "#b8a880") + rect(700, 480, 200, 20, "#b0a07a")   # the governor's house with its steps
    b += "".join(rect(600 + i * 52, 380 + (0 if i % 2 else 0), 24, 90, "#f0e6c8") for i in range(0)) 
    b += tufts(2, 600, 880, 40, "#8a8460")
    b += peasants(11, 120, 130, 1470, 600, 880, .26, .5)
    b += man(540, 590, .55, 1, coat="#2a3a5a", hair="#16121a")      # a police officer, small, at the edge
    b += lembke(850, 560, .5, 1)                                  # tiny at the top of the steps
    return b

def lembke_waiting():
    b = wall("#d8c9a2", "#c8b98e", "#6a4a2c", 620)
    b += window(150, 130, 260, 330, sky=("#8e98a2", "#bcc2c0"), rain=False, curtain="#2c4a3a")
    b += rect(1230, 120, 190, 440, "#4a3024", 6) + rect(1246, 136, 158, 190, "#5a3c2c") + rect(1246, 346, 158, 190, "#5a3c2c")   # the tall door to the study
    b += frame(660, 140, 230, 150, "#4a5a50")
    b += rug(800, 790, 560, "#5a2a2c")
    b += lembke(1090, 700, 1.7, -1, arm=[(-30, 50), (-60, 30)], coat="#2c4a34")
    b += servant(1300, 700, 1.3, -1, coat="#3a3a40")                  # the chief of police / the clerk with a face of no contrition
    b += stepan(520, 700, 1.7, 1, arm=[(30, 50), (60, 20)])         # majestic bow
    b += man(260, 700, 1.4, 1, coat="#3a4a5a", hair="#5a3a24")
    return b

def drawing_room():
    b = wall("#d6bfa0", "#c0a784", "#5a3a2a", 640)
    b += window(1240, 130, 230, 340, sky=("#8a98a8", "#c0c6c4"), rain=False, curtain="#6a3a4a")
    b += frame(200, 130, 230, 160, "#4a5a50") + frame(520, 150, 180, 130, "#5a4a3a")
    b += rug(760, 800, 620, "#6a2a34")
    b += sofa(620, 700, 560, "#7a4a5a")
    b += yulia(480, 700, 1.5, 1, sit=True, arm=[(20, 60), (40, 40)])
    b += varvara(690, 700, 1.5, 1, sit=True)
    b += table(1030, 640, 220, 150, "#b08a5a") + cup(1000, 636) + cup(1070, 636) + lamp(1030, 560, .7, "#d8844a", halo=False)
    b += karmazinov(1010, 790, 1.55, -1, arm=[(30, 56), (60, 20)])
    b += stepan(310, 790, 1.5, 1, arm=[(30, 52), (56, 10)])
    b += lembke(1280, 780, 1.4, -1)
    b += stavrogin(1470, 790, 1.55, -1) 
    return b

def fete_part():
    b = fete_hall()
    for x in (130, 470, 800, 1150, 1470): b += column(x, 80, 580, 50)
    b += chandelier(450, 160, 1.0) + chandelier(1150, 160, 1.0)
    b += platform(500, 1100, 520) + rect(500, 440, 600, 80, "#d8cdb0") 
    b += rect(740, 410, 120, 10, "#7a5a3a") + rect(780, 420, 40, 100, "#5a3a24")                      # lectern
    b += rect(580, 470, 120, 50, "#b02a30") + rect(960, 470, 120, 50, "#b02a30")                   # red cloth tables
    # orchestra to the left, tiny
    for i in range(5): b += man(190 + i * 56, 560, .38, 1, coat="#2a2a3a", hair="#2a1c14", sit=True)
    # the audience
    b += crowd_back(5, 90, 60, 1540, 700, 880, .42, .72)
    b += man(1380, 590, .5, -1, coat="#2c4a34", hair="#16121a")      # a steward with a rosette
    b += circ(1368, 540, 6, "#c02a30")
    return b

def karmazinov_read():
    b = rect(0, 0, W, 900, "#d9cba6")
    b += rect(0, 0, W, 560, "#e8dcc0") + rect(100, 60, 1400, 420, "#cdbd96", 6) + rect(116, 76, 1368, 388, "#e2d6b8")
    for x in (260, 800, 1340): b += column(x, 60, 560, 54)
    b += chandelier(530, 100, 1.1) + chandelier(1070, 100, 1.1)
    b += platform(420, 1180, 520, "#5a3a26")
    b += rect(930, 400, 130, 12, "#5a3a24") + rect(965, 412, 60, 108, "#4a2e1c") + rect(940, 386, 110, 16, "#f4efe2")  # lectern with the manuscript
    b += karmazinov(800, 520, 1.25, 1, coat="#2c2a3a", arm=[(30, 54), (80, 20)], arm2=[(40, 54), (70, 30)])
    b += rect(520, 430, 150, 90, "#6a3a30", 8) + rect(540, 380, 110, 60, "#3a2418", 4)                  # the lecturer's chair behind
    b += vgrad(0, 560, W, 340, "#6a4a30", "#2a1c18")
    b += crowd_back(9, 70, 20, 1580, 760, 900, .5, .85, ["#2a2630", "#3a3038", "#4a3a3a", "#2c3040", "#5a4a42"])
    b += glow(800, 360, 520, "#ffe6a8", .25)
    return b

def stepan_platform():
    b = rect(0, 0, W, 900, "#c9a870")
    b += rect(0, 0, W, 580, "#e4cf9c") + rect(80, 60, 1440, 440, "#b89a62", 6) + rect(96, 76, 1408, 408, "#e8d6a4")
    for x in (240, 800, 1360): b += column(x, 60, 580, 56, "#e0cfa0")
    b += chandelier(520, 90, 1.2) + chandelier(1080, 90, 1.2)
    b += platform(380, 1220, 540, "#5a3a26")
    b += table(1090, 440, 200, 100, "#5a8a5a") + cup(1060, 438) + path("M1100 438 l8 -40 l18 0 l8 40 Z", "#cfe6f0")  # table with water
    b += stepan(760, 540, 1.3, 1, arm=[(40, 30), (70, -50)], arm2=[(-20, 50), (-10, 20)])        # an old man pleading with raised hand
    b += glow(760, 330, 420, "#fff0c0", .35)
    b += vgrad(0, 600, W, 300, "#7a5a38", "#2a1c18")
    b += crowd_back(14, 70, 20, 1580, 770, 900, .5, .85, ["#2a2630", "#4a3a3a", "#2c3040", "#5a4a42", "#6a3a3a"])
    b += yulia(1300, 790, .9, -1, dress="#7a6aa0", arm=[(10, 60), (30, 30)])
    return b

ITEMS = [
 dict(name="d06_stepan_samovar", fn=stepan_samovar, part="2.IX", en=13,
      alt="In his room Stepan Trofimovitch lies on the sofa with a wet towel on his head while the narrator watches and the maid lights the icon lamp; the samovar steams.",
      fig={"caption": "The icon lamp is lit", "caption_ru": "Лампада зажжена"}, art_part=False),
 dict(name="d06_workmen_square", fn=workmen_square, part="2.X", en=3,
      alt="A silent crowd of factory workmen in grey coats stands in the open square before the governor's house under an overcast sky.",
      fig={"caption": "The workmen at the governor's house", "caption_ru": "Рабочие у дома губернатора"}, art_part=False),
 dict(name="d06_lembke_waiting", fn=lembke_waiting, part="2.X", en=38,
      alt="In the governor's waiting-room Stepan Trofimovitch bows majestically before the flustered Von Lembke, with a policeman and the narrator looking on.",
      fig={"caption": "Stepan Trofimovitch demands his rights", "caption_ru": "Степан Трофимович требует своих прав"}, art_part=False),
 dict(name="d06_drawing_room", fn=drawing_room, part="2.X", en=78,
      alt="In Yulia Mihailovna's drawing-room the great writer Karmazinov, Varvara Petrovna, Stepan Trofimovitch and the governor's circle talk while Stavrogin enters.",
      fig={"caption": "Karmazinov in the governor's drawing-room", "caption_ru": "Кармазинов в гостиной губернаторши"}, art_part=False),
 dict(name="d06_fete_hall", fn=fete_part, part="3.I", en=0,
      alt="The great hall of the fete at midday: tall windows, chandeliers, a platform with a lectern, and rows of townspeople waiting for the reading.",
      fig={"caption": "The morning of the fete", "caption_ru": "Утро праздника"}, art_part=True),
 dict(name="d06_karmazinov_read", fn=karmazinov_read, part="3.I", en=69,
      alt="The famous writer Karmazinov reads his farewell piece from the lectern to a restless, murmuring audience.",
      fig={"caption": "Karmazinov reads his farewell", "caption_ru": "Кармазинов читает «Merci»"}, art_part=False),
 dict(name="d06_stepan_platform", fn=stepan_platform, part="3.I", en=119,
      alt="Stepan Trofimovitch stands alone on the platform with a raised hand, pleading before the roaring hall, with Yulia Mihailovna anxious in the front row.",
      fig={"caption": "Stepan Trofimovitch speaks to the hall", "caption_ru": "Степан Трофимович говорит залу"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_d06.json", "w"), ensure_ascii=False, indent=1)
