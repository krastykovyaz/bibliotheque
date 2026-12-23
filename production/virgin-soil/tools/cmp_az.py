import re, json, html, difflib
t=open("raw/az_nov.utf8.html",encoding="utf-8").read().replace("\r","")
b=t[t.index("<!--Section Begins-->"):t.index("<!--Section Ends-->")]
b=re.sub(r"<p >\s*.{1,12}\s*</p>"," ",b,flags=re.S)   # chapter markers
b=re.sub(r"<[^>]+>"," ",b); b=html.unescape(b).replace("\xa0"," ")
def norm(s):
    s=s.replace("--","—").replace("«","").replace("»","").replace('"',"").replace("„","").replace("“","").replace("”","").replace("ё","е").replace("Ё","Е")
    s=s.replace("—"," ").replace("…","...").replace("<"," ").replace(">"," ")
    return s
def words(s): return re.findall(r"[\w'’*-]+|[.,;:!?…]",norm(s))
A=words(b)
ws=json.load(open("raw/ws_paras.json"))
W=[]
for k,v in ws.items():
    for p in v: W.extend(words(p))
# drop az header words
print(len(A),len(W))
import itertools
sm=difflib.SequenceMatcher(None,A,W,autojunk=False)
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!="equal":
        n+=1
        print(tag,"AZ:",' '.join(A[max(0,i1-4):i2+4])[:150],"|| WS:",' '.join(W[max(0,j1-4):j2+4])[:150])
print(n)
