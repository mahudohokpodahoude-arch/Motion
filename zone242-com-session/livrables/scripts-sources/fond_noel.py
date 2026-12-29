# Fond 16:9 (2560×1440) pour afficher le verset : fond bleu rayé + sapin/tambour de l'affiche, zone centrale vide. Usage : python fond_noel.py <dossier> 
import pathlib, shutil, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
shutil.copy(R / "presentation-dr-hestia/assets/logos_alpha.png", T / "logos.png"); shutil.copy(HERE / "deco_noel_sapin_tambour.png", T / "deco.png")
def page(logo):
    return """<!doctype html><meta charset=utf-8><style>*{margin:0;padding:0}body{width:1280px;height:720px;position:relative;overflow:hidden;background:#0a2fb0}.a{position:absolute}</style>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 55% 45%,#2f66ee,#0a2fb0 55%,#05186b)"></div>
<div class="a" style="inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.055) 0 7px,rgba(0,0,0,0) 7px 21px)"></div>
<div class="a" style="left:240px;top:60px;width:800px;height:600px;background:radial-gradient(ellipse,rgba(255,200,70,.18),rgba(255,200,70,0) 65%)"></div>
<img class="a" src="deco.png" style="left:-100px;top:-70px;height:830px;filter:drop-shadow(10px 6px 26px rgba(0,10,60,.55))">
""" + ('<img class="a" src="logos.png" style="right:60px;top:34px;width:195px">' if logo else '')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=2).new_page()
    for logo, name in [(False, "Fond_Verset_Culte_de_Noel_2560x1440.png"), (True, "Fond_Verset_Culte_de_Noel_avec_logo_2560x1440.png")]:
        f = T / "c.html"; f.write_text(page(logo)); pg.goto("file://" + str(f)); pg.wait_for_timeout(600); pg.screenshot(path=str(OUT / name))
    b.close()
shutil.rmtree(T); print("ok")
