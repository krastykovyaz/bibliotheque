#!/usr/bin/env python3
"""Automatic checks of every book on the site (data/books.json): the reading text, the files and the PDFs.
  production/pipeline/.venv/bin/python production/qa/check_books.py            -> production/qa/findings.json
It only reads. What it cannot see (the sound, the pictures, the translation quality) is listed in QA_REPORT.md as not checked."""
import json, os, re, sys, unicodedata
import pypdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
EN_WORDS = {w.strip().lower() for w in open("/usr/share/dict/words", encoding="utf-8")} if os.path.exists("/usr/share/dict/words") else set()
books = json.load(open("data/books.json", encoding="utf-8"))
out = []


def add(book, lang, code, what, sample=""):
    out.append({"book": book, "lang": lang, "code": code, "what": what, "sample": sample[:160]})


def parts_of(txt):
    parts, cur = [], None
    for line in txt.split("\n"):
        if line.startswith("## "):
            cur = {"head": line[3:].strip(), "paras": []}; parts.append(cur)
        elif line.strip():
            if cur is None: cur = {"head": "", "paras": []}; parts.append(cur)
            cur["paras"].append(line)
    return parts


def check_text(bid, lang, path):
    txt = open(path, encoding="utf-8").read()
    parts = parts_of(txt)
    paras = [p for part in parts for p in part["paras"]]
    words = sum(len(p.split()) for p in paras)
    if words < 150: add(bid, lang, "TEXT_SHORT", f"only {words} words in the reading text")
    for part in parts:
        if not part["paras"]: add(bid, lang, "EMPTY_PART", "a part with no text", part["head"])
    # a letter glued to the next word (the space lost after a drop capital), at the start of any paragraph
    for p in paras:
        w = re.match(r"[«“\"—– ]*([^\s,.;:!?…»”]+)", p)
        if not w: continue
        w = w.group(1)
        if lang == "en":
            core = w.strip("'’")
            if len(core) > 3 and core[0] in "AI" and core[1:].islower() and core.lower() not in EN_WORDS and core[1:].lower() in EN_WORDS and not core.lower().rstrip("s") in EN_WORDS:
                add(bid, lang, "GLUED_FIRST_LETTER", "the first letter looks glued to the next word", p[:60])
        else:
            if re.match(r"[ИАВКСОУЯ][А-ЯЁ][а-яё]", w):
                add(bid, lang, "GLUED_FIRST_LETTER", "the first letter looks glued to the next word", p[:60])
    checks = [
        ("HYPHEN_SPACE", r"\w{2,}- [a-zа-яё]{2,}", "a hyphen followed by a space inside a word or pair"),
        ("SPACE_BEFORE_PUNCT", r"\w [,.;:!?](?!\.)(\s|$)", "a space before a punctuation mark"),
        ("DOUBLE_SPACE", r"\S  +\S", "two spaces in a row"),
        ("MARKUP_LEFT", r"\[\d+\]|\{\{|\}\}|<[a-zA-Z/][^>]*>|&[a-z]+;|↑|\[\[|\]\]|__+|\*\*", "markup or a footnote mark left in the text"),
        ("ODD_CHAR", "[­​‌‍﻿�\t]", "an invisible or broken character"),
        ("NO_SPACE_AFTER_PUNCT", r"[a-zа-яё]{2}[,;:!?][A-Za-zА-Яа-яЁё]{2}", "no space after a punctuation mark"),
        ("NO_SPACE_AFTER_STOP", r"[a-zа-яё]{3}\.[A-ZА-ЯЁ][a-zа-яё]{2}", "no space after a full stop"),
        ("REPEATED_WORD", r"\b([A-Za-zА-Яа-яЁё]{4,}) \1\b", "the same word twice in a row"),
    ]
    for code, rx, what in checks:
        hits = []
        for p in paras:
            for m in re.finditer(rx, p):
                if code == "MARKUP_LEFT" and m.group(0) in ("**",) and lang: pass
                hits.append(p[max(0, m.start() - 25): m.end() + 25])
        if hits: add(bid, lang, code, f"{what} ({len(hits)} places)", " | ".join(hits[:3]))
    # letters of the other alphabet inside a word
    mixed = re.findall(r"\b\w*(?:[A-Za-z][А-Яа-яЁё]|[А-Яа-яЁё][A-Za-z])\w*\b", txt)
    if mixed: add(bid, lang, "MIXED_ALPHABET", f"Latin and Cyrillic letters in one word ({len(mixed)} places)", " | ".join(mixed[:5]))
    if lang == "en":
        cyr = re.findall(r"[А-Яа-яЁё]{2,}", txt)
        if cyr: add(bid, lang, "CYRILLIC_IN_ENGLISH", f"Russian words left in the English text ({len(cyr)} places)", " | ".join(cyr[:5]))
    # quotes that do not close inside a paragraph (a speech may run over paragraphs: only a large number matters)
    opn, cls = ("“", "”") if lang == "en" else ("«", "»")
    bad = [p for p in paras if p.count(opn) < p.count(cls)]
    if bad: add(bid, lang, "QUOTE_CLOSES_UNOPENED", f"a closing quote without an opening one ({len(bad)} paragraphs)", bad[0][:80])
    if lang == "en" and re.search(r"(?<!\w)\"|\"(?!\w)", txt) and "“" in txt:
        n = txt.count('"'); add(bid, lang, "STRAIGHT_QUOTES", f"straight quotes mixed with curly ones ({n} places)")
    return {"parts": len(parts), "paras": len(paras), "words": words, "heads": [p["head"] for p in parts], "first": [(p["paras"][0][:28] if p["paras"] else "") for p in parts]}


