import json,sys
ru={x["part"]:x["paragraphs"] for x in json.load(open("source_clean.json"))}; en=json.load(open("raw/en_paras.json")); al=json.load(open("alignment.json"))
ch=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 70
for g in al[ch]:
    if len(g["ru"])==1 and len(g["en"])==1 and "all" not in sys.argv: continue
    print("RU",g["ru"],"EN",g["en"])
    for i in g["ru"]: print("   R:",ru[ch][i][:W],"...",ru[ch][i][-30:] if len(ru[ch][i])>W else "")
    for j in g["en"]: print("   E:",en[ch][j][:W],"...",en[ch][j][-30:] if len(en[ch][j])>W else "")
