import urllib.parse, urllib.request, os, time
def R(n):
    v=[(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')];s=''
    for a,b in v:
        while n>=a: s+=b;n-=a
    return s
P={1:12,2:17,3:9}
for p,n in P.items():
    for c in range(1,n+1):
        out=f'raw/ws/{p}.{R(c)}.wiki'
        if os.path.exists(out) and os.path.getsize(out)>200: continue
        t=f'Яма (Куприн)/Часть {R(p)}/Глава {R(c)}'
        u='https://ru.wikisource.org/w/index.php?title='+urllib.parse.quote(t)+'&action=raw'
        for a in range(4):
            try:
                d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'bibliotheque-reader/1.0'}),timeout=40).read();open(out,'wb').write(d);break
            except Exception as e: print('retry',t,e);time.sleep(3)
        time.sleep(0.5)
