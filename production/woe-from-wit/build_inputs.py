#!/usr/bin/env python3
"""From raw/units.json (parse.py) and tr/*.txt (our English, "<unit id> <text>") writes source_clean.json, translation_en.json and drama.json
(the structure the PDF is set from). Reading edition only: no voice scripts. Run:  python parse.py && python build_inputs.py"""
import glob, json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PARTS = ["I", "II", "III", "IV"]
U = json.load(open("raw/units.json", encoding="utf-8"))
EN = {}
for f in sorted(glob.glob("tr/*.txt")):
    for l in open(f, encoding="utf-8").read().rstrip("\n").split("\n"):
        n, t = l.split(" ", 1)
        assert int(n) not in EN and t.strip(), (f, l)
        EN[int(n)] = t.strip()
want = {u["i"] for u in U if u["k"] not in ("sp", "scene")}
assert want == set(EN), ("missing", sorted(want - set(EN))[:20], "extra", sorted(set(EN) - want)[:20])

SPEAKERS = {"Чацкий": "Chatsky", "Фамусов": "Famusov", "София": "Sophia", "Софья": "Sophia", "Лиза": "Liza", "Лизанька": "Lizanka", "Молчалин": "Molchalin",
    "Наталья Дмитриевна": "Natalya Dmitrievna", "Скалозуб": "Skalozub", "Загорецкий": "Zagoretsky", "Хлёстова": "Khlyostova", "Хлестова": "Khlyostova",
    "Репетилов": "Repetilov", "Платон Михайлович": "Platon Mikhailovich", "Платон Михайлыч": "Platon Mikhailovich",
    "Графиня-внучка": "Countess Granddaughter", "Графиня внучка": "Countess Granddaughter", "Графиня-бабушка": "Countess Grandmother", "Графиня бабушка": "Countess Grandmother",
    "Княгиня": "Princess", "Князь": "Prince", "г. N": "Mr. N.", "г. N.": "Mr. N.", "г. D": "Mr. D.", "Слуга": "Servant", "Голос Софии": "Sophia’s Voice",
    "1-я княжна": "First Young Princess", "2-я княжна": "Second Young Princess", "3-я княжна": "Third Young Princess", "4-я княжна": "Fourth Young Princess",
    "5-я княжна": "Fifth Young Princess", "6-я княжна": "Sixth Young Princess", "Лакей": "Footman", "Лакей его": "His Footman", "Все": "All",
    "Все вместе": "All Together", "Лиза и София": "Liza and Sophia"}
ENDS = {"Конец первого действия": "End of Act One", "Конец второго действия.": "End of Act Two.", "Конец третьего действия": "End of Act Three", "Конец": "The End"}
ORD = ["One", "Two", "Three", "Four"]

CAST = {"ru": ["Действующие лица", "Павел Афанасьевич Фамусов, управляющий в казенном месте", "Софья Павловна, его дочь.", "Лизанька, служанка.",
        "Алексей Степанович Молчалин, секретарь Фамусова, живущий у него в доме.", "Александр Андреевич Чацкий.", "Полковник Скалозуб, Сергей Сергеевич.",
        "Наталья Дмитриевна, молодая дама, и Платон Михаилович, муж ее — Горичи.", "Князь Тугоуховский и Княгиня, жена его, с шестью дочерьми.",
        "Графиня бабушка и Графиня внучка — Хрюмины.", "Антон Антонович Загорецкий.", "Старуха Хлёстова, свояченица Фамусова.", "Г. N.", "Г. D.", "Репетилов.",
        "Петрушка и несколько говорящих слуг.", "Множество гостей всякого разбора и их лакеев при разъезде.", "Официанты Фамусова.", "Действие в Москве, в доме Фамусова"],
    "en": ["Characters", "Pavel Afanasyevich Famusov, manager in a government office", "Sophia (Sofya Pavlovna), his daughter.", "Liza (Lizanka), a maid.",
        "Alexei Stepanovich Molchalin, Famusov’s secretary, who lives in his house.", "Alexander Andreyevich Chatsky.", "Colonel Skalozub, Sergei Sergeyevich.",
        "Natalya Dmitrievna, a young lady, and Platon Mikhailovich, her husband: the Goriches.", "Prince Tugoukhovsky and the Princess, his wife, with six daughters.",
        "The Countess grandmother and the Countess granddaughter: the Khryumins.", "Anton Antonovich Zagoretsky.", "Old Madame Khlyostova, Famusov’s sister-in-law.",
        "Mr. N.", "Mr. D.", "Repetilov.", "Petrushka and several speaking servants.", "A great many guests of every sort, and their footmen at the departure.",
        "Famusov’s waiters.", "The action takes place in Moscow, in Famusov’s house"]}


