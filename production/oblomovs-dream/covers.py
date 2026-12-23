"""The two covers (3000x3000): the same picture, the Russian one with the Russian title and author drawn on it."""
from artreg import *

def scene():
    b = sky("dawn") + sun(1150, 380, 90, halo=.8) + clouds(2, 6, 60, 300, "#fff4de", .75, 1.2)
    b += rolling(470, 26, "#cfd6a2", 3) + rolling(520, 30, "#b4c76e", 4) + river(590, 650, bend=30)
    b += "".join(birch(x, 580, .55, seed=i) for i, x in enumerate((1180, 1240, 1300))) + hamlet(1000, 600, .3, 3, 2) + church(1450, 600, .5)
    b += g(manor(0, 0, 1.05), 120, 640, 1.0) + rolling(640, 18, "#98b255", 5) + meadow(680, "#a9c05f", "#6f8a40", 6)
    b += willow(1500, 800, 1.2) + birch(60, 800, 1.3, seed=7) + bush(1000, 820, 1.2, berries="#d9576a", seed=3)
    b += boy(780, 860, 1.5, shirt="#5b8fb9", arms="up") + glow(780, 700, 320, "#fff1b8", .35)
    b += "".join(circ(240 + i * 110, 760 + (i % 3) * 36, 3.5, "#fff6c8", op(.8)) for i in range(14))
    return b

def cover(title_lines, author, sub, fs):
    k = 3000 / 1600
    top = 3000 - 900 * k - 250
    b = vgrad(0, 0, 3000, top + 2, "#f3c07e", "#fde9b8") + g(scene(), 0, top, k) + vgrad(0, 2750, 3000, 250, "#566a30", "#3a4a22")
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="250" font-size="96" letter-spacing="30" fill="#8a5a1a">{author}</text>'
    for i, t in enumerate(title_lines):
        txt += f'<text x="1500" y="{640 + i*(fs+30)}" font-size="{fs}" font-weight="700" fill="#4a2a1a">{t}</text>'
    txt += rect(1270, 2805, 460, 6, GOLD) + rect(1370, 2830, 260, 3, GOLD)
    for i, t in enumerate(sub):
        txt += f'<text x="1500" y="{2935 + i*120}" font-size="78" letter-spacing="14" fill="{CREAM}">{t}</text>'
    return S(b + txt + "</g>", 3000, 3000, vig=False)
