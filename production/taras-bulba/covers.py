"""The two covers (3000x3000): a Cossack rider and his two sons' riders as silhouettes against a red steppe sunset, crossed sabres, the title."""
import math
import artlib
from artlib import *
from tbart import horse, man, cossack, taras, sabres, banner, tufts


def cover(lang="en"):
    S = 3000
    b = rect(0, 0, S, S, "#1a0c0c") + vgrad(0, 0, S, 2150, "#1c1030", "#7a2438", "#e8803a", "#f6c068")
    r = R(77)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 900), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.2, .8):.2f}")) for _ in range(60))
    b += circ(1500, 1960, 330, "#ffe8a8") + glow(1500, 1960, 1300, "#ffb860", .45)
    b += path("M0 2080 C500 1990 1000 2060 1500 2020 C2000 1980 2500 2050 3000 1990 L3000 3000 L0 3000 Z", "#2a1418")
    b += path("M0 2300 C600 2220 1200 2290 1800 2240 C2300 2200 2700 2260 3000 2230 L3000 3000 L0 3000 Z", "#1a0c10") + tufts(5, 2350, 2950, 60, "#2e1a1c", S)
    # three riders in silhouette, Taras in the middle, large
    sil = "#12080c"
    b += g(horse(0, 0, 1, 1, sil) + man(6, -118, .82, 1, coat=sil, trousers=sil, hair=sil, style="kolpak", sit=True, shirt=sil), 1560, 2780, 3.6, 1)
    b += g(horse(0, 0, 1, 1, sil) + man(6, -118, .82, 1, coat=sil, trousers=sil, hair=sil, style="cossack", sit=True, shirt=sil), 620, 2760, 2.5, 1)
    b += g(horse(0, 0, 1, 1, sil) + man(6, -118, .82, 1, coat=sil, trousers=sil, hair=sil, style="cossack", sit=True, shirt=sil), 2330, 2760, 2.5, -1)
    b += banner(2800, 2650, 3.4, "#b02a2a") + banner(260, 2680, 3.0, "#2c4a8a")
    if lang == "ru":
        a, t, sub = "НИКОЛАЙ ГОГОЛЬ", [("Тарас", 380), ("Бульба", 380)], ["ПОВЕСТЬ · 1842"]
    else:
        a, t, sub = "NIKOLAI GOGOL", [("Taras", 380), ("Bulba", 380)], ["A TALE · 1842"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 600
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y-40}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 90 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)
