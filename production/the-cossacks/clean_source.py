#!/usr/bin/env python3
"""raw/ws_chapters.json (ru.wikisource.org «Казаки (Толстой)», the text of Complete Works in 90 volumes, vol. 6, Moscow 1936, chapters I-XLII;
see extract_ws.py) -> source_clean.json, compared word for word with az.lib.ru (compare_source.py: the two copies are of different editions in spelling,
a few words and the paragraphing; Wikisource is taken as the base because it keeps the 1936 text and its paragraphs).
Done to the text: the author's own footnotes stand inline in [square brackets] after the word (as on lib.ru); the editors' bracketed Russian translations of foreign phrases are
left out (raw/ws_editor_notes.json); the editorial stress marks (combining accents, e.g. «что́») are removed; each song (verse block) is one paragraph, lines joined by a space.
Fixes (the only ones; each restores a word or a letter, see FIXES; lists in fixes.json): scan errors of the Wikisource copy that az.lib.ru shows to be errors,
and six paragraphs that the page breaks of the print edition had cut in two (MERGE) are joined again."""
import json, re
src = json.load(open("raw/ws_chapters.json", encoding="utf-8"))
# (chapter or "*", wrong, right, how many times)
FIXES = [
    ("II", "от ношения", "отношения", 1), ("II", "у пего", "у него", 1), ("II", "и копчено", "и кончено", 1),
    ("V", "женщинаг", "женщина", 1), ("VI", "казакамъ", "казакам", 1),
    ("*", "кошкилъды", "кошкильды", 2), ("XII", "нянюик", "нянюка", 1), ("*", "помолитъ", "помолить", 2),
    ("XIV", "татарскомъ", "татарском", 1), ("XV", "тоски одиночества", "тоски и одиночества", 1), ("XV", "какой- то", "какой-то", 1),
    ("XX", "лактать", "лакать", 1), ("XXII", "илъньяпа", "ильньяпа", 1), ("XXII", "понизив голову", "понизив голос", 1),
    ("XXVII", "по двору. Копь действительно", "по двору. Конь действительно", 1), ("XXIX", "черными янтарными", "черными и янтарными", 1),
    ("XXIV", "А Марьяка пришла", "А Марьянка пришла", 1), ("XL", "в их главах", "в их глазах", 1), ("XLII", "Лa филь", "Ла филь", 1),
    # Latin letters inside Cyrillic words (scan): a, p, y
    ("XXXIII", "зa", "за", 2), ("XXXIII", "paз", "раз", 1), ("XXXIII", "Лyкашки", "Лукашки", 1), ("XXXIV", "зa", "за", 1), ("XXXV", "зa", "за", 1),
    ("XXXVII", "зa", "за", 1), ("XXXVII", "paз", "раз", 1), ("XXXVIII", "зa", "за", 3), ("XXXVIII", "paз", "раз", 1), ("XL", "зa", "за", 2), ("XL", "paз", "раз", 1),
    # the song of the falcon (ch. XXVII): two lines of the call, missing in the Wikisource copy, restored after az.lib.ru
    ("XXVII", "Манил он ясного сокола на праву руку. Ответ держит",
     "Манил он ясного сокола на праву руку: «Поди, поди, сокол, на праву руку, За тебя меня хочет православный царь Казнить-вешать». Ответ держит", 1),
]
# page-break splits in the print edition: (chapter, paragraph number of the first piece) -> joined with the next one
MERGE = [("VII", 37), ("XVI", 1), ("XVIII", 31), ("XXVII", 39), ("XXVII", 45), ("XL", 15)]
log = []
out = []
for ch in src:
    k = ch["part"]; paras = [re.sub(r"[̀́]", "", p) for p in ch["paragraphs"]]
    for part, a, b, n in FIXES:
        if part not in (k, "*"): continue
        got = sum(p.count(a) for p in paras)
        if part == "*":
            if got == 0: continue
        else:
            if got != n: print("NOT FOUND", k, repr(a), got, n); continue
        paras = [p.replace(a, b) for p in paras]
        log.append({"chapter": k, "was": a, "now": b, "times": got})
    for part, i in sorted([m for m in MERGE if m[0] == k], key=lambda x: -x[1]):
        paras[i - 1:i + 1] = [paras[i - 1] + " " + paras[i]]
        log.append({"chapter": k, "merged paragraphs": [i, i + 1], "reason": "split by a page break of the print edition"})
    out.append({"part": k, "paragraphs": paras})
tot = {}
for f in log:
    if "was" in f and f["was"] in ("кошкилъды", "помолитъ"): tot[f["was"]] = tot.get(f["was"], 0) + f["times"]
assert tot == {"кошкилъды": 2, "помолитъ": 2}, tot
assert len(out) == 42
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words;", len(log), "fix entries")
