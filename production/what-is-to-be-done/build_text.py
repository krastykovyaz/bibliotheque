#!/usr/bin/env python3
"""Builds source_clean.json, translation_en.json and the two voice scripts from raw/ and patches.py. Run: python3 build_text.py"""
import json, os, re
from html.parser import HTMLParser

D = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, D)
from patches import P as PATCHES

ROMAN = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI".split()
VOID = {"br", "img", "hr", "input", "meta", "link", "wbr"}
BLOCK = set("p div li dd dt blockquote tr h2 h3 h4 section footer header ul ol dl table pre center figure hgroup".split())


class Parser(HTMLParser):
    """Text blocks in order as (kind, text, tag); kind 'h' for headings."""
    def __init__(self, skip):
        super().__init__(); self.stack = []; self.skip = skip; self.sk = 0; self.out = []; self.buf = ""; self.head = None; self.tags = []

    def flush(self):
        t = re.sub(r"[ \t\r\n]+", " ", self.buf)
        t = "\n".join(x.strip(" ") for x in t.split("\u2028")).strip()
        if t:
            self.out.append(("h" if self.head else "p", t, self.tags[-1] if self.tags else ""))
        self.buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "br":
            if not self.sk:
                self.buf += " " if self.head else "\u2028"
            return
        if tag in VOID:
            return
        k = self.skip(tag, a)
        if tag in BLOCK and not self.sk and not k:
            self.flush()
        self.stack.append((tag, k)); self.sk += k
        if tag in ("h2", "h3", "h4") and not self.sk:
            self.head = tag
        if not self.sk:
            self.tags.append(tag + "." + a.get("class", "") + a.get("epub:type", ""))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.stack:
            x, k = self.stack.pop()
            if not self.sk and tag == x and x in BLOCK:
                self.flush()
            if not k and not self.sk and self.tags:
                self.tags.pop()
            self.sk -= k
            if x in ("h2", "h3", "h4"):
                self.head = None
            if x == tag:
                break

    def handle_data(self, data):
        if not self.sk:
            self.buf += data


def parse(text, skip):
    p = Parser(skip); p.feed(text); p.flush(); return p.out


def ru_page(name):
    h = json.load(open(f"{D}/raw/ru/{name}.json", encoding="utf-8"))["text"]
    bad = {"ws-noexport", "reference", "mw-editsection", "references", "toc", "licensetemplate", "references-small"}
    return parse(h, lambda t, a: bool(bad & set(a.get("class", "").split())) or a.get("id") in ("headertemplate", "toc") or t == "style")


def en_page(name):
    h = open(f"{D}/raw/en_dole/{name}.xhtml", encoding="utf-8").read()
    return parse(h, lambda t, a: t == "head" or "noteref" in a.get("epub:type", ""))


# ---------- Russian: sections, with their headings ----------
def russian():
    S, HEAD = {}, {}
    for n, title in (("I", "I. Дурак"), ("II", "II. Первое следствие дурацкого дела"), ("III", "III. Предисловие")):
        S["0." + n] = [x[1] for x in ru_page(n) if x[0] == "p"]; HEAD["0." + n] = title
    for g in range(1, 6):
        cur = None
        for kind, t, tag in ru_page(f"g{g}"):
            if kind == "h":
                if t.startswith("Примеч"):
                    cur = None
                elif tag.startswith("h3"):
                    cur = f"{g}.{t.split('.')[0]}"; S[cur] = []; HEAD[cur] = t
                elif cur:
                    S[cur].append("§ " + t)
            elif cur:
                S[cur].append(t)
    S["6"] = [x[1] for x in ru_page("g6") if x[0] == "p"]
    # three passages that the main chapter pages lack, taken from ru.wikisource "Версия 3" (note numbers removed)
    v3 = " \u2029 ".join(x[1] for x in ru_page("v3") if x[0] == "p")
    v3 = norm(re.sub(r"\s*\{\d+\}", "", v3))
    for sec, left, right in (("5.VIII", "чаще всего Женевьевою", ", и по окончании войны"),
                             ("5.XI", "о вашей родине", "Но в ней много дела"),
                             ("5.XXII", "«Давно отвергнутый тобою»", "Начинается так")):
        for i, p in enumerate(S[sec]):
            t = norm(p)
            a = t.find(left)
            if a < 0:
                continue
            va = v3.find(left); vb = v3.find(right, va + len(left)); j = t.find(right, a + len(left))
            assert va >= 0 and vb > va and vb - va < 2000 and j >= 0, sec
            new = t[:a] + v3[va:vb].replace(" \u2029 ", "\f") + t[j:]
            S[sec][i:i + 1] = [x.strip() for x in new.split("\f") if x.strip()]
            break
        else:
            raise SystemExit("anchor missing " + sec)
    return S, HEAD


