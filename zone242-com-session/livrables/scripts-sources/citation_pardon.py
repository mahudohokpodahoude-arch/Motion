# Cartes « pensée » modèle 2 (grand guillemet + photo), couleurs Women Zone. Usage : python citation_pardon.py <sortie> <1,2,3>
import pathlib, sys, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path("/home/user/Motion"); HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
T = OUT / "_res"; T.mkdir(exist_ok=True)
for src, n in [("teaser-wzw-reels/assets/montserrat-latin-600-normal.woff2", "m6.woff2"), ("teaser-wzw-reels/assets/montserrat-latin-800-normal.woff2", "m8.woff2"),
               ("un-mot-une-session-reels/assets/lockup.png", "lockup.png"), ("presentation-dr-hestia/assets/logos_alpha.png", "logos.png"), ("teaser-wzw-reels/assets/W1.png", "w1.png"), ("teaser-wzw-reels/assets/W2.png", "w2.png")]:
    shutil.copy(R / src, T / n)
Image.open(HERE / "photo_prophetesse_wzw.jpg").crop((1900, 700, 4300, 3270)).resize((1500, 1606)).save(T / "p.jpg", quality=96)
Q = ["Le pardon est un choix de quitter la souffrance et la prison intérieure. Tant que tu gardes les gens dans ton cœur, tu restes emprisonnée et <b>tu bloques tes propres bénédictions</b>.",
     "Il n'y a aucune blessure, même celles de ton enfance, que le meilleur des médecins ne puisse <b>panser et guérir complètement</b>.",
     "Si tu es gênée par les critiques ou la moquerie, tu n'as pas encore commencé. Ceux qui te méprisaient hier verront <b>la gloire de Dieu éclater dans ta vie</b>."]
which = [int(x) for x in sys.argv[2].split(",")]
def page(q):
  return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;font-weight:600;src:url(m6.woff2)}}@font-face{{font-family:M;font-weight:800;src:url(m8.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:M;color:#fff;background:linear-gradient(150deg,#ee1a02 0%,#f12e04 36%,#f5541a 74%,#fb7a2a 100%)}}.a{{position:absolute}}</style>
<img class="a" src="w1.png" style="left:-140px;top:300px;height:900px;opacity:.07;filter:brightness(2)"><img class="a" src="w2.png" style="left:560px;top:-160px;height:820px;opacity:.07;filter:brightness(2)">
<div class="a" style="inset:0;background:#b80f00;opacity:.12;clip-path:polygon(0 0,16% 0,4% 100%,0 100%)"></div>
<img class="a" src="logos.png" style="left:64px;top:52px;width:104px">
<img class="a" src="lockup.png" style="right:60px;top:44px;width:250px;filter:drop-shadow(0 0 14px rgba(255,255,255,.45))">
<div class="a" style="left:600px;top:130px;width:420px;font-weight:800;font-size:1150px;line-height:1;height:560px;overflow:hidden;color:#ffe3cf;opacity:.92;text-align:right;letter-spacing:-20px"><div style="margin-top:-30px;margin-right:-30px">“</div></div>
<div class="a" style="left:640px;top:470px;width:380px;height:440px;background:#ffe3cf;overflow:hidden;box-shadow:0 22px 46px rgba(70,0,0,.35)"><img src="p.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%;display:block"></div>
<div class="a" style="left:70px;top:225px;font-weight:800;font-size:120px;line-height:1;color:#ffe3cf">“</div>
<div class="a" style="left:70px;top:340px;width:500px;font-weight:600;font-style:italic;font-size:35px;line-height:1.38;color:#fff;text-shadow:0 3px 14px rgba(110,10,0,.35)">{q}</div>
<div class="a" style="left:70px;top:820px;width:500px;height:2px;background:rgba(255,255,255,.7)"></div>
<div class="a" style="left:70px;top:850px;display:flex;align-items:center;gap:16px"><div style="width:0;height:0;border-left:26px solid #ffe3cf;border-top:15px solid transparent;border-bottom:15px solid transparent"></div><div style="font-style:italic;font-size:24px;line-height:1.25;letter-spacing:.03em;text-transform:uppercase"><span style="font-weight:600">Prophétesse</span><br><b style="font-weight:800">Mary Favour TONGSI</b></div></div>
<div class="a" style="left:70px;top:1000px;font-weight:800;font-size:20px;letter-spacing:.1em;color:#ffe3cf">#ZONEWOMAN · LES FEMMES PRENNENT LE CONTRÔLE DE LA ZONE</div>
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1080, "height": 1080}, device_scale_factor=2).new_page()
    for n in which:
        f = T / "c.html"; f.write_text(page(Q[n - 1])); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / f"Pensee_Pardon_{n:02d}_HD_2160x2160.png"))
    b.close()
shutil.rmtree(T); print("ok")
