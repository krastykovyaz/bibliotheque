import json,sys,os
d=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T=json.load(open(os.path.join(d,'source_clean.json')))
for n in map(int,sys.argv[1:]):
    c=T[n-1]; print(f"=== {n} {c['part']} ({len(c['paragraphs'])})")
    for i,p in enumerate(c['paragraphs'],1): print(i, p)
