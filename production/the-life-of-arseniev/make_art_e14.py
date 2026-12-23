#!/usr/bin/env python3
"""Episode 14 of The Life of Arseniev: parts 5.XVI - 5.XXIII (night train, the hotel room, the Little Russian town, the glass gallery). PDF key pictures only."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky(*cols): return vgrad(0, 0, W, H, *cols)

# ---------------------------------------------------------------- 1. the night carriage
def night_train():
    b = rect(0, 0, W, H, "#2a2420") + rect(0, 0, W, 180, "#3a2c22")
    b += "".join(rect(x, 0, 6, 700, "#1c1612", 0, op(.5)) for x in range(0, W, 110))
    # the black window with snowy dark and a far light
    wx, wy, ww, wh = 520, 150, 560, 380
    b += rect(wx - 22, wy - 22, ww + 44, wh + 44, "#1c1410", 6) + vgrad(wx, wy, ww, wh, "#06080e", "#10141c")
    r = R(4)
    for _ in range(40):
        b += circ(r.uniform(wx + 10, wx + ww - 10), r.uniform(wy + 10, wy + wh - 10), r.uniform(1.5, 3.5), "#dfe6f0", op(f"{r.uniform(.2, .7):.2f}"))
    b += circ(wx + 410, wy + 250, 6, "#ffc873") + glow(wx + 410, wy + 250, 40, "#ffc873", .8)
    b += rect(wx + ww / 2 - 5, wy, 10, wh, "#1c1410") + rect(wx - 30, wy + wh + 14, ww + 60, 18, "#3a2a1e")
    # floor and wooden benches
    b += vgrad(0, 680, W, 220, "#2e2018", "#120c0a") + "".join(line(0, 700 + i * 36, W, 700 + i * 36, "#00000050", 3) for i in range(6))
    for bx, flip in ((-40, 1), (1000, 1)):
        b += rect(bx, 520, 640, 36, "#7a5232", 6) + rect(bx + 20, 556, 22, 130, "#3a2418") + rect(bx + 580, 556, 22, 130, "#3a2418") + rect(bx, 330, 640, 160, "#6a4628", 8, op(.9))
        b += "".join(line(bx + 8, 345 + i * 38, bx + 630, 345 + i * 38, "#3a2418", 3, op(.6)) for i in range(4))
    # the youth alone at the window
    b += alexei_youth(660, 700, 1.35, -1, arm=[(30, 60), (60, 20)])
    # the swinging lantern
    b += glow(1000, 240, 520, "#ffc873", .55) + line(1000, 0, 1000, 120, "#14100c", 6)
    b += rect(980, 110, 40, 12, "#2a2018") + rect(984, 122, 32, 70, "#ffd890", 6, op(.9)) + rect(980, 190, 40, 10, "#2a2018") + glow(1000, 160, 100, "#fff0c0", .9)
    b += rect(80, 140, 120, 140, "#4a3a2c", 4, op(.6))   # the netted luggage rack, a bundle
    b += ell(150, 150, 60, 28, "#6a5238") + rect(90, 270, 120, 6, "#2a2018") 
    return b

# ---------------------------------------------------------------- 2. the hotel room (Lika is only suggested)
def hotel_room():
    b = wall("#b6a58a", "#9a8668", "#4a3022", 640)
    # tall window with thaw light and white curtains
    wx, wy, ww, wh = 1010, 90, 340, 420
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#3a261c", 4) + vgrad(wx, wy, ww, wh, "#cfd8e0", "#f0e8d0", "#d8c8a0")
    b += glow(wx + 170, wy + 160, 300, "#fff2c8", .6)
    b += rect(wx + ww / 2 - 5, wy, 10, wh, "#e8e0d0") + rect(wx, wy + wh * .38, ww, 8, "#e8e0d0")
    for fx, d in ((wx - 20, 1), (wx + ww + 20, -1)):
        b += path(f"M{fx-d*10} {wy-24} L{fx+d*120} {wy-24} C{fx+d*90} {wy+200} {fx+d*60} {wy+300} {fx+d*100} {wy+wh+40} L{fx-d*10} {wy+wh+40} Z", "#f2efe6", None, 0, op(.92))
    b += rect(wx - 60, wy - 44, ww + 120, 16, GOLD, 6)
    # sofa, with a woman's hat and gloves on it
    b += rect(150, 430, 560, 230, "#5a3a3a", 18) + rect(120, 520, 620, 150, "#6a4444", 20) + rect(170, 480, 520, 110, "#7a5050", 12)
    b += rect(140, 660, 40, 24, "#2a1a14") + rect(680, 660, 40, 24, "#2a1a14")
    b += ell(400, 470, 62, 18, "#2a2530") + ell(400, 452, 36, 22, "#2a2530") + path("M340 462 Q400 440 460 462", "none", "#8a7ab0", 6)
    b += ell(530, 496, 30, 12, "#d8d2c4", op(.95)) + ell(560, 504, 26, 10, "#cfc8b8", op(.95))
    # pier-glass table with unburnt candles
    b += rect(840, 400, 130, 250, "#4a3426") 
    b += rect(760, 560, 220, 110, "#3a2418", 6) + rect(740, 546, 260, 20, "#4a3426", 4)
    b += rect(780, 130, 180, 250, "#a9b0b8", 6, 'stroke="#c79a4a" stroke-width="10"') + path("M790 360 L950 150 L950 360 Z", "#ffffff", None, 0, op(.18))
    for cx in (800, 880, 950):
        b += rect(cx - 7, 480, 14, 66, "#f4efe2") + rect(cx - 12, 540, 24, 8, "#b58a42")
        b += rect(cx - 7, 480, 14, 6, "#f4efe2") + line(cx, 476, cx, 484, "#2a2018", 2)
    b += rect(790, 390, 180, 12, "#4a3426")
    # luggage and a round table with a tray
    b += rect(1180, 560, 190, 90, "#5a3a24", 8) + rect(1170, 548, 210, 20, "#7a5232", 6) + rect(1260, 596, 30, 18, GOLD)
    b += path("M1000 640 L1580 640 L1600 900 L900 900 Z", "#5a2a2c", None, 0, op(.7)) + ell(1290, 760, 260, 40, "none", f'stroke="{GOLD}" stroke-width="4" opacity=".4"')
    b += alexei_youth(1500, 840, 1.55, -1, arm=[(10, 70), (-20, 110)], tilt=-6)
    return b

# ---------------------------------------------------------------- 3. the hot street under the poplars
def poplar(x, base, h, seed):
    r = R(seed)
    b = rect(x - 8, base - h * .3, 16, h * .3, "#3a2a20")
    for i in range(14):
        yy = base - h * .1 - i * h * .063
        b += ell(x + r.uniform(-6, 6), yy, 26 - i * 0.9, h * .07, r.choice(("#3f5a2c", "#4e6a34", "#5a7a3a", "#34502a")))
    return b

def hetman_cathedral(x, y, s=1.0):
    b = rect(-120, -220, 240, 220, "#e8e2d0") + rect(-100, -200, 40, 100, "#c8c0a8", 0, op(.5)) + rect(60, -200, 40, 100, "#c8c0a8", 0, op(.5))
    for dx, dy, r in ((0, -250, 46), (-90, -230, 26), (90, -230, 26)):
        b += path(f"M{dx-r} {dy} C{dx-r*1.2:.0f} {dy-r*1.1:.0f} {dx-r*.2:.0f} {dy-r*1.5:.0f} {dx} {dy-r*2:.0f} C{dx+r*.2:.0f} {dy-r*1.5:.0f} {dx+r*1.2:.0f} {dy-r*1.1:.0f} {dx+r} {dy} Z", "#4a7a8a")
        b += line(dx, dy - r * 2, dx, dy - r * 2.6, GOLD, 4)
    b += rect(-16, -120, 32, 120, "#4a3024", 14)
    return g(b, x, y, s)

def hot_street():
    b = sky("#a8c4d8", "#f2e6c4", "#fbe8b0")
    b += glow(1250, 160, 380, "#fff6c8", .8) + circ(1250, 160, 44, "#fffbe0")
    b += hill(430, "#98a870", 5, 18) + rect(0, 460, W, 440, "#a89a6a")
    b += hetman_cathedral(1220, 440, .95)
    # low whitewashed houses with trees behind
    for i, (hx, hw) in enumerate(((-20, 300), (330, 260), (640, 240))):
        b += rect(hx, 360, hw, 120, "#f0ead8") + path(f"M{hx-14} 362 L{hx+hw*.5:.0f} 296 L{hx+hw+14} 362 Z", "#8a6a4a") + rect(hx + 40, 390, 40, 50, "#3a5a7a") + rect(hx + hw - 90, 390, 40, 50, "#3a5a7a")
    b += "".join(ell(80 + i * 130, 440 + (i % 2) * 12, 80, 50, c) for i, c in enumerate(("#4a6a34", "#3f5a2c", "#5a7a3a", "#4a6a34", "#3f5a2c", "#5a7a3a", "#4a6a34", "#3f5a2c", "#5a7a3a", "#4a6a34", "#3f5a2c", "#5a7a3a")))
    # dusty road and wooden pavement
    b += path("M-100 900 L500 500 L1700 500 L1700 900 Z", "#c8b682") + tufts(8, 760, 880, 30, "#8a8a50")
    b += path("M-100 900 L420 560 L560 560 L260 900 Z", "#8a6a44")
    for i in range(7):
        yy = 560 + i * 52
        b += line(-100 + (yy - 560) * -.2 + 420 - (yy - 560) * .62, yy, 560 - (yy - 560) * .6 + 40, yy, "#5a4026", 3, op(.7))
    # poplars along the pavement
    for i, (px, h) in enumerate(((330, 380), (270, 480), (150, 640), (20, 800))):
        pass
    b += poplar(520, 560, 380, 1) + poplar(400, 600, 480, 2) + poplar(230, 700, 640, 3) + poplar(30, 860, 820, 4)
    b += poplar(1000, 540, 300, 5) + poplar(1400, 560, 380, 6)
    # white acacia
    b += tree(1530, 640, 240, "#4a3a2a", ("#e8e8dc", "#f4f0e0", "#7a9a5a"), 9)
    # Alexei and his brother and a clerk with a briefcase walk the boards toward us
    b += georgy(400, 800, 1.25, 1, arm=[(10, 50), (40, 90)]) + alexei_youth(270, 810, 1.3, 1) + gentleman(540, 730, 1.05, 1, coat="#8a8a84")
    b += ell(400, 812, 70, 10, "#00000040") + ell(270, 822, 60, 10, "#00000040")
    # heat shimmer
    b += "".join(ell(900 + i * 60, 520 + i * 6, 120, 4, "#fff6d0", op(.18)) for i in range(5))
    return b

# ---------------------------------------------------------------- 4. the glass gallery at evening
def gallery():
    b = rect(0, 0, W, H, "#7a5a3c")
    # open windows onto the yard: acacias, the old well, evening sky
    for wx in (80, 560, 1040):
        b += rect(wx - 14, 90, 478, 560, "#e8e0cc", 6) + vgrad(wx, 104, 450, 530, "#f0c890", "#f4e0b0", "#9ab070")
        b += glow(wx + 300, 330, 220, "#ffe0a0", .6)
        b += tree(wx + 120, 620, 300, "#4a3a2a", ("#e8e8dc", "#f4f0e0", "#6a8a4a"), wx % 7 + 1)
        b += rect(wx + 300, 560, 100, 70, "#8a7a6a") + ell(wx + 350, 560, 60, 18, "#3a3028")
        for k in range(1, 3): b += rect(wx + k * 150 - 5, 104, 10, 530, "#e8e0cc")
        b += rect(wx - 14, 300, 478, 10, "#e8e0cc")
    # open casement flaps
    b += path("M1500 100 L1580 130 L1580 600 L1500 640 Z", "#d8d0bc") + path("M30 100 L-40 130 L-40 600 L30 640 Z", "#d8d0bc")
    # floor
    b += vgrad(0, 650, W, 250, "#a8784a", "#5a3a22") + "".join(line(0, 690 + i * 44, W, 690 + i * 44, "#00000030", 3) for i in range(5))
    # tea table with samovar
    b += table(820, 560, 520, 190, "#f0e8d4") + samovar(940, 556, 1.7) + cup(700, 548, 1.5) + cup(780, 556, 1.5) + plate(1080, 560, "#c8782c", 1.3)
    b += glow(940, 420, 280, "#ffc873", .25)
    # Lika sings seated by the table, Alexei and his brother listen
    b += lika(560, 780, 1.85, 1, sit=True, seat="#6a4a30", tilt=3) 
    b += alexei_youth(1260, 800, 1.7, -1, sit=True, seat="#6a4a30", arm=[(20, 50), (-10, 70)])
    b += georgy(1440, 820, 1.55, -1, sit=True, seat="#6a4a30", arm=[(10, 40), (-14, 70)])
    return b

ITEMS = [
 dict(name="e14_night_train", fn=night_train, part="5.XVI", para=1, alt="A young man sits alone in a bare third-class compartment at night, a swinging lantern lighting the wooden benches and a black snowy window.",
      focus=[[0.5, 0.6], [0.5, 0.2], [0.5, 0.5]], fx="flicker", fig={"caption": "Alone on the night train", "caption_ru": "Один в ночном вагоне"}, art_part=False),
 dict(name="e14_hotel_room", fn=hotel_room, part="5.XVII", para=18, alt="In a hotel room, unlit candles stand before a mirror, white curtains hang in thaw light and a woman's hat and gloves lie on the sofa.",
      focus=[[0.5, 0.55], [0.55, 0.52], [0.25, 0.6]], fx=None, fig={"caption": "Unlit candles, a hat on the sofa", "caption_ru": "Нетронутые свечи, шляпка на диване"}, art_part=False),
 dict(name="e14_poplar_street", fn=hot_street, part="5.XX", para=3, alt="Under a blazing sun two brothers and a clerk walk the wooden pavement beneath tall poplars toward the white town cathedral.",
      focus=[[0.5, 0.5], [0.8, 0.45], [0.2, 0.85]], fx=None, fig={"caption": "Poplars and hot plank sidewalks", "caption_ru": "Тополя и горячие мостки"}, art_part=False),
 dict(name="e14_glass_gallery", fn=gallery, part="5.XXII", para=1, alt="At evening a young woman sings beside the tea table and samovar in a glass gallery open to a yard with white acacias, two men listening.",
      focus=[[0.5, 0.6], [0.35, 0.75], [0.62, 0.62]], fx=None, fig={"caption": "Evening song in the gallery", "caption_ru": "Вечерняя песня на галерее"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e14.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")
