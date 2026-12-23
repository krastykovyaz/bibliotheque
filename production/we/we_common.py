#!/usr/bin/env python3
"""we_common.py: shared drawing code for the illustrations of We (Zamyatin), 1600x900, flat colour, on top of artlib. Use:  from we_common import *   (artlib helpers come with it:
svg rect circ ell path line g vgrad glow op R W H INK GOLD ...). Importing draws nothing. Every function returns an SVG string fragment; wrap the sum in artlib.svg(...).
CONVENTIONS. Figures: (x, y) = the point between the FEET, s = scale (1.0 = a person 335 px tall), flip = 1 or -1 (mirrors; the badge number is un-mirrored). All figures are drawn from the
FRONT (or from the BACK with back=True), not in profile, so rows of numbers look right either way. Every cast function takes (x, y, s=1.0, flip=1, pose="stand", back=False, num=None, **kw);
poses: "stand","walk","sit","arm_up","arms_up","point","clasp" (sit: hip 92 px above the floor, legs to the right, put a chair/seat of your own under it, e.g. glass_chair/folding_chair;
back=True = seen from behind, no face, no badge). num= text on the gold badge (default is the person's own number). Extra **kw are passed to the figure engine _fig (see its parameters).
  _fig(...) engine parameters (pass as **kw to override a cast member): head=dict(rx ry ear skin hs=crop|curly|bob|bobfull|grey|fringe|none hc eyes=dot|round|slant|narrow|tired brows=flat|anx|x|heavy|thin mouth=...), build, tall, unif, skin(hands), sheen, skirt, lean, hands, hairy, trim, collar, cap.
Full-picture backgrounds take no position and return sky + ground (call them first, add figures after); props take (x, y, s ...) with y = the floor/ground line.
Floor/ground lines to stand figures on: glass_room 640..880, glass_city/avenue/dock/cube_square see the notes below.

COLOUR LANGUAGE: blue-grey = order (UNIF); pink = O-90; yellow + black + red = I-330; green = the wild beyond the Wall; red-brown = the Ancient House; gold = badges, the Table of Hours.

CAST (all return a figure):
  d503(x, y, s=1.0, flip=1, pose="stand", back=False, num=None)            D-503: short sturdy, round cropped head, ears sticking out, anxious brows, big hairy hands (scale .93)
  i330(x, y, s=1.0, flip=1, pose="stand", variant="unif"|"black"|"yellow", back=False, num=None)   I-330: slim tall, dark bob, X brows, sharp half-smile; black = long black ancient dress, yellow = short yellow dress + black hat
  o90(x, y, s=1.0, flip=1, pose="stand", ...)                               O-90: small round, blonde, round blue eyes, pink lips and cheeks, pink collar
  r13(x, y, s=1.0, flip=1, pose="stand", ...)                               R-13 the poet: round head, thick lips, spluttering open mouth, curly crop, brown skin
  s4711(x, y, s=1.0, flip=1, pose="stand", ...)                             S-4711 the Guardian: tall, stooped S-shape, ears like handles, narrow slanted eyes, grey unif
  u_monitor(x, y, s=1.0, flip=1, pose="clasp", ...)                         U, the house-controller: elderly, grey, hanging fish-gill cheeks
  benefactor(x, y, s=1.0, flip=1, pose="stand", ...)                        the Benefactor: huge old man in a white robe, heavy iron-grey hands (scale 1.3)
  second_builder(x, y, s=1.0, flip=1, pose="stand", ...)                    the Second Builder: plate-flat faience face
  doctor(x, y, s=1.0, flip=1, pose="stand", ...)                            the doctor: thin, papery, blue-white gown, round glasses
  plapa(x, y, s=1.0, flip=1, **kw)                                          the robot teacher: metal body, loudspeaker head
  guard(x, y, s=1.0, flip=1, pose="stand", ...)                             a Guardian: dark-grey unif, long arms, cap
  poet(x, y, s=1.0, flip=1, pose="stand", ...)                              an old State Poet: bald, laurel wreath, white-and-gold unif
  number_man(x, y, s=1.0, flip=1, pose="stand", seed=0, back=False, num=None)      an anonymous man in unif; seed changes head, ears, brows, skin, number
  number_woman(x, y, s=1.0, flip=1, pose="stand", seed=0, back=False, num=None)    an anonymous woman in unif (sheen), hair varies with the seed
  old_woman(x, y, s=1.0, flip=1, pose="stand", ...)                         the gatekeeper of the Ancient House: bent, brown shawl, withered face
  crowd(x, y, cols=4, rows=6, s=1.0, back=False, gap=96, row_gap=64, shrink=.9, stagger=False, seed=1, women=.35, vp_x=None)
        rows of identical numbers in perspective, x = centre, y = feet of the NEAREST row; further rows go up and shrink. back=True: seen from behind. Draws far rows first.
  column(x, y, n=5, s=1.0, back=False, dx=-80, ...)                         a marching column of fours seen from the side/up the street: n rows receding to the left (dx<0) or right
  figure helpers: badge(x, y, r=14, num, flip=1), hand(x, y, r=10, skin, hairy=False), mix(c1, c2, t), shade(c, t), tint(c, t); palette: UNIF UNIF_D UNIF_L BADGE SK PINK GLASS GREEN BRICK STEEL

PLACES (full backgrounds, no arguments about position):
  sky(kind="day"|"noon"|"dusk"|"dawn"|"night"|"storm")          pure blue sky 0..600
  glass_city(horizon=560, time="day"|"dusk", seed=3)              sky + rows of transparent cubes with sunlit glints + glass pavement; stand figures at y 640..880
  avenue(time="day")                                              perspective street between glass houses, glass pavement, vanishing point (800, 400); figures y 600..880 (smaller higher)
  glass_room(view=True)                                           D-503's room: glass walls, bed (left), glass table (centre), folding chair, the Table of Hours on the wall; floor y 640..880
  ancient_room()                                                  I-330's colourful apartment: green wall, orange curtain, red piano (right), yellow lamp, Buddha, yellow dress on a screen; floor 650..880
  ancient_house_scene(time="day")                                 courtyard with the Ancient House (+ yellow door), old trees; ground 640..880
  green_wall_scene(time="day")                                    the Green Wall of glass-green blocks seen from the city, wild forest above it; ground 640..880
  wild_forest(y0=470)                                             the wild green beyond the Wall (prop layer, draw after sky)
  dock(ship=True)                                                 the Integral on its slip with gantries, glass floor; ground 600..880
  cube_square(crowd=True)                                         Cube Square: concentric tribunes (66 rings), the Cube in the centre; ground is the arena
  auditorium()                                                    interior of the glass hemisphere with circular rows of shorn heads; stage at the bottom (figures y 800..890)
  gas_bell_room()                                                 white glass room with the Gas Bell on a table (gas_bell prop)
  operating_hall()                                                white glass operating hall with a glass table and a big lamp; floor 640..880
  musical_factory()                                               hall with the fantastic organ of tubes and funnels
  tunnel(lamps=True)                                              Mephi underground: arched brick tunnel in perspective, dim bulbs, puddles, vanishing point (800, 430)
  train_interior()                                                the underground train inside: seats, straps, windows with passing lights; floor 700..880
  night_city()                                                    glass city at night: lit cubes, searchlights, stars
  wall_blown_up()                                                 the end: the Wall breached, forest and wind pouring in, birds, fire; ground 640..880
PROPS (x, y = base on the floor unless noted):
  integral_ship(x, y, s=1.0, flip=1, tilt=0, flames=False)        the spaceship, ~760*s wide, y = lowest point of the keel
  train_car(x, y, s=1.0, flip=1)                                  glass-steel train car, side view, ~560*s wide
  gas_bell(x, y, s=1.0, gas=True)  glass_table(x, y, s=1.0)  glass_chair(x, y, s=1.0, flip=1)  folding_chair(x, y, s=1.0, flip=1)  glass_bed(x, y, s=1.0, flip=1)
  glass_cube(x, y, w=260, h=300, o=.3)   a transparent house;  red_piano(x, y, s=1.0)  buddha(x, y, s=1.0)  yellow_lamp(x, y, s=1.0)  yellow_dress(x, y, s=1.0)
  ancient_house_facade(x, y, s=1.0)   brick house with yellow door (~700*s wide);  green_wall(y=640, h=230, x0=0, x1=1600)  the wall itself (blocks) with ground line y
  table_of_hours(x, y, s=1.0)   (x, y) = CENTRE of the golden tablet (~300x380);  pink_ticket(x, y, s=1.0, rot=0, num="D-503")  centre of the coupon
  lamp_post(x, y, s=1.0)  funnel(x, y, s=1.0, flip=1)  glass_door(x, y, s=1.0)
EFFECTS: stars(seed=1, n=90, h=560)  birds(seed=1, n=9, y0=80, y1=420, col=INK, x0=0, x1=1600, size=1.0)  fire(x, y, s=1.0)  smoke(x, y, s=1.0, col="#555")  wind(seed=1, n=30, col="#ffffff", o=.5)
  clouds_of(seed, n=5, y0=60, y1=260, col="#ffffff", o=.6)  sunrays(x, y, o=.25)  pavement(y0=600, col...)  rubble(x, y, w, seed)
SHEET: sheet(out_dir) writes contact-sheet PNGs (cast + places) with headless Chrome. python we_common.py OUTDIR does the same.
NO gore anywhere: violence is shown only by shadows, smoke, an empty chair, a pale figure lying with a closed gown.
"""
import json, math, os, subprocess, sys
import artlib
from artlib import *
from artlib import _id

# ---------------------------------------------------------------- palette
UNIF, UNIF_D, UNIF_L, UNIF_G = "#7e91ab", "#697c97", "#a6b6cc", "#6c6f78"
BADGE = "#e3b83c"
SK, SK_P, SK_B = "#e9c6a8", "#f0d9c4", "#80533a"
PINK, PINK_D = "#ef8fae", "#d9628a"
GLASS, GLASS_E = "#e6f2fa", "#bcd8ec"
SKYB = "#5fa6e6"
GREEN, GREEN_D, GREEN_L = "#3f8a4a", "#26603a", "#78b85c"
BRICK, BRICK_D = "#8a3e2e", "#6a2c22"
STEEL = "#8e9aa8"


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    """mix two '#rrggbb' colours: t=0 gives a, t=1 gives b."""
    x, y = _hex(a), _hex(b)
    return "#%02x%02x%02x" % tuple(int(x[i] + (y[i] - x[i]) * t) for i in range(3))


def shade(c, t=.18): return mix(c, "#000000", t)
def tint(c, t=.25): return mix(c, "#ffffff", t)


# ---------------------------------------------------------------- the figure engine
def hand(x, y, r=10, skin=SK, hairy=False):
    b = circ(x, y, r, skin)
    if hairy:
        b += "".join(line(x - r * .6 + i * r * .4, y - r * .2, x - r * .6 + i * r * .4 + 1, y - r * .8, "#2a1c14", 1.6) for i in range(4))
    return b


def badge(x, y, r=14, num="D-503", flip=1):
    return (circ(x, y, r, BADGE) + circ(x, y, r - 2.5, "none", 'stroke="#a07c1c" stroke-width="1.4"') +
            f'<text transform="translate({x:.1f} {y+3.2:.1f}) scale({flip} 1)" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="{max(7, r*.62):.1f}" text-anchor="middle" fill="#4a3408">{num}</text>')


