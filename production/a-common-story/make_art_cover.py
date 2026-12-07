#!/usr/bin/env python3
"""Cover (EN and RU) for A Common Story: a Petersburg dusk, an Admiralty-like spire over the Neva, a young traveller on the quay with a bundle."""
import random, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf
svg, sky, stars, win, lamp, person = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp, _pf.person
PAPER, GOLD = _pf.PAPER, _pf.GOLD
os.makedirs("art", exist_ok=True)


def cover(ru=False):
    r = random.Random(12); d, b = sky("#171c3a", "#c98a6a", 3000, 3000)
    b += stars(r, 60, 3000, 900)
    b += '<rect y="2200" width="3000" height="800" fill="#1a1f33"/><rect y="2200" width="3000" height="40" fill="#e3c27a" opacity=".5"/>'
    # river reflections
    b += "".join(f'<rect x="{r.randint(100,2800)}" y="{r.randint(2300,2900)}" width="{r.randint(150,500)}" height="6" fill="#e3c27a" opacity=".25"/>' for _ in range(26))
    # far embankment: a row of facades, an Admiralty-like spire
    for x in range(0, 3000, 300):
        h = r.randint(160, 300)
        b += f'<rect x="{x}" y="{2200-h}" width="290" height="{h}" fill="#2a2f4e"/>' + "".join(f'<rect x="{x+30+j*80}" y="{2200-h+40+i*70}" width="34" height="46" fill="{GOLD if r.random()<.25 else "#3a4066"}"/>' for i in range(max(1, h//90)) for j in range(3))
    b += '<rect x="1380" y="1700" width="240" height="500" fill="#2a2f4e"/><rect x="1470" y="1560" width="60" height="160" fill="#2a2f4e"/><polygon points="1500,1260 1440,1580 1560,1580" fill="#e3c27a"/><circle cx="1500" cy="1700" r="80" fill="#2a2f4e"/>'
    # quay and figures
    b += '<rect y="2420" width="3000" height="580" fill="#0f1220"/><rect y="2410" width="3000" height="24" fill="#3a4066"/>'
    b += f'<g transform="translate(700 2600) scale(2.4)">' + person(0, 0, 1.0, "#07080f", bundle=True) + '</g>'
    b += f'<g transform="translate(2300 2600) scale(2.2)">' + person(0, 0, 1.0, "#07080f") + '</g>'
    b += lamp(1100, 2200, 360) + lamp(1900, 2200, 360)
    A, T = ("ИВАН ГОНЧАРОВ", ["Обыкновенная", "история"]) if ru else ("IVAN GONCHAROV", ["A Common", "Story"])
    fs = 270 if ru else 330
    b += f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{A}</text>'
    for i, line in enumerate(T):
        b += f'<text x="1500" y="{640 + i*(fs+10)}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="{PAPER}">{line}</text>'
    yy = 640 + (len(T)-1)*(fs+10) + 90
    b += f'<rect x="1200" y="{yy}" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="{yy+30}" width="340" height="5" fill="#e3c27a"/>'
    return svg(b, d, 3000, 3000)

for n, ru in (("cover", False), ("cover_ru", True)):
    open(f"art/{n}.svg", "w", encoding="utf-8").write(cover(ru)); print("wrote", n)
