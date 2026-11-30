#!/usr/bin/env python3
"""Filipok (Leo Tolstoy, 1875): source_clean.json (the Russian text of ru.wikisource.org, cut into parts and paragraphs only), the English text
(a simple translation written by hand for children, paragraph for paragraph), both voice scripts, the scene list and the voices.
The Russian voice script is made ONLY by cutting the source paragraphs into speaker rows; the script asserts that every paragraph, and the whole
text, put back together equals the source (whitespace aside). Reads raw/clean.json (made by clean_src.py)."""
import json, re
raw = json.load(open("raw/clean.json", encoding="utf-8"))
assert len(raw) == 10, len(raw)
def norm(s): return "".join(s.split())

# ---- the source cut into parts and paragraphs: only the places where a paragraph (or a part) starts are chosen here.
# Each entry: the text from the first words given up to the next entry; every cut is checked against the Wikisource text below.
CUTS = [
 ("I", "Был мальчик, звали его Филипп."),
 ("I", "Ребята ушли в школу."),
 ("II", "Школа была за селом у церкви."),
 ("II", "Но когда он вышел к чужим дворам"),
 ("II", "Вышел мужик, отогнал собак"),
 ("III", "Прибежал он к школе."),
 ("III", "Шла мимо школы баба с ведром"),
 ("III", "В сенцах снял шапку"),
 ("IV", "— Ты что? — закричал он на Филипка."),
 ("IV", "— Это Филипок, Костюшкин брат"),
 ("IV", "— Ну, садись на лавку"),
 ("V", "Учитель стал показывать Филипку буквы"),
 ("V", "— Ну-ка, сложи свое имя."),
 ("V", "— Молодец,— сказал учитель."),
 ("V", "Филипок осмелился и сказал: Костюшка."),
 ("V", "— Учитель засмеялся и сказал: а молитвы ты знаешь?"),
 ("V", "С тех пор Филипок стал ходить с ребятами в школу."),
]
full = " ".join(raw)
pos = [full.index(c[1]) for c in CUTS]
assert pos == sorted(pos) and pos[0] == 0
pieces = [full[a:b].strip() for a, b in zip(pos, pos[1:] + [len(full)])]
assert " ".join(pieces) == full
KEYS = ["I", "II", "III", "IV", "V"]
ru = {k: [p for (kk, _), p in zip(CUTS, pieces) if kk == k] for k in KEYS}
S_ = [{"part": k, "paragraphs": ru[k], "other_blocks": []} for k in KEYS]
assert norm("".join(x for p in S_ for x in p["paragraphs"])) == norm("".join(raw))

NAMES = {"I": "Left at Home", "II": "The Dogs", "III": "At the School Door", "IV": "The Teacher", "V": "The Letters"}
NAMES_RU = {"I": "Дома", "II": "Собаки", "III": "У дверей школы", "IV": "Учитель", "V": "Буквы"}

def N(t): return ("NARRATOR", t)
def Q(s, t): return (s, t)
def S(art): return ("SCENE", art)
MO, FI, MA, WO, TE, BO = "MOTHER", "FILIPOK", "MAN", "WOMAN", "TEACHER", "BOYS"

