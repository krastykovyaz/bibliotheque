import sys, random
sys.path.insert(0, "../poor-folk")
import make_art as _pf
svg, sky, GOLD, PAPER = _pf.svg, _pf.sky, _pf.GOLD, _pf.PAPER
def birch(x, y, h, r):
    s = f'<rect x="{x-14}" y="{y-h}" width="28" height="{h}" fill="#efe9dc"/>' + "".join(f'<rect x="{x-14}" y="{y-h+k*90}" width="{r.randint(12,28)}" height="8" fill="#2a2420"/>' for k in range(1, h//90))
    for k in range(7):
        s += f'<ellipse cx="{x+r.randint(-150,150)}" cy="{y-h+r.randint(-60,200)}" rx="{r.randint(90,150)}" ry="{r.randint(60,100)}" fill="{r.choice(["#6f9a48","#86ad55","#5b8540"])}" opacity=".92"/>'
    return s
def cover(ru=False):
    r = random.Random(3); d, b = sky("#f6c97a", "#fbe9bf", 3000, 3000)
    b += '<circle cx="2250" cy="1250" r="260" fill="#fff3cf" opacity=".9"/>'
    b += '<rect y="2200" width="3000" height="800" fill="#7fa24f"/><path d="M0 2230 Q800 2130 1600 2210 T3000 2200 L3000 2400 L0 2400Z" fill="#6c9042"/>'
    b += '<path d="M1300 3000 L1700 3000 L1560 2220 L1440 2220Z" fill="#d9c08a"/>'
    b += '<rect x="900" y="1650" width="1200" height="600" fill="#e7c88a"/><polygon points="860,1650 1500,1330 2140,1650" fill="#a85d44"/>'
    b += "".join(f'<rect x="{x}" y="1760" width="110" height="170" fill="#4d6b8c"/><rect x="{x}" y="1760" width="110" height="170" fill="none" stroke="#fff" stroke-width="8"/>' for x in (1000, 1250, 1640, 1890))
    b += '<rect x="1430" y="1960" width="140" height="290" fill="#6a4a38"/>' + "".join(f'<rect x="{x}" y="1780" width="{w}" height="470" fill="#efe6d0"/>' for x, w in ((1120, 20),(1370, 16)) if False)
    b += "".join(birch(x, 2400 + (x % 70), 1100 + r.randint(0, 250), r) for x in (180, 520, 2450, 2800))
    b += '<g transform="translate(1100 2780) scale(4.2)"><path d="M-22 -30 L-18 -100 Q0 -108 18 -100 L22 -30Z" fill="#2f4f7a"/><circle cx="0" cy="-116" r="14" fill="#e3bf98"/><path d="M-14 -124 Q0 -140 14 -124Z" fill="#7a5436"/><rect x="-14" y="-30" width="10" height="30" fill="#2a2420"/><rect x="4" y="-30" width="10" height="30" fill="#2a2420"/></g>'
    b += '<g transform="translate(1900 2780) scale(4.8)"><path d="M-26 -34 L-20 -112 Q0 -124 20 -112 L28 -34Z" fill="#2c4a8a"/><circle cx="0" cy="-130" r="14" fill="#e3bf98"/><rect x="-16" y="-148" width="32" height="12" fill="#b3342a"/><rect x="-17" y="-34" width="13" height="34" fill="#2a2420"/><rect x="4" y="-34" width="13" height="34" fill="#2a2420"/></g>'
    T = ("ЛЕВ ТОЛСТОЙ", "Детство") if ru else ("LEO TOLSTOY", "Childhood")
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#6b3a1e">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{300 if ru else 300}" fill="#2a2a4a">{T[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="8" fill="#9c4a2e"/><rect x="1330" y="950" width="340" height="5" fill="#9c4a2e"/>')
    return svg(b, d, 3000, 3000)
if __name__ == "__main__":
    open("art/cover.svg", "w", encoding="utf-8").write(cover()); open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
