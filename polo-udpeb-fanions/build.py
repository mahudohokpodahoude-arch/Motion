import math, subprocess
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter, label, binary_fill_holes, binary_erosion, binary_dilation
COL=['#0d4a22','#5db63c','#b6ea6a','#2f8f2f']
def flag(p,t,w,l,fill):
    # triangle hanging from point p, base along tangent t, apex along normal n (down)
    n=(-t[1],t[0]); 
    if n[1]<0: n=(-n[0],-n[1])
    a=(p[0]-t[0]*w/2,p[1]-t[1]*w/2); b=(p[0]+t[0]*w/2,p[1]+t[1]*w/2); c=(p[0]+n[0]*l,p[1]+n[1]*l)
    return f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="{fill}"/>'
def bez(P0,P1,P2,t):
    x=(1-t)**2*P0[0]+2*(1-t)*t*P1[0]+t*t*P2[0]; y=(1-t)**2*P0[1]+2*(1-t)*t*P1[1]+t*t*P2[1]
    dx=2*(1-t)*(P1[0]-P0[0])+2*t*(P2[0]-P1[0]); dy=2*(1-t)*(P1[1]-P0[1])+2*t*(P2[1]-P1[1]); d=math.hypot(dx,dy)
    return (x,y),(dx/d,dy/d)
s=[]
# BACK: drooping garland shoulder to shoulder
P0,P1,P2=(990,505),(1215,735),(1440,505)
s.append(f'<path d="M{P0[0]},{P0[1]} Q{P1[0]},{P1[1]} {P2[0]},{P2[1]}" fill="none" stroke="#0d4a22" stroke-width="5"/>')
N=8
for i in range(N):
    t=(i+.5)/N; p,tg=bez(P0,P1,P2,t); s.append(flag(p,tg,92,112,COL[i%4]))
# FRONT: vertical line down the left flank, flags pointing inward (right)
Q0,Q1,Q2=(300,800),(262,1045),(300,1290)
s.append(f'<path d="M{Q0[0]},{Q0[1]} Q{Q1[0]},{Q1[1]} {Q2[0]},{Q2[1]}" fill="none" stroke="#0d4a22" stroke-width="5"/>')
M=9
for i in range(M):
    t=(i+.5)/M; p,tg=bez(Q0,Q1,Q2,t)
    n=(abs(tg[1]),-tg[0]*0+0)  # flags point right
    nx=(1.0,0.0)
    a=(p[0]-tg[0]*44,p[1]-tg[1]*44); b=(p[0]+tg[0]*44,p[1]+tg[1]*44); c=(p[0]+nx[0]*108,p[1])
    s.append(f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="{COL[i%4]}"/>')
open('motif.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1600" viewBox="0 0 1600 1600">'+''.join(s)+'</svg>')
U='/root/.claude/uploads/09cced4e-27e1-5f1e-86ff-b6fb748dc57a/'
a=np.array(Image.open(U+'44f296d3-image.jpg').convert('RGB')).astype(float)
b=np.array(Image.open(U+'c859d1e5-image.jpg').convert('RGB')).astype(float)
H,W=a.shape[:2]
r,bl=a[...,0],a[...,2]
m=((bl-r)>3); m[:620]=False; m[760:]=False; m=binary_dilation(m,iterations=3); m[:620]=False; m[760:]=False
al=gaussian_filter(m.astype(float),1.0)[...,None]; al[:620]=0; al[760:]=0
a=a*(1-al)+b*al
x0,x1,y0,y1=182,362,522,594
mask=np.zeros((H,W)); mask[y0:y1,x0:x1]=1; valid=1-mask
fill=np.stack([gaussian_filter(a[...,c]*valid,14)/np.maximum(gaussian_filter(valid,14),1e-3) for c in range(3)],-1)
fill+=np.random.default_rng(1).normal(0,.9,(H,W,1))
soft=gaussian_filter(mask,2.5)[...,None]; base=a*(1-soft)+fill*soft
nw=(base.min(2)>=251); lab,n=label(nw); bg=np.zeros_like(nw)
for l in set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]):
    if l: bg|=(lab==l)
shirt=binary_fill_holes(~bg)
# keep motif off collar/cuffs: restrict vertical ranges
shirt=gaussian_filter(binary_erosion(shirt,iterations=2).astype(float),0.8)[...,None]
mo=np.array(Image.open('motif.png').convert('RGBA')).astype(float)
ma=mo[...,3:4]/255*shirt
lum=np.clip(base.mean(2,keepdims=True)/238,0,1.04)
out=base*(1-ma)+np.clip(mo[...,:3]*lum,0,255)*ma
lg=Image.open('/home/user/Motion/affiche-udpeb-130x100/assets/logo-udpeb-hd.png').convert('RGBA'); lg=lg.crop(lg.getbbox())
h=100; w=round(lg.width*h/lg.height); lg=lg.resize((w,h),Image.LANCZOS)
L=np.array(lg).astype(float); la=L[...,3:4]/255
px,py=271-w//2,556-h//2; reg=out[py:py+h,px:px+w]; fab=np.clip(reg/235.,0,1.05)
out[py:py+h,px:px+w]=reg*(1-la)+np.clip(L[...,:3]*fab,0,255)*la
im=Image.fromarray(np.clip(out,0,255).astype(np.uint8)); im.save('polo-UDPEB-fanions.png')
im.resize((1000,1000),Image.LANCZOS).save('/tmp/claude-0/-home-user-Motion/09cced4e-27e1-5f1e-86ff-b6fb748dc57a/scratchpad/work/fan_small.png')
