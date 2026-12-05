#!/usr/bin/env python3
"""The Tale of the Priest and of His Workman Balda (Pushkin, 1830): the English verse (written by hand for children, paragraph by paragraph against the
Russian lines), source_clean.json (Russian lines kept as lines, the author's text only), the English and the Russian voice scripts, the scene list, the voices.
Reads raw/clean.json (made by clean_src.py from the Wikisource wikitext).

Paragraphs: (part, first line, last line, picture, English pieces). Line numbers are the 0-based numbers in raw/numbered.txt. The Russian voice
script only SPLITS those lines between speakers (SPEAK below): the Russian text is never changed. English pieces: "[SPEAKER] text" starts a piece."""
import json, re

d = json.load(open("raw/clean.json", encoding="utf-8"))["lines"]
assert len(d) == 189, len(d)

# ---- who speaks which Russian lines (everything else: the narrator) -----------------------------------------------------------------------
SPEAK = [(6, 7, "BALDA"), (9, 11, "PRIEST"), (13, 15, "BALDA"), (21, 23, "PRIEST"), (43, 43, "PRIEST"), (47, 51, "WIFE"), (55, 61, "PRIEST"),
         (67, 67, "OLDDEVIL"), (68, 69, "BALDA"), (71, 71, "OLDDEVIL"), (72, 75, "BALDA"), (76, 78, "OLDDEVIL"), (79, 79, "BALDA"),
         (82, 91, "IMP"), (93, 97, "BALDA"), (103, 108, "BALDA"), (118, 119, "BALDA"), (123, 123, "IMP"), (125, 125, "IMP"),
         (131, 136, "IMP"), (137, 139, "BALDA"), (145, 145, "IMP"), (147, 155, "BALDA"), (162, 165, "BALDA"), (188, 188, "BALDA")]
speaker_of = ["NARRATOR"] * len(d)
for a, b, s in SPEAK:
    for i in range(a, b + 1): speaker_of[i] = s

NAMES = {"I": "A Workman for the Priest", "II": "The Devils by the Sea", "III": "The Grey Mare and the Three Flicks"}
RU_NAMES = {"I": "Работник для попа", "II": "Черти на берегу моря", "III": "Сивая кобыла и три щелка"}

PARAS = []
def P(part, a, b, art, text): PARAS.append((part, a, b, art, text))