def norm(s):
    return s.replace("\xa0", " ").replace("\u202f", " ").replace("\u2009", " ")


# ---------- English: Dole and Skidelsky, numbered as the Russian, plus our translations ----------
def english():
    S, TITLE = {}, {}

    def take(key, items):
        out = []
        for kind, t, tag in items:
            if kind == "h":
                continue
            if "title" in tag:
                TITLE[key] = t
            elif "ordinal" in tag:
                out.append("§ " + (str(ROMAN.index(t) + 1) if key == "4.XVI" else t))
            else:
                out.append(t)
        S[key] = out

    cur = None; buf = []
    for x in en_page("prologue"):
        if x[0] == "h" and x[1] in ("I", "II", "III"):
            if cur:
                take(cur, buf)
            cur = "0." + x[1]; buf = []
        elif cur:
            buf.append(x)
    take(cur, buf)
    for c, m in ((1, 9), (2, 24), (3, 31), (4, 17), (5, 23)):
        for s in range(1, m + 1):
            # Dole has no 4.VIII, so his sections VIII-XVII of chapter 4 are the Russian IX-XVIII
            ru_no = s + 1 if (c == 4 and s >= 8) else s
            take(f"{c}.{ROMAN[ru_no - 1]}", en_page(f"chapter-{c}-{s}"))
    S["6"] = [x[1] for x in en_page("part-6") if x[0] == "p" and "title" not in x[2] and "ordinal" not in x[2] and x[1] not in ("Part VI",)]
    for sec, op, anchor, text in PATCHES:
        if op == "section":
            S[sec] = list(text); continue
        para = anchor.startswith("@PARA@")           # replace the whole paragraph that holds the anchor
        anchor = anchor[6:] if para else anchor
        hits = [i for i, p in enumerate(S[sec]) if anchor in p.replace("\xa0", " ")]
        if len(hits) != 1 or S[sec][hits[0]].replace("\xa0", " ").count(anchor) != 1:
            raise SystemExit(f"{sec}: anchor found {len(hits)} times: {anchor!r}")
        i = hits[0]
        if op == "after":
            S[sec][i + 1:i + 1] = text
        else:
            new = text if para else S[sec][i].replace("\xa0", " ").replace(anchor, text)
            S[sec][i:i + 1] = [x for x in new.split("\f") if x]
    return S, TITLE


PARTS = ["•", "I", "II", "III", "IV", "V", "VI"]
ru, ru_head = russian()
en, en_title = english()


def part_of(key):
    return PARTS[0] if key.startswith("0.") else "VI" if key == "6" else PARTS[int(key.split(".")[0])]


def order(key):
    if key == "6":
        return (6, 0)
    c, s = key.split(".")
    return (int(c), ROMAN.index(s))


assert set(ru) == set(en), set(ru) ^ set(en)
T_ru, T_en = {p: [] for p in PARTS}, {p: [] for p in PARTS}
for k in sorted(ru, key=order):
    p = part_of(k)
    if k != "6":
        num = k.split(".")[1]
        T_ru[p].append("§ " + ru_head[k])
        T_en[p].append("§ " + num + (". " + en_title[k] if k in en_title else ""))
    T_ru[p] += ru[k]
    T_en[p] += en[k]

json.dump([{"part": p, "paragraphs": T_ru[p]} for p in PARTS], open(f"{D}/source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_en, open(f"{D}/translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def pieces(t, lim=1500):
    """A long paragraph cut at sentence ends for the voice script; joined with spaces it gives the paragraph back."""
    if len(t) <= lim:
        return [t]
    out, cur = [], ""
    for s in re.split(r"(?<=[.!?…»”]) (?=\S)", t):
        if cur and len(cur) + 1 + len(s) > lim:
            out.append(cur); cur = s
        else:
            cur = cur + " " + s if cur else s
    return out + [cur]


def script(T):
    rows = []
    for p in PARTS:
        for n, t in enumerate(T[p], 1):
            for piece in pieces(t[2:] if t.startswith("§ ") else t):
                if re.search(r"\w", piece):
                    rows.append({"id": len(rows) + 1, "part": p, "paragraph": n, "speaker": "NARRATOR", "text": piece})
    return rows


for name, T in (("What_Is_To_Be_Done_voice_script.json", T_en), ("What_Is_To_Be_Done_voice_script_ru.json", T_ru)):
    json.dump(script(T), open(f"{D}/{name}", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for name in ("voices_gemini.json", "voices_gemini_en.json"):
    json.dump({"NARRATOR": {"voice": "Sulafat", "style": ""}}, open(f"{D}/{name}", "w", encoding="utf-8"), indent=1)

for lab, T in (("RU", T_ru), ("EN", T_en)):
    print(lab, {p: sum(len(x.split()) for x in T[p]) for p in PARTS}, sum(len(x.split()) for p in PARTS for x in T[p]))