def _headfig(cx, cy, p, back=False):
    rx, ry = p.get("rx", 24), p.get("ry", 29)
    skin = p.get("skin", SK)
    sk2 = shade(skin, .14)
    b = rect(cx - 9 * rx / 24, cy + ry - 10, 18 * rx / 24, 24, sk2)
    ear = p.get("ear", 6)
    if p.get("handles"):
        for sd in (-1, 1):
            b += path(f"M{cx+sd*(rx-3)} {cy-8} C{cx+sd*(rx+26)} {cy-22} {cx+sd*(rx+28)} {cy+22} {cx+sd*(rx-2)} {cy+14}", "none", skin, 6)
    else:
        for sd in (-1, 1):
            b += ell(cx + sd * rx * .98, cy + 2, ear, ear * 1.5, skin) + ell(cx + sd * rx * .98, cy + 2, ear * .5, ear * .9, sk2)
    b += ell(cx, cy, rx, ry, skin)
    if p.get("flatface"):
        b += rect(cx - rx, cy - ry * .86, rx * 2, ry * 1.8, skin, 12) + rect(cx - rx + 6, cy - ry * .8, 12, ry * 1.4, "#ffffff", 6, op(.3))
    hair = p.get("hair")
    hc = p.get("hc", "#2a1c14")
    hs = p.get("hs", "crop")
    y0 = cy - 6
    if hair is not False:
        if hs == "crop":
            b += path(f"M{cx-rx} {y0} C{cx-rx-2} {cy-ry*1.5} {cx+rx+2} {cy-ry*1.5} {cx+rx} {y0} C{cx+rx*.7} {cy-ry*.62} {cx-rx*.7} {cy-ry*.62} {cx-rx} {y0} Z", hc, e=op(.9 if not back else 1))
        elif hs == "curly":
            for k in range(11):
                a = math.pi * (1.05 + .9 * k / 10)
                b += circ(cx + math.cos(a) * rx * 1.02, cy - 4 + math.sin(a) * ry * 1.02, 7.5, hc)
            b += ell(cx, cy - ry * .62, rx * .95, ry * .42, hc)
        elif hs == "bob":
            b += path(f"M{cx-rx-3} {cy+ry*.55} C{cx-rx-10} {cy-ry*1.6} {cx+rx+10} {cy-ry*1.6} {cx+rx+3} {cy+ry*.55} L{cx+rx-5} {cy+ry*.5} C{cx+rx-5} {cy-ry*.1} {cx+rx*.6} {cy-ry*.62} {cx} {cy-ry*.7} C{cx-rx*.6} {cy-ry*.62} {cx-rx+5} {cy-ry*.1} {cx-rx+5} {cy+ry*.5} Z", hc)
        elif hs == "bobfull":
            b += path(f"M{cx-rx-3} {cy+ry*.55} C{cx-rx-10} {cy-ry*1.6} {cx+rx+10} {cy-ry*1.6} {cx+rx+3} {cy+ry*.55} Z", hc)
        elif hs == "grey":
            b += path(f"M{cx-rx} {y0} C{cx-rx-2} {cy-ry*1.4} {cx+rx+2} {cy-ry*1.4} {cx+rx} {y0} C{cx+rx*.6} {cy-ry*.7} {cx-rx*.6} {cy-ry*.7} {cx-rx} {y0} Z", hc)
        elif hs == "fringe":
            b += path(f"M{cx-rx-2} {cy+ry*.3} C{cx-rx-8} {cy-ry*1.6} {cx+rx+8} {cy-ry*1.6} {cx+rx+2} {cy+ry*.3} C{cx+rx*.8} {cy-ry*.3} {cx-rx*.8} {cy-ry*.5} {cx-rx-2} {cy+ry*.3} Z", hc)
    if back:
        if hair is False or hs == "none":
            b += ell(cx, cy + 4, rx * .9, ry * .8, shade(skin, .06), op(.5))
        else:
            b += ell(cx, cy + 2, rx * 1.03, ry * 1.02, hc)
            if hs == "curly": b += "".join(circ(cx + math.cos(a_) * rx * 1.02, cy - 4 + math.sin(a_) * ry * 1.02, 7.5, hc) for a_ in [math.pi * (1.05 + .9 * k / 10) for k in range(11)])
        return b
    # face
    ex, ey = rx * .42, cy - 3
    eyes = p.get("eyes", "dot")
    ic = p.get("iris", "#3a3a40")
    for sd in (-1, 1):
        px = cx + sd * ex
        if eyes == "dot": b += circ(px, ey, 2.7, INK)
        elif eyes == "round": b += circ(px, ey, 7, "#fff") + circ(px, ey, 4.6, ic) + circ(px - 1, ey - 1.5, 1.6, "#fff")
        elif eyes == "slant": b += path(f"M{px-8:.1f} {ey+3.5*sd:.1f} L{px+8:.1f} {ey-3.5*sd:.1f}", "none", INK, 2.8)
        elif eyes == "narrow": b += path(f"M{px-8:.1f} {ey+2.5*sd:.1f} L{px+8:.1f} {ey-2.5*sd:.1f}", "none", INK, 2.4)
        elif eyes == "tired": b += circ(px, ey, 3, INK) + path(f"M{px-7:.1f} {ey-4:.1f} L{px+7:.1f} {ey-4:.1f}", "none", sk2, 2.4)
    bc = p.get("bc", "#1a1210")
    brows = p.get("brows", "flat")
    for sd in (-1, 1):
        px = cx + sd * ex
        by = ey - 11
        if brows == "flat": b += line(px - 8, by, px + 8, by, bc, 2.6)
        elif brows == "anx": b += line(px + 9 * sd, by - 5, px - 9 * sd, by + 2, bc, 2.8)
        elif brows == "x": b += line(px - 10 * sd, by + 6, px + 12 * sd, by - 6, bc, 2.4)
        elif brows == "heavy": b += line(px - 9, by, px + 9, by - 1, bc, 5)
        elif brows == "thin": b += line(px - 8, by - 1, px + 8, by - 1, bc, 1.6)
        elif brows == "none": pass
    if p.get("blush"): b += "".join(ell(cx + sd * rx * .66, cy + 10, 6, 4, PINK, op(.55)) for sd in (-1, 1))
    b += path(f"M{cx+1} {cy-1} L{cx+3} {cy+10} L{cx-2} {cy+11}", "none", shade(skin, .22), 1.8)
    mouth = p.get("mouth", "line")
    my = cy + ry * .55
    lip = p.get("lip", "#8a4a3a")
    if mouth == "line": b += line(cx - 8, my, cx + 8, my, lip, 2.4)
    elif mouth == "smile": b += path(f"M{cx-9} {my-2} Q{cx} {my+6} {cx+9} {my-2}", "none", lip, 2.6)
    elif mouth == "half": b += path(f"M{cx-8} {my+1} L{cx+3} {my+2} Q{cx+9} {my+1} {cx+12} {my-5}", "none", lip, 2.8) + path(f"M{cx+9} {my-1} L{cx+13} {my-6}", "none", lip, 2.6)
    elif mouth == "open": b += ell(cx, my + 1, 12, 8, "#4a1e1e") + path(f"M{cx-9} {my-2} Q{cx} {my-6} {cx+9} {my-2} L{cx+7} {my+1} L{cx-7} {my+1} Z", "#f6f2ea")
    elif mouth == "thick": b += path(f"M{cx-13} {my} Q{cx} {my-8} {cx+13} {my} Q{cx} {my+11} {cx-13} {my} Z", lip) + line(cx - 12, my, cx + 12, my, shade(lip, .4), 1.6)
    elif mouth == "pursed": b += path(f"M{cx-6} {my} Q{cx} {my-4} {cx+6} {my} Q{cx} {my+5} {cx-6} {my} Z", lip)
    elif mouth == "frown": b += path(f"M{cx-8} {my+3} Q{cx} {my-3} {cx+8} {my+3}", "none", lip, 2.6)
    elif mouth == "wide": b += path(f"M{cx-12} {my} Q{cx} {my+8} {cx+12} {my}", "none", lip, 2.8)
    elif mouth == "smallsmile": b += path(f"M{cx-6} {my-1} Q{cx} {my+3} {cx+6} {my-1}", "none", lip, 2.2)
    for wr in p.get("wrinkles", []):
        b += path(wr(cx, cy), "none", shade(skin, .25), 1.6)
    if p.get("gills"):
        for sd in (-1, 1):
            b += path(f"M{cx+sd*rx*.96} {cy+4} C{cx+sd*(rx+10)} {cy+34} {cx+sd*(rx-6)} {cy+ry+16} {cx+sd*(rx*.45)} {cy+ry+6} C{cx+sd*(rx*.7)} {cy+ry-6} {cx+sd*rx*.8} {cy+14} {cx+sd*rx*.96} {cy+4} Z", skin, e='stroke="%s" stroke-width="1.6"' % shade(skin, .3))
            b += "".join(path(f"M{cx+sd*(rx*.5+k*5)} {cy+16+k*3} q{sd*7} {10} {sd*(1+k)} {18}", "none", shade(skin, .3), 1.6) for k in range(4))
    if p.get("glasses"):
        for sd in (-1, 1):
            b += circ(cx + sd * ex, ey, 10, "none", 'stroke="#2a2a30" stroke-width="2.2"')
        b += line(cx - ex + 10, ey, cx + ex - 10, ey, "#2a2a30", 2)
    if p.get("laurel"):
        for sd in (-1, 1):
            for k in range(7):
                a = math.pi * (1.0 + .5 * k / 6) if sd > 0 else math.pi * (1.5 - .5 * k / 6) - .0
                b += ell(cx + sd * (rx * .95) * math.cos(math.pi * (.08 + .5 * k / 6)) * 1.0, cy - 8 - ry * .8 * math.sin(math.pi * (.08 + .5 * k / 6)) + 10, 9, 4.5, "#4f8a3c", f'transform="rotate({sd*(-25-k*10)} {cx + sd*(rx*.95)*math.cos(math.pi*(.08+.5*k/6)):.1f} {cy - 8 - ry*.8*math.sin(math.pi*(.08+.5*k/6)) + 10:.1f})"')
    return b


_POSES = {
    #        right arm [(elbow dx, dy), (hand dx, dy)] from the right shoulder, left arm likewise (dx given for the right side; mirrored unless a 2nd value is given)
    "stand": ([(8, 52), (10, 104)], None),
    "walk": ([(14, 50), (26, 98)], [(-3, 44), (0, 92)]),
    "sit": ([(10, 54), (34, 88)], None),
    "arm_up": ([(30, -44), (34, -112)], [(-8, 52), (-10, 104)]),
    "arms_up": ([(30, -44), (34, -112)], None),
    "point": ([(40, 22), (88, 14)], [(-8, 52), (-10, 104)]),
    "clasp": ([(6, 56), (-26, 92)], None),
}


