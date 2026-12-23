#!/usr/bin/env python3
"""Mitya's Love (Bunin, 1924). Base text: ilibrary.ru/text/1017/p.1..29 (raw/il1.html .. il29.html, one page per chapter, cp1251): it has the better paragraphing, the
em-dashes and the poems as one block. Second copy: az.lib.ru/b/bunin_i_a/text_2230.shtml (raw/az_mitya.html, cp1251, "original: Yablochansky library"), compared word
by word (compare_source.py). Both copies have scan/typing errors; every correction made to the ilibrary text is listed in FIXES (chapter, old, new): where ilibrary has an
obvious error the az.lib.ru reading is taken, and the colons that ilibrary turned into semicolons are restored. Where the two copies give different but equally possible words
the choice is noted in PROGRESS.md. The poems (one verse block each) are one paragraph, the lines joined by a space. Output: source_clean.json (29 chapters I-XXIX as published)."""
import html, json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII",
       "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX"]
FIXES = [
    ("I", "влажно синеющим", "влажно-синеющим"),
    ("I", "дремлющая тайна. Душа", "дремлющая тайна, Душа"),
    ("II", "день заднем", "день за днем"),
    ("II", "у портних; кроме", "у портних: кроме"),
    ("II", "очевиднее; внутренняя", "очевиднее: внутренняя"),
    ("II", "на Катю, которая хотя", "на Катю, которая, хотя"),
    ("II", "чужие слова, — ревность это", "чужие слова, — ревность — это"),
    ("III", "мучительно неразрешимого", "мучительно-неразрешимого"),
    ("V", "Магометом я... —", "Магометом я... — и кончив восторженно-трагическим воплем:"),
    ("V", "учившийся нению", "учившийся пению"),
    ("IX", "шевельнулось в чем нечто", "шевельнулось в нем нечто"),
    ("X", "написал еж особенно", "написал ей особенно"),
    ("XI", "Он шел в сад: и сад", "Он шел в сад, и сад"),
    ("XIII", "из ясени вдоль", "из ясеня вдоль"),
    ("XIV", "что совсем на замечает", "что совсем не замечает"),
    ("XIV", "Носки лаковые, —", "Носки лаковые, — и опять закричала, смеясь:"),
    ("XIV", "рванула его черные", "рванула его в черные"),
    ("XV", "глаза у меня если и", "глаза у меня, если и"),
    ("XV", "очаровательное замечание", "очаровательное значение"),
    ("XVI", "грустные; «Жил", "грустные: «Жил"),
    ("XVIII", "чувство лета и чьей-то", "чувство лета в чьей-то"),
    ("XIX", "без усталости твердить себе; «Все", "без устали твердить себе: «Все"),
    ("XIX", "ребятам говорю; мне", "ребятам говорю: мне"),
    ("XIX", "запрыгали, Митя", "запрыгали. Митя"),
    ("XX", "блестящими шмотами", "блестящими шматами"),
    ("XX", "в розовом платочке", "в розовом шелковом платочке"),
    ("XX", "ее розовой платочек", "ее розовый платочек"),
    ("XX", "А правда вы, барчук", "А правда, вы, барчук"),
    ("XXIV", "Лес опускался", "Лес спускался"),
    ("XXIV", "надбежал над обрыв", "надбежал на обрыв"),
    ("XXVIII", "провалившими щеками", "провалившимися щеками"),
    ("XXVIII", "смертельно бледное", "смертельно-бледное"),
    ("XXVIII", "дней, — опять, в сто", "дней, — и опять, в сто"),
    ("XXVIII", "вы знаете с кем", "вы знаете, с кем"),
    ("XXVIII", "он это знал; бесполезно", "он это знал: бесполезно"),
]
DATELINE = "§ 14 сентября 1924. Приморские Альпы."   # last lines of the az.lib.ru copy (ilibrary omits them)


def az_chapters():
    t = open("raw/az_mitya.html", "rb").read().decode("cp1251")
    a = t.index("<!--Section Begins-->")
    b = t.index("<!--Section Ends-->")
    body = t[a:b]
    out, cur = {}, None
    for chunk in body.split("<dd>")[1:]:
        s = re.sub(r"<[^>]+>", "", chunk)
        s = html.unescape(s).replace("\xa0", " ")
        s = re.sub(r"\s+", " ", s).strip()
        if not s:
            continue
        s = s.replace(" - ", " — ") if False else s
        if s in ROM:
            cur = s; out[cur] = []; continue
        if cur is None:
            continue
        out[cur].append(s)
    return out


def il_chapters():
    out = {}
    for i, r in enumerate(ROM, 1):
        t = open(f"raw/il{i}.html", "rb").read().decode("cp1251")
        assert f"<h2>{r}</h2>" in t, (i, r)
        t = t[t.index(f"<h2>{r}</h2>"):]
        ps = re.findall(r"<z>(?:<o></o>)?(.*?)</z>", t, flags=re.S)
        out[r] = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ")).strip() for p in ps]
    return out


if __name__ == "__main__":
    az = az_chapters()
    assert list(az) == ROM, list(az)
    il = il_chapters()
    parts = []
    for r in ROM:
        ps = il[r]
        for ch, old, new in FIXES:
            if ch == r:
                hit = [i for i, p in enumerate(ps) if old in p]
                assert len(hit) == 1 and ps[hit[0]].count(old) == 1, (r, old, hit)
                ps[hit[0]] = ps[hit[0]].replace(old, new)
        parts.append({"part": r, "paragraphs": ps + ([DATELINE] if r == "XXIX" else [])})
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
