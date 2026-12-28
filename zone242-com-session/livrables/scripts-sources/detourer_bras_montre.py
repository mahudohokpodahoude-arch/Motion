# Détoure le bras et la montre (photo Pexels 14587329) et réchauffe la lunette en or -> carrousel_traversee_assets/bras_montre.png
import numpy as np, cv2
from PIL import Image, ImageDraw
from pymatting import estimate_foreground_ml
from scipy import ndimage as ndi
S="/tmp/claude-0/s/018948282644/scratchpad/"
big=Image.open(S+"stock3/big.jpeg").convert("RGB"); im=big.resize((1000,1500),Image.LANCZOS); a=np.asarray(im)
P=[(545,-5),(470,110),(400,240),(376,330),(376,388),(345,393),(290,450),(250,520),(222,615),(226,650),(150,740),(90,830),(-5,888),(-5,1505),(668,1505),(665,1380),(690,1250),(705,1160),(742,1070),(765,985),(800,972),(870,905),(910,805),(895,768),(872,765),(940,690),(1005,625),(1005,-5)]
m=Image.new("L",(1000,1500),0); ImageDraw.Draw(m).polygon(P,fill=255); m=np.asarray(m)
e=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
pad=cv2.copyMakeBorder(m,40,40,40,40,cv2.BORDER_REPLICATE); er=cv2.erode(pad,e(31))[40:-40,40:-40]; di=cv2.dilate(m,e(25))
gc=np.zeros(m.shape,np.uint8); gc[di>0]=2; gc[m>0]=3; gc[er>0]=1
# la languette verte derrière le bracelet reste du fond
g=Image.new("L",(1000,1500),0); ImageDraw.Draw(g).polygon([(205,330),(372,335),(372,384),(340,392),(262,482),(205,480)],fill=255); gc[np.asarray(g)>0]=0
cv2.grabCut(a[...,::-1].copy(),gc,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
r=((gc==1)|(gc==3)); r=ndi.binary_opening(r,iterations=2); lab,n=ndi.label(r); r=lab==1+int(np.argmax(ndi.sum(r,lab,range(1,n+1)))); r=ndi.binary_fill_holes(r)
r=ndi.binary_closing(np.pad(r,20,mode="edge"),iterations=6)[20:-20,20:-20]
W=2200; H=3300; f=np.asarray(big.resize((W,H),Image.LANCZOS)).astype(float)/255
al=cv2.resize(r.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); al=cv2.GaussianBlur(al,(0,0),4,borderType=cv2.BORDER_REPLICATE); al=np.clip((al-.5)/.4,0,1)
f=estimate_foreground_ml(f,al.astype(float))
# lunette et cornes : or plus chaud
k=2.2; yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx-540*k)/(263*k),(yy-706*k)/(263*k)); di=np.hypot((xx-544*k)/(204*k),(yy-706*k)/(208*k))
ring=np.clip((1.005-d)*60,0,1)
L=f.mean(2)
# attaches et remontoir : zones dessinées a la main (repere 1000x1500)
q=Image.new("L",(W,H),0); dr=ImageDraw.Draw(q)
for pts in ([(376,402),(392,399),(480,448),(436,468),(418,458)],[(224,624),(240,622),(284,664),(278,700),(256,680),(230,650)],[(800,696),(876,764),(870,782),(800,748)],[(604,962),(650,942),(704,984),(690,994),(640,984)],[(672,484),(690,464),(718,478),(724,496),(712,512)]):
    dr.polygon([(x*k,y*k) for x,y in pts],fill=255)
q=cv2.GaussianBlur(np.asarray(q).astype(np.float32)/255,(0,0),4); ring=np.maximum(ring,q)
gold=np.stack([np.interp(L,[0,.35,.7,1],v) for v in ([.10,.62,.95,1.0],[.04,.38,.76,.95],[.02,.12,.40,.78])],2)
f=f*(1-ring[...,None]*.82)+gold*(ring[...,None]*.82)
f=np.clip(f*np.array([1.04,.99,.95]),0,1)
# --- affinage : le bras est resserré perpendiculairement à son axe, la montre garde sa taille
AFFINE=.74; MONTRE=.88                      # largeur du bras par rapport à la photo
SC=2.2/k                        # échelle : la planche fait déjà 2,2 px par unité
CXO,CYO=560*2,612*2             # centre du cadran sur l'affiche 2160x2700
br=Image.new("L",(W,H),0); db=ImageDraw.Draw(br)
for pts in ([(380,384),(345,388),(286,448),(244,520),(216,612),(240,624),(284,664),(330,560),(420,468),(396,410)],[(800,745),(872,772),(898,762),(918,805),(872,912),(790,960),(742,972),(704,986),(650,942),(740,860),(790,780)]):
    db.polygon([(x*k,y*k) for x,y in pts],fill=255)
