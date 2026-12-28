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
o=Image.fromarray((np.dstack([f,al])*255).astype(np.uint8),"RGBA"); o.save("carrousel_traversee_assets/bras_montre.png")
b=Image.new("RGB",o.size,(60,140,90)); b.paste(o,(0,0),o); b.resize((733,1100)).save(S+"bras.png")
