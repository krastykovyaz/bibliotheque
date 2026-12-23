#!/usr/bin/env python3
"""raw/*.wiki (ru.wikisource) -> source_clean.json and ru_parts/NN.txt (numbered lines, for translating).  Run in this folder."""
import re, json, os

EM = "\u2003"
FILES = [("%02d" % i) for i in range(18)]


def clean_markup(t):
    t = re.sub(r"<ref[^>]*/>", "", t)
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"\{\{№\|\d+\}\}", "", t)
    t = re.sub(r"\{\{ext\|\d+\|(\.+)\}\}", r"\1", t)
    t = re.sub(r"\{\{подст:ударение\}\}", "\u0301", t)
    t = re.sub(r"\{\{Акут\|?([^}]*)\}\}", "\\1\u0301", t)
    t = re.sub(r"\{\{trail\|([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{indent\|\d+\}\}", EM * 2, t)
    t = re.sub(r"\{\{indent\|([^{}]*?)\}\}(\{\{gap\|[^}]*\}\})?", lambda m: EM * max(2, round(len(m[1]) / 2)), t)
    t = re.sub(r"\{\{re\|((?:[^{}])*)\}\}", r"§ \1", t)
    t = re.sub(r"\{\{razr-center\|([^{}]*)\}\}", r"§ \1", t)
    t = re.sub(r"\{\{poem-section\|([^{}]*)\}\}", r"@@\1", t)
    t = re.sub(r"\{\{---[^{}]*\}\}|(<div[^>]*>)?\{\{bar\}\}(</div>)?", "§ ———", t)
    t = re.sub(r"\{\{[Пп]оле слева\|[^|{}]*\|", "", t)
    t = t.replace("''", "").replace("}}", "")
    return t


def body(path):
    raw = open(path, encoding="utf-8").read()
    if path.endswith("4_00.wiki"):
        t = raw.split("{{poemx|Часть четвертая. Пир на весь мир|")[1].split("|1876—1877}}")[0]
    else:
        t = raw.split("<poem>", 1)[1].rsplit("</poem>", 1)[0]
    t = clean_markup(t)
    assert "{{" not in t and "<" not in t, (path, re.findall(r".{0,40}(?:\{\{|<).{0,40}", t)[:5])
    return t


def stanzas(t):
    out, cur = [], []
    def flush():
        if cur:
            out.append("\n".join(cur)); cur.clear()
    for line in t.split("\n") + [""]:
        s = line.strip()
        if not s:
            flush(); continue
        if s.startswith("§ ") or s.startswith("@@"):
            flush(); out.append(s if s.startswith("§ ") else "§ " + s[2:]); continue
        lead = len(line) - len(line.lstrip(" \u2003\u00a0\t"))
        n = line.count(EM, 0, lead)
        ind = EM * n if n else EM * 8 if lead >= 20 else ""
        cur.append(ind + re.sub(r"[ \t]{2,}", " ", s))
    flush()
    while out and out[-1] == "§ ———":
        out.pop()
    return out


parts = {}
NAMES = ["Пролог", "Глава I. Поп", "Глава II. Сельская ярмонка", "Глава III. Пьяная ночь", "Глава IV. Счастливые", "Глава V. Помещик",
         "I. «Петровки. Время жаркое…»", "II. «Помещик наш особенный…»", "III. «Пошли за Власом странники…»",
         "Пролог", "Глава I. До замужества", "Глава II. Песни", "Глава III. Савелий, богатырь святорусский", "Глава IV. Дёмушка",
         "Глава V. Волчица", "Глава VI. Трудный год", "Глава VII. Губернаторша", "Глава VIII. Бабья притча"]
for i, f in enumerate(FILES):
    parts[str(i + 1)] = (NAMES[i], stanzas(body(f"raw/{f}.wiki")))

# part four: cut the whole page at its four numbered sections
cur, name = [], "Вступление"
four = []
for s in stanzas(body("raw/4_00.wiki")):
    m = re.match(r"§ ([1-4])\. (.*)", s)
    if m:
        four.append((name, cur)); name, cur = ["I", "II", "III", "IV"][int(m[1]) - 1] + ". " + m[2], []
    else:
        cur.append(s)
four.append((name, cur))
for k, (name, st) in enumerate(four):
    while st and st[-1] == "§ ———":
        st.pop()
    parts[str(19 + k)] = (name, st)

json.dump([{"part": p, "paragraphs": st, "other_blocks": []} for p, (n, st) in parts.items()], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({p: n for p, (n, st) in parts.items()}, open("names_ru.json", "w", encoding="utf-8"), ensure_ascii=False)
os.makedirs("ru_parts", exist_ok=True)
total = 0
for p, (n, st) in parts.items():
    out, k = [f"# part {p}: {n}"], 0
    for s in st:
        if s.startswith("§ "):
            out.append(s)
        else:
            for l in s.split("\n"):
                k += 1; out.append(f"{k}\t{l}")
        out.append("")
    open(f"ru_parts/{int(p):02d}.txt", "w", encoding="utf-8").write("\n".join(out))
    total += k
    print(p, n, "lines", k, "stanzas", len(st))
print("total", total)