EN = {
"I": [
 [S("1_cap"), N("There was a boy, and his name was Philip. One day all the children went off to school. Philip took his cap and wanted to go too. But his mother said to him:"),
  Q(MO, "“Where are you off to, Filipok?”"), Q(FI, "“To school.”"), Q(MO, "“You are still too small. Do not go.”"), N("And his mother kept him at home.")],
 [S("2_stove"), N("The children went off to school. Father had left for the forest early in the morning, and Mother had gone out to work for the day. So only Filipok and Grandmother were left in the house, and Grandmother was up on the warm stove. Filipok felt lonely and bored. Grandmother fell asleep, and he began to look for his cap. He could not find his own, so he took an old one that was Father's, and he set off for school.")],
],
"II": [
 [S("3_street"), N("The school was beyond the village, near the church. While Filipok walked along his own street, the dogs did not bother him, because they knew him.")],
 [S("4_chase"), N("But when he came to the strangers' yards, out jumped a dog called Zhuchka, barking, and behind Zhuchka came a big dog called Volchok. Filipok ran, and the dogs ran after him. Filipok began to shout, tripped, and fell down.")],
 [S("5_man"), N("A man came out and drove the dogs away. He said:"), Q(MA, "“Where are you running all alone, you little rascal?”"),
  N("Filipok said nothing. He gathered up the hem of his coat and ran as fast as his legs would carry him.")],
],
"III": [
 [S("6_door"), N("He ran all the way to the school. There was nobody on the porch, but inside he could hear the buzzing voices of the children. Then Filipok felt afraid."),
  Q(FI, "“What if the teacher sends me away?”"), N("And he began to think what to do. If he went back, the dogs would chase him again. If he went in, he was afraid of the teacher.")],
 [N("A woman with a bucket was passing by the school. She said:"), Q(WO, "“Everyone else is learning, and what are you doing, standing here?”"), N("So Filipok went in.")],
 [S("7_classroom"), N("In the porch he took off his cap and opened the door. The school was full of children. Everyone was shouting something different, and the teacher, in a red scarf, was walking about in the middle of them.")],
],
"IV": [
 [S("8_teacher"), Q(TE, "“What do you want?”"), N("the teacher called out to Filipok. Filipok clutched his cap and said nothing."), Q(TE, "“And who are you?”"), N("Filipok was silent."), Q(TE, "“Or can you not speak?”"),
  N("Filipok was so frightened that he could not say a word."), Q(TE, "“Well then, go home, if you will not speak.”"),
  N("Filipok would have loved to say something, but his throat was dry with fear. He looked at the teacher and began to cry. Then the teacher felt sorry for him. He stroked his head and asked the children who the boy was.")],
 [S("9_bench"), Q(BO, "“That is Filipok, Kostyushka's brother. He has been begging to go to school for a long time, but his mother will not let him, and he came on the sly.”")],
 [Q(TE, "“Well, sit down on the bench next to your brother, and I will ask your mother to let you come to school.”")],
],
"V": [
 [S("10_letters"), N("The teacher began to show Filipok the letters. But Filipok already knew them, and he could read a little, too.")],
 [Q(TE, "“Come now, put your own name together.”"), N("Filipok said:"), Q(FI, "“Fi-i-fee, li-i-lee, pe-ok-pok.”"), N("Everyone laughed.")],
 [Q(TE, "“Well done,”"), N("said the teacher."), Q(TE, "“And who taught you to read?”")],
 [S("11_boast"), N("Filipok grew bold and said:"), Q(FI, "“Kostyushka. I am a clever one, I understood everything at once. I am ever so quick!”")],
 [N("The teacher laughed and said:"), Q(TE, "“And do you know your prayers?”"), N("Filipok said:"), Q(FI, "“I do,”"),
  N("and he began to say the prayer to the Mother of God, but he said every word wrong. The teacher stopped him and said:"), Q(TE, "“Do not boast yet. Wait, and learn first.”")],
 [S("12_together"), N("From that day on, Filipok went to school with the other children.")],
],
}
for k in KEYS: assert len(EN[k]) == len(ru[k]), (k, len(EN[k]), len(ru[k]))

