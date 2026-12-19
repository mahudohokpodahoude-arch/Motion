# Affiche « Femme, foi et finances » : Pélagie remplacée par Pasteure Anne-Laure, jeudi 17 décembre, 22h (en ligne).
# Usage : python affiche_ffm_anne.py <affiche_origine.png> <sortie.png>
import sys, pathlib, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
HERE = pathlib.Path(__file__).resolve().parent; R = HERE.parents[2]
src, out = sys.argv[1], sys.argv[2]
P = Image.open(src).convert("RGB"); W, H = P.size; A = np.asarray(P).astype(float)
yy, xx = np.mgrid[0:H, 0:W]

def fit_bg(box, bgmask_fn, deg=3, excl=None):
    x0, y0, x1, y1 = box
    sub = A[y0:y1, x0:x1]; ok = bgmask_fn(sub)
    if excl is not None: ok &= ~excl[y0:y1, x0:x1]
    ys, xs = np.nonzero(ok); sel = np.random.RandomState(0).choice(len(ys), min(60000, len(ys)), replace=False)
    ys, xs = ys[sel], xs[sel]; cols = sub[ys, xs]
    def basis(x, y):
        u, v = (x - x0) / (x1 - x0), (y - y0) / (y1 - y0)
        return np.stack([u**i * v**j for i in range(deg + 1) for j in range(deg + 1 - i)], -1)
    B = basis(xs, ys); keep = np.ones(len(xs), bool)
    for _ in range(3):
        coef = np.linalg.lstsq(B[keep], cols[keep], rcond=None)[0]
        res = np.abs(B @ coef - cols).max(1); keep = res < 22
    def pred(X, Y): return np.clip(basis(X, Y) @ coef, 0, 255)
    return pred

def poly_mask(pts, blur=3):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    return m.filter(ImageFilter.GaussianBlur(blur)) if blur else m

# ---------- 1. effacer Pélagie
redbg = lambda s: (s[..., 0] > 200) & (s[..., 1] < 135) & (s[..., 2] < 85)
box = (1300, 1560, 2944, 2860)
pel = [(1900,1668),(1780,1706),(1700,1790),(1650,1890),(1640,2010),(1660,2120),(1690,2200),(1640,2282),(1600,2306),(1500,2410),(1396,2520),(1396,2700),(1420,2860),
       (2230,2860),(2318,2700),(2330,2516),(2440,2514),(2444,2450),(2360,2340),(2300,2200),(2240,2120),(2230,2030),(2170,1890),(2090,1760),(2000,1688)]
mpel = poly_mask(pel, 2)
excl = np.asarray(mpel) > 0
def row_bg(x_lo, x_hi, y0, y1):
    """couleur du fond rouge par ligne, médiane des pixels « fond » dans [x_lo, x_hi]"""
    out = np.full((y1 - y0, 3), np.nan)
    for i, y in enumerate(range(y0, y1)):
        row = A[y, x_lo:x_hi]; ok = redbg(row[None])[0] & ~excl[y, x_lo:x_hi]
        if ok.sum() > 25: out[i] = np.median(row[ok], 0)
    idx = np.arange(len(out)); good = ~np.isnan(out[:, 0])
    for c in range(3): out[:, c] = np.interp(idx, idx[good], out[good, c])
    return ndi.gaussian_filter1d(out, 8, axis=0)
Lc = row_bg(1260, 1640, box[1], box[3]); Rc = row_bg(2380, 2944, box[1], box[3])
def pred(X, Y):
    t = np.maximum(np.clip((X - 1500) / 900., 0, 1), np.clip((Y - 2300) / 150., 0, 1))[..., None]; i = (Y - box[1]).astype(int)
    return Lc[i] * (1 - t) + Rc[i] * t
Xs = xx[box[1]:box[3], box[0]:box[2]]; Ys = yy[box[1]:box[3], box[0]:box[2]]
fill = pred(Xs, Ys)
# bas de l'affiche : dégradé vertical rouge → orange relevé dans les zones de fond propres
ky = [2300, 2520, 2700, 2760, 2830, 2860]; kc = np.array([[214,60,18],[214,60,18],[215,62,20],[231,55,17],[244,60,16],[246,62,16]], float)
prof = np.stack([np.interp(Ys[:, 0], ky, kc[:, c]) for c in range(3)], -1)[:, None, :]
wl = np.clip((Ys - 2220) / 90., 0, 1)[..., None]
fill = fill * (1 - wl) + prof * wl
base = A.copy(); m = (np.asarray(mpel) / 255.)[box[1]:box[3], box[0]:box[2], None]
base[box[1]:box[3], box[0]:box[2]] = base[box[1]:box[3], box[0]:box[2]] * (1 - m) + fill * m
Image.fromarray(base.astype(np.uint8)).save("/tmp/ff/step1.png")

