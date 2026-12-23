import sys, os, importlib
import artlib
sys.argv, names = sys.argv[:1], sys.argv[1:]
import artreg as make_art
import art_p1
import glob, importlib
for _m in ('art_p2','art_p3','art_p4'):
    if os.path.exists(_m+'.py'): importlib.import_module(_m)
os.makedirs("art", exist_ok=True)
for n, f in make_art.P.items():
    if names and not any(n.startswith(x) for x in names): continue
    artlib._ids[0] = 0
    svg = make_art.S(f())
    import xml.dom.minidom
    try: xml.dom.minidom.parseString(svg.encode())
    except Exception as e: print("BAD XML", n, e)
    open(f"art/{n}.svg", "w", encoding="utf-8").write(svg)
    print(n, end=" ")
