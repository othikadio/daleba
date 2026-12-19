# Style 5 — « Violet » (voix off + typographie cinétique, cartes violettes)

D'après une vidéo de référence envoyée par Kadio (19 déc. 2026). Seul le **style** est repris : aucune personne,
nom ni image de la référence.

## Déroulé (≈ 21-24 s, 8 phrases de voix off)
1. **Accroche** : « T'as déjà… » en petits mots gris italiques, mot clé dans une **pastille violette** (« un problème ? »).
2. **Carte violette** qui grandit ; une **silhouette noire** (coiffure détourée) sort par le haut ; « un seul salon peut » + slogan.
3. **Carte nom** « Kadio Coiffure » avec une coiffure en noir et blanc qui dépasse ; dessous, **liste à points** qui se déroule
   au rythme de la voix (services et vrais prix).
4. **Mot cinétique** violet (« prix affiché », « sur mesure »…).
5. **Grande photo noir et blanc** + « KADIO fait … ».
6. **Petite boîte violette** d'où sortent des ciseaux + « c'est notre métier ».
7. « on te fait **quelque chose** de beau ? » puis **carte de fin** (site, téléphone, adresse).

Fond gris clair, lignes pointillées qui dérivent, texte InterDisplay Black italique serré.

## Son
Voix off Chatterbox (référence SIWIS, crédit « Voix : base SIWIS (CC BY 4.0) »), musique m699 sous la voix, bruitages pop / click / whoosh / sub.

## Technique
- `montage/violet/scripts.py` (textes, liste, photos — **3 photos différentes par vidéo**, à varier), `violet.py` (moteur).
- Chaîne voix : `clone.py` → `post.py` → `mots.py` (horodatage) → `coupe.py` (coupe le charabia de fin) → relire les transcriptions.
- `premium/build.py pv_<id>` puis `premium/rendre.sh pv_<id> ../violet/couv/<id>.jpg`.
- Piège : la classe globale `.w` de build.py est `nowrap` — redéfinie dans violet.py.
