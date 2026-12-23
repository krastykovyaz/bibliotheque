#!/usr/bin/env python3
"""raw/act1.wiki ... act4.wiki (ru.wikisource.org, «Три сестры (Чехов)/Действие первое…четвёртое», text of the Complete Works vol. 13 via feb-web.ru) and raw/front.wiki (cast)
-> raw/units.json (one unit = one speech paragraph, one continuation paragraph or one stage direction) and source_clean.json (parts I-IV = Acts I-IV).
Conventions are those of the-seagull: "§ " paragraph = heading / cast line (the narrator reads them); speech = "Name (remark). text (inline direction) text"; a further paragraph
of the same speech has no name; a stage direction standing alone = "(text)" in parentheses (the plain text has no italics).
Changes made to the Wikisource text (the only ones, all logged in FIXES at the end of the run and in raw/source_fixes.txt):
  * footnote marks <ref>, wiki markup, {{lang}} wrappers removed (the foreign phrases stay); HTML entities turned into characters; stress marks U+0301 removed if any
  * Act I, the table «Вместе {{lbrace|3}}» (three speeches said together) is set as three ordinary speeches; the layout word «Вместе» becomes the remark «(вместе)» of the first
  * Act III, «чуднáя»: the Latin letter á (stress) is set as the Cyrillic а
  * nothing else: the proofread Wikisource text is kept word for word."""
import html, json, re, collections

PARTS = ["I", "II", "III", "IV"]
HEAD = ["Действие первое", "Действие второе", "Действие третье", "Действие четвёртое"]
FIXES = collections.Counter()


