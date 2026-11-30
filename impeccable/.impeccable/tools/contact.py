import sys, os
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
files = sorted(f for f in os.listdir(src) if f.lower().endswith(('.webp', '.png', '.jpg')))
cell, cols = 220, 6
rows = (len(files) + cols - 1) // cols
S = Image.new('RGB', (cols * cell, rows * (cell + 18)), (255, 255, 255))
d = ImageDraw.Draw(S)
for i, f in enumerate(files):
    im = Image.open(os.path.join(src, f)).convert('RGB')
    im.thumbnail((cell - 6, cell - 6))
    x, y = (i % cols) * cell, (i // cols) * (cell + 18)
    S.paste(im, (x + 3, y + 3))
    d.text((x + 4, y + cell), f[:6] + ' %dx%d' % Image.open(os.path.join(src, f)).size, fill=(0, 0, 0))
S.save(out, quality=80)
print(out, S.size)
