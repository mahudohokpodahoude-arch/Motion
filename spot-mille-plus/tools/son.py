# Musique originale (120 bpm), effets et voix du spot Mille+ : tout est synthétisé ici. Usage : python tools/son.py
import pathlib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
from scipy.ndimage import maximum_filter1d, uniform_filter1d
P = pathlib.Path(__file__).resolve().parents[1]; SR = 44100; D = 38; N = D*SR; T = np.arange(N)/SR; rng = np.random.default_rng(1000)
VOIX = {"a": .10, "b": 3.86, "c": 6.15, "e": 11.10, "f": 14.50, "g": 16.20, "h": 20.60, "i": 27.45, "j": 30.95}
F = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=SR, output="sos"), x, axis=0)
def salle(d, n): x = np.arange(int(d*SR))/SR; return F(rng.standard_normal(len(x))*np.exp(-x*6.9/d), [250, 6500], "band")*n
rev = lambda x, d, n: np.stack([fftconvolve(x[:, c], salle(d, n))[:N] for c in (0, 1)], 1)
def put(b, x, at, g=1., pan=0.):
    i = int(at*SR); x = x[max(0, -i):]; i = max(0, i)
    if i < N: x = x[:N-i]; b[i:i+len(x), 0] += x*g*np.sqrt(.5*(1-pan)); b[i:i+len(x), 1] += x*g*np.sqrt(.5*(1+pan))
bus = lambda: np.zeros((N, 2)); hz = lambda m: 440*2**((m-69)/12); t_ = lambda d: np.arange(int(d*SR))/SR
# voix
v = np.zeros(N)
for k, at in VOIX.items():
    x, sr = sf.read(P/f"voix/{k}.wav"); assert sr == SR
    x = x/np.sqrt((x[np.abs(x) > .02]**2).mean())*.16; x[-400:] *= np.linspace(1, 0, 400); i = int(at*SR); v[i:i+len(x)] += x; print(k, at, "->", round(at+len(x)/SR, 2))
v = F(v, 75, "high"); v = v+.25*F(v, [90, 190], "band")+.3*F(v, [2600, 6500], "band"); e = np.sqrt(sosfiltfilt(butter(1, 18, fs=SR, output="sos"), v**2).clip(1e-9)); v *= np.minimum(1, (.13/np.maximum(e, 1e-4))**.45)*1.25
vs = np.stack([v, v], 1); vs += rev(vs, .7, .006)
# instruments
def kick(): x = t_(.42); return np.tanh(1.8*np.sin(2*np.pi*np.cumsum(47+130*np.exp(-x/.028))/SR)*np.exp(-x/.15))
def clap(): x = t_(.28); return F(rng.standard_normal(len(x)), [900, 7000], "band")*sum(np.exp(-np.maximum(x-d, 0)/(.008 if d < .02 else .075))*(x >= d) for d in (0, .011, .022))*.6
def hat(d): x = t_(d*4); return F(rng.standard_normal(len(x)), 7500, "high")*np.exp(-x/d)
def pluck(m, d=.22, br=6): x = t_(d*4); f = hz(m); return sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1/d+h*br))/h for h in range(1, 9) if f*h < 16000)*np.minimum(x/.002, 1)
def nappe(ms, d):
    x = t_(d); o = np.zeros((len(x), 2))
    for m in ms:
        for c in (0, 1):
            for dt in (-.06, .02, .07): f = hz(m+dt*(1 if c else -1)); o[:, c] += sum(np.sin(2*np.pi*f*h*x+rng.uniform(0, 6))/h**1.35 for h in range(1, 8))
    return o*(np.minimum(x/.03, 1)*np.minimum((d-x)/.06, 1).clip(0))[:, None]/len(ms)
def basse(m, d): x = t_(d); f = hz(m); return np.tanh(1.5*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.12*np.sin(6*np.pi*f*x)))*np.minimum(x/.004, 1)*np.minimum((d-x)/.03, 1)
batt, mel, har, bas = bus(), bus(), bus(), bus(); K = kick()
AC = [(53, (65, 69, 72, 76)), (55, (67, 71, 74, 79)), (57, (64, 69, 72, 76)), (48, (64, 67, 72, 79))]  # Fa, Sol, La mineur, Do
plein = lambda t: 6 <= t < 14 or 16 <= t < 25.75 or 27.5 <= t < 30.5 or 34 <= t < 37
for b in range(19):
    t0 = b*2.; r, ac = AC[(b+1) % 4] if b < 17 else AC[[0, 3][b-17]]
    if b < 18:
        a = nappe(ac, 2.); i = int(t0*SR); har[i:i+len(a)] += a*(1 if plein(t0) else .6)
    for k in range(16):
        t = t0+k*.125; seq = (0, 2, 1, 3, 2, 0, 3, 1, 0, 2, 3, 1, 2, 3, 1, 2)[k]
        if t < 37 and (k % 2 == 0 or plein(t)): put(mel, pluck(ac[seq]+12, .16 if k % 4 else .24), t+(.012 if k % 2 else 0), .16 if plein(t) else .11, (-1)**k*.45)
        if plein(t):
            if k % 4 == 0: put(batt, K, t, .62)
            if k in (4, 12): put(batt, clap(), t, .40)
            if k % 4 == 2: put(batt, hat(.045), t, .13, .2)
            if k % 2: put(batt, hat(.014), t, .055, -.3)
            if k in (2, 3, 6, 8, 10, 11, 14): put(bas, basse(r-12, .115 if k % 2 else .2), t, .26)
        elif t < 4 and k % 8 == 0: put(batt, K, t, .42)
        elif t < 4 and k % 8 == 4: put(batt, clap(), t, .22)
        elif 30.75 <= t < 34 and k % 4 == 0: put(batt, clap(), t, .16)
