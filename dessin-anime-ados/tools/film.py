# Dessin animé « Le passage vers 2027 » : calcule chaque image (1080×1920, 30 i/s). Usage : python tools/film.py <dossier> <début> <fin> [pas] [échelle]
import sys, json, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from marionnette import *
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1); J = json.loads((R/"src/minutage.json").read_text()); P = J["plans"]; LV = json.loads((R/"src/levres.json").read_text()) if (R/"src/levres.json").exists() else {}
W, H, FPS = 1080, 1920, 30; GX, GY = np.meshgrid(np.arange(W, dtype=F32), np.arange(H, dtype=F32)); OR = np.array([1., .80, .46], F32); sin, pi = np.sin, np.pi
lerp = lambda a, b, u: a+(b-a)*u; ease = lambda u: ss(0, 1, u); sortie = lambda u: 1-(1-np.clip(u, 0, 1))**3; rebond = lambda u: 0. if u <= 0 else 1-np.exp(-6*u)*np.cos(11*u)*1.0 if u < 1.4 else 1.
grille = lambda z, cx, cy: ((GX-W/2)*(.8/z)+cx, (GY-H/2)*(.8/z)+cy)
def sprite(f): im = cv2.imread(str(R/f), cv2.IMREAD_UNCHANGED).astype(F32)/255; im = cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA) if im.shape[2] == 4 else np.dstack([im[..., ::-1], np.ones(im.shape[:2], F32)]); im[..., :3] *= im[..., 3:]; return im
def pose(o, sp, cx, cy, e=1., al=1., rot=0.):
    if al <= .003 or e <= .01: return o
    h, w = sp.shape[:2]; c, s = np.cos(rot)*e, np.sin(rot)*e; r = int(np.hypot(w, h)*e/2)+3; x0, y0 = max(0, int(cx-r)), max(0, int(cy-r)); x1, y1 = min(W, int(cx+r)), min(H, int(cy+r))
    if x1 <= x0 or y1 <= y0: return o
    q = cv2.warpAffine(sp, np.float32([[c, -s, cx-x0-c*w/2+s*h/2], [s, c, cy-y0-s*w/2-c*h/2]]), (x1-x0, y1-y0), flags=cv2.INTER_AREA if e < .7 else cv2.INTER_LINEAR)*al
    o[y0:y1, x0:x1] = o[y0:y1, x0:x1]*(1-q[..., 3:])+q[..., :3]; return o
ecran = lambda a, b: 1-(1-np.clip(a, 0, 1))*(1-np.clip(b, 0, 1))
POL = lambda n, t: ImageFont.truetype(str(R/"polices"/n), t)
def texte(lignes, pol, taille, coul=(255, 255, 255), contour=0, cc=(40, 6, 12), inter=1.12, ombre=0, esp=0, or_=False):
    f = POL(pol, taille); larg = lambda t: sum(f.getlength(c)+esp for c in t)-esp; parts = [l if isinstance(l, list) else [(l, None)] for l in lignes]; m = 40+contour+ombre
    w = int(max(sum(larg(t) for t, _ in p) for p in parts))+2*m; lh = int(taille*inter); h = lh*len(parts)+2*m; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); mk = Image.new("L", (w, h)); dm = ImageDraw.Draw(mk); omb = Image.new("L", (w, h)); do = ImageDraw.Draw(omb)
    for i, p in enumerate(parts):
        x = (w-sum(larg(t) for t, _ in p))/2; y = m+i*lh
        for t, c in p:
            for ch in t:
                do.text((x, y+ombre*.4), ch, font=f, fill=255, stroke_width=contour+2); dm.text((x, y), ch, font=f, fill=255)
                if contour: d.text((x, y), ch, font=f, fill=cc, stroke_width=contour, stroke_fill=cc)
                x += f.getlength(ch)+esp
        x = (w-sum(larg(t) for t, _ in p))/2
        for t, c in p:
            for ch in t: d.text((x, y), ch, font=f, fill=c or coul); x += f.getlength(ch)+esp
    a = np.asarray(im).astype(F32)/255
    if or_:
        g = np.asarray(mk).astype(F32)/255; v = np.linspace(0, 1, lh)[None, :].repeat(len(parts), 0).ravel(); v = np.r_[np.zeros(m), v, np.ones(m)][:h, None]
        deg = np.stack([np.interp(v, [0, .30, .52, .56, .85, 1], k) for k in ([1, 1, .95, .72, .95, 1], [.97, .88, .70, .46, .72, .90], [.80, .52, .28, .14, .32, .60])], -1).astype(F32); bis = np.clip(g-np.roll(np.roll(g, 3, 0), 2, 1), 0, 1); a[..., :3] = a[..., :3]*(1-g[..., None])+(deg+bis[..., None]*.5).clip(0, 1)*g[..., None]
    a[..., :3] *= a[..., 3:]
    if ombre: o = cv2.GaussianBlur(np.asarray(omb).astype(F32)/255, (0, 0), ombre*.55)[..., None]*.75; a = np.dstack([a[..., :3], a[..., 3:]+o*(1-a[..., 3:])])
    return a.astype(F32)
