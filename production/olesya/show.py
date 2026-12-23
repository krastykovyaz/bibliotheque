import json,sys
S=json.load(open("segs_ru.json",encoding="utf-8")); g=0
want=sys.argv[1].split(",")
for r in S:
    if r["part"] in want:
        print("=== PART",r["part"])
        for i,p in enumerate(r["paragraphs"],1): print(f"[{r['part']}.{i}] {p}")
