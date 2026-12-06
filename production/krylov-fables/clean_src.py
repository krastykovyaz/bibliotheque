"""Krylov's Fables: cleans the wikitext of ru.wikisource.org pages «<Title> (Крылов)» saved in raw/*.wiki into raw/clean.json {file: {"lines": [...], "blocks": [[...]]}}.
Only the markup is removed ({{v|..|, {{poemx|..|, <poem>, {{indent|n}}, {{№|n}}, leading colons, the date line); the words are not touched."""
import re, json, glob, os, sys
def body(x):
    m = re.search(r"\{\{(?:poemx|v)\|[^\n|]*\|?\n?", x, re.I)
    if m:
        b = x[m.end():]
        b = re.split(r"\n\|\}\}|\n\}\}\s*\n|\|(?:<[0-9–-]+>)?\}\}|\n== ", b, maxsplit=1)[0]
    elif "<poem>" in x: b = x.split("<poem>", 1)[1].split("</poem>", 1)[0]
    else: raise ValueError("no poem")
    return b.replace("{{poem-title|", "").replace("<poem>", "")
def clean(x):
    b = body(x)
    b = re.sub(r"\{\{indent\|\d+\}\}", "", b); b = re.sub(r"\{\{(?:№|nr)\|\d+\}\}", "", b)
    b = re.sub(r"\{\{indent\|\d+\|([^}]*)\}\}", r"\1", b); b = b.replace("{{ударение}}", "\u0301")
    b = re.sub(r"<div[^>]*>[—─\s]*</div>|<center>[_\s]*</center>|\{\{---[^}]*\}\}|\{\{poem-section\|.*?\]\]\}\}|\{\{примечания\}\}|mode=var\||\[\[Категория:[^\]]*\]\]", "", b)
    b = re.sub(r"^\s*'\s*\[\[Басни[^\n]*$", "", b, flags=re.M); b = re.sub(r"^\s*\|?<[0-9–-]+>\s*\}*\s*$", "", b, flags=re.M); b = re.sub(r"^\s*<[0-9–-]+>\s*$", "", b, flags=re.M)
    b = re.sub(r"^\s*\}\}\s*$", "", b, flags=re.M); b = re.sub(r"\|\}\}\s*$", "", b, flags=re.M); b = b.replace("<br />", "")
    b = re.sub(r"\{\{poem-title\|[^}]*\}\}", "", b)
    b = re.sub(r"<ref.*?</ref>", "", b, flags=re.S); b = re.sub(r"\{\{Примечание ВТ\|.*?\}\}", "", b)
    b = re.sub(r"''<[^>\n]*>''", "", b); b = b.replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ").replace("́", "́")
    lines = [re.sub(r"^:+", "", l).strip() for l in b.split("\n")]
    lines = [("" if re.fullmatch(r"'?\s*[IVXL]+\.\s[^\n]*", l) and len(l) < 50 or l in ("<poem>", "</poem>") else l) for l in lines]
    lines = [("" if re.fullmatch(r"'*\s*(<[0-9–-]+>|\[\[Басни[^\n]*)\s*'*", l) else l) for l in lines]
    lines = [("" if re.fullmatch(r"[—─_\-–\s]{4,}", l) else l) for l in lines]
    blocks, cur = [], []
    for l in lines:
        if l: cur.append(l)
        elif cur: blocks.append(cur); cur = []
    if cur: blocks.append(cur)
    return blocks
if __name__ == "__main__":
    out = {}
    for f in sorted(glob.glob("raw/*.wiki")):
        n = os.path.basename(f)[:-5]
        if n in ("index", "crow"): continue
        try: bl = clean(open(f, encoding="utf-8").read())
        except Exception as e: print("FAIL", n, e); continue
        flat = [l for b in bl for l in b]
        bad = [l for l in flat if re.search(r"[{}<>\[\]|]", l)]
        out[n] = {"blocks": bl, "lines": flat}
        print(n, len(flat), "BAD:" if bad else "", bad)
    json.dump(out, open("raw/clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
