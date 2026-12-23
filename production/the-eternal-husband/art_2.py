"""Pictures for chapters IV, V, VI of The Eternal Husband (author 2)."""
from characters import *
from picreg import pic, scene

WHITE_NIGHT = ("#9fb2b2", "#dfe3cc")


# ------------------------------------------------------------------ helpers (prefix n2_)
def n2_bottle(x, y, s=1.0, col="#2e4a30"):
    return g(rect(-14, -70, 28, 70, col, 5) + rect(-6, -104, 12, 36, col) + rect(-7, -108, 14, 8, "#d9c070"), x, y, s)


def n2_glass(x, y, s=1.0):
    return g(path("M-12 -34 L12 -34 L8 -4 L-8 -4 Z", "#dfe6ea", e=op(.8)) + rect(-3, -4, 6, 4, "#dfe6ea"), x, y, s)


def n2_door(x, y, w=150, h=380, col="#5a3e2a", open_=False, dark=True):
    b = rect(x - 12, y - h - 12, w + 24, h + 12, "#2a1a14")
    if open_:
        return b + rect(x, y - h, w, h, "#1a1210") + path(f"M{x} {y-h} L{x-70} {y-h+20} L{x-70} {y+10} L{x} {y} Z", col)
    return b + rect(x, y - h, w, h, col) + rect(x + 18, y - h + 24, w - 36, h * .38, "#00000026") + rect(x + 18, y - h * .5, w - 36, h * .42, "#00000026") + circ(x + w - 20, y - h * .48, 7, GOLD)


def n2_lodging(seed=3, bed_=True, door_x=1380):
    """cheap furnished room in the courtyard wing: dingy walls, painted furniture, small door to the little side room."""
    b = wall("#9c906c", "#8c8060", "#3a2a1c", 660, seed) + window(560, 120, 280, 330, ("#9fa8a8", "#cfd2c4"), rain=False, curtain="#7a6a5a", garden=False)
    b += rect(560, 380, 280, 70, "#7a7c70") + rect(600, 300, 70, 80, "#8a8a7c") + rect(700, 330, 90, 50, "#6a6c62")
    b += n2_door(door_x, 700, 140, 400) + rug(700, 830, 600, "#6a4a3a") + glow(700, 400, 600, "#e8e0b0", .22)
    if bed_:
        b += bed(250, 760, 1.0, "#6a5a4a", "#d8d2c0")
    return b


def n2_stair():
    b = rect(0, 0, W, H, "#6a665c") + "".join(rect(0, y, W, 4, "#00000018") for y in range(0, H, 60)) + rect(1010, 80, 230, 270, "#8a9890") + rect(1022, 92, 206, 246, "#c9d3c0")
    b += glow(1125, 220, 380, "#e8f0d0", .35) + rect(1110, 92, 10, 246, "#4a4a44")
    b += "".join(path(f"M{200+i*120} {880-i*58} L{320+i*120} {880-i*58} L{320+i*120} {900-i*58+60} L{200+i*120} {900-i*58+60} Z", ["#8e8a80", "#7a766c"][i % 2]) for i in range(9))
    b += "".join(rect(200 + i * 120, 880 - i * 58, 120, 10, "#b0aca0") for i in range(9))
    b += path("M170 760 L1300 140", "none", "#2a1a14", 9) + "".join(rect(240 + i * 120, 780 - i * 58 - 60, 8, 90, "#2a1a14") for i in range(8))
    b += rect(1280, 120, 320, 560, "#4a463e") + n2_door(1340, 470, 170, 330, "#6a5a3c", open_=True) + rect(1290, 470, 310, 430, "#5a564c")
    return b


