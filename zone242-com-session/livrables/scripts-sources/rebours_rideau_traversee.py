# Affiches « compte à rebours » Nuit de la Traversée : le duo tire le rideau (4:5). Usage : python rebours_rideau_traversee.py <sortie> <2,1,0> (0 = « C'est ce soir »)
import sys, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).resolve().parent; A = H / "carrousel_traversee_assets"; U = A.as_uri(); M = (H.parents[2] / "zone242-motion-3d/assets/fonts").as_uri()
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
F = f"@font-face{{font-family:B;src:url('{U}/BigShoulders-Bold.ttf')}}" + "".join(f"@font-face{{font-family:Mo;font-weight:{w};src:url('{M}/montserrat-latin-{w}-normal.woff2')}}" for w in (600, 700, 800))
cal = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#fff1d6" stroke-width="1.9"><rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10H21M8 2.5V7M16 2.5V7"/></svg>'
pin = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#fff1d6" stroke-width="1.9"><path d="M12 22S5 15 5 9.5a7 7 0 0 1 14 0C19 15 12 22 12 22Z"/><circle cx="12" cy="9.5" r="2.6"/></svg>'
def gauche(n):  # (texte, x, haut, largeur, hauteur) : chaque mot est ajusté à sa boîte
    L = [("C’EST", 52, 250, 244, 150), ("CE", 52, 440, 330, 330), ("SOIR", 52, 810, 322, 230)] if n == 0 else [("PLUS QUE", 54, 196, 236, 72), (str(n), 48 if n == 2 else 96, 304, 366 if n == 2 else 240, 580), ("JOURS" if n > 1 else "JOUR", 52, 918, 312, 160)]
    return '<svg class="a" style="left:0;top:0" width="480" height="1350"><defs><linearGradient id="gr" x1="0" y1="0" x2="1" y2=".25"><stop stop-color="#b5662a"/><stop offset=".48" stop-color="#8a1f2b"/><stop offset=".95" stop-color="#3a0911"/></linearGradient></defs>' + "".join(f'<text data-b="{x},{y},{w},{h}" font-family="B" font-size="400" fill="url(#gr)">{t}</text>' for t, x, y, w, h in L) + "</svg>"
