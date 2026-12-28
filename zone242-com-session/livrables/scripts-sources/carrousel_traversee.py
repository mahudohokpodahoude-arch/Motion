# Carrousel « Nuit de la Traversée » : bande panoramique 7×1080, découpée en 7 carrés 2160×2160.
# Usage : python carrousel_traversee.py <dossier_sortie>
import sys, pathlib, io
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; A = HERE / "carrousel_traversee_assets"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
LOGO = (A / "logo.png").as_uri(); LOGOF = (A / "logo_fonce.png").as_uri()
N = 7; W = N * 1080
D, C, INK, OR = "#2b0a10", "#f0e2d5", "#3a0d15", "#d9ab4e"
fonts = "".join(f"@font-face{{font-family:{f};font-weight:{w};font-style:{s};src:url('{A.as_uri()}/{n}-latin-{w}-{s}.woff2')}}"
    for f, n, ws, ss in (("Co", "cormorant-garamond", (400, 500, 600, 700), ("normal", "italic")), ("Qs", "quicksand", (500, 600, 700), ("normal",))) for w in ws for s in ss)
img = lambda n: f"{A.as_uri()}/{n}"
def ghost(t, x, y, size, col, x0, x1):   # mot fantôme, limité au panneau x0..x1
    return f'<div class="a" style="left:{x0}px;top:0;width:{x1-x0}px;height:1080px;overflow:hidden"><div class="a gh" style="left:{x-x0}px;top:{y}px;font-size:{size}px;color:{col}">{t}</div></div>'
star = lambda x, y, s=30, c=OR: f'<svg class="a" style="left:{x-s/2}px;top:{y-s/2}px" width="{s}" height="{s}" viewBox="-10 -10 20 20"><path d="M0-10C1-2 2-1 10 0 2 1 1 2 0 10-1 2-2 1-10 0-2-1-1-2 0-10Z" fill="{c}"/></svg>'
def swipe(x, y, c, t="GLISSE"):
    return f'<div class="a sw" style="left:{x}px;top:{y}px;color:{c};border-color:{c}">{t}<svg width="34" height="18" viewBox="0 0 34 18" fill="none" stroke="{c}" stroke-width="2.4"><path d="M0 9H31M23 1.5 31 9 23 16.5"/></svg></div>'
def items(x, y, w, L, dark, gap=26):
    bg, fg = (D, C) if dark else (C, INK)
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;display:flex;flex-direction:column;gap:{gap}px">' + "".join(
        f'<div class="it" style="background:{bg};color:{fg}"><b>0{i+1}.</b><span>{t}</span></div>' for i, t in enumerate(L)) + '</div>'
