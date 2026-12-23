#!/usr/bin/env python3
"""The Storm: aligns Constance Garnett's English (Gutenberg #7991) with the Russian (ru.wikisource) paragraph for paragraph and writes
source_clean.json and translation_en.json. One paragraph = one speech ('NAME. text') or one stage direction ('(text)'); scene headings are
'§ ...' paragraphs; the first paragraph of each act is its setting. Russian words are not changed. Garnett's directions that stand inside a speech
where the Russian has them on their own line are moved out; directions she omits are supplied in OWN below (our translation)."""
import json, re, difflib, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import parse

R = parse.ru_final()
E = [[u for u in a if u["k"] != "H"] for a in parse.en_final()]

def find(a, sub):
    hits = [i for i, u in enumerate(E[a]) if sub in u["text"]]
    assert len(hits) == 1, (a + 1, sub, hits)
    return hits[0]

def D(t): return {"k": "D", "who": "", "text": t}

def tail(a, marker, ctx=None):
    """move the direction beginning at `marker` out of the end of its speech into its own paragraph"""
    i = find(a, ctx or marker); t = E[a][i]["text"]; j = t.rindex(marker)
    head, d = t[:j].rstrip(), t[j:].rstrip()
    if d.endswith(")."): d = d[:-2] + "."
    d = d.rstrip(")")
    if head.endswith("("): head = head[:-1].rstrip()
    elif head.count("(") > head.count(")"): head += ")"
    E[a][i]["text"] = head
    E[a].insert(i + 1, D(d))

i = find(0, "I seem to see her all the while"); t = E[0][i]["text"]; assert t.endswith("(Silence.)"), t
E[0][i]["text"] = t[:-len(" (Silence.)")]; E[0].insert(i + 1, D("Silence."))
i = find(1, "If I will not to live here"); t = E[1][i]["text"]; assert t.endswith("(Silence.)"); E[1][i]["text"] = t[:-len(" (Silence.)")]; E[1].insert(i + 1, D("Silence."))
tail(1, "Katerina looks sternly at him.")
tail(1, "They go out.") if False else None
i = find(1, "Well, now you can talk by yourselves"); E[1][i]["text"] = E[1][i]["text"].replace(" (They go out.)", ""); E[1].insert(i + 1, D("They go out."))
tail(1, "Katerina falls on his neck.")
tail(1, "Katerina bows down to his feet.")
tail(1, "Exeunt Mme. Kabanova and Varvara.")
tail(2, "Enter Dikoy.")
tail(2, "Glasha, folding her arms")
tail(2, "Enter Boris.", "If that isn't Boris Grigoritch coming")
tail(2, "Whistles.")
tail(2, "Varvara puts one arm round him")
tail(2, "Enter Kudriash and Varvara.")
tail(2, "Katerina hides her face")
tail(2, "Boris and Katerina go away")
# the guitar, the yawn and the whistle: Garnett runs them into one speech
def cut(a, start, pieces):
    i = find(a, start); E[a][i:i + 1] = pieces(E[a][i])
def S(who, text): return {"k": "S", "who": who, "text": text}
def guitar(u):
    h, rest = u["text"].split(" (Kudriash strikes")
    d, q = ("Kudriash strikes" + rest).split(" Varvara yawning) ")
    return [S(u["who"], h), D(d.replace("cords", "cords")), S("VARVARA", "(yawning) " + q)]
cut(2, "Kudriash strikes a few cords", guitar)
def whistle(u):
    h, rest = u["text"].split(" KUDRIASH (gives a whistle")
    return [S(u["who"], h), S("KUDRIASH", "(gives a whistle" + rest)]
cut(2, "KUDRIASH (gives a whistle", whistle)
tail(2, "Katerina hurries in, followed by Boris") if False else None
i = find(2, "Katerina hurries in, followed by Boris"); t = E[2][i]["text"]
E[2][i]["text"] = t.replace(", Katerina hurries in, followed by Boris)", ")").rstrip("."); E[2].insert(i + 1, D("Katerina hurries in, followed by Boris."))
def sings(u):
    h, rest = u["text"].split(" KUDRIASH (sings and plays guitar) ")
    return [S(u["who"], h), S("KUDRIASH", "(sings and plays guitar) " + rest)]
