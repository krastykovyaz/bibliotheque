import json,re
for f in ["The_Black_Monk_voice_script.json","The_Black_Monk_voice_script_ru.json"]:
    r=json.load(open(f)); print("=====",f)
    for x in r:
        t=x["text"]; s=x["speaker"]; w=f'{x["part"]}.{x["paragraph"]} {s}: {t[:90]}'
        if s=="NARRATOR" and re.match(r"^(— [А-ЯЁ]|“)",t): print("N-starts-as-speech",w)
        if s=="NARRATOR" and len(t)<200 and "ru" in f and t.startswith("—"): pass
        if "en" not in f and "_ru" not in f:
            m=re.search(r"\b(\w+) \1\b",t,re.I)
            if m: print("DOUBLE",w,"|",m.group())
            if t.count("“")!=t.count("”"): print("QUOTES",w)
            if s=="NARRATOR" and "“" in t: print("N-quote",w)
