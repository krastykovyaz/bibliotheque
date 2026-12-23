#!/usr/bin/env python3
"""The Sleeping Princess (Zhukovsky, 1831): the English verse (written by hand, stanza for stanza with the Russian), source_clean.json
(Russian stanzas with their line breaks), translation_en.json (English stanzas with line breaks), the voice script, voices and the scene list.
Reads raw/lines.json (made by clean_src.py from the Wikisource wikitext)."""
import json
L = json.load(open("raw/lines.json", encoding="utf-8"))
assert len(L) == 366

def N(t): return ("NARRATOR", t)
def Q(s, t): return (s, t)
def S(art): return ("SCENE", art)
KI, QU, CR, GF, WI, PR, OM, PC = "KING", "QUEEN", "CRAB", "GOODFAIRY", "WITCH", "PRINCE", "OLDMAN", "PRINCESS"

# each stanza: (first Russian line, last Russian line, [segments]); a segment is (speaker, "line\nline") or ("SCENE", art)
PARTS = {
"I": [
 (0, 3, [N("Once there lived a good King Matthew\nWith his Queen, who loved him dear.\nThey were happy, but for children\nThey had waited many a year.")]),
 (4, 7, [N("By a brook one day the Queen sat\nOn the green bank, all alone,\nAnd she wept and wept so sadly\nThat her tears fell on a stone.")]),
 (8, 13, [N("Suddenly a crab came creeping,\nAnd he said with a gentle bow:"), Q(CR, "“Dear Queen, I am sorry for you,\nBut put away your woe.\nThis very night a baby girl\nWill come to you. I know.”")]),
 (14, 19, [Q(QU, "“Thank you, thank you, good old crab!\nI never thought...”"), N("But the crab had slipped away\nInto the brook, and did not hear.\nHe was a prophet, and his words\nCame true within the year.")]),
 (20, 23, [N("Then the Queen had a little daughter,\nSo beautiful and bright\nThat no story-teller's tongue,\nNo pen, could tell it right.")]),
 (24, 29, [S("2_feast"), N("King Matthew gave a splendid feast,\nA feast for all the land,\nAnd he asked eleven young fairies\nTo come, a happy band.")]),
 (30, 35, [N("There were twelve fairies in the country,\nBut the twelfth, who was old and lame\nAnd cross, was not asked to the feast,\nAnd it hurt her all the same.")]),
 (36, 43, [N("Why did wise King Matthew do it?\nThere was a reason, you see:\nHe had twelve gold dishes, but only eleven\nWere left. Where could the twelfth one be?\nNo one knew who took it.")]),
 (44, 47, [Q(KI, "“What can I do?”"), N("said the King."), Q(KI, "“Well, so be it!”"), N("And he did not send to call the old one.\nThe feast went merrily on.")]),
],
"II": [
 (48, 51, [N("The fairies came, and ate, and drank,\nAnd when the feast was through,\nThey thanked the generous King, and gave\nTheir gifts to the baby, too.")]),
 (52, 60, [Q(GF, "“You shall wear a gown of gold,\nYou shall be a marvel fair,\nGentle, quiet, good and kind,\nA joy to all, everywhere.\nI shall give you a handsome husband,\nAnd your life shall pass like play\nWith your friends and with your family\nEvery happy day.”")]),
 (61, 69, [S("3_witch"), N("Ten young fairies gave their gifts\nAnd left, one after one.\nThe last was just about to speak\nWhen, look! the Uninvited One\nStood over the baby, grumbling:")]),
 (70, 77, [Q(WI, "“I was not asked, but I have brought\nA gift for you, my pretty one:\nIn your sixteenth year you will prick your hand\nWith a spindle, and your life is done.”")]),
 (78, 83, [N("Muttering, the old one vanished.\nBut the youngest fairy still was there,\nAnd she had not given her gift yet. She said:"), Q(GF, "“I shall not let that cruel word\nDo its worst. I will take care.”")]),
 (84, 91, [Q(GF, "“It shall not be death, but sleep,\nA sleep that three hundred years shall keep.\nThen she shall wake, and live long years\nFree from sorrow, free from tears,\nAnd her grandchildren shall bring delight\nTo her father and mother, day and night.”")]),
 (92, 102, [S("4_decree"), N("The fairy vanished. The King was sad;\nHe could not eat or sleep, poor man.\nHow could he save his daughter dear?\nHe thought, and made a plan:"), Q(KI, "“From today, in all our land,\nNo one shall sow flax, or spin.\nLet no spindle stay in any house.\nSend all the spinners out!”")]),
 (103, 110, [N("When the law was made, the King\nCould eat and sleep again.\nThe princess grew like a flower in May.\nShe was fifteen years old. And then, and then?")]),
],
"III": [
 (111, 119, [N("One day the King and Queen went walking\nAnd left their daughter home.\nShe grew bored in the stuffy room,\nLooking out, all alone."), Q(PC, "“Let me go and see the palace,\nEvery hall and every stair!”")]),
 (120, 131, [S("5_tower"), N("Through the palace she went wandering,\nAdmiring every hall,\nTill she found a door left open\nAnd a winding stair, round a pillar tall.\nUp she climbed, and found an old woman\nWith a long, long nose, who spun\nAnd sang as she spun her thread:")]),
 (132, 135, [Q(WI, "“Little spindle, do not tire,\nFine thin thread, do not break.\nSoon the guest we long have waited for\nWill be here, no mistake.”")]),
 (136, 145, [N("In came the guest they had waited for.\nThe spinner, silent, held out the spindle.\nThe girl took it, and it pricked her finger,\nAnd everything went dim before her eyes.\nSleep came over her, and with her\nOver the whole great palace.")]),
 (146, 155, [S("7_asleep"), N("Her father, coming home, grew drowsy\nOn the steps. He swayed and yawned,\nAnd fell asleep beside his Queen.\nThe courtiers slept; the guards\nStood sleeping at their posts, spears in hand,\nAnd the rider slept on his sleeping horse.")]),
 (156, 161, [N("On the walls the sleepy flies\nSat without a hum or sound.\nThe dogs lay sleeping at the gate,\nAnd the horses, in their stalls,\nBowed their heads, and their manes hung down.\nThey did not eat, but slept and slept.")]),
 (162, 167, [N("The cook slept by his fire,\nAnd the fire, caught in sleep,\nDid not blaze and did not burn,\nBut stood there, a sleepy flame.\nAnd the smoke above it, curled up like a ball,\nDid not stir, but slept.")]),
 (168, 177, [S("8_thorns"), N("All the land, and the palace too,\nWas wrapped in a deep, deep sleep.\nA great wood grew, and a hedge of thorns\nWent round it, and closed the way\nTo the King's house for ever.\nNo one could find a path to it,\nAnd to go near was dangerous.")]),
 (178, 183, [N("No bird flew over that forest,\nNo beast came near. Not even a breeze\nWould send a cloud across the dark, thick wood.\nAnd so a whole century went by.")]),
 (184, 191, [N("It was as if King Matthew\nHad never lived; the people\nHad long forgotten him. They knew\nOnly this: that in the forest stands a house,\nAnd in the house a Princess sleeps.\nThree hundred years she has to sleep,\nAnd no one knows the way.")]),
 (192, 201, [N("Many brave men, the old folk said,\nWent to the wood to wake the Princess.\nSome even made a bet, and went,\nBut none of them came back. Since then,\nTo that wild and fearful wood\nNeither old nor young would go.")]),
 (202, 203, [N("And time flowed on, and on, and on,\nTill three hundred years were gone.")]),
],
"IV": [
 (204, 211, [S("9_old_man"), N("What happened then? One spring day\nA Prince went hunting, and he rode\nWith all his huntsmen through the fields,\nTill he fell behind, and found himself alone\nBeside the forest.")]),
 (212, 217, [N("The forest was dark and wild. An old man\nCame walking by, and the Prince said:"), Q(PR, "“Good old father, tell me, please,\nAbout this forest, dark and dread.”"), N("The old man shook his head, and told\nHim all that he knew.")]),
 (218, 227, [Q(OM, "“My grandfathers told me of a wonder in this wood.\nA rich king's palace stands there,\nAnd has stood for a long, long time.\nIn it a Princess sleeps,\nA magic sleep of three hundred years.\nShe is waiting for someone\nTo come and wake her up.”")]),
 (228, 233, [Q(OM, "“But the way is full of danger.\nMany young men tried to go.\nThe same thing happened to them all:\nThey rode into the forest\nAnd they were never seen again.”")]),
 (234, 241, [S("10_roses"), N("The brave young Prince blazed up\nAs if a fire had been lit.\nHe pressed his spurs; his horse leapt\nLike an arrow into the wood,\nAnd in a moment he was there.")]),
 (242, 249, [N("And what did the Prince see? The hedge\nThat had guarded the dark wood\nWas no thick thorn bush any more,\nBut young shrubs, with roses blooming!\nAnd the bushes parted for him,\nAs if they were alive.")]),
 (250, 257, [N("Into the wood rode the Prince.\nAll was fresh and bright and sweet.\nButterflies danced on the flowers,\nBrooks wound by like silver ribbons,\nBirds hopped and chattered in the branches.\nThe wood was fragrant, cool and still.")]),
 (258, 263, [N("Nothing in it frightened him.\nHe rode along the smooth path\nFor an hour, two, and then at last\nA palace stood before him,\nA wonder of olden days,\nWith its gates wide open.")]),
 (264, 271, [S("11_courtyard"), N("In he rode, and in the courtyard\nFound a crowd of people, all asleep.\nOne sat as if he had taken root,\nOne was walking, but did not move,\nOne stood with his mouth wide open.\nTheir talk had stopped in sleep,\nAnd on their lips the unfinished words\nStayed silent.")]),
 (272, 279, [N("One had meant to lie down for a nap,\nBut before he could, a magic sleep\nHad caught him, before the simple one.\nAnd for three hundred years\nHe neither stood nor lay, but slept,\nJust about to fall!")]),
 (280, 287, [N("The Prince was amazed. He went\nAmong the sleepers to the palace,\nCame to the steps, and started to climb\nThe wide stairs, but there\nThe King lay, with the Queen, asleep.")]),
 (288, 293, [N("The way was blocked."), Q(PR, "“What shall I do?”"), N("he thought."), Q(PR, "“How can I get inside?”"), N("But at last he made up his mind,\nSaid a little prayer, and stepped\nGently over the King.")]),
],
"V": [
 (294, 303, [S("12_bedroom"), N("Through the palace the Prince wandered.\nAll was splendid, and all was sleep,\nWith a silence deep as snow.\nThen he saw an open door,\nAnd a winding stair around a pillar.\nHe climbed. And what was there?\nHis heart beat fast. Before him\nThe Princess lay sleeping.")]),
 (304, 315, [N("She lay like a child, her cheeks\nFlushed rosy with her sleep.\nHer long dark lashes shone,\nHer black braids wound about her brow\nLike the night, only softer.\nHer dress was light as air.")]),
 (316, 325, [N("Her lips were red, her hands lay white,\nHer little feet in little shoes\nWere the prettiest thing to see.\nAt such a sight he stood quite still,\nDazzled, and she slept on, quite still.\nWhat could break the magic of the sleep?")]),
 (326, 335, [N("He knelt down by her side\nAnd bent his face to hers.\nHe could not stop himself:\nHe kissed her, gently.")]),
 (336, 343, [S("13_awake"), N("At once she woke, and all around her\nWoke up too: the King, the Queen,\nThe whole of the palace. Voices, shouting,\nBustle, as before.\nAs if not even a day had passed\nSince all the land fell asleep.")]),
 (344, 351, [N("The King went up the stairs,\nAnd led his Queen to their rooms,\nAfter their walk. Behind them\nMarched the courtiers in a crowd;\nThe guards clattered their spears,\nThe flies flew off in swarms,\nAt the gate the dog barked.")]),
 (352, 357, [N("In the stable the good horse\nFinished eating his oats.\nThe cook blew on the fire,\nAnd the fire crackled, and the smoke\nStreamed up. All was as it had been,\nExcept one thing: the Prince.")]),
 (358, 361, [S("14_wedding"), N("At last the Prince and the Princess\nCame down, and her mother and father\nHugged them both. And what is there\nLeft to tell?")]),
 (362, 365, [N("A wedding and a feast, and I\nWas there, and drank the wine.\nIt ran all down my whiskers,\nBut not a drop was mine.")]),
],
}
# the parts start where a scene starts: regroup the stanzas by Russian line number
flat = [st for k in PARTS for st in PARTS[k]]
CUT = {"I": (0, 60), "II": (61, 145), "III": (146, 203), "IV": (204, 293), "V": (294, 365)}
PARTS = {k: [st for st in flat if lo <= st[0] and st[1] <= hi] for k, (lo, hi) in CUT.items()}
assert sum(len(v) for v in PARTS.values()) == len(flat)
NAMES = {"I": "The Princess Is Born", "II": "The Spell", "III": "The Long Sleep", "IV": "The Prince and the Old Man", "V": "The Waking"}
KEYS = list(PARTS)
# the stanzas must follow the Russian text without gaps
exp = 0
for k in KEYS:
    for lo, hi, segs in PARTS[k]:
        assert lo == exp, (k, lo, exp); exp = hi + 1
