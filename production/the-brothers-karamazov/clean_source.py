#!/usr/bin/env python3
"""raw/ws/<Книга_xxx>__<chapter>.txt, Эпилог__<chapter>.txt, От_автора.txt (ru.wikisource.org, "Братья Карамазовы (Достоевский)", raw wikitext of the 96 chapter pages + the author's note)
-> source_clean.json (97 entries; keys "0.I" = От автора, "1.I".."12.XIV" = book.chapter, "E.I".."E.III" = Эпилог) and raw/titles_ru.json (chapter titles, book titles) and raw/notes_ru.json (footnotes of the wiki, kept apart).
Mechanical changes only: wiki markup, page template, headings, categories and interwiki links removed; footnotes <ref> kept apart; no-break spaces -> ordinary spaces; verse quotations: a quoted poem of 4 or more lines keeps one line per paragraph, shorter verse is joined into one paragraph.
Obvious scan errors fixed: FIXES below and the readers' list review/ru_fixes_accepted.json (all listed in source_fixes.json)."""
import glob, json, re, os, html
ORD = {"первая": 1, "вторая": 2, "третья": 3, "четвёртая": 4, "пятая": 5, "шестая": 6, "седьмая": 7, "восьмая": 8, "девятая": 9, "десятая": 10, "одиннадцатая": 11, "двенадцатая": 12}
RV = {"I": 1, "V": 5, "X": 10, "L": 50}
def rn(s):
    t = 0
    for i, c in enumerate(s):
        t += -RV[c] if i + 1 < len(s) and RV[s[i + 1]] > RV[c] else RV[c]
    return t
FIXES = [   # (chapter, old, new): obvious scan errors, every one occurs once in its chapter
]
entries = []
for f in glob.glob("raw/ws/*.txt"):
    b = os.path.basename(f)[:-4]
    if b == "От_автора": entries.append(((0, 1), "0.I", f)); continue
    a, c = b.split("__")
    if a == "Эпилог": entries.append(((13, rn(c)), f"E.{c}", f)); continue
    n = ORD[a.split("_")[1]]
    entries.append(((n, rn(c)), f"{n}.{c}", f))
