# Supprime la bande noire du bas dans bg_clean.png : interpolation verticale entre le fond juste au-dessus et juste en dessous + grain.
import numpy as np
from PIL import Image, ImageFilter
im = Image.open('bg_clean.png').convert('RGB')
a = np.asarray(im).astype(np.float32)
H, W = a.shape[:2]; s = W / 1600
P = lambda v: int(round(v * s))
x0, x1, y0, y1 = P(176), P(1424), P(1688), P(1802)
top = a[P(1676):P(1686), x0:x1].mean(0)      # (w,3) fond au-dessus
bot = a[P(1806):P(1816), x0:x1].mean(0)      # fond en dessous
def sm(v, k=61):
    pad = np.pad(v, ((k // 2, k // 2), (0, 0)), mode='edge')
    ker = np.ones(k) / k
    return np.stack([np.convolve(pad[:, c], ker, mode='valid') for c in range(3)], 1)
top, bot = sm(top), sm(bot)
t = np.linspace(0, 1, y1 - y0)[:, None, None]
fill = top[None] * (1 - t) + bot[None] * t
ref = a[P(1300):P(1670), P(1500):P(1595)]     # zone propre pour le grain
blur = np.asarray(Image.fromarray(ref.astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))).astype(np.float32)
noise = ref - blur
nh, nw = noise.shape[:2]
reps_y, reps_x = int(np.ceil((y1 - y0) / nh)), int(np.ceil((x1 - x0) / nw))
noise = np.concatenate([np.concatenate([noise if (i + j) % 2 == 0 else noise[::-1, ::-1] for j in range(reps_x)], 1) for i in range(reps_y)], 0)[: y1 - y0, : x1 - x0]
patch = np.clip(fill + noise, 0, 255)
m = np.ones((y1 - y0, x1 - x0), np.float32); f = 10
for i in range(f):
    w = (i + 1) / f
    m[i, :] = np.minimum(m[i, :], w); m[-1 - i, :] = np.minimum(m[-1 - i, :], w)
a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - m[..., None]) + patch * m[..., None]
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save('bg_clean.png')
print('ok')
