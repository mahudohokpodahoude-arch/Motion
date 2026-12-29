# Détourage soigné du personnage d'ouverture (Pexels 7821736) : chemise blanche protégée, bords calculés finement.
# Usage : python tools/detourer_costume.py <photo recadrée 1692x2400> <isnet.onnx>
import sys, pathlib, numpy as np, cv2, onnxruntime as ort
from PIL import Image
from scipy import ndimage as ndi
from pymatting import estimate_alpha_cf, estimate_foreground_ml
A = pathlib.Path(__file__).resolve().parents[1]/"assets/cut"; K = .7
im = Image.open(sys.argv[1]).convert("RGB"); W, H = round(im.width*K), round(im.height*K); x = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float64)/255
o = ort.SessionOptions(); o.intra_op_num_threads = 4; m = ort.InferenceSession(sys.argv[2], o); y = cv2.resize(x.astype(np.float32), (1024, 1024))-.5
p = m.run(None, {m.get_inputs()[0].name: y.transpose(2, 0, 1)[None]})[0][0, 0]; p = cv2.resize((p-p.min())/(p.max()-p.min()), (W, H), interpolation=cv2.INTER_LINEAR)
P = [[(738,846),(750,885),(764,900),(748,914),(726,922),(720,912),(726,888),(733,862)], [(764,900),(880,795),(985,735),(1028,700),(1036,689),(1046,690),(1055,714),(1020,727),(960,778),(900,838),(810,953),(775,915)],
     [(742,912),(812,950),(745,1037),(752,985)], [(530,2215),(545,2160),(612,2095),(656,2262),(560,2245)]]
ch = np.zeros((H*4, W*4), np.uint8)
for q in P: cv2.fillPoly(ch, [np.int32(np.array(q)*K*4)], 255)
ch = cv2.resize(ch, (W, H), interpolation=cv2.INTER_AREA).astype(np.float64)/255
s = ndi.binary_fill_holes((p > .5) | (ch > .5)); lb, n = ndi.label(s); s = lb == 1+np.argmax(ndi.sum(s, lb, range(1, n+1)))
pad = np.pad(s, ((0, 20), (0, 0)), mode="edge")                      # le bas de la photo n'est pas un bord
dans = ndi.binary_erosion(pad, iterations=7, border_value=1)[:H]; hors = ~ndi.binary_dilation(pad, iterations=8)[:H]
t = np.full((H, W), .5); t[dans] = 1; t[hors] = 0; t[ch > .98] = 1
a = estimate_alpha_cf(x, t); a = np.clip((a-.10)/.82, 0, 1); mur = np.median(x[:int(H*.1), :int(W*.25)].reshape(-1, 3), 0); d = np.abs(x-mur).max(2); a = np.where(dans, a, a*np.clip((d-.10)/.14, 0, 1)); a = np.maximum(a, ch)   # tout ce qui a la couleur du mur part, sauf la chemise
lb, n = ndi.label(a > .3); a *= ndi.binary_dilation(lb == 1+np.argmax(ndi.sum(a > .3, lb, range(1, n+1))), iterations=2)
f = np.clip(estimate_foreground_ml(x, a), 0, 1)
tete = np.zeros((H, W), np.uint8); cv2.fillPoly(tete, [np.int32(np.array([(560,0),(1200,0),(1200,640),(1060,690),(985,735),(880,795),(764,900),(700,860),(560,700)])*K)], 1); tete = cv2.GaussianBlur(tete.astype(np.float64), (0, 0), 2)
l = f.mean(2); rb = cv2.GaussianBlur(f[..., 0]-f[..., 2], (0, 0), 2.5); w = (np.clip((.62-l)/.08, 0, 1)*np.clip((.19-rb)/.05, 0, 1)*(1-tete))[..., None]; f = f*(1-w)+w*(l[..., None]*np.array([.97, .985, 1.08]))   # reflet vert du costume neutralisé, visage exclu
r = Image.fromarray((np.dstack([np.clip(f, 0, 1), a])*255).round().astype(np.uint8), "RGBA"); r = r.crop(r.split()[3].point(lambda v: 255 if v > 30 else 0).getbbox()); r.save(A/"costume.png"); print(r.size)
