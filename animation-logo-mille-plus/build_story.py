import subprocess, sys, math
import numpy as np
from PIL import Image

W,H,FPS,DUR=1080,1920,30,5.0
LOGO_W=940
src=np.array(Image.open('assets/logo-mille-plus.png').convert('RGBA')).astype(np.float32)
A=src[...,3]/255.0
r,g,b=src[...,0],src[...,1],src[...,2]
navy_m=(b>r+10)            # navy = bluish, gold = warm
gold_m=~navy_m
h0,w0=A.shape
xs=np.arange(w0)[None,:].repeat(h0,0)

NAVY=np.array([15,14,71],np.float32)
def make_layer(alpha, rgb):
    """-> premultiplied float32 (h,w,4), upscaled with Lanczos, edges sharpened"""
    s=LOGO_W/w0; nw,nh=LOGO_W,round(h0*s)
    A_up=np.array(Image.fromarray(alpha.astype(np.float32),'F').resize((nw,nh),Image.LANCZOS))
    P=[np.array(Image.fromarray((rgb[...,c]*alpha).astype(np.float32),'F').resize((nw,nh),Image.LANCZOS)) for c in range(3)]
    A_up=np.clip(A_up,0,1)
    A_s=np.clip((A_up-0.5)*1.5+0.5,0,1)          # crisper edges (source is small)
    rgbs=np.stack([np.where(A_up>1e-3,p/np.maximum(A_up,1e-3),0) for p in P],-1)
    rgbs=np.clip(rgbs,0,255)
    return np.concatenate([rgbs*A_s[...,None],A_s[...,None]],-1).astype(np.float32)

navy_rgb=np.broadcast_to(NAVY,(h0,w0,3))
segs={'M':(0,192),'i':(192,235),'l1':(235,277),'l2':(277,318),'e':(318,430)}
letters={}
for k,(x0,x1) in segs.items():
    letters[k]=make_layer(A*(navy_m&(xs>=x0)&(xs<x1)),navy_rgb)
gold_rgb=src[...,:3]
swoosh=make_layer(A*(gold_m&(xs<430)),gold_rgb)
plus=make_layer(A*(gold_m&(xs>=430)),gold_rgb)
lh,lw=swoosh.shape[:2]
OX,OY=(W-lw)//2,(H-lh)//2-60
print('logo',lw,lh,'at',OX,OY)
x0s={k:v[0]*LOGO_W/w0 for k,v in segs.items()}
pcx=(430+ (w0-1))/2*LOGO_W/w0; pcy=None
# plus bbox center
pa=plus[...,3]; yy,xx=np.where(pa>0.5); pcx,pcy=xx.mean(),yy.mean()
gold_static=np.clip(swoosh[...,3]+plus[...,3],0,1)
navy_static=np.clip(sum(l[...,3] for l in letters.values()),0,1)

def clamp(x): return max(0.0,min(1.0,x))
def ease_out_cubic(t): t=clamp(t); return 1-(1-t)**3
def ease_out_back(t,k=1.9): t=clamp(t); return 1+(k+1)*(t-1)**3+k*(t-1)**2
def ease_in_out(t): t=clamp(t); return t*t*(3-2*t)

def over(dst,src_pm,ox,oy):
    h,w=src_pm.shape[:2]
    x0,y0=max(ox,0),max(oy,0); x1,y1=min(ox+w,W),min(oy+h,H)
    if x1<=x0 or y1<=y0: return
    s=src_pm[y0-oy:y1-oy,x0-ox:x1-ox]
    d=dst[y0:y1,x0:x1]
    d[...]=s+d*(1-s[...,3:4])

