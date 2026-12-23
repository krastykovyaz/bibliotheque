import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def sky_clouds(seed, y0, y1, n, col="#e8e4dc", o=.5):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        b += ell(x, y, r.uniform(90, 200), r.uniform(18, 34), col, op(f"{o * r.uniform(.5, 1):.2f}"))
    return b


def shutters_villa(x, y, s=1.0):
    """A wooden dacha with closed shutters and a veranda."""
    b = rect(-230, -250, 460, 250, "#c9b58a") + path("M-260 -248 L-170 -340 L170 -340 L260 -248 Z", "#5a3a34")
    b += rect(-230, -60, 460, 14, "#a8946a")
    for dx in (-190, -100, 70, 160):
        b += rect(dx, -200, 54, 100, "#4a5c48") + "".join(line(dx, -196 + i * 14, dx + 54, -196 + i * 14, "#00000040", 2) for i in range(7))
    b += rect(-40, -190, 80, 190, "#3a2a22") + rect(-52, -206, 104, 16, "#6a4a38")
    b += rect(-230, -260, 20, 260, "#a8946a") + rect(210, -260, 20, 260, "#a8946a")
    b += rect(-12, -330, 24, 40, "#8a7452")
    return g(b, x, y, s)


# ---------------------------------------------------------------- 1. the empty villa (4.IX)
def empty_villa():
    b = vgrad(0, 0, W, 560, "#9fb6c8", "#e4dcc4", "#f2e6c4") + sky_clouds(4, 60, 280, 8, "#ffffff", .55)
    b += hill(470, "#6f8a58", 3, 20) + hill(520, "#58763f", 8, 18)
    b += rect(0, 540, W, 360, "#7a9a56") + tufts(2, 560, 880, 60, "#4e6a38")
    b += rect(0, 700, W, 200, "#c9b48a") + rect(0, 700, W, 8, "#a8946a")
    b += tree(160, 640, 480, seed=4) + tree(1480, 650, 520, seed=7) + tree(1340, 600, 380, seed=9)
    b += shutters_villa(820, 600, 1.35)
    b += rect(520, 612, 600, 10, "#6a5a42") + "".join(rect(520 + i * 60, 560, 8, 52, "#6a5a42") for i in range(11))
    b += myshkin_town(300, 840, 1.55, 1, arm=[(10, 60), (20, 96)])
    b += evgeny(640, 850, 1.55, -1, arm=[(10, 60), (20, 96)])
    b += tufts(11, 840, 890, 25, "#3e5a30")
    return b


# ---------------------------------------------------------------- 2. wedding dress (4.X p21)
def wedding_dress():
    b = rect(0, 0, W, 690, "#c9b8a6") + "".join(rect(x, 0, 6, 690, "#b8a590", 0, op(.5)) for x in range(20, W, 80))
    b += rect(0, 620, W, 70, "#00000028") + vgrad(0, 690, W, 210, "#6a4a38", "#2a1a14")
    b += window(120, 120, 280, 360, ("#efd7a8", "#f6e8c8"), rain=False, curtain="#c8a0a0", garden=False)
    b += rug(900, 800, 560, "#8a5a5a")
    # the mannequin with the white wedding dress
    dx, dy = 1180, 790
    d = rect(-6, -430, 12, 430, "#4a3020") + ell(0, 0, 60, 12, "#4a3020")
    d += path("M-48 -420 C-40 -460 40 -460 48 -420 L40 -330 C130 -240 190 -120 220 -4 L-220 -4 C-190 -120 -130 -240 -40 -330 Z", "#f7f2e8")
    d += path("M-48 -420 C-40 -450 40 -450 48 -420", "none", "#d8d0c0", 6)
    for i in range(7): d += path(f"M{-150 + i * 50} -20 C{-130 + i * 40} -140 {-60 + i * 20} -260 0 -330", "none", "#e2dbcb", 3)
    d += path("M-30 -400 l60 0 l-8 -30 l-44 0 Z", "#fff", e=op(.6))
    b += g(d, dx, dy, 1.0)
    b += path("M1180 340 L1180 520", "none", "#e8e0d0", 4, op(.7))
    # open boxes
    for bx, by, w in ((420, 800, 220), (700, 840, 180)):
        b += rect(bx - w / 2, by - 56, w, 56, "#a8786a") + rect(bx - w / 2 - 6, by - 70, w + 12, 16, "#8a5a50") + path(f"M{bx-w/2+10} {by-56} q40 -40 90 -20 q60 -20 {w-120} 20 Z", "#f4efe2")
    # chair + Nastasya sitting, Myshkin standing near
    b += nastasya(850, 800, 1.7, 1, arm=[(26, 56), (60, 70)])
    b += myshkin_town(620, 800, 1.7, 1, arm=[(18, 62), (34, 100)])
    b += glow(300, 300, 380, "#ffe3a0", .35)
    return b


