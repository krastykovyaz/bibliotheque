#!/usr/bin/env python3
"""raw/f01..f19.html (ru.wikisource.org, «Красный смех (Андреев)/Отрывок …», text after andreev.org.ru) -> source_clean.json.
Only markup is removed. The 19 fragments of the manuscript are the 19 "parts" (I..XIX); fragments 1-9 are Part I of the story, 10-19 Part II.
FIXES are obvious scanning errors only (list printed at the end)."""
import html, json, re
KEYS = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX".split()
FIXES = [(18, "не согнали пи одного ворона", "не согнали ни одного ворона"), (19, "мне. показалось", "мне показалось"), (19, "окрашены, в тот же", "окрашены в тот же"), (19, "И. сейчас же возле", "И сейчас же возле"), (15, 'Очень" медленно', "Очень медленно"), (10, "как он. блистательно", "как он блистательно"), (11, "да что!.. -. Конвойный", "да что!.. Конвойный"), (9, "что. и в обыденной", "что и в обыденной"), (9, "Он. улыбнулся", "Он улыбнулся"), (9, "трепещущие. пальцы", "трепещущие пальцы"), (6, "домой. что я все-таки", "домой, что я все-таки"), (6, "кричат и. поют", "кричат и поют"), (6, "усы::", "усы:"), (5, "Шагал. он твердо", "Шагал он твердо"), (5, "остановившееся, Дикое,", "остановившееся, дикое,"), (2, "жена моя сын", "жена моя и сын"), (4, "если. бы знали", "если бы знали"), (4, "по два, потри собирались", "по два, по три собирались"), (1, "остановила меря", "остановила меня"), (5, "на полот по легла", "на полотно легла"), (5, "земля я небо", "земля и небо"),
         (16, "— н тут", "— и тут"), (16, "время, н теперь", "время, и теперь"), (16, "— н никого", "— и никого"),
         (16, "быстро . повернуть", "быстро повернуть"), (19, "ям н уничтожьте", "ям и уничтожьте"), (19, "книгами, н сейчас", "книгами, и сейчас"),
         (19, "половица — н вдруг", "половица — и вдруг"), (19, "в я узнавал их только по голосу. 907", "и я узнавал их только по голосу.")]
# Wikisource page «Отрывок четырнадцатый» wrongly begins with a copy of the whole text of «Отрывок тринадцатый» (its first five paragraphs): dropped
DROP_FIRST = {14: 5}
out, used = [], 0
for i, key in enumerate(KEYS, 1):
    t = open(f"raw/f{i:02d}.html", encoding="utf-8").read()
    body = t[t.index('id="mw-content-text"'):t.index("printfooter")]
    body = body[body.index("</ul></div>") if False else 0:]
    ps = []
    for p in re.findall(r"<p[^>]*>(.*?)</p>", body, re.S):
        p = re.sub(r"<sup[^>]*>.*?</sup>", "", p, flags=re.S)
        p = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ")
        p = re.sub(r"\s+", " ", p).strip()
        if p and p != "Страница не проверялась" and not p.startswith("Если произведение является переводом"):   # Wikisource's copyright notice inside page 10
            ps.append(p)
    if i in DROP_FIRST:
        n = DROP_FIRST[i]
        assert ps[:n] == out[-1]["paragraphs"][:n]
        ps = ps[n:]
    for ch, a, b in FIXES:
        if ch == i:
            k = [n for n, p in enumerate(ps) if a in p]
            assert len(k) == 1, (ch, a, k)
            ps[k[0]] = ps[k[0]].replace(a, b); used += 1
    out.append({"part": key, "paragraphs": ps, "other_blocks": []})
assert used == len(FIXES)
print("fixes applied:", used, "; dropped duplicate paragraphs of XIV:", DROP_FIRST[14])
for x in out:
    for p in x["paragraphs"]:
        assert not re.search(r"[A-Za-z{}<>|=]|&#", p), (x["part"], p)
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
