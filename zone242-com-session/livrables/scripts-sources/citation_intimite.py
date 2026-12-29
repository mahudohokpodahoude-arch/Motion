# Cartes « pensée » modèle 3 (photo plein cadre fondue dans un bloc marine, mots clés surlignés). Usage : python citation_intimite.py <sortie> <1,2,3>
import pathlib, sys, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("teaser-wzw-reels/assets/montserrat-latin-600-normal.woff2", "m6.woff2"), ("teaser-wzw-reels/assets/montserrat-latin-800-normal.woff2", "m8.woff2"), ("teaser-wzw-reels/assets/bebas-neue-latin-400-normal.woff2", "bb.woff2"),
               ("un-mot-une-session-reels/assets/lockup.png", "lockup.png"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png")]:
    shutil.copy(R / src, T / n)
Image.open(HERE / "photo_prophetesse_wzw.jpg").crop((1100, 0, 5100, 4000)).resize((2000, 2000)).save(T / "p.jpg", quality=95)
Q = ["La vie chrétienne n'est pas une coopérative, c'est une relation personnelle. Tu dois pouvoir dire comme Marie de Magdala : <b>il est mon Seigneur</b>.",
     "On ne mélange rien avec Jésus. Il est tout-suffisant : <b>ne cherche pas des béquilles ailleurs</b> pour réussir.",
     "L'activisme n'est pas l'intimité avec Dieu. Notre capacité à porter du fruit et à impacter notre génération dépend de <b>notre temps secret avec lui</b>."]
which = [int(x) for x in sys.argv[2].split(",")]
def page(q):
  return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:B;src:url(bb.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(m6.woff2)}}@font-face{{font-family:M;font-weight:800;src:url(m8.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:M;color:#fff;background:#0b2a5c}}.a{{position:absolute}}
b{{font-weight:800;background:#f24a10;color:#fff;padding:0 10px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}</style>
<img class="a" src="p.jpg" style="left:0;top:0;width:1080px;height:1080px;object-fit:cover">
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(11,42,92,.0) 0%,rgba(11,42,92,0) 26%,rgba(11,42,92,.9) 50%,#0b2a5c 62%)"></div>
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(238,26,2,.22),rgba(0,0,0,0) 30%)"></div>
<img class="a" src="logos.png" style="left:60px;top:50px;width:104px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.4))">
<img class="a" src="lockup.png" style="right:56px;top:40px;width:230px;filter:drop-shadow(0 0 14px rgba(255,255,255,.4))">
<div class="a" style="left:60px;top:440px;font-family:B;font-size:230px;line-height:1;color:#f24a10;height:140px;overflow:hidden"><div style="margin-top:-10px">“</div></div>
<div class="a" style="left:60px;top:560px;width:960px;font-weight:600;font-size:41px;line-height:1.5">{q}</div>
<div class="a" style="left:60px;top:880px;display:flex;align-items:center;gap:18px"><div style="width:6px;height:62px;background:#f24a10"></div><div style="font-size:22px;line-height:1.3;letter-spacing:.08em;text-transform:uppercase"><span style="font-weight:600;color:#ffe3cf">Prophétesse</span><br><span style="font-weight:800;font-size:28px">Mary Favour TONGSI</span></div></div>
<div class="a" style="left:0;bottom:0;width:1080px;height:70px;background:#f24a10;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:21px;letter-spacing:.1em">#ZONEWOMAN · LES FEMMES PRENNENT LE CONTRÔLE DE LA ZONE</div>
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1080, "height": 1080}, device_scale_factor=2).new_page()
    for n in which:
        f = T / "c.html"; f.write_text(page(Q[n - 1])); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / f"Pensee_Intimite_{n:02d}_HD_2160x2160.png"))
    b.close()
shutil.rmtree(T); print("ok")
