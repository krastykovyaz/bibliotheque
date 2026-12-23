#!/usr/bin/env python3
"""raw/ru_main.wiki (ru.wikisource, «Недоросль (Фонвизин)/1952») -> source_clean.json. One paragraph = one speech, one stage direction,
one scene heading ('§ ...') or one line of the cast list. Words and punctuation are not changed: hard-wrapped lines are joined, the
editor's footnotes and their asterisks are left out, speaker names are set in capitals, and bare directions are put in brackets."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PARTS = ["I", "II", "III", "IV", "V"]
WHO = ["Г-жа Простакова", "Простаков", "Митрофан", "Еремеевна", "Правдин", "Стародум", "Софья", "Милон", "Скотинин", "Кутейкин", "Цыфиркин", "Вральман",
       "Тришка", "Слуга", "Камердинер"]
LAB = re.compile(r"^(%s)(?=(?: \([^)]*\)?)?[.:,]? |(?: \()|\.|:|…| *$)" % "|".join(WHO))
SPEECH = re.compile(r"^(%s)((?:,? ?\((?:[^()]|\([^()]*\))*\))?)([.:]|(?<=\))(?=[ …])|(?= \"И уни))\s*(.*)$" % "|".join(WHO), re.S)
# places where the file runs two speeches (or a speech and a direction) into one line
SPLITS = ["Стародум. Тут не самолюбие", "Стародум (читает)…", "Стародум. Граф Честан не", "Кутейкин (насмехаясь). Притча", "Вральман. Чему фы", "Правдин (Цыфиркину). Поди же",
          "Г-жа Простакова. В\nсемь", "Скотинин. Завтре", "Стародум оглядывается на Софью", "Софья (тихо Стародуму и", "Милон отходит, прощаясь", "Все садятся, кроме",
          "Скотинин. Только теперь забавник",
          'Кутейкин "И уни']
# paragraphs that carry on the speech before a stage direction
CONT = ("Мое сердечное желание", "Вот в чем дело, батюшка")

def parse():
    t = open("raw/ru_main.wiki", encoding="utf-8").read().replace("\r", "").split("<pre>")[1].split("</pre>")[0]
    cast, body = t.split("ДЕЙСТВУЮЩИЕ ЛИЦА:")[1].split("\nДЕЙСТВИЕ ПЕРВОЕ\n")
    cast = [l.strip().replace("*", "") for l in cast.split("\n\n* ")[0].split("\n") if l.strip()]
    acts = re.split(r"^ДЕ[ЙИ]СТВИЕ (?:ВТОРОЕ|ТРЕТЬЕ|ЧЕТВЕРТОЕ|ПЯТОЕ)$", body, flags=re.M)
    assert len(acts) == 5, len(acts)
    out = {}
    for p, a in zip(PARTS, acts):
        for s in SPLITS:
            a = re.sub(r"\s+".join(map(re.escape, s.split())), lambda m: "\n\n" + m[0], a)
        ps = []
        for block in re.split(r"\n[ \t]*\n", a):
            lines = [l.strip() for l in block.split("\n") if l.strip()]
            if not lines or re.match(r"^\*|^\.Фенелон", lines[0]):      # the editor's footnotes
                continue
            cur = []
            units = []
            for l in lines:
                head = re.match(r"^ЯВЛЕНИЕ (\S+)$", l)
                if head or (LAB.match(l) and SPEECH.match(l + " ")) or re.match(r"^(%s) \(" % "|".join(WHO), l) or l.startswith('Кутейкин "И уни'):
                    if cur: units.append(cur)
                    cur = []
                if head:
                    units.append(["§ Явление " + (head[1] if head[1] != "ПОСЛЕДНЕЕ" else "последнее")])
                    continue
                cur.append(l)
            if cur: units.append(cur)
            for u in units:
                s = ""
                for l in u:
                    s = l if not s else (s + l if re.search(r"\w-$", s) else s + " " + l)   # по-добру, по-/здорову
                ps.append(re.sub(r"\s+", " ", re.sub(r" ?\*+(?= ,)| \*+$|(?<=\S)\*+", "", s).replace(" ,", ",")).strip())
        out[p] = ps
    return cast, out

def fmt(s):
    """-> (kind, russian name, paragraph as printed)"""
    if s.startswith("§ "): return "H", "", s
    if s.startswith(CONT): return "C", "", s
    m = SPEECH.match(s)
    if m and m[4] and not re.match(r"^(и |отходит|убегает|бежит|очинивает)", m[4]):
        sep = m[3] or ("" if m[2] else ".")
        gap = "" if m[4].startswith("…") else " "
        return "S", m[1], f"{m[1].upper()}{m[2]}{sep}{gap}{m[4]}"
    return "D", "", f"({s})"

def build():
    cast, acts = parse()
    S, K = {}, {}
    for p in PARTS:
        rows = [fmt(s) for s in acts[p]]
        S[p] = [r[2] for r in rows]
        for i in range(1, len(rows)):      # the list of who is on the stage, under a scene heading, stands without brackets, as in the source
            if rows[i - 1][0] == "H" and rows[i][0] == "D":
                S[p][i] = S[p][i][1:-1]
        K[p] = [(r[0], r[1]) for r in rows]
    S["I"][0:0] = ["§ Действующие лица"] + cast
    K["I"][0:0] = [("H", "")] + [("C", "")] * len(cast)
    return S, K

if __name__ == "__main__":
    S, K = build()
    json.dump([{"part": p, "paragraphs": S[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for p in PARTS:
        print(p, len(S[p]), sum(map(len, S[p])))
