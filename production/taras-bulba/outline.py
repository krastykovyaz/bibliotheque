import re,glob,sys
W=r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
cum=0; out=[]
for f in sorted(glob.glob("tr/[0-9][0-9]_*.txt")):
    part=None;n=0
    for line in open(f,encoding="utf-8").read().split("\n"):
        if not line.strip(): continue
        if line.startswith("== "): part=line[3:].strip(); n=0; continue
        n+=1
        body=re.sub(r"\|[A-Z_]+\|"," ",line); w=len(re.findall(W,body))
        out.append((part,n,cum/150,w,re.sub(r"\s+"," ",body).strip()))
        cum+=w
print("total words",cum,"min",cum/150,file=sys.stderr)
lo=float(sys.argv[1]);hi=float(sys.argv[2])
for p,n,c,w,t in out:
    if lo<=c<hi: print(f"{p}.{n} {c:5.1f} {w:3} {t[:int(sys.argv[3])]}")