def head(x, y, w, a, b, p, col, sz=112):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;color:{col}"><div class="t" style="font-size:{sz}px">{a}<br><i>{b}</i></div><div class="p">{p}</div></div>'
def arch(x, y, w, h, src, pos="center", col=OR, extra=""):
    r = w / 2
    return (f'<div class="a" style="left:{x-20}px;top:{y-20}px;width:{w+40}px;height:{h+40}px;border:2px solid {col};border-radius:{r+20}px {r+20}px 0 0"></div>'
            f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px {r}px 0 0;background:url({src}) {pos}/cover;box-shadow:0 24px 50px #0006;{extra}"></div>')
TE = [("Bordeaux", "#4A181A"), ("Rose poudré", "#945A50"), ("Taupe", "#634330"), ("Caramel", "#83471F"), ("Champagne", "#BE987D")]
gd, gc = "#ffffff0f", "#5a1a2214"
s = []
# --- panneaux
s += [f'<div class="a" style="left:1080px;top:0;width:1080px;height:1080px;background:{C};border-radius:300px 0 0 0"></div>',
      f'<div class="a" style="left:3240px;top:0;width:1080px;height:1080px;background:{C}"></div>',
      f'<svg class="a" style="left:5400px;top:0" width="1240" height="1080"><path d="M0 0H1080L1180 540 1080 1080H0Z" fill="{C}"/></svg>']
# --- mots fantômes à cheval
s += [ghost("traversée", 1190, 600, 620, gc, 1080, 2160), ghost("traversée", 1190, 600, 620, gd, 2160, 3240),
      ghost("couleurs", 3300, -190, 520, gc, 3240, 4320), ghost("couleurs", 3300, -190, 520, gd, 4320, 5400),
      ghost("ensemble", 5470, 640, 520, gc, 5400, 6480), ghost("2027", 6700, 640, 500, gd, 6660, 7560)]
# --- 0 couverture
s += [f'<div class="a" style="left:0;top:122px;width:1080px;height:630px;background:url({img("affiche_haut.jpg")}) center/cover;-webkit-mask:linear-gradient(#0000,#000 9%,#000 74%,#0000 99%)"></div>',
      f'<img class="a" src="{LOGO}" style="left:64px;top:44px;height:88px">',
      '<div class="a r" style="right:auto;left:716px;width:300px;top:56px;color:#f0e2d5;text-align:right">JEUDI 31 DÉC. 2026</div>',
      f'<div class="a" style="left:0;top:728px;width:1080px;text-align:center;color:{C}"><div class="t" style="font-size:98px;line-height:.96">Ta traversée commence<br><i style="color:#ecc676;font-size:122px">avant minuit</i></div></div>',
      swipe(434, 978, C)]
# --- 1 bagages
s += [head(1200, 96, 820, "Pose", "tes bagages", "Remercie pour 2026. Et laisse sur cette rive ce qui ne doit pas passer l’année.", INK, 124),
      f'<img class="a sh" src="{img("valise.png")}" style="left:1716px;top:560px;width:520px">',
      items(1200, 545, 500, ["Fais ton bilan sans te&nbsp;condamner", "Écris 3 grâces reçues en&nbsp;2026", "Note ce que tu laisses derrière toi"], True)]
# --- 2 destination
s += [head(2320, 96, 800, "Fixe", "ta destination", "Qu’attends-tu de Dieu en 2027 ?", C, 124),
      items(2320, 500, 500, ["Une phrase par domaine : foi, famille, travail", "Relis-la à voix haute", "Garde-la : elle sera ton&nbsp;repère"], False),
      f'<img class="a sh" src="{img("boussole.png")}" style="left:2846px;top:400px;height:620px">']
# --- 3 couleurs
s += [head(3330, 96, 450, "Passe", "<span style='white-space:nowrap'>en couleurs</span>", "Cinq teintes pour la soirée. Choisis la tienne, ou mélange-les.", INK, 100),
      '<div class="a" style="left:3330px;top:540px;width:420px;display:flex;flex-direction:column;gap:12px">' + "".join(
        f'<div class="pi" style="background:{h};color:{"#2b0a10" if n=="Champagne" else "#fff"}">{n}</div>' for n, h in TE) + '</div>',
      arch(3830, 176, 400, 960, img("tissus_v.jpg"), "center", "#a9762b", "filter:brightness(.92)"), star(3810, 520, 34, "#a9762b"), star(4250, 760, 34, "#a9762b"),
      f'<img class="a sh" src="{img("gele.png")}" style="left:3818px;top:300px;width:470px">']
# --- 4 prière
s += [arch(4420, 130, 420, 1000, img("priere.jpg"), "42% center"), star(4400, 560, 34), star(4860, 330, 34),
      head(4910, 96, 450, "Réserve", "ton premier temps", "Avant la fête, un moment pour Dieu.", C, 86),
      items(4910, 545, 430, ["Confie-lui 2027", "Prie pour la soirée et ceux qui servent", "Demande-lui une parole pour toi"], False, 20)]
# --- 5 inviter
s += [head(5490, 96, 900, "Ne traverse", "pas seul", "Il y a sûrement quelqu’un qui attend ton invitation.", INK, 124),
      items(5490, 545, 450, ["Invite 3 personnes", "Partage l’affiche", "Viens en famille"], True),
      f'<img class="a sh" src="{img("kids.png")}" style="left:5950px;top:486px;width:575px">']
# --- 6 infos
L6 = [("Quand", "Jeudi 31 décembre 2026"), ("Heure", "21h30, jusqu’à l’aube"), ("Où", "Zone 242, Sikècodji<br>rue de Golf.FM")]
s += [f'<div class="a" style="left:6720px;top:96px;width:770px;color:{C}"><div class="t" style="font-size:108px">Nuit de<br><i style="color:#ecc676">la Traversée</i></div></div>',
      f'<svg class="a" style="left:7110px;top:948px" width="46" height="60" viewBox="0 0 70 92" fill="none" stroke="{C}" stroke-width="3"><path d="M3 3H67V88L35 62 3 88Z"/></svg>',
      f'<div class="a" style="left:6720px;top:400px;width:760px;color:{C}">' + "".join(f'<div class="inf"><span>{a}</span><b>{b}</b></div>' for a, b in L6) + '</div>',
      f'<div class="a p" style="left:6720px;top:826px;width:760px;color:{C};margin:0;font-size:29px">contact.zone242@gmail.com<br>0141627777</div>',
      f'<div class="a sw" style="left:6720px;top:946px;color:{D};background:#ecc676;border-color:#ecc676">ENREGISTRE CE POST</div>',
      f'<img class="a" src="{LOGO}" style="left:7391px;top:44px;height:88px">']
# --- logo dans le coin haut droit et bouton « Glisse » en bas, diapositives 2 à 6
for i, x in ((1, 1200), (2, 2320), (3, 3330), (4, 4910), (5, 5490)):
    clair = i % 2 == 1
    s += [f'<img class="a" src="{LOGOF if clair else LOGO}" style="left:{i*1080+911}px;top:44px;height:88px">',
          swipe(x, 976, INK if clair else C).replace('style="', f'style="background:{C if clair else D};')]
html = f"""<meta charset=utf-8><style>{fonts}*{{box-sizing:border-box;margin:0}}body{{width:{W}px;height:1080px;background:{D};position:relative;overflow:hidden;font-family:Qs}}
.a{{position:absolute}}.t{{font-family:Co;font-weight:500;line-height:.92;letter-spacing:-.01em}}.t i{{font-weight:600}}.gh{{font-family:Co;font-weight:500;line-height:1;letter-spacing:-.03em;white-space:nowrap}}
.p{{font-weight:500;font-size:33px;line-height:1.36;margin-top:26px}}.r{{font-weight:600;font-size:26px;letter-spacing:.06em}}
.it{{display:flex;align-items:center;gap:22px;padding:20px 26px;min-height:112px;border-radius:12px;box-shadow:0 16px 30px #0003}}.it b{{font-family:Co;font-weight:600;font-size:54px;line-height:1;flex:none}}.it span{{font-weight:600;font-size:29px;line-height:1.26}}
.pi{{height:70px;border-radius:38px;display:flex;align-items:center;padding-left:34px;font-weight:600;font-size:31px;box-shadow:0 10px 22px #0003}}
.sw{{display:flex;align-items:center;gap:18px;border:2px solid;border-radius:40px;padding:15px 32px;font-weight:700;font-size:25px;letter-spacing:.08em}}
.sh{{filter:drop-shadow(0 22px 26px #0007)}}
.inf{{display:flex;gap:30px;align-items:baseline;border-top:1px solid #f0e2d544;padding:20px 0}}.inf span{{width:130px;font-family:Co;font-style:italic;font-weight:600;font-size:40px;color:#ecc676}}.inf b{{font-weight:600;font-size:38px;line-height:1.25}}</style>{''.join(s)}"""
tmp = HERE / "_carrousel.html"; tmp.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": W, "height": 1080}, device_scale_factor=2); pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    for i in range(N): pg.screenshot(path=str(OUT / f"Carrousel_Traversee_{i+1:02d}_2160x2160.png"), clip=dict(x=i*1080, y=0, width=1080, height=1080))
    b.close()
tmp.unlink()
pan = Image.new("RGB", (N * 720, 720))
for i in range(N): pan.paste(Image.open(OUT / f"Carrousel_Traversee_{i+1:02d}_2160x2160.png").convert("RGB").resize((720, 720), Image.LANCZOS), (i * 720, 0))
pan.save(OUT / "Apercu_panoramique.jpg", quality=92)
