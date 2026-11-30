# Cartes « pensée » modèle 4 (épuré : fond crème, photo en arche). Usage : python citation_reves.py <sortie> <1,2>
import pathlib, sys, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("teaser-wzw-reels/assets/montserrat-latin-600-normal.woff2", "m6.woff2"), ("teaser-wzw-reels/assets/montserrat-latin-800-normal.woff2", "m8.woff2"), ("teaser-wzw-reels/assets/bebas-neue-latin-400-normal.woff2", "bb.woff2"),
               ("un-mot-une-session-reels/assets/lockup.png", "lockup.png"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png")]:
    shutil.copy(R / src, T / n)
lk = Image.open(T / "lockup.png").convert("RGBA"); a = lk.split()[3]; Image.merge("RGBA", (Image.new("L", lk.size, 242), Image.new("L", lk.size, 74), Image.new("L", lk.size, 16), a)).save(T / "lockup.png")
Image.open(HERE / "photo_prophetesse_pupitre2.jpg").crop((900, 450, 3350, 3270)).resize((1225, 1410)).save(T / "p.jpg", quality=95)
Q = ["Tu as peut-être oublié les rêves et les visions que Dieu t'a donnés, mais lui n'a rien oublié. <b>L'heure a sonné</b> pour que tout s'accomplisse.",
     "Tu ne peux pas faire une véritable rencontre avec Jésus <b>et rester la même</b>."]
which = [int(x) for x in sys.argv[2].split(",")]
def page(q):
  fs = 37 if len(q) > 90 else 52
  return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:B;src:url(bb.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(m6.woff2)}}@font-face{{font-family:M;font-weight:800;src:url(m8.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:M;color:#0b2a5c;background:#fff6ee}}.a{{position:absolute}}
b{{font-weight:800;color:#f24a10}}</style>
<img class="a" src="logos.png" style="left:70px;top:60px;width:96px;filter:invert(1) brightness(.3) sepia(1) hue-rotate(185deg) saturate(3)">
<div class="a" style="left:560px;top:150px;width:450px;height:640px;border-radius:225px 225px 0 0;background:#f24a10"></div>
<div class="a" style="left:530px;top:120px;width:450px;height:640px;border-radius:225px 225px 0 0;overflow:hidden;box-shadow:0 18px 40px rgba(11,42,92,.25)"><img src="p.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 0%;display:block"></div>
<div class="a" style="left:70px;top:215px;font-family:B;font-size:190px;line-height:1;color:#f24a10;height:110px;overflow:hidden"><div style="margin-top:-6px">“</div></div>
<div class="a" style="left:70px;top:340px;width:430px;font-weight:600;font-size:{fs}px;line-height:1.38">{q}</div>
<div class="a" style="left:70px;top:830px;width:56px;height:5px;background:#f24a10"></div>
<div class="a" style="left:70px;top:852px;font-size:22px;letter-spacing:.08em;line-height:1.35;text-transform:uppercase"><span style="font-weight:600;color:#7a5a4a">Prophétesse</span><br><span style="font-weight:800;font-size:27px">Mary Favour TONGSI</span></div>
<img class="a" src="lockup.png" style="right:70px;top:850px;width:210px">
<div class="a" style="left:0;bottom:0;width:1080px;height:62px;background:#0b2a5c;display:flex;align-items:center;justify-content:center;color:#ffe3cf;font-weight:800;font-size:20px;letter-spacing:.1em">#ZONEWOMAN · LES FEMMES PRENNENT LE CONTRÔLE DE LA ZONE</div>
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1080, "height": 1080}, device_scale_factor=2).new_page()
    for n in which:
        f = T / "c.html"; f.write_text(page(Q[n - 1])); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / f"Pensee_Reves_{n:02d}_HD_2160x2160.png"))
    b.close()
shutil.rmtree(T); print("ok")
