import re,json,glob,difflib
lib=json.load(open("lib.json"))[1:]
def wsclean(raw):
    raw=re.sub(r"\{\{Отексте.*?\n\}\}","",raw,flags=re.S)
    raw=re.sub(r"<ref>.*?</ref>","",raw,flags=re.S)
    raw=re.sub(r"\[\[Категория:[^\]]*\]\]","",raw)
    raw=re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]",r"\1",raw)
    raw=re.sub(r"</?div[^>]*>","",raw); raw=re.sub(r"\{\{poemx1\|(.*?)\}\}",r"\1",raw); raw=raw.replace("&nbsp;"," ").replace("''","")
    return [re.sub(r"\s+"," ",p).strip() for p in raw.split("\n") if p.strip()]
ws=[wsclean(open(f).read()) for f in sorted(glob.glob("ws_*.wiki"))]
def norm(s):
    s=s.replace("«",'"').replace("»",'"').replace("ё","е").replace("Ё","Е").replace("--","—").replace("–","—").replace("−","—")
    s=re.sub(r"\s*—\s*"," — ",s); s=s.replace("…","...")
    s=re.sub(r"\s+"," ",s).strip()
    s=s.replace(" * * *","").replace("* * *","")
    return s
for i,((t,l),w) in enumerate(zip(lib,ws),1):
    print(i,len(l),len(w))
    if len(l)!=len(w):
        print(" paragraph count differs")
    for n,(a,b) in enumerate(zip(l,w),1):
        if norm(a)!=norm(b):
            sm=difflib.SequenceMatcher(None,norm(a),norm(b))
            for op,i1,i2,j1,j2 in sm.get_opcodes():
                if op!="equal": print("  ",i,n,op,repr(norm(a)[max(0,i1-25):i2+25]),"|",repr(norm(b)[max(0,j1-25):j2+25]))
