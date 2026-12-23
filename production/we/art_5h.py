#!/usr/bin/env python3
"""We, block 5: the pictures WITHOUT people (plan_5.json, people=false): ticket_room, stone_wasteland, stockings_page, desk_sunset_unif, night_election.
Each function takes no arguments and returns the SVG body (no <svg> wrapper), 1600x900. Composed from we_common helpers."""
from we_common import *


# ---------------------------------------------------------------- helpers (module-private names start with h5_)
def h5_rot(inner, x, y, deg):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({deg})">{inner}</g>'


def h5_blinds():
    """pale blue-grey roller blinds over the glass walls: vertical slats, dark seams, a few bright slits of daylight."""
    r = R(51)
    b = ""
    for x0, x1 in ((0, 380), (380, 790), (790, 1200), (1200, 1600)):
        b += rect(x0 + 6, 28, x1 - x0 - 12, 580, "#a9b8cc", 2, op(.96))
        b += "".join(line(xx, 34, xx, 604, "#7e91ab", 2, op(.45)) for xx in range(x0 + 22, x1 - 10, 16))
        b += line(x0 + 6, 300, x1 - 6, 300, "#56678a", 3, op(.5))
        b += rect(x0 + 6, 598, x1 - x0 - 12, 10, "#7e91ab", 2)
        for _ in range(2):
            sx = r.uniform(x0 + 30, x1 - 30)
            b += rect(sx, 40, 4, 540, "#fff8e0", 0, op(f"{r.uniform(.55, .9):.2f}"))
    return b


def h5_hills(y, col, seed, amp):
    return hill(y, col, seed, amp)


def h5_rubble(x, y, w, seed=1):
    """broken stone blocks at the foot of the ruin: flat fills, no outlines."""
    r = R(seed)
    out = ""
    for _ in range(int(w / 22)):
        bx, bw, bh = x + r.uniform(0, w), r.uniform(30, 84), r.uniform(16, 44)
        out += path(f"M{bx:.0f} {y:.0f} L{bx + bw * .15:.0f} {y - bh:.0f} L{bx + bw * .9:.0f} {y - bh * .8:.0f} L{bx + bw:.0f} {y:.0f} Z", mix("#8a7450", "#c8b888", r.uniform(0, .6)))
    return out


def h5_stone_building():
    """the stranded stone ship: broken ribs, yellow-red brick jaws, a stove with a tall chimney, all on the rubble."""
    b = ""
    # yellow brick main body with a jagged roofline and red brick patches
    b += path("M560 700 L560 520 L600 488 L634 512 L690 430 L738 512 L790 470 L830 536 L900 508 L902 700 Z", "#c9a050")
    b += "".join(rect(x, y, 34, 14, "#a8482e", 0, op(.8)) for x, y in ((584, 560), (640, 600), (700, 540), (760, 610), (820, 572), (866, 640), (600, 650)))
    b += "".join(line(560, y, 902, y, "#8a6a30", 2, op(.6)) for y in range(560, 700, 26))
    # broken wall jaws, left and right
    b += path("M420 700 L420 566 L456 544 L478 600 L512 578 L524 700 Z", "#d4a858") + path("M1000 700 L1000 596 L1036 572 L1066 614 L1100 580 L1120 700 Z", "#d4a858")
    b += "".join(rect(x, y, 30, 12, "#9a4a38", 0, op(.85)) for x, y in ((432, 600), (474, 640), (1010, 630), (1050, 600)))
    # ribs of stone rising out of the rubble like a hull frame
    for k in range(5):
        x = 600 + k * 68
        b += path(f"M{x} 690 Q{x + 24} {520 - k * 6} {x + 62} 470", "none", "#d6cdb4", 14)
    # ancient stove with a tall vertical brick chimney
    b += rect(864, 600, 84, 92, "#6a4a3a", 4) + rect(878, 616, 56, 34, "#2a1a14", 3, op(.85))
    b += rect(888, 420, 26, 186, "#8a4a34", 2) + "".join(line(888, y, 914, y, "#5a2a1e", 2) for y in range(440, 600, 22)) + rect(882, 410, 38, 14, "#5a2a1e", 2)
    return b


