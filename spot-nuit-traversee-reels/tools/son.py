# Mixage du spot : voix + morceau fourni + effets synthétisés. Usage : python tools/son.py <morceau.wav 44,1 kHz stéréo>
# Morceau : « You Are Good » (Greatman Takit ft. Nathaniel Bassey), extrait 29,35 s -> 59,35 s, 86 bpm. L'explosion du morceau (34,93 s) tombe à 5,581 s : révélation du titre.
import sys, json, pathlib, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
P = pathlib.Path(__file__).resolve().parents[1]; SR = 44100; N = 30*SR; T = np.arange(N)/SR; rng = np.random.default_rng(242); M4 = 240/86; IMP = 2*M4
VOIX = {"a": .30, "b": 5.90, "c1": 8.42, "c2": 9.80, "c3": 11.22, "c4": 12.60, "d": 14.20, "e": 19.62, "f": 25.20}
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x, axis=0)
v = np.zeros(N)
for k, at in VOIX.items():
    x, sr = sf.read(P/f"voix/{k}.wav"); assert sr == SR
    x = x/np.sqrt((x[np.abs(x) > .02]**2).mean())*.16; i = int(at*SR); x[-400:] *= np.linspace(1, 0, 400); v[i:i+len(x)] += x; print(k, at, "->", round(at+len(x)/SR, 2))
v = sosfilt(butter(2, 75, "high", fs=SR, output="sos"), v); v += .35*bp(v, 90, 190)+.30*bp(v, 2600, 6000)           # chaleur et présence
e = np.sqrt(sosfiltfilt(butter(1, 18, fs=SR, output="sos"), v**2).clip(1e-9)); v *= np.minimum(1, (.13/np.maximum(e, 1e-4))**.45)*1.25     # compression
def salle(d, n): x = np.arange(int(d*SR))/SR; r = rng.standard_normal(len(x))*np.exp(-x*6.9/d); return bp(r, 250, 5500)*n
vs = np.stack([v+fftconvolve(v, salle(1.1, .010))[:N], v+fftconvolve(v, salle(1.1, .010))[:N]], 1)
# effets
fx = np.zeros((N, 2))
def put(x, at, g=1., pan=0.):
    i = int(at*SR); x = x[max(0, -i):]; i = max(0, i); x = x[:N-i]; fx[i:i+len(x), 0] += x*g*np.sqrt(.5*(1-pan)); fx[i:i+len(x), 1] += x*g*np.sqrt(.5*(1+pan))
def bruit(d, a, b, forme):                   # souffle filtré dont la hauteur glisse de a à b
    n = int(d*SR); r = rng.standard_normal(n); o = np.zeros(n); L = 14
    for j in range(L):
        c = a*(b/a)**(j/(L-1)); o += bp(r, c*.75, min(c*1.35, 20000), 1)*np.exp(-((np.linspace(0, 1, n)-j/(L-1))/.09)**2)
    return o/np.abs(o).max()*forme(np.linspace(0, 1, n))
whoosh = lambda at, g=.16, pan=0.: put(bruit(.7, 300, 5200, lambda u: np.sin(np.pi*u**1.7)**2), at-.45, g, pan)
def impact(at, g):
    x = np.arange(int(2.6*SR))/SR; s = np.sin(2*np.pi*np.cumsum(38+70*np.exp(-x/.05))/SR)*np.exp(-x/.55); c = bp(rng.standard_normal(len(x)), 120, 3000)*np.exp(-x/.10)*.6; q = bp(rng.standard_normal(len(x)), 3000, 11000)*np.exp(-x/.7)*.12
    put(np.tanh(1.4*(s+c+q)), at, g)
def cloches(at, g):
    for j, m in enumerate((74, 78, 81, 86, 90, 93)):
        x = np.arange(int(1.8*SR))/SR; f = 440*2**((m-69)/12); put((np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*2.76*f*x)*np.exp(-x/.2))*np.exp(-x/.5)*np.minimum(x/.003, 1), at+.055*j, g, (j-2.5)/5)
put(bruit(2.2, 250, 9000, lambda u: u**2.6), IMP-2.2, .26); impact(IMP, .60); cloches(IMP+.02, .035)
impact(.12, .28); impact(.75*M4, .26); cloches(.75*M4, .028); whoosh(3.25, .20); put(bruit(1.7, 900, 300, lambda u: np.sin(np.pi*u)), 3.7, .08)
for j, at in enumerate((3*M4, 3.5*M4, 4*M4, 4.5*M4, 5*M4)): whoosh(at, .17, (-1)**j*.45); impact(at, .15)
whoosh(16.0, .10, -.3); whoosh(17.44, .12, .3); whoosh(7*M4, .17); 
for at in (21.21, 23.02): whoosh(at, .11); impact(at, .14)
put(bruit(1.4, 300, 8000, lambda u: u**2.6), 9*M4-1.4, .18); impact(9*M4, .42); cloches(9*M4+.35, .03); impact(10*M4, .46); cloches(10*M4+.02, .035)
fx += np.stack([fftconvolve(fx[:, c], salle(2.2, .012))[:N] for c in (0, 1)], 1); FD = np.interp(T, [29.25, 29.95], [1, 0])[:, None]
# musique : baissée sous la voix, surtout la voix chantée (médiums au centre)
m, sr = sf.read(sys.argv[1], start=int((34.932-IMP)*SR), frames=N); assert sr == SR
p = sosfiltfilt(butter(1, 2.2, fs=SR, output="sos"), (sosfiltfilt(butter(1, 10, fs=SR, output="sos"), np.abs(v)) > .012).astype(float)).clip(0, 1)
mid, side = m.mean(1), (m[:, 0]-m[:, 1])/2; med = sosfiltfilt(butter(2, [260, 5200], "band", fs=SR, output="sos"), mid); mid = mid-med*.62*p
g = 10**(-(7.5*p)/20)*np.interp(T, [0, .5, IMP-.05, IMP], [.25, .8, .95, 1.1])*.62; mus = np.stack([mid+side, mid-side], 1)*g[:, None]
def fin(x, nom):
    x = x*FD; e = np.abs(x).max(1); from scipy.ndimage import maximum_filter1d, uniform_filter1d
    k = np.minimum(1, .86/np.maximum(maximum_filter1d(e, 441), 1e-6)); x = x*uniform_filter1d(k, 441)[:, None]; sf.write(P/"assets"/nom, x.astype(np.float32), SR, subtype="PCM_16"); print(nom, "crête", round(np.abs(x).max(), 3))
fin((vs*1.25+mus+fx*.8)*.86, "son.wav"); fin((vs*1.25+fx*.8)*.86, "son_sans_musique.wav")
i = np.abs(v) > .02; print("voix/musique (dB) :", round(20*np.log10((vs*1.25)[i].std()/mus[i].std()), 1))
x, _ = sf.read(P/"voix/e.wav"); en = np.convolve(np.abs(x), np.ones(2205)/2205, "same"); s = en < .012; d = np.flatnonzero(np.diff(s.astype(int))); print("pauses e :", [round(19.62+q/SR, 2) for q in d])
x, _ = sf.read(P/"voix/d.wav"); en = np.convolve(np.abs(x), np.ones(2205)/2205, "same"); s = en < .015; d = np.flatnonzero(np.diff(s.astype(int))); print("pauses d :", [round(14.2+q/SR, 2) for q in d])
