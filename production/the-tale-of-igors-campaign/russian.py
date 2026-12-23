"""The two Russian texts from raw/*.wiki (ru.wikisource.org): wiki markup removed, words, punctuation and line breaks untouched.
zhukovsky(): V. A. Zhukovsky's rendering in modern Russian, as lines; original(): the Old East Slavic text of the first edition (1800)."""
import re

EM = "\u2003"


def zhukovsky():
    """Stanzas, each a list of lines (an indented line begins with em spaces)."""
    s = open("raw/zhukovsky.wiki", encoding="utf-8").read()
    s = s[s.index("<poem>") + 6:s.index("''1817—1819''")]
    # a long line that the page runs over onto an indented second line
    s = re.sub(r" *<br />\{\{indent\|(\d+)\|?\}\}", lambda m: "\n" + EM * 6, s)
    s = re.sub(r"\{\{indent\|\d+\}\}", EM * 2, s)
    out = [[l.rstrip() for l in b.split("\n")] for b in re.split(r"\n\s*\n", s.strip("\n")) if b.strip()]
    assert not [l for b in out for l in b if re.search(r"\{\{|\[\[|<|''", l)]
    return out


def original():
    """(heading, paragraphs)."""
    s = open("raw/original_1800.wiki", encoding="utf-8").read()
    s = s[s.index("Не лѣполи"):s.index("</div>", s.index("Не лѣполи"))]
    out = [" ".join(b.split()) for b in re.split(r"\n\s*\n", s) if b.strip()]
    assert not [p for p in out if re.search(r"\{\{|\[\[|<|''", p)], "markup left"
    return "Слово о пълку Игоревѣ, Игоря сына Святъславля, внука Ольгова", out
