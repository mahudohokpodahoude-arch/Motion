# Sépare l'affiche d'origine en 2 calques : fond propre (sans le « 12 ») et photo de l'Apôtre (PNG transparent).
import sys
import numpy as np
from PIL import Image, ImageFilter
src, out_bg, out_photo = sys.argv[1:4]
im = Image.open(src).convert('RGB')
a = np.asarray(im).astype(np.float32)
H, W = a.shape[:2]; s = W / 1600
P = lambda v: int(round(v * s))
R, G, B = a[..., 0], a[..., 1], a[..., 2]

# ---- calque photo (même extraction que J1 : la photo est en noir et blanc, le fond est saturé)
mx = a.max(2); mn = a.min(2); sat = (mx - mn) / (mx + 1e-6)
x0, y0, x1, y1 = P(300), P(470), P(1160), P(1250)
ph = np.zeros((H, W), np.uint8)
ph[y0:y1, x0:x1] = ((sat[y0:y1, x0:x1] < 0.10) * 255).astype(np.uint8)
yy, xx = np.mgrid[0:H, 0:W]
X = (xx - x0) / ((x1 - x0) / 527); Y = (yy - y0) / ((y1 - y0) / 478)
ph[(X < 205) & (Y < 255 + (205 - X) * 0.9)] = 0
ph[(Y > 385)] = 0
phi = Image.fromarray(ph).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6))
al = np.asarray(phi).astype(np.float32) / 255
fade = np.clip((x1 * 0 + 0.97 - (yy - y0) / (y1 - y0)) / 0.2, 0, 1)
al *= fade
gray = np.asarray(im.convert('L')).astype(np.float32)
photo = np.dstack([gray, gray, gray, al * 255]).astype(np.uint8)
Image.fromarray(photo, 'RGBA').save(out_photo)

# ---- fond propre : on remplace le rectangle du « 12 » par un halo reconstruit (profil radial mesuré autour)
rect = np.zeros((H, W), bool)
rect[P(112):P(1012), P(318):P(1282)] = True
cx, cy = P(800), P(760)
r = np.hypot(xx - cx, yy - cy)
rect_big = np.asarray(Image.fromarray((rect * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(61))) > 0
valid = (~rect_big) & (yy < P(1000)) & (al < 0.02) & ~((xx < P(300)) & (yy < P(290))) & (yy > P(20))
rb = (r / 4).astype(int); nb = rb.max() + 1
cnt = np.bincount(rb[valid], minlength=nb)
prof = np.zeros((nb, 3), np.float32)
for c in range(3):
    prof[:, c] = np.bincount(rb[valid], weights=a[..., c][valid], minlength=nb) / np.maximum(cnt, 1)
ok = cnt > 300
idx = np.arange(nb)
rmin = idx[ok].min()
for c in range(3):
    prof[:, c] = np.interp(idx, idx[ok], prof[ok, c])
    prof[:, c] = np.convolve(np.pad(prof[:, c], 6, mode='edge'), np.ones(13) / 13, mode='valid')
# vers le centre : on éclaircit en crème (le halo est plus lumineux près du centre)
cream = np.array([255, 238, 205], np.float32)
t = np.clip(1 - idx / max(rmin, 1), 0, 1) ** 1.3
prof = prof * (1 - t[:, None]) + cream * t[:, None]
fillc = prof[np.clip(rb, 0, nb - 1)]

# raccord : l'écart (original - modèle) mesuré juste autour du rectangle est étendu à l'intérieur (diffusion)
ring = (np.asarray(Image.fromarray((rect * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(51))) > 0) & ~rect & (yy < P(1000)) & (al < 0.02)
ring &= ~((xx < P(300)) & (yy < P(290)))
d = (a - fillc)
K = 16
h2, w2 = H // K, W // K
def down(x): return x[:h2 * K, :w2 * K].reshape(h2, K, w2, K, *x.shape[2:]).mean((1, 3))
rc = down(ring.astype(np.float32))
known = rc > 0.15
dn = np.stack([down(d[..., c] * ring) for c in range(3)], -1) / np.maximum(rc[..., None], 1e-6)
dn[~known] = 0
free = ~known
for it in range(4000):
    nbr = (np.roll(dn, 1, 0) + np.roll(dn, -1, 0) + np.roll(dn, 1, 1) + np.roll(dn, -1, 1)) / 4
    dn = np.where(free[..., None], nbr, dn)
dimg = np.stack([np.asarray(Image.fromarray(dn[..., c]).resize((W, H), Image.BICUBIC)) for c in range(3)], -1)
fillc = fillc + dimg

ref = a[P(150):P(900), P(1330):P(1590)]
blur = np.asarray(Image.fromarray(ref.astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))).astype(np.float32)
noise = ref - blur
nh, nw = noise.shape[:2]
ty = int(np.ceil(H / nh)); tx = int(np.ceil(W / nw))
noise = np.concatenate([np.concatenate([noise if (i + j) % 2 == 0 else noise[::-1, ::-1] for j in range(tx)], 1) for i in range(ty)], 0)[:H, :W]
fillc = np.clip(fillc + noise, 0, 255)

soft = np.asarray(Image.fromarray((rect * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32) / 255
out = a * (1 - soft[..., None]) + fillc * soft[..., None]
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(out_bg)
print('ok', out_bg, out_photo, 'rmin', rmin * 4 / s)