AJUSTE = """()=>{const c=document.createElement('canvas').getContext('2d');c.font='400px B';document.querySelectorAll('[data-b]').forEach(e=>{const [x,y,w,h]=e.dataset.b.split(',').map(Number),m=c.measureText(e.textContent),W=m.actualBoundingBoxLeft+m.actualBoundingBoxRight,H=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent;e.setAttribute('transform',`translate(${x+m.actualBoundingBoxLeft*w/W} ${y+m.actualBoundingBoxAscent*h/H}) scale(${w/W} ${h/H})`)})}"""
def page(n): return f"""<meta charset=utf-8><style>{F}*{{margin:0;box-sizing:border-box}}.a{{position:absolute}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Mo;background:#22050b;zoom:1}}
.f{{background:linear-gradient(180deg,#a5303f,#7c1a28);border:1.5px solid #e2b459;color:#fff1d6;display:flex;align-items:center;gap:10px;padding:0 14px;height:98px;font-weight:700;font-size:18px;line-height:1.28;box-shadow:0 8px 20px #0008}}.f b{{font-weight:800;font-size:23px}}</style>
<div class="a" style="left:0;top:0;width:480px;height:1350px;background:radial-gradient(ellipse at 30% 40%,#f6ebdd,#e9d8c5 75%,#dcc6ae)"></div>
<svg class="a" style="left:0;top:0;mix-blend-mode:multiply" width="480" height="1350"><filter id="o" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0032 .0052" numOctaves="2" seed="8"/><feComponentTransfer><feFuncA type="discrete" tableValues="0 .0 .13 0 .13 0 .13 0 .13 0"/><feFuncR type="linear" slope="0" intercept=".62"/><feFuncG type="linear" slope="0" intercept=".36"/><feFuncB type="linear" slope="0" intercept=".25"/></feComponentTransfer><feGaussianBlur stdDeviation="1.2"/></filter><rect width="480" height="1350" filter="url(#o)"/></svg>
{gauche(n)}
<div class="a" style="left:470px;top:0;width:610px;height:1120px;background:url({U}/rideau_fond.jpg) center/610px 1564px;filter:brightness(.52) saturate(.9) blur(1.5px)"></div>
<div class="a" style="left:470px;top:0;width:610px;height:1350px;background:radial-gradient(ellipse 340px 400px at 330px 700px,#d98b4a55,#0000 75%),linear-gradient(#22050bcc,#22050b00 40%,#22050b33 80%,#0000)"></div>
<div class="a" style="left:470px;top:1088px;width:610px;height:262px;background:radial-gradient(ellipse 380px 90px at 320px 26px,#a63a45,#0000),linear-gradient(#5e1420,#2a060d)"></div>
<div class="a" style="left:470px;top:1076px;width:610px;height:24px;background:linear-gradient(#0000,#16030799,#0000)"></div>
{"".join(f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:50%;background:#120206;opacity:{o};filter:blur({b}px)"></div>' for x,y,w,h,o,b in ((566,1108,110,15,.85,6),(762,1110,105,15,.85,6),(990,1110,80,13,.85,5),(590,1100,440,34,.55,16)))}
<div class="a" style="left:0;top:0;width:1080px;height:1350px;filter:drop-shadow(-22px 8px 26px #2a060daa)"><img class="a" src="{U}/rideau_corde.png" style="left:181px;top:0;width:470px"></div>
<div class="a" style="left:505px;top:0;width:575px;height:1350px;overflow:hidden"><img class="a" src="{U}/duo_corde.png" style="left:4px;top:597px;width:578px;filter:drop-shadow(0 6px 10px #1a030799) contrast(1.05) saturate(1.04)"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;clip-path:polygon(425px 690px,526px 690px,526px 810px,425px 810px)"><img class="a" src="{U}/rideau_corde.png" style="left:181px;top:0;width:470px"></div>
<img class="a" src="{U}/logo.png" style="left:768px;top:44px;height:112px;transform:translateX(-50%);left:832px">
<img class="a" src="{U}/titre_dore.png" style="left:594px;top:214px;width:470px;filter:drop-shadow(0 6px 16px #000a)">
<div class="a" style="left:0;bottom:0;width:1080px;height:240px;background:linear-gradient(90deg,#0000 30%,#22050b00 40%,#22050bcc 60%);-webkit-mask-image:linear-gradient(#0000,#000 50%)"></div>
<div class="a f" style="left:530px;top:1172px;width:262px">{cal}<div><b>JEU. 31 DÉC.</b><br>21H30 · À L’AUBE</div></div>
<div class="a f" style="left:804px;top:1172px;width:252px">{pin}<div><b>ZONE 242</b><br>Sikècodji,<br>rue de Golf.FM</div></div>
<div class="a" style="left:530px;top:1286px;width:526px;text-align:center;font-weight:600;font-size:17.5px;color:#f7e6d2">contact.zone242@gmail.com &nbsp;|&nbsp; 0141627777</div>
<svg class="a" style="left:0;top:0;mix-blend-mode:overlay;opacity:.22" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1080" height="1350" filter="url(#g)"/></svg>"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"]); g = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    for n in map(int, sys.argv[2].split(",")):
        f = H / "_r.html"; f.write_text(page(n)); g.goto(f.as_uri()); g.evaluate("document.fonts.load('400px B').then(()=>document.fonts.ready).then(()=>1)"); g.evaluate(AJUSTE); g.wait_for_timeout(300)
        g.screenshot(path=str(OUT / (f"Rebours_Rideau_Traversee_J-{n}_2160x2700.png" if n else "Rebours_Rideau_Traversee_Jour_J_2160x2700.png"))); f.unlink()
    b.close()