entries.sort()
assert len(entries) == 97, len(entries)
src, notes, titles, btitles = [], {}, {}, {}
for _, key, f in entries:
    t = open(f, encoding="utf-8").read().replace("\xa0", " ").replace("\r", "")
    t = re.sub(r"^\{\{Отексте.*?\n ?\}\}[^\n]*\n", "", t, count=1, flags=re.S)
    t = re.split(r"\n\[\[Категория:", t)[0]
    t = re.sub(r"\{\{Опечатка\|[^|}]*\|([^|}]*)\|[^|}]*\}\}", r"\1", t)     # wikisource marks edition misprints: {{Опечатка|printed|correct|source}}; the corrected form is kept (listed in source_fixes.json)
    t = re.sub(r"\{\{lang-fr\|([^}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{Примечание ВТ\|(.*?)\}\}", lambda m: "<ref>" + m.group(1) + "</ref>", t)
    t = re.sub(r"\{\{(примечания\|[^}]*|Примечания ВТ)\}\}", "", t)
    t = t.replace("{{NB}}", "NB").replace("{{indent|6}}", "")
    t = re.sub(r"\{\{right\|(.*?)\}\}", r"\1", t)
    t = re.sub(r"<center>(.*?)</center>", r"<div>\1</div>", t)
    t = re.sub(r"<ref name=\"[^\"]*\"\s*/>", "", t)
    nts = [re.sub(r"\s+", " ", n).strip() for n in re.findall(r"<ref[^>]*>(.*?)</ref>", t, flags=re.S)]
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<references\s*/>", "", t)
    m = re.search(r"<div[^>]*>\s*''([^']*)''\s*</div>", t)      # the book title line above the first chapter of a book
    if m: btitles[key.split(".")[0]] = m.group(1).strip()
    t = re.sub(r"<div[^>]*>\s*''[^']*''\s*</div>", "", t, count=1)
    m = re.search(r"^==\s*(.*?)\s*==\s*$", t, flags=re.M)
    titles[key] = re.sub(r"^[IVXL]+\.\s*", "", m.group(1)) if m else ""
    t = re.sub(r"__[A-Z]+__", "", t)
    t = re.sub(r"^==[^=].*==\s*$", "", t, count=1, flags=re.M)      # the chapter title
    t = re.sub(r"^=+\s*(.*?)\s*=+\s*$", lambda m: "\n\n§ " + m.group(1) + "\n\n", t, flags=re.M)     # sub-headings of Zosima's life and teachings
    t = re.sub(r"</?(onlyinclude|noinclude|div)[^>]*>", "\n", t)
    t = re.sub(r"</?blockquote>", "\n\n", t)
    t = re.sub(r"\{\{nobr\|([^}]*)\}\}", r"\1", t)
    t = t.replace("'''", "").replace("''", "")
    def poem(m):
        body = m.group(1).replace("<poem>", "").replace("</poem>", "")
        lines = [re.sub(r"\s*<br\s*/>\s*", " ", l).strip() for l in body.split("\n") if l.strip()]
        lines = [l.strip(" |") if l.strip().endswith("|") else l for l in lines]
        return "\n\n" + ("\n\n".join(lines) if len(lines) >= 4 else " ".join(lines)) + "\n\n"
    t = re.sub(r"\{\{poem1\|\|(.*?)\|\}\}", poem, t, flags=re.S)
    t = re.sub(r"<poem>(.*?)</poem>", poem, t, flags=re.S)
    t = re.sub(r"<br\s*/?>", " ", t)
    t = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", t); t = re.sub(r"\[\[([^\]|]*)\]\]", r"\1", t)   # wiki links keep their text
    assert "<" not in t and "{{" not in t and "[[" not in t, (key, re.findall(r"<[^>]*>|\{\{[^}]*|\[\[[^\]]*", t)[:3])
    paras = [re.sub(r"[ \t]+", " ", x).strip() for x in re.split(r"\n\s*\n", t)]
    paras = [x for x in paras if x and x != "----"]
    paras = [x.replace("\n", " ") for x in paras]
    paras = [re.sub(r" {2,}", " ", html.unescape(x).replace("\xa0", " ")).strip() for x in paras]
    paras = [x for x in paras if x]
    src.append({"part": key, "paragraphs": paras}); notes[key] = nts
log = []
READER_FIXES = json.load(open("review/ru_fixes_accepted.json", encoding="utf-8")) if os.path.exists("review/ru_fixes_accepted.json") else []
XREAD = json.load(open("review/../raw/cmp_review.json", encoding="utf-8"))["ru_fixes"] if os.path.exists("raw/cmp_review.json") else []   # the az.lib.ru cross-check (cmp_lib.py + reader); three doubtful ones are not applied
UNSURE = {"воняло", "на полу", "случаи с отцом"}
XFIX = [(x["chapter"], x["old"], x["new"]) for x in XREAD if x["old"] not in UNSURE and not any(u in x["old"] for u in UNSURE)]
for ch, old, new in FIXES + [tuple(x) for x in READER_FIXES] + XFIX:
    x = next(x for x in src if x["part"] == ch)
    hit = [i for i, p in enumerate(x["paragraphs"]) if old in p]
    assert len(hit) == 1 and x["paragraphs"][hit[0]].count(old) == 1, (ch, old, hit)
    x["paragraphs"][hit[0]] = x["paragraphs"][hit[0]].replace(old, new); log.append([ch, hit[0], old, new])
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(src, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/notes_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"chapters": titles, "books": btitles}, open("raw/titles_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
n = sum(len(re.findall(W, p)) for x in src for p in x["paragraphs"] if not p.startswith("§"))
print(len(src), "chapters,", sum(len(x["paragraphs"]) for x in src), "paragraphs,", n, "RU words")
