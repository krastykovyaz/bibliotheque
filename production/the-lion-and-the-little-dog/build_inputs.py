#!/usr/bin/env python3
"""The Lion and the Little Dog (Leo Tolstoy, 1880): source_clean.json (the Russian text of ru.wikisource.org, cut into parts only), the English text
(a simple translation written by hand for children, paragraph for paragraph), both voice scripts, the scene list and the voices.
The Russian voice script is made ONLY from the source paragraphs (one row each); the script asserts that the whole text put back together equals
the source (whitespace aside). Reads raw/clean.json (made by clean_src.py)."""
import json
raw = json.load(open("raw/clean.json", encoding="utf-8"))
assert len(raw) == 17, len(raw)
def norm(s): return "".join(s.split())

KEYS = ["I", "II", "III"]
SPLIT = {"I": raw[0:8], "II": raw[8:12], "III": raw[12:17]}
assert [p for k in KEYS for p in SPLIT[k]] == raw
S_ = [{"part": k, "paragraphs": SPLIT[k], "other_blocks": []} for k in KEYS]
NAMES = {"I": "A New Friend", "II": "A Year in One Cage", "III": "The Lion's Sorrow"}
NAMES_RU = {"I": "Новый друг", "II": "Год в одной клетке", "III": "Горе льва"}

def N(t): return ("NARRATOR", t)
def S(art): return ("SCENE", art)

EN = {
"I": [
 [S("1_london"), N("In London there was a show of wild animals. To see them, people paid money, or they brought a dog or a cat to be food for the wild animals.")],
 [S("2_carried"), N("One man wanted to see the animals. He caught a little dog in the street and carried her to the show. They let him in to look, and they took the little dog and put her into the lion's cage, for the lion to eat.")],
 [S("3_corner"), N("The little dog tucked in her tail and pressed herself into the corner of the cage. The lion came up to her and sniffed her.")],
 [S("4_play"), N("The little dog lay down on her back, lifted her paws, and began to wag her little tail.")],
 [N("The lion touched her with his paw and turned her over.")],
 [N("The little dog jumped up and stood before the lion on her hind legs.")],
 [S("5_meat"), N("The lion looked at the little dog. He turned his head from side to side, and he did not touch her.")],
 [N("When the keeper threw the lion some meat, the lion tore off a piece and left it for the little dog.")],
],
"II": [
 [S("6_sleep"), N("In the evening, when the lion lay down to sleep, the little dog lay down beside him and put her head on his paw.")],
 [S("7_friends"), N("From that day the little dog lived in the same cage with the lion. The lion never hurt her. He ate his food, slept with her, and sometimes played with her.")],
 [S("8_gentleman"), N("One day a gentleman came to the show and knew his own little dog. He said that she was his, and he asked the keeper to give her back. The keeper was ready to do it, but as soon as they began to call the little dog, to take her out of the cage, the lion bristled his mane and growled.")],
 [N("So the lion and the little dog lived a whole year in one cage.")],
],
"III": [
 [S("9_farewell"), N("After a year the little dog fell ill and died. The lion stopped eating. He kept sniffing the little dog, licking her, and touching her with his paw.")],
 [S("10_sorrow"), N("When he understood that she was gone, he suddenly sprang up, bristled his mane, and lashed his sides with his tail. He flung himself against the wall of the cage and gnawed at the bolts and the floor.")],
 [N("All day he struggled and rushed about the cage and roared. Then he lay down beside the little dog and was still. The keeper wanted to carry the little dog away, but the lion would not let anyone come near her.")],
 [S("11_five_days"), N("The keeper thought the lion would forget his sorrow if he were given another little dog, and he let a live one into the cage. But the lion roared at her and would not have her near him. Then he put his paws around the little dog who had died, and lay like that for five days.")],
 [N("On the sixth day the lion died.")],
],
}
for k in KEYS: assert len(EN[k]) == len(SPLIT[k]), (k, len(EN[k]), len(SPLIT[k]))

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
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "The Lion and the Little Dog. A true story for children, by Leo Tolstoy, 1880."})
for i, r in enumerate(rows, 1): r["id"] = i
scenes = [(i + 1, a) for i, a in scenes]   # the title row shifted every id by one
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dump(T, "translation_en.json"); dump(S_, "source_clean.json"); dump(rows, "The_Lion_and_the_Little_Dog_voice_script.json"); dump(sc, "scenes.json")
with open("The_Lion_and_the_Little_Dog_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
dump({"NARRATOR": {"voice": "bm_george", "speed": 0.88, "lang": "en-gb"}}, "voices_kokoro.json")
dump({"NARRATOR": {"voice": "Sulafat", "style": ""}}, "voices_gemini.json")

# ---- the Russian voice script: one row per source paragraph, nothing changed
rrows = [{"id": 1, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "Лев и собачка. Быль Льва Толстого."}]
for p in S_:
    for n, text in enumerate(p["paragraphs"], 1):
        rrows.append({"id": len(rrows) + 1, "part": p["part"], "paragraph": n, "speaker": "NARRATOR", "text": text})
assert norm("".join(r["text"] for r in rrows[1:])) == norm("".join(raw)), "the Russian voice script is not the source text"
dump(rrows, "The_Lion_and_the_Little_Dog_voice_script_ru.json")
w = sum(len(r["text"].split()) for r in rows); wr = sum(len(r["text"].split()) for r in rrows)
print(len(rows), "EN rows,", w, "English words, about", round(w / 140, 1), "min;", len(rrows), "RU rows,", wr, "Russian words;", len(sc), "scenes;", {k: len(v) for k, v in SPLIT.items()})
