# Slides écran 1920x1080 (+ 3840x2160) de la Nuit de la Traversée : titre seul, bienvenue, offrandes, heureuse année. Usage : python slides_ecran_traversee.py <sortie>
import sys, base64, io, math, pathlib, random, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
# CODES D'OFFRANDE recopiés de l'affiche fournie par l'équipe : (opérateur, code)
OFFRANDES = [("mtn", "*880*41*010497*"), ("moov", "*855*4*1*332602*")]
HERE = pathlib.Path(__file__).resolve().parent; A = HERE/"carrousel_traversee_assets"; U = A.as_uri(); OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
W, H = 3840, 2160
def uri(im, f="PNG"):
    b = io.BytesIO(); im.save(b, f, quality=94); return f"data:image/{f.lower()};base64," + base64.b64encode(b.getvalue()).decode()
# décor : vrais rideaux de l'affiche, centre reconstruit en dégradé
d = Image.open(A/"decor_titre.jpg").convert("RGB"); d = np.asarray(d.resize((W, round(d.height*W/d.width)), Image.LANCZOS)).astype(np.float32)[300:300+H]
if len(d) < H: d = np.concatenate([d, np.repeat(d[-1:], H-len(d), 0)])
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((xx-W/2)/(W*.52))**2+((yy-H*.44)/(H*.75))**2)
c = np.array([92, 12, 26], np.float32)*np.clip(1-r, 0, 1)[..., None]**1.15 + np.array([36, 4, 11], np.float32)
ang = np.arctan2(xx-W/2, yy+H*.7); c += np.array([46, 15, 9], np.float32)*((.5+.5*np.sin(ang*34))**3*np.clip(1-yy/H, 0, 1)*np.clip(1.2-r, 0, 1))[..., None]
g = np.clip((400-xx)/150, 0, 1)+np.clip((xx-3630)/60, 0, 1); g = cv2.GaussianBlur(np.clip(g, 0, 1), (0, 0), 14)[..., None]
c = c*(1-g)+d*g; c += np.random.default_rng(3).normal(0, 1.3, (H, W, 1)); FOND = uri(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), "JPEG")
def lut(s): return np.stack([np.interp(s, [0, .3, .55, .8, 1], v) for v in ([104, 184, 230, 247, 255], [56, 124, 180, 220, 244], [8, 30, 80, 146, 205])], 2)
def or_(txt, px):
    ft = ImageFont.truetype(str(A/"Cinzel-Bold.ttf"), px); b = ft.getbbox(txt); m = 40; im = Image.new("L", (b[2]-b[0]+2*m, b[3]-b[1]+2*m), 0); ImageDraw.Draw(im).text((m-b[0], m-b[1]), txt, font=ft, fill=255)
    a = np.asarray(im).astype(np.float32)/255; dt = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); h = cv2.GaussianBlur(np.minimum(dt, px*.075), (0, 0), px*.006); gy, gx = np.gradient(h)
    y = np.linspace(0, 1, a.shape[0])[:, None]; s = .60-(gx*.45+gy*.80)*.42+.10*np.sin(y*7.5+.6)*(np.hypot(gx, gy) < .3)+.05*np.random.default_rng(1).normal(0, .5, a.shape)
    q = lut(np.clip(s, 0, 1)); e = np.clip(1-dt/2.2, 0, 1)[..., None]*.35; q = q*(1-e)+np.array([255, 226, 150])*e
    return uri(Image.fromarray(np.dstack([np.clip(q, 0, 255), a*255]).astype(np.uint8), "RGBA"))
R = random.Random(7)
bok = "".join(f'<div class="a" style="left:{R.randint(230,1690)}px;top:{R.randint(20,1040)}px;width:{s}px;height:{s}px;border-radius:50%;background:#e2a36f;opacity:{R.uniform(.08,.3):.2f};filter:blur({s/14:.1f}px)"></div>' for s in [R.choice((8, 12, 18, 30, 46, 64)) for _ in range(34)])
def feu(x, y, ray, n, coul):          # feu d'artifice vectoriel
    o = ""
    for i in range(n):
        a = 2*math.pi*i/n+R.uniform(-.05, .05)
        for k, (r0, r1) in enumerate(((.16, .55), (.5, 1))):
            L = ray*R.uniform(.86, 1.06); x0, y0, x1, y1 = (x+math.cos(a+k*.09)*L*r0, y+math.sin(a+k*.09)*L*r0, x+math.cos(a+k*.09)*L*r1, y+math.sin(a+k*.09)*L*r1+ray*.05*k)
            o += f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{coul}" stroke-width="{2.6-k*.9:.1f}" stroke-linecap="round" opacity="{.35+.35*k}"/><circle cx="{x1:.0f}" cy="{y1:.0f}" r="{3.6-k*.6:.1f}" fill="#fff1c9"/>'
    return f'<circle cx="{x}" cy="{y}" r="{ray*.9}" fill="url(#h)"/>' + o
