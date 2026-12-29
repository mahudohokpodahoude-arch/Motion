# « Rappel spécial » Culte de Noël : photo modèle (main qui tient un post-it) dont on remplace le texte du papier et le logo. Sortie 1472×1840.
import pathlib, shutil, sys
from PIL import Image, ImageFilter, ImageDraw
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("zone242-motion-3d/assets/fonts/montserrat-latin-500-normal.woff2", "m5.woff2"), ("zone242-motion-3d/assets/fonts/montserrat-latin-800-normal.woff2", "m8.woff2"), ("generique-essentiel-message/assets/anton-latin-400-normal.woff2", "an.woff2"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png")]:
    shutil.copy(R / src, T / n)
im = Image.open(HERE / "photo_modele_postit_main.jpg").convert("RGB")
m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((70, 62, 172, 178), fill=255); m = m.filter(ImageFilter.GaussianBlur(14))
sky = Image.new("RGB", im.size, (75, 185, 248)); im = Image.composite(sky, im, m)   # efface le logo d'origine (ciel uni)
im.save(T / "bg.png")
html = """<!doctype html><meta charset=utf-8><style>
@font-face{font-family:M;font-weight:500;src:url(m5.woff2)}@font-face{font-family:M;font-weight:800;src:url(m8.woff2)}@font-face{font-family:A;src:url(an.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:736px;height:920px;position:relative;overflow:hidden;font-family:M}.a{position:absolute}
.n{left:181px;top:238px;width:518px;height:502px;transform:rotate(-7.3deg);color:#7a0f14;text-align:center}
.n .f{position:absolute;left:12px;right:12px;top:16px;bottom:16px;background:linear-gradient(180deg,#fbe63d,#fcec4c)}
.n .t{position:absolute;left:22px;right:22px}
</style><img class="a" src="bg.png" style="left:0;top:0">
<img class="a" src="logos.png" style="left:70px;top:62px;width:105px">
<div class="a n"><div class="f"></div>
 <div class="t" style="top:62px;font-weight:800;font-size:37px">Rappel spécial !</div>
 <div class="t" style="top:122px;font-weight:800;font-size:25px">CULTE DE NOËL</div>
 <div class="t" style="top:152px;font-weight:800;font-size:19px">DIMANCHE 20 DÉCEMBRE</div>
 <div class="t" style="top:184px;font-family:A;font-size:134px;line-height:1.05">08H45</div>
 <div class="t" style="top:340px;font-weight:500;font-size:25px">On vous attend à l'église !</div>
 <div class="t" style="top:398px;font-weight:800;font-size:15px">Zone 242 – Sikecodji, rue de Golf.FM</div>
 <div class="t" style="top:420px;font-weight:500;font-size:12px">contact.zone242@gmail.com | 01 41 62 77 77</div>
</div>"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 736, "height": 920}, device_scale_factor=2).new_page()
    f = T / "c.html"; f.write_text(html); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(OUT / "Rappel_Culte_de_Noel_Main_1472x1840.png")); b.close()
shutil.rmtree(T); print("ok")
