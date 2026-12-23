#!/usr/bin/env python3
"""raw/*.wiki (ru.wikisource) -> source_clean.json and ru_lines.txt (numbered verse lines, for translating). Words and line breaks are not
changed: only wiki markup is removed. "§ " paragraphs are headings, speakers, stage directions and the author's footnotes.  Run in this folder."""
import json, re

EM = "\u2003"


def poem_text(name):
    """The wiki page as plain lines; headings and other non-verse lines start with "§ ", a part break with "@@n"."""
    t = open(f"raw/{name}.wiki", encoding="utf-8").read()
    t = t.split("{{poemx|Мороз, Красный нос|", 1)[1] if "{{poemx|" in t else t[t.index("{{heading|65"):]
    t = t.split("[[Категория")[0].rstrip()
    if name == "moroz":
        t = t[:t.rindex("}}")]
    notes = []
    t = re.sub(r"<ref>(.*?)</ref>", lambda m: "*" + notes.append(m[1].replace("''", "")) if False else (notes.append(m[1].replace("''", "")) or "*"), t, flags=re.S)
    out = []
    for line in t.replace("&nbsp;", "\u00a0").split("\n"):
        if line.startswith("|18"):
            continue
        line = line.replace("{{подст:ударение}}", "\u0301").replace("'''", "").replace("''", "")
        line = re.sub(r"\{\{№\|\d+\}\}", "", line)
        line = re.sub(r"\{\{ext\|\d+\|(\.+)\}\}", r"\1", line)
        if re.match(r"\s*(<div.*>|</div>|<nowiki>\*</nowiki>.*|\{\{heading\|(65|3)\|.*)$", line) and "nowiki" not in line:
            continue
        if "<nowiki>*</nowiki>" in line:
            out += ["§ " + line.replace("<nowiki>*</nowiki>", "*")]
            continue
        line = re.sub(r"</?poem>", "", line)
        line = line.replace("{{bar}}<br>", "").strip(" ")
        m = re.match(r"\{\{heading\|44\|id=(\d+)\|.*\}\}$", line)
        if m:
            out.append("@@")
            continue
        if re.match(r"\{\{(разделитель|---)", line):
            out += ["", "§ ———", ""]
            continue
        if line.startswith("{{посвящение|"):
            out += ["§ Посвящаю моей сестре Анне Алексеевне", ""]
            continue
        if "Часть первая" in line and "razr" in line:
            out.append("@@")
            continue
        if "Часть вторая" in line and "razr" in line:
            out.append("@@")
            continue
        if re.match(r"\{\{indent\|6\}\}(СМЕРТЬ КРЕСТЬЯНИНА|МОРОЗ, КРАСНЫЙ НОС)$", line):
            continue
        m = re.match(r"\{\{indent\|16\|([IVXL]+)\}\}$", line) or re.match(r"\{\{poem-center\|([IVXL]+)\}\}$", line)
        if m:
            out += ["", "§ " + m[1], ""]
            continue
        m = re.match(r"\{\{re\|([^{}]*)\}\}$", line)
        if m:
            out += ["", "§ " + " ".join(x for x in m[1].split("|") if x), ""]
            continue

        def indent(m):
            a = m[1]
            n = (1 if int(a) <= 3 else round(int(a) / 2)) if a.isdigit() else round(len(a.replace("\u00a0", " ")) / 2)
            return EM * max(2 if not a.isdigit() else n, n)
        line = re.sub(r"\{\{indent\|([^{}]*)\}\}", indent, line)
        assert not re.search(r"\{\{|\}\}|<|\[\[", line), (name, line)
        out.append(line)
        if "*" in line and notes and line.rstrip().endswith("*"):
            out += ["", "§ * " + notes.pop(0), ""]
    assert not notes, notes
    return out


def stanzas(lines):
    out, cur = [], []
    for line in lines + [""]:
        if not line.strip() or line.startswith("§ "):
            if cur:
                out.append("\n".join(cur))
                cur = []
            if line.startswith("§ ") and not (line == "§ ———" and (not out or out[-1] == line)):
                out.append(line)
        else:
            cur.append(line.rstrip())
    while out and out[-1] == "§ ———":
        out.pop()
    return out


def parts(pages):
    """pages: [(wiki name, keep the text before the first part break)] -> list of paragraph lists."""
    res = []
    for name, lead in pages:
        chunks = [[]]
        for l in poem_text(name):
            if l == "@@":
                chunks.append([])
            else:
                chunks[-1].append(l)
        res += [stanzas(c) for c in (chunks if lead else chunks[1:])]
    return res


def write(pages):
    res = parts(pages)
    json.dump([{"part": str(i), "paragraphs": p, "other_blocks": []} for i, p in enumerate(res, 1)], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n, out = 0, []
    for i, ps in enumerate(res, 1):
        out.append(f"## {i}")
        for p in ps:
            if p.startswith("§ "):
                out.append(p)
            else:
                for l in p.split("\n"):
                    n += 1
                    out.append(f"{n} {l.replace(EM, '>')}")
            out.append("")
    open("ru_lines.txt", "w", encoding="utf-8").write("\n".join(x for x in out if x))
    print([sum(len(p.split("\n")) for p in ps if not p.startswith("§ ")) for ps in res], n)


if __name__ == "__main__":
    write([("moroz", True)])
