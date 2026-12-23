#!/usr/bin/env python3
"""raw/p1..p20.html (ilibrary.ru/text/986, after N. S. Leskov, Collected Works in 11 volumes, Moscow, 1958, vol. 7) -> source_clean.json.
Only markup is removed (italics are not kept). The author's two footnotes stay in square brackets. Leskov's mangled words are untouched.
FIXES are obvious scanning errors only, each compared with the ru.wikisource copy (raw/wikisource_check.wiki)."""
import html, json, re

FIXES = [(1, "только свои грабоватый нос", "только свой грабоватый нос"), (2, "под такси случай", "под такой случай"),
         (4, "заниматься сю не стала", "заниматься ею не стала"), (4, "— Государь велел сейчас разузнать", "Государь велел сейчас разузнать"),
         (9, "из любопытней публики", "из любопытной публики"), (12, "посмотрел и оказал:", "посмотрел и сказал:"),
         (14, "— Пусть, — говорит — над тобою", "— Пусть, — говорит, — над тобою"), (15, "в иимфозории", "в нимфозории"),
         (16, "Этот пол-шкипер", "Этот полшкипер"), (18, 'ни слова "не отвечает', "ни слова не отвечает"),
         (19, "опять на укушетка лежал", "опять на укушетке лежал")]
KEYS = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split()

out, used = [], 0
for i, key in enumerate(KEYS, 1):
    s = open(f"raw/p{i}.html", "rb").read().decode("cp1251")
    s = s[s.index('id="text"'):s.index('<iframe id="tocFrame"')]
    body, _, fn = s.partition('<div class="fns">')
    notes = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m))).strip() for m in re.findall(r"<z\b[^>]*>(.*?)</z>", fn, flags=re.S)]
    ps = []
    for p in re.findall(r"<z\b[^>]*>(.*?)</z>", body[body.index("</h2>") + 5:], flags=re.S):
        p = re.sub(r"<fn>.*?</fn>", lambda m: "\x03", p, flags=re.S)
        p = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ").replace(" ", " ")
        p = re.sub(r"\s+", " ", p).strip()
        while "\x03" in p:
            p = p.replace("\x03", " [" + notes.pop(0) + "]", 1)
        if p:
            ps.append(p)
    assert not notes, (key, notes)
    for ch, a, b in FIXES:
        if ch == i:
            k = [n for n, p in enumerate(ps) if a in p]
            assert len(k) == 1, (ch, a, k)
            ps[k[0]] = ps[k[0]].replace(a, b); used += 1
    out.append({"part": key, "paragraphs": ps, "other_blocks": []})
assert used == len(FIXES)
for x in out:
    for p in x["paragraphs"]:
        assert not re.search(r"[A-Za-z{}<>|=]|&#", p), p
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
