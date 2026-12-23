#!/usr/bin/env python3
"""Reads raw/source.wiki into a flat list of items:
("part", "I"), ("sec", "I"), ("who", "Тамара"), ("rule",), ("dots", text), ("break",), ("line", indent, text)."""
import re


def wiki():
    s = open("raw/source.wiki", encoding="utf-8").read()
    s = s[s.index("<poem>") + 6:s.index("</poem>")]
    out, marks, count = [], [], 0
    for t in s.split("\n"):
        t = t.strip()
        if t.startswith("[[Файл"):
            continue
        if not t:
            out.append(("break",)); continue
        m = re.match(r"\{\{poem-section\|(.*?)\}\}$", t)
        if m:
            out.append(("part", m[1].split()[1]) if m[1].startswith("ЧАСТЬ") else ("sec", m[1])); continue
        m = re.match(r"\{\{[Rr]azr\|(.*?)\}\}$", t)
        if m:
            out.append(("who", m[1])); continue
        if "_____" in t:
            out.append(("rule",)); continue
        if t.startswith("{{ext|1|"):
            out.append(("dots",)); continue
        ind = 0
        m = re.match(r"\{\{indent\|(\d+)\}\}", t)
        if m:
            ind, t = int(m[1]), t[m.end():]
        m = re.match(r"\{\{№\|(\d+)\}\}", t)
        no = None
        if m:
            no, t = int(m[1]), t[m.end():]
        if not ind:
            count += 1
        if no:
            marks.append((no, count, t))
        note = bool("<ref>" in t)
        t = re.sub(r"<ref>.*?</ref>", "*" if note else "", t).replace("''", "")
        assert not re.search(r"\{\{|\[\[|<", t), t
        out.append(("line", ind, t))
    return out, marks, count


A = "\u0301"
# Changes to the Wikisource text: (start of the Wikisource line, wrong, right). Each reading is what FEB-web prints for the same 1989 edition;
# the word and punctuation changes are also what ilibrary.ru (Pravda 1988) prints. Stress marks are those of the printed edition.
FIXES = [
    ("Под ним Казбек", "Казбек как", "Казбек, как"),
    ("Едва ль сравнится", "улыбкой", "улыбкой,"),
    ("Тут с давних", "давних пор", "давних лет"),
    ("Грудь высоко", "дышит:", "дышит;"),
    ("На воздушном", "океане", "океане,"),
    ("Гостить я буду", "денницы,", "денницы"),
    ("Манил и звал", "но куда", "но — куда"),
    ("Хранитель грешницы", "прекрасной", "прекрасной,"),
    ("Я гордо снял", "терновый;", "терновый,"),
    ("Кто б ни был", "случайный,", "случайный, —"),
    ("Твой стан", "обовью;", "обовью,"),
    ("Чтоб навожденье", "навожденье", "наважденье"),
    ("И, сжаты", "рукою", "рукою,"),
    ("Мелькнувши, по", "Мелькнувши,", "Мелькнувши"),
    ("Когда болезнь", "сковала,", "сковала"),
    ("Ни грусть, ни радость", "дней…", "дней."),
    ("И, низвергаясь", "туманы", "туманы,"),
    ("И блещет как", "блещет как", "блещет, как"),
    ("Да он и не взял", "и не взял", f"и не{A} взял"),
    ("Не придут", "придут", f"при{A}дут"),
    ("И на шелковые", "шелковые", f"шелко{A}вые"),
    ("Слеза тяжелая", "катится", f"кати{A}тся"),
    ("Клянуся сонмищем", "духов", f"духо{A}в"),
    ("Толпу духов", "духов", f"духо{A}в"),
]
# Lermontov's own footnotes: (start of the line, word that gets the *, the note). Wikisource has only two of the six; the rest are from FEB-web.
NOTES = [("Покрыта белою чадрой", "чадрой,", "Покрывало."), ("Звучит зурна", "зурна", "Вроде волынки."),
         ("Его чухи", None, "Верхняя одежда с откидными рукавами."), ("Привстав на звонких", "стременах,", "Стремена у грузин вроде башмаков из звонкого металла."),
         ("Надвинув на брови", "папах,", "Шапка вроде ериванки."), ("Чингура", None, "Род гитары.")]
# two blank lines of Wikisource that fall inside a sentence (they are page turns of the printed book, not stanza breaks)
NO_BREAK_BEFORE = ("Его чухи", "Отречься ныне")


def blocks():
    """The poem as printed: [("part", p) | ("sec", n) | ("who", name) | ("rule",) | ("dots",) | ("st", [(indent, line), ...])]."""
    out, marks, count = wiki()
    assert count == 1132 and all(n == c for n, c, _ in marks) and len(marks) > 200, (count, len(marks))
    lines = [i for i, x in enumerate(out) if x[0] == "line"]
    for start, bad, good in FIXES:
        hit = [i for i in lines if out[i][2].replace("\xa0", " ").startswith(start)]
        assert len(hit) == 1 and bad in out[hit[0]][2], (start, hit)
        out[hit[0]] = ("line", out[hit[0]][1], out[hit[0]][2].replace(bad, good, 1))
    for start, word, _ in NOTES:
        hit = [i for i in lines if out[i][2].startswith(start)]
        assert len(hit) == 1, (start, hit)
        t = out[hit[0]][2]
        if word:
            assert word in t, (word, t)
            out[hit[0]] = ("line", out[hit[0]][1], t.replace(word, word + "*", 1))
        else:
            assert "*" in t, t
    res, cur, skip = [], [], False
    for i, x in enumerate(out):
        if x[0] == "break":
            nxt = next((y for y in out[i + 1:] if y[0] != "break"), None)
            if nxt and nxt[0] == "line" and nxt[2].startswith(NO_BREAK_BEFORE):
                continue
        if x[0] == "line":
            cur.append((x[1], x[2]))
            continue
        if cur:
            res.append(("st", cur)); cur = []
        if x[0] != "break":
            res.append(x)
    if cur:
        res.append(("st", cur))
    return res
