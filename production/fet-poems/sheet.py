import sys
from PIL import Image
names = sys.argv[2:]
S = Image.new("RGB", (1600, 450 * ((len(names) + 1) // 2)), "black")
for i, n in enumerate(names):
    S.paste(Image.open(f"art/png/{n}.png").convert("RGB").resize((800, 450)), ((i % 2) * 800, (i // 2) * 450))
S.save(sys.argv[1])
