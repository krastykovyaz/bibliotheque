import re, json
L=open("raw/en_body.txt",encoding="utf-8").read().split("\n")
rom=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII","XXIX","XXX","XXXI","XXXII","XXXIII","XXXIV","XXXV","XXXVI","XXXVII","XXXVIII"]
chs={};cur=-1;buf=[]
for l in L:
    if cur<37 and l==rom[cur+1]:
        if cur>=0: chs[cur]=buf
        cur+=1; buf=[]; continue
    buf.append(l)
chs[cur]=buf
out={}
for k,b in chs.items():
    t="\n".join(b)
    ps=[re.sub(r"\s*\n\s*"," ",p).strip() for p in re.split(r"\n\s*\n",t)]
    ps=[re.sub(r"_([^_]+)_",r"\1",p) for p in ps if p]
    out[rom[k]]=ps
json.dump(out,open("raw/en_paras.json","w"),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k,len(v),sum(len(p.split()) for p in v))
print(sum(len(p.split()) for v in out.values() for p in v))
