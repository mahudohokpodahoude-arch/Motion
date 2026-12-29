# Bande-son du dessin animé : voix (voix/*.wav), musique afro-gospel et effets entièrement synthétisés. Écrit assets/*.wav et src/levres.json. Usage : python tools/son.py
import json, pathlib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d, uniform_filter1d, gaussian_filter1d
P = pathlib.Path(__file__).resolve().parents[1]; J = json.loads((P/"src/minutage.json").read_text()); PL = J["plans"]; SR = 48000; D = J["D"]; N = int(D*SR); T = np.arange(N)/SR; rng = np.random.default_rng(2027); (P/"assets").mkdir(exist_ok=True)
F = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=SR, output="sos"), x, axis=0); hz = lambda m: 440*2**((m-69)/12); t_ = lambda s: np.arange(int(s*SR))/SR; bus = lambda: np.zeros((N, 2))
def salle(s, n): x = t_(s); return F(rng.standard_normal(len(x))*np.exp(-x*6.9/s), [250, 6500], "band")*n
rev = lambda x, s, n: np.stack([fftconvolve(x[:, c], salle(s, n))[:N] for c in (0, 1)], 1)
def put(b, x, at, g=1., pan=0.):
    i = int(at*SR); x = x[max(0, -i):]; i = max(0, i)
    if i < N: x = x[:N-i]; b[i:i+len(x), 0] += x*g*np.sqrt(.5*(1-pan)); b[i:i+len(x), 1] += x*g*np.sqrt(.5*(1+pan))
