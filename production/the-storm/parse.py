#!/usr/bin/env python3
"""Parses raw/ru_main.wiki (ru.wikisource) and raw/pg7991.txt (Constance Garnett) into ru_items.json / en_items.json: per act a list of units
{k: 'H' scene heading | 'S' speech | 'D' stage direction, who, text}. Words are not changed; verse lines are joined with ' / '."""
import re, json, os, unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def fix_ru(s):
    s = re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{poemx1\|\|(.*?)\|([^{}|]*)\}\}", lambda m: " / ".join(x.strip() for x in m[1].strip().split("\n") if x.strip()) + (" " + m[2] if m[2] else ""), s, flags=re.S)
    s = re.sub(r"\{\{poemx1\|\|(.*?)\}\}", lambda m: " / ".join(x.strip() for x in m[1].strip().split("\n") if x.strip()), s, flags=re.S)
    s = re.sub(r"\{\{[Рр]емарка\|([^{}]*)\}\}", r"(\1)", s)
    s = re.sub(r"\{\{razr\|([^{}]*)\}\}", r"\1", s, flags=re.I)
    s = s.replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ").replace("\u0301", "")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()

def ru():
    t = open("raw/ru_main.wiki", encoding="utf-8").read()
    t = t.split("== Действие первое ==", 1)
    body = "== Действие первое ==" + t[1].split("</div>")[0]
    body = re.sub(r"\{\{[Rr]azr\|([^{}]*)\}\}", r"\1", body)
    body = re.sub(r"\{\{poemx1.*?\}\}", lambda m: fix_ru(m[0]), body, flags=re.S)
    acts = []
    for line in body.split("\n"):
        line = line.strip()
        if not line: continue
        m = re.match(r"^(=+)\s*(.*?)\s*=+$", line)
        if m:
            if m[2].startswith("Действие"): acts.append([])
            else: acts[-1].append({"k": "H", "who": "", "text": m[2]})
            continue
        m = re.match(r"^\{\{Rem\|(.*)\}\}$", line)
        if m: acts[-1].append({"k": "D", "who": "", "text": fix_ru(m[1])}); continue
        if line.startswith("{{Реплика|Ну, прощай!|"):      # source markup slip: the words stand in the speaker slot
            acts[-1].append({"k": "C", "who": "", "text": "Ну, прощай! (Встает, и все встают.)"}); continue
        m = re.match(r"^\{\{Реплика\|([^|}]*)(?:\|((?:[^{}]|\{\{[^}]*\}\})*?))?\}\}\s*(.*)$", line)
        if m:
            lead = fix_ru(m[2] or "")
            if not m[1]:      # an empty speaker slot: the speech goes on
                acts[-1].append({"k": "C", "who": "", "text": fix_ru(m[3])}); continue
            acts[-1].append({"k": "S", "who": fix_ru(m[1]), "text": (f"({lead}) " if lead else "") + fix_ru(m[3])}); continue
        prev = next(u for u in reversed(acts[-1]) if u["k"] in "SD")
        assert prev["k"] in "SD"
        acts[-1].append({"k": "C", "who": "", "text": fix_ru(line)})
    return acts

def fix_en(s):
    s = re.sub(r"\s*\n\s*", " ", s.strip())
    s = re.sub(r"\[?_\[?|_", "", s) if False else s
    s = s.replace("_", "").replace("--", "—")
    s = re.sub(r"\s*\[([^\[\]]*?)\]?$", r" (\1)", s) if not s.startswith("[") else s
    return re.sub(r"\s+", " ", s).strip()

def en():
    t = open("raw/pg7991.txt", encoding="utf-8").read().replace("\r", "")
    t = t.split("\nDRAMATIS PERSONAE")[1].split("*** END OF THE PROJECT")[0]
    parts = re.split(r"^ACT (?:I|II|III|IV|V)\s*$", t, flags=re.M)
    assert len(parts) == 6, len(parts)
    return parts[1:]

NAMES = ["ONE OF THOSE WHO HAVE COME BACK", "ONE OF THE CROWD", "SEVERAL VOICES", "A WOMAN", "THE MAN", "THE OLD LADY", "OLD LADY", "THE FIRST", "THE SECOND", "FIRST", "SECOND", "THIRD",
         "MME. KABANOVA", "KABANOVA", "KABANOV", "KATERINA", "VARVARA", "KULIGIN", "KUDRIASH", "SHAPKIN", "DIKOY", "BORIS", "FEKLUSHA", "GLASHA", "ANOTHER"]
LAB = re.compile(r"^(%s)(?:\s*\(((?:[^()]|\([^()]*\))*)\))?\s*\.(?![\w])\s*(.*)$" % "|".join(map(re.escape, NAMES)), re.S)

