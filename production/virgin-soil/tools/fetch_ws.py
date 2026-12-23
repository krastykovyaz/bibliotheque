import urllib.request, urllib.parse, time, os, sys
def get(t):
    url="https://ru.wikisource.org/w/index.php?title="+urllib.parse.quote(t.replace(" ","_"))+"&action=raw"
    req=urllib.request.Request(url,headers={"User-Agent":"bibliotheque-book-pipeline/1.0 (public-domain reading editions)"})
    return urllib.request.urlopen(req,timeout=60).read().decode("utf-8")
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","raw","ws"))
for n in ["main"]+list(range(1,39)):
    fn="c%s.wiki"%(n if n=="main" else "%02d"%n)
    if os.path.exists(fn) and os.path.getsize(fn)>200: continue
    title="Новь (Тургенев)" if n=="main" else "Новь (Тургенев)/Глава %d"%n
    for a in range(8):
        try:
            s=get(title); open(fn,"w",encoding="utf-8").write(s); print(fn,len(s)); break
        except Exception as e:
            print(fn,"err",e); time.sleep(20*(a+1))
    time.sleep(3)