# --- voix + mouvements de lèvres (ouverture = énergie, largeur = timbre : « i, é » étirés, « ou, o » arrondis)
v = np.zeros(N); L = {}; tel = np.zeros(N)
for k, at in J["voix"].items():
    x, sr = sf.read(P/f"voix/{k}.wav"); g = np.gcd(SR, sr); x = resample_poly(x, SR//g, sr//g); x = x/np.sqrt((x[np.abs(x) > .02]**2).mean())*.16; x[-600:] *= np.linspace(1, 0, 600)
    if k[0] != "v":
        n = int(len(x)/SR*60)+6; e = np.zeros(n); c = np.zeros(n)
        for i in range(n):
            s = x[max(0, int((i/60-.02)*SR)):int((i/60+.02)*SR)]
            if len(s) < 200: continue
            f = np.abs(np.fft.rfft(s*np.hanning(len(s)), 2048))**2; q = np.fft.rfftfreq(2048, 1/SR); b = (q > 250)&(q < 3200); e[i] = np.sqrt((s**2).mean()); c[i] = (np.log(q[b])*f[b]).sum()/(f[b].sum()+1e-9)
        o = np.clip(e/np.percentile(e, 92), 0, 1.05)**.75; o[o < .14] = 0; vo = e > .15*e.max(); m, d = c[vo].mean(), c[vo].std()+1e-6; w = np.where(vo, np.clip(1+.15*(c-m)/d, .70, 1.16), 1); L[k] = dict(o=np.round(gaussian_filter1d(o, 1.3), 3).tolist(), l=np.round(gaussian_filter1d(w, 2.5), 3).tolist())
    i = int(at*SR); x = x[:N-i]; v[i:i+len(x)] += x
(P/"src/levres.json").write_text(json.dumps(L))
v = F(v, 80, "high"); v = v+.22*F(v, [100, 220], "band")+.25*F(v, [2600, 6500], "band"); e = np.sqrt(sosfiltfilt(butter(1, 18, fs=SR, output="sos"), v**2).clip(1e-9)); v *= np.minimum(1, (.13/np.maximum(e, 1e-4))**.4)*1.25; vs = np.stack([v, v], 1); vs += rev(vs, .45, .0035)
a, b = J["voix"]["m2"], PL["priere"][1]; vs += rev(vs*((T > a-.1)&(T < b))[:, None], 1.8, .006)
# --- instruments
def kick(): x = t_(.42); return np.tanh(1.7*np.sin(2*np.pi*np.cumsum(48+130*np.exp(-x/.026))/SR)*np.exp(-x/.15))
def clap(): x = t_(.28); return F(rng.standard_normal(len(x)), [900, 7000], "band")*sum(np.exp(-np.maximum(x-q, 0)/(.008 if q < .02 else .075))*(x >= q) for q in (0, .011, .022))*.6
def shaker(s=.03): x = t_(.11); return F(rng.standard_normal(len(x)), 6500, "high")*np.exp(-((x-.02)/s)**2)
def conga(m): x = t_(.32); f = hz(m)*(1+.35*np.exp(-x/.012)); return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x/.085)+.25*F(rng.standard_normal(len(x)), [700, 3500], "band")*np.exp(-x/.01))
def rim(): x = t_(.08); return (np.sin(2*np.pi*1750*x)+.5*np.sin(2*np.pi*2600*x))*np.exp(-x/.012)
def piano(m, s=1.1): x = t_(s*2.2); f = hz(m); return sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*x)*np.exp(-x*(1.6+.9*h)/s)/h**1.25 for h in range(1, 10) if f*h < 15000)*np.minimum(x/.003, 1)
def balafon(m): x = t_(.7); f = hz(m); return (np.sin(2*np.pi*f*x)*np.exp(-x/.16)+.45*np.sin(2*np.pi*f*3.93*x)*np.exp(-x/.05)+.15*np.sin(2*np.pi*f*9.2*x)*np.exp(-x/.02))*np.minimum(x/.0015, 1)
def nappe(ms, s, voix=False):
    x = t_(s); o = np.zeros((len(x), 2)); vib = 1+(.004*np.sin(2*np.pi*5.1*x)*np.minimum(x/.8, 1) if voix else 0)
    for m in ms:
        for c in (0, 1):
            for q in (-.06, .02, .07): f = hz(m+q*(1 if c else -1)); ph = 2*np.pi*np.cumsum(f*vib*np.ones(len(x)))/SR; o[:, c] += sum(np.sin(ph*h+rng.uniform(0, 6))/h**(1.1 if voix else 1.5) for h in range(1, 9))
    if voix: o = F(o, [550, 900], "band", 1)*1.5+F(o, [1000, 1500], "band", 1)*.8+.2*o   # chœur « ah »
    return o*(np.minimum(x/.18, 1)*np.minimum((s-x)/.25, 1).clip(0))[:, None]/len(ms)
