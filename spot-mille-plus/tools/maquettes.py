# Applique la marque Mille+ sur les maquettes (stand, sacs, gobelet, panneau) + croquis du stand + photos corporate. Usage : python tools/maquettes.py <photos>
import sys, io, pathlib, numpy as np, cv2
from PIL import Image, ImageOps
from scipy import ndimage as ndi
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parents[1]; A = P/"assets"; HD = pathlib.Path(sys.argv[1]); U = A.as_uri()
L = lambda blanc, w: f'<div style="position:relative;width:{w}px;height:{w*822/3162:.0f}px">'+"".join(f'<img src="{U}/{n}.png" style="position:absolute;left:0;top:0;width:100%">' for n in (("logo_mot_blanc" if blanc else "logo_mot"), "logo_trait", "logo_plus"))+'</div>'
css = f"<meta charset=utf-8><style>@font-face{{font-family:J;font-weight:800;src:url('{U}/polices/plus-jakarta-sans-latin-800-normal.woff2')}}@font-face{{font-family:J;font-weight:600;src:url('{U}/polices/plus-jakarta-sans-latin-600-normal.woff2')}}*{{margin:0;box-sizing:border-box}}body{{font-family:J;letter-spacing:-.05em;overflow:hidden}}</style>"
plus = lambda s, x, y, o: f'<img src="{U}/logo_plus_seul.png" style="position:absolute;width:{s}px;left:{x}px;top:{y}px;opacity:{o}">'
im = Image.open(A/"logo_plus.png"); im.crop(im.getbbox()).save(A/"logo_plus_seul.png")
pages = {"mur": (1340, 1230, f'<body style="background:linear-gradient(160deg,#1c1a80,#0f0e47 60%)"><div style="position:absolute;left:210px;top:170px">{L(1,920)}</div><div style="position:absolute;left:215px;top:470px;color:#fff;font-weight:600;font-size:62px">événements · marque · communication</div><div style="position:absolute;left:0;bottom:0;width:100%;height:60px;background:linear-gradient(90deg,#ffe95f,#a57a0a)"></div>'),
 "comptoir": (900, 800, f'<body style="background:#fff"><div style="position:absolute;left:150px;top:290px">{L(0,600)}</div><div style="position:absolute;left:0;bottom:0;width:100%;height:46px;background:linear-gradient(90deg,#ffe95f,#a57a0a)"></div>'),
 "affiche": (1800, 660, f'<body style="background:#0f0e47"><img src="{U}/ph/public.jpg" style="position:absolute;right:0;top:0;height:660px;width:1050px;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 12%,#000 62%);filter:brightness(.82) saturate(1.1)"><div style="position:absolute;left:90px;top:90px;color:#fff;font-weight:800;font-size:158px;line-height:1.02">votre marque,<br>en <span style="color:#ffd94a">grand.</span></div><div style="position:absolute;left:95px;bottom:80px">{L(1,430)}</div>'),
 "logo": (1200, 312, f'<body style="background:transparent">{L(0,1200)}')}
