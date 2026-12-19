# Cartes « pensée » de l'Apôtre Amos Elite (style carte citation + textures de l'affiche Chambre Haute), 1080×1350 → 2160×2700.
# Usage : python quote_apotre.py <dossier_sortie> <numeros ex: 1,2> <detourage.png> <affiche_chambre_haute.jpg>
import pathlib, sys, shutil, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("teaser-wzw-reels/assets/montserrat-latin-600-normal.woff2", "m6.woff2"), ("teaser-wzw-reels/assets/montserrat-latin-800-normal.woff2", "m8.woff2"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png")]:
    shutil.copy(R / src, T / n)
shutil.copy(sys.argv[3], T / "amos.png")
# photo floue (ambiance, comme le public flou de l'affiche) + icônes réseaux extraites de l'affiche
Image.open(HERE / "photo_apotre_amos_elite.jpg").convert("L").save(T / "ghost.jpg", quality=80)
pos = Image.open(sys.argv[4]).convert("RGB"); k = pos.width / 1600
ic = np.asarray(pos.crop((round(1250 * k), round(145 * k), round(1415 * k), round(192 * k)))).astype(float)
al = np.clip((ic.min(2) - 120) / 90, 0, 1); rgba = np.dstack([np.full(al.shape, 255), np.full(al.shape, 255), np.full(al.shape, 255), al * 255]).astype(np.uint8)
Image.fromarray(rgba, "RGBA").save(T / "social.png")
IMG = [int(v) for v in (sys.argv[5] if len(sys.argv) > 5 else '-84,531,1104').split(',')]
Q = {1: ("L'être humain<br>est un<br><span class='k'>tabernacle.</span>",)}
def page(n):
    txt = Q[n][0]
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;font-weight:600;src:url(m6.woff2)}}@font-face{{font-family:M;font-weight:800;src:url(m8.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:M;color:#fff;background:#0d0f12}}.a{{position:absolute}}
.streak{{height:900px;border-radius:50%;filter:blur(7px);mix-blend-mode:screen;background:linear-gradient(180deg,transparent,rgba(255,120,30,.9) 45%,rgba(255,60,10,.6) 70%,transparent)}}
.k{{font-weight:800;font-style:italic;font-size:84px;background:linear-gradient(180deg,#ff5a52 0%,#e3262b 50%,#b30f16 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
 filter:drop-shadow(0 4px 0 #6e070c) drop-shadow(0 8px 10px rgba(0,0,0,.5))}}
.q{{left:500px;top:300px;width:520px;font-weight:600;font-size:66px;line-height:1.12;letter-spacing:-.01em;text-shadow:0 6px 24px rgba(0,0,0,.5)}}
.tag{{left:500px;top:750px;width:500px;height:78px;background:linear-gradient(180deg,#e32626,#a50e14);filter:drop-shadow(0 8px 14px rgba(0,0,0,.5))}}
.tagt{{left:500px;top:750px;width:500px;height:78px;display:flex;align-items:center;justify-content:center;font-weight:800;font-style:italic;font-size:34px;letter-spacing:.01em}}
</style>
<img class="a" src="ghost.jpg" style="left:380px;top:-60px;width:1200px;filter:blur(18px) brightness(.34) contrast(1.2);opacity:.55;mix-blend-mode:screen">
<div class="a" style="inset:0;background:radial-gradient(ellipse at 70% 30%,rgba(60,66,76,.55),rgba(13,15,18,0) 60%),linear-gradient(180deg,rgba(0,0,0,.0),rgba(0,0,0,.55))"></div>
<div class="a streak" style="left:640px;top:-260px;width:44px;transform:rotate(24deg)"></div><div class="a streak" style="left:770px;top:-300px;width:80px;transform:rotate(24deg);opacity:.8"></div>
<div class="a streak" style="left:880px;top:-200px;width:30px;transform:rotate(26deg)"></div><div class="a streak" style="left:960px;top:-330px;width:110px;transform:rotate(25deg);opacity:.7"></div>
<div class="a streak" style="left:540px;top:-340px;width:22px;transform:rotate(22deg);opacity:.7"></div><div class="a streak" style="left:1040px;top:-120px;width:50px;transform:rotate(26deg);opacity:.8"></div>
<img class="a" src="amos.png" style="left:{IMG[0]}px;top:{IMG[1]}px;width:{IMG[2]}px;filter:contrast(1.08) brightness(.96) drop-shadow(0 0 36px rgba(255,85,25,.28))">
<div class="a" style="left:0;top:0;width:1080px;height:420px;background:linear-gradient(180deg,rgba(13,15,18,.0),rgba(13,15,18,0))"></div>
<img class="a" src="logos.png" style="left:70px;top:64px;width:170px">
<img class="a" src="social.png" style="right:70px;top:76px;height:46px">
<div class="a q">{txt}</div>
<div class="a tag" id="tag"></div><div class="a tagt">Apôtre Amos Elite</div>
<div class="a" style="right:70px;bottom:70px;text-align:right;font-weight:800;font-style:italic;line-height:1">
 <div style="font-size:44px;color:#e32626;text-shadow:0 4px 0 #5b0509">Chambre</div><div style="font-size:60px;letter-spacing:.04em;color:#ece8e9;text-shadow:0 5px 0 #8a8688">HAUTE</div>
 <div style="font-size:19px;font-style:normal;font-weight:600;letter-spacing:.1em;margin-top:12px;color:#d9d6d7">VENDREDI 18 DÉC. · 19H45</div></div>
<svg class="a" style="inset:0;mix-blend-mode:overlay;opacity:.5;pointer-events:none" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.1 -.1"/></filter><rect width="1080" height="1350" filter="url(#g)"/></svg>
<script>
// bandeau déchiré : bords irréguliers déterministes
const pts=[];const w=500,h=78;for(let i=0;i<=25;i++){{const x=i*w/25;pts.push(`${{x}}px ${{((i*37)%7)-1}}px`)}}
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
