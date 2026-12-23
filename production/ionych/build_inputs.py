#!/usr/bin/env python3
"""translation_en.json from Constance Garnett's "Ionitch" (raw/pg13415.txt, Project Gutenberg #13415), one English paragraph for each Russian one.
The words are Garnett's; only the layout follows the Russian: paragraphs are joined or split where hers differ, typewriter dashes and quotes are
made typographic, one sentence she leaves out is added, and the initials of the letter are set right."""
import json, re

lines = open("raw/pg13415.txt", encoding="utf-8").read().replace("\r", "").split("\n")
a = next(i for i, l in enumerate(lines) if i > 200 and l.strip() == "IONITCH")
b = next(i for i, l in enumerate(lines) if i > a and l.strip() == "THE HEAD OF THE FAMILY")
E = [" ".join(p.split()) for p in re.split(r"\n\s*\n", "\n".join(lines[a:b])) if p.strip()]
assert len(E) == 172, len(E)


def cut(i, at):
    k = E[i].index(at)
    return E[i][:k].strip(), E[i][k:].strip()


def r(x, y):
    return [E[i] for i in range(x, y + 1)]


def join(*ids):
    return " ".join(E[i] for i in ids)


added = "“Off you go! Good-bye, if you please!”"   # ours: «Трогай! Прощайте пожалуйста!», III, is missing in Garnett
assert E[89].endswith("lies all right,\" said Ivan Petrovitch as he put his daughter into the carriage.")
T = {
    "I": r(2, 10) + [join(11, 12)] + r(13, 36) + list(cut(37, '"Unhappy')) + r(38, 43),
    "II": r(45, 65) + [join(66, 67)] + r(68, 70) + [join(71, 72), E[73], E[74], *cut(75, '"Och!')],
    "III": r(77, 88) + [E[89] + " " + added] + r(90, 106),
    "IV": list(cut(108, "Startsev used to visit")) + r(110, 121) + [join(122, 123)] + r(124, 149) + r(151, 154),
    "V": r(156, 171),
}
T["IV"][1] = T["IV"][1] + " " + E[109]
assert T["I"][0].startswith("WHEN ")


def typo(s):
    s = s.replace("----", "——").replace("--", "—").replace("_", "")
    s = re.sub(r'(^|[\s(\[—])"(?=[^\s])', "\\1“", s)
    s = re.sub(r"(^|[\s(\[“—])'(?=[^\s])", "\\1‘", s)
    return s.replace('"', "”").replace("'", "’")


T = {k: [typo(p) for p in v] for k, v in T.items()}
n = sum(p.count("Your E. I.") for p in T["IV"]); assert n == 1
T["IV"] = [p.replace("Your E. I.", "Your E. T.") for p in T["IV"]]

source = json.load(open("source_clean.json", encoding="utf-8"))
with open("raw/aligned.txt", "w", encoding="utf-8") as f:
    for x in source:
        k = x["part"]
        assert len(x["paragraphs"]) == len(T[k]), (k, len(x["paragraphs"]), len(T[k]))
        for i, (ru, en) in enumerate(zip(x["paragraphs"], T[k]), 1):
            p, q = len(ru.split()), len(en.split())
            f.write(f"{k}.{i} [{p}/{q}]\n  {ru[:60]} … {ru[-40:]}\n  {en[:70]} … {en[-50:]}\n")
            if p > 6 and not 0.95 <= q / p <= 1.75:
                print("CHECK length", k, i, p, q, ru[:60], "|", en[:60])
# nothing of Garnett's text lost but the headings and the row of asterisks
L = lambda s: re.sub(r"[^A-Za-z]", "", s)
want = L("".join(E[i] for i in range(2, 172) if i not in (44, 76, 107, 150, 155)))
got = L("".join(p for v in T.values() for p in v)).replace(L(added), "").replace("YourET", "YourEI")
assert want == got, (len(want), len(got))
T["I"][0] = "When " + T["I"][0][5:]     # the small capitals of the printed opening
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(v) for v in T.values()], sum(len(p.split()) for v in T.values() for p in v), "words")
