import json,glob,re
src={}; tr={}
for n in range(1,13):
    src.update(json.load(open(f'mt/in/chunk_{n}.json')))
    for f in sorted(glob.glob(f'mt/out/chunk_{n}_part_*.json')): tr.update(json.load(open(f)))
assert set(src)<=set(tr) and all(str(tr[k]).strip() for k in src), sorted(set(src)-set(tr))[:5]
S=json.load(open('source_clean.json')); S=S['parts'] if isinstance(S,dict) and 'parts' in S else S
it=S.items() if isinstance(S,dict) else [(p['part'],p) for p in S]
T={k:[tr[f'{k}:{i}'].strip() for i in range(len(v['paragraphs'] if isinstance(v,dict) else v))] for k,v in it}
# look-alike Cyrillic letters inside French words
look=str.maketrans('аеорсухАЕОРСХ','aeopcyxAEOPCX')
for k in T:
    T[k]=[re.sub(r"[A-Za-zÀ-ÿ\-]*[а-яА-Я][A-Za-zÀ-ÿ\-]*", lambda m: m.group().translate(look) if re.search('[A-Za-z]',m.group()) else m.group(), p) for p in T[k]]
json.dump(T,open('translation_en.json','w'),ensure_ascii=False,indent=1)
