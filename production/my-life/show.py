import json,sys
en=json.load(open("raw/en_parts.json" if len(sys.argv)<4 else sys.argv[3])); ru=json.load(open("raw/ru_parts.json"))
k=sys.argv[1]; a=[x for x in en if x["part"]==k][0]["paragraphs"]; b=[x for x in ru if x["part"]==k][0]["paragraphs"]
for i in range(max(len(a),len(b))):
    print(i+1, "EN:", (a[i][:int(sys.argv[2])] if i<len(a) else "-"), "\n   RU:", (b[i][:int(sys.argv[2])] if i<len(b) else "-"))