def n2_street(seed=2, glowing=True):
    """Petersburg street in the white night: tall plastered houses with shopfronts, a church dome far off, pavement."""
    b = vgrad(0, 0, W, 520, *WHITE_NIGHT)
    b += clouds(seed, 3, 60, 220, "#f4efe0", .4)
    b += g(rect(-60, -230, 120, 230, "#d9d0b8") + path("M-70 -230 C-70 -330 70 -330 70 -230 Z", "#4a7a6a") + rect(-5, -380, 10, 60, GOLD) + circ(0, -386, 12, GOLD) + "".join(rect(x, -190, 22, 60, "#5a6a70") for x in (-40, 18)), 980, 560, 1.0)
    cols = ["#d8c690", "#c9b8a8", "#b8c4a0", "#d8b8a0", "#c8cdb4"]
    for i, x in enumerate(range(-40, 1700, 330)):
        top = 40 + (i * 53) % 110
        b += rect(x, top, 330, 640 - top, cols[i % 5]) + rect(x, top, 330, 22, "#00000022")
        for r_ in range(4):
            for c in range(3):
                b += rect(x + 36 + c * 96, top + 50 + r_ * 100, 54, 70, "#3c4650") + rect(x + 30 + c * 96, top + 44 + r_ * 100, 66, 8, "#e8e0cc") + (rect(x + 36 + c * 96, top + 50 + r_ * 100, 54, 70, "#ffd890", 0, op(.5)) if (i + r_ + c) % 5 == 0 else "")
        b += rect(x, 560, 330, 100, "#5a4a3a") + rect(x + 24, 580, 120, 80, "#2a2420") + rect(x + 170, 580, 100, 80, "#3a4a50") + rect(x + 16, 546, 150, 22, ["#6a2a2a", "#2a4a5a", "#7a6a2a"][i % 3])
    b += vgrad(0, 650, W, 250, "#8a8678", "#5a564c") + "".join(line(800 + (x - 800) * .4, 650, x, H, "#00000030", 3) for x in range(-400, 2200, 160))
    b += rect(0, 650, W, 18, "#a8a496")
    if glowing:
        b += glow(800, 620, 700, "#fff4d0", .15)
    return b


def n2_cab_back(x, y, s=1.0):
    """open carriage (kolyaska) seen from the side, facing right: seat back + folded hood (draw people after this, then n2_cab_front)."""
    return g(path("M-250 -190 L-250 -320 C-190 -360 -110 -350 -60 -300 L-60 -190 Z", "#2a2420") + rect(-262, -330, 20, 150, "#3a2a1c", 6) + rect(-60, -230, 10, 40, "#3a2a1c"), x, y, s)


def n2_cab_front(x, y, s=1.0, horse_=True):
    b = path("M-260 -190 L250 -190 C262 -170 250 -90 210 -70 L-230 -70 C-270 -90 -274 -170 -260 -190 Z", "#1f2a3a") + rect(-250, -196, 500, 14, "#4a3a2a", 4) + line(-250, -150, 240, -150, "#c8a050", 5)
    b += carriage_wheel(-150, -66, 66, "#9a7a3a") + carriage_wheel(160, -62, 62, "#9a7a3a") + line(220, -120, 440, -90, "#17121a", 10)
    return g(b, x, y, s)


def n2_cab_seat_feet(y, s, sm):
    """feet y for a sitting man of scale sm in a cab drawn at (y, s)."""
    return y - 160 * s + 100 * sm


def n2_cabman(cx, cy, cs=1.0):
    """cabman on his box above the front of the cab drawn at (cx, cy, cs)."""
    top, sm, x = cy - 250 * cs, .9 * cs, cx + 235 * cs
    b = rect(x - 70 * sm, top, 130 * sm, 60 * cs, "#3a2a1c", 4)
    b += man(x, top + 100 * sm, sm, 1, coat="#3a4a6a", trousers="#2a2c3a", hair="#6a5a3a", style="short", beard=("#6a5a3a", 36), sit=True, arm=[(30, 60), (80, 50)])
    return b + g(rect(-24, -318, 48, 22, "#1a1a20", 5) + rect(-30, -298, 60, 8, "#1a1a20"), x + 6 * sm, top + 100 * sm, sm)


