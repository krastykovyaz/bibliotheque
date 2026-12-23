#!/usr/bin/env python3
"""«Соборяне» (Лесков, хроника, 1872): raw/lib_soboryane.html (az.lib.ru/l/leskow_n_s/text_1872_soboryne.shtml, cp1251: Н. С. Лесков, Собрание сочинений в 12 т., М., Правда, 1989, т. 1,
OCR by sad369) -> source_clean.json. The chronicle has FIVE parts (Часть первая ... пятая; 17 + 13 + 23 + 12 + 20 = 85 chapters), the chapter numbers restart in every part, so the
keys follow the convention of notes-from-underground and sevastopol-sketches: part in roman numerals, a point, the chapter number in the part: "I.1" ... "V.20".
Compared word by word with ru.wikisource.org «Соборяне (Лесков)/ПСС 1902—1903 (ДО)» (raw/do_<part>_<chapter>.html, the 1902 edition in old spelling; Part 1 also as (ВТ), raw/vt_*.html):
see compare_source.py. The two texts are two editions (1902 and 1989) with many small spelling and wording variants; those variants are NOT touched (the az.lib.ru text is kept as the
published text). Only the scanning errors of the az.lib.ru copy are repaired (FIXES, each restores the word or sign that the Wikisource copy and the sense show).
What is done to the az.lib.ru text, and nothing else:
 - only the text of the chronicle (the headings «Часть ...», «Глава ...» give the keys; the chapter V subtitle «Демикотоновая книга протопопа Туберозова» and the editor's «Примечания» are left out);
 - the editor's translations of foreign words in braces {...} are removed;
 - typography: «--» -> «—», «...» -> «…», the straight quotation marks " -> « » (a quotation inside a quotation „ “; a quotation that runs on through several paragraphs is opened again in each);
 - the lines of poems and songs, which az.lib.ru sets one to a paragraph, are joined into the stanza paragraphs of the 1902 edition (MERGE; the line break becomes a space);
 - FIXES below."""
import html, json, re

PARTS = {1: 17, 2: 13, 3: 23, 4: 12, 5: 20}


def roman(n):
    r = ""
    for v, c in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: r += c; n -= v
    return r


FIXES = [   # (wrong, right): each applied exactly once, each restores what the author wrote
    ("а ты, Комарь, 6ултыхай.", "а ты, Комарь, бултыхай."),                       # digit 6 for б
    ("принесть лользу безмерную", "принесть пользу безмерную"),                    # л for п
    ("Пизонскнй в одинокой старости", "Пизонский в одинокой старости"),            # «нй» for «ий»
    ("Хранить ее на многие и счастчивые лета", "Хранить ее на многие и счастливые лета"),   # letter л dropped
    ("господь наш И. X. не только", "господь наш И. Х. не только"),                # Latin X for Cyrillic Х
    ("слуг ее злосовестливьгх и недоброслужащих", "слуг ее злосовестливых и недоброслужащих"),   # «ьг» for «ы»
    ('приключилось?" -. "Нет', 'приключилось?" -- "Нет'),                          # stray full stop after the dash
    ("Воззвание заключительное: не положи ее", '"Воззвание заключительное: не положи ее'),         # opening quotation mark dropped (the Wikisource copy has it)
]
# lines of verse and song joined into one paragraph: (part, chapter, first line, last line), 0-based paragraph numbers in the az.lib.ru text
MERGE = [(1, 2, 3, 5), (1, 4, 7, 10), (1, 4, 12, 15), (1, 4, 17, 18), (1, 5, 213, 216), (4, 1, 32, 36), (4, 2, 14, 17), (4, 7, 2, 9), (4, 7, 17, 20), (4, 7, 23, 24),
         (4, 7, 34, 47), (4, 11, 7, 11)]


def lib_chapters():
    h = open("raw/lib_soboryane.html", "rb").read().decode("cp1251", "replace")
    h = h[h.find("Собственно произведение"):]
    h = h[:h.find("Примечания</b>")]
    out, part, ch = {}, 0, 0
    for t in re.findall(r"<h4>.*?</h4>|<dd>.*?(?=<dd>|<h4>|$)", h, flags=re.S):
        txt = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ")
        txt = re.sub(r"\s+", " ", txt).strip()
        if t.startswith("<h4>"):
            if txt.startswith("Часть"): part += 1; ch = 0
            elif txt.startswith("Глава"): ch += 1; out[(part, ch)] = []
            continue
        if part and ch and txt:
            out[(part, ch)].append(txt)
    return out


def typography(p):
    p = re.sub(r"\{[^{}]*\}", "", p)
    p = p.replace("--", "—").replace("...", "…")
    p = re.sub(r" - ", " — ", p)
    p = re.sub(r"([,!?])-(?=\s)", r"\1 —", p)                    # «сомнение,- сказал»
    p = re.sub(r"(?<=\s)-(?=[\"А-Яа-я])", "— ", p)                # « -"Не трус?"», « -Ступай»
    p = re.sub(r" -$", " —", p)
    p = re.sub(r"\s+", " ", p).strip()
    p = re.sub(r"\s+([,.;:!?…])", r"\1", p)
    return p


def requote(paras, key):
    depth, out = 0, []
    for pi, p in enumerate(paras):
        s, n = "", len(p)
        for i, c in enumerate(p):
            if c != '"':
                s += c; continue
            prev = p[i - 1] if i else " "
            nxt = p[i + 1] if i + 1 < n else " "
            opening = prev in " —(«„" or i == 0
            if opening and nxt in " ,.;:!?)" and depth > 0:
                opening = False
            if opening:
                if depth == 0: s += "«"; depth = 1
                elif i == 0 and pi > 0: s += "«"          # a quotation that goes on from the paragraph before
                else: s += "„"; depth += 1
            else:
                assert depth > 0, ("closing quotation mark without an opening one", key, pi, p[max(0, i - 30):i + 10])
                if depth == 1: s += "»"; depth = 0
                else: s += "“"; depth -= 1
        out.append(s)
    assert depth == 0, ("unclosed quotation at the end of the chapter", key)
    return out


def apply_fixes(chapters):
    for wrong, right in FIXES:
        hits = 0
        for ps in chapters.values():
            for i, p in enumerate(ps):
                hits += p.count(wrong)
                ps[i] = p.replace(wrong, right)
        assert hits == 1, (wrong, hits)


if __name__ == "__main__":
    ch = lib_chapters()
    assert {k: sum(1 for kk in ch if kk[0] == k) for k in PARTS} == PARTS
    ch = {k: [re.sub(r"\s+", " ", re.sub(r"\{[^{}]*\}", "", p)).strip() for p in v] for k, v in ch.items()}
    apply_fixes(ch)
    for (p, c, a, b) in sorted(MERGE, key=lambda m: (m[0], m[1], -m[2])):
        v = ch[(p, c)]
        v[a:b + 1] = [" ".join(v[a:b + 1])]
    out = []
    for p in sorted(PARTS):
        for c in range(1, PARTS[p] + 1):
            ps = [typography(x) for x in ch[(p, c)]]
            ps = requote(ps, (p, c))
            ps = [x for x in ps if x]
            out.append({"part": f"{roman(p)}.{c}", "paragraphs": ps})
    json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
