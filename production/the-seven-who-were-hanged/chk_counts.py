import json,glob
s={x["part"]:len(x["paragraphs"]) for x in json.load(open("source_clean.json"))}
c={};cur=None
for f in sorted(glob.glob("tr/*.txt")):
    for l in open(f,encoding="utf-8"):
        l=l.rstrip("\n")
        if not l.strip() or l.startswith("@"): continue
        if l.startswith("== "): cur=l[3:].strip(); c[cur]=0; continue
        c[cur]+=1
for k in c: print(k,c[k],s[k],"OK" if c[k]==s[k] else "MISMATCH")
