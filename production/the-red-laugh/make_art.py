#!/usr/bin/env python3
"""The illustrations of The Red Laugh: art/*.svg (1600x900) and the two covers (3000x3000). Symbolic, not graphic: the red sun, the sky, silhouettes,
rooms, the red laugh (a thin red crescent). Run in this folder, then render.py. Pictures live in pics1.py (fragments I-V), pics2.py (VI-XIII),
pics3.py (XIV-XIX); redlib.py has the drawing helpers."""
import os, sys
from redlib import *
import pics1
try:
    import pics2
except ImportError:
    pass
try:
    import pics3
except ImportError:
    pass


def cover(title_lines, author, sub, fs):
    """3000x3000: the red sun with the red laugh across it over a field of silhouettes."""
    b = vgrad(0, 0, 3000, 3000, "#12060d", "#5a1214")
    b += glow(1500, 1560, 1500, "#ff4a2a", .5) + circ(1500, 1560, 620, "#f2512c") + circ(1500, 1560, 450, "#ffb25a", op(.55)) + circ(1500, 1560, 820, "#f2512c", op(.14)) + circ(1500, 1560, 1000, "#f2512c", op(.07))
    b += place(path("M-1060 0 Q0 520 1060 0 Q0 190 -1060 0 Z", "#a8140f") + glow(0, 120, 900, "#ff3a2a", .3), 1500, 1500)
    b += hills_c()
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for i, t in enumerate(title_lines):
        txt += f'<text x="1500" y="{645 + i*(fs+10)}" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2480, 460, 6, GOLD) + rect(1370, 2510, 260, 3, GOLD)
    for i, t in enumerate(sub):
        txt += f'<text x="1500" y="{2660 + i*130}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{t}</text>'
    return svg(b + txt + "</g>", 3000, 3000, vignette=False)


def hills_c():
    b = path("M0 2120 Q700 2020 1500 2100 T3000 2080 L3000 3000 L0 3000 Z", "#16070c")
    b += "".join(place(soldier(0, 0, 1.0, "#0a0407", rifle=True, head_down=True), 160 + i * 150 + (i % 3) * 20, 2290 + (i % 2) * 90, 1.9 + (i % 2) * .4) for i in range(19))
    return b + path("M0 2700 Q1500 2600 3000 2700 L3000 3000 L0 3000 Z", "#07030a", op(.8))


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in P.items():
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    open("art/cover.svg", "w", encoding="utf-8").write(cover(["The Red", "Laugh"], "LEONID ANDREYEV", ["FRAGMENTS OF A FOUND MANUSCRIPT", "FOR ADULT READERS · 1904"], 340))
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(["Красный", "смех"], "ЛЕОНИД АНДРЕЕВ", ["ОТРЫВКИ ИЗ НАЙДЕННОЙ РУКОПИСИ", "ДЛЯ ВЗРОСЛЫХ ЧИТАТЕЛЕЙ · 1904"], 340))
    print(len(P), "pictures + 2 covers")
