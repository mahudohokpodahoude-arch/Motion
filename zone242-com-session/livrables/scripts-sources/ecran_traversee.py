# Affiche officielle Nuit de la Traversée en 16:9 pour écran (1920x1080 + 3840x2160), sans et avec personnages. Usage : python ecran_traversee.py <sortie>
import sys, pathlib, numpy as np, cv2
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; A = HERE / "carrousel_traversee_assets"; U = A.as_uri(); OUT = pathlib.Path(sys.argv[1])
# --- décor : l'affiche garde ses proportions, on ouvre la scène entre la famille et le rideau droit
S, OX, OY = 1.15 * 2, -84 * 2, -197 * 2                 # repère de l'affiche ramenée à 1295 px de large -> 3840x2160
src = Image.open(A / "affiche_officielle.webp").convert("RGB"); f = src.width / 1295
im = np.asarray(src.resize((round(1295 * S), round(src.height / f * S)), Image.LANCZOS)).astype(np.float32)
cut, rid = round(1172 * S), round(1190 * S)
H, W = 2160, 3840; y0 = -OY; vue = im[y0:y0 + H]
col = np.median(vue[:, round(1150 * S):round(1186 * S)], 1); col = cv2.GaussianBlur(col[:, None], (1, 0), sigmaX=.1, sigmaY=70)
bg = np.repeat(col.reshape(H, 1, 3), W, 1)
xa, xb, yb = round(570 * S), round(725 * S), round(203 * S) - y0; vue = vue.copy(); vue[:yb, xa:xb] = np.linspace(vue[:yb, xa - 6:xa].mean(1), vue[:yb, xb:xb + 6].mean(1), xb - xa, axis=1)
g = vue[:, -OX:cut]; m = np.ones(g.shape[1], np.float32); m[-70:] = np.linspace(1, 0, 70); bg[:, :g.shape[1]] = bg[:, :g.shape[1]] * (1 - m[None, :, None]) + g * m[None, :, None]
r = vue[:, rid:]; m = np.ones(r.shape[1], np.float32); m[:50] = np.linspace(0, 1, 50); bg[:, W - r.shape[1]:] = bg[:, W - r.shape[1]:] * (1 - m[None, :, None]) + r * m[None, :, None]
Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).save(HERE / "_fond.png")
bok = "".join(f'<div class="a" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:#e2a36f;opacity:{o};filter:blur({b}px)"></div>' for x, y, d, o, b in ((1290, 96, 26, .35, 2), (1338, 210, 12, .6, 1), (1262, 330, 16, .4, 2), (1764, 128, 34, .28, 3), (1716, 300, 12, .55, 1), (1752, 560, 20, .3, 2), (1300, 640, 14, .4, 2)))
sw = "".join(f'<div style="width:78px;height:78px;background:{c};border:2.5px solid #f0dcc0;border-radius:5px"></div>' for c in ("#4A181A", "#945A50", "#634330", "#83471F", "#BE987D"))
pin = '<svg width="38" height="46" viewBox="0 0 24 29" fill="none" stroke="#fff" stroke-width="2"><path d="M12 27S3 18 3 11a9 9 0 0 1 18 0C21 18 12 27 12 27Z"/><circle cx="12" cy="11" r="3.6"/></svg>'
html = f"""<meta charset=utf-8><style>@font-face{{font-family:B;font-weight:700;src:url('{U}/BigShoulders-Bold.ttf')}}@font-face{{font-family:B;font-weight:400;src:url('{U}/BigShoulders-Regular.ttf')}}
*{{box-sizing:border-box;margin:0}}.a{{position:absolute}}body{{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:B;color:#fff;line-height:1}}.t{{white-space:nowrap}}</style>
<img class="a" src="_fond.png" style="left:0;top:0;width:1920px;height:1080px">{bok}
<img class="a" src="{U}/logo.png" style="left:1408px;top:64px;height:290px">
<div class="a t" style="left:1260px;width:588px;top:474px;text-align:center;font-weight:700;font-size:44px;letter-spacing:.06em">CODE COULEUR</div>
<div class="a" style="left:1260px;width:588px;top:542px;display:flex;justify-content:center;gap:20px">{sw}</div>
<svg class="a" style="left:0;top:0" width="1920" height="1080"><polygon points="986,762 1888,730 1872,1080 986,1080" fill="#4f1620"/></svg>
<div class="a t" style="left:1036px;top:786px;font-size:50px;font-weight:400">JEUDI</div>
<div class="a t" style="left:1034px;top:832px;font-size:146px;font-weight:700;letter-spacing:-.01em">31 DÉC.</div>
<div class="a t" style="left:1330px;top:790px;font-size:44px;font-weight:400">2026</div>
<div class="a" style="left:1462px;top:792px;width:2px;height:168px;background:#d9ab4e"></div>
<div class="a t" style="left:1502px;top:776px;font-size:146px;font-weight:700;letter-spacing:-.01em">21H30</div>
<div class="a t" style="left:1506px;top:916px;font-size:50px;font-weight:400">À L’AUBE</div>
<div class="a" style="left:0;right:0;bottom:0;height:98px;background:#30090f;border-top:2px solid #d9ab4e;display:flex;align-items:center;justify-content:center;gap:22px;font-size:44px">{pin}<span class="t">ZONE 242 – SIKECODJI RUE DE GOLF.FM</span><span style="color:#d9ab4e">|</span><span class="t" style="font-weight:700">contact.zone242@gmail.com</span><span style="color:#d9ab4e">|</span><span class="t" style="font-weight:700">0141627777</span></div>"""
# --- version sans personnages : titre en très grand (voir titre_traversee_seul.py)
html2 = f"""<meta charset=utf-8><style>@font-face{{font-family:B;font-weight:700;src:url('{U}/BigShoulders-Bold.ttf')}}@font-face{{font-family:B;font-weight:400;src:url('{U}/BigShoulders-Regular.ttf')}}
*{{box-sizing:border-box;margin:0}}.a{{position:absolute}}body{{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:B;color:#fff;line-height:1}}.t{{white-space:nowrap}}</style>
<img class="a" src="{U}/decor_titre.jpg" style="left:0;top:-150px;width:1920px">
<div class="a" style="left:0;top:760px;width:1920px;height:320px;background:linear-gradient(#0000,#2b0a10e6 70%)"></div>
<img class="a" src="{U}/logo.png" style="left:889px;top:26px;height:140px">
<div class="a" style="left:0;width:1920px;top:806px;height:160px;display:flex;justify-content:center;align-items:center;gap:44px">
 <div style="display:flex;align-items:center;gap:22px"><div style="font-size:46px;font-weight:400;">JEUDI</div><div class="t" style="font-size:150px;font-weight:700">31 DÉC.</div><div style="font-size:46px;font-weight:400">2026</div></div>
 <div style="width:2px;height:128px;background:#d9ab4e"></div>
 <div style="display:flex;align-items:center;gap:22px"><div class="t" style="font-size:150px;font-weight:700">21H30</div><div style="font-size:46px;font-weight:400;line-height:1.12">À<br>L’AUBE</div></div>
 <div style="width:2px;height:128px;background:#d9ab4e"></div>
 <div><div class="t" style="font-size:40px;font-weight:700;letter-spacing:.05em;text-align:center;margin-bottom:16px">CODE COULEUR</div><div style="display:flex;gap:12px;zoom:.82">{sw}</div></div></div>
""" + html[html.index('<div class="a" style="left:0;right:0;bottom:0'):]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
    for nom, h in (("Ecran", html2), ("Ecran_personnages", html)):
        t = HERE / "_ecran.html"; t.write_text(h); pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        o = OUT / f"Affiche_Nuit_de_la_Traversee_{nom}_3840x2160.png"; pg.screenshot(path=str(o)); t.unlink()
        Image.open(o).convert("RGB").resize((1920, 1080), Image.LANCZOS).save(OUT / f"Affiche_Nuit_de_la_Traversee_{nom}_1920x1080.png")
    b.close()
(HERE / "_fond.png").unlink()
