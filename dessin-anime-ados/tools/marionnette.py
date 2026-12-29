# Marionnette 2,5D : anime un personnage dessiné (bouche, paupières, regard, sourcils, tête, souffle) par déformation de l'image.
import numpy as np, cv2, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; F32 = np.float32
ss = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def lire(n): return cv2.cvtColor(cv2.imread(str(R/n)), cv2.COLOR_BGR2RGB).astype(F32)/255
def remap(im, u, v, bord=cv2.BORDER_REPLICATE): return cv2.remap(im, u.astype(F32), v.astype(F32), cv2.INTER_CUBIC, borderMode=bord)
# yeux : cx, cy, rx, ry | bouche : coin g, coin d, creux, menton | sourcils : x, y | pivot du cou | tête : cx, cy, rx, ry
RIG = {
 "p_nathan_lit":   dict(yeux=((412,418,41,29),(561,380,38,31)), bouche=((450,544),(582,503),14,84), sourcils=((394,343),(540,304)), pivot=(508,612), tete=(492,380,190,235), teinte=(.62,.50,.50)),
 "p_maya_appel":   dict(yeux=((409,617,56,38),(645,596,56,41)), bouche=((438,773),(633,762),30,104), sourcils=((387,508),(644,480)), pivot=(535,900), tete=(535,590,300,330), cils=20., teinte=(.95,.86,.82)),
 "p_nathan_debout":dict(yeux=((435,259,32,23),(554,235,29,24)), bouche=((447,338),(579,301),21,82), sourcils=((421,203),(544,169)), pivot=(510,425), tete=(497,262,150,185), teinte=(.85,.68,.58)),
}
class Marionnette:
    def __init__(s, nom):
        s.r = RIG[nom]; s.im = lire(f"refs/{nom}.png"); m = R/f"refs/m_{nom}.png"
        s.a = cv2.imread(str(m), 0).astype(F32)/255; s.fond = lire(f"refs/f_{nom}.png"); s.rgba = np.dstack([s.im*s.a[..., None], s.a])
    def rendre(s, X, Y, ouv=0., large=1., rire=0., clin=0., gx=0., gy=0., sourcil=0., roule=0., lacet=0., tangue=0., dx=0., dy=0., souffle=0., traine=0.):
        """X, Y : grille de pixels image (float). Rend (rgb prémultiplié, alpha)."""
        r = s.r; hx, hy, hrx, hry = r["tete"]; px, py = r["pivot"]; X = X.astype(F32); Y = Y.astype(F32)
        # souffle : les épaules montent doucement
        Y0 = Y+souffle*ss(py-40, py+160, Y)*(1-ss(1100, 1500, Y))
        # tête : rotation autour du cou, avec raccord souple ; les cheveux loin de l'axe suivent avec retard
        d = np.hypot((X-hx)/hrx, (Y0-hy)/hry); w = 1-ss(1.0, 1.75, d); w = np.maximum(w, (1-ss(1., 1.6, np.abs(X-hx)/hrx/1.35))*(1-ss(py-150, py+30, Y0))*(Y0 < py+40)*.999*(1-ss(1.9, 2.4, d)))
        t = np.radians(roule)*w; c, q = np.cos(t), np.sin(t); u = X-px-dx*w; v = Y0-py-dy*w; U = c*u+q*v+px; V = -q*u+c*v+py
        if traine: U = U-traine*ss(.72, 1.1, np.abs(U-hx)/hrx)*ss(hy-200, hy+260, V)*(1-ss(hy+300, hy+480, V))
        dd = np.hypot((U-hx)/hrx, (V-hy)/hry); prof = np.sqrt(np.clip(1-dd*dd, 0, 1)); U = U-lacet*prof; V = V-tangue*prof
        # repère du visage
        (x1, y1), (x2, y2), sag, men = r["bouche"]; mx, my = (x1+x2)/2, (y1+y2)/2; hw = np.hypot(x2-x1, y2-y1)/2; th = np.arctan2(y2-y1, x2-x1); co, si = np.cos(th), np.sin(th)
        A = co*(U-mx)+si*(V-my); B = -si*(U-mx)+co*(V-my); pt = lambda x, y: (co*(x-mx)+si*(y-my), -si*(x-mx)+co*(y-my))
        # sourcils
        dA = np.zeros_like(A); dB = np.zeros_like(B)
        for (sx, sy) in r["sourcils"]: a0, b0 = pt(sx, sy); dB += sourcil*np.exp(-((A-a0)/(hw*.85))**2-((B-b0)/(hw*.42))**2)
        # yeux : regard puis paupière (le trait de cils descend, la peau du dessus s'étire)
        for (ex, ey, rx, ry) in r["yeux"]:
            a0, b0 = pt(ex, ey); a = A-a0; b = B-b0; n = np.clip(1-(a/rx)**2-(b/ry)**2, 0, 1); dA -= gx*np.sqrt(n); dB -= gy*np.sqrt(n)
            if clin > .01:
                e = np.sqrt(np.clip(1-(a/(rx*1.2))**2, 0, 1)); top = -ry*e; bot = ry*1.02*e+1.5; cil = r.get('cils', 5.); lid = top+(bot-top)*clin; h0 = ry*.75*e+1e-3; B0 = top-h0-cil
                zone = (np.abs(a) < rx*1.2) & (b > B0) & (b < lid); src = np.where(b > lid-cil, top+(b-lid), B0+(b-B0)*(top-cil-B0)/np.maximum(lid-cil-B0, 1e-3))
                dA = np.where(zone, 0, dA); dB = np.where(zone, src-b, dB)
        # bouche
        near = np.exp(-(A/(hw*1.7))**2-(B/(hw*1.1))**2); Am = A+(A/large-A)*near
        ligne = lambda a: sag*(1-np.clip(np.abs(a)/hw, 0, 1.4)**2)
        coin = rire*np.exp(-((np.abs(Am)-hw)/(hw*.45))**2-((B-0)/(hw*.6))**2); Bm = B+coin
        L = ligne(Am); f = np.sqrt(np.clip(1-(Am/(hw*.93))**2, 0, 1)); bas = ouv*.80*f; haut = ouv*.20*f; k = Bm-L
        tm = np.clip(k/max(men-sag, 1), 0, 1); larg = f*(1-ss(0, .55, tm))+np.exp(-(Am/(hw*1.15))**2)*ss(0, .55, tm)
        dep = ouv*.80*larg*(1-.45*tm)*(1-ss(men, men*1.75, k+sag)); srcB = np.where(k > 0, np.maximum(k-dep, 0), np.minimum(k+haut*np.exp(-(k/22)**2), 0))+L
        dedans = (k < bas) & (k > -haut) & (np.abs(Am) < hw*.93)
        Af = Am+dA; Bf = srcB+dB
        su = co*Af-si*Bf+mx; sv = si*Af+co*Bf+my
        o = remap(s.rgba, su, sv)
        if ouv > .8:
            g = np.minimum(bas-k, k+haut); cov = np.clip(g/1.6+.2, 0, 1)*(np.abs(Am) < hw*.93); T = np.array(r["teinte"], F32)
            z = np.clip((k+haut)/np.maximum(ouv*f, 1), 0, 1)[..., None]
            cav = np.array([.20, .045, .06], F32)*(1-z*.35)
            hd = min(ouv*.34, hw*.20); dent = ss(hd+1.2, hd-1.2, k+haut+2.5*(Am/hw)**2)*(np.abs(Am) < hw*.76)*ss(hw*.76, hw*.66, np.abs(Am)); omb = .78+.22*ss(0, hd, k+haut)
            cav = cav*(1-dent[..., None])+np.array([.97, .93, .88], F32)*omb[..., None]*dent[..., None]
            lg = ss(0, 4, k-(bas-ouv*.30*np.sqrt(np.clip(1-(Am/(hw*.62))**2, 0, 1))))*(np.abs(Am) < hw*.62)*(1-dent)
            cav = cav*(1-lg[..., None])+np.array([.74, .28, .28], F32)*(.75+.25*z)*lg[..., None]
            o[..., :3] = o[..., :3]*(1-cov[..., None])+cav*T*cov[..., None]
        return np.clip(o[..., :3], 0, 1), np.clip(o[..., 3], 0, 1)