cut(2, "KUDRIASH (sings and plays guitar)", sings)
i = find(2, "When the sun has risen fair"); E[2].insert(i, D("Exeunt."))        # ours: the Russian «Уходят» before the last lines
tail(3, "Enter several persons of both sexes")
i = find(3, "Yes, let us go! it's more terrible here!"); tail(3, "Goes.")
tail(3, "Kabanov tries to embrace her")
tail(4, "Enter Glasha.")
tail(4, "Enter Boris.")
i = find(4, "At last I see you again"); t = E[4][i]["text"]; assert t.endswith("Silence.)"), t
E[4][i]["text"] = t[:-len(" Silence.)")] + ")"; E[4].insert(i + 1, D("Silence."))
tail(4, "All bow low.")
tail(1, "Kabanov goes out, after him")
i = find(3, "And every night the same"); E[3][i]["text"] = E[3][i]["text"].replace("(Sobs,)", "(Sobs.)")
# a sentence Garnett leaves out («Сбились с ног искамши»): our translation
i = find(4, "we can't find her anywhere"); E[4][i]["text"] += " We've run ourselves off our feet looking."
# directions Garnett omits altogether: our translation
i = find(2, "Very well, I'll come directly"); E[2].insert(i + 1, D("Kuligin goes out."))
E[4].append(D("The end."))

def keys(a): return parse.keys(a)

tail(2, "Enter Boris.", "Let my little children be asleep")
for a, end in ((0, "a few bushes."), (1, "house of the Kabanovs."), (3, "view beyond it."), (4, "Twilight.")):
    t = E[a][0]["text"]; j = t.index(end) + len(end); assert t[j:].strip(), (a, t)
    E[a][0:1] = [D(t[:j]), D(t[j:].strip())]
tail(4, "They go. The stage is empty")
i = find(0, "From the opposite side"); assert E[0][i]["text"].startswith("Exit. ")
E[0][i]["text"] = E[0][i]["text"][6:]; E[0][i - 1]["text"] += " (Exit.)"
i = find(2, "(Kudriash enters with a, guitar.)")
E[2][i]["text"] = E[2][i]["text"].replace(" (Kudriash enters with a, guitar.)", "")
E[2][i + 1]["text"] = "(Kudriash enters with a guitar.) " + E[2][i + 1]["text"]     # 'a, guitar' is a misprint in the Gutenberg file
# two bare directions Garnett leaves out («Ласкает его.», «Кланяется.»): our translation
i = find(1, "how I would cherish you, my dear one"); E[1][i]["text"] += " (Caresses him.)"
i = find(4, "she may not be tortured long"); E[4][i]["text"] += " (Bows.)"
RB = [[u for u in a if u["k"] != "H"] for a in R]      # the Russian without its scene headings

# a direction standing only in the English goes back inside the neighbouring speech (the Russian has it inline there)
for a in range(5):
    sm = difflib.SequenceMatcher(None, keys(RB[a]), keys(E[a]), autojunk=False)
    extra = [j for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == "insert" for j in range(j1, j2)]
    for j in reversed(extra):
        u = E[a][j]
        assert u["k"] == "D", (a + 1, u)
        if j >= 2 and E[a][j - 1]["k"] == "D" and E[a][j - 2]["k"] == "S" and E[a][j - 1]["text"] in ("Goes.", "Exit."):   # the exit belongs to the speech before
            E[a][j - 2]["text"] += f" ({E[a][j - 1]['text']})"; del E[a][j - 1]
            continue
        t = re.sub(r"^(MME\. KABANOVA|KATERINA) \((alone)\)\.", r"(\2)", u["text"])
        t = re.sub(r"^(KATERINA) alone\.", "Alone.", t)
        if t != u["text"]:                         # '(alone)' and the note on Katerina's monologue open the next speech
            E[a][j + 1]["text"] = (t if t.startswith("(") else f"({t})") + " " + E[a][j + 1]["text"]
        else:
            E[a][j - 1]["text"] += f" ({t})"
        del E[a][j]
