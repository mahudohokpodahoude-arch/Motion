# Prépare les visuels du spot : mots en or 3D, photos teintées aux couleurs de l'affiche, logo, personnages. Usage : python tools/visuels.py <dossier photos> <groupe detouré.png> <enfants.png>
import sys, pathlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
P = pathlib.Path(__file__).resolve().parents[1]; A = P/"assets"; PH = pathlib.Path(sys.argv[1]); F = A/"polices"
SRC = P.parent/"zone242-com-session/livrables/scripts-sources/carrousel_traversee_assets"
OFF = Image.open(SRC/"affiche_officielle.webp").convert("RGB"); f = OFF.width/1295
lut = lambda s: np.stack([np.interp(s, [0, .3, .55, .8, 1], v) for v in ([104, 184, 230, 247, 255], [56, 124, 180, 220, 244], [8, 30, 80, 146, 205])], 2)
C = {}
def mot(nom, txt, px):
    """Lettres en or biseauté, même matière que le titre de l'affiche."""
    ft = ImageFont.truetype(str(F/"Cinzel-Bold.ttf"), px); b = ft.getbbox(txt); m = 40
    im = Image.new("L", (b[2]-b[0]+2*m, b[3]-b[1]+2*m), 0); ImageDraw.Draw(im).text((m-b[0], m-b[1]), txt, font=ft, fill=255)
    a = np.asarray(im).astype(np.float32)/255; dt = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); r = px*.075
    h = cv2.GaussianBlur(np.minimum(dt, r), (0, 0), px*.006); gx, gy = np.gradient(h, axis=1), np.gradient(h, axis=0)
    yy = np.linspace(0, 1, a.shape[0])[:, None]; s = .60+.42*(-gx*.45-gy*.80)*-1*-1 + .10*np.sin(yy*7.5+.6)*(np.hypot(gx, gy) < .3)
    s += .05*np.random.default_rng(1).normal(0, .5, a.shape); c = lut(np.clip(s, 0, 1)); bord = np.clip(1-dt/2.2, 0, 1)[..., None]; c = c*(1-bord*.35)+np.array([255, 226, 150])*bord*.35
    o = Image.fromarray(np.dstack([np.clip(c, 0, 255), a*255]).astype(np.uint8), "RGBA"); o.save(A/f"or_{nom}.png"); C[nom] = {"w": o.width, "h": o.height, "x": [0]+[round(m-b[0]+ft.getlength(txt[:i])) for i in range(1, len(txt))]+[o.width]}
for c in "0267": mot(c, c, 560)
for n, t in (("louange", "LOUANGE"), ("adoration", "ADORATION"), ("priere", "PRIÈRE"), ("communion", "COMMUNION")): mot(n, t, 250)
mot("31", "31", 620); mot("21h30", "21H30", 330); mot("zone242", "ZONE 242", 230)
(A/"lettres.json").write_text(__import__("json").dumps(C))
def teinte(g):       # dégradé bordeaux -> caramel -> champagne
    return np.stack([np.interp(g, [0, .22, .5, .78, 1], v) for v in ([12, 74, 164, 232, 255], [1, 8, 62, 178, 240], [4, 22, 40, 118, 214])], 2)
def photo(nom, fic, box, gamma=1., devant=None, mix=0.):
    im = Image.open(fic).convert("RGB"); w, h = im.size; x0, y0, x1 = box; hh = (x1-x0)*w*16/9
    x = im.crop((int(x0*w), int(y0*h), int(x1*w), int(y0*h+hh))).resize((1240, 2204), Image.LANCZOS); a = np.asarray(x).astype(np.float32)/255
    g = a.max(2)*.5+a.mean(2)*.5; lo, hi = np.percentile(g, 1), np.percentile(g, 99.3); g = np.clip((g-lo)/(hi-lo), 0, 1)**gamma; c = teinte(g)*(1-mix)+a*255*mix
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(A/f"ph_{nom}.jpg", quality=92)
    if devant:       # silhouettes sombres, à passer devant le mot
        gb = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 2.2); al = 1-np.clip((gb-devant[0])/(devant[1]-devant[0]), 0, 1); y = np.linspace(0, 1, 2204)[:, None]; al *= np.clip((y-devant[2])/.03, 0, 1)
        n, lab, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8)); gros = lab == 1+st[1:, 4].argmax(); al *= cv2.GaussianBlur(cv2.dilate(gros.astype(np.uint8), np.ones((5, 5))).astype(np.float32), (0, 0), 1.5)
        Image.fromarray(np.dstack([np.clip(c, 0, 255), al*255]).astype(np.uint8), "RGBA").save(A/f"ph_{nom}_devant.png")
photo("louange", PH/"b39006350.jpg", (.0, .0, .84), 1.9, (.055, .14, .28))
photo("adoration", PH/"b15689008.jpg", (.08, .0, .92), 1.1)
photo("communion", PH/"b7520369.jpg", (.05, .0, .89), 1.0)
photo("priere", PH.parent/"stock2/big.jpeg", (.268, .0, .643), .72, mix=.30)
# logo : relevé sur l'affiche officielle, sans déformation
l = np.asarray(OFF.crop([int(v*f) for v in (574, 52, 722, 200)])).astype(np.float32); al = np.clip((l.min(2)-28)/190, 0, 1)
Image.fromarray(np.dstack([np.full_like(l, 255), al*255]).astype(np.uint8), "RGBA").resize((750, 750), Image.LANCZOS).save(A/"logo.png")
OFF.resize((2160, round(2160*OFF.height/OFF.width)), Image.LANCZOS).save(A/"affiche.jpg", quality=93)
# personnages : pixels d'origine, seul le reste du titre doré et le bas (adresse) sont retirés
g = Image.open(sys.argv[2]).convert("RGBA"); a = np.array(g); a[186:236, 1942:2131, 3] = 0; Image.fromarray(a).save(A/"groupe.png")
