# Prépare les éléments réalistes. Usage : python tools/elements.py <dossier des photos Pexels HD>
import sys, shutil, pathlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
R = pathlib.Path(__file__).resolve().parents[1]; A = R/"assets"; O = R.parent; AF = O/"spot-nuit-traversee-reels/assets"; CA = O/"zone242-com-session/livrables/scripts-sources/carrousel_traversee_assets"; P = pathlib.Path(sys.argv[1])
# montre (Pexels 325845) : on efface la trotteuse et la grande aiguille, puis on découpe le boîtier
im = Image.open(P/"325845_hd.jpg").convert("RGB").crop((520, 440, 1660, 1560)); k = 1140/980; g = np.asarray(im)[..., ::-1].copy(); m = np.zeros(g.shape[:2], np.uint8)
L = lambda a, b, w: cv2.line(m, tuple(int(v*k) for v in a), tuple(int(v*k) for v in b), 255, int(w*k))
L((560, 508), (712, 526), 5); L((498, 505), (598, 668), 9); g = cv2.inpaint(g, m, 4, cv2.INPAINT_NS)
# partie blanche du cadran : on recopie le côté gauche en miroir (axe XII-VI)
m[:] = 0; L((708, 526), (808, 545), 16); L((598, 676), (664, 780), 62); cx = int(486.5*k); mi = np.zeros_like(g); w = min(cx, g.shape[1]-cx); mi[:, cx:cx+w] = g[:, cx-w:cx][:, ::-1]
f = cv2.GaussianBlur(m, (0, 0), 3)[..., None]/255.; g = (g*(1-f)+mi*f).astype(np.uint8); im = Image.fromarray(g[..., ::-1])
s = 4; al = Image.new("L", (im.width*s, im.height*s)); d = ImageDraw.Draw(al); E = lambda cx, cy, rx, ry: d.ellipse([(cx-rx)*k*s, (cy-ry)*k*s, (cx+rx)*k*s, (cy+ry)*k*s], fill=255); E(487.5, 494, 438, 430)
al = al.resize(im.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)); im.putalpha(al); im = im.crop(al.getbbox()); im = im.resize((1500, round(1500*im.height/im.width)), Image.LANCZOS); im.save(A/"cut/montre.png"); print("montre", im.size)
# personnages de l'affiche, sans le cartouche d'informations (coupés à la taille)
g = Image.open(AF/"groupe.png"); g.crop((0, 0, 2580, 835)).crop(g.crop((0, 0, 2580, 835)).getbbox()).save(A/"cut/groupe.png")
for n in ("titre.png", "or_0.png", "or_2.png", "or_6.png", "or_7.png", "or_31.png", "or_21h30.png", "ph_louange.jpg", "ph_adoration.jpg", "ph_priere.jpg", "ph_communion.jpg"): shutil.copy(AF/n, A/n)
shutil.copy(AF/"logo.png", A/"logo_blanc.png")
for n in ("valise.png", "bras_montre.png", "gele.png"): shutil.copy(CA/n, A/"cut"/n)
for n in ("cormorant-garamond-latin-600-italic.woff2", "cormorant-garamond-latin-700-italic.woff2"): shutil.copy(CA/n, A/"polices"/n)
for f in (O/"spot-mille-plus/assets/polices").glob("*.woff2"): shutil.copy(f, A/"polices"/f.name)
# rideau de velours : plis calculés, un pan (780 × 2000)
rng = np.random.default_rng(31); W, H = 780, 2000; x = np.linspace(0, 1, W)[None]; y = np.linspace(0, 1, H)[:, None]
ph = 2*np.pi*(8.5*x+.55*np.sin(2*np.pi*x*1.3+.6)+.10*np.sin(2.2*y+3*x)); pli = .5+.5*np.sin(ph); v = .10+.62*pli**1.7+.20*np.maximum(np.sin(ph+.55), 0)**14
v *= .72+.28*np.cos((y-.42)*2.4); v += cv2.GaussianBlur(rng.normal(0, 1, (H, W)), (0, 0), sigmaX=.7, sigmaY=5)*.035; v = np.clip(v, 0, 1)
Image.fromarray(np.stack([np.interp(v, [0, .35, .75, 1], c) for c in ([18, 92, 158, 226], [1, 6, 20, 86], [6, 22, 40, 88])], 2).astype(np.uint8)).save(A/"rideau.jpg", quality=92)
# montre au poignet : zone utile
b = Image.open(A/"cut/bras_montre.png"); f = Image.new("RGB", b.size, (244, 232, 220)); f.paste(b, (0, 0), b); f.crop((420, 420, 2060, 2060)).resize((820, 820), Image.LANCZOS).save(A/"poignet.jpg", quality=92); (A/"cut/bras_montre.png").unlink()
# tailles d'affichage : allège le rendu
for n, w in (("titre.png", 1500), ("or_0.png", 300), ("or_2.png", 290), ("or_6.png", 290), ("or_7.png", 260)): i = Image.open(A/n); i.resize((w, round(w*i.height/i.width)), Image.LANCZOS).save(A/n)
(A/"or_21h30.png").unlink()