# --- poussière d'or
_r = np.random.default_rng(27); PO = _r.random((90, 6)); _d = np.hypot(*np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41))); PT = (np.exp(-(_d*3.2)**2)+.30*np.exp(-(_d*1.7)**2)*(_d < 1)).astype(F32)*(1-ss(.8, 1, _d))
def poussiere(o, t, g=1., n=70, vit=1.):
    c = np.zeros((H, W), F32)
    for a, b, k, v, f, z in PO[:n]:
        e = .25+1.3*z**3; x = (a*W+60*sin(t*(.4+v)+f*6)+30*t*(v-.5)*vit) % W; y = (b*H-t*(28+70*v)*vit) % H; s = cv2.resize(PT, None, fx=e, fy=e); h = s.shape[0]; i, j = int(y-h/2), int(x-h/2)
        if i < 0 or j < 0 or i+h > H or j+h > W: continue
        c[i:i+h, j:j+h] += s*(.35+.65*(.5+.5*sin(t*(2+4*k)+f*9))**2)*(.9-.35*z)
    return ecran(o, c[..., None]*OR*g)
def rayons(t, cx, cy, n=9, g=1., bas=2.6):
    a = np.arctan2(GX[::4, ::4]-cx, GY[::4, ::4]-cy); d = np.hypot(GX[::4, ::4]-cx, GY[::4, ::4]-cy); r = np.zeros_like(a)
    for i in range(n): r += (.5+.5*sin(t*(.5+.13*i)+i*2.1))*np.exp(-((a-(i/(n-1)-.5)*bas-.08*sin(t*.45+i))/.055)**2)
    return cv2.resize((r*np.exp(-d/1500)*ss(0, 200, d)).astype(F32), (W, H))[..., None]*g
