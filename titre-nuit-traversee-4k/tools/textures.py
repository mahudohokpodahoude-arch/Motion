# Prépare les textures : titre doré détouré, rayons, carte des temps d'écriture. Usage : python tools/textures.py
import pathlib, numpy as np, cv2
from PIL import Image
P = pathlib.Path(__file__).resolve().parents[1]; A = P / "assets"
SRC = P.parent / "zone242-com-session/livrables/scripts-sources/carrousel_traversee_assets"
im = np.asarray(Image.open(SRC / "decor_titre.jpg").convert("RGB")).astype(np.float32); f = 3280 / 1295
X0, X1, Y0, Y1 = 148, 1152, 196, 652                         # zone du titre, en unités de l'affiche
t = im[int(Y0*f):int(Y1*f), int(X0*f):int(X1*f)]
W, H = 3264, round(3264 * (Y1-Y0) / (X1-X0)); t = np.clip(cv2.resize(t, (W, H), interpolation=cv2.INTER_LANCZOS4), 0, 255); t = np.clip(t + .5 * (t - cv2.GaussianBlur(t, (0, 0), 2)), 0, 255)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); ux = X0 + xx / W * (X1-X0); uy = Y0 + yy / H * (Y1-Y0)
bg = np.array([50, 5, 14], np.float32); a = np.clip(((t - bg).max(2) - 8) / 120, 0, 1)
b = np.clip(np.minimum.reduce([(ux-X0)/12, (X1-ux)/12, (uy-Y0)/14, (Y1-uy)/34]), 0, 1); a *= b * b * (3 - 2*b); a[(ux < 178) & (uy < 268)] = 0                 # reste de bokeh
for px, py, pr in ((312.5, 255, 5), (1134.5, 302, 3.2)): a *= np.clip((np.hypot(ux-px, uy-py) - pr) / 3, 0, 1)
g0 = np.clip((t[..., 0] - 135) / 70, 0, 1); pres = cv2.GaussianBlur(cv2.dilate(g0, np.ones((25, 25))), (0, 0), 26); a *= np.clip(pres*1.25, 0, 1)   # halo resserré autour des lettres
c = np.clip((t - (1-a[..., None]) * bg) / np.maximum(a[..., None], .04), 0, 255)
Image.fromarray(np.dstack([c, a*255]).astype(np.uint8), "RGBA").save(A / "titre.png")
# or « plein » : sert aux rayons et au reflet
plein = np.clip((t[..., 0] - 135) / 70, 0, 1) * b
s = cv2.resize(plein, (816, H*816//W), interpolation=cv2.INTER_AREA); h, w = s.shape
S = np.zeros((h*2, w+400), np.float32); S[h//2:h//2+h, 200:200+w] = s; r = np.zeros_like(S); cy, cx = S.shape[0]/2, S.shape[1]/2; n = 70
for i in range(n):
    k = 1 + .75 * i / n; r += cv2.warpAffine(S, np.array([[k, 0, cx*(1-k)], [0, k, cy*(1-k)]], np.float32), S.shape[::-1]) * (1 - i/n) ** 1.6
r = cv2.GaussianBlur(r / r.max(), (0, 0), 3); halo = cv2.GaussianBlur(S, (0, 0), 22); halo /= halo.max()
Image.fromarray(np.dstack([r*255, halo*255, 0*r]).astype(np.uint8)).save(A / "rayons.png"); print("rayons", S.shape)
# zones d'écriture : rouge = ligne 2, vert = or, bleu = boucle du T (les temps sont calculés dans src/scene.js)
lim = np.interp(ux, [150, 165, 200, 250, 330, 420, 500, 560, 598, 602, 1160], [470, 455, 415, 392, 383, 398, 414, 412, 396, 397, 397])
l2 = uy > lim
boucle = l2 & (uy < np.interp(ux, [150, 215, 240, 300, 600], [560, 560, 470, 440, 440])) & (ux < 600)
B = lambda m: cv2.GaussianBlur(m.astype(np.float32), (0, 0), 6)*255
Image.fromarray(np.dstack([B(l2), plein*255, B(boucle)]).astype(np.uint8)).resize((1632, H//2), Image.BILINEAR).save(A / "temps.png")
