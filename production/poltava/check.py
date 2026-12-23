"""Stanza-by-stanza line counts of our English against the Russian."""
from russian import songs
FILES = {"*": "0_dedication", "I": "1_song", "II": "2_song", "III": "3_song"}
for p, bl in songs().items():
    ru = [v for k, v in bl if k == "v"]
    en = [b.split("\n") for b in open(f"translation_{FILES[p]}.txt", encoding="utf-8").read().strip().split("\n\n")]
    print(p, len(ru), "stanzas,", sum(map(len, ru)), "lines; EN", len(en), sum(map(len, en)))
    for i, (a, b) in enumerate(zip(ru, en)):
        if len(a) != len(b):
            print("  stanza", i, len(a), len(b), "|", a[0][1], "...", a[-1][1], "|", b[0])
            break
