# Spot « Nuit de la Traversée 2026-2027 » — 30 s, 1080×1920, 30 i/s

- `index.html` : montage et animations (GSAP) · `src/scene.js` : fond, titre, rideaux et particules (WebGL)
- `tools/visuels.py` : lettres dorées, photos teintées, logo, personnages · `tools/son.py` : mixage voix, musique, effets
- `voix/` : phrases de la voix off (synthèse, modèle Supertonic 3, licence MIT) · `SCRIPT_VOIX_OFF.md` : texte minuté
- `assets/` : ressources graphiques

Rendu : `npm run render` (`assets/son.wav` n’est pas dans le dépôt car il contient le morceau : le recréer avec `tools/son.py`, ou utiliser `son_sans_musique.wav`)

Crédits
- Affiche, titre, logo et personnages : affiche officielle MILMO / Zone 242
- Musique : « You Are Good », Greatman Takit ft. Nathaniel Bassey (extrait 0:29 à 0:59), morceau protégé, non inclus seul dans le dépôt
- Photos Pexels : 39006350 (louange), 15689008 (adoration), 12999658 (prière), 7520369 (communion)
- Polices : Cinzel, Cormorant Garamond, Big Shoulders (licence OFL)
