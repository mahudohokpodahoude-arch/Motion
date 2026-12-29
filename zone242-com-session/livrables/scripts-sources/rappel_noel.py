# Visuel « Rappel spécial » Culte de Noël (post-it jaune sur fond bleu de l'affiche). 1080×1350 → 2160×2700.
import pathlib, shutil, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("zone242-motion-3d/assets/fonts/montserrat-latin-500-normal.woff2", "m5.woff2"), ("zone242-motion-3d/assets/fonts/montserrat-latin-800-normal.woff2", "m8.woff2"), ("generique-essentiel-message/assets/anton-latin-400-normal.woff2", "an.woff2"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png")]:
    shutil.copy(R / src, T / n)
shutil.copy(HERE / "deco_noel_sapin.png", T / "sapin.png"); shutil.copy(HERE / "deco_noel_titre.png", T / "titre.png")
html = """<!doctype html><meta charset=utf-8><style>
@font-face{font-family:M;font-weight:500;src:url(m5.woff2)}@font-face{font-family:M;font-weight:800;src:url(m8.woff2)}@font-face{font-family:A;src:url(an.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:M;background:#0a2fb0}.a{position:absolute}
.note{left:300px;top:560px;width:690px;height:640px;transform:rotate(-3.5deg);background:linear-gradient(160deg,#f7ea4c,#f1de2f);box-shadow:0 30px 50px rgba(0,10,60,.5),0 6px 10px rgba(0,10,60,.3);color:#7a0f14;text-align:center}
.note div{position:absolute;left:0;right:0}
</style>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 70% 20%,#1f55e0,#0a2fb0 55%,#061c78)"></div>
<div class="a" style="inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.05) 0 6px,rgba(0,0,0,0) 6px 18px)"></div>
<img class="a" src="logos.png" style="left:78px;top:84px;width:189px">
<img class="a" src="titre.png" style="left:340px;top:50px;width:680px;filter:drop-shadow(0 14px 22px rgba(0,10,60,.5))">
<div class="a note">
 <div style="top:34px;font-weight:800;font-size:50px;transform:rotate(-1deg)">Rappel spécial !</div>
 <div style="top:122px;font-weight:800;font-size:30px;letter-spacing:.01em">LE CULTE DE NOËL, DIMANCHE 20 DÉC.</div>
 <div style="top:168px;font-family:A;font-size:230px;line-height:1.05;letter-spacing:.01em">08H45</div>
 <div style="top:450px;font-weight:500;font-size:42px">On vous attend à l'église !</div>
 <div style="top:540px;font-weight:800;font-size:27px">Zone 242 – Sikecodji, rue de Golf.FM</div>
 <div style="top:578px;font-weight:500;font-size:22px">contact.zone242@gmail.com | 01 41 62 77 77</div>
</div>
<img class="a" src="sapin.png" style="left:-70px;bottom:-110px;height:800px;filter:drop-shadow(10px 0 30px rgba(0,10,60,.5))">
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=2).new_page()
    f = T / "c.html"; f.write_text(html); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(OUT / "Rappel_Culte_de_Noel_2160x2700.png")); b.close()
shutil.rmtree(T); print("ok")
