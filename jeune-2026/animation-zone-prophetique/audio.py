import numpy as np, wave
sr=44100; T=8; n=sr*T; t=np.arange(n)/sr; rng=np.random.default_rng(3); out=np.zeros(n)
def add(sig,at,g=1):
    i=int(at*sr); j=min(n,i+len(sig)); 
    if i<n: out[i:j]+=g*sig[:j-i]
def boom(dur=1.2,f0=60):
    d=np.arange(int(dur*sr))/sr; f=38+(f0-38)*np.exp(-d*6); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-d*3.2)
def hit(dur=.5):
    d=np.arange(int(dur*sr))/sr; return (rng.standard_normal(len(d))*np.exp(-d*14)*.5+np.sin(2*np.pi*(120*np.exp(-d*20)+50)*d)*np.exp(-d*9))
def tick(): 
    d=np.arange(int(.12*sr))/sr; return np.sin(2*np.pi*880*d)*np.exp(-d*40)*.35+rng.standard_normal(len(d))*np.exp(-d*60)*.2
# montée 0–1.0 (bruit filtré qui monte) puis impact ZONE à 1.0, PROPHÉTIQUE à 1.9
rs=np.arange(int(1.0*sr))/sr; r=np.convolve(rng.standard_normal(len(rs)),np.ones(6)/6,'same'); add(r*(rs/1.0)**2*.5,0)
add(boom(1.6),1.0,1.0); add(hit(),1.0,.8)
add(boom(1.6,55),1.9,1.0); add(hit(),1.9,.9)
for i,h in enumerate([4.4,4.8,5.2]): add(tick(),h,1.0); add(hit(.25),h,.35)
# lettres : petits clics
for i in range(4): add(tick(),1.0+i*.09,.5)
for i in range(11): add(tick(),1.9+i*.05,.3)
# nappe douce
pad=sum(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t) for f in [110,164.81,220])/8
out+=pad*np.minimum(1,np.maximum(0,(t-1.9)/1.2))*np.minimum(1,(T-t)/1.0)*.5
out*=np.minimum(1,(T-t)/.8)
out=np.tanh(out*1.1); out=out/np.max(np.abs(out))*.89
w=wave.open('son.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
