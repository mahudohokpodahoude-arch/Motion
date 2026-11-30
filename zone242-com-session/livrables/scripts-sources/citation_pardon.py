# Cartes « pensée » modèle 2 (photo à gauche, bulle bleue), couleurs Women Zone. Usage : python citation_pardon.py <sortie> <1,2,3>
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
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1080px;position:relative;overflow:hidden;font-family:M;color:#fff;background:#0b2a5c}}.a{{position:absolute}}
b{{font-weight:800;color:#0b2a5c}}</style>
<div class="a" style="left:300px;top:0;width:780px;height:990px;background:linear-gradient(150deg,#ee1a02 0%,#f12e04 36%,#f5541a 74%,#fb7a2a 100%);border-radius:0 0 50px 50px;overflow:hidden"><img class="a" src="w2.png" style="left:120px;top:-60px;height:900px;opacity:.09;filter:brightness(2)"><div class="a" style="inset:0;background:#ff9a4a;opacity:.14;clip-path:polygon(70% 0,100% 0,100% 100%,40% 100%)"></div></div>
<div class="a" style="left:930px;top:980px;width:0;height:0;border-left:0 solid transparent;border-right:150px solid transparent;border-top:100px solid #f5541a;transform:scaleX(-1)"></div>
<img class="a" src="logos.png" style="left:60px;top:50px;width:104px">
<img class="a" src="lockup.png" style="right:56px;top:40px;width:230px;filter:drop-shadow(0 0 14px rgba(255,255,255,.4))">
<div class="a" style="left:60px;top:250px;width:400px;height:540px;background:#f5541a;border:7px solid #fff;overflow:hidden;box-shadow:0 20px 44px rgba(0,0,30,.45)"><img src="p.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 25%;display:block"></div>
<div class="a" style="left:60px;top:812px;font-size:22px;letter-spacing:.06em;line-height:1.35;text-transform:uppercase"><span style="font-weight:600;color:#ffe3cf">Prophétesse</span><br><b style="color:#fff;font-size:27px;background:#f24a10;padding:2px 12px;display:inline-block;margin-top:6px">Mary Favour TONGSI</b></div>
<div class="a" style="left:495px;top:225px;font-weight:800;font-size:110px;line-height:1;color:#0b2a5c">“</div>
<div class="a" style="left:500px;top:330px;width:500px;font-weight:600;font-size:36px;line-height:1.36;color:#fff">{q}</div>
<div class="a" style="left:60px;top:1010px;font-weight:800;font-size:20px;letter-spacing:.1em;color:#ffe3cf">#ZONEWOMAN · LES FEMMES PRENNENT LE CONTRÔLE DE LA ZONE</div>
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 1080, "height": 1080}, device_scale_factor=2).new_page()
    for n in which:
        f = T / "c.html"; f.write_text(page(Q[n - 1])); pg.goto("file://" + str(f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / f"Pensee_Pardon_{n:02d}_HD_2160x2160.png"))
    b.close()
shutil.rmtree(T); print("ok")
