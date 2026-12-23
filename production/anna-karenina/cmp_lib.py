import re, json, html, difflib
t=open('raw/lib_0080.html',encoding='cp1251',errors='replace').read()
i=t.index('ЧАСТЬ ПЕРВАЯ'); t=t[i-200:]
toks=re.split(r'<h4><div align="center" >\s*<p >\s*<b>([^<]+)</b>',t)
if len(toks)<10: toks=re.split(r'<h4>(?:<div[^>]*>)?\s*(?:<p[^>]*>)?\s*<b>([^<]+)</b>',t)
cur=0; chs={}
P={'часть первая':1,'часть вторая':2,'часть третья':3,'часть четвертая':4,'часть пятая':5,'часть шестая':6,'часть седьмая':7,'часть восьмая':8}
for key,body in zip(toks[1::2],toks[2::2]):
    key=key.strip().replace('\xa0',' ')
    if key.lower() in P: cur=P[key.lower()]; continue
    if not re.fullmatch(r'[IVXL]+',key): print('skip key',key[:40]); continue
    body=re.sub(r'<[^>]+>',' ',body); body=html.unescape(body).replace('\xa0',' ')
    chs[f'{cur}.{key}']=body
json.dump(chs,open('raw/lib_chapters.json','w'),ensure_ascii=False)
src={x['part']:' '.join(x['paragraphs']) for x in json.load(open('source_clean.json'))}
norm=lambda s: re.findall(r"\w+",s.lower().replace("'","").replace('ё','е').replace('\u0301',''))
print(len(chs), 'missing',set(src)-set(chs), 'extra', set(chs)-set(src))
out=[]
for k in src:
    if k=='5.XX': continue
    a=norm(src[k]+(' '+src['5.XX'] if k=='5.XIX' else '')); b=norm(chs.get(k,''))
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': out.append((k,op,' '.join(a[max(0,i1-3):i2+3]),' '.join(b[max(0,j1-3):j2+3])))
json.dump(out,open('raw/cmp_lib_diffs.json','w'),ensure_ascii=False,indent=0)
print(len(out))
