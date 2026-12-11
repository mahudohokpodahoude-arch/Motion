# Extrait les photos N&B d'Achille et d'Herman depuis leurs affiches (photo grise sur fond saturé).
import numpy as np
from PIL import Image, ImageFilter
U='/root/.claude/uploads/12d4e777-c4b0-5943-90a7-86ae1ad87cca/'
def extract(src, box, out, thr=0.10):
    im=Image.open(U+src).convert('RGB'); a=np.asarray(im).astype(np.float32); H,W=a.shape[:2]; s=W/1600
    x0,y0,x1,y1=[int(v*s) for v in box]
    mx=a.max(2); mn=a.min(2); sat=(mx-mn)/(mx+1e-6)
    m=np.zeros((H,W),np.uint8); m[y0:y1,x0:x1]=((sat[y0:y1,x0:x1]<thr)*255).astype(np.uint8)
    mi=Image.fromarray(m).filter(ImageFilter.MedianFilter(9))
    mi=mi.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.MinFilter(25))      # fermeture : bouche les trous
    mi=mi.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6))
    al=np.asarray(mi).astype(np.float32)/255
    # bas de la photo : dernière ligne encore bien couverte, puis fondu doux
    sub=al[y0:y1,x0:x1]; cols=(sub.max(0)>.5); wbb=max(cols.sum(),1)
    cov=(sub>.5).sum(1)/wbb; ok=np.where(cov>.55*cov.max())[0]; yb=y0+ok.max()
    h=yb-y0; yy=np.arange(H)[:,None]
    fade=np.clip((yb-yy)/(h*.22),0,1); al=al*fade; al[yb:]=0
    g=np.asarray(im.convert('L')).astype(np.float32)
    rgba=np.dstack([g,g,g,al*255]).astype(np.uint8)
    img=Image.fromarray(rgba,'RGBA'); bb=img.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); img=img.crop(bb); img.save(out); print(out,img.size,'yb',yb/s)
extract('48ddac5e-image.png',(560,330,1500,1010),'achille_cut.png')
extract('e94fd228-image.png',(540,312,1600,1010),'herman_cut.png')
S='/tmp/claude-0/-home-user-Motion/12d4e777-c4b0-5943-90a7-86ae1ad87cca/scratchpad/'
W=Image.new('RGB',(1400,560),(60,20,40))
for i,n in enumerate(['achille_cut.png','herman_cut.png']):
    im=Image.open(n); im.thumbnail((680,540)); W.paste(im,(i*700,10),im)
W.save(S+'cuts.png')
