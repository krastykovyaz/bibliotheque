import json, re, math
en=json.load(open("en_paras.json")); ru=json.load(open("ru_clean.json"))
ROM=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII"]
def split_s(p):
    parts=re.split(r"(?<=[.!?…])([’”»'\)]*)\s+(?=[‘“A-ZА-ЯЁ«—\"(])",p)
    out=[];cur=parts[0]
    for i in range(1,len(parts),2):
        out.append(cur+parts[i]); cur=parts[i+1]
    out.append(cur); return [s.strip() for s in out if s.strip()]
def flat(paras):
    S=[];P=[]
    for pi,p in enumerate(paras):
        for s in split_s(p): S.append(s);P.append(pi)
    return S,P
R=1.17  # en chars / ru chars
def c(a,b):
    if a==0 and b==0: return 0
    if a==0 or b==0: return 5.0
    return (math.log(a/(b*R)))**2*6
MV=[(1,1,0),(1,2,0.6),(2,1,0.6),(2,2,1.0),(1,0,3.0),(0,1,3.0),(3,1,1.5),(1,3,1.5),(3,2,1.6),(2,3,1.6)]
def sal(E,Rr):
    n,m=len(E),len(Rr);le=[len(x) for x in E];lr=[len(x) for x in Rr]
    ce=[0];cr=[0]
    for x in le: ce.append(ce[-1]+x)
    for x in lr: cr.append(cr[-1]+x)
    INF=1e18;D={(0,0):0};B={}
    # band DP
    W=40
    for i in range(n+1):
        for j in range(max(0,int(i*m/max(n,1))-W),min(m,int(i*m/max(n,1))+W)+1):
            if (i,j) not in D: continue
            d0=D[(i,j)]
            for a,b,pen in MV:
                ni,nj=i+a,j+b
                if ni>n or nj>m: continue
                v=d0+pen+c(ce[ni]-ce[i],cr[nj]-cr[j])
                if v<D.get((ni,nj),INF): D[(ni,nj)]=v;B[(ni,nj)]=(i,j)
    p=[];s=(n,m)
    while s!=(0,0): q=B[s];p.append((q,s));s=q
    return p[::-1]
if __name__=="__main__":
    res={}
    for k in range(1,29):
        E,PE=flat(en[str(k)]);Rr,PR=flat(ru[str(k)])
        beads=sal(E,Rr)
        res[k]={"E":E,"PE":PE,"R":Rr,"PR":PR,"beads":beads}
        odd=[b for b in beads if (b[1][0]-b[0][0],b[1][1]-b[0][1])not in [(1,1)]]
        bad=[]
        for (i0,j0),(i1,j1) in beads:
            a=sum(len(x) for x in E[i0:i1]);b=sum(len(x) for x in Rr[j0:j1])
            if a==0 or b==0 or not(.75<a/(b*R)<1.35) : bad.append((i0,j0))
        print(k,len(E),len(Rr),len(beads),"odd",len(odd),"bad",len(bad))
    json.dump(res,open("salign.json","w"),ensure_ascii=False)
