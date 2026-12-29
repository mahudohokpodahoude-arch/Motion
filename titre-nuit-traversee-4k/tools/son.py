# Son original synthétisé : rideau, écriture scintillante, impact à 5 s, accord tenu. Usage : python tools/son.py
import pathlib, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
SR, D = 48000, 12; n = SR*D; t = np.arange(n)/SR; r = np.random.default_rng(4); st = np.zeros((n, 2))
env = lambda a, b, c, d: np.interp(t, [a, b, c, d], [0, 1, 1, 0], left=0, right=0)
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
def add(x, g, pan=0.): st[:, 0] += x*g*np.cos((pan+1)*np.pi/4); st[:, 1] += x*g*np.sin((pan+1)*np.pi/4)
for p in (-.6, .6): add(bp(r.normal(size=n), 180, 900)*env(.5, 1.6, 2., 3.2)**2, .55, p); add(bp(r.normal(size=n), 1200, 5000)*env(.6, 1.5, 1.8, 2.9)**2, .10, p)
for p in (-.5, .5): add(bp(r.normal(size=n), 700, 7000)*np.where(t < 5, np.exp((t-5)*2.2), 0)*env(2.2, 4.9, 4.98, 5.), .45, p)
def cloche(f, a, g, pan, d=1.6):
    q = np.clip(t-a, 0, None); add(sum(np.sin(2*np.pi*f*m*q)*np.exp(-q*k/d)*w for m, w, k in ((1, 1, 3), (2.01, .35, 5), (3.02, .18, 8)))*(t >= a)*np.minimum(q/.004, 1), g, pan)
G = [587.33, 739.99, 880, 1174.66, 1479.98, 1760, 2349.32]
for i in range(15): u = i/14; cloche(G[i % 5+1]*(1 if i % 3 else 2), 1.8+1.15*u, .035, u*1.4-.7)
for i in range(18): u = i/17; cloche(G[(i*2) % 5+1]*(1 if i % 3 else 2), 2.7+1.55*u, .040, u*1.4-.7)
for i, f in enumerate((1174.66, 1479.98, 1760, 2349.32)): cloche(f, 4.4+i*.13, .06, .7)
q = np.clip(t-5, 0, None); on = t >= 5; ph = 2*np.pi*np.cumsum(np.where(on, 44+75*np.exp(-q*16), 0))/SR
add(np.sin(ph)*np.exp(-q*2.1)*on, .85); add(bp(r.normal(size=n), 60, 2200)*np.exp(-q*7)*on, .6); add(bp(r.normal(size=n), 5000, 12000)*np.exp(-q*2.2)*on, .07)
for f, g in ((73.42, .13), (146.83, .10), (220, .075), (293.66, .07), (369.99, .055), (440, .045), (587.33, .03)):
    for dt, p in ((-.0025, -.7), (0, 0), (.0027, .7)): add(sum(np.sin(2*np.pi*f*(1+dt)*m*t+m)/m**1.7 for m in range(1, 6))*(env(.2, 2.5, 4.6, 5.)*.32+env(4.98, 5.12, 8.5, 12)), g*.55, p)
for i, a in enumerate((5.75, 6.3, 6.9, 7.5, 8.1, 9.05, 9.6, 10.2)): cloche(G[(i*3) % 7], a, .035, np.sin(i*2.1)*.7, 2.2)
k = int(2.4*SR); ir = r.normal(size=(k, 2))*np.exp(-np.arange(k)/SR*2.6)[:, None]; ir /= np.sqrt((ir**2).sum(0)); w = np.stack([fftconvolve(st[:, c], ir[:, c])[:n] for c in (0, 1)], 1)
o = st*.8+w*.42; o *= np.interp(t, [0, .05, 11.2, 12], [0, 1, 1, 0])[:, None]; o = np.tanh(o/np.abs(o).max()*1.5); o *= .89/np.abs(o).max()
wavfile.write(pathlib.Path(__file__).resolve().parents[1]/"assets/son.wav", SR, (o*32767).astype(np.int16))
