# Détourage fin d'un sujet entier sur fond uni. Usage : python tools/detourer_fin.py <isnet.onnx> <photo> <nom> <x0,y0,x1,y1 en fractions> <hauteur de travail>
import sys, pathlib, numpy as np, cv2, onnxruntime as ort
from PIL import Image
from scipy import ndimage as ndi
from pymatting import estimate_alpha_cf, estimate_foreground_ml
A = pathlib.Path(__file__).resolve().parents[1]/"assets/cut"
im = Image.open(sys.argv[2]).convert("RGB"); b = [float(v) for v in sys.argv[4].split(",")]; im = im.crop((int(b[0]*im.width), int(b[1]*im.height), int(b[2]*im.width), int(b[3]*im.height)))
H = int(sys.argv[5]); W = round(im.width*H/im.height); x = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float64)/255
o = ort.SessionOptions(); o.intra_op_num_threads = 2; m = ort.InferenceSession(sys.argv[1], o); y = cv2.resize(x.astype(np.float32), (1024, 1024))-.5
p = m.run(None, {m.get_inputs()[0].name: y.transpose(2, 0, 1)[None]})[0][0, 0]; p = cv2.resize((p-p.min())/(p.max()-p.min()), (W, H))
s = p > .5; lb, n = ndi.label(s); s = lb == 1+np.argmax(ndi.sum(s, lb, range(1, n+1)))
trous, n = ndi.label(ndi.binary_fill_holes(s) & ~s)
for i in range(1, n+1):
    if (trous == i).sum() < .0006*H*W: s |= trous == i             # petits trous parasites ; les vrais jours (anse, bras) restent
pad = np.pad(s, ((0, 24), (0, 0)), mode="edge"); t = np.full((H, W), .5); t[ndi.binary_erosion(pad, iterations=8, border_value=1)[:H]] = 1; t[~ndi.binary_dilation(pad, iterations=10)[:H]] = 0
a = np.clip((estimate_alpha_cf(x, t)-.08)/.84, 0, 1); lb, n = ndi.label(a > .3); a *= ndi.binary_dilation(lb == 1+np.argmax(ndi.sum(a > .3, lb, range(1, n+1))), iterations=2)
f = np.clip(estimate_foreground_ml(x, a), 0, 1); r = Image.fromarray((np.dstack([f, a])*255).round().astype(np.uint8), "RGBA"); r = r.crop(r.split()[3].point(lambda v: 255 if v > 30 else 0).getbbox()); r.save(A/f"{sys.argv[3]}.png"); print(sys.argv[3], r.size)