def h5_fence_left():
    """an old wooden fence with a wicket on the left."""
    b = rect(40, 540, 340, 14, "#6a5034", 2) + rect(40, 600, 340, 10, "#6a5034", 2)
    b += "".join(rect(x, 520, 14, 180, "#5a4028", 2) for x in range(40, 380, 46))
    b += rect(210, 520, 76, 180, "#8a6a48", 2) + line(248, 520, 248, 700, "#5a4028", 4) + rect(268, 616, 6, 6, "#c8b070")
    return b


def h5_forest_right():
    """the Green Wall top with dark forest above it (far right)."""
    b = ell(1480, 470, 280, 60, "#1a3a2a", op(.7))
    b += "".join(tree(x, 500, 230 + (i % 3) * 40, "#1a1a14", ("#1e4a2e", "#27583a", "#163424"), seed=40 + i) for i, x in enumerate((1290, 1370, 1450, 1530, 1600)))
    b += green_wall(700, 230, 1340, 1600, 5)
    return b


def ticket_room():
    """D-503's glass room shut away by pale roller blinds; the pink ticket on the glass table is the only warm spot."""
    b = glass_room(view=True)
    b += h5_blinds()
    b += rect(0, 0, W, 640, "#1e2a40", 0, op(.22))
    b += glass_table(780, 700, 1.4)
    b += rect(590, 500, 170, 12, "#f2f2ea", 2) + line(610, 506, 740, 506, "#7e91ab", 2) + rect(820, 486, 80, 6, "#e9c24e", 2)
    b += glow(780, 520, 170, "#ff8fb0", .55)
    b += pink_ticket(780, 520, .9, rot=-8, num="I-330")
    b += rect(700, 500, 96, 16, "#fff8f2", 2) + line(710, 508, 790, 508, "#8e9aa8", 2)
    b += line(860, 508, 960, 498, "#2a2a48", 9) + line(960, 498, 976, 494, "#e3b83c", 4)
    return b


def stone_wasteland():
    """a grey-yellow wasteland behind the Ancient House fence: a stone ship of ruins in the rubble, under a violet-grey sky."""
    b = vgrad(0, 0, W, 640, "#7a7298", "#a49cba", "#d0c8d6")
    b += clouds_of(5, 7, 30, 240, "#b8b0c8", .7) + clouds_of(8, 4, 260, 320, "#9a92b4", .55)
    b += "".join(path(f"M{x} {y} L{x + 220} {y - 10} L{x + 220} {y - 6} L{x} {y + 4} Z", "#ffffff", e=op(.18)) for x, y in ((120, 120), (640, 200), (1100, 90), (1380, 300), (300, 300)))
    b += h5_hills(520, "#8a8a6a", 3, 30) + h5_hills(580, "#6e6e52", 4, 20)
    b += vgrad(0, 600, W, 300, "#c8b47a", "#8a7a4c")
    b += tufts(7, 600, 880, 40, "#7a7044")
    b += h5_rubble(380, 720, 720, 9)
    b += h5_stone_building()
    b += h5_fence_left() + h5_forest_right()
    b += birds(6, 7, 120, 330, "#2a2430", 200, 1200, 1.1)
    b += wind(4, 34, "#e8e4f0", .35, 560, 900)
    return b