def n2_dacha(x=1000, y=640):
    """Pogoreltsev dacha at Lesnoy: wooden house, porch, veranda, birches, garden in sunshine."""
    b = vgrad(0, 0, W, 560, "#8cb8e0", "#e4eef2") + hill(500, "#6a8a5a", 5, 18) + grass(560, seed=7)
    b += tree(120, 640, 460, seed=11, leaf=("#4a7a3a", "#5e8a46", "#3a6a30")) + tree(1500, 650, 480, seed=12, leaf=("#4a7a3a", "#5e8a46", "#3a6a30"))
    h = rect(-300, -200, 600, 200, "#e0cf9a") + path("M-330 -196 L-220 -330 L220 -330 L330 -196 Z", "#7a4a3a") + rect(-300, -20, 600, 22, "#a89868")
    h += "".join(rect(dx, -160, 70, 90, "#f4d890") + line(dx + 35, -160, dx + 35, -70, "#e0cf9a", 4) + rect(dx - 8, -166, 86, 8, "#f6f0e0") for dx in (-250, -150, 90, 190))
    h += rect(-60, -190, 120, 190, "#f6f0e0") + rect(-40, -160, 80, 160, "#5a3e2a") + rect(-110, -20, 220, 20, "#bfae80") + rect(-130, 0, 260, 16, "#a89868") + rect(-150, 16, 300, 14, "#8a7a58")
    b += g(h, x, y, 1.0) + path(f"M{x-110} {y+30} L{x+110} {y+30} L{x+420} {H} L{x-420} {H} Z", "#cdbb90", e=op(.9))
    return b


def n2_road(seed=4, time="dusk"):
    b = vgrad(0, 0, W, 560, "#b8c8c0", "#f0e2c0") + hill(470, "#4a6a4a", seed, 18) + grass(520, ("#5a7a44", "#2e4a28"), seed)
    b += path("M760 520 L860 520 L1500 900 L100 900 Z", "#bba982", e=op(.9))
    for i, x in enumerate((90, 270, 1260, 1450)):
        b += tree(x, 540 + (i % 2) * 90, 380 + (i % 2) * 100, seed=seed + i)
    return b


def n2_yard():
    b = vgrad(0, 0, W, 400, "#b8c4bc", "#e6e2c8") + rect(0, 120, 560, 620, "#a89a80") + rect(1100, 60, 500, 680, "#9a8c74") + rect(560, 220, 540, 520, "#b6a98a")
    b += "".join(rect(x, y, 56, 78, "#3a4650") for x in (60, 200, 340) for y in (180, 330, 480)) + "".join(rect(x, y, 56, 78, "#3a4650") for x in (1150, 1300, 1450) for y in (130, 290, 450))
    b += rect(620, 360, 200, 380, "#5a3e2a") + rect(600, 340, 240, 30, "#6a5a48") + rect(880, 300, 160, 70, "#7a6a58") + vgrad(0, 700, W, 200, "#7a7668", "#4a463e")
    b += ell(900, 840, 160, 18, "#6a7678", op(.7)) + rect(0, 735, W, 14, "#9a9688")
    return b


def n2_pale(c):  # translucent memory glow behind a ghost
    return glow(c[0], c[1], c[2], "#f6ead0", .5)


def n2_Troom():
    """the Trusotsky drawing room in provincial T. (memory): lamplight, sofa, small piano, frames."""
    return drawing_room(night=True, seed=5) + rect(0, 0, W, H, "#e6c890", 0, op(.12))


