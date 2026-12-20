# Miniature YouTube 1280×720 du culte de Noël (éléments détourés de l'affiche). Sortie 2560×1440.
import pathlib, shutil, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
shutil.copy(R / "presentation-dr-hestia/assets/logos_alpha.png", T / "logos.png"); shutil.copy(R / "generique-essentiel-message/assets/anton-latin-400-normal.woff2", T / "an.woff2")
shutil.copy(HERE / "deco_noel_sapin_tambour.png", T / "deco.png"); shutil.copy(HERE / "deco_noel_titre.png", T / "titre.png")
html = """<!doctype html><meta charset=utf-8><style>@font-face{font-family:A;src:url(an.woff2)}*{margin:0;padding:0}body{width:1280px;height:720px;position:relative;overflow:hidden;background:#0a2fb0}.a{position:absolute}</style>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 65% 40%,#2f66ee,#0a2fb0 55%,#05186b)"></div>
<div class="a" style="inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.055) 0 7px,rgba(0,0,0,0) 7px 21px)"></div>
<div class="a" style="left:560px;top:90px;width:760px;height:560px;background:radial-gradient(ellipse,rgba(255,200,70,.35),rgba(255,200,70,0) 65%)"></div>
<img class="a" src="titre.png" style="left:480px;top:40px;width:760px;filter:drop-shadow(0 18px 26px rgba(0,10,60,.55))">
<img class="a" src="deco.png" style="left:-70px;top:-110px;height:880px;filter:drop-shadow(10px 6px 26px rgba(0,10,60,.55))">
<img class="a" src="logos.png" style="right:64px;bottom:28px;width:190px">
<svg class="a" style="left:400px;bottom:48px" width="44" height="62" viewBox="0 0 44 62" fill="none" stroke="#fff" stroke-width="3"><circle cx="22" cy="20" r="15"/><circle cx="22" cy="20" r="6"/><path d="M12 33 L22 58 L32 33"/><path d="M14 54 L30 62 M30 54 L14 62" stroke-width="3"/></svg>
<div class="a" style="left:460px;bottom:40px;font-family:A;color:#fff;font-size:27px;line-height:1.18;text-shadow:0 3px 8px rgba(0,10,60,.6)">ZONE 242 – SIKECODJI RUE DE GOLF.FM<br><span style="font-size:29px">contact.zone242@gmail.com | 0141627777</span></div>
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=2).new_page()
    f = T / "c.html"; f.write_text(html); pg.goto("file://" + str(f)); pg.wait_for_timeout(800)
    pg.screenshot(path=str(OUT / "Miniature_YouTube_Culte_de_Noel_2560x1440.png")); b.close()
shutil.rmtree(T); print("ok")