def blocks(lang):
    out = [{"part": "I", "type": "cast", "t": CAST[lang][0], "lines": CAST[lang][1:]}]
    cur, who, i = None, None, 0
    while i < len(U):
        u, k, p = U[i], U[i]["k"], U[i]["part"]
        t = u["t"] if lang == "ru" or k in ("sp", "scene") else EN[u["i"]]
        i += 1
        if k == "scene":
            cur = who = None
            out.append({"part": p, "type": "head", "t": t if lang == "ru" else "Scene " + t.split()[1]})
        elif k == "sp":
            name = u["t"].strip()
            if name in ENDS:
                out.append({"part": p, "type": "dir", "t": name if lang == "ru" else ENDS[name]})
                cur = None
                continue
            who = name if lang == "ru" else SPEAKERS[name]
            cur = {"part": p, "type": "speech", "name": who, "rem": "", "items": []}
            out.append(cur)
        elif k == "rem":
            cur["rem"] = t
        elif k == "set":
            out.append({"part": p, "type": "dir", "t": t})
            cur = None
        elif k == "dir":
            j = i
            while j < len(U) and U[j]["k"] == "dir": j += 1
            more = j < len(U) and U[j]["k"] == "line"
            if cur is not None and (more or not cur["items"]):       # a direction inside a speech stays in it
                cur["items"].append({"dir": t})
            else:
                out.append({"part": p, "type": "dir", "t": t})
                if not more: cur = None
        elif k == "line":
            if cur is None:           # after a free-standing direction the same speaker goes on
                cur = {"part": p, "type": "speech", "name": "", "rem": "", "items": []}
                out.append(cur)
            cur["items"].append({"n": u["i"], "t": t, "ind": u["ind"]})
    return out


B = {"ru": blocks("ru"), "en": blocks("en")}
shape = lambda bs: [(b["part"], b["type"], [(x.get("n"), "dir" in x) for x in b.get("items", [])]) for b in bs]
assert shape(B["ru"]) == shape(B["en"])
assert [x["n"] for b in B["ru"] for x in b.get("items", []) if "n" in x] == [u["i"] for u in U if u["k"] == "line"]
for b in B["ru"]:
    assert b["type"] != "speech" or b["items"], b


def plain(b):
    """one paragraph of the reading text (stage directions in parentheses, as plain text has no italics)"""
    par = lambda t: t if t.startswith("(") else f"({t})"
    if b["type"] == "head": return "§ " + b["t"]
    if b["type"] == "cast": return "§ " + b["t"] + "\n" + "\n".join(b["lines"])
    if b["type"] == "dir": return par(b["t"])
    head = [b["name"].upper() + (" " + b["rem"] if b["rem"] else "")] if b["name"] else []
    return "\n".join(head + [par(x["dir"]) if "dir" in x else x["t"] for x in b["items"]])


T = {l: {p: [plain(b) for b in B[l] if b["part"] == p] for p in PARTS} for l in B}
json.dump([{"part": p, "paragraphs": T["ru"][p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T["en"], open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(B, open("drama.json", "w", encoding="utf-8"), ensure_ascii=False)
print("lines:", sum(u["k"] == "line" for u in U), {p: len(T["en"][p]) for p in PARTS})
