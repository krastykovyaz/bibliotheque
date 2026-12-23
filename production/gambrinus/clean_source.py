#!/usr/bin/env python3
"""raw/il_1..9.html (ilibrary.ru/text/1484, after the Collected Works in 6 vols, vol. 4, Moscow 1958) -> source_clean.json.
The nine chapters are the author's. Only the listed misprints are changed."""
import glob, html, json, re

FIXES = [("Здесь также было иного пивных", "Здесь также было много пивных"),
         ("что большинству, приходилось стоять", "что большинству приходилось стоять"),
         ("дрожащим, плачущим голосам чьи-то", "дрожащим, плачущим голосом чьи-то"),
         ("засвистел и оказал подбежавшему", "засвистел и сказал подбежавшему"),
         ("глупости...там", "глупости... там")]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]


def clean(t):
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    return re.sub(r"[ \t\r\n\xa0\u202f]+", " ", t).strip()


def verse(m):
    """A song set as verse: one paragraph with its lines kept (a single line ends with a line break, so that it is still seen as verse)."""
    lines = [clean(v) for v in re.findall(r"<v>(.*?)</v>", m.group(0), flags=re.S)]
    return "\x00\x01" + "\n".join(lines) + ("\n" if len(lines) == 1 else "") + "\x00"


def parse(i):
    """Paragraphs of one chapter, in order. Verse inside a sentence splits it: the words after the song are a paragraph of their own."""
    s = open(f"raw/il_{i}.html", encoding="cp1251").read()
    s = s[s.index("<h2>"):s.index('<iframe id="tocFrame">')]
    s = re.sub(r"<h2>.*?</h2>", "", s, flags=re.S)
    s = s.split('<div style="margin:1em 0em;background-color')[0]        # the footnote under chapter IV («Правь Британия» (англ.)) is not part of the text
    s = re.sub(r"<fn>.*?</fn>", "", s, flags=re.S)
    s = re.sub(r"<script>.*?</script>", "", s, flags=re.S)
    s = re.sub(r'<div id="pt\d+">.*?</div>', verse, s, flags=re.S)
    s = re.sub(r"</?z(?: [^>]*)?>", "\x00", s)
    out = []
    for t in s.split("\x00"):
        t = t[1:] if t.startswith("\x01") else clean(t)
        if t.strip():
            out.append(t)
    return out


if __name__ == "__main__":
    parts = []
    for i, key in enumerate(ROMAN, 1):
        parts.append({"part": key, "paragraphs": parse(i)})
    for a, b in FIXES:
        hits = [(x, n) for x in parts for n, p in enumerate(x["paragraphs"]) if a in p]
        assert len(hits) == 1, (a, len(hits))
        x, n = hits[0]
        x["paragraphs"][n] = x["paragraphs"][n].replace(a, b)
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
