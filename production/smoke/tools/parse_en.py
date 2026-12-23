import re, json
L=open("en.txt",encoding="utf-8").read().split("\n")
end=next(i for i,l in enumerate(L) if l.startswith("THE END"))
rom=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII"]
chs={};cur=0;buf=[]
for l in L[279:end]:
    if cur<28 and l==rom[cur]:
        if cur: chs[cur]=buf
        cur+=1; buf=[]; continue
    buf.append(l)
chs[cur]=buf
out={}; foot={}
for k,b in chs.items():
    t="\n".join(b)
    t=re.sub(r"\[Illustration[^\]]*\]","",t)
    fn=re.findall(r"^  Footnote (\d+): (.*?)(?=\n\n)",t,flags=re.S|re.M)
    foot[k]=[(a,re.sub(r"\s+"," ",c)) for a,c in fn]
    t=re.sub(r"^  Footnote \d+: .*?(?=\n\n)","",t,flags=re.S|re.M)
    t=re.sub(r"\[\d+\]","",t)
    ps=[re.sub(r"\s*\n\s*"," ",p).strip() for p in re.split(r"\n\s*\n",t)]
    ps=[re.sub(r"_([^_]+)_",r"\1",p) for p in ps if p]
    out[k]=ps
ru=json.load(open("ru_paras.json"))
for k in range(1,29): print(k,len(out[k]),len(ru[str(k)]),sum(len(p.split()) for p in out[k]),sum(len(p.split()) for p in ru[str(k)]))
json.dump(out,open("en_paras.json","w"),ensure_ascii=False,indent=1); json.dump(foot,open("en_foot.json","w"),ensure_ascii=False,indent=1)
print(sum(sum(len(p.split()) for p in v) for v in out.values()))