for j in range(12): put(batt, clap(), 5.0+j*.0833, .05+.02*j); put(batt, clap(), 15.0+j*.0833, .04+.018*j)
put(mel, pluck(84, .8, 2), 36.99, .2); put(mel, pluck(88, .8, 2), 37.0, .16, .4); put(mel, pluck(79, .8, 2), 37.0, .16, -.4)
pompe = np.ones(N)
for q in range(76):
    if plein(q*.5): i = int(q*.5*SR); x = np.arange(int(.5*SR))/SR; pompe[i:i+len(x)] = np.minimum(pompe[i:i+len(x)], .30+.70*np.minimum(x/.28, 1)**1.4)
har = F(har, 180, "high"); har = np.where(((T < 4) | ((T >= 14) & (T < 16)) | ((T > 30.6) & (T < 34)))[:, None], F(har, 1300, "low"), F(har, 5200, "low"))
mus = har*.085*pompe[:, None]+mel*(.45+.55*pompe[:, None])+bas*pompe[:, None]+batt*.9; mus += rev(mel*.8+har*.03, 1.6, .012)
# effets
fx = bus()
def bruit(d, a, b, forme):
    n = int(d*SR); r = rng.standard_normal(n); o = np.zeros(n); L = 14
    for j in range(L): c = a*(b/a)**(j/(L-1)); o += F(r, [c*.75, min(c*1.35, 20000)], "band", 1)*np.exp(-((np.linspace(0, 1, n)-j/(L-1))/.09)**2)
    return o/np.abs(o).max()*forme(np.linspace(0, 1, n))
wh = lambda at, g=.17, pan=0.: put(fx, bruit(.6, 350, 6500, lambda u: np.sin(np.pi*u**1.8)**2), at-.4, g, pan)
mont = lambda at, d, g: put(fx, bruit(d, 260, 9500, lambda u: u**2.6), at-d, g)
def impact(at, g): x = t_(2.); put(fx, np.tanh(1.4*(np.sin(2*np.pi*np.cumsum(40+75*np.exp(-x/.05))/SR)*np.exp(-x/.42)+F(rng.standard_normal(len(x)), [120, 3500], "band")*np.exp(-x/.08)*.6+F(rng.standard_normal(len(x)), 4000, "high")*np.exp(-x/.5)*.1)), at, g)
def pop(at, g=.12, pan=0., f=520): x = t_(.09); put(fx, np.sin(2*np.pi*np.cumsum(f*(1+1.1*x/.09))/SR)*np.exp(-x/.028)*np.minimum(x/.002, 1), at, g, pan)
def clic(at, g=.09, pan=0.): x = t_(.03); put(fx, F(rng.standard_normal(len(x)), [1800, 7000], "band")*np.exp(-x/.004), at, g, pan)
def etincelle(at, g=.05):
    for j, m in enumerate((84, 88, 91, 96, 100)): x = t_(1.2); put(fx, np.sin(2*np.pi*hz(m)*x)*np.exp(-x/.3), at+.05*j, g, (j-2)/3)
for j, at in enumerate((1.42, 2.48, 3.62, 7.24, 11.05, 14.4, 17.28, 20.12, 24.5, 25.9, 30.75, 32.1)): wh(at, .17, (-1)**j*.35)
mont(6, 1.6, .24); mont(16, 1.1, .20); mont(27.4, .6, .18); mont(34, 1., .24)
for at, g in ((.03, .30), (6, .55), (13.8, .34), (16, .50), (19.05, .24), (22.5, .28), (24.98, .26), (27.45, .46), (32.72, .34), (34, .55)): impact(at, g)
for i in range(5): pop(3.85+.13*i, .10, (-1)**i*.6, 420+70*i)
for i in range(8): pop(7.34+.045*i, .07, (i-4)/6, 480+45*i)
for i in range(14): clic(11.62+.85*i/14, .16, .1)
clic(12.62, .22); clic(14.5, .14); etincelle(6.42); etincelle(26.74, .04); etincelle(34.4); etincelle(16.02, .035); pop(35.32, .14); wh(36.4, .07)
fx += rev(fx, 1.4, .010)
# mélange : musique baissée sous la voix
p = sosfiltfilt(butter(1, 2.4, fs=SR, output="sos"), (sosfiltfilt(butter(1, 10, fs=SR, output="sos"), np.abs(v)) > .012).astype(float)).clip(0, 1)
med = F(mus, [900, 5000], "band"); mus = (mus-med*.35*p[:, None])*(10**(-5.5*p/20))[:, None]*.60
x = (vs*1.25+mus+fx*.75)*np.interp(T, [37.4, 37.98], [1, 0])[:, None]*.95; k = np.minimum(1, .88/np.maximum(maximum_filter1d(np.abs(x).max(1), 441), 1e-6)); x *= uniform_filter1d(k, 441)[:, None]
sf.write(P/"assets/son.wav", x.astype(np.float32), SR, subtype="PCM_16"); i = np.abs(v) > .02
print("crête", round(np.abs(x).max(), 3), "| voix/musique dB", round(20*np.log10((vs*1.25)[i].std()/mus[i].std()), 1), "| réduction max dB", round(20*np.log10(k.min()), 1))
