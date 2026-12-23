#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Ионыч (Чехов)", from ilibrary.ru/text/437: PSS vol. 10) -> source_clean.json.
The author's text is kept as it is; the footnotes of Wikisource are left out. The five parts are the author's own (I-V).
A line of verse (a <poem> block) is a paragraph of its own."""
import json, re

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw[raw.index("== I =="):raw.index("{{примечания")]
body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S)
body = re.sub(r"\{\{lang\|fr\|([^}]*)\}\}", r"\1", body).replace("&eacute;", "é").replace("&nbsp;", "\xa0")
body = re.sub(r"<poem>(.*?)</poem>", lambda m: "\n" + " ".join(x.strip() for x in m.group(1).split("\n") if x.strip()) + "\n", body, flags=re.S)
parts = []
for line in body.split("\n"):
    line = re.sub(r"[ \t]+", " ", line).strip()
    if not line:
        continue
    m = re.fullmatch(r"== ?(\w+) ?==", line)
    if m:
        parts.append({"part": m.group(1), "paragraphs": []})
    else:
        assert not re.search(r"\{\{|\[\[|<|''|&\w+;|^[:*#=]", line), line
        parts[-1]["paragraphs"].append(line)
# Wikisource lacks the story's last line; it is in its own source, ilibrary.ru/text/437 (raw/ilibrary_p5.html)
assert parts[-1]["paragraphs"][-1] == "— Прощайте пожалуйста!"
parts[-1]["paragraphs"].append("И машет платком.")
assert [p["part"] for p in parts] == ["I", "II", "III", "IV", "V"]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open("raw/ru_paras.txt", "w", encoding="utf-8").write("\n".join(f"{x['part']}.{n}: {p}" for x in parts for n, p in enumerate(x["paragraphs"], 1)))
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]))
