# Style 4 — « Vitrine » (fond clair, un objet qui se transforme)

D'après le modèle envoyé par Kadio le 18 déc. 2026 (vitrine de produits en boucle). Adaptation **originale** :
aucun logo, nom ni produit d'une autre marque ; la marque, ce sont les coiffures Kadio.

## Déroulé (≈ 19 s, une boucle unique)
1. Marque **K** qui éclate (8 éclats noirs) → mot **kadio** en minuscules.
2. **Nuage 3D** : 4 coiffures détourées arrivent en profondeur en tournant, ombres douces, titre du service en noir.
3. Une petite carte grandit en **carte service blanche** (photo sur fond gris clair, nom, « Kadio Coiffure · Longueuil », chevron, ⋮).
4. La carte devient une **tuile couleur** (sauge, anthracite, orange, argent, bleu-gris) : la coiffure change à chaque temps
   (fondu flou), l'anneau saute d'une pastille de couleur à l'autre, le nom du style en haut à gauche. Le prix s'affiche dessous.
5. La tuile s'élargit en **fiche détaillée** : 6 lignes icône + texte (vrais prix), coiffure à droite, bouton orange **Réserver** touché par un doigt.
6. La fiche rétrécit en petite tuile → **logo final** (kadio / COIFFURE / site / téléphone en pastille orange / adresse).

## Son
Musique m1068 « énergie » (~117 bpm) démarrée à 0,07 s : un temps = 0,511 s, tout est calé sur les temps.
Bruitages clairs d'interface : pop-hard, sparkle, whoosh-fast, swoosh-wind, pop-long, click, type-click, notif-positive, cut_hit_sub. Pas de voix.

## Technique
- Moteur `montage/vitrine/vitrine.py`, fiches `vitrine_spec.py` (titre, nom, sous-titre prix, 5 variantes photo + libellé, 6 lignes).
- Détourages `montage/vitrine/cut/*.png` (rembg u2net_human_seg). Éviter b13, b14, bt1, bt3, d_fin, h_zigzag, b5 (restes de décor).
- `premium/build.py vi_<id>` puis `premium/rendre.sh vi_<id> ../vitrine/couv/<id>.jpg` ; couvertures `vitrine/couv.py`.
- Une seule boîte `#box` animée (left/top/width/height/borderRadius) : c'est la continuité qui fait le style.
