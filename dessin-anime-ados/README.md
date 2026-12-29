# Dessin animé ados : « Le passage vers 2027 »

- `refs/` : personnages, décors, affiche officielle (`m_*` = masques, `f_*` = décors reconstitués)
- `voix/` : les sept répliques séparées
- `src/` : minutage, sous-titres affichés, mouvements des lèvres
- `tools/marionnette.py` : animation des visages ; `tools/film.py` : les plans ; `tools/son.py` : musique, effets, mixage
- `docs/` : script, storyboard, sous-titres SRT

## Refaire la vidéo

Il faut Python 3 (numpy, scipy, opencv-python, pillow, soundfile) et ffmpeg.

```bash
python3 tools/son.py                      # assets/son.wav + pistes voix, musique et effets séparées
python3 tools/film.py images 0 900        # 900 images
ffmpeg -framerate 30 -i images/%04d.jpg -i assets/son.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -t 30 film.mp4
```

**Changer une voix :** remplacer le fichier dans `voix/` (même nom), relancer les trois commandes. Les lèvres se recalent seules sur le nouvel enregistrement. Ajuster l'heure de départ dans `src/minutage.json` si besoin.

Images 3D générées par IA, puis animées par ce programme. Voix de synthèse. Musique et effets originaux.
