import json,sys,re,glob
src={x["part"]:x["paragraphs"] for x in json.load(open("source_clean.json"))}
keys=[a.split(":") for a in sys.argv[1:]]
lines={}
part=None
for f in sorted(glob.glob("tr/0*_*.txt")):
    for l in open(f,encoding="utf-8").read().split("\n"):
        if l.startswith("== "): part=l[3:].strip(); lines[part]=[]; continue
        if l.strip(): lines[part].append(l)
for p,n in keys:
    n=int(n); print("=====",p,n); print("RU:",src[p][n-1]); print("EN:",lines[p][n-1])
