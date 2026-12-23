"""Reads tr/*.txt (the English translation of one story per file) against source_clean.json. See STYLE.md for the format.
parse_file(path, source_by_part) -> dict(part, speakers {code: (NAME, gender)}, paragraphs [ {en, pieces [(text, code_or_None)], starts or None, scene (art, alt) or None} ], errors [str])"""
import json, os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import split

PFX = re.compile(r"^\|([A-Z][A-Z0-9_]*(?:,[A-Z][A-Z0-9_]*)*)\|\s*")


def parse_file(path, src):
    errs, speakers, paras, scene, gloss = [], {}, [], None, []
    part = None
    lines = [l.rstrip("\n") for l in open(path, encoding="utf-8")]
    for ln, line in enumerate(lines, 1):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].split()[0]
            if part not in src:
                errs.append(f"line {ln}: unknown part {part}")
            continue
        if line.startswith("@@ "):
            m = re.match(r"@@ (\S+)\s*\|\s*(.+)$", line)
            if not m:
                errs.append(f"line {ln}: scene line must be '@@ art_name | alt text'")
            else:
                scene = (m.group(1), m.group(2).strip())
            continue
        if line.startswith("@G "):
            m = re.match(r"@G (.+?)\s*=\s*(.+)$", line)
            if m:
                gloss.append((m.group(1).strip(), m.group(2).strip()))
            else:
                errs.append(f"line {ln}: glossary line must be '@G term = explanation'")
            continue
        if line.startswith("@ "):
            m = re.match(r"@ ([A-Z][A-Z0-9_]*)\s*=\s*(.+?)\s*\|\s*([mf])\s*$", line)
            if not m:
                errs.append(f"line {ln}: speaker line must be '@ CODE = NAME | m' (or f)")
            else:
                speakers[m.group(1)] = (m.group(2), m.group(3))
            continue
        paras.append({"line": ln, "raw": line, "scene": scene}); scene = None
    if part is None:
        return {"errors": errs + ["no '== PART' header"]}
    ru = src[part]["paragraphs"]
    if len(paras) != len(ru):
        errs.append(f"{len(paras)} paragraph lines in the file, {len(ru)} in the Russian text")
    out = []
    for n, (p, r) in enumerate(zip(paras, ru), 1):
        line = p["raw"]
        starts = None
        if "##" in line:
            line, hint = line.split("##", 1)
            m = re.match(r"\s*RU:\s*(.+)$", hint)
            if not m:
                errs.append(f"paragraph {n}: '##' must be followed by 'RU: words || words'")
            else:
                starts = [x.strip() for x in m.group(1).split("||") if x.strip()]
        line = line.strip()
        if r.startswith("§ "):
            if line != r:
                errs.append(f"paragraph {n}: a section mark must be copied unchanged: {r!r}")
            out.append({"en": line, "pieces": None, "starts": None, "scene": p["scene"], "ru": r, "line": p["line"]})
            if p["scene"]:
                errs.append(f"line {p['line']}: a scene line stands before a section mark; put it before the next text paragraph")
            continue
        para_sp = None
        m = PFX.match(line)
        if m:
            para_sp = m.group(1).split(","); line = line[m.end():]
        pieces = []
        for k, t in enumerate(re.split(r"\s*\|\+\|\s*", line)):
            mm = PFX.match(t)
            sp = None
            if mm:
                sp = mm.group(1); t = t[mm.end():]
            if not t.strip():
                errs.append(f"paragraph {n}: an empty piece")
            pieces.append((t.strip(), sp))
        try:
            rp = split.pieces(r, starts)
        except Exception as e:
            errs.append(f"paragraph {n}: bad '## RU:' hint ({e})"); rp = [(r, "N")]
        if len(rp) != len(pieces):
            errs.append(f"paragraph {n}: the English has {len(pieces)} piece(s) but the Russian cut gives {len(rp)}: " +
                        " | ".join(a[:28] for a, _ in rp) + ("  [add '## RU: ...' or fix the |+|]"))
        for code in (para_sp or []) + [sp for _, sp in pieces if sp]:
            if code != "N" and code not in speakers:
                errs.append(f"paragraph {n}: speaker {code} is not declared with '@ {code} = NAME | m'")
        a, b = len(r.split()), len(line.replace("|+|", " ").split())
        if a > 9 and not 0.75 <= b / a <= 1.9:
            errs.append(f"paragraph {n}: LENGTH CHECK Russian {a} words, English {b} words (nothing dropped or added?)")
        out.append({"en": " ".join(t for t, _ in pieces), "pieces": pieces, "para_sp": para_sp, "starts": starts, "ru_pieces": rp, "scene": p["scene"], "ru": r, "line": p["line"]})
    return {"part": part, "speakers": speakers, "paragraphs": out, "errors": errs, "glossary": gloss}


def load_source():
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "source_clean.json"), encoding="utf-8"))
    return {x["part"]: x for x in d}


if __name__ == "__main__":
    src = load_source()
    bad = 0
    for f in sys.argv[1:]:
        r = parse_file(f, src)
        sc = sum(1 for p in r.get("paragraphs", []) if p["scene"])
        en = sum(len(p["en"].split()) for p in r.get("paragraphs", []))
        print(f"{f}: part {r.get('part')} | {len(r.get('paragraphs', []))} paragraphs | {en} English words | {sc} scenes | speakers {list(r.get('speakers', {}))}")
        for e in r["errors"]:
            print("   ", e); bad += 1
    print("OK" if not bad else f"{bad} problem(s)")
    sys.exit(1 if bad else 0)
