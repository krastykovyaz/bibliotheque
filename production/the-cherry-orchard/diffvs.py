import json,difflib
e=json.load(open("The_Cherry_Orchard_voice_script.json"));r=json.load(open("The_Cherry_Orchard_voice_script_ru.json"))
a=[(x["speaker"],x["part"]) for x in e];b=[(x["speaker"],x["part"]) for x in r]
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if tag!="equal":
        print(tag,[ (x["id"],x["speaker"],x["text"][:80]) for x in e[i1:i2]],"\n  RU",[(x["id"],x["speaker"],x["text"][:80]) for x in r[j1:j2]])
