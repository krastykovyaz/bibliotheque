#!/usr/bin/env python3
"""Covers for «Юность» / Youth, in the style of the Childhood cover. Run from the book folder."""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf
svg, sky = _pf.svg, _pf.sky


def church(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-150" width="140" height="150" fill="#f4ead6"/><rect x="-28" y="-230" width="56" height="80" fill="#efe2c8"/>'
            '<path d="M-38 -230 Q-50 -280 0 -310 Q50 -280 38 -230Z" fill="#e0b040"/><rect x="-3" y="-345" width="6" height="40" fill="#e0b040"/><rect x="-14" y="-335" width="28" height="5" fill="#e0b040"/>'
            '<rect x="96" y="-270" width="46" height="270" fill="#f4ead6"/><path d="M90 -270 L119 -350 L148 -270Z" fill="#5a7a6a"/></g>')


def tree(x, y, r, c):
    return f'<rect x="{x-18}" y="{y-r*1.4}" width="36" height="{r*1.4}" fill="#5a3a28"/><circle cx="{x}" cy="{y-r*1.8}" r="{r}" fill="{c}"/><circle cx="{x-r*.7}" cy="{y-r*1.3}" r="{r*.65}" fill="{c}"/><circle cx="{x+r*.7}" cy="{y-r*1.3}" r="{r*.65}" fill="{c}"/>'


def cover(ru=False):
    r = random.Random(7); d, b = sky("#9fc8e6", "#fbe9bf", 3000, 3000)
    b += '<circle cx="2300" cy="1220" r="220" fill="#fff6d4" opacity=".9"/>'
    b += '<rect y="1900" width="3000" height="1100" fill="#a9c08a"/>'
    b += "".join(f'<rect x="{x}" y="{1900-h}" width="{w}" height="{h}" fill="{r.choice(["#d9a57a","#e7c88a","#c98a6a","#d8d0bc"])}"/><polygon points="{x-10},{1900-h} {x+w/2},{1830-h} {x+w+10},{1900-h}" fill="#7a5a4a"/>'
                 for x, w, h in ((r.randint(0, 2900), r.randint(100, 190), r.randint(60, 130)) for _ in range(26)))
    b += church(700, 1900, 1.3) + church(2150, 1900, 1.0) + church(1650, 1880, .7)
    b += '<path d="M0 1960 Q900 1900 1600 2010 T3000 1990 L3000 2070 Q2200 2040 1600 2090 T0 2050Z" fill="#8fb8d8"/>'
    b += '<path d="M0 2380 Q800 2160 1650 2380 T3000 2320 L3000 3000 L0 3000Z" fill="#6c9a46"/>'
    b += tree(330, 2620, 260, "#5b8a3c") + tree(2750, 2560, 230, "#6f9a48")
    b += "".join(f'<circle cx="{r.randint(0,3000)}" cy="{r.randint(2500,2980)}" r="{r.randint(7,13)}" fill="{r.choice(["#fff3cf","#f2d35a","#ffffff"])}"/>' for _ in range(220))
    # the student: dark blue coat with gilt buttons, light brown hair, a book under his arm
    g = '<g transform="translate(1500 2860) scale(4.9)">'
    g += '<rect x="-18" y="-62" width="15" height="62" fill="#23232c"/><rect x="3" y="-62" width="15" height="62" fill="#23232c"/><rect x="-21" y="-7" width="19" height="7" fill="#14100e"/><rect x="2" y="-7" width="19" height="7" fill="#14100e"/>'
    g += '<path d="M-22 -124 Q0 -134 22 -124 L30 -46 L4 -44 L0 -60 L-4 -44 L-30 -46Z" fill="#24396a"/>'
    g += '<path d="M-22 -120 L-32 -68 L-23 -66 L-14 -108Z M22 -120 L32 -68 L23 -66 L14 -108Z" fill="#2c4478"/><circle cx="-28" cy="-64" r="6" fill="#e3bf98"/><circle cx="28" cy="-64" r="6" fill="#e3bf98"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#e0b040"/>' for x in (-7, 7) for y in (-108, -93, -78))
    g += '<rect x="-9" y="-132" width="18" height="10" fill="#c33a2e" opacity="0"/><path d="M-10 -126 L0 -118 L10 -126 L8 -132 L-8 -132Z" fill="#f2ecdc"/>'
    g += '<circle cx="0" cy="-146" r="17" fill="#e8c4a0"/><path d="M-18 -148 Q-18 -169 1 -169 Q19 -168 18 -147 Q10 -160 -2 -155 Q-12 -152 -18 -148Z" fill="#9a7040"/>'
    g += '<g transform="rotate(-8 30 -82)"><rect x="17" y="-96" width="26" height="34" fill="#8a2f2a"/><rect x="20" y="-93" width="20" height="3" fill="#e0b040"/></g></g>'
    b += g
    T = ("ЛЕВ ТОЛСТОЙ", "Юность") if ru else ("LEO TOLSTOY", "Youth")
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#6b3a1e">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="330" fill="#2a2a4a">{T[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="8" fill="#9c4a2e"/><rect x="1330" y="950" width="340" height="5" fill="#9c4a2e"/>')
    return svg(b, d, 3000, 3000)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    open("art/cover.svg", "w", encoding="utf-8").write(cover()); open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