# ================================================================== CHAPTER IV
@pic("04_01_wakes_on_bed")
def p():
    b = wall("#a89c80", "#9a8e72", "#3a2a1c", 660) + window(250, 110, 300, 360, ("#c4d0cc", "#ece8d4"), rain=False, curtain="#6a7a7a", garden=False)
    b += glow(400, 300, 600, "#fff4d0", .3) + frame(760, 150, 160, 130, "#4a5a50") + rug(1000, 840, 560, "#4a3a44")
    b += bed(1200, 800, 1.2, "#6a3c40", "#e8e2d0") + rect(640, 700, 90, 100, "#4a2e1c") + rect(650, 690, 70, 12, "#e8e2d0") + cup(685, 692, .8)
    b += velchaninov(1020, 805, 1.25, -1, sit=True, coat="#e9e4d8", trousers="#c8c2b4", arm=[(40, 60), (34, -10)], arm2=[(30, 70), (80, 80)])
    b += rect(0, 0, W, H, "#fff6d8", 0, op(.05))
    return b


scene("IV", 1, "04_01_wakes_on_bed", "Velchaninov, just awake, sits on the edge of his bed in the pale morning light, thinking of the dead woman.")


@pic("04_02_ghost_of_natalya")
def p():
    b = wall("#a89c80", "#9a8e72", "#3a2a1c", 660) + window(1120, 110, 300, 360, ("#c4d0cc", "#ece8d4"), rain=False, curtain="#6a7a7a", garden=False) + bed(430, 840, 1.5, "#6a3c40", "#e8e2d0")
    b += n2_pale((560, 330, 280)) + g(natalya_v(0, 0, 1.0, 1, arm=[(10, 60), (40, 80)]), 560, 560, 1.05, 1, op(.4))
    b += velchaninov(900, 880, 1.75, -1, sit=True, coat="#e9e4d8", trousers="#c8c2b4", arm=[(30, 50), (6, -20)], arm2=[(30, 70), (70, 80)], tilt=-4)
    return b


scene("IV", 4, "04_02_ghost_of_natalya", "Velchaninov sits hunched on his bed, and the faint figure of Natalya Vasilyevna rises like a memory in the pale air beside him.")


@pic("04_03_natalya_at_embroidery")
def p():
    b = n2_Troom() + lamp(1120, 640, .9, "#e0a04a", halo=True)
    b += g(table(0, 0, 220, 120, "#7a5a3a"), 1120, 680, 1.0)
    b += natalya_v(760, 905, 1.7, 1, sit=True, seat="#5a2e34", arm=[(40, 60), (80, 40)], arm2=[(30, 50), (84, 56)], dress="#a8b4cc") + embroidery_frame(850, 650)
    b += velchaninov(1380, 880, 1.45, -1, arm=[(10, 70), (-20, 110)], tilt=3)
    return b


scene("IV", 5, "04_03_natalya_at_embroidery", "In provincial T., thin, hard-eyed Natalya Vasilyevna sits at her embroidery in the lamplight while the young Velchaninov watches her, spellbound.", fx="flicker")


@pic("04_04_the_husband_at_home")
def p():
    b = n2_Troom() + g(samovar(0, 0, 1.0), 1330, 690, 1.0) + g(table(0, 0, 300, 120, "#e8e2d0"), 1330, 700, 1.0)
    b += natalya_v(740, 900, 1.7, 1, arm=[(10, 60), (50, 40)], dress="#a8b4cc")
    b += pavel(1000, 900, 1.65, -1, arm=[(40, 40), (90, 20)], arm2=[(-10, 60), (10, 100)])
    b += man(300, 880, 1.5, 1, coat="#3a4a36", trousers="#26283a", hair="#5a4a3a", style="short", moust="#5a4a3a", arm=[(20, 50), (50, 40)])
    return b


scene("IV", 6, "04_04_the_husband_at_home", "In provincial T., Pavel Pavlovich, the model husband, bows and smiles to a guest while his wife stands calmly beside him.", fx="flicker")


