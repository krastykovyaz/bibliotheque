"""The Russian text of Poltava from raw/*.wiki (ru.wikisource.org): wiki markup removed, words, punctuation and line breaks untouched."""
import re

SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
EM = "\u2003"


def poem(path):
    s = open(path, encoding="utf-8").read()
    return s[s.index("<poem>") + 6:s.rindex("</poem>")]


def clean(s):
    s = re.sub(r"<sup>\[\[[^|\]]*\|(\d+)\]\]</sup>", lambda m: m.group(1).translate(SUP), s)
    s = re.sub(r"\{\{№\|\d+\}\}", "", s)
    s = re.sub(r"\{\{razr\|([^}]*)\}\}", r"\1", s)
    return s


def blocks(path):
    """[("v", [(indent, line)]) | ("h", speaker)] of one song."""
    out, cur = [], []

    def flush():
        if cur:
            out.append(("v", list(cur)))
            cur.clear()
    s = clean(poem(path))
    # a centred <div> is a speaker's name; it may share its line with what follows or precedes it
    s = re.sub(r'<div style="text-align: center;">(.*?)</div>', lambda m: "\n\x01" + m.group(1) + "\n", s)
    s = re.sub(r"(</?i>)", "", s)
    prev_speaker = False
    for raw in s.split("\n"):
        t = raw.strip()
        if not t:
            if not prev_speaker:
                flush()
            continue
        if t.startswith("\x01") or t == "Кочубей.":
            flush()
            out.append(("h", t.lstrip("\x01").replace("''", "")))
            prev_speaker = True
            continue
        prev_speaker = False
        ind = ""
        m = re.match(r"\s*\{\{indent\|(\d+)\}\} ?(.*)", raw)
        if m:
            ind, raw = EM * 2, m.group(2)
        else:
            n = len(raw) - len(raw.lstrip(" "))
            if n >= 3:      # the second half of a split verse line
                ind = EM * round(n / 2.4)
        cur.append((ind, raw.strip()))
    flush()
    bad = [l for k, v in out if k == "v" for _, l in v if re.search(r"\{\{|\[\[|<|''", l)]
    assert not bad, bad
    return out


def dedication(path):
    s = poem(path)
    s = re.sub(r"<ref>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{№\|\d+\}\}", "", s)
    s = re.sub(r"</?small>|</?i>|'''''ПОСВЯЩЕНИЕ\.'''''", "", s).replace("''", "")
    out, cur = [], []
    for raw in s.split("\n") + [""]:
        if not raw.strip():
            if cur:
                out.append(("v", cur))
                cur = []
            continue
        m = re.match(r"\s*\{\{indent\|(\d+)\}\} ?(.*)", raw)
        ind, t = (EM * (int(m.group(1)) // 3), m.group(2)) if m else ("", raw)
        cur.append((ind, t.strip()))
    return out


def notes(path):
    s = open(path, encoding="utf-8").read()
    s = s[s.index("=== Примечания ===") + 18:s.index("'''1828-1829'''")]
    s = s.replace("</br>", "\n").replace("<br>", "\n").replace("<br />", "\n")
    poem_m = re.search(r"<poem>(.*?)</poem>", s, re.S)
    epitaph = poem_m.group(1).strip()
    s = s.replace(poem_m.group(0), "\x02\n")
    out, cur = [], None
    for line in s.split("\n"):
        t = line.strip()
        if not t:
            continue
        m = re.match(r"'''(\d+)''' ?(.*)", t)
        if m:
            cur = [m.group(1).translate(SUP) + " " + m.group(2)]
            out.append(cur)
        elif t == "\x02":
            cur.append("\x02")
        else:
            cur.append(t)
    assert len(out) == 34, len(out)
    return ["\n".join(c).replace("\x02", epitaph) for c in out]


def songs():
    return {"*": dedication("raw/0_dedication.wiki"), "I": blocks("raw/1_song.wiki"), "II": blocks("raw/2_song.wiki"), "III": blocks("raw/3_song.wiki")}
