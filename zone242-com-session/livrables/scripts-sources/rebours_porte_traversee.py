# Affiche J-1 Nuit de la Traversée : le groupe marche vers la porte ouverte sur 2027 (4:5). Usage : python rebours_porte_traversee.py <sortie>
# Ciel : photo réelle Pexels 1431822. Décor et groupe : image générée, rééclairée ici en contre-jour. Texte gravé dans les marches.
import sys, pathlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).resolve().parent; A = H / "carrousel_traversee_assets"; U = A.as_uri(); M = (H.parents[2] / "zone242-motion-3d/assets/fonts").as_uri()
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
W, HH, K, DY = 2160, 2700, 2160 / 1024, 116
lire = lambda f: np.asarray(Image.open(A / f).convert("RGB")).astype(np.float32) / 255
def pose(im, itp=cv2.INTER_CUBIC, bord=cv2.BORDER_REFLECT): return cv2.warpAffine(im, np.float32([[K, 0, 0], [0, K, DY]]), (W, HH), flags=itp, borderMode=bord)
G = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
lum = lambda x: (x * np.float32([.3, .59, .11])).sum(-1, keepdims=True)
S = np.clip(pose(lire("porte_source.png")), 0, 1)
P = np.clip(pose(np.asarray(Image.open(A / "porte_masque_groupe.png")).astype(np.float32) / 255, bord=cv2.BORDER_CONSTANT), 0, 1); P = np.clip((P - .3) / .5, 0, 1)
Y, X = np.mgrid[0:HH, 0:W].astype(np.float32); xs, ys = X / K, (Y - DY) / K
# ouverture de la porte
O = ((np.abs(xs - 511) < 181) & (ys > 255) & (ys < 870)) | ((ys <= 256) & ((xs - 511) ** 2 + (ys - 347) ** 2 < 203 ** 2) & (np.abs(xs - 511) < 181))
O = G(O.astype(np.float32), 1.6)[..., None]
# --- décor : or et marbre moins saturés, ombres plus denses
D = lum(S) + (S - lum(S)) * .78; D = np.clip(D, 0, 1) ** 1.10 * np.float32([1.02, .90, .87])
D *= (1 - .45 * np.clip((np.abs(X - W / 2) / (W / 2)) ** 2.2, 0, 1))[..., None]
# --- ciel réel
c = lire("ciel_rayons.jpg"); h, w = c.shape[:2]; ch, cw = round(730 * K), round(366 * K); k = ch / h; c = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
x0 = int((c.shape[1] - cw) * .52); c = c[:ch, x0:x0 + cw]; c = lum(c) + (c - lum(c)) * .34
v = np.linspace(0, 1, ch, dtype=np.float32)[:, None, None]
c = c * (np.float32([1.06, .94, .96]) * (1 - v) + np.float32([1.28, 1.02, .88]) * v) * (.80 + .42 * v)
C = np.zeros_like(S); oy, ox = round(142 * K + DY), round(328 * K); C[oy:oy + ch, ox:ox + cw] = c
soleil = np.exp(-(((xs - 511) / 190) ** 2 + ((ys - 800) / 150) ** 2))[..., None]
C = 1 - (1 - np.clip(C, 0, 1)) * (1 - soleil * np.float32([.92, .80, .58]))
# --- grand « 1 »
un = Image.new("L", (W, HH), 0); f = ImageFont.truetype(str(A / "BigShoulders-Bold.ttf"), 1000); b = f.getbbox("1"); t = Image.new("L", (b[2] - b[0], b[3] - b[1]), 0); ImageDraw.Draw(t).text((-b[0], -b[1]), "1", font=f, fill=255)
un.paste(t.resize((420, 1240), Image.LANCZOS), (858, 560)); u = G(np.asarray(un).astype(np.float32) / 255, 1.0)
u *= np.clip((1800 - Y) / 420, 0, 1) ** .8
C = C * (1 - .38 * G(u, 26)[..., None]); C = C * (1 - u[..., None]) + u[..., None] * np.float32([1, .985, .95])
I = D * (1 - O) + C * O
# --- halo de la porte qui déborde sur le décor
hal = G((C * O), 60) * .34 + G((C * O), 190) * .40
I = 1 - (1 - np.clip(I, 0, 1)) * (1 - np.clip(hal, 0, .85) * (1 - .75 * O))
# --- ombres portées du groupe sur les marches (vers nous)
pied = 872 * K + DY; src = P[int(pied - 520):int(pied)][::-1]; ht = 900; om = np.zeros((HH, W), np.float32); r = cv2.resize(src, (W, ht)); fin = min(HH, int(pied) + ht); om[int(pied):fin] = r[:fin - int(pied)]
dist = np.clip((Y - pied) / ht, 0, 1); el = 1 + dist * .55; om = cv2.remap(om, (X - W / 2) / el + W / 2, Y, cv2.INTER_LINEAR); om = G(om, 5) * (1 - dist) + G(om, 26) * dist
# --- texte gravé dans les marches : perspective, puis relief et matière du marbre
def ligne(txt, corps, esp):
    f = ImageFont.truetype(str(A / "BigShoulders-Bold.ttf"), corps); wd = [f.getlength(z) + esp for z in txt]; im = Image.new("L", (int(sum(wd) - esp) + 8, int(corps * 1.25)), 0); d = ImageDraw.Draw(im); x = 4
    for z, q in zip(txt, wd): d.text((x, 0), z, font=f, fill=255); x += q
    b = im.getbbox(); return np.asarray(im.crop(b)).astype(np.float32) / 255