@pic("04_05_reading_evening")
def p():
    b = n2_Troom() + g(table(0, 0, 340, 120, "#7a5a3a"), 860, 690, 1.0) + lamp(860, 688, 1.0, "#e0a04a", halo=True)
    b += velchaninov(520, 884, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (90, 30)], arm2=[(30, 60), (100, 50)]) + books(850, 690, 2)
    b += natalya_v(1180, 884, 1.5, -1, sit=True, seat="#4a2e1c", dress="#a8b4cc", arm=[(30, 50), (-50, 40)]) + embroidery_frame(1080, 690)
    b += pavel(1500, 884, 1.4, -1, sit=True, seat="#4a2e1c", arm=[(20, 70), (-30, 80)])
    return b


scene("IV", 8, "04_05_reading_evening", "Evening reading in T.: Velchaninov reads aloud by the lamp while Natalya Vasilyevna embroiders and her husband Pavel Pavlovich listens.", fx="flicker")


@pic("04_06_letter_in_study")
def p():
    b = study(night=True, seed=6) + paper_sheet(900, 640, 90, 56, -6)
    b += velchaninov(640, 800, 1.3, 1, sit=True, seat="#4a2e1c", coat="#2f3550", arm=[(50, 30), (100, 60)], arm2=[(30, 70), (84, 90)], tilt=6)
    b += rect(560, 640, 520, 24, "#4a2e1c") + paper_sheet(920, 632, 100, 62, -5) + paper_sheet(780, 636, 60, 40, 8, "#e8e0cc")
    return b


scene("IV", 9, "04_06_letter_in_study", "Back in Petersburg, Velchaninov sits at his lamp-lit desk with the letter that ended it all: she has loved another.", fx="flicker")


@pic("04_07_walking_to_pokrov")
def p():
    return n2_street(2) + velchaninov(560, 900, 1.5, 1, arm=[(10, 70), (-10, 114)], arm2=[(20, 60), (50, 90)])


scene("IV", 10, "04_07_walking_to_pokrov", "Velchaninov walks along a Petersburg street in the hot morning toward the Pokrov district.")


# ================================================================== CHAPTER V
@pic("05_01_stair_and_weeping")
def p():
    b = n2_stair() + velchaninov(640, 724, 1.25, 1, arm=[(30, 40), (60, 20)], arm2=[(10, 70), (30, 100)], tilt=-4)
    b += mavra(1390, 760, 1.5, -1, wide=1.5, dress="#7a6a58", arm=[(10, 70), (-20, 100)])
    return b


scene("V", 1, "05_01_stair_and_weeping", "On a dirty stone back stair Velchaninov climbs and hears a child sobbing behind a door while a heavy woman stands on the landing.")


@pic("05_02_pavel_scolds_lisa")
def p():
    b = n2_lodging(4) + table(1100, 620, 300, 160, "#9a8a6a") + n2_bottle(1060, 620, .9) + n2_glass(1130, 620, .8)
    b += pavel(780, 890, 1.65, 1, coat="#efe9dc", trousers="#2a2a30", arm=[(50, 20), (84, -40)], arm2=[(-10, 60), (20, 90)])
    b += lisa(470, 892, 1.15, 1, dress="#2a2830", arm=[(20, 40), (60, 10)])
    return b


scene("V", 2, "05_02_pavel_scolds_lisa", "In a shabby furnished room Pavel Pavlovich, in shirtsleeves and red-faced, shouts at little Lisa in her black dress while she reaches out to him in tears.")


@pic("05_03_room_with_champagne")
def p():
    b = n2_lodging(5, bed_=True) + g(table(0, 0, 340, 150, "#a89a78"), 800, 640, 1.0) + n2_bottle(740, 640, 1.0) + n2_glass(800, 640, 1.0) + cup(870, 640, 1.0) + cup(920, 636, .9)
    b += velchaninov(430, 890, 1.5, 1, sit=True, seat="#9a6a3a", arm=[(30, 70), (70, 80)], arm2=[(20, 80), (60, 90)])
    b += pavel(1130, 890, 1.5, -1, sit=True, seat="#c8a868", arm=[(40, 20), (-20, -10)], arm2=[(20, 60), (-30, 70)])
    return b


