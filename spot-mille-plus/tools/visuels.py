# Prépare le logo HD en calques, le micro détouré et les portraits (à lancer avant maquettes.py). Usage : python tools/visuels.py <dossier des photos Pexels>
import sys, pathlib, numpy as np, cv2
from PIL import Image, ImageOps
from scipy import ndimage as ndi
P = pathlib.Path(__file__).resolve().parents[1]; A = P/"assets"; HD = pathlib.Path(sys.argv[1])
# logo : contour ré-échantillonné ×6 puis affûté, séparé en lettres / trait / plus
l = np.asarray(Image.open(A/"logo.png").convert("RGBA")).astype(np.float32); K = 6
al = l[..., 3]/255; w = al[..., None]; rgb = l[..., :3]*w; navy = al*(l[..., 2] > l[..., 0]+15)
def up(m): m = cv2.resize(m, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); return cv2.GaussianBlur(m, (0, 0), 2.2)
def net(m): return np.clip((up(m)-.5)*2.6+.5, 0, 1)
col = up(rgb)/np.maximum(up(al), 1e-3)[..., None]
tout = net(al); gold = (al > .5) & (l[..., 0] > l[..., 2]+15); lab, n = ndi.label(gold); tail = ndi.sum(gold, lab, range(1, n+1)); g = [i+1 for i in np.argsort(tail)[::-1][:2]]; cx = [ndi.center_of_mass(lab == i)[1] for i in g]
sw, pl = (g if cx[0] < cx[1] else g[::-1])
# or : teinte étendue par plus proche voisin, évite le liseré bleu
idx = ndi.distance_transform_edt(~gold, return_distances=False, return_indices=True); go = l[..., :3][idx[0], idx[1]]; go = np.stack([up(go[..., c]) for c in range(3)], 2)
def sauve(a, c, nom): Image.fromarray(np.dstack([np.clip(c, 0, 255), a*255]).astype(np.uint8), "RGBA").save(A/nom)
H, W = al.shape; xs = np.arange(W)[None]; plus = al*(xs >= np.nonzero(lab == pl)[1].min()-2)
trait = al*(ndi.binary_dilation(lab == sw, iterations=1))*(l[..., 0] > l[..., 2]-5); reste = np.clip(al-plus-trait, 0, 1)
bleu = np.array([15, 14, 71], np.float32)*np.ones((H*K, W*K, 1), np.float32)
sauve(net(plus), go, "logo_plus.png"); sauve(net(trait), go, "logo_trait.png"); sauve(net(reste), bleu, "logo_mot.png"); sauve(net(reste), bleu*0+255, "logo_mot_blanc.png")
c = np.nonzero(net(plus) > .5); print("logo", W*K, H*K, "plus x", c[1].min(), c[1].max(), "y", c[0].min(), c[0].max())
# micro : fond blanc retiré par luminosité
x = np.asarray(Image.open(HD/"12997263.jpg").convert("RGB")).astype(np.float32); a = np.clip((248-x.min(2))/22, 0, 1); a = cv2.GaussianBlur(a, (0, 0), 1); m = ndi.binary_fill_holes(a > .5); lb, n = ndi.label(m); m = lb == 1+int(np.argmax(ndi.sum(m, lb, range(1, n+1)))); a = np.maximum(a*ndi.binary_dilation(m, iterations=2), cv2.GaussianBlur(ndi.binary_erosion(m, iterations=3).astype(np.float32), (0, 0), 1.2))
im = Image.fromarray(np.dstack([x, a*255]).astype(np.uint8), "RGBA"); im = im.crop(im.split()[3].point(lambda v: 255 if v > 40 else 0).getbbox()); im.thumbnail((1000, 1000)); im.save(A/"cut/micro.png")
# photos
def ph(i, nom, w, h, cy=.5, cx=.5): ImageOps.fit(Image.open(HD/f"{i}.jpg").convert("RGB"), (w, h), Image.LANCZOS, centering=(cx, cy)).save(A/f"ph/{nom}.jpg", quality=91)
for i, n_, cy in ((12311559, "v1", .25), (36405505, "v3", .4), (40981723, "v4", .45), (17713590, "v5", .2), (19616511, "v6", .1)): ph(i, n_, 420, 420, cy)
