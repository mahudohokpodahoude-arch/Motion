# Recompose assets/priere.jpg depuis la photo Pexels 12999658 (TEP RO), prolongée en sombre pour l arche
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
S="/tmp/claude-0/s/018948282644/scratchpad/"
im=Image.open(S+"stock2/big.jpeg").convert("RGB")            # 3000x2000, x2.5 de l'aperçu 1200
c=im.crop((int(268*2.5),0,int(838*2.5),2000)); W=1050; H=2375; c=c.resize((W,int(2000*W/c.width)),Image.LANCZOS); h=c.height
c=ImageEnhance.Brightness(c).enhance(1.22); c=ImageEnhance.Contrast(c).enhance(1.03)
a=np.asarray(c).astype(float); a=a*np.array([1.05,.99,.92])
y0=700
bg=np.ones((H,W,3))*np.array([27,5,9.])
# haut : prolongement flou de la robe, qui s'éteint vers le sombre
top=np.asarray(Image.fromarray(np.clip(a[:500],0,255).astype(np.uint8)).transpose(Image.FLIP_TOP_BOTTOM).resize((W,y0)).filter(ImageFilter.GaussianBlur(60))).astype(float)
k=(np.linspace(0,1,y0)**1.6)[:,None,None]; bg[:y0]=bg[:y0]*(1-k)+top*k
b=min(H-y0,h); m=np.ones((b,1,1)); m[:260,0,0]=np.linspace(0,1,260)
lo=np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(60))).astype(float)[:b]
ph=lo*(1-m)+a[:b]*m
f=np.ones(b); f[-260:]=np.linspace(1,0,260); f=f[:,None,None]
bg[y0:y0+b]=bg[y0:y0+b]*(1-f)+ph*f
r=np.clip((np.arange(H)-(y0-560))/900,0,1); r=(r*r*(3-2*r))[:,None,None]
g=np.random.default_rng(1).normal(0,1.2,(H,W,1))
bg=np.array([27,5,9.])*(1-r)+bg*r+g
Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).save("/home/user/Motion/zone242-com-session/livrables/scripts-sources/carrousel_traversee_assets/priere.jpg",quality=94); print(h)
