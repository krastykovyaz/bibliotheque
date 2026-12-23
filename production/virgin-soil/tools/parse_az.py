import re, json, html
t=open("raw/az_nov.utf8.html",encoding="utf-8").read().replace("\r","")
b=t[t.index("<!--Section Begins-->"):t.index("<!--Section Ends-->")]
# tokens: <dd>... paragraph lines, <p >ROMAN</p>
toks=[]
for m in re.finditer(r'<dd>&nbsp;&nbsp;(.*?)\n(?=<dd>|<div|<!--|\Z)|<p >\s*(.*?)\s*</p>',b,flags=re.S):
    if m.group(1) is not None: toks.append(("p",m.group(1)))
    else: toks.append(("h",m.group(2)))
chs={};cur=None;rom=re.compile(r"^[IVXL]+$");log=[]
for k,v in toks:
    v=re.sub(r"<[^>]+>","",v); v=html.unescape(v).replace("\xa0"," ").strip()
    v=re.sub(r"\s*\n\s*"," ",v)
    if not v: continue
    if k=="h":
        if rom.match(v): cur=v; chs[cur]=[]
        else: log.append(v)
        continue
    if cur is None:
        if v=="I" : pass
        log.append(("pre",v[:60])); continue
    chs[cur].append(v)
print(log[:20]); print(len(chs))
json.dump(chs,open("raw/az_paras.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for k,v in chs.items(): print(k,len(v),sum(len(p.split()) for p in v))
print(sum(len(p.split()) for v in chs.values() for p in v))
