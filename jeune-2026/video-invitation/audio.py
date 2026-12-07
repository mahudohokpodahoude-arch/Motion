# Bande son synthétisée (120 BPM, 30 s) : kick, clap, hi-hat, basse, nappe, montée avant le final.
import numpy as np, wave
sr=44100; T=30; n=sr*T; t=np.arange(n)/sr; rng=np.random.default_rng(7)
out=np.zeros(n)
def add(sig,at,gain=1):
    i=int(at*sr); j=min(n,i+len(sig)); out[i:j]+=gain*sig[:j-i]
def kick():
    d=np.arange(int(.35*sr))/sr; f=45+90*np.exp(-d*28); ph=2*np.pi*np.cumsum(f)/sr
    return np.sin(ph)*np.exp(-d*9)
def clap():
    d=np.arange(int(.22*sr))/sr; return rng.standard_normal(len(d))*np.exp(-d*28)*.5
def hat(op=False):
    d=np.arange(int((.18 if op else .05)*sr))/sr; x=rng.standard_normal(len(d)); x=np.diff(x,prepend=0)
    return x*np.exp(-d*(18 if op else 70))*.25
def bass(f,dur):
    d=np.arange(int(dur*sr))/sr; x=np.sin(2*np.pi*f*d)+.35*np.sin(4*np.pi*f*d)
    return x*np.minimum(1,d*80)*np.exp(-d*3.2)*.55
K=kick();C=clap();H=hat();HO=hat(True)
roots=[55.0,43.65,65.41,49.0]  # A1 F1 C2 G1
for b in range(60):
    at=b*.5; sc=0 if at<4 else 1       # intro : seulement pulsation douce
    add(K,at,.9 if at>=4 else .55)
    if at>=4:
        if b%2==1: add(C,at,.6)
        add(HO if b%2==0 else H,at+.25,.8)
        add(H,at,.5)
        add(bass(roots[(b//8)%4],.5),at,.9)
# nappe d'accords
chords=[[220,261.63,329.63],[174.61,220,261.63],[261.63,329.63,392],[196,246.94,293.66]]
for c in range(15):
    at=c*2.0; seg=np.arange(int(2.0*sr))/sr
    pad=sum(np.sin(2*np.pi*f*seg)+.3*np.sin(2*np.pi*f*2*seg) for f in chords[c%4])/6
    env=np.minimum(1,seg*3)*np.minimum(1,(2.0-seg)*3)
    add(pad*env,at,.22 if at>=4 else .12)
# montée 22-27 s (bruit filtré qui monte) + impact à 27 s
rs=np.arange(int(5*sr))/sr; r=rng.standard_normal(len(rs)); r=np.convolve(r,np.ones(8)/8,'same')
add(r*(rs/5)**2*.35,22)
add(np.sin(2*np.pi*40*np.arange(int(1.2*sr))/sr)*np.exp(-np.arange(int(1.2*sr))/sr*3)*1.0,27)
add(K,27,1.0); add(C,27,.8)
out*=np.minimum(1,(T-t)/1.2)          # fondu final
out=np.tanh(out*1.1); out=out/np.max(np.abs(out))*.89
w=wave.open('musique.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok')
