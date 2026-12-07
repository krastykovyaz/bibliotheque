#!/usr/bin/env python3
"""raw/<chapter>.wiki (ru.wikisource, Korolenko, Complete Works 1914, modern orthography) -> chapters_ru.json: {part: [paragraphs]}.
Section numerals become "§ N" lines; lines of verse are joined with " / "; the author's footnotes go to footnotes_ru.json (not into the text).
The words of the text are not changed."""
import re, json, unicodedata
FILES = {"I": "I", "II": "II", "III": "III", "IV": "IV", "V": "V", "VI": "VI", "VII": "VII", "VIII": "E"}
ROMAN = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV".split()
out, notes = {}, []
for part, f in FILES.items():
    t = open(f"raw/{f}.wiki", encoding="utf-8").read()
    body = t.split("<div class='text'>", 1)[1].split("== Прим", 1)[0].split("[[Категория", 1)[0]
    for m in re.finditer(r"<ref[^>]*>(.*?)</ref>", body, flags=re.S):
        if "ПримВТ" not in m.group(1): notes.append([part, re.sub(r"\{\{razr2\|([^}]*)\}\}", r"\1", m.group(1))])
    body = re.sub(r"<ref[^>]*>.*?</ref>", "", body, flags=re.S)
    body = body.replace("{{Акут}}", "́").replace("{{нп}}", " ").replace("{{fsp}}", " ")
    body = re.sub(r"\{\{indent\|\d+\}\}", "", body)
    body = re.sub(r"\{\{(?:razr2|lang\|la)\|([^{}]*)\}\}", r"\1", body)
    body = re.sub(r"\{\{(?:отточка2|---)[^{}]*\}\}", "\n§ * * *\n", body)
    body = re.sub(r"<poem[^>]*>\s*(.*?)\s*</poem>", lambda m: "\n" + " / ".join(l.strip() for l in m.group(1).split("\n") if l.strip()) + "\n", body, flags=re.S)
    count = [0]
    def sec(m):
        count[0] += 1     # numbered in order (ch. V has a mistyped numeral in the transcription)
        return f"\n§ {ROMAN[count[0] - 1]}\n"
    body = re.sub(r'<div style="text-align: center;">\{\{roman\|\d+\}\}</div>', sec, body)
    body = re.sub(r'<div style="text-align: center;">.*?</div>', "", body)
    body = body.replace("</div>", "").replace("'''", "").replace("''", "").replace("\xa0", " ")
    assert "{{" not in body and "<" not in body and "[[" not in body, (part, re.findall(r".{30}(?:\{\{|<|\[\[).{30}", body))
    ps = [re.sub(r"[ \t]+", " ", p).strip() for p in body.split("\n")]
    out[part] = [unicodedata.normalize("NFC", p) for p in ps if p]
    w = [len(p.split()) for p in out[part] if not p.startswith("§")]
    print(part, len(w), "paragraphs", sum(w), "words, longest", max(w), "| sections", count[0])
json.dump(out, open("chapters_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("footnotes_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(len(p.split()) for v in out.values() for p in v if not p.startswith("§")), "words")
