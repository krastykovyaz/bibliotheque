#!/usr/bin/env python3
"""raw/ru.wiki (ru.wikisource.org «Мать (Горький)»; M. Gorky, Polnoe sobranie sochinenij, t. 8, Nauka 1970, the 1907 text) -> source_clean.json.
Wikisource templates, categories and links are removed; the only text changes are the obvious scan errors listed in FIXES (each is checked to occur once).
Part keys: "1.I".."1.XXIX" = Часть первая, главы I-XXIX; "2.I".."2.XXIX" = Часть вторая, главы I-XXIX (the author's numbering)."""
import json, re

raw = open("raw/ru.wiki", encoding="utf-8").read()
raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
raw = re.sub(r"\[\[Категория:[^\]]*\]\]|\[\[fr:[^\]]*\]\]", "", raw)
raw = re.sub(r"</?div[^>]*>", "", raw)
raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
raw = raw.replace("&nbsp;", " ").replace("''", "")
parts, part, key = [], None, None
for line in raw.split("\n"):
    m = re.match(r"^(=+) (.*?) =+\s*$", line)
    if m:
        if m.group(2).startswith("ЧАСТЬ"):
            part = "1" if "ПЕРВАЯ" in m.group(2) else "2"
        else:
            parts.append({"part": f"{part}.{m.group(2)}", "paragraphs": []})
        continue
    t = re.sub(r"\s+", " ", line).strip()
    if t and parts:
        parts[-1]["paragraphs"].append(t)
# Wikisource leaves a stray " ." at the end of 22 paragraphs (after : ... ? ! .): removed (fix class A); "насолил ..." / "крестьяне ..." lose the space (class B)
for x in parts:
    x["paragraphs"] = [re.sub(r"(?<=[.:!?…]) \.$", "", p) for p in x["paragraphs"]]
    x["paragraphs"] = [p.replace("насолил ...", "насолил...").replace("крестьяне ...", "крестьяне...") for p in x["paragraphs"]]
assert not re.search(r"\{\{|\}\}|\[\[|<|\|", json.dumps(parts, ensure_ascii=False))
FIXES = [  # (old, new): obvious scan errors of the Wikisource copy, each found by comparison with az.lib.ru and/or by the reviewers; every old string occurs once
    ("Чай, Палагея-то", "Чай, Пелагея-то"),
    ("прибежал Федя Мазям", "прибежал Федя Мазин"),
    ("прошел мимо матеры", "прошел мимо матери"),
    ("во время первого обыска, сна чувствовала", "во время первого обыска, она чувствовала"),
    ("свивал ось ожесточение", "свивалось ожесточение"),
    ("разливая щи и лапту", "разливая щи и лапшу"),
    ("героизм твой стоит грот!", "героизм твой стоит грош!"),
    ("свободнейшие — в них наиболыпе красоты", "свободнейшие — в них наибольше красоты"),
    ("со стен и крыт, скуку с лиц", "со стен и крыш, скуку с лиц"),
    ("подходило народа, я один за другим", "подходило народа, и один за другим"),
    ("прямо на люден ехали", "прямо на людей ехали"),
    ("— ноют-то как!", "— поют-то как!"),
    ("поразила си своей ясной", "поразила ее своей ясной"),
    ("осматривала их липа, ее глаза", "осматривала их лица, ее глаза"),
    ("За ними гало несколько десятков", "За ними шло несколько десятков"),
    ("отскакивать г, сторону", "отскакивать в сторону"),
    ("родило ее сердце, — сна проговорила", "родило ее сердце, — она проговорила"),
    ("открыл его я протянул ей", "открыл его и протянул ей"),
    ("— К что же, какое наказание", "— И что же, какое наказание"),
    ("мелкими тагами", "мелкими шагами"),
    ("на ногах ж потирая", "на ногах и потирая"),
    ("закутала рог ему платком", "закутала рот ему платком"),
    ("девой рукой", "левой рукой"),
    ("ответить словами, они ответила молчаливым", "ответить словами, она ответила молчаливым"),
    ("В деревне; я о десяти лет здесь", "В деревне; я с десяти лет здесь"),
    ("Мы о ним земляки", "Мы с ним земляки"),
    ("его голое в холоде", "его голос в холоде"),
    ("кафтан я тихо", "кафтан и тихо"),
    ("зря исхизну", "зря исчезну"),
    ("мужики — аи-аи!", "мужики — ай-ай!"),
    ("оживленный ц подвижный", "оживленный и подвижный"),
    ("расширял стоны зала", "расширял стены зала"),
    ("я чувствую дочти сострадание", "я чувствую почти сострадание"),
    ("под руку ц быстро", "под руку и быстро"),
    ("много время-то, л?", "много время-то, а?"),
    ("принуждены грабить и убывать друг друга", "принуждены грабить и убивать друг друга"),
    ("злобы л лжи", "злобы и лжи"),
    ("на лбу у нее дрожат кожа", "на лбу у нее дрожит кожа"),
    ("в сто-рону", "в сторону"),
    ("что! сразу не заговорила", "что сразу не заговорила"),
    ("под знаменем социаль-демократии", "под знаменем социал-демократии"),
    ("очень хорошо для нею и для вас", "очень хорошо для нее и для вас"),
    ("досадно надоедающий, как тонкая", "досадно надоедающим, как тонкая"),
]
for a, b in FIXES:
    hit = [(x, n) for x in parts for n, p in enumerate(x["paragraphs"]) if a in p]
    assert len(hit) == 1, a
    hit[0][0]["paragraphs"][hit[0][1]] = hit[0][0]["paragraphs"][hit[0][1]].replace(a, b)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(parts), "parts", [len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
