import json, time, sys, re
sys.path.insert(0,'.')
from fetch import api
ROM="I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII".split()
for i,r in enumerate(ROM,1):
    fn=f"raw/ch{i:02d}.html"
    import os
    if os.path.exists(fn) and os.path.getsize(fn)>300: continue
    d=api(action="parse",page=f"Детство (Толстой)/Глава {r}",prop="text",disablelimitreport=1)
    open(fn,"w",encoding="utf-8").write(d["parse"]["text"]["*"]); print(i,len(d["parse"]["text"]["*"]),flush=True)
