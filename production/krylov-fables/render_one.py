"""Preview: python3 render_one.py name [name...]  -> /tmp-like scratch PNGs via Chrome (for checking the pictures)."""
import sys, os, subprocess
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
K = os.path.dirname(os.path.abspath(__file__))
OUTD = os.environ.get("PREV", "/private/tmp/claude-1275727263/s/253382981052/scratchpad/prev"); os.makedirs(OUTD, exist_ok=True)
for n in sys.argv[1:]:
    html = f"{OUTD}/_{n}.html"
    open(html, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:1000px;height:562px}}</style><img src="file://{K}/art/{n}.svg">')
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=6000", f"--screenshot={OUTD}/{n}.png", "--window-size=1000,562", f"file://{html}"], capture_output=True)
    os.remove(html)
print("ok")
