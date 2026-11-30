# Carte « pensée » de la Prophétesse (carré 1080×1080) : encart papier blanc avec la citation + photo + nom. Usage : python citation_prophetesse.py <sortie> <numero>
import pathlib, sys, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("teaser-wzw-reels/assets/montserrat-latin-600-normal.woff2", "m6.woff2"), ("teaser-wzw-reels/assets/montserrat-latin-800-normal.woff2", "m8.woff2"), ("teaser-wzw-reels/assets/bebas-neue-latin-400-normal.woff2", "bb.woff2"),
               ("un-mot-une-session-reels/assets/lockup.png", "lockup.png"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png"), ("teaser-wzw-reels/assets/W1.png", "w1.png"), ("teaser-wzw-reels/assets/W2.png", "w2.png")]:
    shutil.copy(R / src, T / n)
Image.open(HERE / "photo_prophetesse_wzw.jpg").crop((1950, 330, 4290, 3270)).resize((1560, 1960)).save(T / "p.jpg", quality=96)
Q = ["Dieu ne te répare pas seulement, il te rend <b>nouvelle</b>. En Christ, tu es comme une voiture qui vient de sortir de l'usine : personne ne l'a jamais touchée.",
     "Ne définis jamais toute ta vie par ton passé ni par ce que les gens disent de toi. C'est <b>ce que Dieu dit sur toi</b> qui compte.",
     "Dieu ne cherche pas ton histoire, <b>c'est toi qu'il cherche</b>. Il cherche les femmes imparfaites et disqualifiées pour les qualifier et les utiliser puissamment.",
     "Ton identité et ta valeur ne dépendent ni de ton éducation, ni de ton argent, ni de la validation des autres, mais <b>du sang de Christ</b> qui a payé le prix pour toi."]
which = [int(x) for x in sys.argv[2].split(",")]
def page(q):
  fs = 38 if len(q) < 175 else 33
  return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:B;src:url(bb.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(m6.woff2)}}@font-face{{font-family:M;font-weight:800;src:url(m8.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:B;color:#fff;background:linear-gradient(150deg,#ee1a02 0%,#f12e04 36%,#f5541a 74%,#fb7a2a 100%)}}.a{{position:absolute}}</style>
<img class="a" src="w1.png" style="left:-140px;top:300px;height:900px;opacity:.07;filter:brightness(2)"><img class="a" src="w2.png" style="left:600px;top:-120px;height:820px;opacity:.07;filter:brightness(2)">
<div class="a" style="inset:0;background:#b80f00;opacity:.12;clip-path:polygon(0 0,16% 0,4% 100%,0 100%)"></div><div class="a" style="inset:0;background:#ff9a4a;opacity:.14;clip-path:polygon(80% 0,100% 0,100% 100%,64% 100%)"></div>
<img class="a" src="logos.png" style="left:56px;top:40px;width:96px">
<div class="a" style="left:60px;top:150px;width:960px;height:630px;background:#fff;border-radius:18px;box-shadow:0 22px 50px rgba(70,0,0,.4);transform:rotate(-1.2deg)"></div>
<div class="a" style="left:60px;top:150px;width:960px;height:630px;transform:rotate(-1.2deg);background-image:repeating-linear-gradient(180deg,transparent 0,transparent 53px,rgba(11,42,92,.12) 54px);border-radius:18px"></div>
<div class="a" style="left:100px;top:136px;font-family:B;font-size:220px;line-height:1;color:#f24a10;opacity:.9">“</div>
<div class="a" style="left:130px;top:235px;width:500px;font-family:M;font-weight:600;font-size:{fs}px;line-height:1.36;color:#10143a;transform:rotate(-1.2deg)">{q}</div>
<div class="a" style="left:130px;top:690px;transform:rotate(-1.2deg)"><span style="display:block;width:max-content;background:#f24a10;color:#fff;font-family:M;font-weight:800;font-size:22px;letter-spacing:.04em;padding:8px 20px;box-shadow:0 6px 14px rgba(70,0,0,.3)">Prophétesse</span><span style="display:block;width:max-content;background:#f24a10;color:#fff;font-family:M;font-weight:800;font-size:26px;letter-spacing:.04em;padding:8px 20px 10px;box-shadow:0 6px 14px rgba(70,0,0,.3)">Mary Favour TONGSI</span></div>
<div class="a" style="left:630px;top:300px;width:390px;height:560px;border-radius:22px;border:7px solid #fff;overflow:hidden;box-shadow:0 24px 50px rgba(60,0,0,.5);transform:rotate(1.5deg)"><img src="p.jpg" style="width:100%;height:100%;object-fit:cover;display:block"></div>
<img class="a" src="lockup.png" style="left:56px;top:830px;width:320px;filter:drop-shadow(0 0 14px rgba(255,255,255,.5))">
<div class="a" style="left:60px;top:990px;font-family:M;font-weight:800;font-size:22px;letter-spacing:.06em;line-height:1.5;color:#ffe3cf">LES FEMMES PRENNENT LE CONTRÔLE DE LA ZONE</div>
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 1080, "height": 1080}, device_scale_factor=2); pg = ctx.new_page()
    for n in which:
        f = T / "c.html"; f.write_text(page(Q[n - 1])); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / f"Pensee_Prophetesse_{n:02d}_HD_2160x2160.png"))
    b.close()
shutil.rmtree(T); print("ok")
