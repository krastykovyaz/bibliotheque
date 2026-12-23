import json,re
import sys; sys.path.insert(0,"tools"); from salign import ROM
d=json.load(open("raw/salign.json")); ru=json.load(open("raw/ru_clean.json")); en=json.load(open("raw/en_paras.json"))
T={};S={};flags=[]
for k in range(1,39):
    x=d[str(k)];E,PE,Rr,PR,beads=x["E"],x["PE"],x["R"],x["PR"],x["beads"]
    npar=len(ru[ROM[k-1]]); got=[[] for _ in range(npar)]
    for (i0,j0),(i1,j1) in beads:
        es=E[i0:i1]; rs=list(range(j0,j1))
        if not rs:
            # EN-only sentences: attach to the paragraph of the previous RU sentence
            p=PR[j0-1] if j0>0 else PR[0]; got[p]+=es; flags.append((ROM[k-1],p+1,"English sentence(s) with no Russian counterpart attached here: "+" ".join(es)[:80])); continue
        pars=[]; 
        for j in rs:
            if not pars or pars[-1][0]!=PR[j]: pars.append([PR[j],0])
            pars[-1][1]+=len(Rr[j])
        if len(pars)==1: got[pars[0][0]]+=es; continue
        # split es among pars proportionally, contiguous
        if len(es)<len(pars):
            # give sentences to the largest share first
            order=sorted(range(len(pars)),key=lambda q:-pars[q][1])
            for q,s in zip(sorted(order[:len(es)]),es): got[pars[q][0]].append(s)
            flags.append((ROM[k-1],pars[0][0]+1,"one English sentence spans Russian paragraphs %d-%d"%(pars[0][0]+1,pars[-1][0]+1)))
            continue
        tot=sum(len(s) for s in es); rt=sum(p[1] for p in pars)
        # dp-free greedy: cut where cumulative closest to target, ensure >=1 each
        cum=0;idx=0;cuts=[]
        acc=[0]
        for s in es: acc.append(acc[-1]+len(s))
        prev=0
        for q in range(len(pars)-1):
            target=sum(p[1] for p in pars[:q+1])/rt*tot
            lo=prev+1; hi=len(es)-(len(pars)-1-q)
            best=min(range(lo,hi+1),key=lambda t:abs(acc[t]-target)); cuts.append(best); prev=best
        pieces=[];a=0
        for cut in cuts+[len(es)]: pieces.append(es[a:cut]); a=cut
        for p,pc in zip(pars,pieces): got[p[0]]+=pc
    TT=[];SS=ru[ROM[k-1]]
    for pi in range(npar):
        t=" ".join(got[pi]).strip(); TT.append(t)
        if not t: flags.append((ROM[k-1],pi+1,"EMPTY English: Russian paragraph without an English counterpart: "+SS[pi][:70]))
    T[ROM[k-1]]=TT;S[ROM[k-1]]=SS
json.dump(T,open("raw/T2.json","w"),ensure_ascii=False,indent=1);json.dump(flags,open("raw/flags.json","w"),ensure_ascii=False,indent=1)
print(len(flags)); 
for f in flags: print(f)
print(sum(len(" ".join(v).split()) for v in T.values()))
