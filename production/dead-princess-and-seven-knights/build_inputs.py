#!/usr/bin/env python3
"""The Tale of the Dead Princess and the Seven Knights (Pushkin, 1833): the English verse (written by hand for children, paragraph for paragraph
against stanza groups of the Russian), source_clean.json (Russian lines kept as lines), the voice script, the scene list and the voices.
Reads raw/clean.json (made by clean_src.py from the Wikisource wikitext). Each paragraph = (anchor = first Russian words, [pieces]);
a piece is (speaker, "line\\nline..."), or ("SCENE", picture)."""
import json
d = json.load(open("raw/clean.json", encoding="utf-8"))["lines"]
assert len(d) == 552

def N(t): return ("NARRATOR", t)
def S(art): return ("SCENE", art)
Q, M, P, K, Y, SUN, MOON, WIND, C, NUN = "QUEEN", "MIRROR", "PRINCESS", "KNIGHT", "YELISEY", "SUN", "MOON", "WIND", "CHERNAVKA", "NUN"

ASK = "“Little mirror, tell me true,\nTell me all the truth, I pray:\nAm I the fairest in the world,\nThe rosiest and whitest, say?”"
PARTS = {
"I": [
 ("Царь с царицею простился", [S("1_window"), N("The Tsar kissed his queen goodbye\nAnd rode away beneath the sky.\nAt the window, all alone,\nShe sat and waited, still as stone.\nFrom dawn till dusk she watched the plain\nTill her eyes ached, but all in vain.\nNo dear one came. There was only snow,\nWhirling and swirling, to and fro,\nFalling on the fields all through,\nTill the whole wide world was white and new.")]),
 ("Девять месяцев проходит", [N("Nine months went by. On Christmas night\nGod sent a daughter, small and bright.\nAt dawn the Tsar came riding home,\nAfter so long a time to roam.\nThe queen looked up at him, and sighed,\nToo full of joy, and gently died.")]),
 ("Долго царь был неутешен", [N("The Tsar grieved long. But a year went by\nLike an empty dream, and by and by\nHe married again. The new queen was fair,\nTall and slender, with shining hair,\nClever, too, and lovely to see.\nBut proud she was, as proud could be,\nWilful and jealous, and vain as well.")]),
 ("Ей в приданое дано", [S("2_mirror"), N("Among her treasures was a mirror,\nA little magic mirror, that could talk.\nTo it alone she was kind and gay.\nShe joked with it in a friendly way,\nAnd, smiling at herself, she'd say:"), (Q, ASK), (M, "“You, O queen, are the fairest, true.\nNone is rosier or whiter than you.”")]),
 ("И царица хохотать", [N("Then the queen would laugh with glee,\nShrug her shoulders merrily,\nWink, and snap her fingers, and twirl,\nHands on her hips, in a proud little whirl,\nGazing and gazing into the glass.")]),
 ("Но царевна молодая", [N("But the young princess, quietly,\nGrew and grew, as sweet as can be,\nTill she bloomed, so fair and kind,\nWhite of face, with dark brows, and gentle of mind.\nA bridegroom soon was found for her:\nPrince Yelisey, a king's own son.\nThe matchmaker came, the Tsar said yes,\nAnd her wedding gifts were ready, no less:\nSeven market towns, and more,\nAnd a hundred and forty fine houses in store.")]),
],
"II": [
 ("На девичник собираясь", [S("4_shatter"), N("Before the wedding party, the queen\nDressed up in all her finest sheen,\nAnd asked her mirror once again:"), (Q, ASK), (M, "“You are lovely, that is true,\nBut the princess is lovelier than you,\nRosier, and whiter, too.”")]),
 ("Как царица отпрыгнёт", [N("The queen leapt up in a dreadful rage,\nStamped her foot, and slapped the glass, and said:"), (Q, "“You wicked mirror! You lie to spite me!\nHow can she be fairer than I?\nLook how she has grown! No wonder she is pale:\nHer mother sat and stared at the snow all day!”")]),
 ("Но скажи: как можно ей", [(Q, "“But tell me, how can she be lovelier than I?\nSay that I am the fairest,\nIn the whole kingdom, in the whole wide world!\nIs it not so?”"), N("But the mirror answered, calm and clear:"), (M, "“The princess is still the fairest here,\nStill the rosiest and the whitest.”")]),
 ("Делать нечего. Она", [N("There was nothing to be done. The queen,\nFull of dark envy, hot and keen,\nThrew the mirror under a bench,\nAnd called her maid, Chernavka, to her side.\nShe told her: “Take the princess deep\nInto the forest, and leave her there alone,\nTied to a pine tree, far from home.”")]),
 ("Чёрт ли сладит с бабой гневной", [S("5_forest"), N("Who can argue with an angry queen?\nSo Chernavka took the princess to the forest green,\nAnd led her so far, and so deep, that at last\nThe princess guessed what she had in mind,\nAnd was frightened, and begged:"), (P, "“Dear Chernavka, what have I done?\nPlease do not harm me, kind one!\nWhen I am queen, I will not forget.\nI will thank you, you will see.”")]),
 ("Та, в душе её любя", [N("But Chernavka loved her in her heart.\nShe did not tie her, nor do her harm.\nShe let her go, and said:"), (C, "“Do not grieve. God be with you.”"), N("And she went home. The queen cried out:"), (Q, "“Well? Where is that pretty girl?”"), (C, "“She stands alone in the wood,” said Chernavka,\n“Tied up tightly.\nShe will not suffer for long.”")]),
 ("И молва трезвонить стала", [S("7_yelisey"), N("Then the news rang out through the land:\nThe Tsar's daughter was lost! The poor Tsar grieved.\nAnd Prince Yelisey said a prayer,\nAnd rode away, to seek her everywhere:\nHis lovely bride, his own heart's friend,\nWhom he would search for to the end.")]),
],
"III": [
 ("Но невеста молодая", [S("8_house"), N("But the princess, lost, walked on and on\nThrough the forest, from the early dawn,\nAnd at last she came to a house.\nOut ran a dog, barking, then fell quiet,\nAnd wagged his tail, and began to play.\nShe went in through the gate. The yard was still.")]),
 ("Пёс бежит за ней", [N("The dog ran after her, kind and glad.\nShe climbed the steps, and took the ring,\nAnd the door swung softly open.\nShe found a bright room all around:\nBenches covered with rugs, and in the corner\nAn oak table, and a stove with tiles.\nShe saw that good people lived here.\nBut no one was to be seen.\nShe tidied the whole house, and lit a candle,\nAnd made the stove glow warm and bright,\nThen climbed up on the sleeping bench,\nAnd lay down quietly for the night.")]),
 ("Час обеда приближался", [S("10_welcome"), N("The dinner hour came near. Hoofbeats rang\nOut in the yard, and in came seven knights,\nSeven brothers, rosy and bearded.\nThe eldest said:"), (K, "“What a wonder! All is clean and bright.\nSomeone has tidied the house and waited for us.\nWho is it? Come out, show yourself,\nAnd be our friend, as is only right.\nIf you are an old man, be our uncle.\nIf a rosy lad, our brother true.\nIf an old lady, be our mother.\nIf a pretty maiden, be our sister, dear.”")]),
 ("И царевна к ним сошла", [N("The princess came down to them,\nBowed low, and, blushing, said she was sorry\nTo have come without being asked.\nBy her words, the knights knew at once\nThat she was a princess.\nThey sat her in the corner, and gave her a pie,\nAnd poured her a cup, and she would not drink.\nShe broke the pie, and took a little bite,\nAnd begged to rest, after her long way.\nThey led her up to a bright room,\nAnd left her there, to sleep until the light.")]),
],
"IV": [
 ("День за днём идёт, мелькая", [S("11_days"), N("Day after day went by, flashing past,\nAnd the young princess stayed in the forest,\nAnd she was not lonely, with the seven knights.\nBefore the early dawn, the brothers\nRode out together, to see the fields,\nTo shoot the grey ducks, and ride, and play,\nAnd the princess stayed at home, all day,\nTo cook, and sweep, and keep the house.\nShe never argued with them,\nAnd they never argued with her.\nSo the days went by, one after another.")]),
 ("Братья милую девицу", [S("12_proposal"), N("The brothers came to love the maiden.\nOne morning, at the break of day,\nAll seven came to her room.\nThe eldest said:"), (K, "“Maiden, you are a sister to us all.\nThere are seven of us, and we all love you,\nAnd each would gladly marry you.\nBut that cannot be. So, for heaven's sake,\nSettle it between us:\nBe the wife of one, and a kind sister to the rest.\nWhy do you shake your head?\nAre you refusing us?”")]),
 ("«Ой вы, молодцы честные", [N("The princess answered gently:"), (P, "“Dear brothers, honest and good,\nIf I lie, may I not leave this place alive.\nWhat can I do? I am promised.\nTo me you are all equal, brave and wise,\nAnd I love you all with all my heart.\nBut I am promised to another, forever.\nThe dearest to me is Prince Yelisey.”")]),
 ("Братья молча постояли", [N("The brothers stood in silence,\nAnd scratched their heads.\nThe eldest bowed and said:"), (K, "“To ask is no sin. Forgive us.\nIf that is so, we will not ask again.”"), (P, "“I am not angry,” she said softly.\n“And my refusal is no fault.”"), N("The suitors bowed, and quietly went away,\nAnd all together, as before,\nThey went on living, day by day.")]),
],
"V": [
 ("Между тем царица злая", [S("2_mirror"), N("Meanwhile the wicked queen\nCould not forgive the princess.\nShe sulked at her mirror for a long time,\nAnd then she remembered it,\nSat down before it, and her anger passed.\nShe preened herself again, and smiled, and said:"), (Q, ASK)]),
 ("И ей зеркальце в ответ", [(M, "“You are lovely, that is true,\nBut one lives far away from here,\nIn the green oak wood, with seven knights,\nAnd she is lovelier than you.”"), N("The queen flew at Chernavka in a rage:"), (Q, "“How dare you deceive me!”"), N("Chernavka told her everything.\nThe wicked queen was very angry,\nAnd she decided that, one way or another,\nShe would put an end to the princess.")]),
 ("Раз царевна молодая", [S("13_beggar"), N("One day the young princess,\nWaiting for her dear brothers,\nWas spinning, sitting by the window.\nSuddenly, under the porch, the dog\nBegan to bark, and she saw a poor old nun\nWalking in the yard, driving the dog off with a staff.\nThe princess called to her through the window:"), (P, "“Wait a little, granny, wait!\nI will scold the dog,\nAnd I will bring you something to eat.”"), N("The nun replied:"), (NUN, "“Oh, my dear child!\nThe horrid dog has nearly eaten me.\nLook how he fusses! Come out to me.”")]),
 ("Пёс ей под ноги", [N("The princess took some bread, and came out.\nBut the dog jumped in front of her feet,\nBarking, and would not let her near the old woman.\nHe was fiercer than a wild beast.\nThe princess said:"), (P, "“How strange! He must have slept badly.\nHere, catch!”"), N("And she threw the bread.\nThe old woman caught it, and said:"), (NUN, "“Thank you, and God bless you.\nAnd here is something for you. Catch!”"), N("And a ripe golden apple flew\nStraight toward the princess.\nThe dog leapt up and howled.\nBut the princess caught it in both hands.\nThe old woman said:"), (NUN, "“Just to pass the time, my dear, eat the apple.\nAnd thank you for the dinner.”"), N("She bowed, and vanished.")]),
 ("И с царевной на крыльцо", [S("14_apple"), N("The dog ran with the princess to the porch,\nAnd looked sadly into her face, and howled,\nAs if his dog's heart ached,\nAs if he wanted to say: “Drop it!”\nBut she only petted him gently.")]),
 ("Подождать она хотела", [(P, "“What is it, Sokolko? What is wrong with you?\nLie down!”"), N("She went in, quietly closed the door,\nSat down by the window with her spinning,\nAnd waited for the knights.\nBut she kept looking at the apple.\nIt was full of ripe juice,\nSo fresh, so sweet, so rosy and golden,\nAs if filled with honey.\nThe seeds showed through.\nShe meant to wait until dinner, but she could not.\nShe took the apple in her hand,\nLifted it to her little red lips,\nAnd took a gentle bite.\nShe swallowed a little piece.\nThen suddenly she swayed, hardly breathing,\nHer white hands dropped, the apple fell,\nHer eyes closed, and she lay down,\nWith her head on the bench, under the icons,\nAnd became quiet, and did not stir.")]),
],
"VI": [
 ("Братья в ту пору домой", [S("15_asleep"), N("At that very time the brothers\nWere riding home together.\nThe dog ran toward them, howling,\nAnd showed them the way to the house.\nThe brothers said: “This is not good.\nWe shall not escape sorrow.”\nThey galloped up, and came in, and gasped.\nThe dog rushed to the apple, barking,\nSwallowed it, fell down, and was gone.\nThe apple must have been poisoned.")]),
 ("Перед мертвою царевной", [N("The brothers bowed their heads\nBefore the sleeping princess,\nIn their sorrow, and with a prayer\nThey lifted her from the bench, and dressed her,\nAnd wanted to bury her, but changed their minds.\nShe lay there so still and fresh,\nAs if under the wing of sleep,\nOnly she did not breathe.\nThey waited three days, but she did not wake.")]),
 ("Сотворив обряд печальный", [S("16_coffin"), N("Then, with a sad ceremony,\nThey laid her in a crystal coffin,\nAnd carried it, all together,\nTo a hollow mountain, far away.\nAt midnight, they hung it carefully\nOn iron chains between six pillars,\nAnd fenced it round with a grating.\nThen the brothers bowed to the ground\nBefore their sleeping sister,\nAnd the eldest said:"), (K, "“Sleep in your coffin.\nBecause of someone's spite,\nYour beauty has faded from the earth.\nHeaven will receive your spirit.\nWe loved you, and kept you safe for your beloved.\nYou were given to no one,\nOnly to the coffin.”")]),
 ("В тот же день царица злая", [S("2_mirror"), N("That very day the wicked queen,\nHoping for good news,\nSecretly took the mirror\nAnd asked it, as before:"), (Q, ASK), N("And she heard in answer:"), (M, "“You, O queen, are the fairest, true.\nNone is rosier or whiter than you.”")]),
],
"VII": [
 ("За невестою своей", [S("17_sun"), N("Meanwhile Prince Yelisey\nRode all over the world, looking for his bride.\nBut she was nowhere to be found.\nHe wept bitterly.\nAnd whoever he asked, they could not answer him.\nSome laughed in his face, and some turned away.\nAt last the young man\nLooked up to the red sun.")]),
 ("К красну солнцу наконец", [(Y, "“Bright sun, our light! You walk the sky\nThe whole year round, and bring us spring from winter.\nYou see us all below.\nWill you not answer me?\nHave you seen anywhere in the world\nThe young princess? I am her bridegroom.”"), N("The red sun answered:"), (SUN, "“Dear friend, I have not seen the princess.\nShe is perhaps no longer alive.\nBut my neighbor, the moon,\nMay have met her, or seen her trace.”")]),
 ("Темной ночки Елисей", [S("18_moon"), N("Yelisey waited for the dark night,\nIn his sorrow. When the moon appeared,\nHe hurried after it, pleading:"), (Y, "“Moon, moon, my friend,\nGolden horn!\nYou rise in the deep dark,\nRound-faced, and bright-eyed,\nAnd the stars love to look at you.\nWill you not answer me?\nHave you seen the young princess?\nI am her bridegroom.”"), N("The clear moon answered:"), (MOON, "“Brother, I have not seen the lovely maiden.\nI stand on guard only in my turn.\nThe princess must have passed me by.”"), N("“What a pity!” said the prince.\nThe bright moon went on:"), (MOON, "“Wait. Perhaps the wind knows about her.\nHe will help you. Go to him now.\nDo not grieve. Goodbye.”")]),
 ("Елисей, не унывая", [S("19_wind"), N("Yelisey did not lose heart.\nHe ran to the wind, crying out:"), (Y, "“Wind, wind! You are mighty!\nYou drive the flocks of clouds,\nYou stir the blue sea,\nYou blow everywhere in the wide world.\nYou fear no one, except God alone.\nWill you not answer me?\nHave you seen the young princess?\nI am her bridegroom.”"), N("The wild wind answered:"), (WIND, "“Wait. Beyond the quiet river\nThere is a high mountain,\nAnd in it a deep cave.\nIn that cave, in the sad dark,\nA crystal coffin swings on chains\nBetween the pillars.\nNo footprints are to be seen\nAround that empty place.\nIn that coffin lies your bride.”")]),
],
"VIII": [
 ("Ветер дале побежал", [S("20_cave"), N("The wind ran on. The prince wept,\nAnd went to that empty place,\nTo look at his lovely bride\nOnce more, at least.\nHe came to a steep mountain,\nWith a barren country all around,\nAnd a dark entrance at its foot.\nHe hurried in. There, in the sad gloom,\nThe crystal coffin swung,\nAnd in it the princess slept her long sleep.\nHe struck the coffin of his dear bride\nWith all his strength.")]),
 ("Гроб разбился", [N("The coffin broke. The princess\nWoke up at once, and looked about,\nWith wondering eyes,\nAnd swaying on the chains, she sighed,\nAnd said: “How long I have slept!”\nShe rose from the coffin.\nAnd oh! They both wept for joy.\nHe took her in his arms,\nAnd carried her out from the dark to the light.\nThey talked happily, and set off home,\nAnd the news rang out:\nThe Tsar's daughter is alive!")]),
 ("Дома в ту пору без дела", [S("4_shatter"), N("At home, the wicked queen sat idle\nBefore her mirror, talking to it.\nShe said:"), (Q, ASK), N("And she heard in answer:"), (M, "“You are lovely, there is no doubt.\nBut the princess is lovelier still,\nRosier, and whiter, too.”"), N("The wicked queen jumped up,\nBroke the mirror on the floor,\nRan straight to the door,\nAnd met the princess.\nThen such sorrow seized her\nThat the queen died.")]),
 ("Лишь её похоронили", [S("21_wedding"), N("As soon as she was laid to rest,\nThey held the wedding feast at once.\nYelisey married his bride,\nAnd no one, since the world began,\nSaw such a feast.\nI was there, I drank mead and beer,\nBut only wet my moustache, I fear.")]),
],
}
NAMES = {"I": "The Queen and the Mirror", "II": "Into the Forest", "III": "The House in the Wood", "IV": "The Seven Brothers", "V": "The Old Beggar-Woman", "VI": "The Crystal Coffin", "VII": "The Sun, the Moon and the Wind", "VIII": "The Wedding"}
RU_NAMES = {"I": "Царица и зеркальце", "II": "В лес", "III": "Дом в лесу", "IV": "Семь братьев", "V": "Старая нищенка", "VI": "Хрустальный гроб", "VII": "Солнце, месяц и ветер", "VIII": "Свадьба"}
KEYS = list(PARTS)