# ---------- 2. Anne-Laure à la place
an = Image.open(HERE / "anne_nomic.png").convert("RGBA")
# buste élargi sous le cou (visage inchangé) pour retrouver l'envergure d'épaules de la personne remplacée
PAD, CX, GROW = 170, 440, 0.26
src_a = np.asarray(an).astype(float); src_a[..., :3] *= src_a[..., 3:4] / 255.            # alpha prémultiplié
hh, ww = src_a.shape[:2]; wide = np.zeros((hh, ww + 2 * PAD, 4))
for y in range(hh):
    t = np.clip((y - 480) / 300., 0, 1); f = 1 + GROW * (t * t * (3 - 2 * t))
    xo = np.arange(ww + 2 * PAD); xs = CX + (xo - PAD - CX) / f
    for c in range(4): wide[y, :, c] = np.interp(xs, np.arange(ww), src_a[y, :, c], left=0, right=0)
al = wide[..., 3:4]; wide[..., :3] = np.where(al > 1, wide[..., :3] / np.maximum(al, 1) * 255., 0)
an = Image.fromarray(np.clip(wide, 0, 255).astype(np.uint8), "RGBA")
S = 0.95; an = an.resize((round(an.width * S), round(an.height * S)), Image.LANCZOS)
AX, AY = 1556 - round(PAD * S), 1638
aa = np.asarray(an).astype(float); ah, aw = aa.shape[:2]
fade = np.clip((2770 - (AY + np.arange(ah))) / 70., 0, 1)[:, None]   # fondu sous la plaque
alpha = aa[..., 3:4] / 255. * fade[..., None]
cx = np.clip((2325 - (AX + np.arange(aw))) / 20., 0, 1)[None, :, None]      # pas au-delà de la plaque de Huldah
low = ((AY + np.arange(ah)) >= 2515)[:, None, None]
alpha = alpha * np.where(low, cx, 1.0)
y0, x0 = AY, AX
reg = base[y0:y0 + ah, x0:x0 + aw]
base[y0:y0 + ah, x0:x0 + aw] = reg * (1 - alpha) + aa[..., :3] * alpha
Image.fromarray(base.astype(np.uint8)).save("/tmp/ff/step2.png")

# ---------- 3. plaque « PASTEURE » à la place de « PROPHÉTESSE »
NAVY = (1, 45, 82); CREAM = (242, 238, 230)
plaque = [(1510, 2535), (2220, 2492), (2250, 2693), (1485, 2708)]
mp = np.asarray(poly_mask(plaque, 1)) / 255.
nav = np.zeros_like(base); nav[:] = NAVY
base = base * (1 - mp[..., None]) + nav * mp[..., None]
def cream_alpha(box, lo=60, hi=210):
    x0, y0, x1, y1 = box; sub = A[y0:y1, x0:x1]
    return np.clip((sub.min(2) - lo) / (hi - lo), 0, 1)
pa = cream_alpha((925, 2545, 1365, 2685))
ys_, xs_ = np.nonzero(pa > .5); pa = pa[ys_.min():ys_.max() + 1, xs_.min():xs_.max() + 1]
ph, pw = pa.shape; cx0, cy0 = 1862 - pw // 2, 2613 - ph // 2
reg = base[cy0:cy0 + ph, cx0:cx0 + pw]; base[cy0:cy0 + ph, cx0:cx0 + pw] = reg * (1 - pa[..., None]) + np.array(CREAM) * pa[..., None]

# ---------- 4. « ANNE-LAURE » avec les lettres de l'affiche
NY0, NY1 = 2708, 2836
def glyphs(x0, x1, lo=175, hi=220):
    al = cream_alpha((x0, NY0, x1, NY1), lo, hi); cols = (al > .5).sum(0) > 0
    runs, st = [], None
    for i, c in enumerate(cols):
        if c and st is None: st = i
        if not c and st is not None: runs.append((st, i)); st = None
    if st is not None: runs.append((st, len(cols)))
    return [(al[:, a:b], x0 + a, x0 + b) for a, b in runs]
