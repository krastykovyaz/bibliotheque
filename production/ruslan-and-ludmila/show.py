import json,sys
c=json.load(open("chunks.json",encoding="utf-8"))
p=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
for i,x in enumerate(c[p]):
    if a<=i<=b: print(f"[{i}] "+x["text"].replace("\n"," / "))
