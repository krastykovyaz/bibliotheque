#!/usr/bin/env python3
"""source_clean.json from raw/wikisource_1.wiki .. wikisource_11.wiki (Russian Wikisource, «Молох (Куприн)», the 11 chapters).
The words are not edited: only wiki markup and the footnotes added by editors are removed (translations of foreign words).
The three footnotes signed «Прим. автора» are the author's own: each is kept as a "* " paragraph after the paragraph it belongs to.
The lines of the two sung verses stay separate paragraphs."""
import html, json, re

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]


NUM = r" \[\d+\]"      # a printed footnote number left in the text ("A propos [3]" in chapter IV), the note itself being absent


def body_of(n):
    w = open(f"raw/wikisource_{n}.wiki", encoding="utf-8").read()
    body = w[w.index("\n}}\n") + 4:]
    return re.split(r"== Примечания ==|\[\[Категория:", body)[0]


def plain(s):
    s = s.replace("&nbsp;", "\u00a0")
    return html.unescape(s).strip(" \t")


def clean(n):
    out = []
    for line in body_of(n).split("\n"):
        notes = []
        def ref(m):
            t = m.group(1).strip()
            if "Прим. автора" in t:
                notes.append(t)
                return "*"
            return ""
        line = re.sub(r"<ref>(.*?)</ref>", ref, line)
        line = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", line).replace("за других]", "за других!")   # wikilinks; one misprint "]" for "!" (ch. VIII)
        line = plain(re.sub(r"</?(div|poem)[^>]*>|" + NUM, "", line))
        if line:
            out.append(line)
            out += ["* " + plain(t) for t in notes]
    assert not any(c in p for p in out for c in "[]{}<>|="), n
    return out


if __name__ == "__main__":
    parts = [{"part": r, "paragraphs": clean(i + 1)} for i, r in enumerate(ROMAN)]
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # check: the same words in the same order as the raw pages with nothing but the editors' notes and the markup taken out
    words = lambda s: re.findall(r"[^\W_]+", s)
    total = 0
    for i, p in enumerate(parts):
        raw = body_of(i + 1)
        refs = re.findall(r"<ref>(.*?)</ref>", raw, flags=re.S)
        author = [t for t in refs if "Прим. автора" in t]
        raw_ = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", raw)
        text = re.sub(r"<ref>.*?</ref>|</?(div|poem)[^>]*>|&nbsp;|" + NUM, " ", raw_, flags=re.S)
        got = words(" ".join(x for x in p["paragraphs"] if not x.startswith("* ")))
        assert words(text) == got, p["part"]
        assert words(" ".join(author)) == words(" ".join(x for x in p["paragraphs"] if x.startswith("* "))), p["part"]
        total += len(got) + len(words(" ".join(author)))
    print([(p["part"], len(p["paragraphs"])) for p in parts], total, "words; no word lost")