P("I", 0, 5, "1_market", """
[NARRATOR] Once there lived a priest, they say,
With a very thick head, I'm sorry to say.
He went to the market one sunny day
To look at the goods in the stalls on display.
And who should come strolling along the road?
Balda, with nowhere to go, who whistled and slowed.""")
P("I", 6, 11, "1_market", """
[BALDA] “Father, you're up so early today!
What are you looking for? Come, do say!”
[NARRATOR] The priest replied:
[PRIEST] “I need a man to work for me,
A cook, a groom, a carpenter, three
In one! But where can I find such a man
Who will not charge me too much, if he can?”""")
P("I", 12, 15, "1_market", """
[NARRATOR] Balda said:
[BALDA] “I'll serve you well, I'll serve you true,
I'll work hard, whatever you do.
All I ask for in a year
Is three flicks on your forehead, dear,
And boiled porridge, hot and good,
To eat each day, as a servant should.”""")
P("I", 16, 23, "1_market", """
[NARRATOR] The priest sat thinking, and scratched his brow.
“A flick is a flick, but how hard? And how?
Oh, well,” he thought, “I will trust to luck.”
Then he spoke to Balda, with a nod and a cluck:
[PRIEST] “All right, we will make a bargain, you and I.
It won't cost either of us a sigh.
Stay in my house, and I'll watch you work,
To see if you're clever, and see if you shirk.”""")
P("I", 24, 31, "2_work", """
[NARRATOR] So Balda lived in the priest's own house,
And slept on the straw, as quiet as a mouse.
He ate enough for four, you see,
And worked as hard as seven could be.
He harnessed the horse, and he ploughed a long row,
He lit the stove, and he made it glow,
He baked an egg, and he peeled it, too,
There was nothing at all he could not do.""")
P("I", 32, 35, "2_work", """
[NARRATOR] The priest's wife praised him all day long,
The priest's daughter hummed a happy song,
The little boy called him “Daddy,” and then
Balda made porridge and rocked him again.""")
P("I", 36, 41, "3_plan", """
[NARRATOR] But the priest alone was cross and grim.
He never patted or smiled at him.
He counted the days, and he thought of the pay,
And the year was slipping, slipping away.
He could not eat, and he could not drink,
All night he lay awake to think;
His poor thick forehead, long before,
Already felt a little sore.""")
P("I", 42, 45, "3_plan", """
[NARRATOR] At last he told his wife:
[PRIEST] “Oh dear, oh dear, what shall I do?
The year is ending, the flicks are due!”
[NARRATOR] But a wife is clever, a wife is wise,
And full of tricks, to no one's surprise.""")
P("I", 46, 51, "3_plan", """
[NARRATOR] The priest's wife said:
[WIFE] “I know a way
To send this trouble far away.
Give Balda a job he cannot do,
But make him finish it through and through.
Your forehead will be safe and sound,
And Balda will go, with no pay to be found.”""")
P("I", 52, 61, "3_plan", """
[NARRATOR] The priest felt merry. He held up his head,
And looked at Balda boldly instead.
He called out:
[PRIEST] “Come here, my faithful Balda, come!
The devils owe me rent, a sum.
They promised to pay it every year,
But for three whole years it has not come here.
Now when you've eaten your porridge, go,
And bring me all the rent they owe.”""")
P("II", 62, 69, "4_rope", """
[NARRATOR] Balda did not argue. Off he went,
And sat by the sea, with his time well spent.
He twisted a long, long rope, and then
Dipped one end in the sea again.
Out of the sea the old devil came.
[OLDDEVIL] “Balda! Why are you here? What's your game?”
[BALDA] “I'm going to stir up the sea with my rope,
And shake you rascals all up, I hope!”""")
P("II", 70, 75, "4_rope", """
[NARRATOR] The old devil sighed, and his face grew long:
[OLDDEVIL] “What have we done? Tell us what's wrong!”
[BALDA] “What have you done? Why, you do not pay
The rent that you owe, and you've forgotten the day!
Now there'll be a fine to-do,
And lots of trouble, all for you!”""")
P("II", 76, 79, "4_rope", """
[OLDDEVIL] “Dear Balda, wait! Don't stir the sea!
You'll have your rent, all of it, from me.
Wait just a minute, and don't be cross,
I'll send my grandson, to make up the loss.”
[NARRATOR] Balda thought, and he gave a wink:
[BALDA] “It's no great trouble to fool this one, I think!”""")
P("II", 80, 91, "5_imp_race", """
[NARRATOR] Up popped a little imp, so small,
He mewed like a kitten, no voice at all.
[IMP] “Good day, good Balda, my friend, my friend!
What rent do you want? Let's make an end.
We've never heard of rent, you know,
No devil has such trouble, oh no!
But let's agree, so that no one will grieve:
We'll race round the sea, I do believe.
Whoever is first to run all the way
Will take all the rent, and carry it away.
And while we are running, the devils will pack
The rent in a sack, and bring it back.”""")
P("II", 92, 97, "5_imp_race", """
[NARRATOR] Balda laughed, and it was a sly laugh.
[BALDA] “What a thing to say! It's funny, by half!
You, race with me? With Balda? Ha, ha!
A fine little champion they've sent to me!
Wait for my brother, as small as can be.”""")
P("II", 98, 111, "6_hares", """
[NARRATOR] Balda went to a wood nearby,
And caught two hares, with a twinkling eye,
And popped them into his sack, and then
Came back to the sea, and the imp again.
He held up one hare, so soft and small:
[BALDA] “Come, little imp, and dance, and play!
You are too young to race, I say.
You're no match for me, and that's a fact.
Race my brother first, and we'll see how you act.
One, two, three! Catch him if you can!”
[NARRATOR] Off they raced, the imp and the hare:
The imp by the sea, in the salty air,
The hare to the wood, for his home was there.""")
P("II", 112, 123, "6_hares", """
[NARRATOR] Round the whole sea the little imp ran,
Puffing and panting as fast as he can,
All wet from the waves, and wiping his face,
Thinking: “Now I have won the race!”
But look! There was Balda, all smiles, not a care,
Stroking his brother, the other hare.
[BALDA] “My dear little brother! You must be worn out.
Come, have a rest, without a doubt.”
[NARRATOR] The imp was stunned. He tucked in his tail,
He went all quiet, and rather pale,
And he peeked at the hare from the corner of his eye.
[IMP] “Wait,” he said, “I'll be back by and by.”""")
P("II", 124, 125, "6_hares", """
[NARRATOR] He ran to his grandfather, saying:
[IMP] “Grandpa, help! It's quite a to-do:
Balda's little brother has outrun me, it's true!”""")
P("II", 126, 129, "7_stick", """
[NARRATOR] The old devil began to think and think,
And Balda made such a stir by the brink
Of the sea, that the waves began to roar,
And splashed all over the sandy shore.""")
P("II", 130, 139, "7_stick", """
[NARRATOR] Out came the imp again, and said:
[IMP] “Stop, good man! You've won, it's said.
We'll send you the rent, all of it, though
Listen: see this stick? Pick a mark, you know.
Whoever throws it farther away
Will carry off the rent today.
What? Are you afraid your hands will be sore?
What are you waiting for?”
[BALDA] “I'm waiting for that cloud up there:
I'll fling your stick, and it will fly
Right through it, high up in the sky,
And then we'll have a tumbling scrimmage, you and I!”""")
P("II", 140, 145, "7_stick", """
[NARRATOR] The imp was frightened, and off he went,
To tell the old devil what Balda meant.
But Balda made noise on the sea again,
And shook his rope at the devils then.
Out came the imp once more, and said:
[IMP] “Why are you making all this fuss?
You'll get your rent, if you want it from us.”""")
P("III", 146, 155, "8_mare", """
[BALDA] “No,” said Balda, “now it's my turn;
I'll tell you the rules, and you'll have to learn.
Let's see how strong you are, my friend.
See that grey mare? Lift her up, and then
Carry her half a mile away.
If you can do it, the rent's yours today.
If you cannot, then it is mine.”""")
P("III", 156, 161, "8_mare", """
[NARRATOR] The poor little imp crept under the mare,
He puffed and he panted, he pushed with care,
He lifted the mare, and he took one pace,
Two paces — and then he sat down in his place,
With a bump, on the grass, and his legs stuck out.""")
P("III", 162, 165, "8_mare", """
[BALDA] “Silly little devil,” said Balda, “you see,
You could not carry her. Now look at me!
You carried her in your hands, and fell,
But I'll carry her between my knees, and that's well.”""")
P("III", 166, 169, "8_mare", """
[NARRATOR] Balda jumped on the mare, and away!
He galloped a mile, shouting, “Hooray!”
The dust flew up in a cloud so high
That the little imp ran off, to tell
His grandfather the news as well.""")
P("III", 170, 174, "9_sack", """
[NARRATOR] The devils stood round in a circle then,
There was nothing to do but pay up again.
They gathered the rent, and they filled a sack,
And loaded it on to Balda's back.
Off went Balda, humming a tune.""")
P("III", 175, 178, "10_priest_hides", """
[NARRATOR] The priest jumped up when he saw him there,
And hid behind his wife, in fear,
And wobbled like jelly, oh dear, oh dear!
But Balda found him, and gave him the sack,
And said, “Now pay me, for I am back!”""")
P("III", 179, 186, "11_flicks", """
[NARRATOR] The poor priest held out his forehead, and then:
At the first flick, he bounced to the ceiling and back again.
At the second flick, he lost his tongue,
And could not say a word, though he'd just begun.
At the third, his wits went spinning round,
And he sat there, dazed, on the ground.""")
P("III", 187, 188, "11_flicks", """
[NARRATOR] And Balda said, as he gave him a pat:
[BALDA] “Don't go chasing a bargain, Father. Remember that!”""")