gP = glyphs(1695, 2040); gH = glyphs(2430, 2770); gE = glyphs(895, 1400)
Ag, Ng, Eg, Lg, Ug, Rg = gP[3][0], gE[6][0], gE[8][0], gP[2][0], gH[1][0], gE[4][0]
seq = [Ag, Ng, Ng, Eg, "-", Lg, Ag, Ug, Rg, Eg]; GAP = 13
tot = sum((g.shape[1] if not isinstance(g, str) else 34 + 6) for g in seq) + GAP * (len(seq) - 1)
nx = 1862 - tot // 2
for g in seq:
    if isinstance(g, str):                       # trait d'union
        w, a = 34, np.zeros((NY1 - NY0, 34)); a[(NY1 - NY0) // 2 - 5:(NY1 - NY0) // 2 + 11, 3:31] = 1.0; a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))) / 255.; nx += 3
    else: a = g; w = a.shape[1]
    r = base[NY0:NY1, nx:nx + w]; base[NY0:NY1, nx:nx + w] = r * (1 - a[..., None]) + np.array(CREAM) * a[..., None]
    nx += w + GAP + (3 if isinstance(g, str) else 0)

# ---------- 5. effacer : date « SAMEDI 28 / 15H00 », logo WZW, infos du week-end (bas)
def heal(img, hole):
    """comble `hole` (bool) par diffusion multi-échelle des pixels connus alentour"""
    known = (~hole).astype(float); out = img.copy(); filled = ~hole
    res = np.zeros_like(img); wsum = np.zeros(hole.shape)
    for sg in (3, 6, 12, 24, 48, 96, 160, 260, 400):
        num = np.stack([ndi.gaussian_filter(img[..., c] * known, sg) for c in range(3)], -1); den = ndi.gaussian_filter(known, sg)
        est = num / np.maximum(den, 1e-6)[..., None]; use = hole & ~filled & (den > .03)
        out[use] = est[use]; filled |= use
    rest = ~filled
    if rest.any():
        idx = ndi.distance_transform_edt(rest, return_distances=False, return_indices=True); out[rest] = out[idx[0][rest], idx[1][rest]]
    return out
def rect(x0, y0, x1, y1):
    m = np.zeros((H, W), bool); m[y0:y1, x0:x1] = True; return m
def dil(m, r): return ndi.binary_dilation(m, iterations=r)
white = A.min(2) > 185
txt = rect(250, 1990, 900, 2400) & white & ~rect(270, 2020, 390, 2120)           # texte blanc, on garde la puce
rows = np.nonzero(txt.any(1))[0]; cols = np.nonzero(txt.any(0))[0]
sam = txt & rect(0, 0, W, 2125); hr = txt & rect(0, 2125, W, H)
bx = lambda m: (np.nonzero(m.any(0))[0][[0, -1]], np.nonzero(m.any(1))[0][[0, -1]])
(sx, sy), (hx, hy) = bx(sam), bx(hr)
logo = rect(2150, 120, 2780, 480)
bottom = rect(480, 3080, 1040, 3510) | rect(1300, 3050, 2460, 3610)
hole = dil(txt, 9) | logo | bottom
hole_a = hole & ~(np.asarray(Image.fromarray((np.zeros((H, W)) ).astype(np.uint8))) > 0)
base = heal(base, hole_a)

# ---------- 6. nouveaux textes (mêmes polices que l'affiche : Bebas Neue / Anton)
from playwright.sync_api import sync_playwright
TMP = pathlib.Path("/tmp/ff/_fonts"); TMP.mkdir(parents=True, exist_ok=True)
shutil.copy(R / "week-end-en-chiffres-reels/assets/bebas-neue-latin-400-normal.woff2", TMP / "bebas.woff2")
shutil.copy(R / "generique-essentiel-message/assets/anton-latin-400-normal.woff2", TMP / "anton.woff2")
def render_texts(items):
    imgs = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 3000, "height": 700})
        for txt, font, ls, glow in items:
            html = f"""<!doctype html><style>@font-face{{font-family:Bb;src:url(bebas.woff2)}}@font-face{{font-family:An;src:url(anton.woff2)}}
            body{{margin:0;background:transparent}}div{{position:absolute;left:100px;top:100px;white-space:pre;color:#fff;font-family:{font};font-size:300px;line-height:1.1;letter-spacing:{ls}em;
            {'text-shadow:0 0 40px rgba(255,255,255,.55),0 0 90px rgba(255,255,255,.3);' if glow else ''}}}</style><div>{txt}</div>"""
            f = TMP / "t.html"; f.write_text(html); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=str(TMP / "t.png"), omit_background=True); imgs.append(Image.open(TMP / "t.png").convert("RGBA").copy())
        b.close()
    return imgs
def put(img, cap_h, left=None, top=None, right=None, color=None):
    """colle `img` mise à l'échelle pour que la hauteur de capitales (cœur opaque) vaille cap_h ; `top` = haut des capitales"""
    a = np.asarray(img)[..., 3]; core = a > 235; ys, xs = np.nonzero(core); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    k = cap_h / (y1 - y0); im2 = img.resize((round(img.width * k), round(img.height * k)), Image.LANCZOS)
    X0, Y0, X1 = x0 * k, y0 * k, x1 * k
    px = (left - X0) if left is not None else (right - X1); py = top - Y0
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.alpha_composite(im2, (round(px), round(py)))
    return layer
t1, t2, t3, t4a, t4b = render_texts([("JEUDI 17", "Bb", .02, False), ("22H00", "An", .0, False), ("DÉCEMBRE 2026 · EN LIGNE", "Bb", .03, False), ("WEBINAIRE", "Bb", .05, True), ("ZONE WOMEN", "Bb", .05, True)])
layers = [put(t1, 89, left=423, top=2012), put(t2, 209, left=298, top=2122), put(t3, 38, left=300, top=2372),
          put(t4a, 128, right=2700, top=185), put(t4b, 128, right=2700, top=350)]
canvas = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
for L in layers: canvas.alpha_composite(L)
canvas.convert("RGB").save(out, quality=95); print("ok", out)