scene("V", 9, "05_03_room_with_champagne", "Pavel Pavlovich, now in his black coat, apologises to Velchaninov across a table with coffee glasses and a half-drunk bottle of champagne.")


@pic("05_04_whose_girl")
def p():
    b = n2_lodging(6, bed_=False, door_x=880) + glow(790, 500, 480, "#f6e8c0", .2)
    b += velchaninov(430, 890, 1.75, 1, arm=[(20, 60), (50, 20)], arm2=[(10, 70), (30, 110)])
    b += pavel(1340, 890, 1.6, -1, arm=[(-40, 40), (-100, 10)], arm2=[(10, 60), (20, 100)])
    return b


scene("V", 20, "05_04_whose_girl", "Velchaninov, suddenly pale, stands facing Pavel Pavlovich, who smilingly points to the little door and says the girl is their daughter Lisa.")


@pic("05_05_lisa_comes_out")
def p():
    b = n2_lodging(7, bed_=False, door_x=1420) + glow(800, 520, 520, "#f6e8c0", .22)
    b += velchaninov(430, 905, 1.6, 1, sit=True, seat="#a07a4a", arm=[(40, 70), (90, 50)], arm2=[(30, 80), (70, 100)])
    b += lisa(860, 898, 1.5, 1, arm=[(10, 40), (60, 60)]) + pavel(1160, 898, 1.55, -1, arm=[(-30, 60), (-110, 70)], arm2=[(10, 60), (20, 100)])
    return b


scene("V", 37, "05_05_lisa_comes_out", "Pale little Lisa, eyes lowered, is led by her father's hand across the room to Velchaninov, who takes her hand and studies her face.")


@pic("05_06_the_deathbed_tale")
def p():
    b = n2_lodging(8, bed_=False) + glow(1180, 250, 260, "#f6ead0", .45) + ell(1180, 250, 160, 130, "#6a5a48", op(.55))
    b += g(bed(0, 0, 1.0, "#6a5a6a", "#e6dfcf") + natalya_v(30, -100, .5, 1, arm=[(10, 60), (40, 70)]), 1180, 330, .42, 1, op(.55))
    b += velchaninov(500, 895, 1.7, 1, arm=[(30, 40), (80, 70)], arm2=[(10, 70), (30, 110)])
    b += lisa(850, 895, 1.45, 1, arm=[(20, 30), (-40, 70)]) + pavel(1230, 895, 1.55, -1, arm=[(-30, 60), (-60, 20)], arm2=[(10, 60), (20, 100)])
    return b


scene("V", 44, "05_06_the_deathbed_tale", "Velchaninov, on his feet and still holding Lisa's hand, listens to Pavel Pavlovich tell of his wife's death, while Lisa looks reproachfully at her father.")


@pic("05_07_the_proposal")
def p():
    b = n2_lodging(9, bed_=True) + glow(1230, 250, 200, "#e8f0d0", .4) + ell(1230, 250, 130, 110, "#9ab8e0", op(.9))
    b += g(house(0, 0, 1.0, "#e0cf9a", "#7a4a3a") + tree(-210, 0, 170, seed=3) + tree(240, 0, 150, seed=4), 1230, 330, .4, 1, 'clip-path="none"')
    b += velchaninov(520, 895, 1.6, 1, arm=[(50, 20), (120, 0)], arm2=[(-10, 60), (10, 110)])
    b += pavel(1120, 895, 1.5, -1, arm=[(-10, 40), (-30, 10)], arm2=[(-10, 50), (-20, 20)], tilt=6)
    return b


scene("V", 57, "05_07_the_proposal", "Impatient Velchaninov urges Pavel Pavlovich to let him take Lisa to the Pogoreltsev dacha, while Pavel hedges, wringing his hands.")


