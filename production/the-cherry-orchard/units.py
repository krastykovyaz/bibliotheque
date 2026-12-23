import json, re, difflib, collections
RUK = {"Аня": "ANYA", "Варя": "VARYA", "Гаев": "GAEV", "Дуняша": "DUNYASHA", "Епиходов": "EPIKHODOV", "Лопахин": "LOPAKHIN", "Любовь Андреевна": "LUBOV", "Начальник станции": "STATION",
       "Пищик": "PISCHIN", "Прохожий": "TRAMP", "Трофимов": "TROFIMOV", "Фирс": "FIERS", "Шарлотта": "CHARLOTTA", "Яша": "YASHA"}
ENK = {"LUBOV": "LUBOV", "LUBOV ANDREYEVNA": "LUBOV", "ANYA": "ANYA", "VARYA": "VARYA", "GAEV": "GAEV", "LOPAKHIN": "LOPAKHIN", "TROFIMOV": "TROFIMOV", "PISCHIN": "PISCHIN", "CHARLOTTA": "CHARLOTTA",
       "EPIKHODOV": "EPIKHODOV", "DUNYASHA": "DUNYASHA", "FIERS": "FIERS", "YASHA": "YASHA", "TRAMP": "TRAMP", "STATION-MASTER": "STATION"}
def build(items, keymap, limit):
    out = []
    for a in items:
        us = []
        for i, b in enumerate(a):
            nxt = a[i + 1]["kind"] if i + 1 < len(a) else None
            if b["kind"] == "S":
                k = keymap.get(b["speaker"], "OTHER:" + b["speaker"])
                us.append({"kind": "S", "key": k, "label": b["speaker"], "lead": b["lead"], "text": b["text"]})
            elif b["kind"] == "C":
                us[-1]["text"] += " " + b["text"]
            else:
                short = len(b["text"].split()) <= limit
                last_S = us and us[-1]["kind"] == "S"
                if last_S and (nxt == "C" or short):
                    us[-1]["text"] += " (" + b["text"].rstrip() + ")"
                else:
                    us.append({"kind": "N", "key": "N", "label": "", "lead": "", "text": b["text"]})
        out.append(us)
    return out
def split_lead(units, limit):
    """EN: a long direction at the very start of a speech ('(Enters with a bouquet. ...) text') becomes its own narrator unit, as in the Russian."""
    out = []
    for u in units:
        m = re.match(r"^\(([^()]*)\)\s*(.*)$", u["text"], re.S)
        if u["kind"] == "S" and m and len(m.group(1).split()) > limit and m.group(2):
            out.append({"kind": "N", "key": "N", "label": "", "lead": "", "text": m.group(1).strip()})
            u = dict(u, text=m.group(2).strip())
        out.append(u)
    return out
def voices(units):
    for u in units:
        if u["kind"] == "S" and u["key"].startswith("OTHER:") and "VOICE" in u["label"]:
            who = {"THE VOICE OF VARYA": "Varya’s voice", "ANYA’S VOICE": "Anya’s voice", "TROFIMOV’S VOICE": "Trofimov’s voice", "VOICES FROM THE DRAWING-ROOM": "Voices from the drawing-room", "VOICE AT THE DOOR": "A voice at the door"}[u["label"]]
            u.update(kind="N", key="N", label="", text=who + ": “" + re.sub(r"^\([^()]*\)\s*", "", u["text"]).strip().strip("“”") + "”")
    return units
def merge_n(units):
    out = []
    for u in units:
        if out and u["kind"] == "N" and out[-1]["kind"] == "N":
            sep = "" if out[-1]["text"].rstrip().endswith((".", "!", "?", "»", "”")) else "."
            out[-1] = dict(out[-1], text=out[-1]["text"].rstrip() + sep + " " + u["text"])
        else:
            out.append(u)
    return out
def drop_curtain(units):
    return [u for u in units if not (u["kind"] == "N" and u["text"].strip() in ("Занавес", "Curtain."))]
RU = [merge_n(drop_curtain(a)) for a in build(json.load(open("ru_items.json", encoding="utf-8")), RUK, 10)]
EN = [merge_n(split_lead(voices(a), 13)) for a in build(json.load(open("en_items.json", encoding="utf-8")), ENK, 13)]
if __name__ == "__main__":
    for ai in range(4):
        a = [u["key"] for u in RU[ai]]; b = [u["key"] for u in EN[ai]]
        print("ACT", ai + 1, len(a), len(b))
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal":
                print(tag, "RU", i1, [(u["key"], u["text"][:400]) for u in RU[ai][i1:i2]], "\n     EN", j1, [(u["key"], u["text"][:400]) for u in EN[ai][j1:j2]])
