# Prépare le fond de l'affiche d'origine : efface les textes à remplacer (titre, dates, barre noire).
import sys
import numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
a = np.asarray(im).astype(np.float32)
H, W = a.shape[:2]; s = W / 1600
def P(v): return int(round(v * s))

# 1) Titre : interpolation horizontale du fond rouge + grain emprunté à la zone gauche intacte
y0, y1, x0, x1 = P(1385), P(1675), P(335), P(1270)
L = a[y0:y1, P(30):P(110)].mean(1)        # (h,3) couleur gauche
R = a[y0:y1, P(1500):P(1590)].mean(1)
t = np.linspace(0, 1, x1 - x0)[None, :, None]
fill = L[:, None, :] * (1 - t) + R[:, None, :] * t
ref = a[y0:y1, P(5):P(120)]
blur = np.asarray(Image.fromarray(ref.astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32)
noise = ref - blur
reps = int(np.ceil((x1 - x0) / noise.shape[1]))
tiles = [noise if i % 2 == 0 else noise[:, ::-1] for i in range(reps)]
noise = np.concatenate(tiles, 1)[:, : x1 - x0]
patch = np.clip(fill + noise, 0, 255)
# fondu doux sur les bords pour éviter une couture visible
m = np.ones((y1 - y0, x1 - x0), np.float32)
f = 40
for i in range(f):
    w = (i + 1) / f
    m[i, :] = np.minimum(m[i, :], w); m[-1 - i, :] = np.minimum(m[-1 - i, :], w)
    m[:, i] = np.minimum(m[:, i], w); m[:, -1 - i] = np.minimum(m[:, -1 - i], w)
a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - m[..., None]) + patch * m[..., None]

# 2) Boîtes orange et barre noire : aplat de la couleur d'origine (juste l'intérieur)
for (bx0, by0, bx1, by1, col) in [(124, 1176, 398, 1410, (255, 136, 3)),      # boîte gauche entière (le point de la courbe est redessiné en HTML)
                                   (1258, 1184, 1478, 1396, (255, 136, 3)),     # texte boîte droite
                                   (184, 1697, 1416, 1794, (8, 1, 1))]:
    inset = 3 if col[0] == 8 else 0
    a[P(by0) + inset:P(by1) - inset, P(bx0) + inset:P(bx1) - inset] = col
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(out)
print('ok', out)