# find the Russian line range of every paragraph by its anchor
starts, pos = [], 0
for k in KEYS:
    for anchor, _ in PARTS[k]:
        i = next(j for j in range(pos, len(d)) if d[j].lstrip("«").startswith(anchor.lstrip("«")))
        starts.append(i); pos = i + 1
assert starts == sorted(starts) and starts[0] == 0
ends = starts[1:] + [len(d)]
T, S_, rows, scenes, cnt, n = {}, [], [], [], 0, 0
for part in KEYS:
    T[part] = []; ru = []
    for pi, (anchor, pieces) in enumerate(PARTS[part], 1):
        ru.append("\n".join(d[starts[n]:ends[n]])); n += 1
        T[part].append("\n".join(t for s, t in pieces if s != "SCENE"))
        for s, t in pieces:
            if s == "SCENE":
                scenes.append((cnt + 1, t)); continue
            cnt += 1
            rows.append({"id": cnt, "part": part, "paragraph": pi, "speaker": s, "text": t.replace("\n", " ")})
    S_.append({"part": part, "paragraphs": ru, "other_blocks": []})
INTRO = ("The Tale of the Dead Princess and the Seven Knights. A fairy tale in verse by Alexander Pushkin, written in eighteen thirty-three. "
         "Make yourself comfortable, and listen. It is a story about a mirror, an apple, seven kind brothers, a faithful little dog, and a prince who asks the sun, the moon and the wind for help.")
