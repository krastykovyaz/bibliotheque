#!/usr/bin/env python3
"""source_clean.json (Russian, only wiki markup removed) and translation_en.json (Gutenberg #243, aligned; omissions and slips
mended for this edition) from raw/. Every change is asserted and listed in source_fixes.json."""
import json, re

w = open("raw/ru.wiki", encoding="utf-8").read()
w = w.split("{{↕|50px}}", 1)[1].split("\n----")[0]
w = re.sub(r"<ref>.*?</ref>", "", w, flags=re.S)
w = re.sub(r" \{\{lang\|fr\|([^}]*)\}\} (?=[.,])", r" \1", w)
w = re.sub(r"\{\{lang\|fr\|([^}]*)\}\}", r"\1", w).replace("''", "")
RU = [re.sub(r"[ \t]+", " ", p).strip() for p in w.split("\n") if p.strip()]
assert not any(c in "".join(RU) for c in "{}[]<>|")

g = open("raw/pg243.txt", encoding="utf-8").read().replace("\r", "")
g = g[g.index("\nAFTER THE DANCE\n") + 17:g.index("\nALYOSHA THE POT\n")]
EN = [" ".join(x.strip() for x in p.split("\n")) for p in re.split(r"\n\s*\n", g.strip())]
EN = [p.replace("--", "—").replace("_", "") for p in EN]
FIXES = []


def fix(old, new, why):
    hits = [i for i, p in enumerate(EN) if old in p]
    assert len(hits) == 1 and EN[hits[0]].count(old) == 1, (old, hits)
    EN[hits[0]] = EN[hits[0]].replace(old, new)
    FIXES.append({"was": old, "now": new, "why": why})


def find(start):
    hits = [i for i, p in enumerate(EN) if p.startswith(start)]
    assert len(hits) == 1, (start, hits)
    return hits[0]


fix("“—AND you say", "“And so you say", "capitals of the chapter opening")
fix("dancing waltzes and polkas", "dancing quadrilles, waltzes and polkas", "the quadrilles were left out")
fix("Nowadays you think of nothing but the body. It was different in our day. The more I was in love the less corporeal was she in my eyes. Nowadays you set legs",
    "Nowadays you see legs", "two sentences printed twice; “set” for “see”")
fix("as Alphonse Karr said—and he was a good writer—’ the one", "as Alphonse Karr said—and he was a good writer—‘the one", "quotation mark")
fix("We never thought of doing so;", "We did nothing like undressing them;", "sense of the Russian")
fix("who was standing in the doorway with some ladies", "who was standing in the doorway with the hostess and some other ladies", "the hostess was left out")
fix("“‘Varinka went to the door", "“Varinka went to the door", "stray quotation mark")
fix("Peter Valdislavovich", "Peter Vladislavich", "misprinted patronymic")
fix("were made of cheap leather, squared-toed, and evidently built by the regimental cobbler.",
    "were good calfskin boots, held down by trouser straps, not the fashionable pointed kind but old-fashioned, square-toed and without heels, and evidently built by the regimental cobbler.",
    "“cheap leather” for good calfskin; straps and missing heels left out")
fix("one end of which was a parade ground", "at one end of which the carnival merry-making was held", "гулянье is a holiday fair or promenade, not a parade ground")
fix("in the direction of the parade ground, something", "in the direction of the fairground, something", "the same")
fix("on the parade ground, and I felt", "on the field, and I felt", "the same")
fix("The horses swung with regular paces beneath their shining yokes, their backs covered with straw mats and their heads wet with rain; while the drivers, in enormous boots, splashed through the mud beside the sledges.",
    "The horses swung their wet heads with regular paces beneath their shining wooden shaft-bows, while the carters, with bast matting over their shoulders, splashed in enormous boots beside the loads.",
    "it is the carters who wear the matting")
fix("Behind them stood the fifes and drums,", "Behind them stood a drummer and a fifer,", "one drummer and one fifer")
fix("his rosy face and white moustache.", "his rosy face and white moustache and whiskers.", "whiskers left out")
fix("on the red neck of the Tartar", "on the red back of the Tartar", "“neck” for “back”")
fix("‘My God!”’ muttered", "‘My God!’ muttered", "quotation marks")
fix("till I; was quite drunk", "till I was quite drunk", "misprint")
fix("what about the love affair?", "what about the love affair?”", "quotation mark")



def join(start):
    i = find(start)
    EN[i - 1] += " " + EN.pop(i).removeprefix("“")
    FIXES.append({"why": f"paragraph joined as in the Russian ({start[1:30]}...)"})


fix("‘Encore’; and I went on", "‘Encore.’”\n“And I went on", "paragraph divided as in the Russian")
fix(" ‘Well, never mind, just go around", "\n“‘Well, never mind,’ he said, smiling kindly, as he replaced his sword in the sheath, ‘just go around", "paragraph divided as in the Russian")
fix("once with her,’ he said, smiling kindly, as he replaced his sword in the sheath.", "once with her.’”", "the same")
fix(" “There you are, moderns", "\n“There you are, moderns", "paragraph divided as in the Russian")
fix(",—“‘Brothers, have mercy on me! Brothers", ": ‘Brothers, have mercy on me! Brothers", "quotation marks")
fix("the brothers had, no mercy", "the brothers had no mercy", "stray comma")
fix(" and I saw how his strong hand", "\nAnd I saw how his strong hand", "paragraph divided as in the Russian")
EN = [x for p in EN for x in p.split("\n")]
for start in ("“It was a delightful ball", "“Whenever there was a waltz", "“‘Everything must be done", "“All the people in the room", "“Rising with an effort", "“So I went along", "“But however much"):
    join(start)
i = find("“As the contents of a bottle")
NEW = ("“The mazurka ended, and our hosts asked the guests to come in to supper; but Colonel B— declined, saying that he had to be up early "
       "the next morning, and took his leave of them. I was afraid that she too would be carried off, but she stayed on with her mother.")
EN.insert(i + 1, NEW)
FIXES.append({"added": NEW, "why": "a whole paragraph missing from the translation; translated for this edition"})
for start in ("“We did not speak of love.", "“He and she were united"):
    join(start)

assert len(EN) == len(RU), (len(EN), len(RU))
cut = next(i for i, p in enumerate(RU) if p.startswith("С бала я уехал"))
j = find("“It was after four")
assert cut == j, (cut, j)
json.dump([{"part": "I", "paragraphs": RU[:cut]}, {"part": "II", "paragraphs": RU[cut:]}], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"I": EN[:cut], "II": EN[cut:]}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(FIXES, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    for k, (r, e) in enumerate(zip(RU, EN)):
        print(f"--{k + 1} [{len(e) / len(r):.2f}]\n{r}\n{e}")
    print(cut, len(RU) - cut)