T, rows, scenes, cnt = {}, [], [], 0
for part in KEYS:
    T[part] = []
    for pi, par in enumerate(EN[part], 1):
        T[part].append(" ".join(t for s, t in par if s != "SCENE"))
        for s, t in par:
            if s == "SCENE":
                scenes.append((cnt + 1, t)); continue
            cnt += 1
            rows.append({"id": cnt, "part": part, "paragraph": pi, "speaker": s, "text": t})
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "Filipok. A true story for children, by Leo Tolstoy, 1875."})
for i, r in enumerate(rows, 1): r["id"] = i
scenes = [(i + 1, a) for i, a in scenes]   # the title row shifted every id by one
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dump(T, "translation_en.json"); dump(S_, "source_clean.json"); dump(rows, "Filipok_voice_script.json"); dump(sc, "scenes.json")
with open("Filipok_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
dump({"NARRATOR": {"voice": "bm_george", "speed": 0.9, "lang": "en-gb"},
      "MOTHER": {"voice": "bf_isabella", "speed": 0.9, "lang": "en-gb"},
      "FILIPOK": {"voice": "bf_lily", "speed": 1.0, "lang": "en-gb"},
      "MAN": {"voice": "bm_lewis", "speed": 0.88, "lang": "en-gb"},
      "WOMAN": {"voice": "bf_emma", "speed": 0.95, "lang": "en-gb"},
      "TEACHER": {"voice": "bm_daniel", "speed": 0.92, "lang": "en-gb"},
      "BOYS": {"voice": "bf_alice", "speed": 1.05, "lang": "en-gb"}}, "voices_kokoro.json")
G = {"NARRATOR": "Sulafat", "MOTHER": "Despina", "FILIPOK": "Achird", "MAN": "Algenib", "WOMAN": "Vindemiatrix", "TEACHER": "Orus", "BOYS": "Zephyr"}
dump({k: {"voice": v, "style": ""} for k, v in G.items()}, "voices_gemini.json")

# ---- the Russian voice script: every row is a piece of the source paragraph; cut at the given beginnings, speaker by speaker
RC = {   # (part, paragraph): [(beginning of the piece, speaker)]; the first piece starts with the paragraph
 ("I", 1): [("Был", "NARRATOR"), ("куда ты, Филипок", MO), ("— В школу.", FI), ("— Ты еще мал", MO), ("и мать оставила", "NARRATOR")],
 ("II", 3): [("Вышел", "NARRATOR"), ("куда ты, постреленок", MA), ("Филипок ничего не сказал", "NARRATOR")],
 ("III", 1): [("Прибежал", "NARRATOR"), ("что, как учитель меня прогонит?", FI), ("И стал он думать", "NARRATOR")],
 ("III", 2): [("Шла", "NARRATOR"), ("все учатся", WO), ("Филипок и пошел в школу.", "NARRATOR")],
 ("IV", 1): [("— Ты что?", TE), ("— закричал", "NARRATOR"), ("— Да ты кто?", TE), ("— Филипок молчал.", "NARRATOR"), ("— Или ты немой?", TE), ("— Филипок так", "NARRATOR"),
             ("— Ну так иди", TE), ("— А Филипок и рад", "NARRATOR")],
 ("IV", 2): [("— Это", BO)],
 ("IV", 3): [("— Ну, садись", TE)],
 ("V", 2): [("— Ну-ка", TE), ("— Филипок сказал", "NARRATOR"), ("хве-и-хви", FI), ("— Все засмеялись.", "NARRATOR")],
 ("V", 3): [("— Молодец,—", TE), ("сказал учитель.", "NARRATOR"), ("— Кто же", TE)],
 ("V", 4): [("Филипок осмелился", "NARRATOR"), ("Костюшка. Я бедовый", FI)],
 ("V", 5): [("— Учитель засмеялся", "NARRATOR"), ("а молитвы ты знаешь?", TE), ("— Филипок сказал:", "NARRATOR"), ("знаю,—", FI), ("и начал говорить", "NARRATOR"), ("ты погоди хвалиться", TE)],
}
rrows = [{"id": 1, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "Филипок. Быль Льва Толстого."}]
for p in S_:
    for n, text in enumerate(p["paragraphs"], 1):
        cuts = RC.get((p["part"], n), [(text[:1], "NARRATOR")])
        idx = [text.index(b) if i else 0 for i, (b, _) in enumerate(cuts)]
        if len(cuts) > 1:
            idx = [0]; at = 0
            for b, _ in cuts[1:]:
                at = text.index(b, at + 1); idx.append(at)
        assert idx == sorted(idx) and idx[0] == 0 and text.startswith(cuts[0][0]), (p["part"], n)
        for (b, spk), a, z in zip(cuts, idx, idx[1:] + [len(text)]):
            rrows.append({"id": len(rrows) + 1, "part": p["part"], "paragraph": n, "speaker": spk, "text": text[a:z].strip()})
        assert norm("".join(r["text"] for r in rrows if (r["part"], r["paragraph"]) == (p["part"], n))) == norm(text), (p["part"], n)
body = rrows[1:]
assert norm("".join(r["text"] for r in body)) == norm("".join(raw)), "the Russian voice script is not the source text"
assert all(any(c.isalnum() for c in r["text"]) for r in rrows)
dump(rrows, "Filipok_voice_script_ru.json")
w = sum(len(r["text"].split()) for r in rows); wr = sum(len(r["text"].split()) for r in rrows)
print(len(rows), "EN rows,", w, "English words, about", round(w / 140, 1), "min;", len(rrows), "RU rows,", wr, "Russian words,", sum(len(r["text"]) for r in rrows), "characters;", len(sc), "scenes;",
      {k: len(v) for k, v in ru.items()})
