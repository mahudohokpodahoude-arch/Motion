# Script définitif de la voix off — 30 s

Ton : chaleureux, posé, souriant. Monter en énergie à partir de 5,9 s. Laisser respirer entre les phrases.

| Début | Fin max. | À l'écran | Texte à dire |
|---|---|---|---|
| 0,3 s | 5,4 s | 2026 devient 2027 | Et si nous traversions cette nouvelle année dans la présence de Dieu ? |
| 5,9 s | 8,2 s | Titre doré | Rendez-vous à la Nuit de la Traversée ! |
| 8,4 s | 9,7 s | LOUANGE | Une nuit de louange ! |
| 9,9 s | 11,1 s | ADORATION | Une nuit d'adoration ! |
| 11,2 s | 12,5 s | PRIÈRE | Une nuit de prière ! |
| 12,6 s | 13,9 s | COMMUNION | Une nuit de communion ! |
| 14,2 s | 19,3 s | Les personnages | Seul, entre amis ou en famille, viens célébrer cette nouvelle année avec nous ! |
| 19,6 s | 25,0 s | Date, heure, lieu | Jeudi 31 décembre, 21 heures 30, jusqu'à l'aube. Zone 242, Sikècodji. |
| 25,2 s | 29,3 s | L'affiche | Ne viens pas seul. Et invite tes proches ! On t'attend ! |

## Remplacer la voix de synthèse par une vraie voix

1. Enregistrer chaque phrase au téléphone, dans une pièce calme, à 15 cm de la bouche.
2. Convertir en WAV mono 44,1 kHz et remplacer les fichiers de `voix/` : a, b, c1, c2, c3, c4, d, e, f (dans l'ordre du tableau).
3. Relancer `python3 tools/son.py <morceau.wav>` puis `npm run render`.
