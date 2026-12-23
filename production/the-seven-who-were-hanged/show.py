import json,sys
s=json.load(open("source_clean.json"))
for k in sys.argv[1:]:
    x=s[int(k)-1]; print("== ",x["part"])
    for n,p in enumerate(x["paragraphs"],1): print(n,p)
