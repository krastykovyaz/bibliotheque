#!/usr/bin/env python3
"""Moroz Ivanovich: the English text (written by hand for children, paragraph for paragraph), source_clean.json, the voice script,
the scene list and the voices. Reads raw/clean.json (made by clean_src.py from the Wikisource wikitext)."""
import json, re
d = json.load(open("raw/clean.json", encoding="utf-8"))
P = [p.replace("ќ", "к") for p in d["paras"]]
a, b = P[0].split(" А Ленивица между тем", 1)
ru = [d["epigraph"], a, "А Ленивица между тем" + b] + P[1:]
assert len(ru) == 74, len(ru)

def N(t): return ("NARRATOR", t)
def Q(s, t): return (s, t)
def S(art): return ("SCENE", art)
R, L, M, NA = "RUKODELNITSA", "LENIVITSA", "MOROZ", "NANNY"

PARTS = {
"I": [
 [N("Nothing comes to us for free, without hard work. That is why people have always said so.")],
 [N("Once upon a time, in one little house, two girls lived with their old nurse. One girl was called Rukodelnitsa, which means a girl who is clever with her hands. The other was called Lenivitsa, which means a girl who is lazy. Rukodelnitsa was a bright little girl. She got up early and dressed herself, without any help from the nurse. As soon as she was out of bed, she set to work. She lit the stove, she mixed the dough for the bread, she swept the floor, she fed the rooster, and then she went to the well for water.")],
 [S("2_lazy"), N("Lenivitsa, meanwhile, lay in her little bed. The church bells had been ringing for a long time, and she was still stretching and rolling from side to side. When she was tired of lying down, she would say sleepily:"), Q(L, "“Nurse, put on my stockings. Nurse, tie my shoes.”"), N("And then:"), Q(L, "“Nurse, is there a little bun for me?”"), N("At last she got up, hopped about a bit, and sat down at the window to count the flies: how many flew in, and how many flew out. When she had counted them all, she did not know what to do with herself. She did not want to sleep, and she did not want to eat, and she was even tired of counting flies. So she sat there and cried, and complained to everyone that she was bored, as if it were somebody else's fault.")],
 [N("Rukodelnitsa came back from the well and poured the water through a strainer into the jugs. She was a very clever girl. If the water was not clear, she rolled a sheet of paper into a cone, put a few bits of coal and some coarse sand in it, and set it in the jug. The water ran through the sand and the coal and dripped into the jug as clean as crystal. Then she knitted stockings, or sewed shirts, and she hummed a little work song. She was never bored, because she never had time to be: first one thing, then another, and look, it was already evening, and the day was gone.")],
],
"II": [
 [S("3_well"), N("One day Rukodelnitsa had a bit of trouble. She went to the well for water and let the bucket down on its rope. But the rope snapped, and the bucket fell into the well! What could she do? Poor Rukodelnitsa burst into tears and went to tell the nurse about her misfortune. The nurse, whose name was Praskovya, was strict and cross.")],
 [Q(NA, "“You made the trouble, so you must mend it. You dropped the bucket, so you must fetch it out.”")],
 [N("There was nothing to be done. Poor Rukodelnitsa went back to the well, took hold of the rope, and climbed down it to the very bottom.")],
 [S("4_magic"), N("And there a wonder happened to her. She had hardly got down when she saw a stove in front of her, and in the stove sat a little pie, so rosy and golden. The pie sat there looking about and saying:")],
 [Q("PIE", "“I am quite ready, I am nicely browned, with sugar and raisins I am crowned. Whoever takes me from the stove, with me shall go.”")],
 [N("Rukodelnitsa did not wait a moment. She seized the little shovel, took the pie out of the stove, and tucked it safely inside her coat.")],
 [N("She walked on. In front of her was a garden, and in the garden stood a tree, and on the tree hung golden apples. The little apples rustled their leaves and talked among themselves:")],
 [Q("APPLES", "“We are apples, ripe and round. The roots of the tree have fed us, and cold clear water has washed us. Whoever shakes us from the tree, will take us home with them.”")],
 [N("Rukodelnitsa went up to the tree and shook a branch, and the golden apples came tumbling down into her apron.")],
],
"III": [
 [S("5_frost"), N("Rukodelnitsa walked on. And there in front of her sat old Moroz Ivanovich, white as snow from head to foot. He sat on a bench made of ice and nibbled snowballs. When he shook his head, frost fell from his hair, and when he breathed out, thick white steam rolled across the ground.")],
 [N("“Ah!” he said."), Q(M, "“Good day to you, Rukodelnitsa! Thank you for bringing me a pie. It is a very long time since I had anything hot to eat.”")],
 [N("Then he sat her down beside him, and together they ate the little pie for breakfast, and the golden apples for pudding.")],
 [N("Then Moroz Ivanovich said:"), Q(M, "“I know why you have come. You let your bucket fall into my cold well. I will give it back to you, but you must serve me for three days. If you are clever, it will be the better for you. If you are lazy, it will be the worse. And now,” he added, “an old man like me needs a rest. Go and make my bed, and be sure to shake up the feather bed well.”")],
 [S("6_palace"), N("Rukodelnitsa did as she was told. They went into his house. The house of Moroz Ivanovich was made of ice: the doors, the windows and the floor were all ice, and the walls were decorated with little snow stars. The sun shone on them, and everything in the house sparkled like diamonds. On the bed, instead of a feather bed, lay soft fluffy snow. It was cold, but there was nothing to be done. Rukodelnitsa began to shake up the snow, so that the old man would sleep soft. Meanwhile her poor hands grew stiff and her fingers turned white, like the hands of poor people who wash clothes in a hole in the ice in winter. It is cold, the wind blows in their faces, the washing freezes as hard as a board, but there is nothing to be done, and the poor people go on working.")],
 [Q(M, "“Never mind,” said Moroz Ivanovich. “Just rub your fingers with snow, and they will be warm again. I am a kind old man, you know. Come and see what wonders I have.”")],
],
"IV": [
 [S("7_sprouts"), N("He lifted up his snowy feather bed and the blanket, and Rukodelnitsa saw green grass pushing up beneath it. She felt sorry for the little blades of grass.")],
 [Q(R, "“You say you are a kind old man,” she said. “Then why do you keep the green grass under your snowy bed, and do not let it out into God's bright world?”")],
 [Q(M, "“I do not let it out because the time has not come yet. The grass is not strong enough. A good farmer sowed it in the autumn, and it sprouted. If it had grown tall, the winter would have caught it, and by summer it would not have ripened. So I covered the young green shoots with my snowy feather bed, and I lie on top of them myself, so that the wind does not blow the snow away. Then spring will come, and the snow bed will melt, and the grass will grow into ears of corn. After that the grain will come, and the farmer will gather it and take it to the mill. The miller will grind it into flour, and from the flour you, Rukodelnitsa, will bake your bread.”")],
 [Q(R, "“Tell me, Moroz Ivanovich,” said Rukodelnitsa, “why do you sit in the well?”")],
 [Q(M, "“I sit in the well because spring is coming,” said Moroz Ivanovich. “I begin to feel too warm. And you know that even in summer it is cool in a well. That is why the water is so cold, even in the hottest weather.”")],
 [S("8_window"), Q(R, "“And why, Moroz Ivanovich,” asked Rukodelnitsa, “do you walk along the streets in winter and knock on the windows?”")],
 [Q(M, "“I knock on the windows,” answered Moroz Ivanovich, “so that people do not forget to light their stoves, and to close the chimney at the right time. There are careless people who light the stove, but forget to close the chimney, or close it too soon, while there are still hot embers glowing. Then the room fills with bad smoke, and people get headaches and feel dizzy. They can even become very ill. And I knock on the windows for another reason too. I want people to remember, when they are sitting in a warm room or putting on a warm coat, that there are poor children in the world who are cold in winter. They have no warm coats, and no money to buy firewood. So I knock on the window to remind people to help the poor.”")],
 [N("Then good Moroz Ivanovich stroked Rukodelnitsa on the head, and lay down to sleep on his snowy bed.")],
],
"V": [
 [S("9_dinner"), N("Meanwhile Rukodelnitsa tidied the whole house. She went to the kitchen and cooked the dinner. She mended the old man's coat and darned his shirts.")],
 [N("When the old man woke up, he was very pleased and thanked her. Then they sat down to dinner. The table was splendid, and best of all was the ice cream, which the old man had made himself.")],
 [N("So Rukodelnitsa lived with Moroz Ivanovich for three whole days.")],
 [N("On the third day Moroz Ivanovich said to her:")],
 [Q(M, "“Thank you, my clever girl. You have made an old man very happy, and I will not stay in your debt. You know that people are paid for their work. So here is your bucket, and I have put a whole handful of silver coins into it. And here, to remember me by, is a little diamond to pin your kerchief.”")],
 [N("Rukodelnitsa thanked him, pinned on the diamond, took her bucket, went back to the well, caught hold of the rope, and climbed out into God's bright world.")],
 [S("10_rooster"), N("She had hardly begun to walk toward the house when the rooster, which she always fed, saw her. He was so glad that he flew up on the fence and crowed:")],
 [Q("ROOSTER", "“Cock-a-doodle-doo, cock-a-doodle-doo! Rukodelnitsa's bucket is full of coins for you!”")],
 [N("When Rukodelnitsa came home and told everything that had happened to her, the nurse was amazed. Then she said:")],
],
"VI": [
 [S("11_refuses"), Q(NA, "“There, Lenivitsa, you see what people get for good work. Go to the old man and serve him. Tidy his room, cook in his kitchen, mend his clothes and darn his shirts, and you too will earn a handful of coins. They will come in useful, because we have very little money for the holiday.”")],
 [N("Lenivitsa did not like the idea of going to work for the old man at all. But she did want the coins, and she wanted the diamond pin too.")],
 [N("So, following Rukodelnitsa's example, Lenivitsa went to the well, took hold of the rope, and plop, down she fell to the very bottom.")],
 [N("She looked, and there in front of her was a stove, and in the stove sat a little pie, so rosy and golden. It sat there looking about and saying:")],
 [Q("PIE", "“I am quite ready, I am nicely browned, with sugar and raisins I am crowned. Whoever takes me, with me shall go.”")],
 [N("And Lenivitsa answered him:")],
 [Q(L, "“Oh, yes, of course! I am not going to tire myself out, lifting a shovel and reaching into the stove. If you want to come out, jump out yourself.”")],
 [N("She went on. In front of her was a garden, and in the garden stood a tree, and on the tree hung golden apples. The little apples rustled their leaves and talked among themselves:")],
 [Q("APPLES", "“We are apples, ripe and round. The roots of the tree feed us, and cold clear dew washes us. Whoever shakes us from the tree, will take us home with them.”")],
 [Q(L, "“Oh, yes, of course!” answered Lenivitsa. “I am not going to tire myself out, raising my little arms and pulling the branches. I shall pick you up when you fall down by yourselves.”")],
 [S("12_lazy_frost"), N("And Lenivitsa walked right past them. So she came to Moroz Ivanovich. The old man sat just as before, on his bench of ice, nibbling snowballs.")],
 [Q(M, "“What do you want, girl?” he asked.")],
 [Q(L, "“I have come to serve you,” answered Lenivitsa, “and to be paid for it.”")],
 [Q(M, "“You speak sensibly, girl,” answered the old man. “Work should be paid for. But let us see how good your work will be. Go and shake up my feather bed, then cook the dinner, and mend my clothes, and darn my shirts.”")],
],
"VII": [
 [S("13_bed"), N("Lenivitsa went off, and on the way she thought:")],
 [Q(L, "“Am I going to tire myself out and freeze my fingers? Maybe the old man will not notice, and will go to sleep on a bed that is not shaken up.”")],
 [N("And the old man really did not notice, or he pretended not to notice. He lay down and went to sleep, and Lenivitsa went to the kitchen.")],
 [S("14_kitchen"), N("She came to the kitchen and did not know what to do. She loved to eat, but she had never once wondered how dinner was made, and she was too lazy to look and see.")],
 [N("She looked around. Before her lay greens, and meat, and fish, and vinegar, and mustard, and sour kvass, everything in a row. She thought and thought. Then she cleaned the greens in a hurry, cut up the meat and the fish, and, so as not to give herself too much trouble, she put everything in one pot just as it was, washed or not washed: the greens, the meat, the fish, the mustard, the vinegar, and she even poured in some kvass. And she thought to herself: “Why should I tire myself out cooking each thing separately? It will all be together in the stomach anyway.”")],
 [N("Then the old man woke up and asked for his dinner. Lenivitsa dragged the pot over to him just as it was, without even laying a tablecloth. Moroz Ivanovich tasted it and made a face, and sand crunched between his teeth.")],
 [Q(M, "“You are a fine cook,” he said with a smile. “Let us see how your other work goes.”")],
 [N("Lenivitsa tasted the dinner and spat it out at once, she felt quite sick. The old man groaned a little, and then he began to cook himself, and made a splendid dinner, so splendid that Lenivitsa licked her fingers, eating the food somebody else had cooked.")],
 [N("After dinner the old man lay down to rest again, and reminded Lenivitsa that his coat was not mended and his shirts were not darned.")],
 [S("15_needle"), N("Lenivitsa sulked, but there was nothing to be done. She began to look through the clothes. And here was another trouble. She had worn clothes all her life, but she had never asked how they were sewn. She picked up a needle, pricked herself because she was not used to it, and threw it down.")],
 [N("And the old man, again, seemed to notice nothing. He called Lenivitsa to supper and then put her to bed.")],
 [N("And Lenivitsa was pleased. She thought to herself:")],
 [Q(L, "“Perhaps it will pass like this. It was silly of my sister to work so hard. The old man is kind, and he will give me the coins for nothing.”")],
],
"VIII": [
 [S("16_ingot"), N("On the third day Lenivitsa came to Moroz Ivanovich and asked him to let her go home and to pay her for her work.")],
 [Q(M, "“And what work was that?” asked the old man. “If we are going to speak the truth, you ought to pay me, because you did not work for me. I served you.”")],
 [Q(L, "“Oh, indeed!” answered Lenivitsa. “I lived with you for three whole days.”")],
 [Q(M, "“Do you know, my dear, what I shall tell you? Living in a place and serving in a place are not the same thing, and one kind of work is not the same as another. Remember that. It will be useful to you in the future. But still, if your conscience does not trouble you, I will pay you. As your work was, so your pay shall be.”")],
 [N("With these words Moroz Ivanovich gave Lenivitsa a very big bar of silver in one hand, and a very big diamond in the other. Lenivitsa was so delighted that she seized them both and ran home without even thanking the old man.")],
 [N("She came home and began to boast.")],
 [S("17_melting"), Q(L, "“Look what I have earned! Not a handful of little coins, like my sister, and not a tiny diamond, but a whole bar of silver, see how heavy it is, and a diamond almost as big as my fist! We can buy new clothes for the holiday with this...”")],
 [N("She had not finished speaking when the silver bar melted and ran down onto the floor. It was nothing but quicksilver, which had frozen in the great cold. At the same time the diamond began to melt too, and the rooster jumped on the fence and crowed out loud:")],
 [Q("ROOSTER", "“Cock-a-doodle-doo, cock-a-doodle-doo! In Lenivitsa's hand is an icicle, that is all that is true!”")],
 [S("18_grandpa"), N("And now, my dear children, think about it and guess: what in this story is true and what is not true; what was said plainly and what was said slyly; what was a joke, what a lesson, and what a hint. And remember, too, that not every work and every good deed is rewarded. Sometimes the reward comes unexpectedly, because work and goodness are good in themselves and useful in everything. That is how God has arranged it. Only do not leave another person's goodness and work without a reward. And for now, your reward is learning and obedience.")],
 [N("And meanwhile, do not forget old Grandfather Irenei, who has prepared many more stories for you. Only let the old man gather his strength and his health for the spring.")],
],
}
NAMES = {"I": "The Two Girls", "II": "The Well", "III": "Moroz Ivanovich", "IV": "The Questions", "V": "Three Days", "VI": "Lenivitsa Goes", "VII": "The Dinner", "VIII": "The Reward"}
KEYS = list(PARTS)
assert sum(len(v) for v in PARTS.values()) == len(ru) == 74, sum(len(v) for v in PARTS.values())

