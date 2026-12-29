# Musique originale, effets et voix du reel : tout est synthétisé ici sauf la voix (voix/*.wav). Usage : python tools/son.py
import json, pathlib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d, uniform_filter1d
P = pathlib.Path(__file__).resolve().parents[1]; V = json.loads((P/"src/minutage.json").read_text()); SR = 44100; D = V["D"]; N = int(D*SR); T = np.arange(N)/SR; rng = np.random.default_rng(2027); d = lambda k: V[k][0]
F = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=SR, output="sos"), x, axis=0)
def salle(s, n): x = np.arange(int(s*SR))/SR; return F(rng.standard_normal(len(x))*np.exp(-x*6.9/s), [250, 6500], "band")*n
rev = lambda x, s, n: np.stack([fftconvolve(x[:, c], salle(s, n))[:N] for c in (0, 1)], 1)
def put(b, x, at, g=1., pan=0.):
    i = int(at*SR); x = x[max(0, -i):]; i = max(0, i)
    if i < N: x = x[:N-i]; b[i:i+len(x), 0] += x*g*np.sqrt(.5*(1-pan)); b[i:i+len(x), 1] += x*g*np.sqrt(.5*(1+pan))
bus = lambda: np.zeros((N, 2)); hz = lambda m: 440*2**((m-69)/12); t_ = lambda s: np.arange(int(s*SR))/SR
# voix : posée phrase par phrase, chaleur dans le grave, un peu de présence
v = np.zeros(N)
for k, at in V["voix"].items():
    x, sr = sf.read(P/f"voix/{k}.wav"); x = resample_poly(x, 147, 80) if sr == 24000 else x; x = x/np.sqrt((x[np.abs(x) > .02]**2).mean())*.16; x[-400:] *= np.linspace(1, 0, 400); i = int(at*SR); x = x[:N-i]; v[i:i+len(x)] += x
v = F(v, 70, "high"); v = v+.32*F(v, [85, 180], "band")+.22*F(v, [2600, 6000], "band"); e = np.sqrt(sosfiltfilt(butter(1, 18, fs=SR, output="sos"), v**2).clip(1e-9)); v *= np.minimum(1, (.13/np.maximum(e, 1e-4))**.4)*1.25
vs = np.stack([v, v], 1); vs += rev(vs, .55, .004)
# instruments
def kick(): x = t_(.42); return np.tanh(1.7*np.sin(2*np.pi*np.cumsum(46+120*np.exp(-x/.028))/SR)*np.exp(-x/.16))
def clap(): x = t_(.28); return F(rng.standard_normal(len(x)), [900, 7000], "band")*sum(np.exp(-np.maximum(x-q, 0)/(.008 if q < .02 else .075))*(x >= q) for q in (0, .011, .022))*.6
def hat(s): x = t_(s*4); return F(rng.standard_normal(len(x)), 7500, "high")*np.exp(-x/s)
def piano(m, s=1.1): x = t_(s*2.2); f = hz(m); return sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*x)*np.exp(-x*(1.6+.9*h)/s)/h**1.25 for h in range(1, 10) if f*h < 15000)*np.minimum(x/.003, 1)
def nappe(ms, s):
    x = t_(s); o = np.zeros((len(x), 2))
    for m in ms:
        for c in (0, 1):
            for q in (-.05, .02, .06): f = hz(m+q*(1 if c else -1)); o[:, c] += sum(np.sin(2*np.pi*f*h*x+rng.uniform(0, 6))/h**1.5 for h in range(1, 7))
    return o*(np.minimum(x/.25, 1)*np.minimum((s-x)/.3, 1).clip(0))[:, None]/len(ms)
def basse(m, s): x = t_(s); f = hz(m); return np.tanh(1.4*(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x)))*np.minimum(x/.006, 1)*np.minimum((s-x)/.05, 1).clip(0)
B = 60/104; M = 4*B; AC = [(49, (61, 65, 68, 72)), (46, (61, 65, 68, 73)), (42, (61, 66, 70, 73)), (44, (60, 63, 68, 75))]     # Réb, Sib m, Solb, Lab
minuit = V["b"][0]+V["b"][1]-.28; ouvre = d("j")-.02
# la grille repart sur « On traverse » puis sur l'ouverture du rideau : les temps forts tombent juste
def jeu(t): return "plein" if d("f2") <= t < d("i")-.1 or ouvre <= t < D-2.6 else "leger" if d("c") <= t < d("e")-.1 else "nu"
batt, mel, har, bas = bus(), bus(), bus(), bus(); K = kick()
for a, z in ((0., d("f2")), (d("f2"), ouvre), (ouvre, D)):
    m = 0
    while a+m*M < z-.05:
        t0 = a+m*M; r, ac = AC[m % 4]; s = min(M+.25, z-t0); q = nappe([r]+list(ac), s); i = int(t0*SR); q = q[:N-i]; har[i:i+len(q)] += q
        for k in range(16):
            t = t0+k*B/4
            if t >= z-.03: break
            J = jeu(t)
            if t < D-2.2 and (k in (0, 3, 6, 10, 12) if J != "nu" else k in (0, 6, 10)): put(mel, piano(ac[(k*5+m) % 4]+(12 if k % 4 else 0), 1.2), t, .20 if J == "plein" else .16, (-1)**k*.4)
            if J == "plein":
                if k in (0, 7, 10): put(batt, K, t, .55)
                if k in (4, 12): put(batt, clap(), t, .30)
                if k % 2 == 0: put(batt, hat(.02), t, .07, .25)
                if k in (0, 3, 6, 10, 14): put(bas, basse(r-12, B*.55), t, .24)
            elif J == "leger":
                if k in (0, 10): put(batt, K, t, .34)
                if k in (4, 12): put(batt, clap(), t, .12)
        m += 1