def pdf_info(path):
    try:
        r = pypdf.PdfReader(path)
        n = len(r.pages)
        text = "\n".join((pg.extract_text() or "") for pg in r.pages) if n <= 400 else ""
        return n, text
    except Exception as e:
        return 0, f"ERROR {e}"


summary = {}
for b in books:
    bid = b["id"]; summary[bid] = {}
    for key in ("cover", "coverRu"):
        if b.get(key) and not os.path.exists("public" + b[key]): add(bid, "-", "FILE_MISSING", f"{key} file is missing", b[key])
    if "ru" in b["languages"] and not b.get("coverRu"): add(bid, "ru", "NO_RU_COVER", "no Russian cover (coverRu)")
    stats = {}
    for lang, L in b["languages"].items():
        for key in ("pdf", "pdfA4", "booklet", "bookletDuplex", "preview"):
            v = L.get(key)
            if not v:
                if key in ("pdf", "pdfA4"): add(bid, lang, "LINK_MISSING", f"no {key} link in books.json")
                continue
            if not os.path.exists("public" + v): add(bid, lang, "FILE_MISSING", f"{key} file is missing", v)
            elif os.path.getsize("public" + v) < 20000 and key != "preview": add(bid, lang, "FILE_TINY", f"{key} file is very small ({os.path.getsize('public' + v)} bytes)", v)
        yt = L.get("youtube", "")
        if "PLACEHOLDER" in yt or not yt: add(bid, lang, "NO_VIDEO", "no video yet (placeholder link)")
        for i, p in enumerate(L.get("parts", []), 1):
            if "PLACEHOLDER" in json.dumps(p): add(bid, lang, "NO_VIDEO", f"part {i} has a placeholder link")
        if not L.get("description") or len(L["description"]) < 80: add(bid, lang, "DESCRIPTION", "the description is missing or very short")
        if lang == "en" and re.search(r"[А-Яа-яЁё]", L.get("title", "") + L.get("description", "")): add(bid, lang, "DESCRIPTION", "Russian letters in the English title or description")
        if lang == "ru" and not re.search(r"[А-Яа-яЁё]", L.get("title", "")): add(bid, lang, "DESCRIPTION", "the Russian title has no Russian letters")
        t = L.get("text")
        if not t or not os.path.exists(os.path.join("data", t)):
            add(bid, lang, "FILE_MISSING", "the reading text is missing", str(t)); continue
        st = check_text(bid, lang, os.path.join("data", t)); stats[lang] = st
        # the reading PDF against the reading text
        if L.get("pdf") and os.path.exists("public" + L["pdf"]):
            n, ptxt = pdf_info("public" + L["pdf"])
            st["pdf_pages"] = n
            if n == 0: add(bid, lang, "PDF_BROKEN", "the reading PDF cannot be opened", ptxt[:100])
            elif ptxt:
                pw = len(ptxt.split())
                st["pdf_words"] = pw
                if pw < st["words"] * 0.9: add(bid, lang, "PDF_SHORTER_THAN_TEXT", f"the PDF has {pw} words, the reading text {st['words']}")
                if pw > st["words"] * 1.35 + 600: add(bid, lang, "PDF_LONGER_THAN_TEXT", f"the PDF has {pw} words, the reading text {st['words']}")
                if lang == "ru" and not re.search(r"[А-Яа-яЁё]{4,}", ptxt): add(bid, lang, "PDF_WRONG_LANGUAGE", "the Russian PDF has no Russian text")
                if lang == "en":
                    cyr = re.findall(r"[А-Яа-яЁё]{3,}", ptxt)
                    if len(cyr) > 3: add(bid, lang, "PDF_CYRILLIC", f"Russian words in the English PDF ({len(cyr)})", " | ".join(cyr[:5]))
                if "�" in ptxt or "□" in ptxt: add(bid, lang, "PDF_MISSING_GLYPH", "a character the font could not draw in the PDF")
        for key in ("booklet", "bookletDuplex"):
            if L.get(key) and os.path.exists("public" + L[key]):
                n, _ = pdf_info("public" + L[key])
                if n == 0: add(bid, lang, "PDF_BROKEN", f"the {key} PDF cannot be opened")
    if "en" in stats and "ru" in stats:
        e, r = stats["en"], stats["ru"]
        if e["parts"] != r["parts"]: add(bid, "en/ru", "PARTS_DIFFER", f"English has {e['parts']} parts, Russian {r['parts']}")
        elif abs(e["paras"] - r["paras"]) > max(3, 0.05 * r["paras"]): add(bid, "en/ru", "PARAGRAPHS_DIFFER", f"English has {e['paras']} paragraphs, Russian {r['paras']}")
        ratio = e["words"] / max(1, r["words"])
        if not 1.0 <= ratio <= 1.65: add(bid, "en/ru", "LENGTH_RATIO", f"English/Russian word ratio is {ratio:.2f} (usual 1.2-1.5): something may be missing or doubled")
    summary[bid] = stats

json.dump({"findings": out, "summary": summary}, open("production/qa/findings.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(out), "findings"); print(Counter(f["code"] for f in out).most_common())
