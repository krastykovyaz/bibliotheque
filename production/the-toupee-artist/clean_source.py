#!/usr/bin/env python3
"""raw/wikisource.wiki -> source_clean.json. The words are not edited: wiki markup and the editors' notes are removed; Leskov's own footnote is kept
as a "* " paragraph after the paragraph it belongs to; headings and epigraphs are "§ " lines, the two verse lines are paragraphs of their own."""
import re,json,html
w=open('raw/wikisource.wiki',encoding='utf-8').read()
b=w[w.index('== Тупейный художник =='):w.index('{{---|6em')]
note=re.search(r'\{\{ref\+\|group=\*\|',b)
# extract balanced template
i=note.start(); d=0; j=i
while j<len(b):
    if b.startswith('{{',j): d+=1; j+=2; continue
    if b.startswith('}}',j):
        d-=1; j+=2
        if d==0: break
        continue
    j+=1
foot=b[note.end():j-2]; b=b[:i]+'*'+b[j:]
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s); s=re.sub(r'<ref[^>]*>.*?</ref>','',s,flags=re.S)
    s=s.replace('&nbsp;','\xa0')
    return s
b=clean(b); foot=clean(foot)
b=re.sub(r"\{\{эпиграф2\|(.*?)\n?\|(.*?)\|\}\}",r"§ \1\n§ \2",b,flags=re.S)
b=re.sub(r"\{\{poemx1\|\|\n(.*?)\n\|\}\}",lambda m:"\n".join(l for l in m.group(1).split("\n")),b,flags=re.S)
parts=[];cur=None; pre=[]
for l in b.split('\n'):
    l=l.strip()
    if not l or l.startswith('== '): continue
    m=re.fullmatch(r"<div style=\"text-align: center;\">'''(\d+)'''</div>",l)
    if m: cur=[]; parts.append(cur); continue
    l=re.sub(r'<div style="text-align: center;">(.*)</div>',r'§ \1',l)
    l=l.replace("''","")
    if cur is None: pre.append(l if l.startswith('§') else '§ '+l); continue
    cur.append(l)
    if '*' in l and foot:
        cur.append('* '+foot.replace("''",'').strip()); foot=None
parts[0][:0]=pre
for p in parts:
    for x in p: assert not re.search(r'[\[\]{}<>]|&\w+;',x), x
R=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI']
json.dump([{"part":R[i],"paragraphs":p} for i,p in enumerate(parts)],open('source_clean.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print([(R[i],len(p)) for i,p in enumerate(parts)])