# ---- build everything ------------------------------------------------------------------------------------------------------------------------
KEYS = list(NAMES)
assert [p[1] for p in PARAS[1:]] == [p[2] + 1 for p in PARAS[:-1]] and PARAS[0][1] == 0 and PARAS[-1][2] == 188
SPK = {"N": "NARRATOR"}

def pieces(text):
    out = []
    for ln in text.strip("\n").split("\n"):
        m = re.match(r"\[([A-Z0-9]+)\] ?(.*)$", ln)
        if m: out.append([SPK.get(m.group(1), m.group(1)), m.group(2)])
        else: out[-1][1] += "\n" + ln
    return out

T, S_, rows, sc_by_par, cnt = {k: [] for k in KEYS}, [], [], [], 0
ru_rows, ru_cnt = [], 1
ru_rows.append({"id": 1, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": "Сказка о попе и о работнике его Балде. Александр Пушкин."})
par_in_part = {}
src_by_part = {k: [] for k in KEYS}
for part, a, b, art, text in PARAS:
    pi = par_in_part[part] = par_in_part.get(part, 0) + 1
    src_by_part[part].append("\n".join(d[a:b + 1]))
    pcs = pieces(text)
    T[part].append("\n".join(t for s, t in pcs))
    first = True
    for s, t in pcs:
        cnt += 1
        rows.append({"id": cnt, "part": part, "paragraph": pi, "speaker": s, "text": t.replace("\n", " ")})
        if first: sc_by_par.append((cnt, art)); first = False
    i = a
    while i <= b:                       # the Russian rows: runs of the same speaker, lines kept as lines
        j = i
        while j + 1 <= b and speaker_of[j + 1] == speaker_of[i]: j += 1
        ru_cnt += 1
        ru_rows.append({"id": ru_cnt, "part": part, "paragraph": pi, "speaker": speaker_of[i], "text": "\n".join(d[i:j + 1])})
        i = j + 1
for part in KEYS: S_.append({"part": part, "paragraphs": src_by_part[part], "other_blocks": []})
# the Russian script is exactly the source lines, in order
assert "\n".join(r["text"] for r in ru_rows[1:]) == "\n".join(d)

INTRO = ("The Tale of the Priest and of His Workman Balda. A fairy tale in verse by Alexander Pushkin, written in eighteen thirty. "
         "Make yourself comfortable, and listen. It is a funny story about a priest who wanted a bargain, a clever workman called Balda, and some silly little devils by the sea.")
OUTRO = "And that is the end of the tale. Thank you for listening, and sleep well."
rows.insert(0, {"id": 0, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": INTRO})
rows.append({"id": 0, "part": "III", "paragraph": len(T["III"]) + 1, "speaker": "NARRATOR", "text": OUTRO})
for i, r in enumerate(rows, 1): r["id"] = i
sc = []
for i, a in sc_by_par:
    i += 1                                  # the intro row shifted every id by one
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
sc[0]["id"] = 1                             # the first picture starts with the spoken introduction

json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S_, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("Priest_and_Balda_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(ru_rows, open("Priest_and_Balda_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(sc, open("scenes.json", "w"), indent=1)
with open("Priest_and_Balda_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
V = lambda v, s: {"voice": v, "speed": s, "lang": "en-gb"}
json.dump({"NARRATOR": V("bm_george", .92), "BALDA": V("bm_daniel", .95), "PRIEST": V("bm_fable", .86), "WIFE": V("bf_emma", .93),
           "OLDDEVIL": V("bm_lewis", .8), "IMP": V("bf_lily", 1.02)}, open("voices_kokoro.json", "w"), indent=1)
GV = lambda v: {"voice": v, "style": ""}
json.dump({"NARRATOR": GV("Sulafat"), "BALDA": GV("Orus"), "PRIEST": GV("Algieba"), "WIFE": GV("Despina"), "OLDDEVIL": GV("Charon"), "IMP": GV("Puck")},
          open("voices_gemini.json", "w"), indent=1)
w = sum(len(r["text"].split()) for r in rows)
print(len(rows), "EN rows,", w, "English words, about", round(w / 150, 1), "min at 150 wpm;", len(ru_rows), "RU rows; scenes", len(sc), "; paragraphs", sum(len(v) for v in T.values()))
print({k: len(v) for k, v in T.items()})
