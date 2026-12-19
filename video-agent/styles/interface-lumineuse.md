# Style « interface lumineuse » (3ᵉ style, depuis le 19 déc. 2026)

Référence : vidéo mc-visuals (promo d'appli) envoyée par Kadio. 11 s utiles, pas de voix off : musique électronique
rythmée (~120 BPM) + un bruitage à chaque changement d'écran.

## Ce qui fait le style
- Fond presque noir `#060609`, halo lavande en haut de l'écran, grain léger.
- Interface en verre sombre : panneaux arrondis (56–60 px), bord blanc translucide, ombre profonde.
- Mise au point permanente : chaque élément entre du flou vers le net, chaque scène sort en flou + zoom.
- Tableau qui arrive incliné en 3D, barres grises, UNE barre qui s'allume (cyan → blanc → orange #ff5a14) avec halo.
- Pastille à anneau : l'anneau se dessine pendant que le nombre monte ; elle file à gauche, deux autres arrivent,
  une accolade les relie et fait monter le total.
- Tuile d'icône (« K » orange) qui se désintègre en pixels → icône lumineuse avec halo orange (check, cadenas ouvert…).
- Panneau de réglages : lignes qui glissent, interrupteurs qui passent à l'orange sur le temps.
- Bouton large « ▶ Réserver » avec reflet qui balaie + doigt qui tape.
- Logo « Kadio / COIFFURE » révélé sous un faisceau de lumière, site, téléphone.
- Vraies vidéos du salon dans des cartes de verre (entrée en rotation 3D + flou).
- Typo Inter Display (Bold / Black). Texte minimal, façon interface.

## Rythme
Grille de 0,5 s (musique m989 démarrée à 0,29 s). 18–24 s par vidéo.

## Moteur
`montage/verre/verre.py` (+ `verre_spec.py`), build `premium/build.py ve_<id>`, rendu `premium/rendre.sh ve_<id> ../verre/couv/<id>.jpg`.
Couvertures : `montage/verre/couv.py`. Clips du salon recadrés dans `montage/verre/clips/` (hors git, sans visages de passants).
