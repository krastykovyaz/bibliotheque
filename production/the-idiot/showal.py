import json,sys
al=json.load(open('alignment_machine.json',encoding='utf-8')); ru={x['part']:x['paragraphs'] for x in json.load(open('source_clean.json',encoding='utf-8'))}
k=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
for i in range(a,b):
    sp=al[k]['spans'][i]; t=' '.join(al[k]['en_units'][j][0] for j in sp)
    print(f'[{i}] RU({len(ru[k][i])}): {ru[k][i][:150]}\n     EN({len(t)}): {t[:150]}')
