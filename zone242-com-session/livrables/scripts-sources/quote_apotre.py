# Cartes « pensée » de l'Apôtre Amos Elite (style carte citation + textures de l'affiche Chambre Haute), 1080×1350 → 2160×2700.
# Usage : python quote_apotre.py <dossier_sortie> <numeros ex: 1,2> <detourage.png> <affiche_chambre_haute.jpg>
import pathlib, sys, shutil, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("zone242-motion-3d/assets/fonts/montserrat-latin-300-normal.woff2", "m3.woff2"), ("zone242-motion-3d/assets/fonts/montserrat-latin-400-normal.woff2", "m4.woff2"), ("zone242-motion-3d/assets/fonts/montserrat-latin-700-normal.woff2", "m7.woff2"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png")]:
    shutil.copy(R / src, T / n)
shutil.copy(sys.argv[3], T / "amos.png")
lg = Image.open(HERE / "logo_chambre_haute.png").convert("RGBA"); lg.crop(lg.getbbox()).save(T / "chaute.png")
# photo floue (ambiance, comme le public flou de l'affiche) + icônes réseaux extraites de l'affiche
pos = Image.open(sys.argv[4]).convert("RGB"); k = pos.width / 1600
pos.crop((0, round(420 * k), round(760 * k), round(1500 * k))).save(T / "ghost.jpg", quality=92)
ic = np.asarray(pos.crop((round(1250 * k), round(145 * k), round(1415 * k), round(192 * k)))).astype(float)
al = np.clip((ic.min(2) - 120) / 90, 0, 1); rgba = np.dstack([np.full(al.shape, 255), np.full(al.shape, 255), np.full(al.shape, 255), al * 255]).astype(np.uint8)
Image.fromarray(rgba, "RGBA").save(T / "social.png")
IMG = [int(v) for v in (sys.argv[5] if len(sys.argv) > 5 else '-328,479,1208').split(',')]
Q = {1: ("L'être humain<br>est un <span class='k'>tabernacle.</span>",), 2: ("Les choses de Dieu sont visibles mais elles sont <span class='k'>visiblement cachées.</span>",), 3: ("Dieu est <span class='k'>anti&#8209;logique.</span>",), 4: ("L'absence de la vie de Dieu, c'est <span class='k'>la&nbsp;mort.</span>",), 5: ("Dès le premier jour où nous sommes sauvés, ce à quoi Dieu s'intéresse, c'est <span class='k'>notre&nbsp;âme.</span>",), 6: ("Si tu n'as pas Jésus,<br>tu n'es <span class='k'>pas&nbsp;à&nbsp;la&nbsp;mode.</span>",), 7: ("Si tu ne pries pas,<br>tu n'es <span class='k'>pas&nbsp;à&nbsp;la&nbsp;mode.</span>",), 8: ("Si tu n'as pas envie d'être dans la présence de Dieu, tu n'es <span class='k'>pas&nbsp;à&nbsp;la&nbsp;mode.</span>",), 9: ("C'est parce que les gens n'acceptent pas <span class='k'>la gloire de Dieu</span> que leur vie ne&nbsp;change&nbsp;pas.",), 10: ("C'est la responsabilité d'un enfant de Dieu de protéger <span class='k'>les&nbsp;portes de son&nbsp;âme.</span>",), 11: ("La porte de la gloire de Dieu, c'est <span class='k'>l'amour.</span>",)}
import re
def fsize(t):
    n=len(re.sub('<[^>]+>','',t))
    if t.startswith('Si tu'): return 58
    return 78 if n<=40 else 66 if n<=55 else 58 if n<=75 else 52
def page(n):
    txt = Q[n][0]
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;font-weight:300;src:url(m3.woff2)}}@font-face{{font-family:M;font-weight:400;src:url(m4.woff2)}}@font-face{{font-family:M;font-weight:700;src:url(m7.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:M;color:#fff;background:#0d0f12}}.a{{position:absolute}}
.streak{{height:1000px;border-radius:50%;filter:blur(2.5px);mix-blend-mode:screen;background:linear-gradient(180deg,transparent,rgba(255,120,30,.9) 45%,rgba(255,60,10,.6) 70%,transparent)}}
.k{{font-weight:700}}
.q{{left:489px;top:380px;width:560px;font-weight:300;font-size:78px;line-height:1.08;letter-spacing:-.01em;text-shadow:0 2px 3px rgba(0,0,0,.55),0 8px 28px rgba(0,0,0,.65)}}
.tag{{left:489px;top:763px;width:391px;height:72px;background:linear-gradient(180deg,#f4f1ee,#e0dcd8);filter:drop-shadow(0 0 26px rgba(255,236,170,.45)) drop-shadow(0 8px 12px rgba(0,0,0,.5))}}
.tagt{{left:489px;top:763px;width:391px;height:72px;display:flex;align-items:center;padding-left:36px;font-weight:400;font-size:33px;color:#1a1d22}}
.arc{{border-radius:50%;border:3px solid rgba(255,255,255,.10);filter:blur(2px)}}
</style>
<div class="a" style="inset:0;-webkit-mask-image:linear-gradient(180deg,transparent 15%,#000 45%,#000 75%,transparent 100%);mask-image:linear-gradient(180deg,transparent 15%,#000 45%,#000 75%,transparent 100%)"><img class="a" src="ghost.jpg" style="left:-60px;top:330px;width:760px;filter:blur(6px) brightness(.5) contrast(1.1);opacity:.5;-webkit-mask-image:linear-gradient(90deg,#000 45%,transparent 100%);mask-image:linear-gradient(90deg,#000 45%,transparent 100%)"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 72% 28%,rgba(70,76,88,.5),rgba(13,15,18,0) 62%),linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.45))"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 85% 105%,rgba(210,30,22,.45),rgba(210,30,22,0) 55%)"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 80% 8%,rgba(255,120,40,.55),rgba(255,70,20,.2) 35%,rgba(0,0,0,0) 62%)"></div>
<div class="a arc" style="left:60px;top:240px;width:760px;height:1300px"></div><div class="a arc" style="left:150px;top:330px;width:580px;height:1200px;border-color:rgba(255,255,255,.07)"></div><div class="a arc" style="left:-120px;top:260px;width:560px;height:1250px;border-color:rgba(255,255,255,.06)"></div>
<div class="a streak" style="left:690px;top:-300px;width:10px;transform:rotate(24deg)"></div><div class="a streak" style="left:760px;top:-320px;width:26px;transform:rotate(24deg);opacity:.7"></div>
<div class="a streak" style="left:850px;top:-260px;width:8px;transform:rotate(25deg)"></div><div class="a streak" style="left:930px;top:-330px;width:34px;transform:rotate(25deg);opacity:.6"></div>
<div class="a streak" style="left:1010px;top:-220px;width:12px;transform:rotate(26deg)"></div><div class="a streak" style="left:600px;top:-340px;width:7px;transform:rotate(23deg);opacity:.6"></div>
<img class="a" src="amos.png" style="left:{IMG[0]}px;top:{IMG[1]}px;width:{IMG[2]}px;filter:grayscale(1) contrast(1.28) brightness(.95)">
<div class="a" style="left:0;top:0;width:1080px;height:420px;background:linear-gradient(180deg,rgba(13,15,18,.0),rgba(13,15,18,0))"></div>
<img class="a" src="logos.png" style="left:78px;top:84px;width:189px">
<img class="a" src="social.png" style="right:46px;top:128px;height:27px">
<div class="a" style="left:380px;top:250px;width:700px;height:420px;background:radial-gradient(ellipse closest-side at 50% 50%,rgba(14,6,6,.55),rgba(14,6,6,.28) 55%,rgba(14,6,6,0) 100%)"></div>
<div class="a" style="left:400px;top:60px;font-weight:700;font-size:900px;line-height:1;color:transparent;background:linear-gradient(180deg,rgba(255,255,255,.13),rgba(255,255,255,.02));-webkit-background-clip:text;background-clip:text">&ldquo;</div>
<div class="a" style="left:489px;top:236px;font-weight:700;font-size:150px;line-height:1;color:#e3262b;text-shadow:0 5px 0 #6e070c,0 10px 18px rgba(0,0,0,.45)">&ldquo;</div>
<div class="a q" style="font-size:{fsize(txt)}px">{txt}</div>
<div class="a tag" id="tag"></div><div class="a tagt">Apôtre Amos Elite</div>
<img class="a" src="chaute.png" style="right:66px;bottom:110px;width:190px;filter:drop-shadow(0 6px 14px rgba(0,0,0,.6))">
<svg class="a" style="inset:0;mix-blend-mode:overlay;opacity:.5;pointer-events:none" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.1 -.1"/></filter><rect width="1080" height="1350" filter="url(#g)"/></svg>
<script>
// bandeau déchiré : bords irréguliers déterministes
const pts=[];const w=391,h=72;for(let i=0;i<=25;i++){{const x=i*w/25;pts.push(`${{x}}px ${{((i*37)%7)-1}}px`)}}
for(let i=25;i>=0;i--){{const x=i*w/25;pts.push(`${{x}}px ${{h-((i*53)%7)+1}}px`)}}
document.getElementById('tag').style.clipPath='polygon('+pts.join(',')+')';
</script>"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=2).new_page()
    for n in [int(x) for x in sys.argv[2].split(",")]:
        f = T / "c.html"; f.write_text(page(n)); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
        pg.screenshot(path=str(OUT / f"Pensee_Apotre_Amos_Elite_{n:02d}_2160x2700.png"))
    b.close()
shutil.rmtree(T); print("ok")