def basse(m, s): x = t_(s); f = hz(m); return np.tanh(1.5*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)))*np.minimum(x/.006, 1)*np.minimum((s-x)/.05, 1).clip(0)
Bt = 60/112; M_ = 4*Bt; AC = [(41, (60, 65, 69, 72)), (46, (62, 65, 70, 74)), (38, (62, 65, 69, 74)), (48, (60, 64, 67, 72))]   # Fa, Sib, Rém, Do
lum, sal, rea, ami, por, aff = (PL[k][0] for k in ("lumiere", "salle", "reaction", "amis", "porte", "affiche"))
def jeu(t): return "nu" if t < 4.75 else "leger" if t < sal or rea <= t < ami-.02 else "plein"
batt, mel, har, bas, cho = bus(), bus(), bus(), bus(), bus(); K = kick()
for a, z in ((0., 4.75), (4.75, sal), (sal, rea), (rea, ami), (ami, aff), (aff, D)):
    m = 0
    while a+m*M_ < z-.05:
        t0 = a+m*M_; r, ac = AC[m % 4]; s = min(M_+.2, z-t0); n0 = jeu(t0); q = nappe([r+12]+list(ac), s); i = int(t0*SR); q = q[:N-i]; har[i:i+len(q)] += q*(.5 if n0 == "nu" else 1)
        if n0 == "plein": q = nappe([x for x in ac], s, True)[:N-i]; cho[i:i+len(q)] += q
        for k in range(16):
            t = t0+k*Bt/4+(.012 if k % 2 else 0); n1 = jeu(t)
            if t >= z-.03 or t > D-2.0: break
            if n1 == "nu":
                if k in (0, 6, 10): put(mel, balafon(ac[(k//2+m) % 4]+12), t, .16, (-1)**k*.3)
            else:
                if k in (0, 3, 6, 8, 11, 14): put(mel, balafon(ac[(k*3+m) % 4]+12), t, .15 if n1 == "plein" else .13, .35*(-1)**(k//3))
                if k in (0, 6, 12): [put(mel, piano(x, .7), t, .085 if n1 == "plein" else .06, (x-67)/14) for x in ac]
                put(batt, shaker(), t, (.10 if k % 4 == 2 else .055)*(1 if n1 == "plein" else .7), .3)
                if k in (3, 6, 7, 11, 14): put(batt, conga(57 if k in (3, 11) else 62), t, .13, -.35)
            if n1 == "plein":
                if k in (0, 4, 8, 12): put(batt, K, t, .55)
                if k in (4, 12): put(batt, clap(), t, .30)
                if k in (0, 3, 6, 10, 13): put(bas, basse(r-(0 if r < 46 else 12), Bt*.6), t, .26)
                if k in (2, 5, 10, 13): put(batt, rim(), t, .05, .4)
            elif n1 == "leger" and k in (0, 6): put(batt, K, t, .30)
        m += 1
for j, n in enumerate((53, 60, 65, 69, 72, 77, 81)): put(mel, piano(n, 3.0), D-1.95+.028*j, .20, (j-3)/5)
clair = np.interp(T, [lum, sal, sal+.05, rea-.1, rea+.2, ami-.1, ami], [0, .5, 1, 1, .15, .3, 1])[:, None]; har = F(har, 150, "high"); har = F(har, 1300, "low")*(1-clair)+F(har, 5000, "low")*clair
mus = har*.075+cho*.10+mel*.85+bas+batt*.85; mus += rev(mel+cho*.08, 2.0, .012); mus *= np.interp(T, [0, .4], [.4, 1])[:, None]
# --- effets
fx = bus()
def bruit(s, a, b, forme):
    n = int(s*SR); r = rng.standard_normal(n); o = np.zeros(n)
    for j in range(14): c = a*(b/a)**(j/13); o += F(r, [c*.75, min(c*1.35, 21000)], "band", 1)*np.exp(-((np.linspace(0, 1, n)-j/13)/.09)**2)
    return o/np.abs(o).max()*forme(np.linspace(0, 1, n))
wh = lambda at, g=.15, pan=0.: put(fx, bruit(.5, 300, 6000, lambda u: np.sin(np.pi*u**1.6)**2), at-.30, g, pan); mont = lambda at, s, g: put(fx, bruit(s, 260, 9000, lambda u: u**2.4), at-s, g)
def impact(at, g): x = t_(2.); put(fx, np.tanh(1.3*(np.sin(2*np.pi*np.cumsum(40+70*np.exp(-x/.05))/SR)*np.exp(-x/.45)+F(rng.standard_normal(len(x)), [120, 3000], "band")*np.exp(-x/.08)*.5)), at, g)
def pop(at, g=.12, f=520, pan=0.): x = t_(.09); put(fx, np.sin(2*np.pi*np.cumsum(f*(1+1.1*x/.09))/SR)*np.exp(-x/.028)*np.minimum(x/.002, 1), at, g, pan)
def note(at, m, g=.09, d=.35): x = t_(d*3); put(fx, (np.sin(2*np.pi*hz(m)*x)+.3*np.sin(4*np.pi*hz(m)*x))*np.exp(-x/d)*np.minimum(x/.003, 1), at, g)
def etin(at, g=.045): [put(fx, np.sin(2*np.pi*hz(m)*t_(1.3))*np.exp(-t_(1.3)/.32), at+.05*j, g, (j-2)/3) for j, m in enumerate((84, 89, 93, 96, 101))]
x = t_(.5); put(fx, np.sin(2*np.pi*np.cumsum(180+260*np.abs(np.sin(2*np.pi*5.5*x))*np.exp(-x/.2))/SR)*np.exp(-x/.17), .02, .26)   # « boing » du calendrier
wh(1.3, .15, .3); note(2.05, 67, .05, .12); note(4.42, 64, .06, .10); note(4.55, 59, .06, .14)   # ponctuation comique
for i in range(4): put(fx, F(np.sign(np.sin(2*np.pi*165*t_(.09)))*np.sin(np.pi*t_(.09)/.09), 900, "low"), 4.80+.15*i, .06)
for i, m in enumerate((81, 88, 85, 93)): note(4.80+.14*i, m, .07, .12)
pop(5.42, .14, 620); wh(5.9, .10); mont(sal-.1, 1.4, .24); etin(8.0, .05); impact(sal-.05, .42); etin(sal+.1, .05); wh(PL["priere"][0], .10, -.3); wh(rea+.05, .13)
ms = PL['message'][0]; pop(ms+.06, .13, 420); wh(ms+.1, .06); [note(ms+a, m, .06, .10) for a, m in ((.66, 84), (.90, 86), (1.12, 91))]
wh(ami+.05, .18, .3)
for i in range(3): impact(ami+.20+.60*i, .22+.05*i); wh(ami+.22+.60*i, .10, (-1)**i*.4)
wh(por, .10); mont(aff, 1.9, .30); impact(aff, .62); etin(aff+.12, .06); etin(aff+1.3, .035); etin(D-1.9, .045); impact(D-1.95, .34); fx += rev(fx, 1.6, .010)
# foule discrète dans la salle : applaudissements en rythme
for i in range(26):
    t = sal+.2+i*Bt/2*1.0
    if t < rea-.3 and i % 2: [put(fx, clap()*rng.uniform(.5, 1), t+rng.uniform(-.02, .02), .035, rng.uniform(-.8, .8)) for _ in range(5)]
# --- mélange
p = sosfiltfilt(butter(1, 2.4, fs=SR, output="sos"), (sosfiltfilt(butter(1, 10, fs=SR, output="sos"), np.abs(v)) > .012).astype(float)).clip(0, 1); med = F(mus, [900, 5000], "band"); mus = (mus-med*.35*p[:, None])*(10**(-6.5*p/20))[:, None]*.58
def maitre(x, cible=-14.5):
    x = x*np.interp(T, [D-.35, D-.02], [1, 0])[:, None]
    for _ in range(3): y = F(x, 60, "high"); b = y[:N//(SR//5)*(SR//5)].reshape(-1, SR//5, 2).var(1).sum(1); l = 10*np.log10(b[b > b.mean()*.1].mean())-.7; x = x*10**((cible-l)/20); k = np.minimum(1, .84/np.maximum(maximum_filter1d(np.abs(x).max(1), 481), 1e-6)); x = x*uniform_filter1d(k, 481)[:, None]
    return x.astype(np.float32)
sf.write(P/"assets/son.wav", maitre(vs*1.3+mus+fx*.75), SR, subtype="PCM_16"); sf.write(P/"assets/piste_voix.wav", maitre(vs, -16), SR, subtype="PCM_16"); sf.write(P/"assets/piste_musique.wav", maitre(mus, -18), SR, subtype="PCM_16"); sf.write(P/"assets/piste_effets.wav", maitre(fx, -20), SR, subtype="PCM_16")
i = np.abs(v) > .02; print("voix/reste dB", round(20*np.log10((vs*1.3)[i].std()/(mus[i]+fx[i]*.75).std()), 1))
