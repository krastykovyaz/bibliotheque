"""Covers (3000x3000) of The Eternal Husband: a white night in Petersburg, the man with the crape on his hat."""
from characters import *


def cover(lang="en"):
    S_ = 3000
    b = f'<rect width="{S_}" height="{S_}" fill="#14181c"/>' + vgrad(0, 0, S_, 2300, "#2a3a40", "#6f8a86", "#c9c3a0")
    r = R(77)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 900), r.uniform(2, 4), "#eef2e0", op(f"{r.uniform(.2, .6):.2f}")) for _ in range(40))
    b += glow(1500, 1500, 1400, "#e8e0b0", .25)
    # tall dark houses on both sides, a few lit windows
    for x0, w, h in ((0, 760, 2100), (2240, 760, 2250), (700, 300, 1500), (2000, 300, 1560)):
        b += rect(x0, 2400 - h, w, h + 700, "#1b2024") + "".join(rect(x0 + 60 + (i % 3) * (w // 3.4), 2400 - h + 120 + (i // 3) * 230, 90, 140, "#e9c474" if (i * 7) % 5 == 0 else "#2c353a") for i in range(int(h / 230) * 3))
    b += rect(0, 2380, S_, 640, "#1d2326") + vgrad(0, 2380, S_, 620, "#2c3438", "#0c1012")
    b += "".join(line(1500 + (x - 1500) * .5, 2380, x, S_, "#000", 6, op(.3)) for x in range(-600, 3600, 300))
    # lamp-post
    b += rect(2060, 1300, 26, 1100, "#0c0f10") + glow(2073, 1260, 520, "#ffd98a", .5) + circ(2073, 1260, 40, "#ffe9b0")
    # Velchaninov at a lit window, small
    b += rect(520, 1300, 380, 470, "#e7bf72") + glow(710, 1530, 520, "#ffc873", .3) + rect(700, 1300, 20, 470, "#1b2024") + rect(520, 1500, 380, 18, "#1b2024")
    b += g(velchaninov(0, 0, 1, 1), 650, 1770, 1.3)
    # Pavel Pavlovich in the foreground with the crape hat
    b += g(pavel(0, 0, 1, -1, hat=True, arm=[(14, 70), (-40, 40)]), 1700, 3150, 5.4)
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Вечный", 400), ("муж", 400)], "ПОВЕСТЬ · 1870"
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("The Eternal", 360), ("Husband", 360)], "A NOVELLA · 1870"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y-200}" width="460" height="6" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="{y-60}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S_, S_, False)
