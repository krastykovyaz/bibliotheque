#!/usr/bin/env python3
"""raw/ws/<part>_<chapter>.txt (ru.wikisource.org, "Идиот (Достоевский)", raw wikitext of the 50 chapter pages; the text is the Dostoevsky 30-volume edition, with the letter yo)
-> source_clean.json (50 chapters, keys "1.I".."4.XII") and raw/notes_ru.json (the editorial footnotes: French phrases translated into Russian; not part of the text).
Mechanical changes only: wiki markup, page template, categories and interwiki links removed; footnotes <ref> kept apart; no-break spaces -> ordinary spaces;
a verse quotation of 4 or more lines keeps one line per paragraph, shorter quoted verse is joined into one paragraph; the title of Ippolit's confession becomes a '§ ' heading.
Obvious scan errors fixed: FIXES below (and listed in source_fixes.json)."""
import glob, json, re, os
ROM = {"I": 1, "II": 2, "III": 3, "IV": 4}
def rn(s):
    v = {"I": 1, "V": 5, "X": 10, "L": 50}; t = 0
    for i, c in enumerate(s):
        t += -v[c] if i + 1 < len(s) and v[s[i + 1]] > v[c] else v[c]
    return t
files = sorted(glob.glob("raw/ws/*.txt"), key=lambda f: tuple(rn(x) for x in os.path.basename(f)[:-4].split("_")))
assert len(files) == 50
FIXES = [   # (chapter, old, new): obvious scan errors of the wikisource text, confirmed against the independent az.lib.ru text (raw/lib_u.html) or by grammar; every one occurs once
 ("1.V", "должно быть,, сильно", "должно быть, сильно"), ("1.XIII", "главное чтоб,, было", "главное чтоб, было"), ("4.II", "доказанная,, и я", "доказанная, и я"),
 ("1.X", "вскрикнули вдруг, вся трепеща", "вскрикнула вдруг, вся трепеща"), ("1.X", "Здравствуй, Галька, подлец", "Здравствуй, Ганька, подлец"),
 ("1.XI", "постоял ша пороге", "постоял на пороге"), ("1.XI", "из женских равных вопросов", "из женских разных вопросов"),
 ("2.VIII", "Я хотя и тал, что", "Я хотя и знал, что"), ("2.VIII", "я от липа всех", "я от лица всех"), ("4.VI", "ни га что не в состоянии", "ни за что не в состоянии"),
 ("4.VII", "а туг из-за глиняного", "а тут из-за глиняного"), ("4.V", "с этой тонки зрения", "с этой точки зрения"), ("4.V", "чрезвычайна довольная", "чрезвычайно довольная"),
 ("4.I", "вот что помещало мне открыть", "вот что помешало мне открыть"), ("4.V", "она искрення, и знаете", "она искренна, и знаете"), ("4.IX", "Дарии Алексеевны", "Дарьи Алексеевны"),
 ("4.IV", "человек величавшего ума", "человек величайшего ума")]
src, notes, fixes_done = [], {}, []
for f in files:
    p, c = os.path.basename(f)[:-4].split("_")
    key = f"{ROM[p]}.{c}"
    t = open(f, encoding="utf-8").read().replace("\xa0", " ").replace("\r", "")
    t = re.sub(r"^\{\{Отексте.*?\n ?\}\}\n", "", t, count=1, flags=re.S)
    t = re.split(r"\n\[\[Категория:", t)[0]
    t = re.sub(r"<ref name=\"[^\"]*\"\s*/>", "", t)
    nts = [re.sub(r"\s+", " ", n).strip() for n in re.findall(r"<ref[^>]*>(.*?)</ref>", t, flags=re.S)]
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<references\s*/>", "", t)
    t = re.sub(r"</?div[^>]*>", "\n", t)
    t = re.sub(r"</?blockquote>", "\n\n", t)
    t = re.sub(r"\{\{nobr\|([^}]*)\}\}", r"\1", t)
    t = t.replace("'''", "").replace("''", "")
    # verse blocks
    def poem(m):
        body = m.group(1).replace("<poem>", "").replace("</poem>", "")
        lines = [re.sub(r"\s*<br\s*/>\s*", " ", l).strip() for l in body.split("\n") if l.strip()]
        lines = [l.strip(" |") if l.strip().endswith("|") else l for l in lines]
        return "\n\n" + ("\n\n".join(lines) if len(lines) >= 4 else " ".join(lines)) + "\n\n"
    t = re.sub(r"\{\{poem1\|\|(.*?)\|\}\}", poem, t, flags=re.S)
    t = re.sub(r"<br\s*/?>", " ", t)
    assert "<" not in t and "{{" not in t and "[[" not in t, (key, re.findall(r"<[^>]*>|\{\{[^}]*|\[\[[^\]]*", t)[:3])
    paras = [re.sub(r"[ \t]+", " ", x).strip() for x in re.split(r"\n\s*\n", t)]
    paras = [x for x in paras if x and x != "----"]      # "----" is a wiki horizontal rule, not text
    paras = [x.replace("\n", " ") for x in paras]
    paras = [re.sub(r"»\|«", "» «", x) for x in paras]          # a poem1 template with two arguments (the epigraph and its signature in 4.IV)
    paras = ["§ " + x.strip("= ") if x.startswith("===") else re.sub(r" {2,}", " ", x) for x in paras]   # the heading 'Заключение' of 4.XII; a double space in the date line
    paras = ["§ " + x.strip("«»") if x == "«МОЕ НЕОБХОДИМОЕ ОБЪЯСНЕНИЕ»" else x for x in paras]
    src.append({"part": key, "paragraphs": paras}); notes[key] = nts
import os
log = []
READER_FIXES = json.load(open("review/ru_fixes_accepted.json", encoding="utf-8")) if os.path.exists("review/ru_fixes_accepted.json") else []   # found by the second readers
for ch, old, new in FIXES + [tuple(x) for x in READER_FIXES]:
    x = next(x for x in src if x["part"] == ch)
    hit = [i for i, p in enumerate(x["paragraphs"]) if old in p]
    assert len(hit) == 1 and x["paragraphs"][hit[0]].count(old) == 1, (ch, old, hit)
    x["paragraphs"][hit[0]] = x["paragraphs"][hit[0]].replace(old, new); log.append([ch, hit[0], old, new])
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(src, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/notes_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
n = sum(len(re.findall(W, p)) for x in src for p in x["paragraphs"] if not p.startswith("§"))
print(len(src), "chapters,", sum(len(x["paragraphs"]) for x in src), "paragraphs,", n, "RU words")
