#!/usr/bin/env python3
"""raw/main.wiki (ru.wikisource, «Отрочество (Толстой)») -> source_clean.json. Only markup and the editorial translation footnotes
are removed; no word of the text is changed."""
import re, json, html
ROM = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII".split()
t = open("raw/main.wiki", encoding="utf-8").read()
t = t.split('<div class="text">', 1)[1].split("{{примечания}}")[0]
notes = []
bits = re.split(r"^===(.*?)===\s*$", t, flags=re.M)
out, titles = [], []
for i, (head, body) in enumerate(zip(bits[1::2], bits[2::2])):
    titles.append(re.sub(r"Глава [IVXL]+\.\s*<br />", "", head).strip())
    notes += [(ROM[i], n) for n in re.findall(r"<ref[^>]*>(.*?)</ref>", body, flags=re.S)]
    body = re.sub(r"<ref[^>]*>.*?</ref>", "", body, flags=re.S)
    body = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", body)
    body = html.unescape(body).replace("\xa0", " ").replace("''", "")
    body = re.sub(r"<br\s*/?>", "\n", body)
    assert not re.search(r"[<>{}\[\]|]", body), (ROM[i], re.findall(r".{40}[<>{}\[\]|].{40}", body))
    ps = [re.sub(r"\s+", " ", p).strip() for p in body.split("\n")]
    out.append({"part": ROM[i], "paragraphs": [p for p in ps if p and p != "----"]})
assert len(out) == 27
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/footnotes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for c, ti in zip(out, titles):
    n = ROM.index(c["part"]) + 1
    open(f"raw/ch{n:02d}.txt", "w", encoding="utf-8").write("".join(f"[{j}] {p}\n\n" for j, p in enumerate(c["paragraphs"])))
    print(c["part"], ti, len(c["paragraphs"]), sum(len(p.split()) for p in c["paragraphs"]))
print(sum(len(p.split()) for c in out for p in c["paragraphs"]), "words")
