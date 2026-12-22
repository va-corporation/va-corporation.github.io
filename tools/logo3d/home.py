"""home-screen icon (purpose: maskable). Android also shows it on the loading screen: an unmasked square, 87.3 % of the picture.
So its background is exactly the manifest background_color and every bit of light ends before that square: no visible box.
The emblem has the same size as in the first frame of the start animation."""
import numpy as np, cv2, sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import post
from PIL import Image, ImageDraw
VIEW = (72 / 108) * (.8 / (66 / 108))            # Chromium: maskable -> adaptive icon, part that stays visible
N = 1024; src = Image.open('any-navy.png').convert('RGB'); w = round(N * VIEW / 2) * 2; m = (N - w) // 2
navy = tuple(int(round(c * 255)) for c in post.NAVY); im = Image.new('RGB', (N, N), navy); im.paste(src.resize((w, w), Image.LANCZOS), (m, m))
a = np.array(im); inner = a[m:m + w, m:m + w]; edge = np.concatenate([inner[0], inner[-1], inner[:, 0], inner[:, -1]])
print('visible part', w, 'px; colours on its edge:', {tuple(int(v) for v in c) for c in edge}, 'corner', a[0, 0])
yy, xx = np.mgrid[0:N, 0:N]; ring = np.hypot(xx - N / 2 + .5, yy - N / 2 + .5) > w / 2 - 1; print('max difference from navy outside the round mask:', int(np.abs(a[ring].astype(int) - navy).max()))
a[ring] = navy; im = Image.fromarray(a)
for z in (1024, 512, 192): (im if z == N else im.resize((z, z), Image.LANCZOS)).save(f'home-{z}.png')