for j, n in enumerate((61, 65, 68, 73, 77, 80)): put(mel, piano(n, 3.2), D-2.5+.035*j, .22, (j-2.5)/4)
har = F(har, 150, "high"); clair = np.interp(T, [d("f2")-.2, d("f2"), d("i")-.2, d("i"), ouvre-.1, ouvre+.2], [0, 1, 1, 0, 0, 1])[:, None]; har = F(har, 1100, "low")*(1-clair)+F(har, 4200, "low")*clair
mus = har*.085+mel*.8+bas+batt*.85; mus += rev(mel+har*.05, 2.1, .012); mus *= np.interp(T, [0, .5], [.3, 1])[:, None]
# effets
fx = bus()
def bruit(s, a, b, forme):
    n = int(s*SR); r = rng.standard_normal(n); o = np.zeros(n); L = 14
    for j in range(L): c = a*(b/a)**(j/(L-1)); o += F(r, [c*.75, min(c*1.35, 20000)], "band", 1)*np.exp(-((np.linspace(0, 1, n)-j/(L-1))/.09)**2)
    return o/np.abs(o).max()*forme(np.linspace(0, 1, n))
wh = lambda at, g=.13, pan=0.: put(fx, bruit(.6, 300, 5200, lambda u: np.sin(np.pi*u**1.8)**2), at-.4, g, pan)
mont = lambda at, s, g: put(fx, bruit(s, 260, 9000, lambda u: u**2.6), at-s, g)
def impact(at, g): x = t_(2.2); put(fx, np.tanh(1.3*(np.sin(2*np.pi*np.cumsum(38+70*np.exp(-x/.05))/SR)*np.exp(-x/.5)+F(rng.standard_normal(len(x)), [120, 3000], "band")*np.exp(-x/.08)*.5)), at, g)
def pop(at, g=.10, pan=0., f=520): x = t_(.09); put(fx, np.sin(2*np.pi*np.cumsum(f*(1+1.1*x/.09))/SR)*np.exp(-x/.028)*np.minimum(x/.002, 1), at, g, pan)
def tic(at, g, haut): x = t_(.06); put(fx, F(rng.standard_normal(len(x)), [2500, 9000], "band")*np.exp(-x/.004)+.6*np.sin(2*np.pi*(2300 if haut else 1750)*x)*np.exp(-x/.009), at, g, .1)
def cloche(at, g):
    x = t_(3.); put(fx, sum(np.sin(2*np.pi*277.2*h*x)*np.exp(-x*(1+.7*i))*a for i, (h, a) in enumerate(((1, .6), (2, 1), (2.4, .5), (3, .4), (4.2, .3), (5.4, .2))))*np.minimum(x/.002, 1), at, g)
def etincelle(at, g=.045):
    for j, m in enumerate((85, 89, 92, 97, 101)): x = t_(1.3); put(fx, np.sin(2*np.pi*hz(m)*x)*np.exp(-x/.32), at+.05*j, g, (j-2)/3)
for i, k in enumerate(("b", "c", "e", "f", "g", "h", "i")): wh(d(k)-.05, .13, (-1)**i*.35)
a, z = d("b")-.2, minuit
for i in range(15): tic(a+(z-a)*i/14, .16, i % 2)
cloche(minuit, .10); etincelle(minuit+.1); wh(d("d")-.1, .09)
for f in (.12, .42, .68): pop(d("e2")+V["e2"][1]*f, .12, f-.4)
impact(d("e")+.65, .20); mont(d("f2"), 1.1, .16); impact(d("f2"), .46); etincelle(d("g")-.55)
for i, g in enumerate(V["gw"]): pop(g+.04, .10, (-1)**(i+1)*.5, 440+60*i)
for i in range(2): tic(d("h")+.4+.34*i, .16, 0)
for k in ("h", "h2", "h3"): pop(d(k)-.05, .10)
put(fx, bruit(.6, 1500, 5000, lambda u: np.sin(np.pi*u)**.5*(.6+.4*np.sin(40*u))), V["i2"][0]+V["i2"][1]-.62, .035)
mont(ouvre+.3, 1.2, .20); wh(d("j")-.1, .18); impact(ouvre+.3, .60); etincelle(ouvre+.6, .055); pop(d("j3"), .10); etincelle(d("j3")+.2)
fx += rev(fx, 1.6, .010)
# mélange : musique baissée sous la voix, niveau de diffusion
p = sosfiltfilt(butter(1, 2.4, fs=SR, output="sos"), (sosfiltfilt(butter(1, 10, fs=SR, output="sos"), np.abs(v)) > .012).astype(float)).clip(0, 1)
med = F(mus, [900, 5000], "band"); mus = (mus-med*.35*p[:, None])*(10**(-5.5*p/20))[:, None]*.62
x = (vs*1.3+mus+fx*.75)*np.interp(T, [D-.7, D-.03], [1, 0])[:, None]
for _ in range(3):
    y = F(x, 60, "high"); b = y[:len(y)//(SR//5)*(SR//5)].reshape(-1, SR//5, 2).var(1).sum(1); L = 10*np.log10(b[b > b.mean()*.1].mean())-.7; x *= 10**((-14.5-L)/20); k = np.minimum(1, .84/np.maximum(maximum_filter1d(np.abs(x).max(1), 441), 1e-6)); x *= uniform_filter1d(k, 441)[:, None]
sf.write(P/"assets/son.wav", x.astype(np.float32), SR, subtype="PCM_16"); i = np.abs(v) > .02; r = (vs*1.3)[i].std()/(mus[i]+fx[i]*.75).std()
print("crête", round(np.abs(x).max(), 3), "| niveau", round(L, 1), "| voix/reste dB", round(20*np.log10(r), 1))
