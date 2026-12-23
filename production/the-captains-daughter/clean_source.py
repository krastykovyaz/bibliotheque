#!/usr/bin/env python3
"""raw/w1.html ... w14.html (ru.wikisource.org, «Капитанская дочка (Пушкин)/1960 (СО)», chapters I-XIV, text of РВБ 1959 = the 1959-62 ten-volume edition)
-> source_clean.json. Compared word by word with raw/lib_kd.html (az.lib.ru, independent copy; see compare_source.py).
Only the text is taken (chapter epigraph, its source line, paragraphs, signatures of letters, verse blocks); tags, footnote marks and wiki furniture are removed; the text is otherwise
exactly as published. The appendix «Пропущенная глава» (not part of the standard text) is left out. Every fix in FIXES restores a word; none deletes one."""
import html, json, re, sys

KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV"]
FILES = [f"raw/w{i}.html" for i in range(1, 15)]
FIXES = [   # (wrong, right), each applied exactly once; the other two copies (az.lib.ru and the 1978 edition on Wikisource) agree against the 1960 text in every case
    ("в тот же день прогнал со двора", "в тот же день прогнал его со двора"),          # a dropped word
    ("вытараща на меня свои единственный глаз", "вытараща на меня свой единственный глаз"),
    ("и оказала, качая головою", "и сказала, качая головою"),
    ("То-то, батько мой", "То-то, батька мой"),
    ("на свой хромой лошади", "на своей хромой лошади"),
    ("Марья Ивановна пошла с улыбкою", "Марья Ивановна вошла с улыбкою"),
]
# the book's own epigraph (a proverb), printed before chapter I in the same edition (its index page); the dotted line of the first epigraph is a typographic gap and is left out
BOOK_EPIGRAPH = ["Береги честь смолоду.", "Пословица."]
def txt(s):
    s = re.sub(r'<sup[^>]*class="reference".*?</sup>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\xa0', ' ').replace('́', '').replace('\xad', '')
    return s


def clean(t):
    return re.sub(r'\s+', ' ', t).strip()


def top_level(h):
    """Splits html into top-level elements: ('div', class, outer) / ('p', '', outer) / ('dl', ...); ignores links and styles."""
    out, i, n = [], 0, len(h)
    tag = re.compile(r'<(/?)(div|p|dl|blockquote)\b([^>]*)>')
    while i < n:
        m = tag.search(h, i)
        if not m:
            break
        if m.group(1):
            i = m.end(); continue
        name = m.group(2)
        if name in ("p", "dl", "blockquote"):
            e = h.find("</%s>" % name, m.end())
            e = e + len(name) + 3 if e >= 0 else n
            out.append((name, "", h[m.start():e])); i = e; continue
        depth, j = 1, m.end()
        while depth and j < n:
            t = tag.search(h, j)
            if not t:
                break
            if t.group(2) == "div":
                depth += -1 if t.group(1) else 1
            j = t.end()
        cls = re.search(r'class="([^"]*)"', m.group(3))
        out.append(("div", cls.group(1) if cls else "", h[m.start():j])); i = j
    return out


def blocks(path):
    h = open(path, encoding="utf-8").read()
    a = h.find('class="header3"')
    b = min(x for x in (h.find('<div class="mw-heading mw-heading2">', a), h.find('<div class="printfooter"', a), h.find('<!--', a), len(h)) if x >= 0)
    h = re.sub(r'<style.*?</style>', '', h[a:b], flags=re.S)
    h = h[h.find('</div>') + 6:]          # past the chapter heading
    out = []
    for name, cls, s in top_level(h):
        kind = "ep" if "epigraph2" in cls else "sig" if "align-right" in cls else "poem" if "poem" in cls or name in ("dl", "blockquote") else "p"
        out.append((kind, s))
    return out


def lines_of(s):
    return [l for l in (clean(x) for x in txt(s).split("\n")) if l]


def paragraphs(path):
    out = []
    for kind, s in blocks(path):
        if kind == "ep":
            m = re.search(r'<div class="align-right">(.*?)</div>', s, re.S)
            body = s.replace(m.group(0), "") if m else s
            body_lines = [l for l in lines_of(body) if not re.fullmatch(r'[. ]+', l)]
            out.append(" ".join(body_lines))
            if m:
                out.append(clean(txt(m.group(1))))
        elif kind == "sig":
            t = " ".join(lines_of(s))
            if t: out.append(t)
        elif kind == "poem":
            ps = re.findall(r'<p[^>]*>(.*?)</p>', s, re.S) or [s]
            for p in ps:
                t = " ".join(lines_of(p))
                if t: out.append(t)
        else:
            t = clean(txt(s))
            if t: out.append(t)
    return out


def apply_fixes(parts):
    for wrong, right in FIXES:
        hits = 0
        for x in parts:
            for i, p in enumerate(x["paragraphs"]):
                n = p.count(wrong); x["paragraphs"][i] = p.replace(wrong, right); hits += n
        assert hits == 1, (wrong, hits)


if __name__ == "__main__":
    parts = [{"part": k, "paragraphs": paragraphs(f)} for k, f in zip(KEYS, FILES)]
    apply_fixes(parts)
    parts[0]["paragraphs"] = BOOK_EPIGRAPH + parts[0]["paragraphs"]
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
