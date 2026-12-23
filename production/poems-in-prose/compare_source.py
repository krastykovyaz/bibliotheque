#!/usr/bin/env python3
"""Word-by-word comparison of the Wikisource text (raw/pieces.json, made by clean_source.py) with az.lib.ru (raw/az_lib_ru_senilia_body.txt, the same Nauka text,
koi/cp1251 page converted to plain text). Differences after ё=е, dash/quote unification; the dates, footnotes and subtitles of lib.ru are ignored."""
import difflib, json, re
SUB = {"РАЗГОВОР", "СОН", "БАРЕЛЬЕФ", "ДВОЙНИК", "ПУШКИН", "ГОГОЛЬ"}
DATE = re.compile(r"^(?:\d+ )?(?:Январь|Февраль|Март|Апрель|Май|Июнь|Июль|Август|Сентябрь|Октябрь|Ноябрь|Декабрь|июля)?,? ?\d{4}$|^(?:8 июля|Апрель|Июнь|Июль|Август|Ноябрь|Декабрь|Сентябрь|Январь|Февраль|Май|Март), ?\d{4}$")


def az_pieces():
    lines = open("raw/az_lib_ru_senilia_body.txt", encoding="utf-8").read().split("\n")
    out, k, cur, prev_head = [], 0, None, False
    for l in lines:
        was = prev_head; prev_head = was and l.startswith("{*")
        if l in ("Н. Н.", "К ***", "У-А... У-А!", "ЩИ") or (l == l.upper() and re.search(r"[А-ЯA-Z]{3}", l) and len(l) < 80 and not (l in SUB and was) and not l.startswith("{*") and not re.fullmatch(r"[IVX]+", l)):
            cur = {"head": l, "lines": [], "dates": []}; out.append(cur); k += 1; prev_head = True
        elif cur is not None:
            if re.search(r"(Январь|Февраль|Март|Апрель|Май|Июнь|Июль|Август|Сентябрь|Октябрь|Ноябрь|Декабрь|июля),? ?\d{4}$", l) and len(l) < 25:
                cur["dates"].append(l)
            elif l.startswith("{*") or (l.upper() in SUB and was) or l in ("Пушкин", "Гоголь"):
                pass
            else:
                cur["lines"].append(l)
    assert k == 84, [o["head"] for o in out]
    return out


def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("--", " ")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    s = re.sub(r"\.{2,}", "...", s)
    return re.findall(r"\w+|[^\w\s]", s)


if __name__ == "__main__":
    az = az_pieces()
    wk = json.load(open("raw/pieces.json", encoding="utf-8"))
    for a, w in zip(az, wk):
        x = [t for l in a["lines"] for t in norm(l)]
        y = [t for p in w["paragraphs"] if not p.startswith("§ ") for t in norm(p)]
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, y, x, autojunk=False).get_opcodes():
            if tag != "equal":
                print(f'{w["n"]:2} {w["title"][:22]:22} {tag:7} wiki: {" ".join(y[max(0, i1 - 3):i2 + 3])}  ||  az: {" ".join(x[max(0, j1 - 3):j2 + 3])}')