VIG = (1-.42*np.clip(np.hypot((GX-W/2)/900, (GY-H/2)/1300), 0, 1)**2.4)[..., None].astype(F32)
def finir(o, bloom=.28, vig=True):
    p = cv2.resize(np.clip(o, 0, 1), (W//6, H//6), interpolation=cv2.INTER_AREA); p = cv2.GaussianBlur(np.clip(p-.62, 0, 1), (0, 0), 7); o = ecran(o, cv2.resize(p, (W, H))*bloom*2); return o*VIG if vig else o
def filer(o, k, sens=1):  # filé horizontal des panoramiques
    n = int(k)
    if n < 3: return o
    return cv2.blur(cv2.warpAffine(o.astype(F32), np.float32([[1, 0, sens*n*.6], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT), (n, 1))
# --- jeu des acteurs : la voix pilote la bouche
def bouche(cle, t, amp):
    l = LV.get(cle)
    if not l: return dict(ouv=0., large=1.)
    x = (t-J["voix"][cle])*60; o = float(np.interp(x, np.arange(len(l["o"])), l["o"], left=0, right=0)); w = float(np.interp(x, np.arange(len(l["l"])), l["l"], left=1, right=1)); return dict(ouv=o*amp, large=w)
def clin(t, T): return max([float(ss(-.09, 0, t-c)*(1-ss(.04, .16, t-c))) for c in T]+[0.])
vie = lambda t, s=0: dict(souffle=2.2*sin(2*pi*.32*t+s))
C = {}
def M(n):
    if n not in C: C[n] = Marionnette(n)
    return C[n]
def I(n):
    if n not in C: C[n] = lire("refs/"+n)
    return C[n]
def T_(k, f):
    if k not in C: C[k] = f()
    return C[k]
def acteur(n, z, cx, cy, zf=None, **k):
    m = M(n); X, Y = grille(z, cx, cy); zf = zf or 1+(z-1)*.55; Xf, Yf = grille(max(zf, 1.0), lerp(512, cx, .55), lerp(768, cy, .55)); i, a = m.rendre(X, Y, **k); return i+remap(m.fond, Xf, Yf)*(1-a[..., None])
borne = lambda z, c, d: float(np.clip(c, d/z, 2*d/(1)-d/z)) if False else c
# --- plans
def calendrier(t, u):
    b = rebond(t*1.5)-1 if t < .9 else 0; z = 1.10+.34*ease(t/1.3); X, Y = grille(z, lerp(512, 560, ease(t/1.2)), lerp(780, 800, u)); d = np.exp(-((X-560)/260)**2-((Y-800)/230)**2); X = X+b*26*d*((880-Y)/150).clip(-1, 2)
    o = remap(I("calendrier.png"), X, Y); o = o*(1+.03*sin(t*21)*np.exp(-((GX-150)/500)**2-((GY-400)/600)**2))[..., None]; o = poussiere(o, t, .45, 30); return filer(o, 260*ss(1.12, 1.3, t), -1)
def doute(t, u):
    q = t-P["doute"][0]; k = bouche("n1", t, 27); reg = ease((q-.05)/.25)*(1-ease((q-.75)/.25)); fin = ease((q-2.9)/.3)
    k.update(vie(t), gx=-9*reg+2*sin(t*1.7), gy=5*reg-4*ease((q-1.7)/.2)*(1-fin), clin=clin(t, (2.12, 3.35, 4.45)), sourcil=lerp(2, 15, ease((q-.8)/.25))*(1-.35*fin)+3*sin(q*5)*k["ouv"]/27, roule=-3.2*reg+3.5*ease((q-1.6)/.4)-4.5*ease((q-2.75)/.35)+.7*sin(t*2.1), lacet=-9*reg+7*ease((q-1.0)/.4)+2*sin(t*1.3), tangue=4*reg-5*ease((q-1.7)/.3)*(1-fin), dy=-4*ease((q-1.7)/.25)*(1-fin), rire=3*fin)
    o = acteur("p_nathan_lit", lerp(1.12, 1.32, ease(q/3.45)), lerp(505, 500, u), lerp(590, 500, ease(q/3.2)), **k); o = poussiere(o, t, .35, 26); return filer(o, 260*(1-ss(0, .16, q)), 1)
def ui_appel():
    im = Image.new("RGBA", (398, 840)); d = ImageDraw.Draw(im); f1, f2 = POL("Montserrat-800.ttf", 46), POL("Montserrat-600.ttf", 21); d.text((199, 74), "Maya", font=f1, fill="white", anchor="mm"); d.text((199, 116), "Appel vidéo", font=f2, fill=(255, 255, 255, 225), anchor="mm")
    for x, c, r in ((110, (222, 52, 62), 135), (288, (43, 176, 92), 0)):
        d.ellipse((x-44, 690, x+44, 778), fill=c); g = Image.new("RGBA", (88, 88)); e = ImageDraw.Draw(g); e.arc((22, 22, 82, 82), 95, 175, fill="white", width=10); e.ellipse((18, 38, 36, 56), fill="white"); e.ellipse((38, 60, 56, 78), fill="white"); im.alpha_composite(g.rotate(-r), (x-44, 684))
    a = np.asarray(im).astype(F32)/255; a[..., :3] *= a[..., 3:]; return a
def appel(t, u):
    q = t-P["appel"][0]; z0 = 1.02+.05*q; zz = ease((q-.80)/.45); z = z0*np.exp(np.log(2.72/z0)*zz); cx, cy = lerp(512, 513, zz), lerp(750, 608, zz); sec = (1-ss(.62, .72, q))*(sin(q*2*pi*23)*3.2+sin(q*2*pi*31)*2); X, Y = grille(z, cx, cy); im = I("p_telephone.png"); X2 = X+sec*np.exp(-((X-512)/420)**2-((Y-620)/620)**2)
    o = remap(im, X2, Y); v = ss(.10, .34, o[..., 1]-np.maximum(o[..., 0], o[..., 2])); o[..., 1] = np.minimum(o[..., 1], np.maximum(o[..., 0], o[..., 2])*1.05+.01)
    ec = np.zeros((840, 398, 4), F32); m = M("p_maya_appel"); gx, gy = np.meshgrid(np.arange(398, dtype=F32), np.arange(840, dtype=F32)); s = lerp(1.62, 2.72, zz); a, b = lerp(535, 525, zz), lerp(760, 768, zz)
    if "ec" not in C: C["ec"] = ui_appel()
    A, B = (gx-199)*s+a, (gy-420)*s+b; i, al = m.rendre(A, B, roule=3.5*sin(q*7), rire=5, traine=8*sin(q*7-1), dy=-4*abs(sin(q*7))); fd = remap(m.fond, A.clip(0, 1023), B.clip(0, 1535)); ec = i+fd*(1-al[..., None]); ui = C["ec"]*(1-ss(.62, .78, q)); ec = ec*(1-.25*(1-ss(.62, .78, q)))
    for x, r in ((110, 0), (288, 1)):
        if r and q < .7: rr = np.hypot(gx-288, gy-734); e = (q*1.9) % 1; ec = ecran(ec, (np.exp(-((rr-44-40*e)/5)**2)*(1-e)*.8)[..., None]*np.array([.5, 1, .65], F32))
    ec = ec*(1-ui[..., 3:])+ui[..., :3]; allume = ss(0, .12, q); sx, sy = X2-314, Y-188; px = remap(ec*allume, sx, sy); o = o*(1-v[..., None])+px*v[..., None]
    dedans = ((sx > 2) & (sx < 396) & (sy > 2) & (sy < 838)).astype(F32); o = ecran(o, np.exp(-((X-512)/520)**2-((Y-620)/600)**2)[..., None]*(1-v)[..., None]*np.array([.75, .62, .5], F32)*.16*allume); return o
def maya(t, u, cle, z0, z1, cy0, cy1, **sup):
    k = bouche(cle, t, 40); T = (6.12, 7.2, 18.95); k.update(vie(t, 1), clin=clin(t, T), sourcil=9+10*k["ouv"]/40+3*sin(t*4), roule=3.0*sin(t*3.1+.4)+1.5, lacet=9*sin(t*2.3), tangue=4*sin(t*3.7), dy=-6*k["ouv"]/40, rire=5, traine=10*sin(t*3.1-.9), gx=3*sin(t*1.9)); k.update(sup)
    o = acteur("p_maya_appel", lerp(z0, z1, ease(u)), lerp(525, 535, u), lerp(cy0, cy1, ease(u)), **k); return poussiere(o, t, .25, 18)
def declic(t, u):
    o = maya(t, u, "m1", 1.0, 1.14, 768, 690); g = ease((u-.72)/.28); return ecran(o, g*.55*np.array([1, .78, .42], F32)*np.exp(-((GX-W)/700)**2)[..., None])
def lumiere(t, u):
    q = t-P["lumiere"][0]; e = ease(q/.5); X, Y = grille(1.25, 500, 520); o = acteur("p_nathan_lit", lerp(1.30, 1.52, ease(u)), 500, lerp(500, 455, u), souffle=2*sin(t*2), gx=lerp(0, 9, e), gy=-3*e, clin=clin(t, (8.06,)), sourcil=lerp(4, 19, e), roule=lerp(-1, 4.5, e), lacet=lerp(0, 15, e), tangue=-4*e, rire=7*ease((q-.35)/.4), ouv=13*ease((q-.3)/.3), large=.86)
    fr = lerp(1500, -700, sortie(q/1.25)); l = ss(fr, fr+620, GX+.25*(GY-960)); o = o*(1+l[..., None]*np.array([.95, .62, .22], F32)); o = ecran(o, (l*.20+np.exp(-((GX+.25*(GY-960)-fr-200)/170)**2)*.55)[..., None]*OR); o = ecran(o, rayons(t, 1250, 300, 8, .5*e, 2.4)*OR); o = poussiere(o, t, 1.0*e, 90, 2.5)
    return ecran(o, ss(.92, 1.36, q)*np.array([1.10, .95, .70], F32)*np.ones((H, W, 1), F32))
FOULE = ((0, 225, 120), (225, 412, 315), (412, 642, 540), (642, 890, 780), (890, 1128, 1000), (1128, 1332, 1230), (1332, 1536, 1430))
def silhouettes(n):  # bords lissés, couleur du bord reprise à l'intérieur (plus de frange grise du fond d'origine)
    m = cv2.imread(str(R/f"refs/m_{n}.png"), 0).astype(F32)/255; im = lire(f"refs/{n}.png"); k = cv2.erode((m > .97).astype(F32), np.ones((7, 7))); w = k*1.; c = im*k[..., None]
    for s in (2, 5, 11): b = cv2.GaussianBlur(k, (0, 0), s); q = cv2.GaussianBlur(im*k[..., None], (0, 0), s)/np.maximum(b, 1e-4)[..., None]; z = ((w < .5) & (b > .004)).astype(F32); c += q*z[..., None]; w += z
    a = ss(.42, .99, cv2.GaussianBlur(m, (0, 0), 1.4)).astype(F32); return np.dstack([c*a[..., None], a])
def rang(o, t, ech, ybas, xc, teinte, ph, g=1.):  # rangée de jeunes, chacun se balance et lève les mains à son rythme
    if "foule" not in C: C["foule"] = silhouettes("p_foule_dos")
    s = C["foule"]
    for i, (a, b, c) in enumerate(FOULE):
        x0 = xc+(c-768)*ech; p = ph+i*1.37; X = (GX-x0)/ech+c; Y = 1024+(GY-ybas)/ech+7*np.abs(sin(t*pi*1.75+p*.3)); hh = np.clip((1000-Y)/700, 0, 1); X = X-(16*sin(t*pi*.875+p*.35)*hh+20*sin(t*pi*.875+p*.35-.5)*hh**3); xa, xb = max(0, int(x0-190*ech)), min(W, int(x0+190*ech)); ya, yb = max(0, int(ybas-760*ech)), min(H, int(ybas)+2)
        if xb <= xa or yb <= ya: continue
        X, Y = X[ya:yb, xa:xb], Y[ya:yb, xa:xb]; q = remap(s, X.clip(0, 1535), Y.clip(0, 1023)); al = q[..., 3]*(X > a)*(X < b); al = al*(Y > 0)*(1-ss(930, 1018, Y)); rgb = q[..., :3]*(al/np.maximum(q[..., 3], 1e-3))[..., None]
        g0 = q[..., 3]; lis = cv2.GaussianBlur(np.clip(g0-cv2.GaussianBlur(np.roll(g0, 5, 0), (0, 0), 5), 0, 1), (0, 0), 1.2)*al*(1-ss(850, 950, Y)); rgb = rgb*np.array(teinte, F32)+(lis*g)[..., None]*OR; o[ya:yb, xa:xb] = o[ya:yb, xa:xb]*(1-al[..., None])+rgb
    return o
DOS = ((0, 206, 112), (206, 358, 285), (358, 532, 445), (522, 706, 622), (706, 880, 800), (880, 1024, 945))
def dos(o, t, qui, ech, xc, ysol, teinte, g=.7, cad=1.9):  # personnages de dos qui marchent
    if "dos" not in C: C["dos"] = silhouettes("p_amis_dos")
    for i in qui:
        a, b, c = DOS[i]; x0 = xc+(c-528)*ech if len(qui) > 1 else xc; f = 2*pi*cad*t/2+i*1.9; X = (GX-x0)/ech+c; Y = (GY-ysol)/ech+1100; bob = 7*np.abs(np.cos(f)); X = X-3.5*sin(f)*np.clip((1100-Y)/700, 0, 1); a, b = a-6*(i > 0), b+6*(i < 5); hip = 800; cote = np.tanh((X-c)/18); jb = np.maximum(Y-hip, 0); Y = np.where(Y > hip, hip+jb/(1+.075*sin(f)*cote), Y)+bob*np.clip((1100-Y)/300, 0, 1)
        if i == 0: X = X+14*sin(t*9)*np.clip((480-Y)/200, 0, 1)
        xa, xb = max(0, int(x0-120*ech)), min(W, int(x0+120*ech)); ya, yb = max(0, int(ysol-850*ech)), min(H, int(ysol+30*ech))
        if xb <= xa or yb <= ya: continue
        X, Y = X[ya:yb, xa:xb], Y[ya:yb, xa:xb]; q = remap(C["dos"], X.clip(0, 1023), Y.clip(0, 1535)); al = q[..., 3]*(X > a)*(X < b); al = al*(1-ss(506, 511, X)*ss(738, 746, Y))*ss(370, 375, X) if len(qui) == 1 else al; rgb = q[..., :3]*(al/np.maximum(q[..., 3], 1e-3))[..., None]; g0 = q[..., 3]; lis = cv2.GaussianBlur(np.clip(g0-cv2.GaussianBlur(g0, (0, 0), 4*ech)*.99, 0, 1), (0, 0), 1.2)*al; o[ya:yb, xa:xb] = o[ya:yb, xa:xb]*(1-al[..., None])+rgb*np.array(teinte, F32)+(lis*g)[..., None]*OR
    return o
def salle(t, u):
    q = t-P["salle"][0]; z = 1.03+.30*ease(u*.9); X, Y = grille(z, 512, lerp(720, 640, ease(u))); o = remap(I("salle.png"), X, Y); cy = H/2+(300-lerp(720, 640, ease(u)))*z/.8; o = ecran(o, rayons(t, 540, cy-250, 9, .55, 2.0)*OR); pul = .5+.5*sin(t*pi*1.75*2); o = ecran(o, np.exp(-((GX-540)/330)**2-((GY-cy-150)/430)**2)[..., None]*OR*(.20+.10*pul))
    e = lerp(.42, .52, ease(u)); o = o*(1-.55*ss(1180, 1420, GY))[..., None]; o = rang(o, t, e, lerp(1400, 1465, u), 540, (.58, .44, .38), 0, .7); o = rang(o, t, e*1.5, lerp(1700, 1800, u), 600, (.50, .37, .32), 2.2, .8); o = rang(o, t, e*2.15, lerp(2010, 2110, u), 500, (.36, .25, .23), 4.1, .9); o = poussiere(o, t, .8, 80); o = dos(o, t, (2,), lerp(1.9, 1.62, ease(u)), 470, lerp(2560, 2380, ease(u)), (.62, .50, .46), .9, 1.5)
    return ecran(o, (1-ss(0, .55, q))*np.array([1.10, .95, .70], F32)*np.ones((H, W, 1), F32))
def groupe(n, t, z, cx, cy, amp, f, cent, haut):
    X, Y = grille(z, cx, cy); dx = np.zeros_like(X); dy = np.zeros_like(X); s = np.zeros_like(X)+1e-3
    for i, c in enumerate(cent): w = np.exp(-((X-c)/85)**2); s += w; dx += w*sin(2*pi*f/2*t+i*1.7)*amp[0]; dy += w*np.abs(sin(2*pi*f/2*t+i*1.7+.6))*amp[1]
    h = ss(haut-190, haut+30, Y); g = np.clip((1500-Y)/900, 0, 1); return remap(I(n), X-dx/s*h*g, Y+dy/s*h)
def priere(t, u):
    o = groupe("p_priere.png", t, lerp(1.30, 1.12, ease(u)), lerp(430, 512, ease(u)), lerp(640, 690, u), (9, 3), .55, (110, 300, 490, 730, 950), 420); o = ecran(o, rayons(t, 560, -260, 9, .5, 1.5)*OR); o = poussiere(o, t, .9, 85); return o
def reaction(t, u):
    q = t-P["reaction"][0]; k = bouche("n2", t, 23); k.update(vie(t), clin=clin(t, (15.62, 17.2)), sourcil=8+6*k["ouv"]/23, roule=-2.5+3.5*sin(q*3.0), lacet=7*sin(q*2.4+.5), tangue=-3*sin(q*3.3), dy=-5*abs(sin(q*4.2)), rire=5, gx=2*sin(t*2)); o = acteur("p_nathan_debout", lerp(1.75, 1.92, ease(u)), 497, lerp(395, 375, u), **k); o = poussiere(o, t, .45, 34); return ecran(o, (1-ss(0, .28, q))*OR*.9*np.ones((H, W, 1), F32))
def biensur(t, u): return maya(t, u, "m3", 1.22, 1.30, 690, 670, sourcil=20, dy=-8*sin(np.clip((t-18.0)/.5, 0, 1)*pi), roule=5*sin((t-18)*6))
def bulle(txt, moi, nom=None):
    f = POL("Montserrat-700.ttf", 46); fn = POL("Montserrat-800.ttf", 31); L = txt.split("\n"); w = int(max([f.getlength(l) for l in L]+[fn.getlength(nom) if nom else 0]))+72; h = 60*len(L)+52+(40 if nom else 0); im = Image.new("RGBA", (w+40, h+40)); d = ImageDraw.Draw(im); d.rounded_rectangle((20, 26, w+20, h+26), 34, fill=(20, 0, 6, 90)); d.rounded_rectangle((20, 18, w+20, h+18), 34, fill=(116, 20, 36, 255) if moi else (255, 247, 232, 255)); y = 40
    if nom: d.text((56, y-2), nom, font=fn, fill=(176, 96, 30)); y += 40
    for l in L: d.text((56, y), l, font=f, fill=(255, 246, 226) if moi else (54, 14, 18)); y += 60
    a = np.asarray(im).astype(F32)/255; a[..., :3] *= a[..., 3:]; return a
def message(t, u):
    q = t-P["message"][0]; o = acteur("p_nathan_debout", lerp(1.62, 1.70, u), 497, 330, **vie(t), rire=7, sourcil=8, gx=-2, gy=5, roule=2*sin(t*3), lacet=3*sin(t*2), tangue=5, clin=clin(t, (19.8,))); o = cv2.GaussianBlur(o, (0, 0), 1+7*float(ss(0, .3, q)))*(1-.25*float(ss(0, .3, q)))
    for i, (tx, moi, nom, x, y, a) in enumerate((("Nuit de la Traversée,\nc'est jeudi à 21h30.\nOn y va ensemble ?", 1, None, 690, 640, .06), ("Partant !", 0, "Kévin", 290, 890, .66), ("J'amène ma sœur !", 0, "Grâce", 390, 1072, .90), ("On arrive !", 0, "Les jumeaux", 310, 1254, 1.12))):
        e = rebond((q-a)*2.2); o = pose(o, T_(f"b{i}", lambda: bulle(tx, moi, nom)), x, y+60*(1-min(e, 1)), max(e, 0), min(1, max(0, (q-a)*9)))
    return o
def grandmot(o, q, k, mot, y):
    if q <= 0: return o
    sp = T_(mot, lambda: texte([mot], "Montserrat-800.ttf", 128, ombre=22, esp=6, or_=True)); e = 1+.9*(1-sortie(q/.22))+.04*q; o = pose(o, sp, W/2, y, e*min(1, 1000/(sp.shape[1]-124)), min(1, q/.08)*k); return ecran(o, np.exp(-((GY-y)/60)**2-((GX-540)/520)**2)[..., None]*OR*.7*max(0, 1-q/.22))
def amis(t, u):
    q = t-P["amis"][0]; o = groupe("p_amis_proche.png", t, lerp(1.10, 1.24, ease(u)), 500, lerp(655, 700, u), (13, 17), 1.75, (80, 280, 490, 790, 960), 380); o = ecran(o, (.10+.10*u)*OR*np.exp(-((GY-1100)/900)**2)[..., None]); o = poussiere(o, t, .9, 80, 1.6)
    for i, m in enumerate(("LOUANGE", "PRIÈRE", "COMMUNION")): a = q-.18-.60*i; o = grandmot(o, a, 1 if i == 2 else 1-float(ss(.52, .62, a)), m, 290)
    return filer(o, 200*(1-ss(0, .16, q)), 1)
def porte(t, u):
    q = t-P["porte"][0]; z = 1.02+.62*ease(u)**1.3; cy = lerp(740, 610, ease(u)); X, Y = grille(z, 512, cy); o = remap(I("p_porte.png"), X, Y); yp = H/2+(640-cy)*z/.8; o = ecran(o, rayons(t, 540, yp-40, 11, .55+.4*u, 5.2)*OR); o = ecran(o, np.exp(-((GX-540)/(230+500*u))**2-((GY-yp)/(300+600*u))**2)[..., None]*np.array([1, .84, .54], F32)*(.35+.6*u))
    e = lerp(.92, .74, ease(u)); sol = lerp(1640, 1480, ease(u)); om = np.exp(-((GY-sol-40)/60)**2-((GX-540)/(470*e))**2)[..., None]; o = o*(1-.35*om)
    for i, (_, _, c) in enumerate(DOS): f = 2*pi*.95*t+i*1.9; o = o*(1-.62*np.exp(-((GY-sol+12)/13)**2-((GX-545-(c-528)*e)/(62*e))**2)[..., None])
    o = dos(o, t, (0, 5, 1, 4, 3, 2), e, 545, sol, (.72, .62, .58), .95); o = poussiere(o, t, 1., 90, 1.6)
    s = T_("rdv", lambda: texte([[("JEUDI 31 DÉCEMBRE", None)], [("21H30 JUSQU'À L'AUBE", (255, 214, 130))]], "Montserrat-800.ttf", 62, ombre=16, contour=2, esp=2)); a = rebond((q-.15)*2); o = pose(o, s, W/2, 255, max(a, 0)*.98, min(1, max(0, q-.15)*8)*(1-ss(1.6, 1.8, q))); return ecran(o, ss(1.45, 2.12, q)*np.array([1.10, .95, .70], F32)*np.ones((H, W, 1), F32))
def affiche(t, u):
    q = t-P["affiche"][0]
    if "aff" not in C:
        a = cv2.cvtColor(np.asarray(Image.open(R/"refs/affiche_officielle.webp").convert("RGB")), cv2.COLOR_RGB2BGR)[..., ::-1].astype(F32)/255; C["aff"] = cv2.resize(a, (980, round(980*a.shape[0]/a.shape[1])), interpolation=cv2.INTER_AREA); f = cv2.resize(a[300:1900, :620], (270, 480), interpolation=cv2.INTER_AREA); C["ff"] = cv2.GaussianBlur(f, (0, 0), 9)*.75
        h, w = C["aff"].shape[:2]; b = np.ones((h+16, w+16, 4), F32); b[..., :3] = np.array([.86, .66, .36]); b[8:-8, 8:-8, :3] = C["aff"]; C["cadre"] = b
        C["sig"] = texte([[("2027, je commence", None)], [("avec Dieu !", (255, 206, 112))]], "Montserrat-800.ttf", 68, ombre=14); C["inf"] = texte([[("Jeudi 31 décembre 2026", (255, 206, 112))], [("21h30 jusqu'à l'aube", None)], [("Zone 242, Sikècodji, rue de Golf FM", None)], [("01 41 62 77 77", (255, 206, 112))]], "Montserrat-700.ttf", 45, ombre=10, inter=1.28)
    f = C["ff"]; o = cv2.resize(cv2.warpAffine(f, np.float32([[1.12, 0, -16+6*sin(t*.5)], [0, 1.08, -18]]), (270, 480)), (W, H), interpolation=cv2.INTER_CUBIC); o = ecran(o, rayons(t, 540, -200, 9, .30, 1.8)*OR); o = poussiere(o, t, .85, 80)
    e = sortie((q-.05)/.7); s = lerp(1.10, 1., e)*(1+.006*sin(t*1.1)); c = C["cadre"].copy(); h, w = c.shape[:2]; p = lerp(-500, 1900, ((q-1.0)/1.5)); xx = np.arange(w, dtype=F32)[None]+.45*np.arange(h, dtype=F32)[:, None]; c[..., :3] = ecran(c[..., :3], (np.exp(-((xx-p)/70)**2)*.34)[..., None]*np.array([1, .93, .75], F32))
    o = o*(1-.45*np.exp(-(np.maximum(np.abs(GX-540)-430, 0)/70)**2-(np.maximum(np.abs(GY-985)-500, 0)/70)**2)[..., None]); o = pose(o, c, W/2, 962, s, 1.); a = rebond((q-.45)*1.9); o = pose(o, C["sig"], W/2, 236, max(a, 0), min(1, max(0, q-.45)*8)); b = sortie((q-.75)/.5); o = pose(o, C["inf"], W/2, 1688+40*(1-b), 1., b)
    return ecran(o, (1-ss(0, .5, q))*np.array([1.10, .95, .70], F32)*np.ones((H, W, 1), F32))
# --- sous-titres
ST = json.loads((R/"src/sous_titres.json").read_text())
def soustitre(o, t):
    for i, (a, b, l) in enumerate(ST):
        if a <= t < b: o = pose(o, T_(f"st{i}", lambda: texte([[(m.strip("*"), (255, 206, 112) if m.startswith("*") else None) for m in x] for x in l], "Montserrat-800.ttf", 54, contour=5, ombre=10)), W/2, 1500, .86+.14*float(np.clip(rebond((t-a)*3), 0, 1.1)), min(1, (t-a)*12+.2))
    return o
def image(t):
    for n, (a, b) in P.items():
        if a <= t < b or (n == "affiche" and t >= a): o = globals()[n](t, (t-a)/(b-a)); break
    o = finir(o.astype(F32), .20 if n in ("affiche", "calendrier", "doute", "reaction") else .28, n != "affiche"); o = soustitre(o, t); return (np.clip(o*ss(-.02, .22, t)*(1-ss(29.75, 30.02, t)), 0, 1)*255+.5).astype(np.uint8)
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    if "," in sys.argv[2]:
        for k in sys.argv[2].split(","): Image.fromarray(image(float(k))).resize((360, 640), Image.LANCZOS).save(out/f"t{float(k):05.2f}.png")
    else:
        for i in range(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1): cv2.imwrite(str(out/f"{i:04d}.jpg"), image(i/FPS)[..., ::-1], [1, 95])