def stockings_page():
    """a close still life on the glass table after she left: manuscript, a pair of black stockings, pen, ticket stub, gold badge."""
    b = vgrad(0, 0, W, 540, "#dfeaf4", "#b8cce0")
    b += rect(0, 0, 520, 540, "#cfe0ee", 0, op(.5)) + glow(60, 300, 520, "#e6f4ff", .45)
    b += glow(1400, 140, 320, "#ffd890", .45) + circ(1400, 120, 22, "#fff0c0") + ell(1400, 120, 60, 60, "#ffd890", op(.3))
    b += rect(700, 420, 460, 70, "#4a5a78", 26, op(.8)) + table_of_hours(1200, 300, .6)
    b += vgrad(0, 540, W, 360, "#e6f2fb", "#9ab4cc")
    b += rect(0, 820, W, 80, "#6a7a90")
    b += line(0, 820, W, 820, "#ffffff", 4, op(.6))
    b += "".join(circ(x, y, 3, "#f2d24a", op(.4)) for x, y in ((140, 620), (240, 700), (1200, 740), (1340, 650), (420, 860), (980, 790), (520, 610)))
    # open manuscript, pages in disorder
    for x, y, r in ((360, 640, -6), (560, 610, 8), (470, 700, -2), (660, 690, 12)):
        pg = rect(-120, -80, 240, 160, "#f8f8f4", 2) + rect(-120, -80, 240, 160, "none", 2, 'stroke="#c8ccd4" stroke-width="2"')
        pg += "".join(line(-100, -56 + k * 18, 100 - (k % 3) * 22, -56 + k * 18, "#9aa0aa", 3) for k in range(8))
        b += h5_rot(pg, x, y, r)
    # the long black stockings, one dangling over the table edge
    b += path("M380 640 C500 596 606 652 624 704 C640 752 612 790 604 812 L618 828 C644 800 662 752 646 704 C626 644 516 606 380 656 Z", "#151218")
    b += path("M690 690 C760 640 830 700 838 762 C846 822 834 866 842 900 L860 900 C856 850 866 800 854 752 C840 690 770 632 690 700 Z", "#151218")
    b += path("M400 640 C500 612 580 650 600 690", "none", "#3a3440", 3, op(.6)) + path("M712 690 C770 652 818 700 826 758", "none", "#3a3440", 3, op(.6))
    # pen, ticket stub, round gold watch-badge
    b += line(1000, 680, 1200, 720, "#2a2a48", 12) + path("M1200 720 L1218 728 L1200 732 Z", "#e3b83c")
    b += h5_rot(rect(-40, -20, 80, 40, "#f6a8c0", 4) + line(-26, -6, 26, -6, "#d9628a", 2) + line(-26, 6, 26, 6, "#d9628a", 2), 1100, 620, -12)
    b += circ(960, 740, 30, "#c79a4a") + circ(960, 740, 24, "#e3b83c") + circ(960, 740, 10, "#f4d878") + line(960, 740, 960, 728, "#8a6a20", 3)
    return b


def desk_sunset_unif():
    """D-503's glass room at feverish sunset; the new unif hangs over the chair beside the new shoes."""
    b = glass_room(view=True)
    b += vgrad(0, 0, W, 640, "#ff9ab0", "#c86ab8", "#5a3a98") + rect(0, 0, W, 640, "#ff8aa8", 0, op(.2))
    b += glow(1500, 560, 720, "#ff7aa0", .7) + glow(200, 120, 400, "#ffb070", .3)
    b += "".join(path(f"M{x} 740 L{x + 500} 700 L{x + 520} 706 L{x + 20} 746 Z", "#ff8ab0", e=op(.35)) for x in (700, 1000, 1280))
    b += rect(0, 0, W, 640, "#ffffff", 0, op(.05)) + glow(1170, 260, 240, "#ffd870", .35)
    b += glass_table(780, 700, 1.4)
    # the heap of manuscript pages on the glass table
    for x, y, r in ((700, 508, -4), (730, 506, 6), (760, 510, -2)):
        b += h5_rot(rect(-50, -8, 100, 16, "#f2f2ea", 2) + line(-40, -2, 36, -2, "#9aa0aa", 2), x, y, r)
    # a drinking glass of water with the pink light in it, and a pen
    b += path("M900 470 L908 520 L934 520 L942 470 Z", "#f4f8fc", e=op(.55)) + path("M902 488 L907 518 L935 518 L940 488 Z", "#ff9ac0", e=op(.7))
    b += line(640, 500, 790, 488, "#2a2a48", 7)
    # a glass chair turned away from the window
    b += glass_chair(560, 706, .95, -1)
    # the new blue-grey unif, folded over the back of the folding chair, its gold badge
    b += path("M1010 470 C1030 452 1076 452 1094 470 L1116 600 L1098 606 L1088 520 L1088 650 L1014 650 L1014 520 L1004 606 L986 600 Z", "#7e91ab")
    b += path("M1030 470 L1050 500 L1074 470 Z", "#a6b6cc") + rect(1036, 520, 30, 36, "#697c97", 3) + circ(1051, 540, 9, "#e3b83c") + circ(1051, 540, 4, "#fff3c0")
    # new shoes on the floor
    b += path("M1100 800 Q1110 780 1146 782 L1168 800 L1168 814 L1100 814 Z", "#3a2a22") + path("M1186 806 Q1196 788 1226 790 L1244 806 L1244 818 L1186 818 Z", "#3a2a22")
    b += rect(1100, 814, 68, 6, "#e8e0d4") + rect(1186, 818, 58, 6, "#e8e0d4")
    return b