def _fig(x, y, s=1.0, flip=1, pose="stand", back=False, num="D-503", head=None, build=1.0, tall=1.0, unif=UNIF, skin=SK, sheen=False, skirt=None, robe=False, lean=0, headdx=0,
         hands=10, hairy=False, waist=1.0, hipw=1.0, arms_long=1.0, sleeve=None, shoe=INK, trim=None, collar=None, neck_extra="", over="", cap=None, bw=None, bare_badge=False):
    if pose == "back": pose, back = "stand", True
    Hh = 335 * tall
    sit = pose == "sit"
    hip = -92 if sit else -.43 * Hh
    sh = hip - .35 * Hh
    hy = sh - 40 * tall - 4
    bwid = (bw if bw else 36) * build
    hw = 31 * build * hipw
    ww = 28 * build * waist
    sl = sleeve or unif
    b = ""
    lg = 27 * build
    # legs
    if sit:
        for k, ox in enumerate((-9, 9)):
            b += path(f"M{ox} {hip} L{58+ox*0.6+k*10:.0f} {hip+4} L{62+k*10} -10", "none", shade(unif, .08 * (k == 0)), lg * .95)
            b += ell(76 + k * 10, -6, 26, 9, shoe)
    elif skirt:
        pass
    else:
        stride = 24 if pose == "walk" else 0
        for k, sd in enumerate((-1, 1)):
            fx = sd * (15 + stride)
            b += path(f"M{sd*11*build:.0f} {hip} L{fx:.0f} -9", "none", shade(unif, .06 if sd < 0 else 0), lg) + ell(fx + sd * 6, -7, 26, 9, shoe)
    inner = ""
    # skirt / robe
    if skirt:
        base = -4
        wd = skirt
        inner += path(f"M{-hw} {hip-10} L{hw} {hip-10} C{hw+wd*.35:.0f} {hip*.5:.0f} {wd:.0f} {base-10} {wd+6:.0f} {base} L{-wd-6:.0f} {base} C{-wd:.0f} {base-10} {-hw-wd*.35:.0f} {hip*.5:.0f} {-hw} {hip-10} Z", unif)
        inner += path(f"M{-wd*.4:.0f} {base} L{-wd*.1:.0f} {hip*.5:.0f} M{wd*.45:.0f} {base} L{wd*.15:.0f} {hip*.5:.0f}", "none", shade(unif, .18), 3)
        inner += "".join(ell(sd * 15, -5, 18, 7, shoe) for sd in (-1, 1))
        if sheen: inner += path(f"M{-wd*.6:.0f} {base-6} L{-wd*.2:.0f} {hip-6} L{wd*.0:.0f} {hip-6} L{-wd*.3:.0f} {base-6} Z", "#ffffff", e=op(.16))
    # arms
    ra, la = _POSES.get(pose, _POSES["stand"])
    if la is None: la = [(-ra[0][0], ra[0][1]), (-ra[1][0], ra[1][1])]
    if pose == "clasp": la = [(-6, 56), (26, 92)]
    al = arms_long
    def arm(sx, spec):
        el, hd = spec
        return sx, [(el[0], el[1] * al), (hd[0], hd[1] * al)]
    def drawarm(sx, spec):
        (ex_, ey_), (hx_, hy_) = spec
        ex_, hx_ = sx + ex_, sx + hx_
        sy = sh + 14
        return path(f"M{sx:.0f} {sy:.0f} L{ex_:.0f} {sy+ey_*al:.0f} L{hx_:.0f} {sy+hy_*al:.0f}", "none", sl, 21 * build) + hand(hx_, sy + hy_ * al, hands, skin, hairy)
    armsL = drawarm(-(bwid - 7), la)
    armsR = drawarm(bwid - 7, ra)
    # upper body group (lean)
    ub = ""
    tors = (f"M{-bwid} {sh+8:.0f} C{-bwid} {sh-6:.0f} {-bwid*.5:.0f} {sh-10:.0f} 0 {sh-10:.0f} C{bwid*.5:.0f} {sh-10:.0f} {bwid} {sh-6:.0f} {bwid} {sh+8:.0f} "
            f"C{bwid+3:.0f} {sh+50:.0f} {ww+2:.0f} {hip-50:.0f} {ww:.0f} {hip-30:.0f} C{hw:.0f} {hip-14:.0f} {hw:.0f} {hip+8:.0f} {hw-2:.0f} {hip+12:.0f} L{-hw+2:.0f} {hip+12:.0f} "
            f"C{-hw:.0f} {hip+8:.0f} {-hw:.0f} {hip-14:.0f} {-ww:.0f} {hip-30:.0f} C{-ww-2:.0f} {hip-50:.0f} {-bwid-3:.0f} {sh+50:.0f} {-bwid} {sh+8:.0f} Z")
    ub += path(tors, unif)
    if sheen:
        ub += path(f"M{-bwid*.9:.0f} {sh+6:.0f} L{-bwid*.2:.0f} {sh-8:.0f} L{bwid*.1:.0f} {sh+30:.0f} L{-bwid*.5:.0f} {hip-30:.0f} L{-ww*.9:.0f} {hip-30:.0f} Z", "#ffffff", e=op(.2))
    if robe:
        ub += path(f"M0 {sh-4:.0f} L0 {hip+12:.0f}", "none", shade(unif, .2), 2.5)
    elif not skirt:
        ub += path(f"M0 {sh+2:.0f} L0 {hip+10:.0f}", "none", shade(unif, .22), 2.2) + path(f"M{-hw+3:.0f} {hip-6:.0f} L{hw-3:.0f} {hip-6:.0f}", "none", shade(unif, .18), 4)
    ub += path(f"M{-12*build:.0f} {sh-8:.0f} Q0 {sh+12:.0f} {12*build:.0f} {sh-8:.0f}", "none", collar or shade(unif, .22), 8)
    if trim:
        ub += path(f"M{-12*build:.0f} {sh-8:.0f} Q0 {sh+12:.0f} {12*build:.0f} {sh-8:.0f}", "none", trim, 4)
    if not back and num and not bare_badge:
        ub += badge(-bwid * .42, sh + 44, 14 * min(1.15, build + .05), num, flip)
    ub += neck_extra
    hp = dict(head or {})
    hd_ = _headfig(headdx, hy, hp, back) + (cap(headdx, hy) if cap else "")
    ub += f'<g transform="translate({headdx} {hy+30}) scale(1.12) translate({-headdx} {-(hy+30)})">{hd_}</g>'
    ub += over
    if lean:
        ub = f'<g transform="rotate({lean} 0 {hip})">' + ub + "</g>"
        armsL = f'<g transform="rotate({lean} 0 {hip})">{armsL}</g>'
        armsR = f'<g transform="rotate({lean} 0 {hip})">{armsR}</g>'
    # order: far arm (left) behind body, body, near arm
    b += armsL + armsR
    b += inner
    b += ub
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- the cast
def d503(x, y, s=1.0, flip=1, pose="stand", back=False, num="D-503", **k):
    return _fig(x, y, s * .93, flip, pose, back, num, **{**dict(
        head=dict(rx=27, ry=28, ear=11, skin=SK, hs="crop", hc="#3a2a20", eyes="dot", brows="anx", mouth="frown", wrinkles=[lambda cx, cy: f"M{cx-12} {cy-19} Q{cx} {cy-23} {cx+12} {cy-19}"]),
        build=1.15, tall=.96, hands=14, hairy=True, waist=1.1, arms_long=.95), **k})


def i330(x, y, s=1.0, flip=1, pose="stand", variant="unif", back=False, num="I-330", **k):
    hd = dict(rx=22, ry=28, ear=5, skin=SK_P, hs="bob", hc="#16101a", eyes="narrow", iris="#2a2a30", brows="x", mouth="half", lip="#a82030", bc="#120c10")
    if variant == "black":
        return _fig(x, y, s * 1.04, flip, pose, back, None, **{**dict(head=hd, build=.82, tall=1.04, unif="#17131c", skirt=64, waist=.82, sleeve="#17131c", hands=9, collar="#17131c",
                  neck_extra=path("M-22 -270 Q0 -222 22 -270 L14 -280 Q0 -250 -14 -280 Z", SK_P) + path("M-17 -240 L17 -240", "none", "#a82030", 0) + circ(0, -226, 5, "#a82030")), **k})
    if variant == "yellow":
        hat = lambda cx, cy: ell(cx, cy - 30, 54, 11, "#15101a") + path(f"M{cx-30} {cy-28} C{cx-30} {cy-72} {cx+30} {cy-72} {cx+30} {cy-28} Z", "#15101a") + rect(cx - 30, cy - 36, 60, 7, "#d9a82a")
        return _fig(x, y, s * 1.04, flip, pose, back, None, **{**dict(head=hd, build=.82, tall=1.04, unif="#f0c020", skirt=46, waist=.78, sleeve="#f0c020", hands=9, collar="#d9a010", cap=hat,
                  neck_extra=path("M-26 -270 Q0 -214 26 -270 L16 -282 Q0 -246 -16 -282 Z", SK_P)), **k})
    return _fig(x, y, s * 1.04, flip, pose, back, num, **{**dict(head=hd, build=.82, tall=1.04, unif=UNIF, sheen=True, waist=.8, hipw=1.08, hands=9, trim="#e0b030"), **k})


def o90(x, y, s=1.0, flip=1, pose="stand", back=False, num="O-90", **k):
    return _fig(x, y, s * .84, flip, pose, back, num, **{**dict(
        head=dict(rx=27, ry=28, ear=4, skin="#f4d4c0", hs="fringe", hc="#f0d070", eyes="round", iris="#4f90e0", brows="thin", bc="#c8a050", mouth="pursed", lip=PINK_D, blush=True),
        build=1.1, tall=.95, unif=UNIF, sheen=True, waist=1.0, hipw=1.2, hands=9, collar=PINK_D, trim=PINK), **k})


def r13(x, y, s=1.0, flip=1, pose="stand", back=False, num="R-13", **k):
    return _fig(x, y, s * .98, flip, pose, back, num, **{**dict(
        head=dict(rx=30, ry=29, ear=7, skin=SK_B, hs="curly", hc="#17100e", eyes="round", iris="#2a1a14", brows="heavy", bc="#17100e", mouth="open", lip="#a04a3a"),
        build=1.2, tall=.97, hands=12), **k})


def s4711(x, y, s=1.0, flip=1, pose="stand", back=False, num="S-4711", **k):
    return _fig(x, y, s * 1.1, flip, pose, back, num, **{**dict(
        head=dict(rx=19, ry=31, ear=6, skin="#dcbfa0", hs="crop", hc="#4a4038", eyes="slant", brows="thin", mouth="line", handles=True, wrinkles=[lambda cx, cy: f"M{cx-8} {cy+10} Q{cx} {cy+18} {cx+8} {cy+10}"]),
        build=.78, tall=1.04, unif=UNIF_G, lean=9, headdx=16, hands=11, arms_long=1.12, waist=.9), **k})


def u_monitor(x, y, s=1.0, flip=1, pose="clasp", back=False, num="U-----", **k):
    return _fig(x, y, s * .94, flip, pose, back, num, **{**dict(
        head=dict(rx=27, ry=28, ear=5, skin="#d8c0a8", hs="grey", hc="#9a9a9e", eyes="tired", brows="thin", bc="#6a6a6e", mouth="frown", gills=True, lip="#7a4a40"),
        build=1.22, tall=.97, unif="#74869e", sheen=True, waist=1.15, hipw=1.25, hands=11), **k})


def benefactor(x, y, s=1.0, flip=1, pose="stand", back=False, num=None, **k):
    return _fig(x, y, s * 1.3, flip, pose, back, num, **{**dict(
        head=dict(rx=33, ry=34, ear=8, skin="#e0bea4", hs="grey", hc="#e8e8ec", eyes="tired", brows="heavy", bc="#c8c8cc", mouth="line", wrinkles=[lambda cx, cy: f"M{cx-18} {cy-20} Q{cx} {cy-26} {cx+18} {cy-20}"]),
        build=1.6, tall=1.0, unif="#f2f0ea", robe=True, skirt=54, hands=18, collar="#d8d4c8", trim="#d6b04a", waist=1.3, skin="#6c7077"), **k})


def second_builder(x, y, s=1.0, flip=1, pose="stand", back=False, num="S-2", **k):
    return _fig(x, y, s * 1.02, flip, pose, back, num, **{**dict(
        head=dict(rx=33, ry=34, ear=3, skin="#f2e8e0", hs="none", hair=False, eyes="dot", brows="thin", mouth="line", flatface=True),
        build=1.25, tall=1.03, hands=12), **k})


def doctor(x, y, s=1.0, flip=1, pose="stand", back=False, num=None, **k):
    return _fig(x, y, s * 1.05, flip, pose, back, num, **{**dict(
        head=dict(rx=19, ry=31, ear=6, skin="#ece6dc", hs="crop", hc="#c8c8c8", eyes="dot", brows="thin", bc="#8a8a8a", mouth="line", glasses=True, wrinkles=[lambda cx, cy: f"M{cx-12} {cy+12} L{cx-4} {cy+18}", lambda cx, cy: f"M{cx+12} {cy+12} L{cx+4} {cy+18}"]),
        build=.72, tall=1.07, unif="#dfeaf4", robe=True, skirt=30, collar="#a8c4dc", hands=9, waist=.9, skin="#ece6dc"), **k})


def guard(x, y, s=1.0, flip=1, pose="stand", back=False, num="G-1", **k):
    cap = lambda cx, cy: path(f"M{cx-28} {cy-14} C{cx-28} {cy-44} {cx+28} {cy-44} {cx+28} {cy-14} Z", "#2a2c34") + rect(cx - 30, cy - 18, 60, 7, "#1a1c22") + circ(cx, cy - 26, 4, BADGE)
    return _fig(x, y, s * 1.02, flip, pose, back, num, **{**dict(
        head=dict(rx=25, ry=28, ear=7, skin=SK, hair=False, eyes="dot", brows="heavy", mouth="line"), build=1.1, tall=1.02, unif="#555a66", arms_long=1.28, hands=12, cap=cap, shoe="#101014", collar="#202228"), **k})


def poet(x, y, s=1.0, flip=1, pose="stand", back=False, num="Poet", **k):
    return _fig(x, y, s * .98, flip, pose, back, num, **{**dict(
        head=dict(rx=26, ry=30, ear=8, skin="#e6c0a0", hair=False, eyes="dot", brows="flat", bc="#8a8478", mouth="smile", laurel=True, wrinkles=[lambda cx, cy: f"M{cx-18} {cy-16} Q{cx} {cy-20} {cx+18} {cy-16}", lambda cx, cy: f"M{cx-12} {cy+22} Q{cx} {cy+28} {cx+12} {cy+22}"]),
        build=1.05, tall=1.0, unif="#e9e7e2", collar="#d6b04a", trim="#d6b04a"), **k})


_HEADS = [dict(rx=24, ry=29), dict(rx=21, ry=31), dict(rx=27, ry=27), dict(rx=23, ry=30), dict(rx=26, ry=29), dict(rx=20, ry=29)]
_SKINS = [SK, "#e2b896", "#f0d2b8", "#d8aa88", "#ecc8a8"]


def number_man(x, y, s=1.0, flip=1, pose="stand", seed=0, back=False, num=None, **k):
    r = R(seed * 7 + 3)
    hd = dict(r.choice(_HEADS))
    hd.update(skin=r.choice(_SKINS), ear=r.choice([4, 6, 8, 10]), hs="crop", hc=r.choice(["#3a2a20", "#5a4a3a", "#8a7a68", "#2a2a2e"]), eyes="dot", brows=r.choice(["flat", "flat", "heavy", "anx", "thin"]), mouth=r.choice(["line", "line", "frown", "smallsmile"]))
    n = num if num is not None else f"{r.choice('ABCDEFGHJKLMNPRSTUVWXYZ')}-{r.randint(1, 999)}"
    return _fig(x, y, s * r.uniform(.96, 1.04), flip, pose, back, n, **{**dict(head=hd, build=r.uniform(.9, 1.15), tall=r.uniform(.96, 1.04), unif=r.choice([UNIF, UNIF, UNIF, "#788ba6", "#8294ad"])), **k})