# ---------------------------------------------------------------- 3. the crowd at the porch (4.X p31-35)
def church_crowd():
    b = vgrad(0, 0, W, 520, "#c88a70", "#e8b890", "#f6d8a8") + sky_clouds(6, 40, 260, 9, "#f6c8a0", .6)
    b += hill(430, "#4a5a48", 2, 14) + rect(0, 520, W, 380, "#9a9078") + rect(0, 520, W, 6, "#6a6050")
    b += tree(80, 640, 520, seed=5) + tree(1520, 640, 540, seed=2)
    b += house(300, 560, 1.25, "#cdbd96", "#6a3a34", lit=True)
    # Lebedev's dacha porch on the right
    b += rect(960, 300, 440, 270, "#d9cdb0") + path("M930 306 L1180 190 L1430 306 Z", "#4a6a4c") + rect(1090, 390, 170, 180, "#6a4a30") + rect(940, 570, 480, 30, "#8a7452")
    b += "".join(rect(x, 380, 56, 90, "#ffc873") + line(x + 28, 380, x + 28, 470, "#d9cdb0", 3) for x in (1000, 1310))
    b += rect(1070, 570, 220, 20, "#6a5a42") + rect(1050, 590, 260, 20, "#5a4a36")
    b += glow(1180, 450, 260, "#ffd890", .4)
    # crowd of backs / onlookers
    r = R(5)
    cols = ["#4a4a58", "#5a3a3a", "#3a4a5a", "#6a5a44", "#2e2e3c", "#7a6a5a", "#4e3a4a"]
    for i in range(24):
        x = r.uniform(120, 940); y = r.uniform(740, 880)
        if i % 3 == 0: b += woman(x, y, r.uniform(.95, 1.25), r.choice([1, -1]), dress=r.choice(["#6a4a62", "#4a6a5a", "#7a5a44", "#5a5a7a"]), hair="#3a2a20", style=r.choice(["bun", "scarf"]))
        else: b += man(x, y, r.uniform(.95, 1.25), r.choice([1, -1]), coat=r.choice(cols), hair="#3a2a20")
    # carriage with a horse at the right, behind the porch steps
    b += rect(1300, 690, 220, 90, "#1c1818", 12) + rect(1310, 640, 200, 70, "#2a2224", 12) + circ(1350, 790, 46, "#2a2224") + circ(1350, 790, 26, "#6a5a48") + circ(1470, 790, 46, "#2a2224") + circ(1470, 790, 26, "#6a5a48")
    b += horse(1260, 790, .8, -1, "#3a2a22")
    b += rogozhin(1130, 850, 2.0, -1, arm=[(18, 60), (40, 100)])
    b += nastasya(1050, 846, 1.9, 1, dress="#efe8da")
    return b


