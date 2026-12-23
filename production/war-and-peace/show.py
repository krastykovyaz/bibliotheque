import json, sys
t = json.load(open("translation_en.json", encoding="utf-8"))
for k in sys.argv[1:]:
    print("==", k)
    for n, p in enumerate(t[k]): print(f"[{n}]", p)
