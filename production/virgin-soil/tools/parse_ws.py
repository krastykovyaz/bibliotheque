import re, json
ROM=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII","XXIX","XXX","XXXI","XXXII","XXXIII","XXXIV","XXXV","XXXVI","XXXVII","XXXVIII"]
out={}; epi=None
for n in range(1,39):
    t=open("raw/ws/c%02d.wiki"%n,encoding="utf-8").read()
    t=t[t.index("\n}}\n")+4:]
    t=re.sub(r"\[\[Категория:[^\]]*\]\]","",t)
    t=re.sub(r"<ref[^>]*>.*?</ref>","",t,flags=re.S); t=re.sub(r"<ref[^>]*/>","",t)
    t=re.sub(r"<references\s*/>","",t)
    t=re.sub(r"<!--.*?-->","",t,flags=re.S)
    m=re.search(r"\{\{Эпиграф2\|(.*?)\|(.*?)\}\}",t)
    if m: epi=(m.group(1),m.group(2))
    t=re.sub(r"\{\{Эпиграф2\|.*?\}\}","",t)
    t=re.sub(r"^==.*==\s*$","",t,flags=re.M)
    t=re.sub(r"<poem>(.*?)</poem>",lambda m:re.sub(r"\n\s*\n"," // ",m.group(1).strip()).replace("\n"," / "),t,flags=re.S)
    t=re.sub(r"</?div[^>]*>","",t)
    t=re.sub(r"\{\{indent\|\d+\|(.*?)\}\}",r"\1",t); t=re.sub(r"\{\{right\|(.*?)\}\}",r"\1",t)
    t=re.sub(r"<sup>(.*?)</sup>",r"\1",t)
    t=re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]",r"\1",t)
    t=re.sub(r"<br\s*/?>","\n",t); t=re.sub(r"</?i>","",t)
    t=re.sub(r"<[^>]+>","",t)
    t=t.replace("'''","").replace("''","").replace("&nbsp;"," ").replace("\xa0"," ")
    left=re.findall(r"\{\{[^}]*\}\}|&[a-z]+;",t)
    if left: print(n,"LEFT",left[:5])
    bl=[re.sub(r"\s*\n\s*"," ",b).strip() for b in re.split(r"\n\s*\n",t)]
    out[ROM[n-1]]=[b for b in bl if b]
json.dump(out,open("raw/ws_paras.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(epi)
for k,v in out.items(): print(k,len(v),sum(len(b.split()) for b in v),"|",len(json.load(open("raw/en_paras.json"))[k]))
print(sum(len(b.split()) for v in out.values() for b in v))