@pic("05_08_lisa_begs")
def p():
    b = n2_lodging(10, bed_=False, door_x=1260) + glow(800, 500, 520, "#f6e8c0", .2)
    b += velchaninov(430, 895, 1.65, 1, arm=[(20, 50), (60, 70)], arm2=[(10, 70), (30, 110)])
    b += lisa(800, 897, 1.55, -1, arm=[(10, 30), (-30, 50)]) + pavel(1010, 897, 1.5, -1, arm=[(-40, 40), (-80, 70)], arm2=[(10, 60), (20, 100)])
    b += mavra(1400, 895, 1.3, -1, wide=1.5, dress="#7a6a58", arm=[(20, 70), (-10, 100)]) + rect(1230, 850, 90, 50, "#7a5a3a", 6) + rect(1260, 840, 30, 12, "#2a1a14")
    return b


scene("V", 74, "05_08_lisa_begs", "Lisa, wringing her little hands, begs not to be sent away while her father seizes her; the landlady Marya Sysoyevna packs a small bag.")


@pic("05_09_carriage_leaves")
def p():
    y, s = 790, 1.0
    b = n2_yard() + n2_cab_back(560, y, s)
    b += velchaninov(430, n2_cab_seat_feet(y, s, 1.2) - 0 + 0, 1.2, 1, sit=True, arm=[(30, 60), (60, 70)], arm2=[(20, 70), (50, 90)])
    b += lisa(660, y - 110 * s, 1.2, 1, arm=[(30, 20), (80, -60)])
    b += n2_cab_front(560, y, s) + horse(1040, 770, .9, 1) + n2_cabman(560, y, s)
    b += mavra(1310, 895, 1.5, -1, wide=1.5, dress="#7a6a58", arm=[(30, 40), (60, 20)]) + pavel(1500, 895, 1.45, -1, arm=[(-30, 60), (-60, 10)])
    return b


scene("V", 87, "05_09_carriage_leaves", "In the courtyard Lisa, seated in the carriage, throws up her hands toward her pale father as the horses start, with the landlady and Pavel on the step.")


# ================================================================== CHAPTER VI
@pic("06_01_carriage_ride")
def p():
    y, s = 850, 1.3
    b = n2_street(3) + n2_cab_back(620, y, s)
    b += velchaninov(430, n2_cab_seat_feet(y, s, 1.5), 1.5, 1, sit=True, arm=[(40, 60), (90, 40)], arm2=[(30, 70), (70, 80)])
    b += lisa(740, y - 110 * s, 1.4, -1, arm=[(0, 40), (-30, 20)])
    b += n2_cab_front(620, y, s) + horse(1330, 840, 1.1, 1) + n2_cabman(620, y, s)
    return b


scene("VI", 1, "06_01_carriage_ride", "Velchaninov and Lisa ride through the Petersburg streets in a hired carriage; she glares at him, angry and tearful.")


@pic("06_02_hand_in_hand")
def p():
    y, s = 880, 1.4
    b = n2_road(4) + n2_cab_back(800, y, s)
    b += velchaninov(540, n2_cab_seat_feet(y, s, 1.7), 1.7, 1, sit=True, arm=[(40, 70), (110, 90)], arm2=[(20, 80), (60, 100)])
    b += lisa(1000, y - 110 * s, 1.7, -1, arm=[(10, 40), (-90, 30)])
    b += n2_cab_front(800, y, s)
    return b


scene("VI", 16, "06_02_hand_in_hand", "Out on the road to Lesnoy Velchaninov, holding Lisa's hand, talks to her warmly, and she begins, guardedly, to listen.")


@pic("06_03_arrival_at_dacha")
def p():
    b = n2_dacha(1000, 640)
    b += velchaninov(500, 895, 1.5, 1, arm=[(30, 40), (60, 20)], arm2=[(10, 60), (20, 100)]) + lisa(310, 900, 1.2, 1, arm=[(10, 40), (10, 70)])
    kids = [(620, 870, "#c8606a"), (720, 890, "#6a9a78"), (820, 880, "#d8c070"), (910, 898, "#7a8ab8")]
    b += "".join(child(x, y, 1.7 + (i % 2) * .3, -1, col=c, hair=["#5a3a22", "#e2b45c", "#2a1a14", "#8a5a30"][i]) for i, (x, y, c) in enumerate(kids))
    b += klavdia(1230, 700, 1.2, -1, arm=[(10, 60), (40, 40)]) + man(1380, 700, 1.15, -1, coat="#4a4a58", trousers="#26283a", hair="#8a8070", style="short", moust="#8a8070", wide=1.15)
    return b


