#!/usr/bin/env python3
"""raw/pages/NN.wiki (ru.wikisource.org, one page per piece of «Стихотворения в прозе», the text of the Complete Works, Nauka; the order of the pieces is that of
raw/order.json = the list "в том порядке, в котором они представлены в Полном собрании сочинений и писем") -> source_clean.json.
Each piece is a "§ Title" heading line followed by its paragraphs; the pieces are grouped into parts (GROUPS below). Wikisource markup is removed;
verse (the quatrains, the poem «Я шёл среди высоких гор») has its lines joined by a space, a stanza being one paragraph; the speaker labels of the play-like
dialogue «Чернорабочий и белоручка» become "§ " lines; the dates (from lib.ru) are kept in the "dates" list. The words are never changed, except for the
FIXES below (restored words; every one is checked against raw/az_lib_ru_senilia_body.txt = az.lib.ru, Nauka 1982)."""
import json, re, sys

sys.dont_write_bytecode = True
ORDER = json.load(open("raw/order.json", encoding="utf-8"))

# (page number, wrong text, right text): the only corrections to the Wikisource text
FIXES = [
    (80, "таких же, <как> я", "таких же, как я"),      # editors' angle brackets round a word that is there
    (59, "протяжным станом", "протяжным стоном"),      # a misprint of the Wikisource copy; az.lib.ru and the sense: «стоном»
    (35, "небольшие\n\nглаза", "небольшие глаза"),    # the wiki page breaks a paragraph in the middle of a sentence
    (78, "зажил<?> и", "зажил и"),                       # an editors' query mark after «зажил» (the word stays as published)
]

# part key -> (title, english title, russian title, first piece number, last piece number) ; pieces are numbered 1-84 in the order of raw/order.json
GROUPS = json.load(open("groups.json", encoding="utf-8")) if __import__("os").path.exists("groups.json") else None


def clean(n, raw):
    i = raw.index("| ТЕКСТ")
    t = raw[i:].split("=", 1)[1].lstrip(" ")
    t = re.sub(r"(?m)^\[\[(?:Категория:|[a-z]{2,3}:)[^\]]*\]\]\s*$", "", t).rstrip()
    assert t.endswith("}}"), n
    t = t[:-2].rstrip()
    t = re.sub(r"</?div[^>]*>", "", t).strip()
    t = t.replace("\u0301", "")      # stress marks added by the Wikisource editors («за́ полночь», «на ́ сердце»)
    t = re.sub(r"<ref>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"\{\{wikipedia\|[^}]*\}\}", "", t)
    for a, b, c in [x for x in FIXES if x[0] == n]:
        assert b in t, (n, b)
        t = t.replace(b, c)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    # epigraphs: the quotation is a paragraph of its own, the name of the author a "§ " line
    def epi(m):
        parts = m.group(1).split("|")
        q = re.sub(r"\s*<br\s*/?>\s*", " ", parts[0]).strip()
        out = q if q != "«Услышишь суд глупца»" else ""     # this epigraph is the title itself
        if len(parts) > 1:
            out += ("\n\n" if out else "") + "§ " + re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", parts[1]).strip()
        return out + "\n\n"
    t = re.sub(r"\{\{Эпиграф2\|(.*?)\}\}", epi, t, flags=re.S)
    t = re.sub(r"\{\{poemx1\|\|\s*(.*?)\s*\|?\}\}", lambda m: "\n\n" + re.sub(r"\s*\n\s*", " ", m.group(1)).strip() + "\n\n", t, flags=re.S)
    t = re.sub(r"<poem>(.*?)</poem>", lambda m: "\n\n".join(re.sub(r"\s*\n\s*", " ", s.strip()) for s in m.group(1).strip().split("\n\n")), t, flags=re.S)
    t = re.sub(r"\{\{lang\|[a-z]+\|([^}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{Razr\|([^}]*)\}\}\s*(?:\(?''\(?([^'\n]*?)\)?''|\(''([^'\n]*?)\)'')?", lambda m: "\n\n§ " + (m.group(1) + (" (" + (m.group(2) or m.group(3)).strip().rstrip(")") + ")" if (m.group(2) or m.group(3)) else "")) + "\n\n", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = t.replace("''", "").replace("&nbsp;", " ")
    assert not re.search(r"\{\{|\}\}|\[\[|<[a-z/?]|\|\}", t), (n, re.search(r".{0,30}(\{\{|\}\}|\[\[|<[a-z/?]|\|\}).{0,30}", t).group(0))
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in t.split("\n")) if p]


# titles as in the Nauka edition (lib.ru) where they differ from the Wikisource list
TITLES = {11: "Конец света (Сон)", 15: "Два четверостишия", 18: "Чернорабочий и Белоручка (Разговор)", 20: "Памяти Ю. П. Вревской", 24: "Necessitas, Vis, Libertas (Барельеф)", 53: "Встреча (Сон)",
          57: "Дрозд (I)", 58: "Дрозд (II)", 62: "Житейское правило", 10: "Житейское правило", 67: "К***", 72: "Когда я один… (Двойник)", 83: "У-а… У-а!", 41: "Завтра! Завтра!", 68: "Я шёл среди высоких гор…",
          69: "Когда меня не будет…", 71: "Я встал ночью…", 43: "«Повесить его!»", 44: "Что я буду думать?..", 45: "«Как хороши, как свежи были розы…»", 8: "«Услышишь суд глупца…»", 65: "С кем спорить…", 77: "Ты заплакал…"}
pieces = []
for n, (sec, page, disp) in enumerate(ORDER, 1):
    pieces.append({"n": n, "section": sec, "title": TITLES.get(n, disp), "paragraphs": clean(n, open(f"raw/pages/{n:02d}.wiki", encoding="utf-8").read())})

if __name__ == "__main__":
    json.dump(pieces, open("raw/pieces.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    W = lambda ps: sum(len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", p)) for p in ps)
    print(len(pieces), "pieces,", sum(W(p["paragraphs"]) for p in pieces), "words")
    if GROUPS:
        out = []
        for g in GROUPS:
            ps = [p for p in pieces if g["from"] <= p["n"] <= g["to"]]
            paras, starts = [], []
            for p in ps:
                paras.append("§ " + p["title"]); starts.append(len(paras))      # starts: paragraph number (from 1) of each piece's title line
                paras += p["paragraphs"]
            out.append({"part": g["part"], "paragraphs": paras, "pieces": [p["n"] for p in ps], "starts": starts})
        assert sorted(sum((x["pieces"] for x in out), [])) == list(range(1, 85))
        json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("source_clean.json:", len(out), "parts")
