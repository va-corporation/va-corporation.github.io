"""home-screen icon: the emblem closer up, over a small nebula, no transparent parts"""
import numpy as np, cv2, json, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import post, stills
from PIL import Image
N = 1024; rng = np.random.default_rng(11)


def fbm(f, o=5):
    s = 0; a = 1; t = 0
    for i in range(o): g = rng.random((f * 2 ** i + 3,) * 2).astype(np.float32); s = s + a * cv2.resize(g, (N, N), interpolation=cv2.INTER_CUBIC); t += a; a *= .55
    s = s / t; x_, y_ = np.meshgrid(np.arange(N, dtype=np.float32), np.arange(N, dtype=np.float32)); w1 = cv2.GaussianBlur(rng.random((N // 16, N // 16)).astype(np.float32), (0, 0), 5); w1 = cv2.resize((w1 - w1.mean()) / w1.std(), (N, N), interpolation=cv2.INTER_CUBIC); w2 = np.roll(w1.T, 200, 0).copy()
    return cv2.GaussianBlur(cv2.remap(s.astype(np.float32), x_ + 62 * w1, y_ + 62 * w2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), (0, 0), 5)


yy, xx = np.mgrid[0:N, 0:N].astype(np.float32); u = (xx - N / 2) / N; v = (yy - N / 2) / N; r = np.hypot(u, v)
base = post.s2lin(post.NAVY)[None, None].astype(np.float32) * np.ones((N, N, 1), np.float32)
n1, n2, n3 = fbm(3), fbm(4), fbm(3)
cl = lambda n, lo, hi: np.clip((n - lo) / (hi - lo), 0, 1) ** 1.6
bg = base + cl(n1, .45, .80)[..., None] * np.array([.085, .020, .26]) + cl(n2, .48, .82)[..., None] * np.array([.0, .060, .13]) * np.clip(.75 - u + v, 0, 1.3)[..., None] + cl(n3, .5, .85)[..., None] * np.array([.15, .045, .03]) * np.clip(.45 + u * 1.4 - v * 1.4, 0, 1.2)[..., None]
st = np.zeros((N, N, 3), np.float32)
for i in range(190):
    x, y = rng.integers(4, N - 4, 2); b = rng.random() ** 8 * 4 + .2; c = [(1, 1, 1), (1, .85, .6), (.6, .85, 1)][rng.integers(3)]; cv2.circle(st, (int(x), int(y)), int(1 + (b > 1.6) + (b > 3.4)), [b * k for k in c], -1, cv2.LINE_AA)
vig = (1 - .55 * np.clip((r - .30) / .42, 0, 1) ** 1.5)[..., None]; bg = bg * vig + cv2.GaussianBlur(st, (0, 0), 1.0) + cv2.GaussianBlur(st, (0, 0), 7) * 2.2
if __name__ == '__main__':
    a = np.load('mask.npy'); k = json.load(open('mask.json')); im, c = post.finish(a, 2.95, bg=bg, window=False); im = stills.glints(im, k, N, .13, .09); np.save('mask_disp.npy', im.astype(np.float32))
    for z in (512, 192, 180): stills.save(im, f'maskable-{z}.png', z)
    s = np.full((520, 1180, 3), 236, np.uint8); m = Image.open('maskable-512.png'); s[4:516, 4:516] = np.array(m)
    x0 = 530
    for z in (256, 128, 72, 48):
        t = np.array(m.resize((z * 4, z * 4), Image.LANCZOS)).astype(np.float32); k_ = np.zeros((z * 4, z * 4), np.uint8); cv2.circle(k_, (z * 2, z * 2), z * 2, 255, -1); t = cv2.resize(t, (z, z), interpolation=cv2.INTER_AREA); k_ = cv2.resize(k_, (z, z), interpolation=cv2.INTER_AREA)[..., None] / 255.
        s[30:30 + z, x0:x0 + z] = s[30:30 + z, x0:x0 + z] * (1 - k_) + t * k_; x0 += z + 16
    Image.fromarray(s).save('mask_check.png')
