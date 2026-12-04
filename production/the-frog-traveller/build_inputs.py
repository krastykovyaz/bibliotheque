#!/usr/bin/env python3
"""The Frog Traveller (Vsevolod Garshin, 1887): source_clean.json (the Russian text of ru.wikisource.org cut into parts and paragraphs only), the English
text (our own simple translation for children, paragraph for paragraph), both voice scripts, the scene list and the voices.
The Russian voice script is made ONLY by cutting the source paragraphs into speaker rows; the script asserts that every paragraph, and the whole
text, put back together equals the source (whitespace aside). Reads raw/clean.json (made by clean_src.py)."""
import json
raw = json.load(open("raw/clean.json", encoding="utf-8"))
assert len(raw) == 44, len(raw)
def norm(s): return "".join(s.split())

KEYS = ["I", "II", "III", "IV"]
FIRST = {"I": 0, "II": 9, "III": 24, "IV": 36}      # index of the first source paragraph of each part
ends = [FIRST[k] for k in KEYS[1:]] + [len(raw)]
ru = {k: raw[FIRST[k]:e] for k, e in zip(KEYS, ends)}
S_ = [{"part": k, "paragraphs": ru[k], "other_blocks": []} for k in KEYS]
assert norm("".join(x for p in S_ for x in p["paragraphs"])) == norm("".join(raw))

NAMES = {"I": "Rain in the Marsh", "II": "The Frog's Clever Idea", "III": "Over the Villages", "IV": "“It Is I!”"}
NAMES_RU = {"I": "Дождь в болоте", "II": "Хитрая выдумка", "III": "Над деревнями", "IV": "«Это я!»"}

def N(t): return ("NARRATOR", t)
def Q(s, t): return (s, t)
def S(art): return ("SCENE", art)
FR, DU, DS, KI, AD = "FROG", "DUCK", "DUCKS", "KIDS", "ADULTS"

