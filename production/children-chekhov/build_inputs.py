#!/usr/bin/env python3
"""Children (Chekhov): the English text (written by hand, paragraph for paragraph with the Russian), source_clean.json, the voice script,
the scene list and the voices. Reads raw/clean.json (made by clean_src.py from the Wikisource wikitext)."""
import json
ru = json.load(open("raw/clean.json", encoding="utf-8"))
SIZES = [14, 28, 23]
assert len(ru) == sum(SIZES), len(ru)

def N(t): return ("NARRATOR", t)
def Q(s, t): return (s, t)
def S(art): return ("SCENE", art)
GR, AN, SO, AL, AD, VA = "GRISHA", "ANYA", "SONYA", "ALYOSHA", "ANDREI", "VASYA"

PARTS = {
"I": [
 [S("1_table"), N("Papa, Mama and Aunt Nadya are not at home. They have gone to a christening, at the house of that old officer who rides a little grey horse. While they are away, Grisha, Anya, Alyosha, Sonya and the cook's son Andrei sit in the dining room at the dinner table and play lotto. To tell the truth, it is high time they were in bed; but how can anyone sleep without hearing from Mama what the baby at the christening was like, and what they had for supper? The table, lit by a hanging lamp, is dotted with numbers, nutshells, scraps of paper and bits of glass. In front of each player lie two cards and a little heap of glass counters for covering the numbers. In the middle of the table a saucer gleams white, with five one-kopeck coins in it. Beside the saucer are a half-eaten apple, a pair of scissors, and a plate where the nutshells are ordered to be put. The children play for money. The stake is a kopeck. The rule is that anyone who cheats is sent away at once. There is nobody in the dining room except the players. Nurse Agafya Ivanovna is sitting downstairs in the kitchen, teaching the cook how to cut cloth, and the elder brother, Vasya, a schoolboy in the fifth form, is lying on the sofa in the drawing room, bored.")],
 [S("2_greedy"), N("They play with passion. The greatest passion is written on Grisha's face. He is a small boy of nine, with a closely shaven head, plump cheeks and thick, shiny lips. He is already in the preparatory class at school, and so he counts as grown-up and the cleverest. He plays purely for the money. If there were no kopecks on the saucer, he would have been asleep long ago. His brown eyes dart anxiously and jealously over his partners' cards. The fear that he may not win, envy, and money calculations, all crowding into his shaven head, will not let him sit quietly or keep his mind on the game. He fidgets as if he were sitting on pins. When he wins, he greedily snatches up the money and hides it in his pocket at once. His sister Anya, a girl of eight, with a pointed chin and clever, shining eyes, is also afraid that somebody else may win. She blushes, turns pale, and watches the players closely. The kopecks do not interest her. For her, luck in the game is a matter of pride."),
  S("3_calm"), N("Their other sister, Sonya, a girl of six, with a curly head and the complexion that is found only in very healthy children, in expensive dolls and on boxes of sweets, plays lotto for the sake of the playing itself. Tenderness is spread all over her face. Whoever wins, she laughs just the same and claps her hands. Alyosha, a plump, round little fatty, puffs and snorts and stares at the cards. He has neither greed nor pride. They do not drive him from the table, they do not put him to bed, and for that he is thankful. To look at him he is placid, but in his soul he is a thorough rascal. He sat down not so much for the lotto as for the quarrels that are bound to happen in any game. He is terribly pleased when someone hits or scolds someone else. He has needed to run off somewhere for quite a while, but he does not leave the table for a minute, afraid that without him his counters and kopecks will be stolen. Since he knows only the units and the numbers that end in noughts, Anya covers the numbers for him. The fifth partner, the cook's son Andrei, a swarthy, sickly boy in a cotton shirt, with a copper cross on his chest, stands quite still and gazes dreamily at the numbers. Winning, and other people's success, leave him cold, because he is wholly absorbed in the arithmetic of the game, in its simple philosophy: how many different numbers there are in this world, and how is it that they do not get mixed up!")],
 [N("They all call the numbers in turn, except Sonya and Alyosha. Since the numbers are always the same, practice has produced many names and funny nicknames for them. Seven, for instance, is called “the poker”, eleven “the sticks”, seventy-seven “Semyon Semyonych”, ninety “grandfather”, and so on. The game goes briskly.")],
 [S("4_cockroach"), Q(GR, "“Thirty-two!”"), N("shouts Grisha, pulling yellow barrels out of his father's cap."), Q(GR, "“Seventeen! The poker! Twenty-eight, we're mowing hay!”")],
 [N("Anya sees that Andrei has missed twenty-eight. At any other time she would have pointed it out to him, but now, when her pride lies on the saucer together with the kopeck, she is triumphant.")],
 [Q(GR, "“Twenty-three!”"), N("Grisha goes on."), Q(GR, "“Semyon Semyonych! Nine!”")],
 [Q(SO, "“A cockroach, a cockroach!”"), N("Sonya cries out, pointing at a cockroach running across the table."), Q(SO, "“Ah!”")],
 [Q(AL, "“Don't hit it,”"), N("says Alyosha in his deep voice."), Q(AL, "“It may have children...”")],
 [N("Sonya follows the cockroach with her eyes and thinks of its children: what tiny little cockroaches they must be!")],
 [Q(GR, "“Forty-three! One!”"), N("Grisha goes on, suffering at the thought that Anya already has two rows with only one number missing."), Q(GR, "“Six!”")],
 [Q(SO, "“Game! I have the game!”"), N("cries Sonya, rolling her eyes coquettishly and laughing.")],
 [N("The partners' faces grow long.")],
 [Q(GR, "“Check it!”"), N("says Grisha, looking at Sonya with hatred.")],
 [N("As the eldest and the cleverest, Grisha has taken the deciding vote for himself. What he wants is what is done. They check Sonya for a long time and carefully, and, to the great regret of her partners, it turns out that she has not cheated. The next game begins.")],
],
"II": [
 [Q(AN, "“And what I saw yesterday!”"), N("says Anya, as if to herself."), Q(AN, "“Philip Philipych turned his eyelids inside out, and his eyes went red and terrible, like an evil spirit's.”")],
 [Q(GR, "“I saw it too,”"), N("says Grisha."), Q(GR, "“Eight! And in our class there is a boy who can move his ears. Twenty-seven!”")],
 [N("Andrei raises his eyes to Grisha, thinks, and says:")],
 [Q(AD, "“I can move my ears too...”")],
 [Q(GR, "“Go on, then, move them!”")],
 [N("Andrei moves his eyes, his lips and his fingers, and it seems to him that his ears are moving. Everyone laughs.")],
 [Q(SO, "“He is not a nice man, that Philip Philipych,”"), N("sighs Sonya."), Q(SO, "“Yesterday he came into our nursery, and I was in just my chemise... And I felt so improper!”")],
 [Q(GR, "“Game!”"), N("Grisha suddenly cries out, snatching the money from the saucer."), Q(GR, "“I have the game! Check it, if you like!”")],
 [N("The cook's son raises his eyes and turns pale.")],
 [Q(AD, "“Then I can't play any more,”"), N("he whispers.")],
 [Q(GR, "“Why not?”")],
 [Q(AD, "“Because... because I haven't any more money.”")],
 [Q(GR, "“Without money you can't!”"), N("says Grisha.")],
 [N("Andrei, just in case, searches his pockets once more. Finding nothing in them but crumbs and a chewed pencil, he twists his mouth and begins to blink painfully. In a moment he will cry...")],
 [Q(SO, "“I'll put the stake in for you!”"), N("says Sonya, who cannot bear his tormented look."), Q(SO, "“Only mind you pay me back afterwards.”")],
 [N("The money is put in, and the game goes on.")],
 [S("5_window"), Q(AN, "“I think someone is ringing a bell somewhere,”"), N("says Anya, opening her eyes wide.")],
 [N("Everyone stops playing and stares, mouths open, at the dark window. Beyond the darkness the reflection of the lamp flickers.")],
 [Q(GR, "“You only imagined it.”")],
 [Q(AD, "“They only ring bells at night at the cemetery...”"), N("says Andrei.")],
 [Q(SO, "“And why do they ring them there?”")],
 [Q(AD, "“So that robbers don't get into the church. They are afraid of the ringing.”")],
 [Q(SO, "“And why would robbers want to get into a church?”"), N("asks Sonya.")],
 [Q(AD, "“Everyone knows why: to kill the watchmen!”")],
 [N("A minute passes in silence. They all look at one another, shiver, and go on with the game. This time Andrei wins.")],
 [Q(AL, "“He cheated,”"), N("says Alyosha in his deep voice, for no reason at all.")],
 [Q(AD, "“You're lying, I didn't cheat!”")],
 [N("Andrei turns pale, twists his mouth, and smack! he hits Alyosha on the head. Alyosha rolls his eyes angrily, jumps up, kneels on the table with one knee and, in his turn, smack! he hits Andrei on the cheek. Each gives the other another slap, and both begin to howl. Sonya, who cannot bear such horrors, begins to cry as well, and the dining room resounds with a howling in many voices. But do not think that this puts an end to the game. Before five minutes have passed the children are laughing again and talking peacefully. Their faces are tear-stained, but that does not stop them from smiling. Alyosha is even happy: there has been a quarrel!")],
],
"III": [
 [S("6_vasya"), N("Vasya, the fifth-form schoolboy, comes into the dining room. He looks sleepy and disappointed.")],
 [Q(VA, "“It is outrageous!”"), N("he thinks, watching Grisha feel the pocket where the kopecks jingle."), Q(VA, "“How can anyone give children money? And how can anyone let them play games of chance? A fine sort of education, I must say. Outrageous!”")],
 [N("But the children play so temptingly that he himself feels a wish to join them and try his luck.")],
 [Q(VA, "“Wait, I'll sit down to play as well,”"), N("he says.")],
 [Q(GR, "“Put in a kopeck!”")],
 [Q(VA, "“In a moment,”"), N("he says, rummaging in his pockets."), Q(VA, "“I haven't got a kopeck, but I have a rouble. I'll stake a rouble.”")],
 [Q(AN, "“No, no, no... put in a kopeck!”")],
 [Q(VA, "“You fools. A rouble is worth more than a kopeck, in any case,”"), N("explains the schoolboy."), Q(VA, "“Whoever wins can give me the change.”")],
 [Q(GR, "“No, please! Go away!”")],
 [N("The fifth-form boy shrugs his shoulders and goes to the kitchen to get some small change from the servants. There is not a kopeck in the kitchen.")],
 [Q(VA, "“In that case, change it for me,”"), N("he pesters Grisha, coming back from the kitchen."), Q(VA, "“I'll pay you for the change. You won't? Well, then, sell me ten kopecks for a rouble.”")],
 [N("Grisha squints suspiciously at Vasya: is it some trick, is it some kind of swindle?")],
 [Q(GR, "“I won't,”"), N("he says, holding on to his pocket.")],
 [N("Vasya begins to lose his temper. He scolds, calling the players blockheads and cast-iron brains.")],
 [Q(SO, "“Vasya, I'll put the stake in for you!”"), N("says Sonya."), Q(SO, "“Sit down!”")],
 [N("The schoolboy sits down and lays two cards in front of him. Anya begins to read out the numbers.")],
 [Q(GR, "“I dropped a kopeck!”"), N("Grisha suddenly announces in an excited voice."), Q(GR, "“Wait!”")],
 [N("They take down the lamp and crawl under the table to look for the kopeck. Their hands grab at spit and nutshells, they bump their heads, but they do not find the kopeck. They begin to search again, and search until Vasya tears the lamp out of Grisha's hands and puts it back in its place. Grisha goes on searching in the dark.")],
 [N("But at last the kopeck is found. The players sit down at the table and want to go on with the game.")],
 [Q(AL, "“Sonya is asleep!”"), N("announces Alyosha.")],
 [S("8_bed"), N("Sonya, her curly head laid on her arms, is sleeping sweetly, peacefully and soundly, as though she had fallen asleep an hour ago. She fell asleep without meaning to, while the others were looking for the kopeck.")],
 [Q(AN, "“Come, lie down on Mama's bed!”"), N("says Anya, leading her out of the dining room."), Q(AN, "“Come along!”")],
 [N("They all lead her away in a crowd, and in some five minutes Mama's bed is a curious sight. Sonya is asleep. Beside her Alyosha is snoring softly. With their heads on the others' legs, Grisha and Anya are asleep. And the cook's son Andrei has settled down there too, while he was at it. Around them lie the kopecks, which have lost their power until the next game. Good night!")],
],
}
NAMES = {"I": "Lotto at the Table", "II": "Ears, Bells and Slaps", "III": "Vasya's Rouble"}
KEYS = list(PARTS)
assert [len(v) for v in PARTS.values()] == SIZES, [len(v) for v in PARTS.values()]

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
# the spoken opening line (title) is not part of the translation
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "Children. A story by Anton Chekhov, 1886."})
for i, r in enumerate(rows, 1): r["id"] = i
scenes = [(i + 1, a) for i, a in scenes]   # the title row shifted every id by one
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S_, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("Children_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
json.dump(sc, open("scenes.json", "w"), indent=1)
with open("Children_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.92, "lang": "en-gb"},
           "GRISHA": {"voice": "bm_fable", "speed": 1.1, "lang": "en-gb"},
           "ANYA": {"voice": "bf_isabella", "speed": 1.02, "lang": "en-gb"},
           "SONYA": {"voice": "bf_emma", "speed": 1.12, "lang": "en-gb"},
           "ALYOSHA": {"voice": "bm_daniel", "speed": 0.78, "lang": "en-gb"},
           "ANDREI": {"voice": "bm_lewis", "speed": 1.0, "lang": "en-gb"},
           "VASYA": {"voice": "bm_daniel", "speed": 1.0, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)
w = sum(len(r["text"].split()) for r in rows)
print(len(rows), "rows,", w, "English words, about", round(w / 150, 1), "min at 150 wpm;", {k: sum(len(t.split()) for t in v) for k, v in T.items()}, "scenes", len(sc))
# cumulative minutes at each scene start (150 wpm), to check the 2-4 minute rule
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
print([(s["art"], round(cum[s["id"]] / 150, 1)) for s in sc])