PARTS = ["I", "II", "III", "IV", "V"]
ORD = {"первое": "I", "второе": "II", "третье": "III", "четвертое": "IV", "пятое": "V", "шестое": "VI", "седьмое": "VII", "восьмое": "VIII", "девятое": "IX", "десятое": "X"}
def heading_en(t):
    if t.startswith("Сцена"): return "Tableau " + {"первая": "One", "вторая": "Two"}[t.split()[1]]
    return "Scene " + ORD[t.split()[1]]
EN_LABEL = {"KABANOVA": "MME. KABANOVA", "THE FIRST": "FIRST", "THE SECOND": "SECOND", "A SECOND": "SECOND", "A THIRD": "THIRD", "THE OLD LADY": "OLD LADY"}
CAPS = re.compile(r"\b(?:MME\.|[A-Z]{3,})(?![A-Za-z])")
def names(t): return CAPS.sub(lambda m: m.group().capitalize(), t)
def en_text(u):
    t = re.sub(r"\s+", " ", u["text"]).strip()
    if u["k"] == "D":
        if t.startswith("(") and t.endswith(")"): t = t[1:-1]
        t = names(t)
        return re.sub(r"\s+([,.;:])", r"\1", t.replace(" (", ", ").replace("(", "").replace(")", "")) if "(" in t else t
    return EN_LABEL.get(u["who"], u["who"]) + ". " + re.sub(r"\(([^()]*)\)", lambda m: "(" + names(m[1]) + ")", t)
def ru_text(u):
    return u["text"] if u["k"] == "D" else u["who"].upper() + ". " + u["text"]

CAST_RU = ["§ Действующие лица"]
w = open("raw/ru_main.wiki", encoding="utf-8").read()
w = w.split("== Действующие лица", 1)[1].split("== Действие первое")[0]
CAST_RU += [parse.fix_ru(l[1:]) for l in w.split("\n") if l.startswith("*")] + ["Все лица, кроме Бориса, одеты по-русски. (Примеч. авт.)"]
g = open("raw/pg7991.txt", encoding="utf-8").read().replace("\r", "").split("\nDRAMATIS PERSONAE")[1].split("_The action")[0]
CAST_EN = ["§ Characters"] + [names(parse.fix_en(x)) for x in re.split(r"\n\s*\n", g) if x.strip()]
CAST_EN = [x.replace("Kabanova, a rich", "Kabanova (Kabanikha), a rich").replace("AN Old Lady", "An old lady").replace("Two Footmen", "two footmen") for x in CAST_EN] + ["All the characters except Boris are dressed in old Russian national dress. (Author’s note.)"]

def final():
    S, T = {}, {}
    for a, p in enumerate(PARTS):
        it = iter(E[a]); S[p], T[p] = [], []
        first = True
        for u in R[a]:
            if u["k"] == "H":
                S[p].append("§ " + u["text"]); T[p].append("§ " + heading_en(u["text"])); continue
            e = next(it)
            assert (e["k"] == "D") == (u["k"] == "D"), (p, u, e)
            r, t = ru_text(u), en_text(e)
            if u["k"] == "D" and not first: r, t = f"({r})", f"({t})"
            first = False
            S[p].append(r); T[p].append(t)
        assert next(it, None) is None
    S["I"][0:0] = CAST_RU; T["I"][0:0] = CAST_EN
    return S, T

if __name__ == "__main__":
    S, T = final()
    for p in PARTS:
        assert len(S[p]) == len(T[p]), (p, len(S[p]), len(T[p]))
    json.dump([{"part": p, "paragraphs": S[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__check__":
    for a in range(5):
        sm = difflib.SequenceMatcher(None, keys(RB[a]), keys(E[a]), autojunk=False)
        ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
        print(a + 1, len(RB[a]), len(E[a]))
        for tag, i1, i2, j1, j2 in ops:
            print(" ", tag, [(i, keys(RB[a])[i], RB[a][i]["text"][-90:]) for i in range(i1, i2)], "|", [(j, keys(E[a])[j], E[a][j]["text"][-90:]) for j in range(j1, j2)])
