"""frames -> start animation. python seq.py [quality]"""
import numpy as np, cv2, json, glob, sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import post
from PIL import Image
fs = sorted(glob.glob('seq/f*.npy')); g = lambda t, c, w: math.exp(-((t - c) / w) ** 2); out = []
for f in fs:
    a = np.load(f).astype(np.float32); k = json.load(open(f.replace('.npy', '.json'))); t = k['t']; N = a.shape[0]; r, _ = post.finish(a, 3.9, glow=1 + .28 * math.sin(math.pi * t) ** 2)
    for key, amp, col in (('v', .105 * max(0, 1 - t / .10) + .20 * g(t, .27, .075) + .09 * max(0, (t - .72) / .28), (1, .95, .85)), ('m', .11 * g(t, .39, .06), (1, .95, .85)),
                          ('a', .075 * max(0, 1 - t / .10) + .17 * g(t, .50, .07) + .075 * max(0, (t - .72) / .28), (1, .86, .62)), ('f', .13 * g(t, .62, .06), (1, .9, .7))):
        if amp > .012: r = post.glint(r, k[key][0] * N, k[key][1] * N, N * amp, col, rot=.12 + .35 * (t - .3))
    out.append((r * 255 + .5).astype(np.uint8))
np.save('frames.npy', np.stack(out)); print(len(out), out[0].shape)
n = len(out); pick = [0, int(n * .2), int(n * .33), int(n * .5), int(n * .66), n - 1]; Image.fromarray(np.concatenate([np.concatenate([out[i] for i in pick[:3]], 1), np.concatenate([out[i] for i in pick[3:]], 1)], 0)).resize((1500, 1000), Image.LANCZOS).save('seq_check.png')
