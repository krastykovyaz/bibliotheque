import json,glob
s=json.load(open("source_clean.json"))
lines={};part=None
for f in sorted(glob.glob("tr/*.txt")):
    for l in open(f).read().split("\n"):
        if not l.strip(): continue
        if l.startswith("== "): part=l[3:].strip(); lines[part]=[]; continue
        lines[part].append(l)
c=[];size=0;k=1
for x in s:
    q=x["part"]
    for n,p in enumerate(x["paragraphs"],1):
        o=f"[{q}.{n}]\nR: {p}\nE: {lines[q][n-1]}\n"
        c.append(o);size+=len(o.encode())
        if size>24000:
            open(f"_review2/c{k:02d}.txt","w").write("\n".join(c));k+=1;c=[];size=0
if c: open(f"_review2/c{k:02d}.txt","w").write("\n".join(c))
