"""Building blocks for the White Poodle pictures: the cast (Grandfather with his barrel organ, Sergey, Arto the white poodle, Trilly, his mother, the doctor,
the footman, the yard-keeper, the governess, the gardener, Ibrahim) and the Crimean scenery (sea, olive trees, cypresses, white walls, the lace-iron gate,
the villa), in the soft, bright, rounded picture-book style of the other children's books. Helpers from Filipok and The Scarlet Flower are reused."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "the-scarlet-flower"))
import make_art_the_scarlet_flower as A
from make_art_the_scarlet_flower import svg, hills, tree, flowers, bush, face, sun, cloud, glow, sparkles, bubble, fountain, SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN
sys.path.insert(0, os.path.join(HERE, "..", "filipok"))
import make_art_filipok as F
from make_art_filipok import person

def R(s): return random.Random(s)
def at(x, y, s, content, flip=1, sy=None):
    return f'<g transform="translate({x} {y}) scale({s*flip} {(sy or s)})">{content}</g>'

SKY = ("#bfe3ff", "#fff3d6")
DUSK = ("#ffc9a0", "#ffe9c4")
NIGHT = ("#1e2a5e", "#5a62a8")
WHITE = "#fffaf0"

# ------------------------------------------------------------------------------------------------------------------------------- scenery
def sea_band(y0=520, y1=700, c1="#4fb0ea", c2="#8fd6f5", boats=True, night=False):
    c1, c2 = ("#26407c", "#4a5ea8") if night else (c1, c2)
    b = f'<defs><linearGradient id="seag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
    b += f'<rect x="0" y="{y0}" width="1600" height="{y1-y0}" fill="url(#seag)"/>'
    for i, yy in enumerate(range(y0 + 22, y1 - 6, 34)):
        b += f'<path d="M{-40*(i%2)} {yy} ' + "".join('q30 -16 60 0 t60 0 ' for _ in range(14)) + f'" stroke="#fff" stroke-width="4" fill="none" opacity="{.18 if night else .4}"/>'
    if boats and not night:
        for x in (1120, 1330):
            b += f'<path d="M{x} {y0+30} l36 -70 v70 z" fill="#fff6ea"/><path d="M{x-24} {y0+34} h96 l-14 16 h-68 z" fill="#c8693a"/>'
    return b

def cypress(x, y, h=360, col="#3c7a5a", w=None):
    w = w or h * .17
    return (f'<g><rect x="{x-w*.18}" y="{y-h*.12}" width="{w*.36}" height="{h*.14}" fill="#7a5a3a"/>'
            f'<path d="M{x} {y-h} Q{x+w*1.15} {y-h*.5} {x+w*.7} {y-h*.1} Q{x} {y} {x-w*.7} {y-h*.1} Q{x-w*1.15} {y-h*.5} {x} {y-h} Z" fill="{col}"/>'
            f'<path d="M{x-w*.2} {y-h*.86} Q{x-w*.45} {y-h*.5} {x-w*.3} {y-h*.2}" stroke="#fff" stroke-width="5" opacity=".13" fill="none"/></g>')

def olive(x, y, h=300, col="#9ab88a", col2="#b8d0a0"):
    s = f'<path d="M{x-h*.05} {y} Q{x-h*.14} {y-h*.3} {x-h*.02} {y-h*.5} Q{x+h*.1} {y-h*.3} {x+h*.07} {y}" fill="#8a6a4a"/>'
    for dx, dy, r, c in ((0, -.68, .3, col), (-.26, -.56, .22, col2), (.27, -.58, .24, col), (-.08, -.82, .2, col2), (.14, -.76, .18, col2), (-.3, -.7, .14, col)):
        s += f'<ellipse cx="{x+dx*h:.0f}" cy="{y+dy*h:.0f}" rx="{r*h*1.15:.0f}" ry="{r*h*.8:.0f}" fill="{c}"/>'
    return s

def plane(x, y, h=420):
    return (f'<rect x="{x-h*.05}" y="{y-h*.55}" width="{h*.1}" height="{h*.56}" rx="{h*.03}" fill="#c8bca8"/>'
            + "".join(f'<circle cx="{x+dx*h:.0f}" cy="{y+dy*h:.0f}" r="{r*h:.0f}" fill="{c}"/>' for dx, dy, r, c in ((0, -.75, .3, "#5aab6a"), (-.26, -.6, .22, "#4a9a5c"), (.27, -.62, .24, "#5aab6a"), (.05, -.92, .2, "#6ab87a"))))

def mountains(y=520, night=False):
    c1, c2 = ("#46508c", "#38427c") if night else ("#a8b8d8", "#8ea4cc")
    return (f'<path d="M0 {y} L180 {y-90} L300 {y-30} L520 {y-150} L700 {y-40} L980 {y-110} L1180 {y-30} L1400 {y-120} L1600 {y-40} V{y+20} H0 Z" fill="{c2}"/>'
            f'<path d="M820 {y+10} L1000 {y-190} L1060 {y-150} L1100 {y-210} L1220 {y+10} Z" fill="{c1}"/>')

def ai_petri(x, y, s=1.0, night=False):
    c = "#aeb8e8" if night else "#b8c4de"
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-380 0 L-250 -120 L-170 -110 L-120 -300 L-60 -230 L10 -330 L60 -240 L140 -150 L260 -90 L400 0 Z" fill="{c}"/>'
            f'<path d="M-120 -300 L-60 -230 L-100 -190 Z M10 -330 L60 -240 L-10 -200 Z" fill="#fff" opacity=".35"/></g>')

def wall_white(x0, x1, y, h=170, col="#fff8ec"):
    return (f'<rect x="{x0}" y="{y-h}" width="{x1-x0}" height="{h}" fill="{col}"/><rect x="{x0}" y="{y-h-14}" width="{x1-x0}" height="16" rx="6" fill="#e8dcc8"/>'
            + "".join(f'<path d="M{x} {y-h} V{y}" stroke="#e8dcc8" stroke-width="3"/>' for x in range(int(x0) + 120, int(x1), 240)))

def iron_gate(x, y, w=520, h=420, col="#4a4a5a", night=False):
    """a lace-like iron gate between two white posts, a stone arch above"""
    pc = "#cfd4f0" if night else "#fff6e4"
    g = f'<g transform="translate({x} {y})">'
    g += f'<rect x="{-w/2-60}" y="{-h-90}" width="70" height="{h+90}" rx="8" fill="{pc}"/><rect x="{w/2-10}" y="{-h-90}" width="70" height="{h+90}" rx="8" fill="{pc}"/>'
    g += f'<path d="M{-w/2-60} {-h-90} Q0 {-h-210} {w/2+60} {-h-90} V{-h-40} Q0 {-h-150} {-w/2-60} {-h-40} Z" fill="{pc}" stroke="#d8cdb4" stroke-width="5"/>'
    g += f'<rect x="{-w/2-76}" y="{-h-110}" width="102" height="30" rx="8" fill="{pc}"/><rect x="{w/2-26}" y="{-h-110}" width="102" height="30" rx="8" fill="{pc}"/>'
    for i in range(0, 11):
        xx = -w / 2 + 10 + i * (w - 20) / 10
        g += f'<path d="M{xx} 0 V{-h}" stroke="{col}" stroke-width="9" stroke-linecap="round"/><circle cx="{xx}" cy="{-h-6}" r="9" fill="{GOLD}"/>'
    for j in range(0, 10):
        xx = -w / 2 + 10 + j * (w - 20) / 10
        g += f'<path d="M{xx} {-h*.55} q{(w-20)/20} -{h*.22} {(w-20)/10} 0 q-{(w-20)/20} {h*.22} -{(w-20)/10} 0" stroke="{col}" stroke-width="5" fill="none"/>'
        g += f'<circle cx="{xx+(w-20)/20}" cy="{-h*.55}" r="9" fill="none" stroke="{col}" stroke-width="5"/>'
    g += f'<path d="M{-w/2+10} {-h*.2} H{w/2-10} M{-w/2+10} {-h*.9} H{w/2-10}" stroke="{col}" stroke-width="8"/>'
    return g + '</g>'

def villa(x, y, w=700, h=330, lit=False, night=False):
    wall = "#d8dcf4" if night else "#fff4e0"
    g = f'<g transform="translate({x} {y})"><rect x="0" y="{-h}" width="{w}" height="{h}" fill="{wall}"/>'
    g += f'<path d="M-30 {-h+6} L{w/2} {-h-130} L{w+30} {-h+6} Z" fill="#d86a4a"/><path d="M-30 {-h+6} L{w/2} {-h-130} L{w+30} {-h+6}" stroke="#b04a34" stroke-width="10" fill="none"/>'
    # balcony / terrace
    g += f'<rect x="{w*.22}" y="{-h*.52}" width="{w*.56}" height="16" fill="#e8d8b8"/>' + "".join(f'<rect x="{w*.23+i*w*.045}" y="{-h*.52-60}" width="10" height="62" rx="4" fill="#fff"/>' for i in range(12))
    g += f'<rect x="{w*.22}" y="{-h*.52-70}" width="{w*.56}" height="14" rx="6" fill="#fff"/>'
    for i, wx in enumerate((w * .06, w * .8)):
        fill = "#ffe9a0" if (lit or night) else "#bfe3ff"
        g += f'<path d="M{wx} {-h*.2} V{-h*.64} Q{wx+w*.07} {-h*.8} {wx+w*.14} {-h*.64} V{-h*.2} Z" fill="{fill}" stroke="#fff" stroke-width="9"/><path d="M{wx+w*.07} {-h*.76} V{-h*.2}" stroke="#fff" stroke-width="5"/>'
    g += f'<path d="M{w*.42} 0 V{-h*.3} Q{w*.5} {-h*.46} {w*.58} {-h*.3} V0 Z" fill="#8a5a3a"/>'
    g += f'<rect x="{w*.18}" y="-12" width="{w*.64}" height="14" fill="#e8dcc8"/>'
    return g + '</g>'

def moon(x, y, r=70):
    return glow(x, y, r * 3.2, .55) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6c8"/><circle cx="{x+r*.25}" cy="{y-r*.2}" r="{r*.18}" fill="#f2e6a8" opacity=".6"/><circle cx="{x-r*.3}" cy="{y+r*.25}" r="{r*.12}" fill="#f2e6a8" opacity=".6"/>'

def stars(r, n=40, y1=420):
    return "".join(f'<circle cx="{r.randint(20,1580)}" cy="{r.randint(10,y1)}" r="{r.choice([2,3,4])}" fill="#fff6c8" opacity="{r.choice([.6,.8,1])}"/>' for _ in range(n))

def road(y0=720, col="#f0dcb0", night=False):
    c = "#9a9ac0" if night else col
    return (f'<path d="M-100 {y0+40} Q500 {y0-30} 900 {y0+10} T1700 {y0-10} V900 H-100 Z" fill="{c}"/>'
            f'<path d="M-100 {y0+120} Q600 {y0+40} 1000 {y0+90} T1700 {y0+70}" stroke="#fff" stroke-width="5" fill="none" opacity=".3"/>')

def grass(y=620, night=False):
    if night: return hills(y, "#2e5a6a", "#27506a", "#3a6a7a")
    return hills(y, "#a8d878", "#8cc868", "#c8e8a0")

def roses(r, x0, x1, y, n=6, night=False):
    g = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1)
        g += bush(x, y + r.randint(-10, 10), r.uniform(.6, .9), "#3f9a5e" if not night else "#2a5a56", "#ff7a9a" if i % 2 else "#e0364a")
    return g

def palm(x, y, h=360, col="#4aa968"):
    g = f'<path d="M{x} {y} Q{x-30} {y-h*.5} {x+10} {y-h}" stroke="#a87a4a" stroke-width="{h*.07}" fill="none" stroke-linecap="round"/>'
    for a in (-160, -130, -100, -60, -30, 0, 20):
        g += f'<path d="M{x+10} {y-h} q{math.cos(math.radians(a))*h*.35:.0f} {math.sin(math.radians(a))*h*.25-30:.0f} {math.cos(math.radians(a))*h*.55:.0f} {math.sin(math.radians(a))*h*.15+h*.1:.0f}" stroke="{col}" stroke-width="{h*.06}" fill="none" stroke-linecap="round"/>'
    return g + f'<circle cx="{x+6}" cy="{y-h+14}" r="{h*.04}" fill="#8a5a2a"/><circle cx="{x+22}" cy="{y-h+20}" r="{h*.04}" fill="#8a5a2a"/>'

def orange(x, y, r=26): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ff9a30"/><circle cx="{x-r*.3}" cy="{y-r*.3}" r="{r*.25}" fill="#fff" opacity=".35"/><path d="M{x} {y-r} q8 -10 18 -6" stroke="#4aa968" stroke-width="5" fill="none"/>'

def sun_hat_glare(): return ""

# ------------------------------------------------------------------------------------------------------------------------------- props
def organ_box(x=0, y=0, s=1.0, crank=True):
    """the old barrel organ: a carved wooden box with brass pipes and a crank"""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += '<rect x="-52" y="-70" width="104" height="82" rx="12" fill="#a8683a"/><rect x="-44" y="-62" width="88" height="66" rx="8" fill="#c8864a"/>'
    g += '<path d="M-30 -48 Q0 -28 30 -48 M-30 -34 Q0 -14 30 -34" stroke="#f2d6a4" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="0" cy="-26" r="7" fill="#ffd36b"/>'
    for i, ph in enumerate((46, 60, 36, 54, 42)):
        g += f'<rect x="{-36+i*18}" y="{-70-ph}" width="12" height="{ph}" rx="5" fill="#ffd36b" stroke="#c89030" stroke-width="3"/><circle cx="{-30+i*18}" cy="{-70-ph+10}" r="3" fill="#fff6c8"/>'
    if crank: g += '<path d="M52 -30 H78" stroke="#6a4a2a" stroke-width="8" stroke-linecap="round"/><circle cx="86" cy="-30" r="12" fill="#ffd36b" stroke="#c89030" stroke-width="4"/><circle cx="86" cy="-30" r="4" fill="#6a4a2a"/>'
    return g + '</g>'

def notes(r, n, x0, x1, y0, y1, col="#e0a020"):
    return "".join(f'<text x="{r.randint(x0,x1)}" y="{r.randint(y0,y1)}" font-family="Georgia, serif" font-size="{r.randint(36,60)}" fill="{col}" opacity=".9">{r.choice(["&#9834;","&#9835;","&#9833;"])}</text>' for _ in range(n))

def carpet(x, y, w=300, col="#c8483a"):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{w*.1}" fill="{col}"/><ellipse cx="{x}" cy="{y}" rx="{w/2-14}" ry="{w*.1-6}" fill="none" stroke="#ffd36b" stroke-width="5"/>'

def bird_cage(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 0 V-60 Q0 -92 26 -60 V0 Z" fill="none" stroke="#6a4a2a" stroke-width="4"/>'
            + "".join(f'<path d="M{dx} 0 V-60" stroke="#6a4a2a" stroke-width="2.5"/>' for dx in (-14, 0, 14)) + '<rect x="-30" y="-6" width="60" height="10" rx="4" fill="#8a5a3a"/><circle cx="0" cy="-24" r="10" fill="#ffd36b"/><circle cx="6" cy="-26" r="2" fill="#4a3326"/><path d="M10 -22 l8 3 l-8 3z" fill="#e8843a"/></g>')

def sausage(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-44" y="-14" width="88" height="28" rx="14" fill="#c8523a"/><rect x="-36" y="-9" width="40" height="8" rx="4" fill="#e88a6a" opacity=".6"/></g>'

def paws(x, y, n=5, s=1.0):
    g = ""
    for i in range(n):
        px, py = x + i * 62 * s, y + (14 if i % 2 else -14) * s
        g += f'<g transform="translate({px:.0f} {py:.0f}) scale({s})" fill="#b8a488"><ellipse cx="0" cy="6" rx="13" ry="11"/><circle cx="-12" cy="-8" r="5"/><circle cx="-4" cy="-14" r="5"/><circle cx="6" cy="-14" r="5"/><circle cx="13" cy="-8" r="5"/></g>'
    return g

def tomato(x, y, r=22): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0364a"/><path d="M{x-8} {y-r+3} l8 8 l8 -8 l-8 -4z" fill="#4aa968"/><circle cx="{x-r*.35}" cy="{y-r*.3}" r="{r*.2}" fill="#fff" opacity=".4"/>'

# ------------------------------------------------------------------------------------------------------------------------------- the cast
def poodle(x, y, s=1.0, flip=1, mood="happy", pose="stand", wet=False, rope=False, tilt=0):
    """Arto, the white poodle clipped like a lion: fluffy mane, shaved legs with pompoms, a pompom on the tail and on the head. Feet at (x, y), facing right."""
    f = "#e6eef6" if wet else WHITE; fl = "#c8d8ea" if wet else "#f1e8d8"
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s}) rotate({tilt})">'
    g += '<ellipse cx="0" cy="4" rx="96" ry="13" fill="#000" opacity=".08"/>'
    body = ""
    body += f'<path d="M-62 -92 Q-100 -118 -92 -150" stroke="{f}" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-92" cy="-156" r="24" fill="{f}" stroke="{fl}" stroke-width="3"/>'   # tail with pompom
    body += "".join(f'<rect x="{lx}" y="-58" width="20" height="46" rx="9" fill="#f6e4d4"/><circle cx="{lx+10}" cy="-12" r="17" fill="{f}" stroke="{fl}" stroke-width="3"/>' for lx in (-62, -34, 18, 46))
    body += f'<ellipse cx="-4" cy="-96" rx="72" ry="42" fill="{f}" stroke="{fl}" stroke-width="3"/>'
    body += f'<circle cx="-62" cy="-100" r="30" fill="{f}" stroke="{fl}" stroke-width="3"/><circle cx="-56" cy="-72" r="20" fill="{f}"/>'    # hindquarters
    for cx, cy, r in ((34, -118, 34), (52, -92, 32), (28, -80, 30), (58, -126, 28), (10, -126, 28)):                                         # lion mane
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{fl}" stroke-width="3"/>'
    body += f'<circle cx="84" cy="-136" r="34" fill="{f}" stroke="{fl}" stroke-width="3"/>'
    body += f'<ellipse cx="116" cy="-122" rx="26" ry="19" fill="#f6e8da"/><ellipse cx="138" cy="-128" rx="9" ry="7" fill="#3a2a2a"/>'
    ears = "-6" if mood in ("sad", "sheepish") else "-22"
    body += f'<ellipse cx="60" cy="-122" rx="16" ry="34" fill="{f}" stroke="{fl}" stroke-width="3" transform="rotate({ears} 60 -140)"/>'
    body += f'<circle cx="82" cy="-174" r="20" fill="{f}" stroke="{fl}" stroke-width="3"/><circle cx="96" cy="-172" r="14" fill="{f}"/>'      # top knot
    eyes = "sleep" if mood == "sleep" else "open"
    if eyes == "sleep": body += '<path d="M86 -138 q8 8 16 0" stroke="#3a2a2a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    else:
        body += '<circle cx="96" cy="-142" r="9" fill="#2a2a3a"/><circle cx="99" cy="-145" r="3.5" fill="#fff"/>'
        if mood in ("sad", "sheepish"): body += '<path d="M84 -156 Q96 -164 108 -154" stroke="#3a2a2a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if mood in ("happy", "pant"): body += '<path d="M120 -112 Q132 -102 146 -112" stroke="#3a2a2a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if mood == "happy": body += '<path d="M126 -108 Q134 -86 142 -108 Z" fill="#ff8f9a"/>'
    if mood == "pant": body += '<path d="M122 -110 Q128 -72 144 -108 Z" fill="#ff8f9a"/><path d="M134 -108 V-92" stroke="#e0687a" stroke-width="3"/>'
    if mood == "bark": body += '<path d="M118 -118 Q134 -90 150 -116 Z" fill="#b04a3a"/><path d="M128 -110 Q134 -96 142 -110 Z" fill="#ff8f9a"/>'
    if mood in ("sad", "sheepish"): body += '<path d="M122 -108 Q134 -114 146 -108" stroke="#3a2a2a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if mood == "sad": body += '<path d="M100 -130 q-4 14 0 22" stroke="#7ac0ee" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if rope: body += '<path d="M60 -108 Q80 -96 104 -108" stroke="#b8905a" stroke-width="7" fill="none"/><path d="M62 -104 q-30 40 -50 20" stroke="#b8905a" stroke-width="7" fill="none" stroke-linecap="round"/>'
    if pose == "up":
        body = f'<g transform="rotate(-52 -50 -10)">{body}</g>'
    if pose == "sit":
        body = f'<g transform="rotate(-24 -50 -10)">{body}</g>'
    g += body
    if wet: g += "".join(f'<circle cx="{dx}" cy="{dy}" r="6" fill="#bfe9ff" opacity=".9"/>' for dx, dy in ((-100, -150), (120, -190), (-20, -200), (150, -160), (-110, -60), (30, -220)))
    return g + '</g>'

def organ_back(): return organ_box(-70, -118, .8, crank=False)

def grandpa(x, y, s=1.0, flip=1, mood="smile", organ="back", lh=None, rh=None, hat=True, coat="#8a7a58", wet=False, bald=False, hold=""):
    """Grandfather Martin Lodyzhkin: a thin old man with a white beard, a flat cap, a brown jacket and the old barrel organ."""
    lh = lh or (-62, -78); rh = rh or (62, -78)
    out = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    if organ == "back": out += organ_box(-52, -160, .85, crank=False)
    out += person(0, 0, 1.0, coat, "#6a5a48", hat=("cap" if hat and not bald else None), hat_col="#7a6048", hair="#e8e4dc", beard="#e8e4dc", mood=mood, lh=lh, rh=rh, hold=hold)
    if organ == "stick": out += f'<rect x="76" y="-70" width="10" height="72" fill="#6a4a2a"/>' + organ_box(80, -100, .95)
    out += '</g>'
    return out

def sergey(x, y, s=0.72, flip=1, mood="smile", lh=(-62, -80), rh=(62, -80), outfit="clothes", hold=""):
    """Sergey, twelve: dark hair, a patched shirt. outfit 'leotard': his patched cotton acrobat suit; 'bare': in the sea."""
    coat = {"clothes": "#d49a4a", "leotard": "#cdbfae", "bare": SKIN}[outfit]
    pants = {"clothes": "#c0aa80", "leotard": "#cdbfae", "bare": SKIN}[outfit]
    out = person(x, y, s, coat, pants, hat=None, hair="#4a3326", mood=mood, lh=lh, rh=rh, flip=flip, hold=hold)
    if outfit == "leotard":
        out += f'<g transform="translate({x} {y}) scale({s*flip} {s})"><rect x="-26" y="-130" width="24" height="24" rx="4" fill="#e0a020"/><rect x="8" y="-96" width="22" height="22" rx="4" fill="#4a8fd0"/><rect x="-34" y="-60" width="20" height="20" rx="4" fill="#6cbf72"/></g>'
    return out

def trilly(x, y, s=0.66, flip=1, mood="open", lh=(-62, -80), rh=(62, -80)):
    out = person(x, y, s, "#fffaf0", SKIN, hat=None, hair="#f0cf78", mood=mood, lh=lh, rh=rh, flip=flip)
    ex = (f'<path d="M-40 -150 L0 -102 L40 -150 L40 -140 L0 -90 L-40 -140 Z" fill="#3a6ab8"/><path d="M-30 -146 L0 -112 L30 -146" stroke="#fff" stroke-width="4" fill="none"/>'
          '<path d="M-3 -100 L-14 -70 L8 -70 Z" fill="#e0364a"/>'
          + "".join(f'<circle cx="{round(math.cos(a)*52)}" cy="{round(-212+math.sin(a)*50)}" r="17" fill="#f0cf78" stroke="#e0b858" stroke-width="3"/>' for a in (3.35, 3.8, 4.25, 4.7, 5.15, 5.6, 6.05))
          + '<circle cx="-50" cy="-196" r="15" fill="#f0cf78" stroke="#e0b858" stroke-width="3"/><circle cx="50" cy="-196" r="15" fill="#f0cf78" stroke="#e0b858" stroke-width="3"/>')
    return out + at(x, y, s, ex, flip)

def lady(x, y, s=1.0, flip=1, mood="sad", lh=(-60, -150), rh=(60, -90), gown="#a8c8f0", hold=""):
    """Trilly's mother: slender, pale, in a pale-blue lace dressing gown."""
    out = person(x, y, s, gown, "#fff", skirt=True, hat=None, hair="#c89a60", mood=mood, lh=lh, rh=rh, flip=flip, hold=hold)
    ex = '<path d="M-50 -60 Q0 -40 50 -60 M-60 -40 Q0 -16 60 -40" stroke="#fff" stroke-width="7" fill="none" opacity=".9"/><circle cx="-26" cy="-246" r="22" fill="#c89a60"/><circle cx="26" cy="-246" r="22" fill="#c89a60"/>'
    return out + at(x, y, s, ex, flip)

