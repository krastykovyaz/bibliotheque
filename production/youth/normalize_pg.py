#!/usr/bin/env python3
"""Hogarth's spellings of names brought in line with Childhood on this shelf, and the printer's capitals at chapter openings undone.
Writes raw/pg/chNN.txt (the draft the alignment was made from)."""
import re, json
MAP = [("Woloda", "Volodya"), ("Dimitri", "Dmitri"), ("Nechludoff", "Nekhlyudov"), ("Ivanitch", "Ivanych"), ("Ivanovitch", "Ivanovich"), ("Dubkoff", "Dubkov"),
       ("Lubotshka", "Lyubochka"), ("Jakoff", "Yakov"), ("Nicola", "Nikolai"), ("Sonetchka", "Sonechka"), ("St. Jerome", "St.-Jérôme"), ("Iwin", "Ivin"),
       ("Kornakoff", "Kornakov"), ("Zuchin", "Zukhin"), ("Semenoff", "Semyonov"), ("Operoff", "Operov"), ("Kolpikoff", "Kolpikov"), ("Petrovskoe", "Petrovskoye"),
       ("Ilinka", "Ilenka"), ("Avdotia", "Avdotya")]
d = json.load(open("raw/pg/clean.json", encoding="utf-8"))
for c in d:
    out = []
    for k, p in enumerate(c["paras"]):
        for a, b in MAP:
            p = re.sub(r"\b" + re.escape(a) + r"(?![a-z])", b, p)
        if k == 0:
            p = re.sub(r"^([“‘]?)([A-Z]{2,})\b", lambda m: m.group(1) + m.group(2).capitalize(), p)
        out.append(p)
    c["paras"] = out
    open(f"raw/pg/ch{c['num']:02d}.txt", "w", encoding="utf-8").write("".join(f"[{j}] {p}\n\n" for j, p in enumerate(out)))
