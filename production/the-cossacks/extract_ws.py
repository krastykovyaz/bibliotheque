#!/usr/bin/env python3
"""raw/wikisource_kazaki.html (ru.wikisource.org «Казаки (Толстой)», text of the 90-volume Complete Works, vol. 6, 1936) -> raw/ws_chapters.json
(chapters I-XLII, paragraphs; footnote marks replaced: the author's own notes go inline in [square brackets] after the word, as on lib.ru; the editors'
bracketed translations of foreign phrases are left out of the text and written to raw/ws_editor_notes.json)."""
import html, json, re
t = open("raw/wikisource_kazaki.html", encoding="utf-8").read()
s = t.find('<div class="prp-pages-output"'); e = t.find("NewPP limit report"); body = t[s:e]
i = body.find('<div class="references-small"')
main, refs = body[:i], body[i:]
notes = {}
for m in re.finditer(r'<li id="cite&#95;note-n(\d+)-\d+">.*?<span class="reference-text">(.*?)</span>\s*</li>', refs, flags=re.S):
    notes[int(m.group(1))] = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
assert len(notes) == 33, len(notes)
editor = {}
def note_sub(m):
    n = int(m.group(1)); tx = notes[n]
    if tx.startswith("["):
        editor[n] = tx; return ""
    return f" [{tx}]"
main = re.sub(r'<sup id="cite&#95;ref-n(\d+)&#95;\d+-0" class="reference">.*?</sup>', note_sub, main, flags=re.S)
main = re.sub(r'<span class="noprint ws-noexport pagenumber".*?</span></span>', "", main, flags=re.S)
main = re.sub(r"<style.*?</style>", "", main, flags=re.S)
main = re.sub(r'<span class="frac"><sup>(\d+)</sup>&#8260;<sub>(\d+)</sub></span>', r"\1/\2", main)
main = re.sub(r"<br\s*/?>\s*\n?", " ", main)
# structure: chapter headings <div class="div-center">I.</div>, paragraphs <p>..</p>, poems <div class="poem"><p>..</p></div>, one <pre>
main = re.sub(r'<div class="div-center">\s*([IVXL]+)\.?\s*</div>', r"\n@@CH \1\n", main)
main = re.sub(r"</p>|</pre>|</div>", "\n", main)
main = re.sub(r"<[^>]+>", "", main)
main = html.unescape(main).replace("\xa0", " ")
out, cur = [], None
for line in main.split("\n"):
    line = re.sub(r"\s+", " ", line).strip()
    if not line: continue
    m = re.match(r"@@CH (\w+)$", line)
    if m: cur = {"part": m.group(1), "paragraphs": []}; out.append(cur); continue
    if cur is None: continue
    cur["paragraphs"].append(line)
json.dump(out, open("raw/ws_chapters.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(editor, open("raw/ws_editor_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), [len(c["paragraphs"]) for c in out], sum(len(p.split()) for c in out for p in c["paragraphs"]), "words; editor notes", len(editor))
