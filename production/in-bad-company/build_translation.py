#!/usr/bin/env python3
"""raw/pg62555.txt (Marian Fell, «Makar's Dream and Other Stories», 1916) -> translation_en.json, one paragraph per Russian paragraph.
Two passages that Fell left out are translated here, and two slips are corrected (see book.json "source_note"). Run after clean_source.py."""
import json, re

f = open("raw/pg62555.txt", encoding="utf-8-sig").read().replace("\r\n", "\n")
s = f[[m.start() for m in re.finditer("^IN BAD COMPANY", f, re.M)][-1]:]
s = s[:re.search(r"^THE DAY OF ATONEMENT|^\*\*\* END", s, re.M).start()]
PARTS = "I II III IV V VI VII VIII IX X".split()
chapters = re.split(r"^(?:%s)\n\n" % "|".join(PARTS), s, flags=re.M)[1:]
assert len(chapters) == 10

def typo(t):
    t = re.sub(r"\[[A-Z]\]", "", t).replace("----", "—").replace("--", "—")
    return re.sub(r"_([^_]*)_", r"\1", t)

en = {}
for part, c in zip(PARTS, chapters):
    en[part] = [typo(" ".join(p.split())) for p in re.split(r"\n\n+", c) if p.strip()][1:]      # [0] is the chapter's title

def find(part, start):
    k = [i for i, p in enumerate(en[part]) if p.startswith(start)]
    assert len(k) == 1, (part, start, k)
    return k[0]

def join(part, first, n=2):
    k = find(part, first)
    en[part][k:k + n] = [" ".join(en[part][k:k + n])]

def cut(part, start, at):
    k = find(part, start)
    a, sep, b = en[part][k].partition(at)
    assert sep, at
    en[part][k:k + 1] = [a.strip(), (at + b).strip()]

def fix(part, old, new):
    k = [i for i, p in enumerate(en[part]) if old in p]
    assert len(k) == 1, (part, old, k)
    en[part][k[0]] = en[part][k[0]].replace(old, new)

join("II", "If any of us little boys")
join("II", "If, on the other hand, for one reason")
join("II", "It may safely be said", 2)
join("II", "This was always the signal", 2)
# «Это обещало самое интересное зрелище…» is one paragraph in Russian: the two joins above make it one
join("II", "The boy, whose name was Valek", 1)
join("III", "The big mill-wheels")
join("III", "So little by little")
cut("IV", "“Yes,” I answered in the same tone", "First, we heard")
cut("IV", "My adversary jerked", "I did not blink.")
join("IV", "“You can come if you want to")
join("VI", "Several days passed.")
join("VI", "I stopped at the entrance")
cut("VI", "“Valek!” lisped", "When she saw me")
join("VII", "“Let me go!” I cried stubbornly")
join("VII", "Valek and I went quickly")
join("VIII", "Here Tiburtsi held")
cut("VIII", "As he said this", "“That’s what he’s like!”")
join("IX", "I had lost all sense of fear")
join("IX", "I was still standing on the same spot")
cut("IX", "I seized his hand", "I did not fear him now.")
join("II", "The boy, whose name was Valek", 2)      # the Russian has the boy and the little girl in one paragraph

# omitted by Fell: a whole paragraph of chapter II, and most of one line of chapter VII
k = find("II", "This learning of the queer fellow’s")
en["II"].insert(k, "It is no wonder, therefore, that when the orator suddenly sprang down from his barrel and burst into a merry laugh, the clouded faces of the Little Russians cleared at once, and their hands went to the pockets of their wide trousers in search of coppers. Overjoyed at the happy ending of Tiburtsi’s tragic wanderings, the Little Russians treated him to vodka and embraced him, and the coppers fell jingling into his cap.")
fix("VII", "“Did he give it to you?” I asked.", "“Was it the priest of Klevan who gave you this?” I asked, suddenly remembering the round, good-natured face of the Klevan proboszcz, who used to visit my father.")
fix("II", "“A hook—a hook in my heart!”", "“A hook… a hook in my heart!.. right in my very heart!”")
# slips
fix("VIII", "some day,” Tiburtsi predicted.", "some day,” Turkevich used to say.")
fix("VII", "sum conditionem", "sub conditionem")

ru = json.load(open("source_clean.json", encoding="utf-8"))
for r in ru:
    print(r["part"], len(r["paragraphs"]), len(en[r["part"]]))
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
