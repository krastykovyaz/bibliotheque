#!/usr/bin/env python3
"""raw/v2.wiki (ru.wikisource.org, «История одного города (Салтыков-Щедрин)/Версия 2», from az.lib.ru, Collected Works in 20 volumes, vol. 8, 1969)
-> source_clean.json: 15 parts, and tr/NN.ru.txt (the same text with numbered paragraphs, for the translators).
Only markup and apparatus are removed, the words are those of the page:
- the asterisks that point to the academic edition's notes, the notes themselves, «Из других редакций» and the appendices are left out;
- the author's own footnotes (signed «Изд.») are kept after their paragraph, marked *; the two editors' glosses of Latin/French phrases are dropped;
- «?» inside a word is a lost stress mark and is restored as an accent (U+0301); FIXES lists every other correction of the transcription.
Verse lines are joined with "\\n" in one paragraph; "§ ..." is a subheading."""
import json, re

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]
HEADS = ["От издателя", "Обращение к читателю", "О корени происхождения глуповцев", "Опись градоначальникам", "Органчик", "Сказание о шести градоначальницах",
         "Известие о Двоекурове", "Голодный город", "Соломенный город", "Фантастический путешественник", "Войны за просвещение", "Эпоха увольнения от войн",
         "Поклонение мамоне и покаяние", "Подтверждение покаяния. Заключение", "Оправдательные документы"]
SUB = ["Картина глуповского междоусобия", "Во все места Российской Империи", "Закон 1-й", "Устав о добропорядочном пирогов печении", "I.", "II.", "III."]
# Misreadings in the transcription, each checked against the other transcription (crosscheck.py): (wrong, right, times it occurs). A space matches any space.
FIXES = [("прсестественно", "преестественно", 1), ("князъ", "князь", 1), ("за хотел", "захотел", 1), ("еше", "еще", 1), ("по всюду", "повсюду", 1),
         ("до ведении", "доведении", 1), ("прежняя голоса", "прежняя голова", 1), ("гал деть развевелено", "галдеть разве велено", 1),
         ("Амалькнн", "Амалькин", 1), ("столетня", "столетия", 1), ("жглел", "жалел", 1), ("на липах их", "на лицах их", 1), ("поспешепия", "поспешения", 1),
         ("всерадостиейшее", "всерадостнейшее", 1), ("a «Pyrethrum", "а «Pyrethrum", 1), ("m\u0435mento", "memento", 1), ("небыли", "не были", 1),
         ("faèons", "façons", 1), ("вес поголовно", "все поголовно", 1), ("чго", "что", 1), ("Грустилоба", "Грустилова", 1), ("на шли", "нашли", 1),
         ("ду маю", "думаю", 1), ("градо начальнику", "градоначальнику", 1), ("ие дозволял", "не дозволял", 1), ("вo", "во", 1),
         ("меропрятий", "мероприятий", 1),
         ("бит а 1734", "бит в 1734", 1), ("Разместил вымощенные", "Размостил вымощенные", 1)]


# stress marks lost as «?» at the end of a word (the other «?» followed by a small letter are real question marks)
ACCENTS = ["в каре?", "зелено? вино", "что? тут горит, что? пла", "на? бога лезти", "придет ужо?", "что? бы такое", "такое, что? до", "нищенская сума?", "что? я в сию ночь",
           "на слуху?", "плавна? и"]


def load():
    x = open("raw/v2.wiki", encoding="utf-8").read()
    x = x.replace("\u2007", "\xa0").replace("\u202f", "\xa0").replace("\u2009", " ")
    x = re.sub(r"^===.*===[\xa0 ]*$", lambda m: m.group(0).replace("\xa0", " ").rstrip(), x, flags=re.M)
    x = x[x.index("=== От издателя ==="):x.index("=== Из других редакций ===")]
    for a, b, n in FIXES:
        pat = r"(?<!\w)" + re.escape(a).replace("\\ ", r"\s") + r"(?!\w)"
        x, got = re.subn(pat, b.replace(" ", "\xa0") if a != "гал деть развевелено" else b, x)
        assert got == n, (a, got)
    for a in ACCENTS:
        x, got = re.subn(re.escape(a).replace("\\ ", r"(\s)"), lambda m: accent(m.group(0)), x)
        assert got == 1, (a, got)
    return x


