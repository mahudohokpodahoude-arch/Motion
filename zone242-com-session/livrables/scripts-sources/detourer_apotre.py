# Détoure l'Apôtre Amos Elite : ISNet + pymatting. Usage : python detourer_apotre.py <modele.onnx> <sortie.png> [photo] [x0,y0,x1,y1]
import sys, pathlib, numpy as np, onnxruntime as ort
from PIL import Image
from pymatting import estimate_alpha_cf, estimate_foreground_ml
from scipy import ndimage as ndi
HERE = pathlib.Path(__file__).resolve().parent
im = Image.open(HERE / (sys.argv[3] if len(sys.argv) > 3 else "photo_apotre_amos_elite.jpg")).convert("RGB")
if len(sys.argv) > 4: im = im.crop(tuple(int(v) for v in sys.argv[4].split(",")))
elif len(sys.argv) <= 3: im = im.crop((800, 60, 1760, 1120))
W, H = im.size
s = ort.InferenceSession(sys.argv[1]); x = np.asarray(im.resize((1024, 1024), Image.BILINEAR), np.float32) / 255
x = (x - [0.485, 0.456, 0.406]).transpose(2, 0, 1)[None].astype(np.float32)
m = s.run(None, {s.get_inputs()[0].name: x})[0][0, 0]; m = (m - m.min()) / (m.max() - m.min() + 1e-8)
m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)) / 255.
# on ne garde que le plus grand objet (l'Apôtre) et on coupe sous la tête du public au premier plan
lab, n = ndi.label(m > .5); sizes = ndi.sum(m > .5, lab, range(1, n + 1)); keep = lab == (1 + int(np.argmax(sizes))); keep = ndi.binary_fill_holes(keep)
m = np.where(ndi.binary_dilation(keep, iterations=8), m, 0)
fg = ndi.binary_erosion(m > 0.9, iterations=4); bg = ~ndi.binary_dilation(m > 0.1, iterations=6)
tri = np.full((H, W), 0.5); tri[fg] = 1; tri[bg] = 0
a = estimate_alpha_cf(np.asarray(im) / 255., tri); f = estimate_foreground_ml(np.asarray(im) / 255., a)
o = np.dstack([f, a]); res = Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8), "RGBA"); res.save(sys.argv[2]); print(res.size, res.getbbox())
