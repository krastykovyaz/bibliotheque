import re, json
out={}
for n in range(1,29):
    t=open("raw/c%02d.wiki"%n,encoding="utf-8").read()
    t=t[t.index("\n}}\n")+4:]
    t=t[:t.index("== Примечания ==")] if "== Примечания ==" in t else t
    t=re.sub(r"\[\[Категория:[^\]]*\]\]","",t)
    t=re.sub(r"<ref[^>]*>.*?</ref>","",t,flags=re.S); t=re.sub(r"<ref[^>]*/>","",t)
    t=re.sub(r"<references\s*/>","",t)
    t=re.sub(r"<!--.*?-->","",t,flags=re.S)
    t=re.sub(r"^==.*==\s*$","",t,flags=re.M)
    t=re.sub(r"</?div[^>]*>","",t)
    for _ in range(4):
        t=re.sub(r"\{\{(?:langi|lang|lang-[a-z]+)\|(?:[a-z]+\|)?([^{}]*)\}\}",r"\1",t)
        t=re.sub(r"\{\{(?:nobr|nowrap|right)\|([^{}]*)\}\}",r"\1",t)
    t=re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]",r"\1",t)
    t=re.sub(r"<br\s*/?>","\n",t); t=re.sub(r"</?i>","",t)
    t=re.sub(r"<[^>]+>","",t)
    t=t.replace("'''","").replace("''","").replace("&nbsp;"," ").replace("\xa0"," ").replace("{{nbhy}}","-").replace("{{***}}","\n\n* * *\n\n")
    left=re.findall(r"\{\{[^}]*\}\}|&[a-z]+;",t)
    if left: print(n,"LEFT",left[:5])
    bl=[re.sub(r"\s*\n\s*"," ",b).strip() for b in re.split(r"\n\s*\n",t)]
    out[n]=[b for b in bl if b]
    print(n,len(out[n]),sum(len(b.split()) for b in out[n]))
json.dump(out,open("ru_paras.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(sum(len(b.split()) for v in out.values() for b in v))