def accent(t):
    return t.replace("?", "\u0301")


def clean(s):
    s = s.replace("''о''", "о́").replace("''", "").replace("*", "").replace("??", "")
    s = re.sub(r"(?<=[аеёиоуыэюяѣАЕЁИОУЫЭЮЯ])\?(?=[а-яё])", "\u0301", s)
    s = re.sub(r"горе\?(?=\sустремляющаяся)", "горе\u0301", s)
    return s.strip(" \t\xa0")


def parse():
    x = load()
    notes = []                                    # author's footnotes, in the order of their marks

    def hold(text):
        notes.append(clean(re.sub(r"\s*\n\s*", "\n", text.strip())))
        return f"\x00{len(notes) - 1}\x00"
    x = re.sub(r"\s*\{(Очевидно,\sчто\sлетописец.*?)\}", lambda m: hold(m.group(1)), x, flags=re.S)
    x = re.sub(r"<ref[^>]*>(.*?)</ref>", lambda m: hold(m.group(1)) if re.search("Изд|издател", m.group(1)) else "", x, flags=re.S)
    parts, cur, pending, verse = [], None, [], False
    heading_note = {}
    for line in x.split("\n"):
        line = line.strip(" \t")
        if not line:
            continue
        m = re.match(r"^===\s*(.*?)\s*===$", line)
        if m:
            h = clean(re.sub(r"<sup>\d</sup>", "", m.group(1)).replace("\xa0", " "))
            marked = "<sup>" in m.group(1)
            if len(parts) < len(HEADS) and h.startswith(HEADS[len(parts)]):
                cur = {"part": K[len(parts)], "paragraphs": []}
                parts.append(cur)
                if len(parts) == 4:
                    cur["paragraphs"].append("§ (1731—1826)")
            else:
                assert any(h.startswith(s) for s in SUB), h
                cur["paragraphs"].append("§ " + h)
            verse = False
            continue
        p = cur["paragraphs"]
        m = re.match(r"^<sup>1</sup>\s*(.*)$", line)
        if m:                                     # text of a footnote whose mark is on a heading or a by-line
            if pending:
                p.append("* " + clean(m.group(1))); pending.pop()
            else:
                heading_note[cur["part"]] = "* " + clean(m.group(1))
            continue
        m = re.match(r"^<div[^>]*>(.*?)</div>$", line)
        if m:
            v = clean(m.group(1))
            if "<sup>" in v:
                pending.append(1); v = clean(re.sub(r"<sup>1</sup>", "*", v).replace("*", "\x01")).replace("\x01", "*")
            if "Сочинил" in line:
                p.append(v); verse = False
            elif verse:
                p[-1] += "\n" + v
            else:
                p.append(v); verse = True
            continue
        verse = False
        m = re.match(r"^\{\{right\|(.*)\}\}$", line)
        if m:
            p.append("§ " + clean(m.group(1))); continue
        mark = "<sup>1</sup>" in line
        line = clean(line.replace("<sup>1</sup>", "\x01"))
        if mark:
            pending.append(1)
        line = line.replace("\x01", "*")
        ids = [int(i) for i in re.findall("\x00(\\d+)\x00", line)]
        p.append(re.sub("\x00\\d+\x00", "*", line))
        p.extend("* " + notes[i] for i in ids)
        if cur["part"] in heading_note:           # after the first paragraph of the part
            p.append(heading_note.pop(cur["part"]))
    assert len(parts) == 15 and not heading_note and not pending, (len(parts), heading_note, pending)
    bad = [t for d in parts for t in d["paragraphs"] if re.search(r"[{}<>\[\]|=?]{2}|[{}<>\[\]|=\x00]|&\w+;|\?[а-яё]", t)]
    assert not bad, bad[:10]
    used = sum(t.startswith("* ") for d in parts for t in d["paragraphs"])
    return parts, len(notes), used


if __name__ == "__main__":
    data, n, used = parse()
    json.dump(data, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("footnotes held", n, "in the text", used)
    for i, d in enumerate(data, 1):
        print(d["part"], len(d["paragraphs"]), sum(len(p.split()) for p in d["paragraphs"]))
        open(f"tr/{i:02d}.ru.txt", "w", encoding="utf-8").write("\n\n".join(f"[{n}] {p}" for n, p in enumerate(d["paragraphs"], 1)) + "\n")