# ---------------------------------------------------------------- 4. Rogozhin's street door (4.XI p1)
def rogozhin_door():
    b = vgrad(0, 0, W, 520, "#7a8490", "#aab0b4", "#cfcbbf") + sky_clouds(3, 60, 300, 6, "#dcdad4", .6)
    b += rect(0, 520, W, 380, "#7a7a76") + "".join(rect(x, 520, 4, 380, "#6a6a66") for x in range(0, W, 140))
    # Rogozhin's house: dark, tall, dirty green-grey facade
    b += rect(330, 80, 900, 600, "#4e5a4a") + rect(310, 60, 940, 30, "#3a4238") + path("M330 80 L780 -10 L1230 80 Z", "#3a3236")
    for row, yy in enumerate((140, 310)):
        for col, xx in enumerate((400, 590, 780, 970, 1120)):
            if xx > 1040 and col == 4: continue
            b += rect(xx, yy, 120, 130, "#1c1c22") + rect(xx - 8, yy + 130, 136, 12, "#3a4238")
            b += line(xx + 60, yy, xx + 60, yy + 130, "#4e5a4a", 6) + line(xx, yy + 60, xx + 120, yy + 60, "#4e5a4a", 6)
            if (row, col) == (1, 2): b += rect(xx + 2, yy + 62, 54, 66, "#d8d2b0", 0, op(.35))
    b += rect(700, 460, 160, 220, "#2a1e1a") + rect(690, 450, 180, 14, "#6a5a48") + circ(836, 580, 8, "#c79a4a")
    b += rect(670, 680, 220, 40, "#8a8a84") + rect(650, 718, 260, 22, "#7a7a76")
    b += "".join(rect(x, 600, 28, 3, "#2e2e30", 0, op(.4)) for x in (360, 1150))
    b += rect(0, 700, W, 200, "#6c6c68") + rect(0, 698, W, 6, "#8a8a84")
    b += rect(0, 540, 330, 200, "#6a5a54") + rect(1230, 540, 370, 200, "#5a5a62")
    b += tree(110, 700, 380, seed=12, leaf=("#4a5a44", "#566a48", "#3e4e3a"))
    # cab far down the street
    b += horse(1360, 780, .55, -1, "#3a2a22") + rect(1370, 700, 120, 50, "#1c1818", 8) + circ(1400, 782, 22, "#2a2224") + circ(1470, 782, 22, "#2a2224")
    b += myshkin_town(520, 880, 1.75, 1, arm=[(14, 70), (30, 110)])
    b += peasant(1090, 840, 1.35, -1)
    b += glow(840, 600, 200, "#ffe3a0", .15)
    return b


