"""The covers of "Krylov's Fables for Children" (3000x3000, English and Russian)."""
from krylov_kit import *
import krylov_kit as K


def cover(ru=False):
    r = R(7)
    b = sparkles(r, 40, 0, 3000, 40, 1400, "#fff6c0", 40) + glow(2480, 540, 900, .5) + U.sun_face(2500, 520, 150)
    b += f'<path d="M0 2060 Q700 1920 1400 2030 T3000 1980 V3000 H0 Z" fill="#a8d878"/><path d="M0 2420 Q900 2300 1700 2420 T3000 2360 V3000 H0 Z" fill="#8cc868"/>'
    b += tree(260, 2150, 900, "#58b36a") + cloud(600, 1020, 3, "#fff") + cloud(2300, 1160, 2.6, "#fff")
    b += U.pine(2640, 2120, 1500, "#3f9a5e") + crow(2660, 1400, 3.4, -1) + cheese(2560, 1250, 3.4)
    b += fox(2050, 2840, 4.2, -1, "smile") + monkey(520, 2780, 3.6, 1, "smile") + glasses(566, 2236, 2.0, 0) + bear(1450, 2860, 3.4, 1) + donkey(1000, 2940, 2.6, 1) + lamb(2560, 2920, 3.0, -1)
    b += U.butterfly(1500, 1500, 3.0) + flowers(r, 60, 0, 3000, 2500, 2980)
    T = ("ИВАН КРЫЛОВ", "Басни", "для детей", 330) if ru else ("IVAN KRYLOV", "Fables", "for Children", 330)
    b += (f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="110" letter-spacing="26" fill="#7a4a2a">{T[0]}</text>'
          f'<text x="1500" y="640" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]}" fill="#c0642a">{T[1]}</text>'
          f'<text x="1500" y="{640 + T[3]*.95:.0f}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]*(.66 if ru else .8):.0f}" fill="#c0642a">{T[2]}</text>'
          f'<rect x="1200" y="{640 + T[3]*.95 + 80:.0f}" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#bfe4f6", "#fff2d6", 3000, 3000)
