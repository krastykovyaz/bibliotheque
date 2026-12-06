import sys, os, subprocess
from PIL import Image
P = "/private/tmp/claude-1275727263/s/253382981052/scratchpad/prev"
names = sys.argv[2:]; out = sys.argv[1]
subprocess.run(["python3", "render_one.py", *names], check=True, capture_output=True)
ims = [Image.open(f"{P}/{n}.png").convert("RGB").resize((800, 450)) for n in names]
cols = 2; rows = (len(ims) + 1) // 2
S = Image.new("RGB", (cols * 800, rows * 450), "white")
for i, im in enumerate(ims): S.paste(im, ((i % cols) * 800, (i // cols) * 450))
S.save(f"{P}/{out}.png"); print(f"{P}/{out}.png")
