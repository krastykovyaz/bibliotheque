import json, re
secs = json.load(open("blocks.json", encoding="utf-8"))
PARTS = {"Посвящение": "I", "Песнь первая": "I", "Песнь вторая": "II", "Песнь третия": "III", "Песнь четвертая": "IV", "Песнь пятая": "V", "Песнь шестая": "VI", "Эпилог": "VI"}
out = {}
END = re.compile(r"[.!?…:]['»”]?$|[.!?…][»”]?\s*$")
for name, bl in secs:
    p = PARTS[name]; lst = out.setdefault(p, [])
    for b in bl:
        lines = b.split("\n"); cur = []
        for i, l in enumerate(lines):
            cur.append(l)
            last = i == len(lines) - 1
            if last or (len(cur) >= 8 and re.search(r"[.!?…]['»”]?$", l) and len(lines) - i - 1 >= 3) or len(cur) >= 14 and re.search(r"[.!?…;:]['»”]?$", l):
                lst.append({"sec": name, "text": "\n".join(cur)}); cur = []
n = 0
for p, lst in out.items():
    for c in lst: n += 1; c["gid"] = n
    print(p, len(lst), sum(len(c["text"].split()) for c in lst))
json.dump(out, open("chunks.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
