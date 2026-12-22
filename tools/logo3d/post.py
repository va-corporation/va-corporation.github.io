import numpy as np, cv2
NAVY = np.array([7, 10, 34]) / 255.


def aces(x): x = np.maximum(x, 0); return np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1)
def lin2s(x): return np.where(x <= .0031308, 12.92 * x, 1.055 * np.maximum(x, 1e-9) ** (1 / 2.4) - .055)
def s2lin(x): return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)
def blur(a, s):
    h, w = a.shape[:2]; f = max(1, int(s // 4)); b = cv2.resize(a, (w // f, h // f), interpolation=cv2.INTER_AREA) if f > 1 else a
    b = cv2.GaussianBlur(b, (0, 0), s / f, borderType=cv2.BORDER_CONSTANT); return cv2.resize(b, (w, h), interpolation=cv2.INTER_CUBIC) if f > 1 else b


def finish(a, ortho, bg=None, exposure=1.0, glow=1.0, window=True):
    """linear premultiplied RGBA -> (display RGB over the navy app background or bg, coverage alpha)"""
    a = a.astype(np.float32); N = a.shape[0]; u = N / 1024; rgb = a[..., :3] * exposure; al = np.clip(a[..., 3:], 0, 1)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32); px = (xx + .5 - N / 2) / N * ortho; py = -(yy + .5 - N / 2) / N * ortho; rho = np.hypot(px, py); ang = np.arctan2(py, px)
    # atmosphere behind everything: gold sunrise at the upper right, cyan at the lower left, violet between
    out = np.maximum(rho - 1.0, 0); sun = np.exp(-(((ang - np.radians(47) + np.pi) % (2 * np.pi) - np.pi) / .62) ** 2); cy = np.exp(-(((ang - np.radians(212) + np.pi) % (2 * np.pi) - np.pi) / .85) ** 2)
    f1 = np.exp(-out / .035); f2 = np.exp(-out / .16)
    atm = (np.stack([1.0 * f1 * 1.7 + .9 * f2 * .75, .62 * f1 * 1.7 + .42 * f2 * .75, .25 * f1 * 1.7 + .10 * f2 * .75], -1) * sun[..., None]
           + np.stack([.05 * f1 + .02 * f2, .75 * f1 + .28 * f2, 1.2 * f1 + .62 * f2], -1) * cy[..., None] * .75
           + np.stack([.22 * f2, .10 * f2, .55 * f2], -1) * .30) * glow
    br = np.maximum(rgb - 1.05, 0); br = br / (1 + .20 * br); bloom = blur(br, 4 * u) * .42 + blur(br, 14 * u) * .40 + blur(br, 44 * u) * .40
    ic = rgb.copy()
    if window: w = np.clip((1 - np.maximum(np.abs(xx + .5 - N / 2), np.abs(yy + .5 - N / 2)) / (N / 2)) / .16, 0, 1); w = (w * w * (3 - 2 * w))[..., None] * np.clip((ortho / 2 * 1.02 - rho) / .45, 0, 1)[..., None]
    else: w = 1
    base = s2lin(NAVY)[None, None] if bg is None else bg
    # the background itself must stay exactly navy, so only the light on top of it is tone mapped
    light = ic + (1 - al) * atm * w + bloom * w * glow
    disp = lin2s(aces(light)); bgd = lin2s(base) if bg is not None else np.broadcast_to(NAVY, light.shape)
    cov = np.maximum(al, 0); res = 1 - (1 - disp) * (1 - bgd * (1 - cov)); return np.clip(res, 0, 1), cov[..., 0]


def glint(img, x, y, r, col=(1, .95, .85), rot=0):
    """four-point sparkle, display space, screen blend"""
    N = img.shape[0]; yy, xx = np.mgrid[0:N, 0:N].astype(np.float32); dx, dy = xx - x, yy - y; c, s = np.cos(rot), np.sin(rot); dx, dy = dx * c + dy * s, -dx * s + dy * c
    g = np.exp(-np.abs(dx) / (r * .33)) * np.exp(-(dy / (r * .022 + .6)) ** 2) + np.exp(-np.abs(dy) / (r * .33)) * np.exp(-(dx / (r * .022 + .6)) ** 2) + .8 * np.exp(-(dx * dx + dy * dy) / (r * .075) ** 2) + .22 * np.exp(-(dx * dx + dy * dy) / (r * .30) ** 2)
    return 1 - (1 - img) * (1 - np.clip(g[..., None] * np.array(col), 0, 1))


def unmatte(img, cov):
    """RGBA that gives exactly img over navy; empty where img == navy"""
    n = NAVY[None, None]; need = np.where(img > n, (img - n) / (1 - n), (n - img) / n).max(-1); A = np.clip(np.maximum(need, cov), 0, 1); A[A < 1.2 / 255] = 0
    col = np.where(A[..., None] > 0, (img - (1 - A[..., None]) * n) / np.maximum(A[..., None], 1e-4), 0); return np.dstack([np.clip(col, 0, 1), A])