def number_woman(x, y, s=1.0, flip=1, pose="stand", seed=0, back=False, num=None, **k):
    r = R(seed * 11 + 5)
    hd = dict(rx=r.choice([21, 22, 24]), ry=r.choice([27, 28, 29]), ear=4, skin=r.choice([SK_P, SK, "#ecc8aa"]), hs=r.choice(["bob", "bob", "bobfull", "crop"]),
              hc=r.choice(["#2a1c18", "#6a4a2a", "#c8a860", "#8a5a3a", "#4a3a34", "#b0b0b0"]), eyes="dot", brows="thin", mouth=r.choice(["smallsmile", "line"]), lip="#b05a60")
    n = num if num is not None else f"{r.choice('ABCDEFGHJKLMNOPRSTUVWXYZ')}-{r.randint(1, 999)}"
    return _fig(x, y, s * r.uniform(.94, 1.0), flip, pose, back, n, **{**dict(head=hd, build=r.uniform(.8, 1.0), tall=r.uniform(.96, 1.0), sheen=True, waist=.85, hipw=1.1, hands=9), **k})


def old_woman(x, y, s=1.0, flip=1, pose="stand", back=False, num=None, **k):
    shawl = lambda cx, cy: path(f"M{cx-36} {cy+8} C{cx-44} {cy-52} {cx+44} {cy-52} {cx+36} {cy+8} C{cx+40} {cy+34} {cx+22} {cy+40} {cx} {cy+24} C{cx-22} {cy+40} {cx-40} {cy+34} {cx-36} {cy+8} Z M{cx-17} {cy+2} a17 24 0 1 0 34 0 a17 24 0 1 0 -34 0 Z", "#6a5240", e='fill-rule="evenodd"')
    over = path("M-44 -250 C-50 -200 -40 -160 -30 -150 L30 -150 C40 -160 50 -200 44 -250 C20 -232 -20 -232 -44 -250 Z", "#7a6048") + path("M-44 -250 C-50 -200 -40 -160 -30 -150", "none", "#5a4232", 3)
    return _fig(x, y, s * .86, flip, pose, back, None, **{**dict(
        head=dict(rx=22, ry=26, ear=4, skin="#d8b898", hair=False, eyes="tired", brows="thin", bc="#8a7a6a", mouth="frown", lip="#6a3a30",
                  wrinkles=[lambda cx, cy: f"M{cx-12} {cy-14} Q{cx} {cy-18} {cx+12} {cy-14}", lambda cx, cy: f"M{cx-16} {cy+6} Q{cx-12} {cy+18} {cx-8} {cy+20}", lambda cx, cy: f"M{cx+16} {cy+6} Q{cx+12} {cy+18} {cx+8} {cy+20}"]),
        build=1.0, tall=.96, unif="#4a4046", skirt=56, waist=1.0, lean=4, cap=shawl, over=over, sleeve="#5a4650", hands=9, hipw=1.0), **k})


