"""The covers of Hadji Murat (3000x3000): a mountain pass at dusk, the horseman in a black burka against the snow peaks, and the thorny thistle in the foreground."""
import artlib
from artlib import *
from hmlib import *


def thistle(x, y, s=1.0):
    b = path("M0 0 C-6 -90 6 -170 0 -250", "none", "#2c4a2a", 9)
    for k, (dx, dy, ang) in enumerate([(-60, -60, -30), (64, -100, 28), (-52, -150, -24), (50, -190, 22)]):
        b += path(f"M0 {dy+30} Q{dx*.5:.0f} {dy-10} {dx} {dy-30}", "none", "#2c4a2a", 7) + path(f"M{dx} {dy-30} l{-8 if dx<0 else 8} -14 l{14 if dx<0 else -14} 6", "none", "#2c4a2a", 4)
    b += circ(0, -262, 34, "#8a2a62") + "".join(line(0, -262, 44 * math.cos(a), -262 + 44 * math.sin(a), "#c05a9a", 5) for a in [k * .6 for k in range(11)])
    return g(b, x, y, s)


def cover(lang="en"):
    S_ = 3000
    inner = vgrad(0, 0, 1600, 1100, "#1a2038", "#4a4a7a", "#e0a070")
    inner += "".join(circ((k * 211) % 1600, 40 + (k * 97) % 520, 1.6 + (k % 3) * .6, "#f4ecd8", op(".8")) for k in range(70))
    inner += circ(1450, 470, 56, "#f2e8d0") + glow(1450, 470, 300, "#f0e0c0", .3)
    for k, (col, base, amp) in enumerate([("#6a6a96", 860, 260), ("#4c4c78", 960, 230), ("#30305a", 1040, 180)]):
        r = R(40 + k)
        pts, x = [], -80
        while x < 1700:
            pts.append((x, base - r.uniform(.4, 1) * amp)); x += r.uniform(120, 240)
        inner += path(f"M-100 1600 L{pts[0][0]} {pts[0][1]:.0f} " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts[1:]) + " L1700 1600 Z", col)
        if k < 2:
            for px, py in pts:
                if py < base - amp * .7:
                    inner += path(f"M{px-48:.0f} {py+44:.0f} L{px:.0f} {py:.0f} L{px+48:.0f} {py+46:.0f} L{px+22:.0f} {py+36:.0f} L{px+4:.0f} {py+52:.0f} L{px-14:.0f} {py+36:.0f} Z", "#eef1f5", e=op(".9"))
    inner += rect(0, 1040, 1600, 560, "#14142a") + vgrad(0, 1040, 1600, 560, "#262640", "#0a0a18")
    inner += mist(1060, 90, .25, 9)
    inner += g(rider(0, 0, 1, 1, hadji, "#1c1412", hatcol="#6a6560"), 760, 1250, 1.5, 1)
    inner += glow(760, 1000, 380, "#ffb070", .12)
    inner += thistle(210, 1560, 1.9) + thistle(1380, 1580, 1.6) + tufts(5, 1380, 1560, 22, "#2a3a26", 1600)
    b = g(inner, 0, 0, S_ / 1600, 1)
    b += rect(0, 0, S_, S_, "none", e='stroke="#c79a4a" stroke-width="6" opacity=".6"')
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Хаджи-", 420), ("Мурат", 420)], "ПОВЕСТЬ · 1904"
    else:
        a, t, sub = "LEO TOLSTOY", [("Hadji", 460), ("Murat", 460)], "A NOVELLA · 1904"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="104" letter-spacing="34" fill="{GOLD}">{a}</text>'
    y = 600
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 6
    txt += f'<rect x="1270" y="2700" width="460" height="6" fill="{GOLD}"/><text x="1500" y="2830" font-size="76" letter-spacing="14" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S_, S_, False)