OUTRO = "And that is the end of the tale. Thank you for listening, and sleep well."
rows.append({"id": 0, "part": "VIII", "paragraph": len(PARTS["VIII"]) + 1, "speaker": "NARRATOR", "text": OUTRO})
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": INTRO})
for i, r in enumerate(rows, 1): r["id"] = i
scenes = [(i + 1, a) for i, a in scenes]   # the intro row shifted every id by one
sc = []
scenes[0] = (1, scenes[0][1])   # the first picture starts with the spoken introduction
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S_, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("The_Dead_Princess_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(sc, open("scenes.json", "w"), indent=1)
with open("The_Dead_Princess_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
V = lambda v, s: {"voice": v, "speed": s, "lang": "en-gb"}
json.dump({"NARRATOR": V("bm_george", .92), "QUEEN": V("bf_isabella", .95), "MIRROR": V("bm_lewis", .88), "PRINCESS": V("bf_emma", .97),
           "KNIGHT": V("bm_daniel", .95), "YELISEY": V("bm_fable", .95), "SUN": V("bm_fable", .85), "MOON": V("bf_emma", .85),
           "WIND": V("bm_lewis", 1.08), "CHERNAVKA": V("bf_isabella", .85), "NUN": V("bf_isabella", .78)}, open("voices_kokoro.json", "w"), indent=1)
w = sum(len(r["text"].split()) for r in rows)
print(len(rows), "rows,", w, "English words, about", round(w / 150, 1), "min at 150 wpm;", {k: sum(len(t.split()) for t in v) for k, v in T.items()}, "scenes", len(sc))
print({k: len(v) for k, v in T.items()})