def plapa(x, y, s=1.0, flip=1, **k):
    """The robot teacher: a metal body, loudspeaker head, jointed arms."""
    m, md, ml = "#98a2ae", "#6e7884", "#c4ccd6"
    b = rect(-36, -24, 72, 14, md, 3) + rect(-26, -150, 52, 128, m, 6) + rect(-44, -240, 88, 100, m, 10) + rect(-36, -232, 72, 22, ml, 4, op(.5))
    for sd in (-1, 1):
        b += path(f"M{sd*44} -226 L{sd*74} -190 L{sd*66} -140", "none", md, 14) + circ(sd * 68, -134, 12, ml) + circ(sd * 44, -226, 10, ml)
        b += path(f"M{sd*14} -150 L{sd*18} -30", "none", md, 18) + rect(sd * 18 - 20, -24, 40, 14, md, 5)
    b += circ(0, -190, 22, md) + circ(0, -190, 12, ml) + "".join(circ(-24 + (i % 3) * 24, -122 + (i // 3) * 20, 5, md) for i in range(6))
    b += rect(-8, -262, 16, 24, md) + path("M-18 -278 L18 -278 L50 -330 L-50 -330 Z", ml) + ell(0, -332, 50, 12, md) + ell(0, -331, 40, 7, "#3a424c")
    b += "".join(path(f"M{-34+i*17} -278 L{-44+i*22} -326", "none", md, 2) for i in range(5)) + circ(-30, -352, 5, "#d84a3a") + circ(30, -352, 5, "#d84a3a") + path("M-30 -347 L-30 -334 M30 -347 L30 -334", "none", md, 3)
    return g(b, x, y, s * 1.0, flip)


# ---------------------------------------------------------------- crowds
def crowd(x, y, cols=4, rows=6, s=1.0, back=False, gap=96, row_gap=64, shrink=.9, stagger=False, seed=1, women=.35, vp_x=None, pose="stand", **k):
    out = ""
    r = R(seed)
    ys = [y]
    for j in range(1, rows): ys.append(ys[-1] - row_gap * s * shrink ** (j - 1))
    for j in reversed(range(rows)):
        sc = s * shrink ** j
        cxj = x + ((vp_x - x) * (1 - shrink ** j) * .5 if vp_x is not None else 0)
        off = (gap * sc * .5) if (stagger and j % 2) else 0
        for c in range(cols):
            px = cxj + (c - (cols - 1) / 2) * gap * sc + off
            sd = r.randint(0, 9999)
            fn = number_woman if r.random() < women else number_man
            out += fn(px, ys[j], sc, 1, pose, sd, back, **k)
    return out


def column(x, y, n=5, s=1.0, back=False, dx=-80, gap=96, seed=2, shrink=.9, women=.35, **k):
    """a column of fours marching along the street: rows spaced sideways (dx<0 recedes left, dx>0 right) and shrinking; nearest row at x."""
    out = ""
    r = R(seed)
    items = []
    px, sc, py = x, s, y
    for j in range(n):
        items.append((px, py, sc))
        px += dx * sc; py -= 12 * sc; sc *= shrink
    for j in reversed(range(n)):
        px, py, sc = items[j]
        for c in range(4):
            fn = number_woman if r.random() < women else number_man
            out += fn(px + (c - 1.5) * gap * sc * .55, py - c * 16 * sc * 0 + (c - 1.5) * -10 * sc, sc, 1, "walk", r.randint(0, 9999), back, **k)
    return out


# ---------------------------------------------------------------- sky, light, weather
def stars(seed=1, n=90, h=560):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1, 2.8), "#f4f0e0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def sky(kind="day"):
    d = {"day": vgrad(0, 0, W, 620, "#2f86e0", "#7cbcf0", "#cfe8f8"), "noon": vgrad(0, 0, W, 620, "#2276de", "#5eaaee", "#bcdcf6"),
         "dusk": vgrad(0, 0, W, 620, "#34508f", "#c4788a", "#f6c27a"), "dawn": vgrad(0, 0, W, 620, "#6a86c0", "#f0b0a0", "#fbe2a8"),
         "night": vgrad(0, 0, W, 620, "#050a24", "#10204a", "#27386a") + stars(11, 110, 520), "storm": vgrad(0, 0, W, 620, "#4a5668", "#8896a8", "#c2cad2")}
    return d[kind]


def clouds_of(seed, n=5, y0=60, y1=260, col="#ffffff", o=.6):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        out += "".join(ell(x + r.uniform(-90, 90), y + r.uniform(-12, 12), r.uniform(70, 150), r.uniform(16, 30), col, op(o)) for _ in range(5))
    return out


def sunrays(x, y, o=.25, col="#fff6d0"):
    return glow(x, y, 520, col, o) + "".join(path(f"M{x} {y} L{x+math.cos(a)*1900:.0f} {y+math.sin(a)*1900:.0f} L{x+math.cos(a+.05)*1900:.0f} {y+math.sin(a+.05)*1900:.0f} Z", col, e=op(o * .35)) for a in [i * .31 + .2 for i in range(10)])


def birds(seed=1, n=9, y0=80, y1=420, col=INK, x0=0, x1=1600, size=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, z = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.7, 1.5) * size
        out += path(f"M{x-22*z:.0f} {y-6*z:.0f} Q{x-10*z:.0f} {y-18*z:.0f} {x:.0f} {y:.0f} Q{x+10*z:.0f} {y-18*z:.0f} {x+22*z:.0f} {y-6*z:.0f}", "none", col, 3 * z)
    return out


def fire(x, y, s=1.0):
    b = glow(0, -90, 240, "#ff8a30", .5)
    b += path("M-70 0 C-90 -80 -40 -120 -50 -200 C-20 -150 -10 -130 0 -250 C20 -170 50 -160 40 -110 C70 -140 70 -60 70 0 Z", "#d8301c")
    b += path("M-46 0 C-60 -60 -24 -90 -30 -140 C-6 -110 0 -90 6 -170 C22 -110 40 -100 32 -70 C50 -80 48 -30 46 0 Z", "#f27a20")
    b += path("M-24 0 C-30 -36 -10 -50 -12 -80 C2 -60 8 -50 10 -96 C20 -60 28 -50 22 -30 C30 -30 26 -10 24 0 Z", "#ffd048")
    return g(b, x, y, s)


def smoke(x, y, s=1.0, col="#555a66"):
    return g("".join(ell(math.sin(i * 1.3) * 30 + i * 6, -i * 52, 50 + i * 14, 36 + i * 8, col, op(f"{max(.12, .6 - i * .06):.2f}")) for i in range(9)), x, y, s)


def wind(seed=1, n=30, col="#ffffff", o=.5, y0=0, y1=900):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-100, W), r.uniform(y0, y1)
        L = r.uniform(120, 340)
        out += path(f"M{x:.0f} {y:.0f} C{x+L*.3:.0f} {y-20:.0f} {x+L*.6:.0f} {y+20:.0f} {x+L:.0f} {y-8:.0f}", "none", col, r.uniform(2, 4), op(f"{r.uniform(.2, o):.2f}"))
    return out


def rubble(x, y, w, seed=1, col="#7ab868"):
    r = R(seed)
    out = ""
    for _ in range(int(w / 26)):
        bx, bw, bh = x + r.uniform(0, w), r.uniform(30, 80), r.uniform(18, 46)
        out += path(f"M{bx:.0f} {y:.0f} L{bx+bw*.15:.0f} {y-bh:.0f} L{bx+bw*.9:.0f} {y-bh*.8:.0f} L{bx+bw:.0f} {y:.0f} Z", mix(col, "#ffffff", r.uniform(0, .3)), e='stroke="#e8f6e0" stroke-width="2"')
    return out


def pavement(y0=600, c0="#dcedf8", c1="#8fb4d6", vpx=800, grid=True):
    b = vgrad(0, y0, W, H - y0, c0, c1)
    if grid:
        b += "".join(line(vpx, y0 - 10, vpx + (x - vpx) * 1.0, H, "#ffffff", 2, op(.45)) for x in range(-2200, 4000, 200))
        b += "".join(line(0, y0 + (H - y0) * (k / 7) ** 2.2, W, y0 + (H - y0) * (k / 7) ** 2.2, "#ffffff", 2, op(.4)) for k in range(1, 8))
        b += rect(0, y0, W, 8, "#ffffff", 0, op(.5)) + "".join(path(f"M{x} {y0+30} l60 -8 l20 40 l-60 8 Z", "#ffffff", e=op(.35)) for x in (150, 700, 1350))
    return b


# ---------------------------------------------------------------- the glass city
def _bldgs(y, seed, hmin, hmax, wmin, wmax, col, fl=26, skip=None, edge="#ffffff", glint=.4):
    r = R(seed)
    x = -r.uniform(0, 60)
    out = ""
    while x < W + 40:
        w, h = r.uniform(wmin, wmax), r.uniform(hmin, hmax)
        if not (skip and skip[0] < x + w / 2 < skip[1]):
            c = mix(col, "#ffffff", r.uniform(0, .25))
            out += rect(x, y - h, w, h, c) + rect(x, y - h, w, 7, "#ffffff", 0, op(.6))
            out += "".join(line(x, yy, x + w, yy, edge, 1.4, op(.4)) for yy in range(int(y - h + fl), int(y), int(fl)))
            out += "".join(line(x + w * k / 4, y - h, x + w * k / 4, y, edge, 1.2, op(.3)) for k in range(1, 4))
            out += path(f"M{x+w*.08:.0f} {y-h+8:.0f} L{x+w*.5:.0f} {y-h+8:.0f} L{x+w*.08:.0f} {y-h*.5:.0f} Z", "#ffffff", e=op(glint)) + rect(x, y - h, w, h, "none", 0, f'stroke="{edge}" stroke-width="2" opacity=".7"')
        x += w + r.uniform(4, 28)
    return out


def _city_layers(horizon, seed, time="day"):
    far, mid, near = ("#cfe4f4", "#b2d2ec", "#92bde2") if time == "day" else ("#e6c0b0", "#c89aa0", "#9a7c9c")
    b = _bldgs(horizon, seed, 60, 190, 50, 110, far, 22) + _bldgs(horizon + 34, seed + 1, 120, 300, 70, 150, mid, 26)
    b += _bldgs(horizon + 76, seed + 2, 220, 460, 150, 280, near, 30, skip=(430, 1170))
    return b


def glass_city(horizon=560, time="day", seed=3):
    """sky + three rows of transparent cubes (sunlit) + glass pavement; ground starts at horizon+76 (default 636)."""
    k = "day" if time == "day" else "dusk"
    b = sky(k) + (sunrays(1180, 120, .3) if time == "day" else glow(300, horizon - 40, 500, "#ffcf80", .6))
    b += clouds_of(seed, 3, 60, 220, "#ffffff", .5) + _city_layers(horizon, seed, time) + pavement(horizon + 76, "#e4f2fb" if time == "day" else "#e8c8c0", "#8fb4d6" if time == "day" else "#8a7aa0")
    return b


def avenue(time="day"):
    """one-point perspective street, vanishing point (800, 400)."""
    vx, vy = 800, 400
    b = sky("day" if time == "day" else "dusk") + _bldgs(vy, 5, 40, 120, 40, 90, "#d4e6f4", 18) + pavement(vy, "#e4f2fb", "#86aed2", vx)
    ks = [1.0]
    while ks[-1] > .06: ks.append(ks[-1] * .66)
    for sd in (-1, 1):
        for i in range(len(ks) - 1):
            k0, k1 = ks[i], ks[i + 1]
            X = lambda k: vx + sd * 1100 * k
            top = lambda k: vy - 760 * k
            gnd = lambda k: vy + 500 * k
            col = mix("#a8cae8", "#e4f2fb", (i % 2) * .4 + .1)
            b += path(f"M{X(k0):.0f} {top(k0):.0f} L{X(k1):.0f} {top(k1):.0f} L{X(k1):.0f} {gnd(k1):.0f} L{X(k0):.0f} {gnd(k0):.0f} Z", col, e='stroke="#ffffff" stroke-width="2"')
            for f in range(1, 9):
                t0 = top(k0) + (gnd(k0) - top(k0)) * f / 9
                t1 = top(k1) + (gnd(k1) - top(k1)) * f / 9
                b += line(X(k0), t0, X(k1), t1, "#ffffff", max(1, 3 * k0), op(.4))
            b += path(f"M{X(k0):.0f} {top(k0)+30*k0:.0f} L{X(k1):.0f} {top(k1)+30*k1:.0f} L{X(k1):.0f} {top(k1)+(gnd(k1)-top(k1))*.45:.0f} Z", "#ffffff", e=op(.22))
            if i % 2 == 0: b += line(X(k0), top(k0), X(k0), gnd(k0), "#7a98b8", max(2, 8 * k0))
    b += glow(vx, vy, 160, "#ffffff", .8)
    return b


def glass_cube(x, y, w=260, h=300, o=.3):
    """a transparent house, y = ground."""
    d = w * .22
    b = path(f"M{x} {y-h} L{x+d:.0f} {y-h-d*.6:.0f} L{x+w+d:.0f} {y-h-d*.6:.0f} L{x+w} {y-h} Z", "#ffffff", e=op(.55)) + path(f"M{x+w} {y-h} L{x+w+d:.0f} {y-h-d*.6:.0f} L{x+w+d:.0f} {y-d*.6:.0f} L{x+w} {y} Z", "#9ec4e4", e=op(.55))
    b += rect(x, y - h, w, h, "#cfe6f6", 0, op(.55 + o * .0)) + "".join(line(x, y - h + k * h / 6, x + w, y - h + k * h / 6, "#ffffff", 2, op(.6)) for k in range(1, 6))
    b += path(f"M{x+10} {y-h+10} L{x+w*.55:.0f} {y-h+10} L{x+10} {y-h*.5:.0f} Z", "#ffffff", e=op(.35)) + rect(x, y - h, w, h, "none", 0, 'stroke="#ffffff" stroke-width="3"')
    return b


def lamp_post(x, y, s=1.0):
    return g(rect(-5, -300, 10, 300, "#8e9aa8") + rect(-16, -10, 32, 10, "#6e7884", 3) + circ(0, -318, 26, "#ffffff", op(.55)) + circ(0, -318, 26, "none", 'stroke="#bcd8ec" stroke-width="3"') + circ(0, -318, 9, "#fff6c0") + glow(0, -318, 90, "#fff6c0", .3), x, y, s)


def glass_door(x, y, s=1.0):
    return g(rect(-70, -300, 140, 300, "#d8ecf8", 0, op(.6)) + rect(-70, -300, 140, 300, "none", 0, 'stroke="#8e9aa8" stroke-width="6"') + line(0, -300, 0, 0, "#8e9aa8", 5) + rect(10, -150, 8, 40, STEEL, 3) + path("M-60 -290 L-20 -290 L-60 -200 Z", "#ffffff", e=op(.4)), x, y, s)


def glass_table(x, y, s=1.0):
    """y = floor; top at 130*s."""
    b = rect(-170, -140, 340, 12, "#e4f4fc", 4, op(.8)) + rect(-170, -140, 340, 12, "none", 4, 'stroke="#9ec0dc" stroke-width="3"') + path("M-170 -128 L170 -128 L170 -120 L-170 -120 Z", "#9ec0dc", e=op(.6))
    b += "".join(rect(sx * 150 - 6, -128, 12, 128, "#d6ecf8", 0, op(.55)) + rect(sx * 150 - 6, -128, 12, 128, "none", 0, 'stroke="#9ec0dc" stroke-width="2"') for sx in (-1, 1))
    return g(b, x, y, s)


def glass_chair(x, y, s=1.0, flip=1):
    return g(rect(-40, -90, 80, 10, "#e4f4fc", 3, op(.8)) + rect(-40, -200, 10, 112, "#e4f4fc", 3, op(.7)) + "".join(rect(sx - 4, -80, 8, 80, "#d6ecf8", 0, op(.6)) for sx in (-34, 34)) + rect(-40, -90, 80, 10, "none", 3, 'stroke="#9ec0dc" stroke-width="2"'), x, y, s, flip)


def folding_chair(x, y, s=1.0, flip=1):
    return g(rect(-36, -92, 72, 8, "#aab6c4", 3) + rect(-38, -190, 8, 100, "#aab6c4", 3) + path("M-30 -88 L30 0 M30 -88 L-30 0", "none", "#8e9aa8", 7) + rect(-40, -190, 12, 10, "#7e8a98", 3), x, y, s, flip)


def glass_bed(x, y, s=1.0, flip=1):
    return g(rect(-170, -70, 340, 14, "#d6ecf8", 3, op(.8)) + rect(-170, -70, 340, 14, "none", 3, 'stroke="#9ec0dc" stroke-width="2"') + rect(-160, -56, 12, 56, "#d6ecf8", 0, op(.6)) + rect(148, -56, 12, 56, "#d6ecf8", 0, op(.6))
             + rect(-160, -110, 320, 42, "#7e91ab", 12) + rect(-160, -110, 320, 12, "#a6b6cc", 8) + ell(-120, -122, 38, 14, "#e8f0f8"), x, y, s, flip)


def table_of_hours(x, y, s=1.0):
    """(x, y) = centre of the golden tablet (~300x380 px at s=1)."""
    b = rect(-150, -190, 300, 380, "#e9c24e", 10) + rect(-150, -190, 300, 380, "none", 10, 'stroke="#a07a18" stroke-width="5"') + rect(-132, -172, 264, 344, "#2a2f78", 6)
    b += circ(0, -128, 30, "#e9c24e") + circ(0, -128, 22, "#2a2f78") + line(0, -128, 0, -146, "#e9c24e", 3) + line(0, -128, 12, -122, "#e9c24e", 3)
    for i in range(9):
        yy = -80 + i * 28
        b += rect(-112, yy, 70, 8, "#e9c24e", 3) + rect(-26, yy, 128 - (i % 3) * 20, 8, "#e9c24e", 3, op(.8))
    return g(b + rect(-150, -190, 300, 90, "#ffffff", 10, op(.08)), x, y, s)


def pink_ticket(x, y, s=1.0, rot=0, num="D-503"):
    b = rect(-78, -40, 156, 80, "#f6a8c0", 6) + rect(-78, -40, 156, 80, "none", 6, 'stroke="#d9628a" stroke-width="2"') + "".join(line(-30 + k * 30, -40, -30 + k * 30, 40, "#d9628a", 1.5, 'stroke-dasharray="4 4"') for k in range(3))
    b += "".join(circ(-78, -30 + k * 20, 3.5, "#fff", op(.8)) for k in range(5)) + "".join(rect(-70 + k * 30, -28, 24, 56, "#ffd4e2", 3, op(.8)) for k in range(5))
    b += f'<text x="0" y="-18" font-family="Arial" font-weight="700" font-size="12" text-anchor="middle" fill="#8a2a52">{num}</text>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def funnel(x, y, s=1.0, flip=1):
    """brass horn, mouth to the right; (x, y) = the lower end of the pipe."""
    return g(path("M-14 0 L-14 -150 C-14 -230 40 -260 90 -270 L150 -300 L150 -200 L90 -190 C40 -170 14 -120 14 0 Z", "#d9a83a") + ell(150, -250, 12, 52, "#7a5a18") + path("M-14 -150 C-14 -230 40 -260 90 -270", "none", "#f3d27a", 4, op(.7)), x, y, s, flip)


def red_piano(x, y, s=1.0):
    """the red royal piano, front view, ~300*s wide, y = floor."""
    b = rect(-150, -340, 300, 250, "#b01c2a", 10) + rect(-160, -352, 320, 22, "#8a1420", 6) + rect(-140, -100, 280, 24, "#8a1420") + rect(-130, -120, 260, 28, "#f4efe2") + "".join(rect(-126 + i * 16, -120, 9, 18, INK) for i in range(16))
    b += rect(-120, -300, 240, 130, "#8a1420", 6, op(.5)) + path("M-60 -250 Q0 -290 60 -250", "none", "#e8c050", 5) + "".join(rect(sx - 8, -90, 16, 90, "#8a1420") for sx in (-130, 130)) + rect(-30, -76, 60, 12, "#e8c050", 4)
    b += rect(-30, -330, 60, 4, "#e8c050") + circ(-90, -190, 8, "#e8c050") + circ(90, -190, 8, "#e8c050")
    return g(b, x, y, s)


def buddha(x, y, s=1.0):
    """a small bronze-gold Buddha statue, y = shelf."""
    gld, gd = "#d8a830", "#8a6a18"
    return g(ell(0, -10, 70, 16, gd) + path("M-64 -14 C-80 -56 -40 -70 0 -70 C40 -70 80 -56 64 -14 Z", gld) + path("M-34 -66 C-42 -130 42 -130 34 -66 Z", gld) + circ(0, -146, 26, gld) + path("M-8 -170 C-8 -194 8 -194 8 -170 Z", gld) + circ(0, -196, 8, gd)
             + path("M-26 -90 Q0 -70 26 -90", "none", gd, 5) + ell(0, -34, 28, 12, gd, op(.6)) + path("M-10 -146 q6 4 10 0 M6 -146 q6 4 10 0", "none", gd, 2.4), x, y, s)


def yellow_lamp(x, y, s=1.0):
    """a huge yellow shade on a stand, y = floor; stands 260*s tall."""
    return glow(x, y - 210 * s, 340 * s, "#ffd860", .6) + g(rect(-6, -140, 12, 140, "#6a4a20") + ell(0, -2, 40, 9, "#6a4a20") + path("M-80 -150 L-44 -250 L44 -250 L80 -150 Z", "#f6c418") + ell(0, -150, 80, 12, "#fbe070") + path("M-70 -154 L-40 -244", "none", "#fff2a0", 6, op(.6)), x, y, s)


def yellow_dress(x, y, s=1.0):
    """the yellow-gold dress hung on a folding screen / hanger; (x, y) = floor under the screen."""
    return g(rect(-90, -330, 180, 330, "#6a3a5a", 8, op(.9)) + path("M-60 -310 L-20 -310 L-14 -270 C-30 -230 -70 -140 -80 -30 L80 -30 C70 -140 30 -230 14 -270 L20 -310 L60 -310 L70 -250 L-70 -250 Z".replace(" L70 -250 L-70 -250 Z", " Z"), "#f6c020")
             + path("M-20 -310 Q0 -280 20 -310", "none", "#d89a10", 5) + path("M-40 -150 L-60 -40 M10 -200 L30 -50 M-14 -150 L-20 -40", "none", "#d89a10", 3, op(.6)), x, y, s)


# ---------------------------------------------------------------- spaceship, dock
def integral_ship(x, y, s=1.0, flip=1, tilt=0, flames=False):
    """the Integral: glass-and-steel ellipsoid, nose to the right, ~820*s long; y = keel line."""
    cy = -90
    body = "M-380 -90 C-380 -190 100 -186 290 -146 C350 -128 420 -100 450 -90 C420 -80 350 -52 290 -34 C100 6 -380 10 -380 -90 Z"
    b = ""
    for k in range(3):
        nx = -420 - 0
        b += path(f"M-372 {-90+(k-1)*38-14} L-430 {-90+(k-1)*50-24} L-430 {-90+(k-1)*50+24} L-372 {-90+(k-1)*38+14} Z", "#6e7884") + ell(-430, -90 + (k - 1) * 50, 8, 24, "#2a2f38")
        if flames: b += g(path("M0 -20 C-80 -30 -170 -14 -220 0 C-170 14 -80 30 0 20 Z", "#ffb030") + path("M0 -12 C-60 -16 -110 -6 -140 0 C-110 6 -60 16 0 12 Z", "#fff0a0"), -430, -90 + (k - 1) * 50, 1)
    gid = _id()
    b += f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4faff"/><stop offset=".55" stop-color="#bcdcf2"/><stop offset="1" stop-color="#7fa8d4"/></linearGradient></defs>'
    b += path(body, f"url(#{gid})", "#5a6c80", 5)
    h = lambda xx: 92 * math.sqrt(max(0, 1 - (xx / 392) ** 2)) if xx < 290 else 92 * math.sqrt(max(0, 1 - (290 / 392) ** 2)) * (450 - xx) / 160
    for xr in range(-340, 290, 56):
        hh = h(xr)
        b += path(f"M{xr} {-90-hh:.0f} Q{xr+14} -90 {xr} {-90+hh:.0f}", "none", "#5a6c80", 4)
    b += path("M-376 -90 L440 -90", "none", "#5a6c80", 3) + path("M-340 -150 Q0 -176 270 -142", "none", "#ffffff", 6, op(.7))
    b += "".join(circ(-300 + i * 60, -118, 9, "#2a3a60") + circ(-300 + i * 60, -118, 9, "none", 'stroke="#c4d0dc" stroke-width="3"') for i in range(10))
    b += path("M300 -150 C360 -128 420 -100 450 -90 C420 -80 360 -52 300 -32 Q330 -90 300 -150 Z", "#8e9aa8", "#5a6c80", 3) + circ(406, -90, 6, "#d84a3a")
    b += path("M-380 -90 C-380 -150 -340 -170 -340 -170 L-340 -10 C-340 -10 -380 -30 -380 -90 Z", "#8e9aa8", e=op(.5))
    b += f'<text transform="translate(-30 -58) scale({flip} 1)" font-family="Arial" font-weight="700" font-size="26" letter-spacing="8" text-anchor="middle" fill="#5a6c80" opacity=".8">INTEGRAL</text>'
    return g(f'<g transform="rotate({tilt} 0 -90)">{b}</g>', x, y, s, flip)


def train_car(x, y, s=1.0, flip=1):
    """underground train car, side view, ~560*s long; y = rails."""
    b = rect(-290, -170, 580, 130, "#8e9aa8", 22) + rect(-290, -170, 580, 40, "#aab6c4", 22) + rect(-290, -88, 580, 12, "#697c97")
    for k in range(5):
        b += rect(-262 + k * 108, -150, 88, 56, "#d8ecf8", 8) + circ(-240 + k * 108 + 22, -112, 12, "#7e91ab") + circ(-240 + k * 108 + 44, -112, 12, "#7e91ab") + path(f"M{-250+k*108} -146 l30 0 l-30 40 Z", "#fff", e=op(.4))
    b += "".join(circ(sx, -26, 24, "#2a2f38") + circ(sx, -26, 12, "#8e9aa8") for sx in (-190, -120, 120, 190)) + rect(-300, -38, 600, 8, "#2a2f38") + rect(-310, -4, 620, 6, "#555a66") + rect(-296, -120, 12, 36, "#ffe080")
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- rooms
def glass_room(view=True):
    """D-503's room: glass walls on a city; bed left, glass table centre, folding chair, the Table of Hours on the right wall."""
    fy = 640
    b = sky("day") + _city_layers(430, 9) + pavement(560, "#e4f2fb", "#9ec0dc", grid=False) if view else rect(0, 0, W, fy, "#dbe9f4")
    b += rect(0, 0, W, fy, "#ffffff", 0, op(.2))
    b += "".join(rect(x - 6, 0, 12, fy, "#9aa8b8") for x in (0, 380, 790, 1200, 1594)) + rect(0, 0, W, 26, "#9aa8b8") + rect(0, fy - 20, W, 20, "#8a98a8")
    b += "".join(path(f"M{x} 0 L{x+120} 0 L{x-120} {fy} L{x-240} {fy} Z", "#ffffff", e=op(.1)) for x in (300, 800, 1300))
    b += vgrad(0, fy, W, H - fy, "#dbeaf6", "#8aa8c6") + "".join(line(800 + (x - 800) * .4, fy, x, H, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220)) + "".join(line(0, fy + (H - fy) * (k / 5) ** 2, W, fy + (H - fy) * (k / 5) ** 2, "#ffffff", 2, op(.3)) for k in range(1, 6))
    b += table_of_hours(1170, 260, 1.0) + glass_bed(250, 730, 1.15) + glass_table(780, 700, 1.4) + folding_chair(1050, 706, 1.0, -1) + glass_door(1500, 640, .95)
    b += rect(590, 540, 170, 12, "#f2f2ea", 2) + line(610, 546, 740, 546, "#7e91ab", 2) + rect(820, 524, 80, 6, "#e9c24e", 2)
    return b


def ancient_room():
    """I-330's room in the Ancient House: green wall, orange curtain, red piano, yellow lamp, Buddha, yellow dress; floor y 650..880."""
    fy = 650
    b = rect(0, 0, W, fy, "#4a9a5a") + "".join(rect(x, 0, 18, fy, "#3a8248", 0, op(.6)) for x in range(20, W, 110))
    b += vgrad(0, fy, W, H - fy, "#c47a3a", "#8a4a22") + "".join(line(x, fy, x - 90, H, "#6a3418", 3, op(.5)) for x in range(0, 1800, 120))
    b += rect(0, fy - 24, W, 24, "#6a3a1c")
    b += rect(60, 90, 360, 330, "#f0e6c0", 6) + rect(76, 106, 328, 298, "#78b8e8") + line(240, 106, 240, 404, "#f0e6c0", 8)
    b += path("M20 70 L290 70 C250 220 300 300 250 540 L20 540 Z", "#ee7a22") + path("M20 70 L130 70 C110 220 150 300 110 540 L20 540 Z", "#c85a10", e=op(.55)) + rect(10, 60, 300, 14, "#e8c050", 6)
    b += rect(520, 150, 260, 190, "#2a2f78", 4) + rect(530, 160, 240, 170, "#3a4a9a") + circ(650, 245, 50, "#e8c050") + path("M600 300 Q650 200 700 300", "none", "#d8302a", 10)
    b += rect(560, 380, 180, 12, "#6a3a1c") + g(buddha(0, 0, 1), 650, 380, 1.0)
    b += red_piano(1190, 668, 1.25)
    b += "".join(circ(1190 - 70 + i * 70, 262, 8, "#ffe488") + rect(1190 - 72 + i * 70, 270, 4, 24, "#e8c050") for i in range(3))
    b += ell(780, 800, 500, 70, "#2a4a9a") + ell(780, 800, 440, 58, "#c8302a") + ell(780, 800, 360, 44, "#e8c050") + ell(780, 800, 280, 32, "#2a8a6a") + ell(780, 800, 190, 20, "#7a2a8a")
    b += yellow_lamp(500, 690, 1.15) + yellow_dress(1420, 700, .9) + g(rect(-60, -80, 120, 30, "#2a4a9a", 12) + rect(-70, -170, 140, 100, "#2a4a9a", 16) + rect(-66, -70, 12, 70, "#6a3a1c") + rect(54, -70, 12, 70, "#6a3a1c"), 300, 720, 1.2)
    b += rect(900, 100, 150, 110, "#e8c050", 4) + rect(910, 110, 130, 90, "#d8302a")
    return b


def ancient_house_facade(x, y, s=1.0):
    """the Ancient House: dark red-brown brick, old windows, yellow door; ~720*s wide, ~480*s tall; (x, y) = middle of the doorstep."""
    pid = _id()
    b = (f'<defs><pattern id="{pid}" width="46" height="22" patternUnits="userSpaceOnUse"><rect width="46" height="22" fill="{BRICK}"/><rect x="1" y="1" width="21" height="9" fill="#9a4a38"/><rect x="24" y="1" width="21" height="9" fill="#7a3426"/>'
         f'<rect x="-10" y="12" width="21" height="9" fill="#7a3426"/><rect x="12" y="12" width="21" height="9" fill="#9a4a38"/><rect x="35" y="12" width="21" height="9" fill="#862f22"/></pattern></defs>')
    b += rect(-360, -440, 720, 440, f"url(#{pid})") + path("M-390 -438 L-300 -520 L300 -520 L390 -438 Z", "#2e2424") + rect(-390, -444, 780, 14, "#4a3630") + rect(200, -620, 56, 120, BRICK_D) + rect(190, -630, 76, 14, "#4a3630")
    for fl, wy, xs in ((0, -380, (-300, -190, -38, 114, 224)), (1, -230, (-300, -190, 124, 224))):
        for k, wx in enumerate(xs):
            b += path(f"M{wx-4} {wy+110} L{wx-4} {wy+30} Q{wx+36} {wy-26} {wx+76} {wy+30} L{wx+76} {wy+110} Z", "#e8dcc0") + path(f"M{wx+6} {wy+104} L{wx+6} {wy+34} Q{wx+36} {wy-12} {wx+66} {wy+34} L{wx+66} {wy+104} Z", "#243040" if (k + fl) % 3 else "#d8a848")
            b += line(wx + 36, wy - 8, wx + 36, wy + 104, "#e8dcc0", 4) + line(wx + 6, wy + 56, wx + 66, wy + 56, "#e8dcc0", 4) + rect(wx - 12, wy + 108, 96, 10, "#cfc3a8")
    b += rect(-52, -190, 104, 190, "#f4f0e0", 4) + path("M-44 0 L-44 -150 Q0 -190 44 -150 L44 0 Z", "#e8b422") + line(0, -170, 0, 0, "#a87a10", 3) + circ(28, -80, 5, "#6a4a10") + path("M-44 -150 Q0 -190 44 -150", "none", "#a87a10", 4)
    b += rect(-84, -10, 168, 12, "#a89a88") + rect(-110, 0, 220, 12, "#8a7c6c") + "".join(path(f"M{x0} -440 q{dx} 90 {dx*.5} 200 q{dx} 40 {dx*1.5} 120", "none", "#3f7a3a", 14, op(.85)) for x0, dx in ((-340, 14), (320, -16)))
    return g(b, x, y, s)


def ancient_house_scene(time="day"):
    b = sky("day" if time == "day" else "dusk") + hill(500, "#4a7a44", 4, 26) + "".join(tree(x, 620 + (i % 2) * 20, 470 + (i % 3) * 60, "#2a2018", ("#2f5a30", "#3a6a38", "#22482a"), seed=7 + i) for i, x in enumerate((90, 330, 1290, 1520)))
    b += vgrad(0, 620, W, H - 620, "#6a8a48", "#3c5a2c") + tufts(5, 640, H, 60, "#8aaa5a") + path("M720 640 L880 640 L1180 H L420 H Z".replace("H", str(H)), "#a8987a", e=op(.8))
    b += ancient_house_facade(800, 700, 1.25) + rect(0, 650, 440, 34, "#7a3a2a") + rect(1160, 650, 440, 34, "#7a3a2a") + "".join(rect(x, 560, 12, 100, "#2a2430") for x in range(10, 440, 52)) + "".join(rect(x, 560, 12, 100, "#2a2430") for x in range(1170, 1600, 52))
    return b


def green_wall(y=640, h=230, x0=0, x1=1600, seed=2):
    """the Green Wall itself: wide glass-green blocks; y = foot of the wall."""
    r = R(seed)
    b = rect(x0, y - h, x1 - x0, h, "#2a6a46")
    rows = int(h / 58)
    for j in range(rows):
        off = 65 if j % 2 else 0
        for i in range(-1, int((x1 - x0) / 130) + 2):
            bx = x0 + i * 130 + off
            by = y - h + j * 58
            c = mix("#5eb878", "#a8e4b0", r.uniform(0, .5))
            b += rect(bx + 2, by + 2, 126, 54, c, 4, op(.92)) + path(f"M{bx+8} {by+8} L{bx+60} {by+8} L{bx+8} {by+40} Z", "#ffffff", e=op(.3)) + rect(bx + 2, by + 2, 126, 54, "none", 4, 'stroke="#d6f6dc" stroke-width="2"')
    b += rect(x0, y - h - 12, x1 - x0, 14, "#c6f0cc") + rect(x0, y - 8, x1 - x0, 8, "#1e4a32")
    return b


def wild_forest(y0=470, seed=4):
    """the wild green beyond the Wall: layers of trees, light, an old hut; y0 = tree line base; draw before green_wall."""
    r = R(seed)
    b = hill(y0 - 90, "#7ab860", seed, 24) + hill(y0 - 40, "#4f9a48", seed + 1, 20)
    for i in range(26):
        x = -40 + i * 66 + r.uniform(-20, 20)
        hh = r.uniform(190, 400)
        b += tree(x, y0 + r.uniform(-14, 30), hh, "#3a2a1c", ("#2f8a3a", "#3f9a44", "#1f6a30"), seed=seed + i)
    b += path(f"M1180 {y0+10} L1180 {y0-70} L1240 {y0-120} L1300 {y0-70} L1300 {y0+10} Z", "#8a6a4a") + path(f"M1170 {y0-66} L1240 {y0-128} L1310 {y0-66} Z", "#5a4a2a") + rect(1226, y0 - 50, 26, 40, "#3a2a1c")
    b += sunrays(900, 40, .3, "#fff6b0") + "".join(path(f"M{x} {y0+30} q10 -26 20 0 M{x+30} {y0+40} q12 -34 24 0", "none", "#9ad06a", 4) for x in (200, 700, 1450))
    return b


def green_wall_scene(time="day"):
    b = sky("day" if time == "day" else "dusk") + clouds_of(2, 3, 60, 200, "#ffffff", .5) + wild_forest(440) + green_wall(640, 210)
    b += pavement(640, "#dff0f8", "#8fb4d6")
    return b


def dock(ship=True):
    """the Integral on its slip: gantries, struts, glass floor; ground from 640."""
    b = sky("day") + _bldgs(560, 12, 40, 120, 60, 120, "#cfe4f4", 22) + pavement(620, "#e4f2fb", "#8fb4d6")
    for sd, gx in ((-1, 150), (1, 1450)):
        b += rect(gx - 30, 160, 60, 480, "#8e9aa8") + path(f"M{gx-30} 160 L{gx+30} 640 M{gx+30} 160 L{gx-30} 640", "none", "#6e7884", 6) + "".join(line(gx - 30, 160 + k * 60, gx + 30, 160 + k * 60, "#6e7884", 6) for k in range(1, 8)) + rect(gx if sd < 0 else gx - 280, 150, 280, 24, "#6e7884") + rect(gx - 38, 140, 76, 26, "#d84a3a", 4)
    b += rect(0, 636, W, 20, "#6e7884") + "".join(line(0, 652 + k * 40, W, 652 + k * 40, "#6e7884", 6, op(.6)) for k in range(0, 5))
    if ship:
        b += integral_ship(800, 650, 1.05)
        b += "".join(path(f"M{x-34} 650 L{x} 566 L{x+34} 650 Z", "#6e7884") + line(x, 566, x, 650, "#aab6c4", 6) for x in (420, 640, 960, 1180))
    return b


def cube_square(crowd=True):
    """Cube Square: concentric rings of tribunes (66 in the book; 16 drawn), the Cube in the centre; horizon y 210; the centre at (800, 620)."""
    cx, cy = 800, 620
    b = sky("day") + _bldgs(250, 21, 50, 150, 60, 140, "#cfe4f4", 22) + rect(0, 250, W, H - 250, "#cde0ee")
    N = 16
    for i in range(N, 0, -1):
        rx = 60 + (i / N) ** 1.35 * 1500
        ry = rx * .25
        c = "#a9c1d8" if i % 2 else "#d4e4f2"
        b += ell(cx, cy, rx, ry, c, 'stroke="#ffffff" stroke-width="2"')
    b += "".join(line(cx, cy, cx + math.cos(a) * 2200, cy + math.sin(a) * 600, "#ffffff", 3, op(.5)) for a in [k * math.pi / 8 + .2 for k in range(16)])
    if crowd:
        r = R(5)
        for i in range(4, N):
            rx = 60 + (i / N) ** 1.35 * 1500
            ry = rx * .25
            n = int(rx / 16)
            for k in range(n):
                a = 2 * math.pi * k / n
                px, py = cx + math.cos(a) * rx, cy + math.sin(a) * ry
                if -30 < px < W + 30 and py < H + 20:
                    b += circ(px, py - 6 - rx * .004, 3 + rx * .0055, "#4a5a78") + circ(px, py - 2, 2 + rx * .0035, "#7e91ab")
    b += rect(cx - 90, cy - 70, 180, 70, "#e4f2fa", 0, op(.95)) + path(f"M{cx-90} {cy-70} L{cx-50} {cy-100} L{cx+130} {cy-100} L{cx+90} {cy-70} Z", "#ffffff") + path(f"M{cx+90} {cy-70} L{cx+130} {cy-100} L{cx+130} {cy-30} L{cx+90} {cy} Z", "#9ec4e4")
    b += rect(cx - 90, cy - 70, 180, 70, "none", 0, 'stroke="#6a8aaa" stroke-width="3"') + rect(cx - 30, cy - 120, 60, 24, "#c8d8e8") + circ(cx, cy - 66, 12, BADGE)
    return b


def auditorium():
    """inside the glass hemisphere: tiers of shorn round heads in circular rows; the stage at the bottom (floor ~ y 800-890)."""
    b = sky("noon") + "".join(path(f"M800 40 Q{800+k*180} 400 {800+k*320} 900", "none", "#9aa8b8", 6, op(.8)) for k in (-4, -3, -2, -1, 1, 2, 3, 4)) + "".join(ell(800, 600, 880 - k * 160, 520 - k * 100, "none", 'stroke="#9aa8b8" stroke-width="5" opacity=".7"') for k in range(0, 4))
    b += rect(0, 0, W, 900, "#ffffff", 0, op(.08)) + rect(0, 0, W, 40, "#9aa8b8")
    r = R(8)
    tiers = 10
    for t in range(tiers):
        yy = 190 + t * 62
        sc = .5 + t * .1
        b += rect(0, yy, W, 62, mix("#b8c8dc", "#8aa4c4", t / tiers)) + rect(0, yy, W, 4, "#ffffff", 0, op(.5))
        step = 54 * sc
        k = -step / 2
        while k < W + step:
            xx = k + (step / 2 if t % 2 else 0)
            curve = 36 * ((xx - 800) / 800) ** 2 * (1 - t / tiers)
            b += ell(xx, yy + 66 - curve, 22 * sc, 12 * sc, UNIF, op(.9)) + circ(xx, yy + 38 - curve, 15.5 * sc, r.choice(_SKINS)) + ell(xx - 14 * sc, yy + 38 - curve, 3 * sc, 5 * sc, "#c89a7c") + ell(xx + 14 * sc, yy + 38 - curve, 3 * sc, 5 * sc, "#c89a7c")
            k += step
    b += vgrad(0, 810, W, 90, "#dbeaf6", "#8aa8c6") + rect(660, 760, 280, 60, "#e4f2fa", 6) + rect(660, 760, 280, 10, "#ffffff")
    return b


def gas_bell(x, y, s=1.0, gas=True):
    """the Gas Bell: a bell-shaped glass chamber on a steel base; y = the table/floor it stands on; ~320*s tall."""
    b = ""
    body = "M-120 0 L-120 -190 C-120 -330 120 -330 120 -190 L120 0 Z"
    b += ell(0, 0, 150, 18, "#6e7884") + rect(-150, -10, 300, 14, "#8e9aa8", 4)
    if gas:
        b += path("M-114 -4 L-114 -150 C-100 -176 -60 -156 -30 -184 C0 -210 40 -170 70 -190 C96 -200 110 -170 114 -150 L114 -4 Z", "#b8d848", e=op(.55)) + "".join(ell(-70 + i * 46, -70 - (i % 3) * 30, 26, 18, "#e4f088", op(.35)) for i in range(5))
    b += path(body, "#e8f6fc", e=op(.35) + ' stroke="#8ab0cc" stroke-width="5"') + path("M-96 -60 L-96 -190 C-96 -250 -60 -296 -20 -302", "none", "#ffffff", 8, op(.7)) + rect(-12, -334, 24, 22, "#8e9aa8", 4) + circ(0, -340, 12, "#6e7884")
    b += path("M120 -60 L190 -60 L190 -140", "none", "#6e7884", 10) + circ(190, -150, 14, "#d84a3a")
    return g(b, x, y, s)


def gas_bell_room():
    fy = 640
    b = sky("day") + _city_layers(430, 13) + rect(0, 0, W, fy, "#ffffff", 0, op(.35)) + "".join(rect(x - 6, 0, 12, fy, "#9aa8b8") for x in (0, 540, 1060, 1594)) + rect(0, fy - 20, W, 20, "#8a98a8")
    b += vgrad(0, fy, W, H - fy, "#dbeaf6", "#8aa8c6") + "".join(line(800 + (x - 800) * .4, fy, x, H, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    b += glass_table(800, 740, 2.2) + gas_bell(800, 440, 1.3) + glass_chair(1250, 740, 1.1, -1)
    return b


def operating_hall():
    fy = 640
    b = rect(0, 0, W, fy, "#e6f0f8") + "".join(rect(x, 80, 300, 420, "#b8d8f0") + rect(x, 80, 300, 420, "none", 0, 'stroke="#9aa8b8" stroke-width="8"') for x in (60, 1240)) + "".join(rect(x - 6, 0, 12, fy, "#c0ccd8") for x in range(0, 1600, 400))
    b += vgrad(0, fy, W, H - fy, "#e8f2fa", "#a8c4de") + "".join(line(800 + (x - 800) * .4, fy, x, H, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    b += line(800, 0, 800, 130, "#8e9aa8", 12) + ell(800, 150, 210, 40, "#b8c4d0") + ell(800, 140, 190, 30, "#f6fcff") + "".join(circ(800 + k * 60, 144, 14, "#fff6c0") for k in range(-2, 3)) + glow(800, 200, 330, "#ffffff", .5)
    b += ell(800, 700, 240, 34, "#8aa8c6", op(.55)) + rect(780, 560, 40, 130, "#c0ccd8") + path("M530 560 L1070 560 L1050 590 L550 590 Z", "#f2fafe") + rect(530, 548, 540, 14, "#dff0fa") + rect(530, 548, 540, 14, "none", 0, 'stroke="#9ec0dc" stroke-width="3"')
    b += rect(1180, 520, 220, 120, "#aab6c4", 6) + "".join(circ(1220 + k * 60, 570, 18, "#2a3a60") + circ(1220 + k * 60, 570, 18, "none", 'stroke="#e8f0f8" stroke-width="4"') for k in range(3)) + path("M1150 600 Q1100 700 1000 690", "none", "#6e7884", 8)
    b += rect(180, 540, 120, 100, "#aab6c4", 6) + "".join(line(200 + k * 30, 560, 200 + k * 30, 620, "#e8f0f8", 6) for k in range(3))
    return b


def musical_factory():
    b = vgrad(0, 0, W, 560, "#dbeaf6", "#a8c4de") + "".join(path(f"M800 -40 Q{x} 360 {x*1.0} 640", "none", "#9aa8b8", 6, op(.7)) for x in range(-200, 1900, 220))
    b += vgrad(0, 640, W, 260, "#c8d8e8", "#7a98b8") + "".join(line(800 + (x - 800) * .4, 640, x, H, "#ffffff", 2, op(.3)) for x in range(-800, 2400, 220))
    pcols = ["#e6b84a", "#d9a83a", "#b8c8d8", "#8ab0cc", "#e6b84a"]
    for i in range(23):
        px = 180 + i * 56
        hh = 150 + 260 * math.sin(i / 22 * math.pi) ** .8 + (i % 3) * 14
        b += rect(px - 16, 640 - hh, 32, hh, pcols[i % 5]) + rect(px - 16, 640 - hh, 10, hh, "#ffffff", 0, op(.35)) + ell(px, 640 - hh, 16, 6, "#7a5a18", op(.7))
    for k, (fx, fy2, ft) in enumerate(((140, 420, 1), (1460, 420, -1), (300, 300, 1), (1300, 300, -1), (520, 200, 1), (1080, 200, -1))):
        b += funnel(fx, fy2 + 220, 1.1 if k < 4 else .9, ft)
    b += rect(560, 560, 480, 90, "#6e7884", 8) + "".join(rect(580 + i * 24, 570, 18, 56, "#f4efe2") for i in range(18)) + "".join(rect(588 + i * 24, 570, 8, 34, INK) for i in range(18) if i % 7 not in (2, 6)) + glow(800, 520, 400, "#ffe488", .25)
    return b


def tunnel(lamps=True):
    """Mephi underground: arched tunnel, vanishing point (800, 430)."""
    vx, vy = 800, 430
    b = rect(0, 0, W, H, "#1a1618")
    for i in range(11):
        f = .74 ** i
        wd, hh = 1500 * f, 1400 * f
        b += path(f"M{vx-wd/2:.0f} {vy+hh*.4:.0f} L{vx-wd/2:.0f} {vy-hh*.1:.0f} A{wd/2:.0f} {wd/2:.0f} 0 0 1 {vx+wd/2:.0f} {vy-hh*.1:.0f} L{vx+wd/2:.0f} {vy+hh*.4:.0f} Z", mix("#6a4a3a", "#120e10", min(1, i / 9)), e='stroke="#2a1a14" stroke-width="3"')
    cid = _id()
    fl = f"M0 {H} L{vx-30} {vy+30} L{vx+30} {vy+30} L{W} {H} Z"
    b += f'<defs><clipPath id="{cid}"><path d="{fl}"/></clipPath></defs>' + path(fl, "#4a423e") + f'<g clip-path="url(#{cid})">' + "".join(line(vx + (x - vx) * .03, vy + 30, x, H, "#2a2424", 3) for x in range(-600, 2200, 160)) + "".join(line(0, vy + 30 + (H - vy - 30) * (k / 8) ** 2.2, W, vy + 30 + (H - vy - 30) * (k / 8) ** 2.2, "#2a2424", 2, op(.6)) for k in range(1, 8)) + "</g>"
    b += "".join(ell(vx + dx, vy + 200 + k * 60, 160 - k * 24, 14, "#6a7a8a", op(.5)) for k, dx in ((1, -260), (2, 240), (3, -40)))
    if lamps:
        for i in range(1, 8):
            f = .74 ** i
            yy = vy - 1400 * f * .1 - 750 * f + 30
            b += glow(vx, yy + 80 * f, 260 * f + 60, "#ffcf70", .55) + circ(vx, yy + 40 * f, 10 * f + 3, "#fff0b0")
    b += "".join(line(vx + sd * 20, vy - 20, vx + sd * 720, vy - 360 + sd * 0, "#8a7a6a", 12, op(.7)) for sd in (-1, 1)) + "".join(line(vx + sd * 20, vy + 10, vx + sd * 760, vy + 220, "#6a5a4a", 9, op(.6)) for sd in (-1, 1))
    return b


def train_interior():
    fy = 700
    b = rect(0, 0, W, fy, "#8a9aae") + rect(0, 0, W, 60, "#697c97")
    for k in range(3):
        wx = 90 + k * 500
        b += rect(wx, 130, 420, 300, "#0e1a30", 10) + "".join(line(wx + 20, 150 + j * 44, wx + 60 + (j * 71) % 340, 150 + j * 44, "#ffd878", 5, op(.7)) for j in range(6)) + rect(wx, 130, 420, 300, "none", 10, 'stroke="#aab6c4" stroke-width="10"') + path(f"M{wx+20} 140 L{wx+120} 140 L{wx+20} 300 Z", "#ffffff", e=op(.1))
    b += rect(0, 90, W, 10, "#c4ccd6") + "".join(path(f"M{x} 100 L{x} 150 q-16 20 0 36 q16 -16 0 -36", "none", "#2a2f38", 5) for x in range(60, 1600, 130)) + "".join(rect(x, 40, 70, 14, "#fff6c0", 4) + glow(x + 35, 60, 90, "#fff6c0", .3) for x in range(150, 1600, 360))
    b += vgrad(0, fy, W, H - fy, "#6a7a90", "#3a4658") + rect(0, fy - 24, W, 24, "#556478")
    for sx in (60, 760, 1160):
        b += rect(sx, 500, 380, 14, "#d6ecf8", 4, op(.75)) + rect(sx, 500, 380, 14, "none", 4, 'stroke="#9ec0dc" stroke-width="3"') + rect(sx + 20, 514, 10, 188, "#aab6c4") + rect(sx + 350, 514, 10, 188, "#aab6c4") + rect(sx, 420, 380, 70, "#d6ecf8", 6, op(.4))
    return b


def night_city():
    r = R(31)
    b = sky("night") + circ(1240, 150, 54, "#f6f0d8") + glow(1240, 150, 220, "#f6f0d8", .3)
    for i, (cw, hh) in enumerate([(70, 120), (90, 200), (120, 280), (150, 420)]):
        yb = 560 + i * 28
        x = -r.uniform(0, 50)
        while x < W:
            w, h = r.uniform(cw * .8, cw * 1.4), r.uniform(hh * .5, hh * 1.2)
            if not (i == 3 and 460 < x + w / 2 < 1140):
                b += rect(x, yb - h, w, h, mix("#1a2a52", "#3a5a8a", i / 4)) + rect(x, yb - h, w, 4, "#8ab0dc", 0, op(.6))
                for yy in range(int(yb - h + 14), int(yb - 10), 22):
                    for xx in range(int(x + 8), int(x + w - 12), 22):
                        if r.random() < .55: b += rect(xx, yy, 12, 10, r.choice(["#ffe488", "#ffe488", "#c8e4ff", "#ffd070"]), 0, op(f"{r.uniform(.6, 1):.2f}"))
            x += w + r.uniform(4, 24)
    b += pavement(636, "#26407a", "#0e1a40", grid=True) + "".join(path(f"M{x} 660 L{x+200} 900 L{x+60} 900 Z", "#ffe488", e=op(.06)) for x in (200, 700, 1250))
    b += "".join(path(f"M{x} 640 L{x+dx-60} 0 L{x+dx+60} 0 Z", "#e8f4ff", e=op(.1)) for x, dx in ((300, 200), (1000, -300), (1400, -200)))
    return b


def wall_blown_up():
    """the end: the Wall breached, the forest, birds and wind pouring in, fire and smoke in the city; ground from 640."""
    b = sky("dusk") + clouds_of(4, 4, 80, 260, "#f6d8c0", .45) + wild_forest(430, 9)
    b += green_wall(640, 210, 0, 560, 3) + green_wall(640, 210, 1040, 1600, 4)
    b += rubble(520, 640, 560, 6) + rubble(500, 630, 240, 7) + rubble(900, 630, 200, 8)
    b += pavement(640, "#e8d4cc", "#8a7aa0") + "".join(path(f"M{x} {y} q10 -30 20 0 q6 -26 12 0 q8 -32 18 2", "none", "#4f9a48", 5) for x, y in ((300, 700), (700, 760), (1100, 720), (1400, 800), (150, 820)))
    b += fire(180, 640, 1.1) + fire(1450, 640, 1.3) + smoke(1450, 480, 1.4, "#6a6a76") + smoke(180, 480, 1.2, "#7a7a86") + birds(7, 14, 100, 420, "#1a1218") + wind(3, 24, "#ffffff", .5, 200, 700)
    return b


# ---------------------------------------------------------------- contact sheets
def _render(svgtext, png, tmp=None):
    from PIL import Image
    f = png[:-4] + ".svg"
    open(f, "w").write(svgtext)
    wrap = png[:-4] + "_wrap.html"
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:1600px;height:900px}}</style><img src="file://{os.path.abspath(f)}">')
    for attempt in range(4):
        if os.path.exists(png): os.remove(png)
        try:
            subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--virtual-time-budget=8000", f"--screenshot={os.path.abspath(png)}", "--window-size=1600,900", f"file://{os.path.abspath(wrap)}"], capture_output=True, timeout=120)
        except subprocess.TimeoutExpired:
            pass
        try:
            Image.open(png).load(); return True
        except Exception:
            pass
    print("NO PNG", png)
    return False


def _tile(inner, x, y, w=800, h=450):
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 1600 900">{inner}</svg>'


def sheet(out_dir):
    """Draws contact sheets into out_dir: cast_1.png, cast_2.png (poses), cast_3.png (crowds, numbers), places_N.png (four places per sheet at half size). Returns the list of PNG paths."""
    os.makedirs(out_dir, exist_ok=True)
    outs = []
    def put(name, body, vig=False):
        artlib._ids[0] = 0
        p = f"{out_dir}/{name}.png"
        _render(artlib.svg(body, vignette=vig), p)
        outs.append(p)
    bg = rect(0, 0, W, H, "#e9eef4") + rect(0, 400, W, 2, "#b8c4d0") + rect(0, 840, W, 2, "#b8c4d0")
    put("cast_1", bg + d503(110, 400) + i330(300, 400) + i330(480, 400, variant="black") + i330(700, 400, variant="yellow") + o90(880, 400) + r13(1050, 400) + s4711(1220, 400) + u_monitor(1400, 400)
        + benefactor(130, 840) + second_builder(330, 840) + doctor(500, 840) + plapa(660, 840) + guard(820, 840) + poet(990, 840) + old_woman(1150, 840) + number_man(1300, 840, seed=3) + number_woman(1440, 840, seed=5))
    poses = ["stand", "walk", "sit", "arm_up", "arms_up", "point", "clasp"]
    b = bg
    for i, p in enumerate(poses): b += d503(110 + i * 215, 400, 1.0, 1, p)
    for i, p in enumerate(poses): b += i330(110 + i * 215, 840, 1.0, 1, p)
    put("cast_2", b)
    b = bg + "".join(number_man(100 + i * 160, 400, 1, 1, "stand", i + 1) for i in range(5)) + "".join(number_woman(950 + i * 150, 400, 1, 1, "stand", i + 1) for i in range(4)) + d503(1560, 400, 1, 1, "stand", True)
    b += "".join(number_man(100 + i * 160, 840, 1, 1, "stand", i + 20, True) for i in range(4)) + i330(760, 840, 1, 1, "stand", "unif", True) + o90(920, 840, back=True) + r13(1060, 840, back=True) + s4711(1200, 840, back=True) + benefactor(1400, 840, back=True)
    put("cast_3", b)
    pb = bg + integral_ship(420, 330, .5) + train_car(1100, 330, .8) + ancient_house_facade(250, 820, .5) + red_piano(600, 840, .7) + buddha(800, 840, .9) + yellow_lamp(950, 840, .8) + yellow_dress(1100, 840, .8) \
        + table_of_hours(1280, 640, .55) + pink_ticket(1450, 640, 1.0) + lamp_post(1500, 840, .8) + glass_cube(1400, 440, 160, 200) + glass_door(1450, 840, .6) + funnel(700, 640, .6) + fire(800, 640, .6) + glass_table(1200, 840, .8) + glass_chair(1300, 840, .6) + gas_bell(1000, 640, .6)
    put("props", pb)
    put("crowd", glass_city() + crowd(800, 880, 4, 6, 1.2) + crowd(300, 700, 4, 5, .7, back=True) + crowd(1300, 700, 4, 5, .7, back=True))
    places = [("glass_city", glass_city), ("avenue", avenue), ("glass_room", glass_room), ("ancient_room", ancient_room), ("ancient_house", ancient_house_scene), ("green_wall", green_wall_scene),
              ("dock", dock), ("cube_square", cube_square), ("auditorium", auditorium), ("gas_bell_room", gas_bell_room), ("operating_hall", operating_hall), ("musical_factory", musical_factory),
              ("tunnel", tunnel), ("train_interior", train_interior), ("night_city", night_city), ("wall_blown_up", wall_blown_up)]
    for n in range(0, len(places), 4):
        body = ""
        for k, (nm, fn) in enumerate(places[n:n + 4]):
            artlib._ids[0] += 1000
            body += _tile(fn(), (k % 2) * 800, (k // 2) * 450)
        put(f"places_{n//4+1}", body)
    return outs


if __name__ == "__main__":
    print("\n".join(sheet(sys.argv[1] if len(sys.argv) > 1 else "/private/tmp/claude-1275727263/s/253382981052/scratchpad/we_common_prev")))