def ph(i, nom, w, h, cy=.5, cx=.5): ImageOps.fit(Image.open(HD/f"{i}.jpg").convert("RGB"), (w, h), Image.LANCZOS, centering=(cx, cy)).save(A/f"ph/{nom}.jpg", quality=91)
# rassemblements africains (Pexels ; lieu confirmé seulement pour Lagos, 30677714, et Abuja, 30517381) ; le 5e nombre cadre en hauteur, le 6e en largeur
for a in ((11085463,"public",2112,1188,.75),(30677714,"reunion",1400,900,.5),(33411204,"badges",1400,900,.62),(10401281,"scene",1400,900,.22),(7841498,"poignee",1400,900,.3),(21335293,"audience",1400,900,.4),(13618973,"amphi",1400,900,.6),(33411205,"congres",1000,1300,.6),(34328462,"cameras",1400,900),(33293770,"atelier",1400,900),(21335286,"salle",1400,900,.18),(30517381,"photographe",1400,900,.42)): ph(*a)
j = Image.open(HD/"2402239.jpg").convert("RGB"); j = j.crop((530, 0, 2390, 1046)).resize((2112, 1188), Image.LANCZOS); j.save(A/"ph/fete.jpg", quality=92)
R = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    for n, (w, h, x) in pages.items():
        g = b.new_page(viewport={"width": w, "height": h}); (P/"_t.html").write_text(css+x); g.goto((P/"_t.html").as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(200); R[n] = np.asarray(Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert("RGBA")).astype(np.float32)/255; g.close()
    b.close()
(P/"_t.html").unlink()
def pose(dst, src, q, mode="multiplie", masque=None):
    h, w = src.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(q)); pre = src.copy(); pre[..., :3] *= pre[..., 3:]; k = 2
    H, W = dst.shape[:2]; T = np.diag([k, k, 1.]); o = cv2.resize(cv2.warpPerspective(pre, T@M, (W*k, H*k), flags=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_AREA); a = o[..., 3:]*(1 if masque is None else masque[..., None]); c = o[..., :3]/np.maximum(o[..., 3:], 1e-4)
    base = dst[..., :3]; lum = np.clip(base/np.percentile(base[o[..., 3] > .5], 90), 0, 1.15) if mode == "multiplie" else 1
    dst[..., :3] = base*(1-a)+np.clip(c*lum, 0, 1)*a
st = np.asarray(Image.open(HD/"40987443.jpg").convert("RGB")).astype(np.float32)/255; k = 1900/1200; Q = lambda *q: [(x*k, y*k) for x, y in q]
m = np.zeros(st.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(Q((451,446),(520,440),(690,438),(751,445),(751,454),(746,456),(745,660),(520,686),(468,668),(457,652),(457,456),(451,452)))], 255); hors = 1-cv2.GaussianBlur(m, (0, 0), .9).astype(np.float32)/255
nu = st.copy(); pose(st, R["mur"], Q((274,177),(721,200),(721,583),(278,609)), masque=hors); pose(st, R["comptoir"], Q((518,462),(745,453),(744,655),(520,673)))
or_ = np.ones((50, 50, 4), np.float32); or_[..., :3] = np.array([.93, .73, .16]); pose(st, or_, Q((458,457),(517.5,462),(519.5,673),(459,653)))
def f169(x, nom): Image.fromarray((np.clip(x, 0, 1)*255).astype(np.uint8)).crop((0, 110, 1900, 1179)).resize((2112, 1188), Image.LANCZOS).save(A/f"ph/{nom}.jpg", quality=93)
f169(nu, "stand_nu"); f169(st, "stand")
g = cv2.cvtColor((nu*255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32); g = cv2.bilateralFilter(g, 7, 28, 7); e = cv2.GaussianBlur(cv2.magnitude(cv2.Sobel(g, 5, 1, 0), cv2.Sobel(g, 5, 0, 1)), (0, 0), 1); t = np.clip((e-14)/42, 0, 1)[..., None]
yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]; gr = (((xx % 48) < 1.6) | ((yy % 48) < 1.6))[..., None]*.13; o = np.array([.985, .985, 1.])*(1-gr)+np.array([.3, .35, .8])*gr; f169(o*(1-t*.9)+np.array([.06, .055, .28])*t*.9, "croquis")
pn = np.asarray(ImageOps.fit(Image.open(HD/"20856990.jpg").convert("RGB"), (2112, 1188), Image.LANCZOS)).astype(np.float32)/255; g = pn.mean(2, keepdims=True); v = np.linspace(0, 1, 1188)[:, None, None]; ciel = (1-v)*np.array([.20, .24, .62])+v*np.array([1.0, .80, .48]); sombre = np.clip((.55-g)/.3, 0, 1); pn = (g**.8*ciel*1.12)*(1-sombre)+g*np.array([.5, .5, .8])*sombre
pose(pn, R["affiche"], [(1066,556),(1934,154),(1992,614),(1069,866)], "pose"); Image.fromarray((np.clip(pn, 0, 1)*255).astype(np.uint8)).save(A/"ph/panneau.jpg", quality=93)
def objet(nom, q, avant=None, src="logo"):
    x = np.asarray(Image.open(A/f"cut/{nom}.png")).astype(np.float32)/255
    if avant: x = avant(x)
    pose(x, R[src], q); i = Image.fromarray((np.clip(x, 0, 1)*255).astype(np.uint8), "RGBA"); i.crop(i.getbbox()).save(A/f"cut/{nom}_m.png")
def tote(x):
    m = np.zeros(x.shape[:2], np.uint8); cv2.circle(m, (511, 799), 26, 255, -1); c = cv2.inpaint((x[..., :3]*255).astype(np.uint8), m, 5, cv2.INPAINT_TELEA); x = x.copy(); x[..., :3] = np.clip(c/255.*1.25, 0, 1); return x
objet("tote", [(95,452),(475,452),(475,551),(95,551)], tote)
objet("homme_sac", [(196,930),(586,926),(588,1027),(201,1032)])
objet("gobelet", [(62,215),(244,215),(238,262),(66,262)])
def sac(x):
    x = x[:, 455:].copy(); c = x[..., :3].mean(2); t = (np.abs(c-.855) < .03) & (np.arange(x.shape[0])[:, None] < 105); t = ndi.binary_opening(t, iterations=4); x[..., 3] *= 1-ndi.binary_dilation(t, iterations=5); return x
objet("sac", [(55,330),(355,330),(355,408),(55,408)], sac)
