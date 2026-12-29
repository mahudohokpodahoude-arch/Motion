# Détoure le duo qui tire la corde et le rideau noué -> carrousel_traversee_assets/{duo_corde,rideau_corde}.png
# Usage : python detourer_rideau_duo.py <isnet-general-use.onnx>
import sys, pathlib, numpy as np, onnxruntime as ort
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
from pymatting import estimate_foreground_ml
A = pathlib.Path(__file__).resolve().parent / "carrousel_traversee_assets"
def sortie(im, a, nom, k):
    fg = np.clip(estimate_foreground_ml(im, a.astype(np.float64)), 0, 1)
    o = Image.fromarray((np.dstack([fg, a]) * 255).astype(np.uint8), "RGBA")
    o = o.resize((round(o.width * k), round(o.height * k)), Image.LANCZOS)
    r, g, b, al = o.split(); c = Image.merge("RGB", (r, g, b)).filter(ImageFilter.UnsharpMask(2.2, 70, 2)); c.putalpha(al); c.save(A / nom); print(nom, c.size)
# --- duo : réseau pour la forme, écart au fond gris pour les bords
src = Image.open(A / "duo_corde_source.png").convert("RGB"); im = np.asarray(src) / 255.
# restes de fond gris-bleu enfermés entre les deux corps
rg = im[..., 0] - im[..., 2]; yy, xx = np.indices(rg.shape)
s = ort.InferenceSession(sys.argv[1], providers=["CPUExecutionProvider"])
m = s.run(None, {s.get_inputs()[0].name: (im.astype(np.float32) - .5).transpose(2, 0, 1)[None]})[0][0, 0]; m = (m - m.min()) / (m.max() - m.min())
fond = np.dstack([ndi.gaussian_filter(np.where(ndi.binary_dilation(m > .05, iterations=9), 0, im[..., c]), 30) / np.maximum(ndi.gaussian_filter((~ndi.binary_dilation(m > .05, iterations=9)).astype(float), 30), 1e-4) for c in range(3)])
sat = lambda x: x.max(-1) - x.min(-1)
ec = np.abs(im - fond).max(-1) + 1.5 * np.abs(sat(im) - sat(fond))
fin = np.clip((ec - .09) / .13, 0, 1)
coeur = ndi.binary_fill_holes(ndi.binary_erosion(m > .8, iterations=3)); pres = ndi.binary_dilation(m > .3, iterations=3)
a = np.where(coeur, 1, fin * pres)
# trous réels (entre les jambes, sous le bras) : le fond gris y reste transparent
trou = ((ec < .07) & ~coeur) | ((im[..., 0] - im[..., 2] < .035) & (im.mean(-1) > .42) & (np.indices(m.shape)[0] > 195)); a[ndi.binary_dilation(ndi.binary_opening(trou), iterations=1) & (ec < .3)] = 0
p = (rg < .05) & (im.mean(-1) > .38) & (((xx > 655) & (xx < 735) & (yy > 325) & (yy < 430)) | ((xx > 625) & (xx < 665) & (yy > 490) & (yy < 560))); a[ndi.binary_dilation(p, iterations=2)] = 0; print('gris', p.sum())
lb, n = ndi.label(a > .3); t = ndi.sum(a > .3, lb, range(1, n + 1)); a *= np.isin(lb, 1 + np.nonzero(t > 400)[0]) | (a <= .3); a = ndi.gaussian_filter(a, .6)
sortie(im, a, "duo_corde.png", 2.0)
# --- rideau : bordeaux et or sur mur crème ; à droite, limite tracée sur le sol sombre
im = np.asarray(Image.open(A / "rideau_corde_source.png").convert("RGB")) / 255.; H, W = im.shape[:2]
lum = im.mean(-1); a = np.clip((.66 - lum) / .22, 0, 1)
or_ = (im[..., 0] - im[..., 2] > .36) & (np.indices((H, W))[0] > 525) & (np.indices((H, W))[0] < 600); a = np.maximum(a, or_)
g = Image.new("L", (W * 4, H * 4), 0)
ImageDraw.Draw(g).polygon([(x * 4, y * 4) for x, y in [(215, 0), (464, 0), (463, 120), (455, 260), (436, 400), (415, 520), (413, 560), (413, 592), (412, 600), (425, 700), (442, 820), (457, 930), (463, 975), (464, 1034), (300, 1040), (165, 1025), (165, 990), (330, 640), (340, 600), (342, 530), (300, 400)]], fill=255)
a *= np.asarray(g.resize((W, H), Image.LANCZOS)) / 255.; a = ndi.gaussian_filter(ndi.minimum_filter(a, 3), .9)
b = slice(0, 1040), slice(160, 512)
sortie(im[b], a[b], "rideau_corde.png", 2.67)
