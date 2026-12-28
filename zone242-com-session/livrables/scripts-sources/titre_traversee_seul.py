# Retire les personnages de l'affiche officielle et redessine le bas des lettres qu'ils cachaient -> carrousel_traversee_assets/decor_titre.jpg
import pathlib, numpy as np, cv2
from PIL import Image
from scipy.interpolate import PchipInterpolator
A = pathlib.Path(__file__).resolve().parent / "carrousel_traversee_assets"
im = np.asarray(Image.open(A / "affiche_officielle.webp").convert("RGB")).astype(np.float32)[:2100]
H, W = im.shape[:2]; F = 3280 / 1295; q = F / 2
T = lambda P: np.array([((150 * 2 + x) * q, (385 * 2 + y) * q) for x, y in P], np.float32)      # repère de travail : 2 px par unité
def poly(ps):
    m = np.zeros((H, W), np.uint8)
    for p in ps: cv2.fillPoly(m, [np.round(T(p) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    return m
tetes = [[(230,480),(236,430),(258,392),(300,374),(345,368),(392,381),(430,408),(446,450),(448,500),(230,500)],
 [(541,500),(538,400),(545,358),(568,332),(620,323),(668,332),(694,363),(697,400),(706,450),(712,500)],
 [(936,500),(936,430),(946,388),(984,369),(1030,365),(1073,382),(1094,418),(1106,470),(1106,500)],
 [(1218,500),(1224,458),(1272,422),(1287,378),(1307,342),(1348,331),(1410,311),(1448,331),(1504,372),(1539,428),(1542,500)],
 [(1676,500),(1678,448),(1696,418),(1706,383),(1743,362),(1802,360),(1844,382),(1857,430),(1857,500)],
 [(-60,482),(2050,482),(2050,1000),(-60,1000)], [(840,-690),(1160,-690),(1160,-362),(840,-362)]]   # corps, puis ancien logo
m = poly(tetes) > 0
# fond : on ne reprend que les pixels sombres voisins (ni or, ni personnage)
ok = (~cv2.dilate(m.astype(np.uint8), np.ones((9, 9))).astype(bool)) & (cv2.dilate(((im[...,0]>150)|(im[...,1]>100)).astype(np.uint8),np.ones((13,13)))==0)
z = 8; sz = (W // z, H // z); okz = cv2.resize(ok.astype(np.float32), sz, interpolation=cv2.INTER_AREA); fz = cv2.resize(im * ok[..., None], sz, interpolation=cv2.INTER_AREA)
n = cv2.GaussianBlur(okz, (0, 0), 1.5); c = np.where((okz > .4)[..., None], cv2.GaussianBlur(fz, (0, 0), 1.5) / np.maximum(n, 1e-3)[..., None], 0)
pre = cv2.inpaint(np.clip(c, 0, 255).astype(np.uint8), (okz <= .4).astype(np.uint8), 12, cv2.INPAINT_TELEA).astype(np.float32)
# lissage harmonique : le halo s'éteint en douceur sous les lettres, sans contour de tête
fixe = (okz > .4)[..., None]; fill = cv2.GaussianBlur(pre, (0, 0), 12) * (~fixe) + pre * fixe
for _ in range(500): fill = np.where(fixe, pre, cv2.blur(fill, (7, 7)))
fait = np.ones_like(okz)
fill = cv2.resize(cv2.GaussianBlur(fill / np.maximum(fait, 1e-4)[..., None], (0, 0), 1.2), (W, H), interpolation=cv2.INTER_CUBIC) + np.random.default_rng(1).normal(0, 1.2, (H, W, 1))
a = np.clip(cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8), np.ones((9, 9))).astype(np.float32), (0, 0), 3) , 0, 1); a = np.maximum(a, m)[..., None]; out = im * (1 - a) + fill * a
# pièces dorées manquantes
def trait(pts):
    p = np.array(pts, float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]; u = np.linspace(0, t[-1], 160)
    from scipy.interpolate import CubicSpline
    x, y = CubicSpline(t, p[:, 0])(u), CubicSpline(t, p[:, 1])(u); w = PchipInterpolator(t, p[:, 2])(u) / 2; dx, dy = np.gradient(x), np.gradient(y); L = np.hypot(dx, dy)
    return list(zip(x - dy / L * w, y + dx / L * w)) + list(zip(x + dy / L * w, y - dx / L * w))[::-1]
pieces = [trait([(1285,330,44),(1335,390,40),(1400,434,28),(1470,455,26),(1535,460,26),(1620,462,25),(1700,454,24),(1790,422,26),(1846,372,22),(1868,314,3)]),
 trait([(575,310,40),(622,368,40),(668,408,32),(718,430,18),(780,424,3)]),
 trait([(1488,285,58),(1476,340,46),(1434,373,30),(1390,365,22),(1360,332,14),(1351,290,3)]),
 [(300,340),(388,340),(392,372),(398,384),(340,402),(290,425),(240,452),(192,470),(232,430),(266,385)],
 [(655,330),(676,330),(664,362),(688,383),(610,383),(638,362)], [(1500,366),(1545,366),(1562,384),(1496,384)], [(1690,335),(1756,335),(1772,352),(1858,340),(1842,372),(1830,385),(1674,385),(1690,366)], [(980,364),(1100,364),(1100,385),(1000,385)]]
lut = lambda s: np.stack([np.interp(s, [0, .35, .6, .85, 1], v) for v in ([120, 190, 232, 246, 255], [70, 132, 184, 218, 240], [12, 36, 84, 140, 190])], 2)
zone = cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8), np.ones((23, 23))).astype(np.float32), (0, 0), 3)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = xx / q - 300, yy / q - 770        # coordonnées de travail
tout = cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8), np.ones((31, 31))).astype(np.float32), (0, 0), 7)
def remap(x, y): return cv2.remap(im, ((x + 300) * q).astype(np.float32), ((y + 770) * q).astype(np.float32), cv2.INTER_LINEAR)
for i, p in enumerate(pieces):
    al = poly([p]).astype(np.float32) / 255; dt = cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5)
    h = cv2.GaussianBlur(np.minimum(dt, 15), (0, 0), 2.2); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, scale=.125), cv2.Sobel(h, cv2.CV_32F, 0, 1, scale=.125)
    s = np.clip(.66 + .30 * (gx * .55 + gy * .85), 0, 1); zn = zone if i > 2 else tout
    if i == 0: zn = np.maximum(zn, np.clip((Y - 405) / 8, 0, 1))
    if i == 3: zn = np.maximum(zn, np.clip((Y - 425) / 8, 0, 1))
    coul = lut(s)
    if i == 3:
        # les facettes du T se prolongent en convergeant vers la pointe
        xl = np.interp(Y, [352, 385, 430, 470], [260, 249, 228, 190]); xr = np.interp(Y, [352, 470], [389, 400]); ys = np.minimum(Y, 352)
        coul = np.where((Y > 352)[..., None], cv2.GaussianBlur(remap(260 + (X - xl) / (xr - xl) * 129, ys), (3, 3), 0), im)
        w = np.clip(1 - dt / 13, 0, 1)[..., None] * np.clip((Y - 372) / 12, 0, 1)[..., None] * .85; coul = coul * (1 - w) + lut(s) * w
    if i == 6: coul = remap(np.minimum(X - 172, 1632), Y)
    if i in (5, 7): coul = remap(np.full_like(X, {5: 1553, 7: 1112}[i]), Y)
    al = al * zn
    out = out * (1 - al[..., None]) + coul * al[..., None]
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(A / "decor_titre.jpg", quality=95)