EN = {
"I": [
 [S("01_marsh"), N("Once upon a time there lived a frog, a little croaker. She sat in the marsh and caught gnats and midges, and in the spring she croaked loudly together with her friends. She would have gone on living happily all her days, as long as a stork did not eat her. But something happened.")],
 [S("02_snag"), N("One day she was sitting on a branch of an old snag that stuck up out of the water, and she was enjoying the warm, gentle drizzle.")],
 [Q(FR, "“Oh, what lovely wet weather we have today!”"), N("she thought."), Q(FR, "“What a joy it is to be alive!”")],
 [N("The rain pattered on her speckled, shiny back. The drops trickled under her tummy and between her paws, and it felt so wonderful that she almost croaked for joy. But, luckily, she remembered that it was already autumn, and that frogs do not croak in autumn, because spring is for that. And if she croaked now, she might lose her froggy dignity. So she kept quiet and went on enjoying herself.")],
 [S("03_ducks_sky"), N("Suddenly a thin, whistling sound came through the air. There is a kind of duck whose wings sing, or rather whistle, as they cut through the air. Fyu-fyu-fyu-fyu, you hear, when a flock of such ducks flies high above you, so high that you cannot even see them. This time the ducks made a great half circle, came down, and landed in the very marsh where the frog lived.")],
 [S("04_ducks_land"), Q(DU, "“Quack, quack!”"), N("said one of them."), Q(DU, "“We still have a long way to fly. We must have something to eat.”")],
 [N("The frog hid at once. She knew that the ducks would not eat a big, plump frog like her, but just in case she dived under the snag. Still, after thinking a little, she decided to poke her goggle-eyed head out of the water, because she was very curious to know where the ducks were flying.")],
 [Q(DU, "“Quack, quack!”"), N("said another duck."), Q(DU, "“It is getting cold! Off to the South, quickly! Off to the South, quickly!”")],
 [N("And all the ducks began to quack loudly, to say that they agreed.")],
],
"II": [
 [S("05_asks"), Q(FR, "“Ladies Ducks!”"), N("the frog dared to say."), Q(FR, "“What is this South that you are flying to? I beg your pardon for troubling you.”")],
 [N("The ducks gathered round the frog. At first they thought of eating her, but each of them thought that the frog was too big to go down her throat. So instead they all began to shout and flap their wings:")],
 [Q(DS, "“It is good in the South! It is warm there now! There are such lovely warm marshes there! And what worms! It is good in the South!”")],
 [N("They shouted so much that they almost deafened the frog. With great trouble she made them stop, and she asked one of them, the one who looked fatter and wiser than the others, to explain what the South was. And when the duck had told her about it, the frog was delighted, but at the end she asked one more thing, because she was careful:")],
 [S("06_south"), Q(FR, "“And are there plenty of midges and gnats there?”")],
 [Q(DU, "“Oh! Whole clouds of them!”"), N("answered the duck.")],
 [Q(FR, "“Croak!”"), N("said the frog, and at once looked round to see whether any of her friends were near, who might hear her and blame her for croaking in autumn. But she simply could not help croaking, just once.")],
 [Q(FR, "“Take me with you!”")],
 [Q(DU, "“How strange!”"), N("cried the duck."), Q(DU, "“How can we take you? You have no wings.”")],
 [Q(FR, "“When are you leaving?”"), N("asked the frog.")],
 [Q(DS, "“Soon, soon!”"), N("cried all the ducks."), Q(DS, "“Quack, quack! Quack, quack! It is cold here! Off to the South! Off to the South!”")],
 [Q(FR, "“Please let me think for only five minutes,”"), N("said the frog,"), Q(FR, "“and I will come back at once. I am sure I shall think of something good.”")],
 [S("07_thinking"), N("And she plopped down from the branch, where she had just climbed up again, into the water. She dived into the mud and buried herself in it completely, so that nothing around would disturb her thinking. Five minutes passed, and the ducks were just about to fly off, when suddenly the frog's face appeared out of the water beside the branch where she had been sitting. And the look on that face was the happiest and brightest a frog can ever have.")],
 [S("08_idea"), Q(FR, "“I have thought of it! I have found it!”"), N("she said."), Q(FR, "“Let two of you take a little stick in your beaks, and I will hold on to it in the middle. You will fly, and I will ride. Only you must not quack, and I must not croak, and everything will be splendid.”")],
 [S("09_flight"), N("It is not much fun to keep silent and carry a frog, even a light one, for three thousand versts, a very long way. But her cleverness made the ducks so glad that they all agreed to carry her. They decided to take turns every two hours. And since there were, as in the old riddle, so many ducks, and so many more, and half as many, and a quarter as many, and the frog was only one, they did not have to carry her very often."),
  N("They found a good, strong little stick. Two ducks took it in their beaks, the frog hung on to the middle with her mouth, and the whole flock rose into the air. The frog's breath was taken away by the dreadful height. Besides, the ducks flew unevenly and jerked the stick, and the poor frog dangled in the air like a paper puppet and clamped her jaws with all her might, so as not to let go and fall to the ground."),
  N("But soon she got used to her place and even began to look around. Fields, meadows, rivers and mountains raced by beneath her. It was hard for her to see them, because, hanging on the stick, she looked backward and a little upward. But she saw something all the same, and she was glad and proud.")],
],
"III": [
 [S("10_proud"), Q(FR, "“How splendidly I thought of it!”"), N("she said to herself.")],
 [N("And the ducks flew after the front pair that carried her, calling out and praising her.")],
 [Q(DS, "“Our frog has an amazingly clever head,”"), N("they said,"), Q(DS, "“even among ducks there are few like her.”")],
 [S("11_villages"), N("She almost thanked them, but she remembered that if she opened her mouth she would fall from that terrible height, so she clamped her jaws even tighter and made up her mind to bear it. She dangled like this all day long. The ducks who carried her changed in the air, neatly catching the stick. It was very frightening. More than once the frog almost croaked with fear, but she had to keep her courage, and she did."),
  N("In the evening the whole company stopped in some marsh. At dawn the ducks and the frog set out again, but this time the traveller, to see better what was going on along the way, hung with her back and head in front and her tummy behind."),
  N("The ducks flew over the reaped fields, over the yellowing woods, and over villages full of grain stacked in haystacks. From below came the sound of people talking and the thump of flails, with which they were threshing rye. People looked up at the flock of ducks and, noticing something strange in it, pointed at it with their hands."),
  N("And the frog badly wanted to fly closer to the ground, to show herself off and to listen to what they said about her. At the next rest she said:")],
 [Q(FR, "“Could we fly not so high? The height makes my head spin, and I am afraid I will fall if I suddenly feel unwell.”")],
 [S("12_low"), N("And the kind ducks promised to fly lower. The next day they flew so low that they could hear voices.")],
 [Q(KI, "“Look, look!”"), N("the children cried in one village."), Q(KI, "“Ducks are carrying a frog!”")],
 [N("The frog heard this, and her heart skipped for joy.")],
 [S("13_grownups"), Q(AD, "“Look, look!”"), N("the grown-ups cried in another village."), Q(AD, "“What a wonder!”")],
 [Q(FR, "“Do they know that it was I who thought of this, and not the ducks?”"), N("thought the frog.")],
 [Q(AD, "“Look, look!”"), N("they cried in a third village."), Q(AD, "“What a wonder! And who thought of such a clever trick?”")],
 [N("Then the frog could bear it no longer, and forgetting all caution, she shouted with all her might:")],
],
"IV": [
 [S("14_fall"), Q(FR, "“It is I! It is I!”")],
 [N("And with that cry she went tumbling head over heels down to the ground. The ducks cried out loudly, and one of them tried to catch the poor traveller in the air, but missed."),
  N("The frog, kicking all four paws, fell fast toward the earth. But the ducks were flying very quickly, and so she did not land just on the spot where she had shouted, where there was a hard road, but much farther on. That was a great piece of luck for her, because she splashed into a muddy pond at the edge of the village.")],
 [S("15_pond"), N("She soon came up out of the water and at once, in the heat of the moment, shouted again at the top of her voice:")],
 [Q(FR, "“It is I! It was I who thought of it!”")],
 [N("But there was nobody around her. The local frogs, frightened by the sudden splash, had all hidden in the water. When they began to show themselves again, they looked at the newcomer in wonder.")],
 [S("16_tale"), N("And she told them a wonderful story: how she had thought all her life and at last invented a new, extraordinary way of travelling by ducks; how she had ducks of her own, who carried her wherever she liked; how she had visited the beautiful South, where it is so good, where the marshes are so lovely and warm, and where there are so many midges and all sorts of other things to eat.")],
 [Q(FR, "“I dropped in to see how you live,”"), N("she said."), Q(FR, "“I will stay with you until spring, until my ducks come back, which I have let go.”")],
 [S("17_ducks_go"), N("But the ducks never came back. They thought the frog had been dashed against the ground, and they were very sorry for her.")],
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
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "The Frog Traveller. A tale for children, by Vsevolod Garshin, 1887."})
for i, r in enumerate(rows, 1): r["id"] = i
scenes = [(i + 1, a) for i, a in scenes]   # the title row shifted every id by one
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dump(T, "translation_en.json"); dump(S_, "source_clean.json"); dump(rows, "The_Frog_Traveller_voice_script.json"); dump(sc, "scenes.json")
with open("The_Frog_Traveller_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
dump({"NARRATOR": {"voice": "bm_george", "speed": 0.9, "lang": "en-gb"},
      "FROG": {"voice": "bf_lily", "speed": 1.0, "lang": "en-gb"},
      "DUCK": {"voice": "bf_isabella", "speed": 0.92, "lang": "en-gb"},
      "DUCKS": {"voice": "bf_emma", "speed": 1.0, "lang": "en-gb"},
      "KIDS": {"voice": "bf_alice", "speed": 1.05, "lang": "en-gb"},
      "ADULTS": {"voice": "bm_lewis", "speed": 0.9, "lang": "en-gb"}}, "voices_kokoro.json")
G = {"NARRATOR": "Sulafat", "FROG": "Leda", "DUCK": "Despina", "DUCKS": "Aoede", "KIDS": "Zephyr", "ADULTS": "Orus"}
dump({k: {"voice": v, "style": ""} for k, v in G.items()}, "voices_gemini.json")

# ---- the Russian voice script: every row is a piece of the source paragraph; cut at the given beginnings, speaker by speaker
NA = "NARRATOR"
RC = {   # (part, paragraph): [(beginning of the piece, speaker)]; the first piece starts with the paragraph
 ("I", 3): [("«Ах", FR), ("— думала она.", NA), ("— Какое это", FR)],
 ("I", 6): [("— Кря", DU), ("— сказала одна из них,", NA), ("— Лететь", DU)],
 ("I", 8): [("— Кря", DU), ("— сказала другая утка,", NA), ("— уже", DU)],
 ("II", 1): [("— Госпожи", FR), ("— осмелилась сказать лягушка,", NA), ("— что такое", FR)],
 ("II", 3): [("— Хорошо", DS)],
 ("II", 5): [("— А много", FR)],
 ("II", 6): [("— О!", DU), ("— отвечала утка.", NA)],
 ("II", 7): [("— Ква!", FR), ("— сказала лягушка", NA)],
 ("II", 8): [("— Возьмите", FR)],
 ("II", 9): [("— Это мне", DU), ("— воскликнула утка.", NA), ("— Как мы", DU)],
 ("II", 10): [("— Когда", FR), ("— спросила лягушка.", NA)],
 ("II", 11): [("— Скоро", DS), ("— закричали все утки.", NA), ("— Кря", DS)],
 ("II", 12): [("— Позвольте", FR), ("— сказала лягушка,", NA), ("— я сейчас", FR)],
 ("II", 14): [("— Я придумала!", FR), ("— сказала она.", NA), ("— Пусть две", FR)],
 ("II", 15): [("Хотя", NA), ("Нашли хороший", NA), ("Однако она скоро", NA)],
 ("III", 1): [("«Вот", FR), ("— думала она про себя.", NA)],
 ("III", 3): [("— Удивительно", DS), ("— говорили они,", NA), ("— даже", DS)],
 ("III", 4): [("Она едва", NA), ("Вечером", NA), ("Утки летели над", NA), ("И лягушке ужасно", NA)],
 ("III", 5): [("— Нельзя", FR)],
 ("III", 7): [("— Смотрите, смотрите!", KI), ("— кричали дети в одной деревне,", NA), ("— утки лягушку", KI)],
 ("III", 9): [("— Смотрите, смотрите!", AD), ("— кричали в другой деревне взрослые,", NA), ("— вот чудо-то!", AD)],
 ("III", 10): [("«Знают", FR), ("— подумала квакушка.", NA)],
 ("III", 11): [("— Смотрите, смотрите!", AD), ("— кричали в третьей деревне.", NA), ("— Экое чудо!", AD)],
 ("IV", 1): [("— Это я!", FR)],
 ("IV", 2): [("И с этим криком", NA), ("Лягушка, дрыгая", NA)],
 ("IV", 4): [("— Это я!", FR)],
 ("IV", 7): [("— Я заехала", FR), ("— сказала она.", NA), ("— Я пробуду", FR)],
}
rrows = [{"id": 1, "part": "I", "paragraph": 0, "speaker": NA, "text": "Лягушка-путешественница. Сказка Всеволода Гаршина."}]
for p in S_:
    for n, text in enumerate(p["paragraphs"], 1):
        cuts = RC.get((p["part"], n), [(text[:1], NA)])
        idx = [0]; at = 0
        for b, _ in cuts[1:]:
            at = text.index(b, at + 1); idx.append(at)
        assert idx == sorted(idx) and text.startswith(cuts[0][0]), (p["part"], n)
        for (b, spk), a, z in zip(cuts, idx, idx[1:] + [len(text)]):
            rrows.append({"id": len(rrows) + 1, "part": p["part"], "paragraph": n, "speaker": spk, "text": text[a:z].strip()})
        assert norm("".join(r["text"] for r in rrows if (r["part"], r["paragraph"]) == (p["part"], n))) == norm(text), (p["part"], n)
body = rrows[1:]
assert norm("".join(r["text"] for r in body)) == norm("".join(raw)), "the Russian voice script is not the source text"
assert all(any(c.isalnum() for c in r["text"]) for r in rrows)
dump(rrows, "The_Frog_Traveller_voice_script_ru.json")
w = sum(len(r["text"].split()) for r in rows); wr = sum(len(r["text"].split()) for r in rrows)
print(len(rows), "EN rows,", w, "English words, about", round(w / 140, 1), "min;", len(rrows), "RU rows,", wr, "Russian words,", sum(len(r["text"]) for r in rrows), "characters;", len(sc), "scenes;",
      {k: len(v) for k, v in ru.items()})
