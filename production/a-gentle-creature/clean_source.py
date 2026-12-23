#!/usr/bin/env python3
"""raw/ws_00.wiki ... ws_10.wiki (ru.wikisource.org, «Кроткая (Достоевский)»: «От автора», Глава первая I-VI, Глава вторая I-IV; the text of ilibrary.ru) -> source_clean.json.
Compared word for word with raw/il_1..11.html (ilibrary.ru, cp1251): see compare_source.py. Wikisource templates, notes and links are removed. The only changes are the two fixes in FIXES (obvious scan errors). Where the two copies differ elsewhere, ilibrary has the scan errors («мыли», «зезде», «чему хуже», «дорог», «была их личное»); the doubtful places kept as in Wikisource: «всё вольные мысли» (il: «больные»), «и остался без гроша» (il: «но я остался»), «я не мог куда-нибудь на железную дорогу» (il: «не мог пойти куда-нибудь»).
Part keys: "0" = «От автора»; "1.I"-"1.VI" = Глава первая, главы I-VI; "2.I"-"2.IV" = Глава вторая, главы I-IV (the author's own numbering and chapter titles)."""
import json, re

KEYS = ["0"] + [f"1.{r}" for r in "I II III IV V VI".split()] + [f"2.{r}" for r in "I II III IV".split()]


def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{Отексте.*?\n\}\}(?:__NOTOC____NOEDITSECTION__)?", "", raw, flags=re.S)
    raw = re.sub(r"__NOTOC__|__NOEDITSECTION__", "", raw)
    raw = re.sub(r"\{\{примечания\}\}", "", raw)
    raw = re.sub(r"\{\{Собрание сочинений[^}]*\}\}", "", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"(?m)^=+ .*? =+\s*$", "", raw)
    raw = re.sub(r"</?div[^>]*>", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = raw.replace("&nbsp;", " ").replace("''", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


FIXES = [("зла мне нанес в полу,", "зла мне нанес в полку,"),          # fix 1 (Wikisource typo; ilibrary has «в полку»)
         ("молча возвращались, Почему", "молча возвращались. Почему"),
         ("pro и contra 1,", "pro и contra,"),                                # fixes 3-4: the editors' footnote numbers left in both copies
         ("à l'anglaise 1,", "à l'anglaise,"),
         ("уже на раз допускалось", "уже не раз допускалось"),              # fixes 5-10: scan errors present in both copies
         ("тога как вы честнее", "тогда как вы честнее"),
         ("ничего на помня", "ничего не помня"),
         ("и в друг, видя", "и вдруг, видя"),
         ("не сказал ин слова", "не сказал ни слова"),
         ("Внутренне сотрясение", "Внутреннее сотрясение"),
         ("совершено ужасных", "совершенно ужасных")]     # fix 2 (comma for a full stop; ilibrary has the full stop)
parts = [{"part": k, "paragraphs": clean(open(f"raw/ws_{i:02d}.wiki", encoding="utf-8").read())} for i, k in enumerate(KEYS)]
for a, b in FIXES:
    hit = [(x, n) for x in parts for n, p in enumerate(x["paragraphs"]) if a in p]
    assert len(hit) == 1, a
    hit[0][0]["paragraphs"][hit[0][1]] = hit[0][0]["paragraphs"][hit[0][1]].replace(a, b)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
