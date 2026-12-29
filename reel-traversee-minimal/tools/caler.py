# Assemble index.html : src/modele.html + src/film.js + le minutage de src/minutage.json
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parents[1]; V = json.loads((R/"src/minutage.json").read_text()); js = (R/"src/film.js").read_text()
js = re.sub(r"/\*V\*/.*?/\*V\*/", lambda m: json.dumps(V, separators=(",", ":")), js); h = (R/"src/modele.html").read_text().replace("//JS\n", js).replace('data-duration="34"', f'data-duration="{V["D"]}"'); (R/"index.html").write_text(h)
