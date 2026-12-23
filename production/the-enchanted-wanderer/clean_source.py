#!/usr/bin/env python3
"""raw/ch1.wiki ... ch20.wiki (ru.wikisource.org, «Очарованный странник (Лесков)/Глава первая..двадцатая»; text after N. Leskov, Povesti. Rasskazy, M., Khudozhestvennaya literatura, 1973)
-> source_clean.json (parts I-XX). Compared word for word with raw/az_utf.html (az.lib.ru/l/leskow_n_s/text_0029.shtml, the same edition, OCR by HarryFan): see compare_source.py.
Wikisource editors' footnotes (<ref>), templates and links are removed; each of the two songs in chapter 13 is one paragraph, its lines joined by a space; wiki italics are dropped.
Fixes: see FIXES below (the only ones; each restores the word, none deletes a real one)."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]

FIXES = [  # (wrong, right): every fix restores a word (az.lib.ru copy compared), none deletes a real one; each must occur exactly once
    ("на мое место заступил семью", "на мое место заступил и семью"),
    ("владыка сжалятся", "владыко сжалятся"), ("владыка и поняли", "владыко и поняли"), ("Владыка и говорят", "Владыко и говорят"), ("Владыка не знают", "Владыко не знают"),
    ("в сидении", "в видении"),
    ("как стал пичужку назад с гнездо класть", "как стал пичужку назад в гнездо класть"),
    ("а впрочем, иные, сего", "а впрочем, может быть, иные, сего"),
    ("как мне это ни к чему, об этом говорить", "как мне это ни к чему, так и не доводилось об этом говорить"),
    ("а и его картузом", "а я его картузом"),
    ("«Хочу, — отвечают — только", "«Хочу, — отвечаю, — только"),
    ("прекрутая-крутящая", "прекрутая-крутищая"),
    ("Я и поехал, по только", "Я и поехал, но только"),
    ("хохлатых голубой — голубя", "хохлатых голубей — голубя"),
    ("теплый лень", "теплый день"),
    ("самою нежного вида", "самого нежного вида"),
    ("— Вор, — говорите, — или", "— Вор, — говорит, — или"),
    ("кровь не слушать", "кровь не спущать"),
    ("и я и, этому знакомцу", "и я к этому знакомцу"),
    ("так правится", "так нравится"),
    ("полосатых потищах", "полосатых портищах"),
    ("крикнул тридцать, и Бакшей", "крикнул тридцать, а Бакшей"),
    ("надо и самим конями", "надо и самим с конями"),
    ("по крайнем мере", "по крайней мере"),
    ("из яругой трубки", "из другой трубки"),
    ("ни за что но прощу", "ни за что не прощу"),
    ("не было, до на мою долю", "не было, но на мою долю"),
    ("у иной лошади западники", "у иной лошади западинки"),
    ("по сне время", "по сие время"),
    ("у себя в штампах в кармашке", "у себя в штанцах в кармашке"),
    ("чтобы аз кухню", "чтобы на кухню"),
    ("потетешкал на калеках", "потетешкал на коленах"),
    ("нам мед нить", "нам мед пить"),
    ("как луновочка", "как луковочка"),
    ("еще лучше со много подстроили", "еще лучше со мною подстроили"),
    ("сто рублен", "сто рублей"),
    ("обращение к заезде", "обращение к звезде"),
    ("предвещатсльница", "предвещательница"),
    ("Джа-ла-ла прннга-ла", "Джа-ла-ла принга-ла"),
    ("ей за тайну подсунул", "ей за спину подсунул"),
    ("Не на то, говорит, я их с Моисеем", "Но не на то, говорит, я их с Моисеем"),
    ("которая течет по Лидии", "которая течет по Андии"),
]


def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"\[\[fr:[^\]]*\]\]", "", raw)
    raw = re.sub(r"<references />", "", raw)
    raw = re.sub(r"<poem>\n(.*?)\n</poem>", lambda m: re.sub(r"\s*\n\s*", " ", m.group(1)), raw, flags=re.S)
    raw = re.sub(r"</?div[^>]*>", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = re.sub(r"(?m)^-{4,}\s*$", "", raw)
    raw = raw.replace("&nbsp;", " ").replace("''", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    raw = raw.replace("́", "")
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


if __name__ == "__main__":
    parts = []
    for i, r in enumerate(ROM, 1):
        paras = clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read())
        if i == 20 and paras[-1] == "1873":
            paras.pop()
        parts.append({"part": r, "paragraphs": paras})
    allt = "\n".join(p for x in parts for p in x["paragraphs"])
    for wrong, right in FIXES:
        assert allt.count(wrong) == 1, (wrong, allt.count(wrong))
        for x in parts:
            x["paragraphs"] = [p.replace(wrong, right) for p in x["paragraphs"]]
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(sum(len(p["paragraphs"]) for p in parts), "paragraphs;", sum(len(x.split()) for p in parts for x in p["paragraphs"]), "words")
