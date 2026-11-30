import sys, os, glob
from PIL import Image, ImageDraw
src = sys.argv[1]; out = sys.argv[2]
files = sorted(glob.glob(os.path.join(src, '*.*')))
files = [f for f in files if f.lower().endswith(('.png', '.jpg', '.webp'))]
T = 220; cols = 8; rows = (len(files) + cols - 1) // cols
S = Image.new('RGB', (cols * T, rows * (T + 18)), (255, 255, 255))
d = ImageDraw.Draw(S)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB'); w, h = im.size
    im.thumbnail((T, T))
    x = (i % cols) * T; y = (i // cols) * (T + 18)
    S.paste(im, (x, y))
    d.text((x + 2, y + T + 2), os.path.basename(f)[:6] + ' %dx%d' % (w, h), fill=(0, 0, 0))
S.save(out, quality=80)
print(out, len(files))
