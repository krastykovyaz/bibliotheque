"""The cover of "The Alyonushka Tales" (3000x3000): Alyonushka asleep under the moon, with the friends from her tales around the bed."""
from aly_kit import *

def cover(ru=False):
    r = R(100)
    b = sparkles(r, 70, 60, 2940, 470, 1900, "#fff6c0", 34) + moon(2560, 1500, 170) + path("M0 2420 Q800 2300 1600 2420 T3000 2380 V3000 H0 Z", "#8a6a8a") + path("M0 2640 Q900 2540 1700 2640 T3000 2600 V3000 H0 Z", "#7a5a7a")
    b += glow(1500, 2250, 1100, .8)
    b += bear(430, 2640, 2.0, 1, "smile") + turkey(2490, 2620, 2.5, -1) + cot(1500, 2670, 2.4, "sleep") + zzz(1180, 1700, 2.4, "#fff")
    b += mosquito(620, 1620, 2.6, 1, "smile", True) + fly(2180, 1700, 2.4, -1, bow=True) + sparrow(1640, 1760, 1.9) + canary(1980, 2020, 1.7, -1) + ladybird(1030, 2830, 1.1)
    b += hare(430, 2900, 2.9) + cat(2200, 2920, 2.7, -1, "#e8a050", "sleep") + hedgehog(2720, 2910, 2.3, -1) + milkpot(1560, 2920, 1.3) + porridgepan(1890, 2925, 1.2)
    b += "".join(flowerface(x, 3000, k, s) for x, k, s in ((90, "daisy", 1.6), (900, "bell", 1.3), (1290, "tulip", 1.3)))
    T = ("ДМИТРИЙ МАМИН-СИБИРЯК", "Алёнушкины", "сказки", 330) if ru else ("DMITRY MAMIN-SIBIRYAK", "The Alyonushka", "Tales", 310)
    b += (f'<text x="1500" y="340" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="22" fill="#ffe9c0">{T[0]}</text>'
          f'<text x="1500" y="790" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]}" fill="#ffd860">{T[1]}</text>'
          f'<text x="1500" y="{790 + T[3]*1.0:.0f}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]}" fill="#ffd860">{T[2]}</text>'
          f'<rect x="1200" y="{790 + T[3] + 100:.0f}" width="600" height="10" rx="5" fill="#ff9cb0"/>')
    return svg(b, "#2c3678", "#8a78b0", 3000, 3000)