assert exp == 366

T, S_, rows, scenes, cnt = {}, [], [], [], 0
for part in KEYS:
    T[part] = []; S_.append({"part": part, "paragraphs": ["\n".join(L[lo:hi + 1]) for lo, hi, _ in PARTS[part]], "other_blocks": []})
    for pi, (lo, hi, segs) in enumerate(PARTS[part], 1):
        T[part].append("\n".join(t for s, t in segs if s != "SCENE"))
        for s, t in segs:
            if s == "SCENE":
                scenes.append((cnt + 1, t)); continue
            cnt += 1
            rows.append({"id": cnt, "part": part, "paragraph": pi, "speaker": s, "text": " ".join(t.split("\n"))})
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR",
                "text": "The Sleeping Princess. A fairy tale in verse by Vasily Zhukovsky, 1831, a retelling of the old tale of Sleeping Beauty. Settle down, get comfortable, and listen."})
for i, r in enumerate(rows, 1): r["id"] = i
scenes = [(1, "1_brook")] + [(i + 1, a) for i, a in scenes]   # the first picture starts with the spoken title
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S_, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("The_Sleeping_Princess_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
json.dump(sc, open("scenes.json", "w"), indent=1)
with open("The_Sleeping_Princess_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.9, "lang": "en-gb"},
           "KING": {"voice": "bm_lewis", "speed": 0.9, "lang": "en-gb"},
           "QUEEN": {"voice": "bf_isabella", "speed": 0.88, "lang": "en-gb"},
           "CRAB": {"voice": "bm_daniel", "speed": 1.1, "lang": "en-gb"},
           "GOODFAIRY": {"voice": "bf_isabella", "speed": 1.04, "lang": "en-gb"},
           "WITCH": {"voice": "bm_fable", "speed": 0.78, "lang": "en-gb"},
           "PRINCE": {"voice": "bm_daniel", "speed": 0.95, "lang": "en-gb"},
           "OLDMAN": {"voice": "bm_lewis", "speed": 0.78, "lang": "en-gb"},
           "PRINCESS": {"voice": "bf_emma", "speed": 0.97, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)
w = sum(len(r["text"].split()) for r in rows)
print(len(rows), "rows,", w, "English words, about", round(w / 150, 1), "min at 150 wpm;", {k: sum(len(t.split()) for t in v) for k, v in T.items()}, "stanzas", {k: len(v) for k, v in T.items()}, "scenes", len(sc))