# ---------------------------------------------------------------- 5. the night room, the curtain (4.XI p77-93)
def curtain_room():
    b = rect(0, 0, W, 640, "#2a2024") + "".join(rect(x, 0, 12, 640, "#1f161a", 0, op(.7)) for x in range(20, W, 90))
    b += vgrad(0, 640, W, 260, "#241a16", "#0c0808") + rect(0, 620, W, 24, "#140e10")
    # window with grey summer night light
    b += rect(80, 90, 240, 340, "#1a1418") + vgrad(96, 106, 208, 308, "#5a6a82", "#8e98a8") + line(200, 106, 200, 414, "#1a1418", 10) + line(96, 230, 304, 230, "#1a1418", 8)
    b += glow(200, 260, 320, "#9fb0c8", .25)
    # dark green silk curtain dividing the alcove: hangs from the ceiling over the right side
    cx0 = 1020
    b += rect(cx0 - 30, 0, 640, 40, "#1a1214")
    for i in range(14):
        x = cx0 + i * 40
        b += path(f"M{x} 40 C{x+16} 220 {x-10} 440 {x+6} 700 L{x+44} 700 C{x+30} 440 {x+54} 220 {x+40} 40 Z", "#26402e" if i % 2 == 0 else "#1c3022")
    b += rect(cx0, 696, 560, 22, "#0e1810")
    # the oilcloth-covered divan with a made bed on the floor
    b += rect(520, 570, 400, 60, "#3a2c28", 6) + rect(520, 540, 400, 40, "#6a5a4c", 8)
    # the mattresses on the floor, in the middle
    b += rect(330, 830, 560, 40, "#6a6258", 8) + rect(330, 820, 560, 18, "#8a8274", 8) + rect(890, 810, 30, 60, "#9a9284", 6)
    # small table with cards and a bottle
    b += rect(1180 - 1170, 0, 0, 0, "none")
    b += rect(880, 740, 150, 18, "#4a3426") + rect(900, 758, 14, 92, "#3a2a20") + rect(996, 758, 14, 92, "#3a2a20")
    b += rect(930, 722, 28, 20, "#e8e2cc", 2) + rect(962, 724, 28, 18, "#c8c0a8", 2) + rect(1000, 700, 18, 42, "#6a8a6a", 3) + rect(1005, 690, 8, 12, "#6a8a6a")
    # the candle, a single flame
    b += candle(980, 722, 1.1)
    b += glow(980, 660, 520, "#ffcf80", .4)
    # two men sitting on chairs, seen from behind, facing one another and the curtain
    b += rogozhin(450, 860, 1.7, 1, sit=True, seat="#3a2a20", arm=[(10, 50), (26, 84)])
    b += myshkin_town(790, 860, 1.7, -1, sit=True, seat="#3a2a20", arm=[(10, 50), (26, 84)])
    # a pale glimmer along the curtain's edge, nothing more
    b += rect(cx0 - 6, 40, 4, 660, "#8a9a90", 0, op(.35))
    return b


ITEMS = [
    dict(name="s09_empty_villa", fn=empty_villa, part="4.IX", para=6, alt="At Pavlovsk in early July the Epanchins' dacha stands shuttered; Prince Myshkin and Evgeny Pavlovich talk on the sunlit road before it.",
         focus=[[0.5, 0.6], [0.28, 0.85], [0.52, 0.55]], fx=None, fig={"caption": "The shuttered Epanchin villa", "caption_ru": "Закрытая дача Епанчиных"}, art_part=False),
    dict(name="s09_wedding_dress", fn=wedding_dress, part="4.X", para=21, alt="On the eve of the wedding, Nastasya Filippovna sits in a pale dress beside open boxes from the dressmaker while the white bridal gown waits on a stand; the prince stands by.",
         focus=[[0.5, 0.6], [0.74, 0.55], [0.45, 0.7]], fx=None, fig=None, art_part=False),
    dict(name="s09_church_crowd", fn=church_crowd, part="4.X", para=31, alt="At sunset before the wedding, a crowd waits by Lebedev's dacha; the bride in white runs into the arms of Rogozhin beside the waiting carriage.",
         focus=[[0.5, 0.6], [0.7, 0.8], [0.3, 0.8]], fx=None, fig={"caption": "The bride runs from the porch", "caption_ru": "Невеста бросается в толпу"}, art_part=False),
    dict(name="s09_rogozhin_door", fn=rogozhin_door, part="4.XI", para=1, alt="In the grey morning the prince stands before Rogozhin's dark, shut-up house in Petersburg, and rings; the windows are blind.",
         focus=[[0.5, 0.55], [0.4, 0.88], [0.55, 0.7]], fx=None, fig={"caption": "At Rogozhin's shut door", "caption_ru": "У запертой двери Рогожина"}, art_part=False),
    dict(name="s09_curtain_room", fn=curtain_room, part="4.XI", para=77, alt="In the grey night two men sit by a candle near a heavy green curtain that hides the alcove; a glimmer of white light edges the silk.",
         focus=[[0.5, 0.6], [0.65, 0.5], [0.42, 0.88]], fx="flicker", fig={"caption": "The night behind the curtain", "caption_ru": "Ночь за занавесом"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s09.json", "w"), ensure_ascii=False, indent=1)
