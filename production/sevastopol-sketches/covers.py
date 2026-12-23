#!/usr/bin/env python3
"""Covers (3000x3000) of Sevastopol Sketches: dusk over the bay, the bastions in smoke, an officer and a sailor in the foreground."""
import artlib
from artlib import *
from sevlib import *


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0e1020"/>' + vgrad(0, 0, S, 2150, "#10142c", "#4a2e50", "#c0704e", "#f0b070")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1300), r.uniform(2, 4.5), "#f4e8d8", op(f"{r.uniform(.2, .8):.2f}")) for _ in range(70)) + glow(1900, 2080, 1100, "#ffd9a0", .55)
    b += g(hill(0, "#2a2438", 5, 60, 2000, 400) if False else "", 0, 0)
    b += path("M0 2080 C400 2040 900 2070 1400 2050 C1900 2030 2400 2070 3000 2040 L3000 3000 L0 3000 Z", "#1c1a2c")
    b += vgrad(0, 2120, S, 880, "#2c2c48", "#0e1020")
    b += g(ship(0, 0, 1.0, 1, "#14142a", True), 2250, 2200, 2.0) + g(ship(0, 0, 1.0, -1, "#14142a", True), 900, 2260, 1.5)
    b += "".join(g(smoke(k, 0, 0, 8, "#6a5a72", .55, 1.2), 300 + k * 520, 2160, 2.6) for k in (1, 2, 3, 4, 5)) + flashes(402, 6, 2000, 2200, "#ff9a40", 100, 2900, 2.2)
    b += g(path("M-200 300 L3200 300 L3200 400 L-200 400 Z", "none"), 0, 0)
    b += path("M0 2700 C700 2540 1400 2540 3000 2640 L3000 3000 L0 3000 Z", "#2e2418") + "".join(g(rect(-18, -44, 36, 44, "#8a7448", 6) + line(-18, -30, 18, -30, "#5a4a2c", 2), 40 + k * 118, 2620 + (k % 2) * 6, 3.0) for k in range(26))
    b += g(cannon(0, 0, 1.0, -1), 2300, 2960, 3.4) + g(P("mikh", 0, 0, 1.0, 1, coat="#5d5c50"), 760, 3000, 3.7) + g(P("sail", 0, 0, 1.0, -1), 1560, 3000, 3.5)
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Севастопольские", 250), ("рассказы", 300)], ["1855"]
    else:
        a, t, sub = "LEO TOLSTOY", [("Sevastopol", 330), ("Sketches", 330)], ["THREE STORIES OF THE SIEGE · 1855"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="110" letter-spacing="34" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="{78 if lang == "ru" else 64}" letter-spacing="12" fill="{CREAM}" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)