def h5_shadow(x, y, s=1.0):
    """a long cloaked silhouette (no face, no person's features) creeping along a wall."""
    return g(path("M0 0 L-44 -150 Q-40 -196 0 -206 Q40 -196 44 -150 L70 0 Z", "#08060e", e=op(.7)) + path("M-30 -200 Q0 -240 30 -200 L24 -170 L-24 -170 Z", "#08060e", e=op(.7)), x, y, s)


def night_election():
    """the ancients' secret election in a dark old square: brick walls, torches, a ballot box, long cloaked shadows; no people."""
    b = vgrad(0, 0, W, 640, "#06082a", "#1a1c4a", "#33284e") + stars(14, 70, 420)
    b += circ(1280, 130, 24, "#f0eedd") + circ(1290, 122, 22, "#13153a")
    # tall dark brick houses with black windows on both sides and across the back
    for x0, x1, top in ((-20, 300, 110), (1300, 1620, 130), (320, 1280, 300)):
        b += rect(x0, top, x1 - x0, 660 - top, "#3a1e1e") + rect(x0, top, x1 - x0, 6, "#5a2e26")
        for yy in range(top + 26, 650, 58):
            for xx in range(x0 + 22, x1 - 30, 60):
                b += rect(xx, yy, 28, 38, "#0a0810") + rect(xx - 3, yy + 40, 34, 5, "#5a2e26")
        b += "".join(line(x0, yy, x1, yy, "#2a1414", 2, op(.6)) for yy in range(top + 30, 650, 58))
    b += glow(960, 660, 540, "#ff5030", .22) + glow(640, 700, 380, "#ff6a3a", .18)
    # the cobbled ground, wet shine
    b += vgrad(0, 640, W, 260, "#3a2a2e", "#120e18")
    b += "".join(ell(x + (k % 2) * 30, 660 + k * 36 + ((x // 80) % 3), 34, 9, "#4a3a40", op(.45)) for k in range(0, 6) for x in range(-40, W, 80))
    b += "".join(path(f"M{x} {y} L{x + 160} {y - 4}", "none", "#c8b8d8", 4, op(.22)) for x, y in ((260, 760), (980, 800), (560, 850), (1240, 720)))
    # the crooked old lamp post
    b += f'<g transform="rotate(-4 470 690)">{lamp_post(470, 690, 1.0)}</g>'
    # torches in iron holders along the walls, flames bent by the wind, smoke drifting
    for x, y, s in ((150, 590, .6), (420, 540, .5), (1180, 540, .55), (1460, 600, .7)):
        b += rect(x - 8, y, 16, 26, "#2a2a30", 2) + glow(x, y - 120, 200, "#ff5a2a", .45)
        b += fire(x, y, s)
    b += smoke(700, 520, 1.0, "#3a3a4a") + smoke(1120, 500, .9, "#3a3a4a")
    # the ballot box on a stone block, a lit torch beside it
    b += rect(700, 690, 170, 60, "#5a5a68", 4) + rect(740, 620, 100, 78, "#6a4a2a", 4) + rect(744, 636, 92, 10, "#2a1a10", 2)
    b += glow(900, 640, 150, "#ff6a3a", .45) + rect(898, 640, 10, 70, "#4a3a2a", 2) + fire(904, 652, .42)
    # long cloaked shadows creeping along the walls and over the cobbles
    b += h5_shadow(120, 720, 1.4) + h5_shadow(300, 700, 1.1) + h5_shadow(1330, 720, 1.5) + h5_shadow(1520, 700, 1.2) + h5_shadow(560, 850, 1.1)
    return b


if __name__ == "__main__":
    import artlib
    for _n in ("ticket_room", "stone_wasteland", "stockings_page", "desk_sunset_unif", "night_election"):
        print(_n, len(globals()[_n]()))
