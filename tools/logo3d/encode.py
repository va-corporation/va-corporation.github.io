"""frames.npy -> intro3.avif (plays once: the last frame is held)"""
import numpy as np, os
from PIL import Image
f = np.load('frames.npy'); ims = [Image.fromarray(x) for x in f]; n = len(ims); e = [round(1900 * (i + 1) / n) for i in range(n)]; d = [b - a for a, b in zip([0] + e, e)]; d[-1] = 6000
ims[0].save('intro3.avif', save_all=True, append_images=ims[1:], duration=d, quality=60, speed=4, subsampling='4:2:0'); print(n, 'frames', os.path.getsize('intro3.avif') // 1024, 'KB')
