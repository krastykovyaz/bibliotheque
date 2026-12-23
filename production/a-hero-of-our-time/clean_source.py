#!/usr/bin/env python3
"""raw/lib_geroi.html (lib.ru, koi8-r; paragraphs marked by the five-space indent) -> source_clean.json.
Compared word for word with raw/wikisource_1969.wiki and raw/az_0410.html (see compare_source.py).
Structure: Foreword; Part I (Bela, Maxim Maximych, Pechorin's Journal: Preface, Taman); Part II (Princess Mary, The Fatalist).
Part keys: I (Foreword + Bela), II (Maxim Maximych), III (Taman, with the journal preface), IV (Princess Mary), V (The Fatalist).
Headings are lines marked "§ ". Typographic changes only: dialogue hyphens (" - ", leading "- ") -> em dash "—", a spaced hyphen between words -> "—", runs of spaces collapsed.
FIXES (listed in FIXES.txt by compare_source.py) are applied here by exact string."""
import html, json, re, sys
KEYS = ["I", "II", "III", "IV", "V"]
FIX = []      # (part, old, new) exact replacements for obvious scan errors, filled after the comparison
try:
    exec(open("fixes.py", encoding="utf-8").read())
except FileNotFoundError:
    pass


def load():
    t = open("raw/lib_geroi.html", "rb").read().decode("koi8-r", "replace")
    heads = [(m.start(), m.end(), re.sub(r"<[^>]+>", "", m.group(0)).strip()) for m in re.finditer(r"<ul>.*?</ul>", t, re.S)]
    return t, heads


def paras(chunk):
    chunk = re.sub(r"<hr[^>]*>", "", chunk)
    chunk = re.sub(r"<[^>]+>", "", chunk)
    chunk = html.unescape(chunk).replace("\xa0", " ").replace("\r", "")
    out, cur = [], []
    for ln in chunk.split("\n"):
        if not ln.strip():
            continue
        if ln.startswith("     ") and cur:
            out.append(" ".join(cur)); cur = []
        cur.append(ln.strip())
    if cur:
        out.append(" ".join(cur))
    return out


MARK = re.compile(r"(?<=[^\s\d])\d{1,2}(?=\W|$)")      # footnote marks glued to words
DATE = re.compile(r"^\d+-го (?:мая|июня)\.?$")
VERSE = {2: [(83, 90)], 7: [(33, 52)], 9: [(428, 429), (442, 443)]}      # lines of verse that lib.ru gives one to a line: joined into one paragraph
LOG = []


def build():
    t, heads = load()
    def body(i):
        a = heads[i][1]
        b = heads[i + 1][0] if i + 1 < len(heads) else len(t)
        return paras(t[a:b])
    return heads, body


def typo(p):
    p = re.sub(r"\s+", " ", p).strip()
    p = re.sub(r"^- ", "— ", p)
    p = re.sub(r"(?<=\S) - (?=\S)", " — ", p)
    p = re.sub(r"(?<=[^\s.]) \. \.$|(?<=[^\s.]) \. \. \.$", "...", p)
    p = re.sub(r"(?<=\w) \.(?=$|\s)", ".", p).replace("..  .", "...")
    p = p.replace("`", "'")
    return p


STATE = [False]


def quotes(p):
    """Straight quotation marks -> « »; a quotation may run over several paragraphs (a letter), so the open state is carried to the next one."""
    out, op = [], STATE[0]
    for k, ch in enumerate(p):
        if ch == '"':
            prev = p[k - 1] if k else " "
            if not op and (prev in " (—-«„" or k == 0):
                out.append("«"); op = True
            elif op:
                out.append("»"); op = False
            else:
                out.append("«"); op = True
        else:
            out.append(ch)
    STATE[0] = op
    if op:
        LOG.append(("open quote at the end of", p[-60:]))
    return "".join(out)


def tale(i, drop_tail=0, first=0):
    heads, body = build()
    raw = body(i)
    out, n = [], 0
    runs = dict(VERSE.get(i, []))
    while n < len(raw):          # verse lines (indexes of the raw list) joined into one paragraph
        if n in runs:
            out.append(" ".join(x.strip() for x in raw[n:runs[n] + 1])); n = runs[n] + 1
        else:
            out.append(raw[n]); n += 1
    ps = out[first:]
    if drop_tail:
        ps = ps[:-drop_tail]
    ps = [p for p in ps if not re.match(r"^\d+ ", p)]      # footnote lines at the end (author's notes and editors' translations of foreign words)
    ps = [MARK.sub("", p) for p in ps]
    ps = [p.replace('есть уже надежды..."', "есть уже надежды...") for p in ps]      # fix 3: a stray closing quotation mark with no opening one (all three copies)
    return [p for p in ps if not re.fullmatch(r"[\s.]+", p)]      # rows of dots between the entries of the journal


def finish(ps):
    res = []
    for p in ps:
        t = typo(p)
        t = quotes(t)
        res.append(("§ " + t) if DATE.match(t) else t)
    return res


def fixes(parts):
    for part, old, new in FIX:
        hit = 0
        for x in parts:
            if x["part"] == part:
                for k, p in enumerate(x["paragraphs"]):
                    if old in p:
                        assert p.count(old) == 1, (old, p[:60])
                        x["paragraphs"][k] = p.replace(old, new); hit += 1
        assert hit == 1, (part, old, hit)


FIX = [("I", "если в конце ее на находит нравоучения", "если в конце ее не находит нравоучения"),
       ("IV", "дело выходило их границ шутки", "дело выходило из границ шутки"),
       ("II", "отказался от второй у ушел", "отказался от второй и ушел"),
       ("II", "совсем было/парт забыл", "совсем было забыл")]

if __name__ == "__main__":
    heads, body = build()
    parts = [
        {"part": "I", "paragraphs": ["§ Предисловие"] + finish(tale(0, first=0)[:-1]) + ["§ Часть первая"] + finish(tale(2))},
        {"part": "II", "paragraphs": finish(tale(4))},
        {"part": "III", "paragraphs": ["§ Журнал Печорина", "§ Предисловие"] + finish(tale(5, first=1)) + finish(tale(7, drop_tail=3))},
        {"part": "IV", "paragraphs": ["§ Часть вторая. (Окончание журнала Печорина)"] + finish(tale(9))},
        {"part": "V", "paragraphs": finish(tale(11, drop_tail=1))},
    ]
    fixes(parts)
    for x in parts:
        for k, p in enumerate(x["paragraphs"]):
            assert "  " not in p and p == p.strip(), (x["part"], k)
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([(x["part"], len(x["paragraphs"]), sum(len(p.split()) for p in x["paragraphs"])) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
    for l in LOG:
        print("CHECK", l)