CSS = f"""<meta charset=utf-8><style>@font-face{{font-family:B;font-weight:700;src:url('{U}/BigShoulders-Bold.ttf')}}@font-face{{font-family:B;font-weight:400;src:url('{U}/BigShoulders-Regular.ttf')}}@font-face{{font-family:C;font-weight:600;font-style:italic;src:url('{U}/cormorant-garamond-latin-600-italic.woff2')}}
@font-face{{font-family:Z;font-weight:700;src:url('{U}/Cinzel-Bold.ttf')}}*{{box-sizing:border-box;margin:0}}.a{{position:absolute}}body{{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:B;color:#fff;line-height:1}}.c{{left:0;width:1920px;text-align:center}}.i{{font:italic 600 80px/1 C;color:#fbeedd}}.o{{filter:drop-shadow(0 8px 10px #1a0206cc) drop-shadow(0 0 46px #e8963f66)}}
.f{{display:flex;align-items:center;justify-content:center;gap:34px}}.f:before,.f:after{{content:"";width:230px;height:3px;background:linear-gradient(90deg,#d9ab4e00,#ecc676)}}.f:after{{transform:scaleX(-1)}}</style><img class="a" src="{FOND}" style="left:0;top:0;width:1920px;height:1080px">{bok}"""
logo = lambda h, t: f'<img class="a" src="{U}/logo.png" style="left:{960-h*.504:.0f}px;top:{t}px;height:{h}px">'
im = lambda s, w, t: f'<div class="a c" style="top:{t}px"><img class="o" src="{s}" style="width:{w}px"></div>'
T = (HERE.parents[2]/"spot-nuit-traversee-reels/assets/titre.png").as_uri()
bienv = CSS.replace(bok, "")+'<div class="a" style="inset:0;background:radial-gradient(ellipse 62% 66% at 50% 58%,#0000 30%,#1a0207b8 100%)"></div>'+logo(112, 44)+'<div class="a c" style="top:212px;font:700 104px/1 Z;letter-spacing:.2em;text-indent:.2em;color:#fff;text-shadow:0 4px 14px #120104cc,0 0 34px #ffffff33">BIENVENUE</div><div class="a c i f" style="top:334px;font-size:60px;gap:28px">à la</div>'+im(T, 1300, 404)
def rang(n, code):
    px = Image.open(A/f"offrande_{n}.png").convert("RGB").getpixel((2, 2)); return f'<div style="display:flex;width:1480px;height:236px;border:3px solid #d9ab4e;border-radius:28px;overflow:hidden;background:#25070dE6;box-shadow:0 14px 34px #12010499"><div style="flex:0 0 430px;background:rgb{px};display:flex;align-items:center;justify-content:center"><img src="{U}/offrande_{n}.png" style="height:214px"></div><div class="t" style="flex:1;display:flex;align-items:center;justify-content:center;font-size:132px;font-weight:700;letter-spacing:.03em;white-space:nowrap">{code}</div></div>'
offr = CSS+logo(132, 44)+im(or_("OFFRANDE", 420), 1060, 214)+f'<div class="a" style="left:0;width:1920px;top:478px;display:flex;flex-direction:column;align-items:center;gap:40px">{"".join(rang(*o) for o in OFFRANDES)}</div>'
fx = f'<svg class="a" style="left:0;top:0" width="1920" height="1080"><defs><radialGradient id="h"><stop offset="0" stop-color="#ffb45a" stop-opacity=".34"/><stop offset="1" stop-color="#ffb45a" stop-opacity="0"/></radialGradient></defs>{feu(400,300,190,30,"#ecc676")}{feu(1520,270,205,32,"#ecc676")}{feu(330,730,130,24,"#d98a78")}{feu(1600,700,140,24,"#d98a78")}{feu(640,140,95,20,"#fff0c4")}{feu(1270,130,90,20,"#fff0c4")}</svg>'
an = CSS+fx+logo(140, 52)+im(or_("HEUREUSE ANNÉE", 300), 1120, 236)+im(or_("2027", 900), 1300, 424)
titre = CSS.split('<img class="a"')[0]+f'<img class="a" src="{U}/decor_titre.jpg" style="left:0;top:-92px;width:1920px"><div class="a" style="left:0;top:820px;width:1920px;height:260px;background:linear-gradient(#0000,#2b0a10cc)"></div>'+logo(150, 44)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
    for nom, h in (("00_Titre", titre), ("01_Bienvenue", bienv), ("02_Offrande", offr), ("03_Heureuse_Annee_2027", an)):
        t = HERE/"_slide.html"; t.write_text(h); pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300); o = OUT/f"Slide_{nom}_3840x2160.png"; pg.screenshot(path=str(o)); t.unlink()
        Image.open(o).convert("RGB").resize((1920, 1080), Image.LANCZOS).save(OUT/f"Slide_{nom}_1920x1080.png")
    b.close()
