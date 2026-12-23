#!/usr/bin/env python3
"""Oblomov, segment 01 (1.I-1.IV): five illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *

def cobweb(x, y, s=1.0, flip=1):
    b = ""
    for a in (0, 25, 50, 75, 100):
        b += line(0, 0, 90 * math.cos(math.radians(a)), 90 * math.sin(math.radians(a)), "#d8d4c8", 1.6, op(.8))
    for r in (30, 55, 82):
        pts = " ".join(f"{r*math.cos(math.radians(a)):.0f} {r*math.sin(math.radians(a)) + (6 if a % 50 else 0):.0f}" for a in (0, 25, 50, 75, 100))
        b += path(f"M{r} 0 Q{r*.9:.0f} {r*.45:.0f} {r*.64:.0f} {r*.77:.0f} Q{r*.3:.0f} {r*.95:.0f} 0 {r}", "none", "#d8d4c8", 1.4, op(.7))
    return g(b, x, y, s, flip)

def sofa(x, y, w=620, col="#7a6a4a", back="#6a5a3c"):
    """x = left edge, y = floor; seat top at y-100."""
    b = rect(x, y - 190, w, 100, back, 26) + rect(x - 24, y - 150, 50, 150, back, 18) + rect(x + w - 26, y - 150, 50, 150, back, 18)
    b += rect(x, y - 100, w, 72, col, 14) + rect(x + 8, y - 32, w - 16, 28, "#3a2c20", 6)
    b += ell(x + 20, y - 70, 6, 6, "#2a2018") 
    b += line(x + 60, y - 100, x + 60, y - 30, "#00000030", 3) + line(x + w - 60, y - 100, x + w - 60, y - 30, "#00000030", 3)
    return b

def lying_oblomov(x, y, s=1.0):
    """Lying on his back, head on the left, in the wine-red gown; (x, y) = the seat surface under the hips."""
    b = ell(-170, -26, 56, 24, "#e8e0cc", "")  # pillow
    b += path("M-120 -22 C-60 -64 80 -66 150 -40 L150 -4 L-120 -2 Z", "#7a3a3e")
    b += path("M-60 -20 C-20 -58 60 -50 110 -34 C70 -10 0 -6 -60 -2 Z", "#8a4a4a", None, 0, op(.6))
    b += limb("M130 -36 L220 -34 L262 -26", "#6a4a48", 30) + ell(292, -20, 30, 12, "#5a3a2a")
    b += limb("M-60 -44 C-10 -66 30 -62 50 -50", "#7a3a3e", 22) + circ(58, -50, 10, SKIN)
    b += circ(-176, -62, 30, SKIN) + path("M-206 -68 C-206 -100 -150 -102 -146 -72 C-160 -84 -190 -84 -206 -68 Z", "#3a2a22") + circ(-166, -62, 3, INK) + path("M-160 -48 q10 4 18 0", "none", "#a8604a", 3)
    b += limb("M-90 -22 C-84 -66 -40 -66 -30 -42", "#8a4a4a", 16)
    return g(b, x, y, s)

def pipe(x, y, s=1.0):
    return g(path("M0 0 L110 -4", "none", "#6a4a30", 8) + path("M110 -4 q24 -4 26 -30 l-8 -22", "none", "#6a4a30", 10) + path("M126 -64 C110 -100 150 -100 126 -140", "none", "#d8d6d0", 5, op(.35)), x, y, s)

def slippers(x, y, s=1.0):
    return g(ell(0, 0, 30, 10, "#7a5a3a") + ell(70, 4, 30, 10, "#7a5a3a") + ell(-6, -5, 16, 7, "#9a6a40") + ell(66, -1, 16, 7, "#9a6a40"), x, y, s)

def study_back(light=("#c8d0d6", "#e8e6d8"), wallcol="#a89a78", stripe="#9a8c6a", fy=680, win_x=1020, win_y=130, win_w=260, win_h=340, dust=True):
    b = wall(wallcol, stripe, "#4a3226", fy)
    b += window(win_x, win_y, win_w, win_h, light, rain=False, curtain="#8a7a58", garden=False)
    b += polygon_ray(win_x, win_y, win_w, win_h, fy)
    # bureau, picture, dust webs
    b += rect(60, 300, 220, 330, "#5a2e22", 6) + rect(70, 310, 200, 14, "#6e3a2a") + rect(280, 640, 0, 0, "#000")
    b += frame(330, 190, 190, 130, "#6a6a52") + frame(560, 210, 120, 160, "#7a6a50")
    if dust:
        b += cobweb(330, 190, 1.2) + cobweb(1290, 36, 1.4, -1) + cobweb(20, 20, 1.8) + cobweb(700, 4, 1.0)
    return b

def polygon_ray(x, y, w, h, fy):
    return path(f"M{x+10} {y+h} L{x+w-10} {y+h} L{x+w-380} {fy+120} L{x-420} {fy+120} Z", "#fff6d8", None, 0, op(.16))

# 1 ------------------------------------------------ Oblomov in bed on the sofa, the morning
def morning_sofa():
    b = study_back(("#c9d4de", "#efe6cc"))
    b += rug(760, 780, 520, "#5a3030")
    b += sofa(300, 700, 760, "#807050", "#6a5a3c")
    b += lying_oblomov(620, 600, 1.35)
    b += slippers(560, 760, 1.2) + pipe(880, 810, .8)
    b += table(1330, 560, 280, 200, "#d8cfb8") + plate(1330, 556, "#9a8a60", .9) + circ(1260, 548, 8, "#e8e6e0") + ell(1400, 550, 30, 6, "#d8d4c8")
    b += rect(1190, 780, 20, 6, "#000", 0, op(.0))
    b += tufts(9, 740, 880, 0, "#000")
    b += glow(1150, 300, 360, "#fff2c8", .35)
    return b

# 2 ------------------------------------------------ Zakhar and the dust
def zakhar_dust():
    b = study_back(("#b8c4cc", "#e6e2d0"), "#9a9070", "#8c8062", 690, 1080, 150, 240, 300)
    b += rug(640, 800, 560, "#6a3a32")
    b += sofa(130, 700, 640, "#7e6e4e", "#6a5a3c")
    b += oblomov(430, 772, 1.75, 1, sit=True, arm=[(30, 80), (120, 20)], arm2=[(-10, 70), (30, 110)])
    b += zakhar(1120, 860, 1.75, -1, arm=[(20, 60), (50, 30)], arm2=[(10, 70), (4, 118)])
    b += cobweb(1060, 120, 1.0) + cobweb(900, 36, 1.5, -1)
    b += line(1330, 860, 1360, 560, "#6a4a30", 8) + path("M1316 860 L1404 860 L1368 800 L1334 800 Z", "#b0a070")  # broom
    b += slippers(800, 800, 1.0)
    return b

# 3 ------------------------------------------------ Penkin, the writer, and the dry inkwell
def penkin_visit():
    b = study_back(("#aab8c8", "#d8dccc"), "#8e8c74", "#807e66", 670, 1180, 160, 250, 300)
    b += rect(0, 0, W, H, "#2a3a52", 0, op(.08))
    b += rug(740, 790, 560, "#4a3a44")
    # the writing table with the dry inkwell and the dusty book
    b += table(1010, 560, 380, 190, "#c8c0a8")
    b += rect(930, 536, 70, 12, "#d8d0b8", 3) + rect(1060, 540, 24, 18, "#2a2a30", 3) + line(1072, 540, 1090, 490, "#e8e4d8", 3)
    b += oblomov(430, 700, 1.7, 1, sit=True, seat="#5a4a38", arm=[(26, 70), (70, 30)])
    b += penkin(1250, 840, 1.8, -1, arm=[(14, 60), (-40, 20)], arm2=[(-10, 66), (-30, 100)])
    b += rect(1292, 402, 70, 14, "#d8d0b8", 2)
    b += cobweb(1190, 168, 1.1) + cobweb(20, 16, 1.6)
    b += rect(60, 0, 0, 0, "#000")
    return b

# 4 ------------------------------------------------ Alexeyev writes the letter to the steward
def letter():
    b = study_back(("#e8c88a", "#f6dfae"), "#a08a62", "#927c56", 680, 1180, 150, 240, 300, True)
    b += rect(0, 0, W, H, "#ffb860", 0, op(.08))
    b += glow(1280, 300, 420, "#ffd890", .35)
    b += rug(700, 800, 560, "#7a3030")
    b += table(760, 560, 500, 210, "#7a5232")
    b += rect(560, 536, 160, 8, "#f2ede0", 3) + rect(600, 524, 30, 14, "#2a2a30", 3) + line(780, 540, 830, 500, "#f2ede0", 3)
    b += alexeyev(640, 830, 1.65, 1, sit=True, seat="#5a4a38", arm=[(28, 60), (96, 100)], arm2=[(0, 70), (40, 110)])
    b += oblomov(1060, 860, 1.7, -1, arm=[(30, 62), (62, 14)], arm2=[(10, 70), (6, 118)])
    b += cobweb(1090, 150, 1.0) + cobweb(300, 12, 1.3)
    b += slippers(960, 835, .9)
    return b

# 5 ------------------------------------------------ Tarantiev takes the room
def tarantiev_room():
    b = study_back(("#a8b4b0", "#d4d6c6"), "#968a6a", "#887c5e", 690, 90, 150, 240, 300)
    b += rect(0, 0, W, H, "#1a2a24", 0, op(.14))
    b += rug(820, 810, 640, "#5a2e30")
    b += sofa(980, 710, 560, "#7a6a48", "#665638")
    b += oblomov(1250, 780, 1.7, -1, sit=True, arm=[(-10, 70), (-30, 120)], arm2=[(0, 66), (-10, 112)], tilt=0)
    b += tarantiev(560, 880, 2.15, 1, arm=[(50, 40), (110, -40)], arm2=[(10, 70), (20, 116)])
    b += alexeyev(1470, 880, 1.45, -1, arm=[(10, 70), (4, 112)], arm2=[(0, 70), (4, 112)])
    b += zakhar(180, 880, 1.5, 1, arm=[(10, 70), (4, 118)], arm2=[(14, 62), (30, 110)])
    b += rect(880, 640, 0, 0, "#000")
    b += cobweb(1290, 36, 1.4, -1)
    return b

ITEMS = [
    dict(name="s01_oblomov_morning_sofa", fn=morning_sofa, part="1.I", para=1,
         alt="Oblomov lies on his sofa in the dusty study in his faded wine-red dressing-gown, a pipe and soft slippers beside him, cobwebs on the walls.",
         focus=[[0.5, 0.55], [0.42, 0.62], [0.82, 0.62]], fx=None, fig=None, art_part=True),
    dict(name="s01_zakhar_and_the_dust", fn=zakhar_dust, part="1.I", para=66,
         alt="Oblomov sits up on the sofa and points at the cobwebs while old Zakhar, the valet, looks away with a sullen face.",
         focus=[[0.5, 0.55], [0.3, 0.55], [0.7, 0.6]], fx=None, fig={"caption": "Zakhar and the dust", "caption_ru": "Захар и пыль"}, art_part=False),
    dict(name="s01_penkin_inkwell", fn=penkin_visit, part="1.II", para=144,
         alt="The thin writer Penkin stands in the study talking about his article while Oblomov listens; a dry inkwell and dusty book stand on the table.",
         focus=[[0.5, 0.55], [0.7, 0.5], [0.3, 0.6]], fx=None, fig={"caption": "Penkin the writer", "caption_ru": "Пенкин, писатель"}, art_part=False),
    dict(name="s01_letter_to_the_steward", fn=letter, part="1.II", para=262,
         alt="Alexeyev sits at the table with a pen and a sheet of paper, while Oblomov stands in his gown and dictates a letter to the steward.",
         focus=[[0.5, 0.55], [0.4, 0.62], [0.68, 0.6]], fx=None, fig={"caption": "The letter to the steward", "caption_ru": "Письмо старосте"}, art_part=False),
    dict(name="s01_tarantiev_commands", fn=tarantiev_room, part="1.IV", para=62,
         alt="Huge, loud Tarantiev stands in the middle of the room ordering Oblomov to move house, while Oblomov shrinks on the sofa and Alexeyev waits by the door.",
         focus=[[0.5, 0.55], [0.35, 0.5], [0.8, 0.6]], fx=None, fig={"caption": "Tarantiev gives orders", "caption_ru": "Тарантьев командует"}, art_part=False),
]
if __name__ == "__main__":
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    os.makedirs("art", exist_ok=True)
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_s01.json", "w"), ensure_ascii=False, indent=1)