def doctor(x, y, s=1.0, flip=1, mood="open", lh=(-70, -70), rh=(70, -90)):
    out = f'<g transform="translate({x} {y}) scale({1.22*s*flip} {s})">' + person(0, 0, 1.0, "#e8dcc0", "#a89878", hat=None, hair=SKIN, mood=mood, lh=lh, rh=rh) + '</g>'
    ex = ('<circle cx="-18" cy="-208" r="14" fill="none" stroke="#d8a020" stroke-width="5"/><circle cx="18" cy="-208" r="14" fill="none" stroke="#d8a020" stroke-width="5"/><path d="M-4 -208 H4" stroke="#d8a020" stroke-width="4"/>'
          '<path d="M-44 -228 Q-48 -214 -44 -204 M44 -228 Q48 -214 44 -204" stroke="#b8b0a0" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return out + f'<g transform="translate({x} {y}) scale({1.22*s*flip} {s})">{ex}</g>'

def footman(x, y, s=1.0, flip=1, mood="open", lh=(-60, -100), rh=(60, -100)):
    out = f'<g transform="translate({x} {y}) scale({1.15*s*flip} {s})">' + person(0, 0, 1.0, "#34344a", "#34344a", hat=None, hair=SKIN, mood=mood, lh=lh, rh=rh)
    out += '<path d="M-22 -150 L0 -60 L22 -150 Z" fill="#fff"/><path d="M-6 -146 L0 -128 L6 -146 Z" fill="#e0364a"/><path d="M-44 -228 Q-62 -206 -44 -184 M44 -228 Q62 -206 44 -184" stroke="#e8e8f0" stroke-width="16" fill="none" stroke-linecap="round"/></g>'
    return out

def yardkeeper(x, y, s=1.0, flip=1, mood="smile", lh=(-70, -70), rh=(70, -80), night=False):
    """The big bearded yard-keeper in his pink shirt with black dots (white underclothes at night)."""
    shirt = "#f4f4fa" if night else "#f48aa8"
    out = f'<g transform="translate({x} {y}) scale({1.2*s*flip} {1.12*s})">' + person(0, 0, 1.0, shirt, "#f4f4fa" if night else "#5a4a5a", hat=None, hair="#6a4028", beard="#6a4028", mood=mood, lh=lh, rh=rh)
    if not night:
        out += "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#2a2a3a"/>' for dx, dy in ((-30, -130), (0, -134), (30, -126), (-20, -104), (16, -100), (-36, -78), (-4, -78), (34, -76), (-14, -150), (24, -148)))
    return out + '</g>'

def governess(x, y, s=1.0, flip=1, mood="open", lh=(-70, -190), rh=(60, -100)):
    out = person(x, y, s, "#5a7ad0", "#fff", skirt=True, hat=None, hair="#e0703a", mood=mood, lh=lh, rh=rh, flip=flip)
    return out + at(x, y, s, '<circle cx="2" cy="-198" r="6" fill="#ff7a6a"/><path d="M-60 -100 H60 M-50 -60 H50" stroke="#fff" stroke-width="4" opacity=".6"/>', flip)

def gardener(x, y, s=1.0, flip=1, mood="smile", lh=(-50, -90), rh=(80, -120)):
    out = person(x, y, s, "#7aa85a", "#6a5a48", hat="cap", hat_col="#ecd890", hair="#8a6a4a", mood=mood, lh=lh, rh=rh, flip=flip)
    return out + at(x, y, s, '<rect x="-40" y="-120" width="80" height="80" rx="10" fill="#fff" opacity=".9"/>', flip)

def ibrahim(x, y, s=1.0, flip=1, mood="open", lh=(-60, -100), rh=(60, -90)):
    out = person(x, y, s, "#4a8aa0", "#8a6a5a", hat=None, hair="#2a2a2a", mood=mood, lh=lh, rh=rh, flip=flip)
    return out + at(x, y, s, '<path d="M-34 -236 L-26 -280 H26 L34 -236 Z" fill="#d83a3a"/><rect x="-36" y="-242" width="72" height="12" rx="6" fill="#b82a2a"/><path d="M0 -280 v-16" stroke="#222" stroke-width="5"/><circle cx="0" cy="-300" r="6" fill="#222"/>', flip)

def thought(x, y, w, h, tail):
    return bubble(x, y, w, h, tail)

def tiny_fig(x, y, s, col, **k): return person(x, y, s, col, **k)

# ------------------------------------------------------------------------------------------------------------------------------- picture registry
OUT = "art"; os.makedirs(OUT, exist_ok=True)
REG = {}
def art(name, alt, focus, fx=None):
    def deco(fn): REG[name] = (fn, alt, focus, fx); return fn
    return deco

def coast(r, horizon=430, sea_h=170, sunx=1380, night=False, cloudy=True):
    """sky, sun, far mountains and the sea like a calm blue wall"""
    b = sun(sunx, 140, 70) if not night else moon(sunx, 150, 66) + stars(r, 40, 330)
    if cloudy and not night: b += cloud(260, 150, 1.2) + cloud(820, 100, .9)
    b += mountains(horizon - 10, night) + sea_band(horizon, horizon + sea_h, night=night)
    return b

def trio_walk(x, y, s=1.0):
    """Arto in front, Sergey with the rolled carpet and the cage, Grandfather with the organ: walking right"""
    b = poodle(x, y + 10, .85 * s, 1, "pant")
    b += sergey(x + 310 * s, y, .66 * s, 1, "smile", lh=(-50, -90), rh=(70, -60))
    b += f'<g transform="translate({x+270*s} {y-150*s}) rotate(-70) scale({s})"><rect x="-8" y="-60" width="34" height="120" rx="14" fill="#c8483a"/><path d="M-4 -40 H22 M-4 -10 H22 M-4 20 H22" stroke="#ffd36b" stroke-width="4"/></g>'
    b += bird_cage(x + 395 * s, y - 55 * s, 1.0 * s)
    b += grandpa(x + 640 * s, y + 10, .82 * s, 1, "smile")
    return b