br=cv2.GaussianBlur(np.asarray(br).astype(np.float32)/255,(0,0),3)
sombre=np.clip((.44-cv2.GaussianBlur(f[...,0].astype(np.float32),(0,0),5))/.06,0,1)
sombre=cv2.morphologyEx(sombre.astype(np.float32),cv2.MORPH_CLOSE,e(61)); sombre=cv2.morphologyEx(sombre,cv2.MORPH_OPEN,e(25))   # le bracelet noir, pas la peau
hm=np.maximum(np.maximum(np.clip((1.0-d)*90,0,1),q),br*sombre)*al
f0,al0=f.copy(),al.copy()
# bras nu : la montre d'origine est effacée, la peau reconstruite (teinte lissée + grain copié plus loin sur le bras)
trou=cv2.dilate((np.maximum(np.maximum((d<1.02)*1.,q),br)>.05).astype(np.uint8),e(45))
bord=Image.new("L",(W,H),0); ImageDraw.Draw(bord).polygon([(x*k,y*k) for x,y in [(374,340),(374,388),(222,655),(150,740),(150,1100),(700,1190),(742,1070),(765,985),(940,690),(1005,625),(1005,300)]],fill=255)
bord=cv2.GaussianBlur(np.asarray(bord).astype(np.float32)/255,(0,0),3)
tm=cv2.GaussianBlur(trou.astype(np.float32),(0,0),9)
al=al*(1-tm)+bord*tm
ok=((trou==0)&(al0>.98)).astype(np.float32); z=4; sz=(W//z,H//z)
okz=cv2.resize(ok,sz,interpolation=cv2.INTER_AREA); fz=cv2.resize((f*ok[...,None]).astype(np.float32),sz,interpolation=cv2.INTER_AREA)
n_=cv2.GaussianBlur(okz,(0,0),5); c_=np.where((okz>.5)[...,None],cv2.GaussianBlur(fz,(0,0),5)/np.maximum(n_,1e-3)[...,None],0)
fill=cv2.inpaint((np.clip(c_,0,1)*255).astype(np.uint8),(okz<=.5).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(np.float32)/255
fill=cv2.GaussianBlur(fill,(0,0),4); fill=cv2.resize(fill,(W,H),interpolation=cv2.INTER_CUBIC)
grain=(f-cv2.GaussianBlur(f,(0,0),14))*ok[...,None]
g1=np.roll(grain,(int(300*k),int(-100*k)),(0,1)); g2=np.roll(grain,(int(-330*k),int(60*k)),(0,1))
g=np.where((yy<706*k)[...,None],g1,g2)
f=f*(1-tm[...,None])+np.clip(fill+g,0,1)*tm[...,None]
rgba=np.dstack([f,al]).astype(np.float32)
E=int(200*k); ext=np.zeros((H,W+2*E,4),np.float32); ext[:,E:E+W]=rgba
# prolonge la peau au-delà des bords droit et gauche en recopiant le long du contour
st=int(80*k); dy=int(86*k); dl=int(50*k); ov=int(16*k); r1=np.linspace(0,1,ov)[None,:,None]
for n in range(2):
    x0=E+W+n*st-ov; src=np.vstack([ext[dy:,x0-st:x0+ov],np.repeat(ext[-1:,x0-st:x0+ov],dy,0)])
    w=np.ones((1,st+ov,1)); w[:,:ov]=r1; ext[:,x0:x0+st+ov]=ext[:,x0:x0+st+ov]*(1-w)+src*w
    x1=E-n*st+ov; src=np.vstack([np.repeat(ext[:1,x1-ov:x1+st]*0,dl,0),ext[:-dl,x1-ov:x1+st]])
    w=np.ones((1,st+ov,1)); w[:,-ov:]=r1[:,::-1]; ext[:,x1-st-ov:x1]=ext[:,x1-st-ov:x1]*(1-w)+src*w
c=np.array([544*k+E,706*k]); u=np.array([.6,-.8]); v=np.array([.8,.6])
M=SC*(np.outer(u,u)+AFFINE*np.outer(v,v)); t=np.array([CXO,CYO])-M@c
pre=ext.copy(); pre[...,:3]*=pre[...,3:]
arm=cv2.warpAffine(pre,np.c_[M,t].astype(np.float32),(2160,2700),flags=cv2.INTER_AREA)
head=np.dstack([f0*hm[...,None],hm]).astype(np.float32); SC=SC*MONTRE; t2=np.array([CXO,CYO])-SC*np.array([544*k,706*k])
head=cv2.warpAffine(head,np.array([[SC,0,t2[0]],[0,SC,t2[1]]],np.float32),(2160,2700),flags=cv2.INTER_LINEAR)
sh=cv2.GaussianBlur(np.roll(head[...,3],(26,10),(0,1)),(0,0),20)*.6; arm[...,:3]*=(1-sh)[...,None]
out=head+arm*(1-head[...,3:]); A_=out[...,3:]; rgb=np.where(A_>1e-3,out[...,:3]/np.maximum(A_,1e-3),0)
o=Image.fromarray((np.clip(np.dstack([rgb,A_]),0,1)*255).astype(np.uint8),"RGBA"); o.save("carrousel_traversee_assets/bras_montre.png")
