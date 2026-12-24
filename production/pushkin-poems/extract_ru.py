#!/usr/bin/env python3
"""raw/wikisource_pages.json (the wikitext of the Russian pages as downloaded from ru.wikisource.org) -> raw/russian.json
{key: [stanza, ...]}. Only wiki mark-up is removed (line numbers, footnotes, templates); no word, sign or letter is changed.
Printed indents are kept as em spaces."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PAGES = json.load(open("raw/wikisource_pages.json", encoding="utf-8"))


def body(key, t):
    """The main text of the poem: the first poem template or <poem> block (never the variants listed after it)."""
    m = re.search(r"\{\{(poemx|F1|f1|f|v)\|([^\n|]*)\|(?:mode=var\|)?\n?", t)
    if key == "monument" or not m:
        return re.findall(r"<poem[^>]*>(.*?)</poem>", t, re.S)[0]
    depth, i = 1, m.end()                       # the matching closing braces of the poem template
    while depth:
        x = re.compile(r"\{\{|\}\}").search(t, i)
        depth += 1 if x[0] == "{{" else -1
        i = x.end()
    return re.sub(r"\n?\|[^|{}\n]*$", "", t[m.end():i - 2])          # the last argument of the template is the date


def clean(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"\{\{(?:№|nr)\|\d+(?:\|i=\d+)?\}\} ?", "", s)
    s = re.sub(r"\{\{Так в тексте\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{эпиграф\|\d+\|([^|}]*)\|+\}\}", r"§ \1", s)
    s = re.sub(r"\{\{poem-title\|[^}]*\}\}", "", s)
    s = re.sub(r"\{\{indent\|(\d+)\}\}", lambda m: "\u2003" * (int(m[1]) // 2), s)
    s = re.sub(r"(?m)^:: ?", "\u2003\u2003\u2003", s)
    s = re.sub(r"\{\{loop\|(\d+)\|\{\{gap\|[^}]*\}\}\.\}\}", lambda m: " ." * int(m[1]), s)
    s = re.sub(r"(?m)^''<?[^'\n]*\d{4}>?''\s*$|^<\d{4}>\s*$", "", s)          # the date under the poem (given separately in the book)
    assert not re.search(r"\{\{|\}\}|<|>|''|\[\[", s), s
    return [st for st in ("\n".join(l.rstrip() for l in b.split("\n") if l.strip()) for b in re.split(r"\n\s*\n", s)) if st]


ru = {k: clean(body(k, v["text"])) for k, v in PAGES.items()}
json.dump(ru, open("raw/russian.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    for k, v in ru.items():
        print("##", k, [len(x.split("\n")) for x in v])
        print("\n\n".join(v))
