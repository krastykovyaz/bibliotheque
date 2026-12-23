import json,re,glob
T=json.load(open("raw/T2.json")); en=json.load(open("raw/en_paras.json")); ru=json.load(open("raw/ru_clean.json"))
O={k:[x for x in v] for k,v in T.items()}
diffs=[];caps={};scenes={};unc=[];fixlog=[];bad=[]
W=lambda ps:list("".join(ps).replace(" ",""))
for f in sorted(glob.glob("review/out/g*.json")):
    d=json.load(open(f)); g=f[-8:-5]
    byc={}
    for x in d["par_fixes"]: byc.setdefault(x["chapter"],[]).append(x)
    for c,fx in byc.items():
        new=list(T[c])
        for x in fx: new[x["par"]]=x["en"]
        if W(new)!=W(T[c]): bad.append((g,c,"word sequence changed")); continue
        T[c]=new
    for x in d["en_fixes"]:
        c=x["chapter"]; hits=[i for i,p in enumerate(T[c]) if x["old"] in p]
        if len(hits)!=1: bad.append((g,c,"en_fix not unique/found: "+x["old"],len(hits))); continue
        T[c][hits[0]]=T[c][hits[0]].replace(x["old"],x["new"],1); fixlog.append({"chapter":c,"par":hits[0],"old":x["old"],"new":x["new"],"why":x["why"]})
    diffs+=d["differences"]; caps.update(d["captions"]); scenes.update(d["scenes"]); unc+=[dict(u,group=g) if isinstance(u,dict) else {"note":u,"group":g} for u in d["uncertain"]]
print("PROBLEMS",bad)
# whole-book check vs Townsend: word sequence identical except en_fixes
for c in T:
    a=W(en[c]);b=W(T[c])
    if a!=b and not any(x["chapter"]==c for x in fixlog): print("MISMATCH",c)
    assert len(T[c])==len(ru[c])
print("empty EN paragraphs:",sum(1 for v in T.values() for p in v if not p.strip()))
json.dump(T,open("translation_en.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
json.dump({"differences":diffs,"en_fixes":fixlog,"uncertain":unc},open("review/differences_all.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
json.dump({"captions":caps,"scenes":scenes},open("review/captions_scenes.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(diffs),len(fixlog),len(caps),len(scenes),len(unc))
print(sum(len(" ".join(v).split()) for v in T.values()))
