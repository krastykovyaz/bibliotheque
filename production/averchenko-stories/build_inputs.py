#!/usr/bin/env python3
"""Writes the English voice script (speakers per paragraph below; quoted speech goes to the character, everything else and the
first-person "I" to the narrator) and the Gemini voice table. Run from the book folder. translation_en.json is not changed."""
import json, re

T = json.load(open("translation_en.json", encoding="utf-8"))
B = json.load(open("book.json", encoding="utf-8"))


def n(s):
    out = []
    for x in s.split():
        a, _, b = x.partition("-")
        out += range(int(a), int(b or a) + 1)
    return out


WHO = {
    "I": {"FATHER": "3 9 11 14 30 32 36 38 99", "DOCTOR": "17 19", "MOTHER": "34", "MAN": "45 48 51 53 57 61", "CLERK": "63", "DRIVER": "74 76"},
    "II": {"TSATSKIN": "4 7 9 11 13 15 17 19 21 23 25 27 29 31 33 38 41 45 49 52"},
    "III": {"POET": "1 4 6 8 10 12 15 17 19 21 24 26 28", "MAID": "40", "PORTER": "49", "WIFE": "45 54 56 63", "BOY": "60"},
    "IV": {"USATOV": "6 8 10 16 19 22 24 26 28 30 32 34 36 41 43 45 48 50 53 55 58 61 63 66 68 72 74 76 78 80 82 87 90 92 94", "WIFE": "39 42", "OLD_WOMAN": "91 93"},
    "V": {"PROV": "4 8 15 18 20 22 29 32 34 36 39 51 55 61 64 66", "NARYMSKY": "6 10 17 19 21 31 33 35 37 40 50 52 62"},
    "VI": {"IVANOV": "3 5 7 9 11 13 16 18 21 26 28 38 41 44 47 50 52 58", "WIFE": "2 4 6 8 10 12 15 17 19 22 27 30 32 37 54 57", "FATHER_IN_LAW": "31 33 60", "INSPECTOR": "36 40 43 45 48 51 63"},
    "VII": {"LYAZGOV": "5 17 33 42 47 50 52 93", "SERAFIMA": "4 6 12 15 18 22 24 27 30 36 38 41 44 53 55 57 59 63 65 68 71 73 76 79 81 84 89 91", "STUDENT": "10 13 20 23 26 28", "BLUKHIN": "32 34 37 39", "PLAYWRIGHT": "46 48 51 54 56 58 61 64"},
    "VIII": {"WRITER": "4 6 9 11 13 15 17 19 21 24 27 29 31", "PUBLISHER": "3 5 8 12 14 16 18 20 22 25 28 30", "PRINCE": "36", "MAIDEN": "37"},
    "IX": {"INSPECTOR": "3 7 10 12 15 19 21 24 26 28 30 32 34 36 38 41 43 45 47 49 51 55 57 62 64 67 71", "CITIZENS": "5", "DYMBA": "9 11 13", "PALTSYN": "18 20",
           "ZAKHARYCH": "25 27", "EXCELLENCY": "31 33 35 37 39 42 44 46 48 53 56 59 63 66", "NIKIFOROV": "70"},
    "X": {"ARTIST": "9 11 15 17 20 22 24 26 28 30 32 34 38 40 43 45 47 49 51 53 55 57 59 63 65 67 69 74 77 79 81 83 85 89 91 93 95 97 98 100 102 107 109 111", "SECOND_ARTIST": "108 110"},
    "XI": {"MISHKA": "2 6 11 12 16 17 19 20 32 35 38 42 49 51 53 58 66 68 74 76 80 83 85 87 90", "MOTHER": "8 81 84 88", "STREET": "15", "AUNT": "27 30 33 39 47 55 59 64 69 71 73", "OFFICER": "28 31 34 40 46 48 50 52 54 56 60 62 65 70 72 75"},
    "XII": {"PANTELEY": "1 2 3 4 5 6 8"},
    "XIII": {"KERENSKY": "17"},
    "XIV": {"GIRL": "1 3 5 7 9 11 14 16 20 26 28 30 32 34 36 38 41 45 47 48 49"},
}
rows = []


def add(part, par, who, text):
    text = text.strip()
    if not re.search(r"\w", text):
        if rows and rows[-1]["part"] == part and rows[-1]["paragraph"] == par:
            rows[-1]["text"] += " " + text
        return
    rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": who, "text": text})


for part in B["parts"]:
    who = {i: s for s, v in WHO[part].items() for i in n(v)}
    add(part, 0, "NARRATOR", B["names"][part] + ".")
    for i, t in enumerate(T[part], 1):
        if t.startswith("§ "):
            continue
        s = who.get(i, "NARRATOR")
        if s == "NARRATOR" or "“" not in t:
            add(part, i, s if t.startswith("“") else "NARRATOR", t)
            continue
        for piece in re.split(r"(“[^”]*”?)", t):
            if piece:
                add(part, i, s if piece.startswith("“") else "NARRATOR", piece)

json.dump(rows, open("Averchenko_Stories_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
VOICES = ["Sulafat", "Puck", "Charon", "Kore", "Fenrir", "Leda", "Orus", "Aoede", "Zephyr", "Algieba", "Iapetus", "Umbriel", "Despina", "Alnilam", "Achird", "Rasalgethi", "Algenib", "Schedar"]
speakers = ["NARRATOR"] + sorted({r["speaker"] for r in rows} - {"NARRATOR"})
female = {"MOTHER": "Kore", "WIFE": "Despina", "MAID": "Leda", "OLD_WOMAN": "Aoede", "SERAFIMA": "Kore", "AUNT": "Despina", "GIRL": "Leda", "MAIDEN": "Aoede", "BOY": "Zephyr", "MISHKA": "Zephyr"}
males = [v for v in VOICES if v not in {"Sulafat", "Kore", "Despina", "Leda", "Aoede", "Zephyr"}]
table, k = {}, 0
for s in speakers:
    if s == "NARRATOR":
        v = "Sulafat"
    elif s in female:
        v = female[s]
    else:
        v, k = males[k % len(males)], k + 1
    table[s] = {"voice": v, "style": ""}
json.dump(table, open("voices_gemini_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
assert re.sub(r"\s", "", "".join(r["text"] for r in rows if r["paragraph"])) == re.sub(r"\s", "", "".join(t for p in B["parts"] for t in T[p] if not t.startswith("§ ")))
print(len(rows), "rows,", sum(len(r["text"].split()) for r in rows), "words;", len(table), "speakers")