T, S_, rows, scenes, cnt = {}, [], [], [], 0
pos = 0
for part in KEYS:
    T[part] = []; S_.append({"part": part, "paragraphs": ru[pos:pos + len(PARTS[part])], "other_blocks": []}); pos += len(PARTS[part])
    for pi, par in enumerate(PARTS[part], 1):
        T[part].append(" ".join(t for s, t in par if s != "SCENE"))
        for s, t in par:
            if s == "SCENE":
                scenes.append((cnt + 1, t)); continue
            cnt += 1
            rows.append({"id": cnt, "part": part, "paragraph": pi, "speaker": s, "text": t})
# the dialogue is a separate paragraph in the source; the narrator's "he said" tags stay in the same paragraph as the speech
# the opening line (title) is spoken but is not part of the translation
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "Moroz Ivanovich. A fairy tale by Vladimir Odoevsky, 1841."})
for i, r in enumerate(rows, 1): r["id"] = i
scenes = [(i + 1, a) for i, a in scenes]   # the title row shifted every id by one
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S_, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("Moroz_Ivanovich_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
json.dump(sc, open("scenes.json", "w"), indent=1)
with open("Moroz_Ivanovich_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.92, "lang": "en-gb"},
           "RUKODELNITSA": {"voice": "bf_emma", "speed": 0.97, "lang": "en-gb"},
           "LENIVITSA": {"voice": "bf_isabella", "speed": 0.95, "lang": "en-gb"},
           "NANNY": {"voice": "bf_isabella", "speed": 0.85, "lang": "en-gb"},
           "MOROZ": {"voice": "bm_fable", "speed": 0.88, "lang": "en-gb"},
           "PIE": {"voice": "bm_daniel", "speed": 1.05, "lang": "en-gb"},
           "APPLES": {"voice": "bm_lewis", "speed": 1.0, "lang": "en-gb"},
           "ROOSTER": {"voice": "bm_daniel", "speed": 1.12, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)
w = sum(len(r["text"].split()) for r in rows)
print(len(rows), "rows,", w, "English words, about", round(w / 150, 1), "min at 150 wpm;", {k: sum(len(t.split()) for t in v) for k, v in T.items()}, "scenes", len(sc))