def poser(m, y0, y1, l0, l1):
    h, w = m.shape; q = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32([[W / 2 - l0, y0], [W / 2 + l0, y0], [W / 2 + l1, y1], [W / 2 - l1, y1]]))
    return cv2.warpPerspective(m, q, (W, HH), flags=cv2.INTER_AREA)
T = np.maximum(poser(ligne("JOUR", 500, 26), 2008, 2252, 352, 432), poser(ligne("AVANT LA TRAVERSÉE", 300, 18), 2284, 2420, 600, 690))
gris = lum(I)[..., 0]; detail = np.clip(gris / (G(gris, 34) + .02), .35, 2.6); arete = np.clip((lum(S)[..., 0] - G(lum(S)[..., 0], 14)) * 3.2, 0, 1)
usure = np.clip(.86 + .5 * (G(np.random.default_rng(4).random((HH, W)).astype(np.float32), 5) - .5) * 9, .55, 1)
or_ = np.float32([1.0, .76, .47]) * (.94 + .26 * np.clip((Y - 2250) / 60, 0, 1))[..., None] * (np.clip(detail, .62, 1.7) ** .7)[..., None]
Tm = (T * usure * (1 - .85 * arete))[..., None]
haut = np.clip(T - np.roll(T, 5, 0), 0, 1); bas = np.clip(np.roll(T, 4, 0) - T, 0, 1)  # creux : ombre sous le bord haut, reflet sous le bord bas
I = I * (1 - Tm) + np.clip(or_, 0, 1) * Tm
I *= (1 - .75 * G(haut, 1.4))[..., None]; I += (G(bas, 1.2) * .30)[..., None] * np.float32([1, .85, .6])
I *= (1 - .40 * om * (Y > pied) * np.clip(1.25 - dist, 0, 1))[..., None]
# --- groupe en contre-jour : habits lisibles mais sombres, liseré de lumière, lumière qui mange les bords
g = lum(S) + (S - lum(S)) * .70; g = np.clip(g, 0, 1) ** 1.35 * .40
bord = np.clip(P - G(P, 3.2) * .98, 0, 1) * np.clip(P * 1.4 - .4, 0, 1); ha = np.clip((ys - 640) / 230, 0, 1)
g += (np.clip(bord * 2.6, 0, 1) * (1 - .75 * ha))[..., None] * np.float32([1, .86, .64]) * .50
g = 1 - (1 - np.clip(g, 0, 1)) * (1 - G(C * O, 16) * (1 - G(P, 9))[..., None] * .38)
g = 1 - (1 - g) * (1 - np.float32([.045, .034, .028]))
p = G(P, .9)[..., None]; I = I * (1 - p) + g * p
# --- optique : diffusion, vignettage, grain
I = np.clip(I, 0, 1); I = 1 - (1 - I) * (1 - G(np.clip(I - .72, 0, 1), 22) * .55)
I[:, :] *= (1 - .55 * np.clip(1 - Y / 520, 0, 1) ** .8)[..., None]; I *= (1 - .45 * np.clip((Y - 2440) / 260, 0, 1))[..., None]
n = np.random.default_rng(1).normal(0, 1, (HH, W)).astype(np.float32); I += (G(n, .9) * .032 * (1 - .5 * lum(I)[..., 0]))[..., None]
Image.fromarray((np.clip(I, 0, 1) * 255).astype(np.uint8)).save(H / "_s.png")
F = "".join(f"@font-face{{font-family:Mo;font-weight:{w};src:url('{M}/montserrat-latin-{w}-normal.woff2')}}" for w in (600, 700, 800))
ic = lambda p: f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#f0d3a0" stroke-width="1.8">{p}</svg>'
cal = ic('<rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10H21M8 2.5V7M16 2.5V7"/>'); hor = ic('<circle cx="12" cy="12" r="9"/><path d="M12 6.5V12L15.8 14.2"/>'); pin = ic('<path d="M12 22S5 15 5 9.5a7 7 0 0 1 14 0C19 15 12 22 12 22Z"/><circle cx="12" cy="9.5" r="2.6"/>')
html = f"""<meta charset=utf-8><style>{F}*{{margin:0;box-sizing:border-box}}.a{{position:absolute}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Mo}}
.i{{display:flex;align-items:center;gap:11px;color:#fff1d6;font-weight:700;font-size:18px;line-height:1.3;white-space:nowrap}}.i b{{font-weight:800;font-size:22px}}</style>
<img class="a" src="_s.png" style="left:0;top:0;width:1080px">
<img class="a" src="{U}/titre_dore.png" style="left:370px;top:26px;width:366px;filter:saturate(.85) drop-shadow(0 5px 14px #000c)">
<img class="a" src="{U}/logo.png" style="left:44px;top:38px;height:104px">
<div class="a" style="left:40px;top:1232px;width:1000px;height:78px;background:#1d060ab8;border:1.5px solid #c9a263;display:flex;align-items:center;justify-content:space-around;padding:0 10px">
<div class="i">{cal}<div><b>JEUDI 31 DÉC.</b><br>2026</div></div><div class="i">{hor}<div><b>21H30</b><br>À L’AUBE</div></div><div class="i">{pin}<div><b>ZONE 242</b><br>Sikècodji, rue de Golf.FM</div></div></div>
<div class="a" style="left:0;top:1318px;width:1080px;text-align:center;font-weight:600;font-size:17.5px;color:#f7e6d2">contact.zone242@gmail.com &nbsp;|&nbsp; 0141627777</div>"""
f = H / "_p.html"; f.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"]); q = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    q.goto(f.as_uri()); q.evaluate("document.fonts.ready.then(()=>1)"); q.wait_for_timeout(300); q.screenshot(path=str(OUT / "Rebours_Porte_Traversee_J-1_2160x2700.png")); b.close()
for x in ("_p.html", "_s.png"): (H / x).unlink()
