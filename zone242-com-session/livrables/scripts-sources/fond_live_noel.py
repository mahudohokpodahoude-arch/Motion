# Habillage live 1920×1080 « deux fenêtres » (vert incrusté) aux textures de l'affiche Culte de Noël. Usage : python fond_live_noel.py <dossier>
import pathlib, shutil, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
shutil.copy(R / "presentation-dr-hestia/assets/logos_alpha.png", T / "logos.png"); shutil.copy(R / "zone242-motion-3d/assets/fonts/montserrat-latin-800-normal.woff2", T / "m8.woff2")
shutil.copy(HERE / "deco_noel_titre.png", T / "titre.png"); shutil.copy(HERE / "deco_noel_etoile.png", T / "etoile.png")
html = """<!doctype html><meta charset=utf-8><style>@font-face{font-family:M;font-weight:800;src:url(m8.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1920px;height:1080px;position:relative;overflow:hidden;background:#0a2fb0;font-family:M}.a{position:absolute}
.fr{background:linear-gradient(160deg,#fff1b0 0%,#f6c744 30%,#c98a14 62%,#f3c13c 85%,#8a5a08 100%);border-radius:52px;box-shadow:22px 24px 0 #05186b,0 10px 40px rgba(0,10,60,.5);border:3px solid #fff3c4}
.gr{background:#00ff00;border-radius:40px;box-shadow:inset 0 0 0 3px #8a5a08}
</style>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 55% 40%,#2f66ee,#0a2fb0 58%,#05186b)"></div>
<div class="a" style="inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.055) 0 10px,rgba(0,0,0,0) 10px 30px)"></div>
<div class="a fr" style="left:66px;top:116px;width:478px;height:800px"></div><div class="a gr" style="left:90px;top:140px;width:430px;height:764px"></div>
<div class="a fr" style="left:566px;top:116px;width:1288px;height:800px"></div><div class="a gr" style="left:590px;top:140px;width:1240px;height:764px"></div>
<img class="a" src="etoile.png" style="left:1160px;top:30px;height:104px;filter:drop-shadow(0 8px 12px rgba(0,10,60,.6))">
<img class="a" src="logos.png" style="left:70px;top:962px;width:100px">
<img class="a" src="titre.png" style="left:840px;top:948px;height:124px;filter:drop-shadow(0 6px 10px rgba(0,10,60,.6))">
<div class="a" style="right:82px;top:988px;font-weight:800;font-size:26px;letter-spacing:.2em;color:#ffe9a8;text-shadow:0 3px 8px rgba(0,10,60,.6)">ZONE 242 · SIKÈCODJI</div>
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1).new_page()
    f = T / "c.html"; f.write_text(html); pg.goto("file://" + str(f)); pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / "Habillage_Live_Culte_de_Noel_1920x1080.png")); b.close()
shutil.rmtree(T); print("ok")
