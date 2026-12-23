import sys, glob, os, subprocess
files = sys.argv[1:]
html = '<style>body{margin:0;background:#333}img{width:520px;height:292px;margin:4px;display:inline-block}span{color:#fff;font:12px sans-serif}</style>' + "".join(f'<div style="display:inline-block"><img src="file://{os.path.abspath(f)}"><br><span>{os.path.basename(f)}</span></div>' for f in files)
open("/tmp/_sheet.html", "w").write(html)
rows = (len(files) + 2) // 3
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=6000", f"--screenshot={os.environ.get('OUT','/tmp/sheet.png')}", f"--window-size=1620,{rows*330}", "file:///tmp/_sheet.html"], capture_output=True)
