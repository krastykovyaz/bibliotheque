"""Parses the Gutenberg English text and the Wikisource Russian text of Uncle Vanya into item lists (per act):
item = {"k": "S"|"C"|"N", "sp": speaker code or "", "dir": leading delivery note, "t": text with inline (stage directions)}"""
import re, json
SP_EN = {"SEREBRAKOFF": "SER", "HELENA": "HEL", "SONIA": "SON", "MME. VOITSKAYA": "MAR_V", "VOITSKI": "VAN", "ASTROFF": "AST", "TELEGIN": "TEL", "MARINA": "NAN", "WORKMAN": "WRK", "THE WORKMAN": "WRK", "VOICE OF THE WATCHMAN": "WCH"}
SP_RU = {"Серебряков": "SER", "Елена Андреевна": "HEL", "Соня": "SON", "Войницкая": "MAR_V", "Войницкий": "VAN", "Астров": "AST", "Телегин": "TEL", "Марина": "NAN", "Работник": "WRK", "Голос сторожа": "WCH"}
SP_RU_ALT = {"Мария Васильевна": "MAR_V", "Ваня": "VAN"}

def en_items():
    txt = open("raw/en.txt", encoding="utf-8").read()
    body = txt.split("UNCLE VANYA\n\n\n\n\nACT I", 1)[1]
    body = "ACT I" + body.split("*** END OF THE PROJECT")[0]
    paras = [re.sub(r"\s*\n\s*", " ", p.strip()) for p in re.split(r"\n\s*\n", body) if p.strip()]
    LAB = re.compile(r"^(SEREBRAKOFF|HELENA|SONIA|MME\. VOITSKAYA|VOITSKI|ASTROFF|TELEGIN|MARINA|WORKMAN|VOICE OF THE WATCHMAN)(?:\.\s*|\s+(?=\[))(.*)$", re.S)
    DIRSTART = re.compile(r"^(?:[A-Z]{3,}|MME\.|Enter|The (?:dining|drawing|curtain|WATCHMAN|tinkling|scene)|A country|Voices|He |She |\[[^\]]*\]$|ASTROFF drinks)")
    acts, cur = {}, None
    for p in paras:
        m = re.match(r"^ACT (I|II|III|IV)$", p)
        if m:
            cur = m.group(1); acts[cur] = []; continue
        m = LAB.match(p)
        if m:
            t = m.group(2).strip(); d = ""
            m2 = re.match(r"^\[([^\]]*)\]\s*(.*)$", t, re.S)
            if m2 and not m.group(0).startswith(m.group(1) + "."):
                pass
            if m2:
                d, t = m2.group(1), m2.group(2)
            acts[cur].append({"k": "S", "sp": SP_EN[m.group(1)], "dir": d, "t": t})
        elif p.startswith("[Yawning] Oh, ho!"):   # unlabelled in Fell: Marina's line (RU: Марина) -- keep the text, attribute to MARINA
            acts[cur].append({"k": "S", "sp": "NAN", "dir": "Yawning", "t": p[len("[Yawning]"):].strip()})
        elif DIRSTART.match(p):
            acts[cur].append({"k": "N", "sp": "", "dir": "", "t": p})
        else:
            acts[cur].append({"k": "C", "sp": "", "dir": "", "t": p})
    return acts

def clean_ru(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{lang(?:-\w+)?\|[^|}]*\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{lang-\w+\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{ремарка\|([^{}]*)\}\}", r"(\1)", s, flags=re.I)
    s = re.sub(r"\{\{rem2?\|((?:[^{}]|\{\{[^{}]*\}\})*)\}\}", r"\1", s, flags=re.I)
    s = re.sub(r"\{\{razr\|([^{}]*)\}\}", r"\1", s, flags=re.I)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s).replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ").replace("\u0301", "")
    return re.sub(r"\s+", " ", s).strip()

def ru_items():
    acts = {}
    for n, key in zip("1234", ["I", "II", "III", "IV"]):
        t = open(f"raw/{n}.wiki", encoding="utf-8").read()
        t = t.split("== Действие", 1)[1].split("\n", 1)[1]
        t = t.split("== Примечания ==")[0].split("[[Категория")[0]
        out = []
        for blk in re.split(r"\n\s*\n", t):
            blk = blk.strip()
            if not blk: continue
            m = re.match(r"\{\{Реплика\|([^|}]*)(?:\|([^}]*))?\}\}\s*(.*)$", blk, re.S)
            if m:
                out.append({"k": "S", "sp": SP_RU.get(m.group(1).strip()) or SP_RU_ALT[m.group(1).strip()], "dir": clean_ru(m.group(2) or ""), "t": clean_ru(m.group(3))}); continue
            m = re.match(r"\{\{rem2?\|", blk, re.I)
            if m and blk.endswith("}}"):
                out.append({"k": "N", "sp": "", "dir": "", "t": clean_ru(blk)}); continue
            out.append({"k": "C", "sp": "", "dir": "", "t": clean_ru(blk)})
        acts[key] = out
    return acts

if __name__ == "__main__":
    E, R = en_items(), ru_items()
    for a in E:
        print(a, "EN", len(E[a]), "RU", len(R[a]), "S", sum(x["k"]=="S" for x in E[a]), sum(x["k"]=="S" for x in R[a]), "N", sum(x["k"]=="N" for x in E[a]), sum(x["k"]=="N" for x in R[a]), "C", sum(x["k"]=="C" for x in E[a]), sum(x["k"]=="C" for x in R[a]))
