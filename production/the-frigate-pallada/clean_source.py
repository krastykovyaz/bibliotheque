#!/usr/bin/env python3
"""«Фрегат «Паллада»» (Гончаров, 1858): первые две главы тома I -> source_clean.json.
Raw: raw/az_0082.html (az.lib.ru/g/goncharow_i_a/text_0082.shtml, cp1251, «Фрегат "Паллада". Том 1», 1858 / текст по изданию 1950-х, современная орфография),
compared with ru.wikisource (ch. I: «Фрегат «Паллада» (Гончаров)/Том 1/I», edition of the Complete Works, Nauka 1997; ch. II: the Wikisource page «Том 1», itself taken from az.lib.ru):
see compare_source.py and compare_report.txt.
Keys: "I" = chapter I «От Кронштадта до мыса Лизарда» (the introductory letter and «Письмо 1-е», headings of the letter joined as one paragraph), "II" = chapter II.
Done to the az.lib.ru text, and nothing else:
 - the editor's translations of foreign phrases in square brackets (24) are removed;
 - the two editor's footnotes (the line of underscores and «* А. Н. Майков.», «* В.Г. Бенедиктов и А.Н. Майков.») and the footnote asterisks in the text are removed;
 - the headings «ПИСЬМО 1-е» and its date are made into the first paragraph of the letter;
 - typography: «--» -> «—», «...» -> «…», straight quotation marks " -> « » (inner „ “);
 - FIXES below (scanning errors; each restores a word or sign)."""
import json, re, sys
sys.dont_write_bytecode = True
from parse_az import parse

FIXES = [   # (wrong, right): each applied exactly once, each restores what the author wrote (checked against the Wikisource copy and the sense)
    ("poбеющий", "робеющий"),                                  # Latin p, o for Cyrillic р, о
    ("эти великолепные госта,", "эти великолепные гости,"),    # letter а for и
    ("что их лет, этих чудес", "что их нет, этих чудес"),      # л for н
    ("частою трогательные, частою смешные", "частию трогательные, частию смешные"),
    ("1е devoir", "le devoir"),                                # digit 1 for letter l
    ("не-навистей", "ненавистей"),                             # hyphen of a line break
    ("приоб-ресть", "приобресть"),
    ("по-ставить", "поставить"),
    ("Гос-порте", "Госпорте"),
    ("до сих порходят", "до сих пор ходят"),                    # lost space
    ("divantavem", "divan-tavern"),                            # OCR (hyphen lost, r read as e)
    ("нестираемым", "неотпираемым"),                           # «неотпираемый» (a lock that cannot be opened), scan reading «нестираемый» makes no sense
    # chapters III and IV (az.lib.ru scanning faults; each restores a word or a sign)
    ('и заменил" его ездой', "и заменили его ездой"),            # the letter и scanned as a quotation mark
    ('где Фаддеев". Марш', "где Фаддеев. Марш"),                  # stray closing quotation mark
    ("Guten Hoffnungw,", 'Guten Hoffnung",'),                    # the closing quotation mark scanned as w
    ('"Gegenwart2,', '"Gegenwart,'),                             # a stray digit 2 (the title is «Gegenwart, энциклопедическое описание новейшей истории»)
    ('для "их местом', "для них местом"),                        # the letter н scanned as a quotation mark
    ('по-голландски", -- отвечал Вандик', "по-голландски, -- отвечал Вандик"),  # stray closing quotation mark
    ('" Yes", -- отвечал', '"Yes", -- отвечал'),                   # stray space
    ('заставляли их постоянно бежать" Зеленый', "заставляли их постоянно бежать. Зеленый"),   # the full stop scanned as a quotation mark
    ("Ах, какое наказание! Местами", 'Ах, какое наказание!" Местами'),                       # the closing quotation mark is lost
    ("созвездие Креста...", 'созвездие Креста..."'),               # the closing quotation mark of the quoted verse is lost
]


def typography(p):
    p = p.replace("--", "—").replace("...", "…")
    p = re.sub(r" - ", " — ", p)
    p = re.sub(r"([,!?])-(?=\s)", r"\1 —", p)
    p = re.sub(r"(?<=\d)R(?=\d|\W|$)", "°", p)   # the degree sign is scanned as Latin R in az.lib.ru (27R -> 27°)
    p = re.sub(r"\s+", " ", p).strip()
    p = re.sub(r"\s+([,.;:!?…])", r"\1", p)
    return p


def requote(paras, key):
    depth, out = 0, []
    for pi, p in enumerate(paras):
        s, n = "", len(p)
        for i, c in enumerate(p):
            if c != '"':
                s += c; continue
            prev = p[i - 1] if i else " "
            nxt = p[i + 1] if i + 1 < n else " "
            opening = prev in " —(«„…" or i == 0
            if opening and nxt in " ,.;:!?)" and depth > 0:
                opening = False
            if opening:
                if depth == 0: s += "«"; depth = 1
                elif i == 0 and pi > 0: s += "«"
                else: s += "„"; depth += 1
            else:
                assert depth > 0, ("closing quote without opening", key, pi, p[max(0, i - 30):i + 10])
                if depth == 1: s += "»"; depth = 0
                else: s += "“"; depth -= 1
        out.append(s)
    assert depth == 0, ("unclosed quote", key)
    return out


def chapters():
    s = parse("0082")
    I = s[5]["paras"]
    L1 = s[6]["paras"]
    II = s[19 - 10 + 0]["paras"] if False else None
    byhead = {x["heading"].split(".")[0].strip(): x for x in s}
    II = byhead["II"]["paras"]
    # drop footnotes
    def drop(ps):
        out, skip = [], 0
        for p in ps:
            if p.startswith("_____") or p.startswith("* "):
                continue
            p = re.sub(r"\s*\[[^\]]*\]", "", p)           # editor's translations of foreign phrases in [..]
            out.append(re.sub(r"(?<=[а-яё])\*", "", p))
        return out
    head = "ПИСЬМО 1-е. " + s[6]["sub"].strip() + "."
    III = byhead["III"]["paras"]
    IV = byhead["IV"]["paras"]
    # chapter IV of az.lib.ru is three sections: the chapter itself, «КАПШТАТ», «КАПСКАЯ КОЛОНИЯ»; the two inner headings become short paragraphs (as «ПИСЬМО 1-е»)
    IVall = drop(IV) + ["Капштат."] + drop(byhead["КАПШТАТ"]["paras"]) + ["Капская колония."] + drop(byhead["КАПСКАЯ КОЛОНИЯ"]["paras"])
    return {"I": drop(I) + [head] + drop(L1), "II": drop(II), "III": drop(III), "IV": IVall}


def apply_fixes(ch):
    for wrong, right in FIXES:
        hits = 0
        for ps in ch.values():
            for i, p in enumerate(ps):
                hits += p.count(wrong); ps[i] = p.replace(wrong, right)
        assert hits == 1, (wrong, hits)


if __name__ == "__main__":
    ch = chapters()
    ch = {k: [re.sub(r"\s+", " ", p).strip() for p in v] for k, v in ch.items()}
    apply_fixes(ch)
    out = []
    for k in ("I", "II", "III", "IV"):
        ps = [typography(x) for x in ch[k]]
        ps = requote(ps, k)
        out.append({"part": k, "paragraphs": [x for x in ps if x]})
    json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
