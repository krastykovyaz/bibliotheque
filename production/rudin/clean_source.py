#!/usr/bin/env python3
"""raw/w1.html ... w12.html, wE.html (ru.wikisource.org, «Рудин (Тургенев)», chapters I-XII and «Эпилог»; Wikisource's source is ilibrary.ru)
-> source_clean.json. Compared word by word with raw/lib_rudin.html (az.lib.ru, independent copy; see compare_source.py).
Only the paragraphs (<p>) of the text are taken; tags, footnote marks and wiki furniture are removed; text is otherwise exactly as published.
The fixes (the only ones, each restores a word) are in FIXES below. Chapters: I-XII and «Эпилог»."""
import html, json, re

KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]
FILES = [f"raw/w{i}.html" for i in range(1, 13)] + ["raw/wE.html"]
FIXES = [   # (wrong, right): each is applied exactly once; every fix restores the word the author wrote (scan errors of the Wikisource/ilibrary copy; lib.ru agrees)
    ("полотняном метке", "полотняном мешке"),
    ("(on старался", "(он старался"),
    ("Талъберга", "Тальберга"),
    ("— A! Constantin!", "— А! Constantin!"),                 # Latin A -> Cyrillic
    ("храматыка e выскусьтво правильно", "храматыка е выскусьтво правыльно"),   # Latin e -> Cyrillic; the author's Little-Russian spelling
    ("messieurs el mesdames", "messieurs et mesdames"),
    ("Эхо не мое дело", "Это не мое дело"),
    ("du prosloï", "du prostoï"),
    ("Дмитрии Николаевич Рудин, — доложил", "Дмитрий Николаевич Рудин, — доложил"),
    ("сказала ей, что он давно", "сказал ей, что он давно"),
    ("промолвила Александра Павлова.", "промолвила Александра Павловна."),
    ("А здесь почты никого", "А здесь почти никого"),
    ("определять человеку!", "определять человека!"),
    ("из мифология и", "из мифологии и"),
    ("Нет… A вы любите", "Нет… А вы любите") if False else ("Constantin… A вы любите", "Constantin… А вы любите"),
    ("вот человек, столько талантов", "вот человек, сколько талантов"),
    ("не сто?ят", "не стоят"),
    ("запла?чу", "заплачу"),
    ("не сто?ите", "не стоите"),
    ("в легком, сквозной", "в легкой, сквозной"),
    ("точно том же голосом", "точно тем же голосом"),
    ("уверена и своем", "уверена в своем"),
    ("меня стадо,", "меня стало,"),
    ("я нам сейчас сказал", "я вам сейчас сказал"),
    ("о поэзия —", "о поэзии —"),
    ("как бы во сие", "как бы во сне"),
    ("он i пожал", "он пожал"),                                # stray scan letter
    ("После этою всякий", "После этого всякий"),
    ("в серой шипели", "в серой шинели"),
    ("приятно нести под руку", "приятно вести под руку"),
]


def paragraphs(path):
    h = open(path, encoding="utf-8").read()
    j = h.find('<div class="mw-content-ltr mw-parser-output"')
    h = h[j:]
    a = h.find('<h2 id=')
    h = h[a:]
    h = re.split(r'<!--\s*\nNewPP|<div class="printfooter"|<div class="ws-noexport" id="ws-footer"|<table class="headertemplate ws-noexport"', h)[0]
    h = re.sub(r'<h2.*?</h2>|<div class="mw-heading.*?</div>', '', h, flags=re.S)
    h = re.sub(r'<sup[^>]*class="reference".*?</sup>', '', h, flags=re.S)
    out = []
    for p in re.findall(r'<p[^>]*>(.*?)</p>', h, flags=re.S):
        t = re.sub(r'<[^>]+>', '', p)
        t = html.unescape(t).replace(' ', ' ').replace('́', '')
        t = re.sub(r'\s+', ' ', t).strip()
        if t:
            out.append(t)
    return out


def apply_fixes(parts):
    for wrong, right in FIXES:
        hits = 0
        for x in parts:
            for i, p in enumerate(x["paragraphs"]):
                if isinstance(wrong, str):
                    n = p.count(wrong); x["paragraphs"][i] = p.replace(wrong, right)
                else:
                    x["paragraphs"][i], n = wrong.subn(right, p)
                hits += n
        assert hits == 1, (wrong, hits)


parts = []
for k, f in zip(KEYS, FILES):
    ps = paragraphs(f)
    ps = [html.unescape(p) for p in ps]
    parts.append({"part": k, "paragraphs": ps})
apply_fixes(parts)
# two verse passages that Wikisource sets as poem blocks (<dl>), missing from the <p> text; restored from the same place in the lib.ru copy and Wikisource's own <dl>;
# each poem is one paragraph, its lines joined by a space
INSERTS = [("VIII", "приводил следующие строки поэта Айбулата:", "И до конца печальных дней Ни гордый опыт, ни рассудок Не изомнут рукой своей Кровавых жизни незабудок."),
           ("XI", "Вот что ей вышло:", "Кто чувствовал, того тревожит Призрак невозвратимых дней… Тому уж нет очарований, Того змея воспоминаний, Того раскаянье грызет…")]
for part, tail, verse in INSERTS:
    x = next(x for x in parts if x["part"] == part)
    i = [k for k, p in enumerate(x["paragraphs"]) if p.endswith(tail)]
    assert len(i) == 1, (part, tail)
    x["paragraphs"].insert(i[0] + 1, verse)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
