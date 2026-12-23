#!/usr/bin/env python3
"""The Girl Snow-Maiden (Dal): the English text (written by hand for children, paragraph for paragraph with the Russian), source_clean.json,
the voice script (with a gentle spoken introduction and goodnight that are not part of the text), the scene list and the voices.
Reads raw/clean.json (made by clean_src.py)."""
import json
d = json.load(open("raw/clean.json", encoding="utf-8"))
ru = d["paras"]
assert len(ru) == 42, len(ru)

def N(t): return ("NARRATOR", t)
def Q(s, t): return (s, t)
def S(art): return ("SCENE", art)
O, W, SN, FX_, BE, WO, DG = "OLDMAN", "OLDWOMAN", "SNOW", "FOX", "BEAR", "WOLF", "DOG"
SONG1 = "“Sleep, our little Snow-Maiden, our sweet little cake. You were rolled from the snow of spring, you were warmed by the sun of spring.”"
SONG2 = "“We will give you drink, we will give you food, we will dress you in a flowery dress, and teach you to be wise.”"
WHY = "“Why are you crying, little maiden? Why are you weeping, pretty one?”"
SAID = "“Hallo-o! I am the girl Snow-Maiden. I was rolled from the snow of spring, and the sun of spring made my cheeks pink. My friends asked me from Grandfather and Grandmother, took me to the forest for berries, and left me here!”"

INTRO = [
 [S("1_fireside"), N("The Girl Snow-Maiden. A winter tale for children, retold by Vladimir Dal.")],
 [N("Come close, little ones, and pull your blanket up. Tonight we will listen to a very old tale. In Russia, long ago, people told it beside the warm stove, while the snow fell softly outside. It is a tale about an old man, and an old woman, and a little girl who was made of snow. It is a tale about a kind little dog, and a sly fox, and a walk in the big green forest. And it has a happy ending, so you do not need to worry. Now settle down, close your eyes if you like, and let us begin.")],
]
OUTRO = [N("And that is the end of our tale. Now the little Snow-Maiden is fast asleep, and good Zhuchka is on guard outside the door. The fox, the wolf and the bear are far away in the forest. The night is quiet, and warm, and still. Sleep well, little ones. Good night.")]

