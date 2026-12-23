#!/usr/bin/env python3
"""Masquerade (Lermontov, final 4-act text, ru.wikisource.org): raw/*.wiki -> source_clean.json (+ footnotes.json, fixes.txt).
Part = act. Paragraph = one speech 'NAME.\\nline\\nline' (verse lines kept as lines), one stage direction '(...)', or a heading '§ Scene ...'.
The wiki repeats the first half of a shared verse line before the second speaker ({{indent|...}}): that repeat is dropped, so each speaker keeps only his own words."""
import re, json, os, collections
H = os.path.dirname(os.path.abspath(__file__))
ACTS = [("I", "первое"), ("II", "второе"), ("III", "третье"), ("IV", "четвёртое")]
NUM = {"первая": "1", "вторая": "2", "третья": "3", "четвертая": "4", "пятая": "5", "шестая": "6"}
notes = []


def inl(s):
    def ref(m):
        notes.append(re.sub(r"\s+", " ", re.sub(r"<[^>]+>|''", "", m.group(1))).strip()); return ""
    s = re.sub(r"<ref>(.*?)</ref>", ref, s, flags=re.S)
    s = re.sub(r"\{\{(?:[Rr]azr|[Рр]азр)\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{межбуквенный интервал\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{indent\|[^}]*\}\}", "", s)
    s = re.sub(r"\{\{rem\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"'''?", "", s).replace("&nbsp;", " ").replace("\u00a0", " ")
    return re.sub(r"[ \t]+", " ", s).strip()


def rem(s):
    m = re.match(r"\{\{rem\|(.*)\}\}\s*$", s)
    return inl(m.group(1)) if m else None


NAMEFIX = {}
out, foot = [], {}
for part, w in ACTS:
    txt = open(f"{H}/raw/{w}.wiki", encoding="utf-8").read()
    txt = re.sub(r"<ref>(.*?)</ref>", lambda m: "<ref>" + m.group(1).replace("\n", " ") + "</ref>", txt, flags=re.S)
    paras, cur, last = [], None, None

    def flush():
        global cur
        if cur:
            lines = [l for l in cur["lines"] if l]
            if lines:
                paras.append(cur["name"] + ".\n" + "\n".join(lines))
        cur = None
    for raw in txt.splitlines():
        s = raw.strip()
        if not s or s in ("<poem>", "</poem>", "<references />", "</div>", "----") or s.startswith(("{{Отексте", "|", "}}", "__NOTOC", "<div", "[[Категория")):
            continue
        m = re.match(r"(?:<h3>|=== )Сцена (\w+)", s)
        if m:
            flush(); paras.append(f"§ Сцена {NUM.get(m.group(1), m.group(1))}"); continue
        if re.match(r"<h4>|==", s):
            continue
        m = re.match(r"\{\{Re\|([^|}]*)\|?(.*?)\}\}\s*(.*)$", s)
        if m:
            name, d, rest = m.group(1).strip(), m.group(2).strip(), m.group(3)
            name = {"Баронееса": "Баронесса", "Князь Звездич": "Князь"}.get(name, name)
            if name.startswith("Конец"):
                flush(); continue
            if not name:                      # a stage direction inside a speech, or the same speaker going on after a stage direction
                if cur is None:
                    cur = {"name": last, "lines": []}
                if d: cur["lines"].append(inl(d))
                if rest.strip(): cur["lines"].append(inl(rest))
                continue
            flush(); cur = {"name": name.upper(), "lines": []}; last = cur["name"]
            if d: cur["lines"].append(inl(d))
            if rest.strip(): cur["lines"].append(inl(rest))
            continue
        r = rem(s)
        if r is not None:
            flush(); paras.append("(" + r.rstrip(".") + ".)" if not r.endswith((".", "!", "?", "…")) else "(" + r + ")"); continue
        if s.startswith("<center>"):
            flush(); paras.append("§ " + inl(re.sub("<[^>]+>", "", s)).rstrip(".")); continue
        if s.startswith("{{межбукв"):
            cur["lines"].append("……"); continue
        if s.startswith("{{") and not s.startswith(("{{indent", "{{right")):
            print("UNHANDLED", part, s[:80]); continue
        if s.startswith("{{right"):
            cur["lines"].append(inl(re.sub(r"\{\{right\|(.*)\}\}", r"\1", s))); continue
        if cur is None:     # prose or verse that goes on after a stage direction or a block break: the same speaker
            cur = {"name": last, "lines": []}
        cur["lines"].append(inl(s))
    flush()
    out.append({"part": part, "paragraphs": paras})
FIXES = [("(Бросает ему карты в лицо.", "(Бросает ему карты в лицо.)"), ("(Князь так поражен, что не знает, что делать.).)", "(Князь так поражен, что не знает, что делать.)"),
         ("по плечу:.)", "по плечу:)")]
fixlog = []
for o in out:
    for k, para in enumerate(o["paragraphs"]):
        for a, b in FIXES:
            if a in para + ("\n" if a.endswith("\n") and False else ""):
                o["paragraphs"][k] = para = para.replace(a, b); fixlog.append((o["part"], k, a, b))
print("fixes applied:", fixlog)
json.dump(out, open(f"{H}/source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open(f"{H}/raw/footnotes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
names = collections.Counter(re.match(r"([^.\n]+)\.", p).group(1) for o in out for p in o["paragraphs"] if not p.startswith(("(", "§")))
print(names)
print({o["part"]: len(o["paragraphs"]) for o in out}, "lines:", sum(p.count("\n") for o in out for p in o["paragraphs"] if not p.startswith(("(", "§"))))
print(notes)