scene("VI", 18, "06_03_arrival_at_dacha", "At the sunny dacha a crowd of laughing children rushes to Velchaninov and stares at shy Lisa while Klavdia Petrovna and her husband come out onto the porch.")


@pic("06_04_confession_to_klavdia")
def p():
    b = wallroom("#a8a888", "#98987a", lit=False, wx=1180, seed=3) + piano(220, 660, 1.0) + g(table(0, 0, 220, 120, "#7a5a3a"), 740, 690, 1.0)
    b += velchaninov(520, 890, 1.65, 1, arm=[(50, 30), (100, -10)], arm2=[(10, 60), (30, 100)])
    b += klavdia(1020, 890, 1.55, -1, arm=[(0, 60), (-20, 40)], arm2=[(0, 70), (-10, 110)])
    return b


scene("VI", 22, "06_04_confession_to_klavdia", "In a side room of the dacha Velchaninov, flushed and urgent, confides to Klavdia Petrovna that Lisa is his own daughter.")


@pic("06_05_klavdia_worried")
def p():
    b = wallroom("#b0a484", "#a09474", lit=False, wx=260, seed=8, curtain="#5a6a5a") + sofa(1280, 760, 300, "#4a5a54") + lamp(560, 660, .6, "#e0a04a", halo=False)
    b += klavdia(430, 905, 1.95, 1, arm=[(10, 60), (-20, 40)], arm2=[(0, 70), (20, 100)])
    b += velchaninov(1000, 905, 1.7, -1, arm=[(-60, 20), (-140, -30)], arm2=[(-10, 60), (-30, 100)], tilt=4)
    return b


scene("VI", 29, "06_05_klavdia_worried", "Klavdia Petrovna listens anxiously and warns him to be careful, while Velchaninov pours out his fevered suspicions about the husband.")


@pic("06_06_lisa_whispers")
def p():
    b = wallroom("#8a8460", "#7c7656", lit=True, wx=1260, seed=9) + rect(0, 0, W, H, "#1a1226", 0, op(.25))
    b += n2_door(120, 700, 170, 390, "#4a3424", open_=True) + child(260, 640, 1.2, 1, col="#a8484a") + child(160, 660, 1.0, 1, col="#6a9a78")
    b += velchaninov(720, 905, 1.7, 1, arm=[(30, 60), (80, 110)], arm2=[(30, 70), (70, 120)], tilt=10)
    b += lisa(1060, 905, 1.65, -1, arm=[(-30, 30), (-90, 0)])
    return b


scene("VI", 31, "06_06_lisa_whispers", "Lisa pulls Velchaninov into a corner, clutching his sleeve in terror, to whisper that her father wanted to hang himself, while the other children wait at the door.")


@pic("06_07_ride_back_alone")
def p():
    y, s = 840, 1.2
    b = n2_road(5) + rect(0, 0, W, H, "#3a4a6a", 0, op(.22)) + n2_cab_back(800, y, s)
    b += velchaninov(660, n2_cab_seat_feet(y, s, 1.4), 1.4, 1, sit=True, arm=[(40, 60), (20, -10)], arm2=[(30, 70), (70, 90)], tilt=4)
    b += n2_cab_front(800, y, s) + horse(1330, 830, 1.05, 1) + n2_cabman(800, y, s)
    return b


scene("VI", 39, "06_07_ride_back_alone", "Velchaninov rides back to the city alone at dusk, feverish with jealous thoughts about Lisa and the word she whispered.")
