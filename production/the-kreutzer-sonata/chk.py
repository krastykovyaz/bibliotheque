import glob,sys,xml.dom.minidom as m
for f in sorted(glob.glob("art/*.svg")):
    try: m.parse(f)
    except Exception as e: print(f,e)