yy_l,xx_l=np.mgrid[0:lh,0:lw].astype(np.float32)
def render(t):
    cv=np.zeros((H,W,4),np.float32)
    # 1) gold swoosh: diagonal wipe bottom-left -> top-right  (0.35s .. 1.35s)
    p=ease_out_cubic((t-0.35)/1.0)
    if p>0:
        u=(xx_l+0.7*(lh-yy_l))/(lw*0.42+0.7*lh)      # swoosh occupies ~first 42% of width
        f=0.25
        m=np.clip((p*(1+f)-u)/f,0,1)
        sl=swoosh*m[...,None]
        over(cv,sl,OX,OY)
    # 2) navy letters staggered rise + fade (0.95s ..)
    for i,k in enumerate(['M','i','l1','l2','e']):
        lt=(t-(0.95+0.13*i))/0.75
        if lt<=0: continue
        e=ease_out_cubic(lt); dy=int(round((1-e)*70))
        a=clamp(lt*2.2)
        over(cv,letters[k]*a,OX,OY+dy)
    # 3) plus: spin + elastic pop (2.05s .. 2.75s)
    pt=(t-2.05)/0.7
    if pt>0:
        s=max(ease_out_back(pt,2.4),0.001); ang=(1-ease_out_cubic(pt))*-120
        a=clamp(pt*3)
        im=[Image.fromarray(plus[...,c],'F') for c in range(4)]
        th=math.radians(ang); cs,sn=math.cos(th),math.sin(th)
        # inverse affine: out->in
        a11,a12=cs/s,sn/s; a21,a22=-sn/s,cs/s
        c0=pcx-(a11*pcx+a12*pcy); c1=pcy-(a21*pcx+a22*pcy)
        out=np.stack([np.array(i.transform(i.size,Image.AFFINE,(a11,a12,c0,a21,a22,c1),Image.BICUBIC)) for i in im],-1)
        out=np.clip(out,0,None); out[...,3]=np.clip(out[...,3],0,1)
        over(cv,out*a,OX,OY)
    # 4) light sweep over the gold (2.95 .. 3.85s)
    st=(t-2.95)/0.9
    if 0<st<1:
        v=(xx_l+0.55*yy_l)/(lw+0.55*lh)
        pos=-0.2+1.4*ease_in_out(st)
        band=np.exp(-((v-pos)/0.045)**2)
        k=np.zeros((H,W),np.float32)
        kk=band*(0.95*gold_static+0.30*navy_static)
        k[OY:OY+lh,OX:OX+lw]=kk
        A_=cv[...,3:4]; rgb=np.where(A_>1e-4,cv[...,:3]/np.maximum(A_,1e-4),0)
        rgb=rgb+(255-rgb)*k[...,None]
        cv[...,:3]=rgb*A_
    return cv

def frames():
    n=int(round(FPS*DUR))
    for i in range(n):
        yield i,render(i/FPS)

def encode(args,mode):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba' if mode=='rgba' else 'rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']+args,stdin=subprocess.PIPE)
    return p
mp4=encode(['-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart','animation-logo-mille-plus-story-9x16.mp4'],'rgb')
webm=encode(['-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','24','-auto-alt-ref','0','animation-logo-mille-plus-story-9x16-fond-transparent.webm'],'rgba')
import os
os.makedirs('/tmp/claude-0/s/045987045801/scratchpad/anim_story',exist_ok=True)
for i,cv in frames():
    a=cv[...,3:4]
    rgb_white=cv[...,:3]+255*(1-a)
    mp4.stdin.write(np.clip(rgb_white,0,255).astype(np.uint8).tobytes())
    straight=np.where(a>1e-4,cv[...,:3]/np.maximum(a,1e-4),0)
    rgba=np.concatenate([np.clip(straight,0,255),np.clip(a*255,0,255)],-1).astype(np.uint8)
    webm.stdin.write(rgba.tobytes())
    if i in (10,25,40,55,70,85,100,120,149):
        Image.fromarray(np.clip(rgb_white,0,255).astype(np.uint8)).resize((360,640),Image.LANCZOS).save(f'/tmp/claude-0/s/045987045801/scratchpad/anim_story/f{i:03d}.png')
mp4.stdin.close(); webm.stdin.close(); mp4.wait(); webm.wait()
print('done')
