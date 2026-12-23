#!/usr/bin/env python3
"""The Lower Depths: parses the Russian wiki text (raw/ru_is.wiki) and Covan's English (raw/gut.txt) into units per act.
unit = {"k": "N" (stage direction) | "S" (speech) | "C" (continuation of the previous speaker after a direction), "sp": speaker key, "text": ..., "dirs": [inline directions]}
Writes raw/ru_units.json and raw/en_units.json."""
import json, re, collections

ACTS = ["I", "II", "III", "IV"]
# ---------------------------------------------------------------- Russian
def ru_clean(s):
    s = s.replace("&nbsp;", " ").replace("\u00a0", " ").replace("<br />", " ").replace("<br/>", " ")
    s = re.sub(r"'{2,}", "", s)
    return re.sub(r"\s+", " ", s).strip()

RU_SP = {"Барон": "BARON", "Квашня": "KVASHNYA", "Бубнов": "BUBNOFF", "Клещ": "KLESHTCH", "Настя": "NASTYA", "Анна": "ANNA", "Сатин": "SATINE", "Актёр": "ACTOR",
         "Костылёв": "KOSTILYOFF", "Василиса": "VASSILISA", "Наташа": "NATASHA", "Медведев": "MIEDVIEDIEFF", "Пепел": "PEPEL", "Лука": "LUKA", "Алёшка": "ALYOSHKA",
         "Кривой Зоб": "ZOB", "Татарин": "TARTAR"}

def parse_ru():
    t = open("raw/ru_is.wiki", encoding="utf-8").read()
    acts = re.split(r"^== Акт [а-яё]+ ==\s*$", t, flags=re.M)[1:]
    assert len(acts) == 4
    out = []
    for a in acts:
        units = []
        for p in re.split(r"\n\s*\n", a.strip()):
            p = p.strip()
            if not p or p.startswith("{{TOC") : continue
            if p.startswith("{|"):
                body = " ".join(l[1:].strip() for l in p.splitlines() if l.startswith("|") and not l.startswith("|}") and not l.startswith("|-"))
                units.append({"k": "C", "text": ru_clean(body), "dirs": []})
                continue
            if p.startswith(":"):
                d = ru_clean(p.lstrip(":").strip())
                if d.startswith("(") and d.endswith(")") and d.count("(") == 1:      # ": ''(В два голоса.)''": the brackets belong to the markup, the display adds its own
                    d = d[1:-1].strip()
                if d.startswith("Занавес") or re.fullmatch(r"1902", d): continue
                units.append({"k": "N", "text": d, "dirs": []})
                continue
            m = re.match(r"^(?:\{\{razr\|([^}]+)\}\}(?: и \{\{razr\|([^}]+)\}\})?|(Настя)(?= \(''))(.*)$", p, re.S)
            if m:
                sp = m.group(1) or m.group(3); sp2 = m.group(2); rest = m.group(4).strip()
                dirs = []
                def take(mm):
                    dirs.append(ru_clean(mm.group(1)).strip("() ")); return "(" + dirs[-1] + ") "
                rest = re.sub(r"\(\s*'{2,}([^)]*?)'{2,}\s*\)", take, rest)
                rest = ru_clean(rest)
                rest = re.sub(r"^((?:\([^)]*\)\s*)*)[.,]\s*", r"\1", rest)   # the dot after the name (or after the leading direction)
                units.append({"k": "S", "sp": "JOINT" if sp2 else RU_SP[sp], "label": (sp + " и " + sp2).upper() if sp2 else sp.upper(), "sp2": RU_SP[sp2] if sp2 else None, "text": rest, "dirs": dirs})
                continue
            m = re.match(r"^\(\s*'{2,}([^)]*?)'{2,}\s*\)\s*(.*)$", p, re.S)
            if m:
                units.append({"k": "C", "text": "(" + ru_clean(m.group(1)).strip("() ") + ") " + ru_clean(m.group(2)), "dirs": []}); continue
            units.append({"k": "C", "text": ru_clean(p), "dirs": []})
        out.append(units)
    return out

# ---------------------------------------------------------------- English
EN_SP = {"THE BARON": "BARON", "KVASHNYA": "KVASHNYA", "BUBNOFF": "BUBNOFF", "KLESHTCH": "KLESHTCH", "NASTYA": "NASTYA", "ANNA": "ANNA", "SATINE": "SATINE", "THE ACTOR": "ACTOR",
         "KOSTILYOFF": "KOSTILYOFF", "VASSILISA": "VASSILISA", "NATASHA": "NATASHA", "MIEDVIEDIEFF": "MIEDVIEDIEFF", "PEPEL": "PEPEL", "LUKA": "LUKA", "ALYOSHKA": "ALYOSHKA",
         "KRIVOY ZOB": "ZOB", "BOTH": "JOINT", "ZOB": "ZOB", "THE TARTAR": "TARTAR", "TARTAR": "TARTAR"}

def en_inline(t):
    t = re.sub(r"\[_(.*?)_\]", lambda m: "(" + m.group(1).strip() + ")", t)
    return re.sub(r"\s+", " ", t.replace('\u201c', '"')).strip().lstrip().strip()

def parse_en():
    t = open("raw/gut.txt", encoding="utf-8").read()
    s = t.index("ACT ONE.\n\n_A cellar"); e = t.index("*** END")
    body = t[s:t.index("Transcriber's Note")]
    parts = re.split(r"^ACT (?:ONE|TWO|THREE|FOUR)\.\s*$", body, flags=re.M)[1:]
    assert len(parts) == 4
    out = []
    names = sorted(EN_SP, key=len, reverse=True)
    pat = re.compile(r"^(" + "|".join(re.escape(n) for n in names) + r")(?=[\.\s\[])")
    for a in parts:
        units = []
        for p in re.split(r"\n\s*\n", a.strip()):
            p = re.sub(r"\s*\n\s*", " ", p.strip())
            if not p or p.startswith("[Portrait"): continue
            if p == "CURTAIN.": continue
            if p.startswith("_") and p.endswith("_"):
                units.append({"k": "N", "text": p.strip("_").strip(), "dirs": []}); continue
            if p.startswith("[_") and p.endswith("_]") and p.count("[_") == 1:
                units.append({"k": "N", "text": p[2:-2].strip(), "dirs": []}); continue
            m = pat.match(p)
            if m:
                rest = p[m.end():]
                rest = re.sub(r"^\s*\.", "", rest).strip() if rest.lstrip().startswith(".") else rest.strip()
                sp = EN_SP[m.group(1)]; label = m.group(1)
                mj = re.match(r"^AND BUBNOFF\s*(.*)$", rest)
                if mj: sp, label, rest = "JOINT", "ZOB AND BUBNOFF", mj.group(1)
                if label == "BOTH":     # "BOTH (together)" + the verse: the Russian has "(В два голоса.)" and the verse as a continuation of the previous speaker
                    units.append({"k": "N", "text": "Together", "dirs": []}); continue
                units.append({"k": "S", "sp": sp, "label": label, "sp2": None, "text": en_inline(rest), "dirs": []})
                continue
            units.append({"k": "C", "text": en_inline(p), "dirs": []})
        out.append(units)
    return out

if __name__ == "__main__":
    ru, en = parse_ru(), parse_en()
    json.dump(ru, open("raw/ru_units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(en, open("raw/en_units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, (r, e) in enumerate(zip(ru, en)):
        print("act", i + 1, "ru", len(r), collections.Counter(u["k"] for u in r), "en", len(e), collections.Counter(u["k"] for u in e))