def en_units():
    out = []
    for a in en():
        us = []
        for b in re.split(r"\n\s*\n", a):
            if not b.strip(): continue
            s = re.sub(r"\s*\n\s*", " ", b.strip())
            s = s.replace(" _(", " (_").replace(")._", "_).").replace("VARVARA.(_laughing_).", "VARVARA (_laughing_).")
            if re.match(r"^SCENE [IVX]+\.?$", s): us.append({"k": "H", "who": "", "text": s.rstrip(".")}); continue
            if s.startswith("["): us.append({"k": "D", "who": "", "text": fix_en(s.strip("[]"))}); continue
            m = LAB.match(s)
            if m:
                body = fix_en(m[3])
                if body:
                    us.append({"k": "S", "who": m[1], "text": (f"({fix_en(m[2])}) " if m[2] else "") + body}); continue
                us.append({"k": "D", "who": "", "text": fix_en(s), "lab": 1}); continue
            us.append({"k": "?", "who": "", "text": fix_en(s), "raw": b})
        out.append(us)
    return out

def merge(us, lim_names):
    """continuations join their speech (a direction between them goes inline in brackets); neighbouring directions are joined."""
    out = []
    for u in us:
        if u["k"] == "C":
            i = len(out) - 1
            dirs = []
            while out[i]["k"] == "D": dirs.insert(0, out.pop(i)["text"]); i -= 1
            assert out[i]["k"] == "S", (out[i], u)
            out[i]["text"] += "".join(f" ({d})" for d in dirs) + " " + u["text"]
        elif u["k"] == "D" and out and out[-1]["k"] == "D":
            out[-1]["text"] = out[-1]["text"].rstrip() + " " + u["text"]
        else:
            out.append(dict(u))
    return out

EN_D = re.compile(r"^(The [Ss]ame|KUDRIASH and|KULIGIN, |MADAME KABANOVA, |KATERINA and|A public garden|A room|Enter|KABANOV and KATERINA|MME\. KABANOVA, |MME\. KABANOVA and|GLASHA, BORIS|The Street|BORIS, KULIGIN|The scene changes|A hollow dell|\(Kudriash|KUDRIASH and BORIS|KUDRIASH, VARVARA|In the foreground|\(Several|VARVARA and|Scene same|KATERINA alone|End of Project)")
KEY = {"Кабанова": "kab", "Кабанов": "tih", "Катерина": "kat", "Варвара": "var", "Кулигин": "kul", "Кулагин": "kul", "Кудряш": "kud", "Шапкин": "sha", "Дикой": "dik", "Борис": "bor", "Феклуша": "fek", "Глаша": "gla",
       "Барыня": "old", "Первый": "p1", "Второй": "p2", "Другой": "p2", "Третий": "p3", "Женщина": "wom", "Несколько голосов": "sev", "Один из народа": "crowd", "Один из возвратившихся": "ret", "Один": "crowd",
       "MME. KABANOVA": "kab", "KABANOVA": "kab", "KABANOV": "tih", "KATERINA": "kat", "VARVARA": "var", "KULIGIN": "kul", "KUDRIASH": "kud", "SHAPKIN": "sha", "DIKOY": "dik", "BORIS": "bor", "FEKLUSHA": "fek",
       "GLASHA": "gla", "OLD LADY": "old", "THE OLD LADY": "old", "FIRST": "p1", "THE FIRST": "p1", "SECOND": "p2", "THE SECOND": "p2", "A SECOND": "p2", "A THIRD": "p3", "THIRD": "p3", "ANOTHER": "p2",
       "A WOMAN": "wom", "SEVERAL VOICES": "sev", "ONE OF THE CROWD": "crowd", "ONE OF THOSE WHO HAVE COME BACK": "ret", "THE MAN": "crowd"}

def en_final():
    out = []
    for a in en_units():
        us = []
        for u in a:
            if u["k"] == "?":
                t = u["text"]
                if t.startswith("End of Project"): continue
                m = re.match(r"^(A SECOND|A THIRD|KULIGIN)\.? (.*)$", t)
                if m and not m[2].startswith(","): u = {"k": "S", "who": m[1], "text": m[2]}
                elif t.startswith("You make a boast of loving"): u = {"k": "S", "who": "MME. KABANOVA", "text": t}   # the label is missing in the Gutenberg file
                elif EN_D.match(t): u = {"k": "D", "who": "", "text": t}
                elif us[-1]["k"] == "D" and us[-1].get("lab") and re.match(r"^(KUDRIASH|VARVARA)", us[-1]["text"]):
                    d = us.pop()
                    m = re.match(r"^(\w+) \((.*)\)\.?$", d["text"])
                    u = {"k": "S", "who": m[1], "text": f"({m[2]}) {t}"}
                else: u = {"k": "C", "who": "", "text": t}
            us.append(u)
        out.append(merge(us, 0))
    return out

def ru_final():
    return [merge(a, 0) for a in ru()]

def keys(a):
    return [KEY[u["who"]] if u["k"] == "S" else u["k"] for u in a]