def inline(t):
    if "невеселая, {Маша." in t:
        FIXES["Act I: stray '{' before «Маша» (broken {{razr}} markup) removed"] += 1
        t = t.replace("{Маша.", "Маша.")
    t = re.sub(r"<ref[^>]*/>", "", re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S))
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{[Rr]em\|([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{[Rr]azr\|([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"<small>\s*''(.*?)''\s*</small>", r"\1", t)
    t = re.sub(r"</?small>", "", t)
    t = re.sub(r"<br\s*/?>", " ", t)
    t = html.unescape(t.replace("''", "").replace("&nbsp;", " "))
    if "чуднáя" in t:
        FIXES["Act III: Latin «á» (a stress mark set as a letter) in «чуднáя» replaced by the Cyrillic «а»"] += 1
        t = t.replace("чуднáя", "чудная")
    if "\u0301" in t:
        FIXES["stress mark removed"] += 1
        t = t.replace("\u0301", "")
    assert not re.search(r"[{}<>\[\]]|''", t), t
    return re.sub(r"\s+", " ", t).strip()


def split_template(s):
    """'{{Реплика|a|b}} rest' -> (['Реплика','a','b'], 'rest'), nested braces allowed"""
    assert s.startswith("{{")
    depth, i = 0, 0
    while i < len(s):
        if s.startswith("{{", i):
            depth += 1; i += 2
        elif s.startswith("}}", i):
            depth -= 1; i += 2
            if depth == 0:
                break
        else:
            i += 1
    inner, rest = s[2:i - 2], s[i:]
    fields, d, cur = [], 0, ""
    for j, ch in enumerate(inner):
        if inner.startswith("{{", j): d += 1
        if inner.startswith("}}", j): d -= 1
        if ch == "|" and d == 0:
            fields.append(cur); cur = ""
        else:
            cur += ch
    fields.append(cur)
    return fields, rest.strip()


units = []
front = open("raw/front.wiki", encoding="utf-8").read()
units += [{"part": "I", "k": "head", "t": "Три сестры"}, {"part": "I", "k": "head", "t": "Драма в четырёх действиях"}, {"part": "I", "k": "head", "t": "Действующие лица"}]
cast = []
for m in re.finditer(r"\{\{razr2\|([^}]*)\}\}([^\n|]*)", front):
    cast.append(inline(m.group(1)) + inline(m.group(2)).rstrip(".") + ".")
cast.insert(2, "Ольга, Маша, Ирина, его сёстры.")        # the 3-row brace table of the source: «Ольга / Маша / Ирина } его сёстры»
for c in cast:
    units.append({"part": "I", "k": "cast", "t": c})
units.append({"part": "I", "k": "dir", "t": inline(re.search(r"\{\{rem\|(.*)\}\}", front).group(1))})

for p, h in zip(PARTS, HEAD):
    raw = open(f"raw/act{PARTS.index(p) + 1}.wiki", encoding="utf-8").read()
    head_pat = re.escape(h).replace("четвёртое", "четверто[её]")
    body = re.split(rf"== {'Действие четвер[тд]ое' if p == 'IV' else head_pat} ==", raw, maxsplit=1)[1].split("== Примечания ==")[0]
    units.append({"part": p, "k": "head", "t": h})
    who = None
    for line in body.split("\n"):
        line = line.strip()
        if not line or line.startswith(("<references", "{|", "|}", "|-")):
            continue
        if line.startswith("|rowspan=3|Вместе"):                       # the table of three simultaneous speeches
            line = line.split("||", 1)[1]
            tbl = True
        elif line.startswith("|{{razr|"):
            line = line[1:]
            tbl = False
        else:
            tbl = None
        if tbl is not None:
            m = re.match(r"\{\{razr\|([^}]*)\}\}\s*(?:<small>''(\([^()]*\))''</small>)?\s*\.\s*(.*)$", line)
            assert m, line
            rem = inline(m.group(2)) if m.group(2) else ""
            if tbl:
                rem = "(вместе)"; FIXES["table «Вместе»: remark (вместе)"] += 1
            who = m.group(1)
            units.append({"part": p, "k": "sp", "name": who, "rem": rem, "sep": ".", "t": inline(m.group(3))})
            continue
        m = re.match(r"^\{\{[Rr]em\|(.*)\}\}$", line)
        if m:
            units.append({"part": p, "k": "dir", "t": inline(m.group(1))}); continue
        if line.startswith("{{Реплика|"):
            f, rest = split_template(line)
            name = inline(f[1]); rem = inline("|".join(f[2:])) if len(f) > 2 else ""
            who = name
            units.append({"part": p, "k": "sp", "name": name, "rem": f"({rem})" if rem else "", "sep": ".", "t": inline(rest)}); continue
        m = re.match(r"^\{\{[Rr]azr\|([^}]*)\}\}:\s*(.*)$", line)           # «Голос Вершинина»: «Трам-там-там!»
        if m:
            units.append({"part": p, "k": "sp", "name": inline(m.group(1)), "rem": "", "sep": ":", "t": inline(m.group(2))}); continue
        m = re.match(r"^\{\{razr\|([^}]*)\}\}\s*<small>''(\([^()]*\))''</small>\s*(.*)$", line)   # Соленый (тонким голосом.) Цып, цып…
        if m:
            units.append({"part": p, "k": "sp", "name": m.group(1), "rem": inline(m.group(2)), "sep": ".", "t": inline(m.group(3))}); who = m.group(1); continue
        if re.match(r"^\{\{[Rr]azr\|", line):                                 # a stage direction that begins with a name
            units.append({"part": p, "k": "dir", "t": inline(line)}); continue
        m = re.match(r"^<small>''(\([^()]*\))''</small>$", line)
        if m:
            units.append({"part": p, "k": "dir", "t": inline(m.group(1))}); continue
        if line == "Слышно, к дому подъезжает тройка с бубенчиками.":      # an unmarked stage direction (italic in print)
            FIXES["Act II: the unmarked line «Слышно, к дому подъезжает тройка с бубенчиками.» is a stage direction, set as one (in parentheses)"] += 1
            units.append({"part": p, "k": "dir", "t": line}); continue
        units.append({"part": p, "k": "cont", "name": who, "t": inline(line)})

# a standalone direction is written in parentheses
for u in units:
    if u["k"] == "dir" and not u["t"].startswith("("):
        u["t"] = f"({u['t'].rstrip('.')}.)" if False else f"({u['t']})"
json.dump(units, open("raw/units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def para(u):
    if u["k"] in ("head", "cast"):
        return "§ " + u["t"]
    if u["k"] == "sp":
        return u["name"] + (" " + u["rem"] if u["rem"] else "") + u["sep"] + " " + u["t"]
    return u["t"]


out = [{"part": p, "paragraphs": [para(u) for u in units if u["part"] == p]} for p in PARTS]
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open("raw/source_fixes.txt", "w").write("\n".join(f"{k}: {v}" for k, v in FIXES.items()) + "\n")
print([len(x["paragraphs"]) for x in out], sum(len(q.split()) for x in out for q in x["paragraphs"]), "words;", dict(FIXES))
print(collections.Counter(u["k"] for u in units), collections.Counter(u["name"] for u in units if u["k"] == "sp").most_common())
