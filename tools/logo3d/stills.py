"""turns the renders into app icons"""
import numpy as np, cv2, json, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import post
from PIL import Image


def glints(r, k, N, v=.105, a=.075):
    if v: r = post.glint(r, k['v'][0] * N, k['v'][1] * N, N * v, rot=.12)
    if a: r = post.glint(r, k['a'][0] * N, k['a'][1] * N, N * a, (1, .86, .62), rot=.12)
    return r


def save(rgba, path, size):
    im = (rgba * 255 + .5).astype(np.uint8)
    if im.shape[2] == 4:                       # premultiplied resize keeps clean edges
        f = rgba.astype(np.float32); f[..., :3] *= f[..., 3:]; f = cv2.resize(f, (size, size), interpolation=cv2.INTER_AREA) if size != f.shape[0] else f
        f[..., :3] = f[..., :3] / np.maximum(f[..., 3:], 1e-4); im = (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8); im[im[..., 3] == 0] = 0
    elif size != im.shape[0]: im = cv2.resize(im, (size, size), interpolation=cv2.INTER_AREA)
    Image.fromarray(im).save(path); return im


if __name__ == '__main__':
    a = np.load('any.npy'); k = json.load(open('any.json')); r, c = post.finish(a, 3.9); r = glints(r, k, 1024)
    x = post.unmatte(r, np.zeros_like(c)); x = post.unmatte(r, c)
    e = np.concatenate([x[0, :, 3], x[-1, :, 3], x[:, 0, 3], x[:, -1, 3]]); print('edge alpha max', e.max(), 'first visible px from edge', np.argmax(x[..., 3].max(0) > 0), np.argmax(x[..., 3].max(1) > 0))
    for z in (1024, 512, 192): save(x, f'any-{z}.png', z)
    # over navy it must equal the design; show it also on black/white to be sure there is no box
    b = np.array(Image.open('any-1024.png')).astype(float) / 255; s = np.zeros((1024, 3072, 3))
    for i, bg in enumerate((post.NAVY, np.zeros(3), np.ones(3))): s[:, i * 1024:(i + 1) * 1024] = b[..., :3] * b[..., 3:] + bg * (1 - b[..., 3:])
    print('max diff over navy', np.abs(s[:, :1024] - r).max() * 255); cv2.imwrite('check.png', cv2.resize((s[..., ::-1] * 255 + .5).astype(np.uint8), (1500, 500), interpolation=cv2.INTER_AREA)); Image.fromarray((r * 255 + .5).astype(np.uint8)).save('any-navy.png')