PARTS = {
"I": [
 [S("2_village"), N("Once upon a time there lived an old man and an old woman. They had no children, and no grandchildren either. One holiday they went out through the gate to watch the neighbours' children at play. The children were rolling little balls of snow, and throwing them, and laughing. The old man bent down and picked up one small snowball. He turned it over in his hands, and he said:")],
 [Q(O, "“Wife, wife, if only we had a little daughter! One as white as this snow, and as round as this snowball!”")],
 [N("The old woman looked at the snowball. She shook her head, and she said:")],
 [Q(W, "“What can we do, husband? If we have none, we have none. There is nowhere to get one.”"), S("3_pot"), N("But the old man carried the snowball into the house all the same. He put it in a little pot, covered it with a bit of cloth, and set it on the window sill. Then the sun came up. It shone on the pot, and warmed it, and slowly, slowly, the snow began to melt. Soon the old man and the old woman heard something. Squeak, squeak! A tiny little sound, under the cloth! They hurried to the window and looked. And in the pot lay a little girl. She was as white as snow, and as round as a snowball.")],
],
"II": [
 [S("4_girl"), N("And the little girl spoke to them, and this is what she said:"), Q(SN, "“I am the girl Snow-Maiden. I was rolled from the snow of spring, I was warmed by the sun of spring, and the sun has made my cheeks pink.”")],
 [N("Oh, how glad the old people were! They lifted her out of the pot. The old woman ran to cut and to sew, so that the little girl would have a pretty dress. And the old man wrapped the Snow-Maiden in a soft towel, and rocked her, and looked after her, and sang to her:")],
 [Q(O, SONG1)],
 [Q(O, SONG2)],
 [N("And so the Snow-Maiden grew up, and she was a joy to the old people. She was so clever, and so sensible, that girls like her are found only in tales, and never in real life.")],
],
"III": [
 [S("5_fox_door"), N("Everything went well for the old people. It was cosy in the house, and it was good out in the yard. The animals came safely through the winter, and the hens were let out into the yard. But then, one day, there was trouble. The old man had a little dog called Zhuchka. When the hens were moved from the house into the shed, a fox came to Zhuchka. She pretended to be ill, and she begged and begged, in a thin little voice:")],
 [Q(FX_, "“Dear Zhuchka, little Zhuchka, with your white paws and your silky tail, please let me into the shed to get warm!”")],
 [N("Zhuchka had been running after the old man in the woods all day long, and she did not know that the old woman had put the hens in the shed. She felt sorry for the poor sick fox, and she let her in. And the fox took two hens, and ran home with them. When the old man heard about it, he was very cross with Zhuchka, and he sent her out of the yard.")],
 [Q(O, "“Go where you like!”"), N("said the old man."), Q(O, "“You are no good to me as a watchdog!”")],
 [N("So Zhuchka went away from the old man's yard, crying. And only two people were sorry for her: the old woman, and the little Snow-Maiden.")],
],
"IV": [
 [S("6_berries"), N("Summer came, and the berries began to ripen. The Snow-Maiden's friends, the village girls, came to call for her. “Come with us to the forest, to pick berries!” But the old people did not want to hear of it, and they would not let her go. Then the girls promised that they would never let go of her hand. And the Snow-Maiden herself begged them, because she wanted so much to pick berries and to see the forest. So at last the old people let her go. They gave her a little basket, and a piece of pie.")],
 [N("Off ran the girls with the Snow-Maiden, hand in hand. But when they came to the forest and saw all the berries, they forgot everything else. They ran off this way and that, picking berries, and calling to one another across the trees.")],
 [S("7_tree"), N("They picked a great many berries, but they lost the Snow-Maiden in the forest. She called, and nobody answered. The poor little girl began to cry. She went to look for the path, and only got more lost. So she climbed up into a tree, and she called out:"), Q(SN, "“Hallo-o! Hallo-o!”")],
],
"V": [
 [S("8_bear"), N("Then she heard twigs crackling, and bushes bending. A big brown bear came by, and he asked her:"), Q(BE, WHY)],
 [Q(SN, SAID)],
 [Q(BE, "“Come down,” said the bear. “I will take you home.”")],
 [Q(SN, "“No, bear,” answered the Snow-Maiden. “I will not go with you. I am afraid you will eat me.”")],
 [S("8b_wolf"), N("The bear went away. Then a grey wolf came running, and he asked her:")],
 [Q(WO, WHY)],
 [Q(SN, SAID)],
 [Q(WO, "“Come down,” said the wolf. “I will take you home.”")],
 [Q(SN, "“No, wolf, I will not go with you. I am afraid you will eat me.”")],
 [S("8c_fox"), N("The wolf went away. Then Mistress Fox came walking, and she asked her:")],
 [Q(FX_, WHY)],
 [Q(SN, SAID)],
 [Q(FX_, "“Oh, you beauty! Oh, you clever girl! Oh, you poor little thing! Come down quickly, and I will take you home!”")],
 [Q(SN, "“No, fox. Your words are sweet, but I do not trust them. You would lead me to the wolf, and give me to the bear. I will not go with you!”")],
 [N("The fox walked round and round the tree. She looked up at the Snow-Maiden, and tried to coax her down. But the little girl would not come.")],
],
"VI": [
 [S("9_zhuchka"), N("Then, far away in the forest, a dog began to bark."), Q(DG, "“Woof, woof, woof!”"), N("And the Snow-Maiden cried out:")],
 [Q(SN, "“Hallo-o, Zhuchka dear! Hallo-o, my darling! I am here, the Snow-Maiden, rolled from the snow of spring, and warmed by the sun of spring. My friends asked me from Grandfather and Grandmother, took me to the forest for berries, and left me here. The bear wanted to carry me off, but I did not go with him. The wolf wanted to lead me away, but I would not. The fox wanted to coax me down, but I was not fooled. But with you, Zhuchka, I will go!”")],
 [N("When the fox heard the dog barking, she swished her bushy tail, and away she went!")],
 [N("The Snow-Maiden climbed down from the tree. Zhuchka ran up to her, and kissed her, and licked her whole little face. Then she set off to lead her home.")],
 [N("The bear stood behind a stump. The wolf stood in a clearing. The fox crept about in the bushes.")],
 [N("But Zhuchka barked and barked, and all of them were afraid of her, and not one dared to come near.")],
],
"VII": [
 [S("10_home"), N("So they came home. The old man and the old woman cried for joy. They gave the Snow-Maiden a drink, and food to eat, and they put her to bed, and tucked her in under a little blanket. And they sang her song once more:")],
 [Q(O, SONG1)],
 [Q(O, SONG2)],
 [N("And Zhuchka was forgiven. They gave her warm milk, and took her back into their hearts. They put her in her old place again, to guard the yard.")],
],
}
NAMES = {"I": "The Snowball", "II": "The Snow-Maiden", "III": "Zhuchka and the Fox", "IV": "The Berries", "V": "Up in the Tree", "VI": "Zhuchka Comes", "VII": "Home Again"}
KEYS = list(PARTS)
assert sum(len(v) for v in PARTS.values()) == len(ru) == 42, sum(len(v) for v in PARTS.values())

T, S_, rows, scenes, cnt, pos = {}, [], [], [], 0, 0
def add(part, pi, items):
    global cnt
    for s, t in items:
        if s == "SCENE": scenes.append((cnt + 1, t)); continue
        cnt += 1; rows.append({"id": cnt, "part": part, "paragraph": pi, "speaker": s, "text": t})
for pi, par in enumerate(INTRO):
    add("I", 0, par)
for part in KEYS:
    T[part] = []; S_.append({"part": part, "paragraphs": ru[pos:pos + len(PARTS[part])], "other_blocks": []}); pos += len(PARTS[part])
    for pi, par in enumerate(PARTS[part], 1):
        T[part].append(" ".join(t for s, t in par if s != "SCENE"))
        add(part, pi, par)
add("VII", 5, OUTRO)
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S_, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("The_Girl_Snow_Maiden_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(sc, open("scenes.json", "w"), indent=1)
with open("The_Girl_Snow_Maiden_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.9, "lang": "en-gb"},
           "OLDMAN": {"voice": "bm_fable", "speed": 0.88, "lang": "en-gb"},
           "OLDWOMAN": {"voice": "bf_isabella", "speed": 0.85, "lang": "en-gb"},
           "SNOW": {"voice": "bf_emma", "speed": 0.97, "lang": "en-gb"},
           "FOX": {"voice": "bf_isabella", "speed": 1.05, "lang": "en-gb"},
           "BEAR": {"voice": "bm_lewis", "speed": 0.82, "lang": "en-gb"},
           "WOLF": {"voice": "bm_daniel", "speed": 0.88, "lang": "en-gb"},
           "DOG": {"voice": "bm_daniel", "speed": 1.1, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)
w = sum(len(r["text"].split()) for r in rows)
print(len(rows), "rows,", w, "English words, about", round(w / 150, 1), "min at 150 wpm;", {k: sum(len(t.split()) for t in v) for k, v in T.items()}, "scenes", len(sc))
