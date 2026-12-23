import re, json, html, difflib
def body(fn,a,bk):
    t=open(fn,encoding="utf-8").read()
    i=t.index(a); j=t.index(bk) if bk else None
    return t[i:j] if j else t[i:]
b=body("raw/azbyka.html",'id="ch_0_1_1"','id="ch_0_1_1"')
b=open("raw/azbyka.html",encoding="utf-8").read(); b=b[b.index('id="ch_0_1_1"'):]
b=b[:b.index("Поделиться")]
t2=open("raw/azbyka2.html",encoding="utf-8").read(); t2=t2[t2.index('id="ch_0_2_1"'):]
t2=t2[:t2.index("Поделиться")]
b=b+" "+t2
b=re.sub(r"<h3[^>]*>.*?</h3>"," ",b,flags=re.S)
b=re.sub(r"<h2[^>]*>.*?</h2>"," ",b,flags=re.S)
b=re.sub(r"<[^>]+>"," ",b); b=html.unescape(b).replace("\xa0"," ")
def norm(s):
    s=s.replace("--","—").replace("«","").replace("»","").replace('"',"").replace("„","").replace("“","").replace("”","").replace("ё","е").replace("Ё","Е").replace("’","'")
    s=s.replace("—"," ").replace("…","...")
    return s
def words(s): return re.findall(r"[\w'*-]+|[.,;:!?]",norm(s))
A=words(b)
ws=json.load(open("raw/ws_paras.json"))
W=[]
for k,v in ws.items():
    for p in v: W.extend(words(p.replace(" / "," ").replace(" // "," ")))
print(len(A),len(W))
sm=difflib.SequenceMatcher(None,A,W,autojunk=False)
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!="equal":
        n+=1
        print(tag,"AZBYKA:",' '.join(A[max(0,i1-4):i2+4])[:150],"|| WS:",' '.join(W[max(0,j1-4):j2+4])[:150])
print(n)
