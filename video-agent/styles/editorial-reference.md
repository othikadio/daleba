# Style « éditorial / affiche » — LA façon de faire les vidéos de Kadio (déc. 2026)

> Consigne de Kadio (18 déc. 2026), à propos de la vidéo de référence envoyée :
> « C'est exactement comme ça que j'aime les vidéos. Quand je te demande de faire une vidéo,
> je veux que tu la fasses comme ça, avec des photos libres de droit également. »
>
> Version validée : `exports/kadio-lancement_ed-publication.mp4` (« Je préfère celle-ci »).
> Code : `montage/lancement/ref_style/editorial.py` (film unique) et `montage/serie_network/edito.py` (moteur de série).

Ce document décrit la vidéo de référence (mesurée image par image et au spectrogramme),
puis les règles à appliquer à **toute nouvelle vidéo**, sauf demande contraire.

---

## 1. Analyse de la référence (18,2 s, 9:16)

### Découpage / rythme
- **Une phrase de voix = 2 à 4 plans.** Un plan dure de **1,3 à 3 s** (coupes mesurées à 3,6 · 5,0 · 6,3 · 9,4 · 15,6 s).
- Les coupes tombent **au début d'un nouveau groupe de mots** et sur le temps de la musique (environ 86 / 172 BPM).
- Pas de fondu enchaîné. Deux types de passage :
  1. **Coupe sèche + petit zoom d'entrée** : le nouveau plan arrive légèrement trop grand et se pose.
  2. **Sortie en poussée** : sur les 0,3 dernières secondes, toute la composition (texte, sujet, forme rouge, grand mot de fond)
     **monte vite et grossit, avec un flou de mouvement**, puis coupe sèche sur le plan suivant.
- Pendant un plan, rien n'est figé : **lente poussée caméra** (zoom 1 → 1,05) et léger dérivé vers le haut.

### Composition
- **Fond papier gris clair** (dégradé radial, coins plus sombres) **en alternance avec des plans sombres**.
- **Un sujet détouré en noir et blanc**, très contrasté, posé sur **une seule forme rouge** :
  grand disque, carré plein, ou cadre rouge fin décalé.
- **Grand mot de fond** (énorme, coupé par les bords, gris à peine visible ou en contour),
  souvent sur **deux lignes qui glissent en sens opposés**. C'est le mot clé du plan.
- **Petits détails « affiche »** : en-tête en gras en haut à gauche avec 2 lignes de texte minuscule,
  étiquettes en petites capitales espacées, code-barres, petit code QR, croix de visée, cercles fins (pleins ou pointillés)
  qui tournent lentement, petit point rouge, petite vignette photo dans un coin.
- Fin : **le nom seul, sobre**, centré sur fond sombre, 2 à 3 s.

### Texte cinétique
- **Mot par mot, exactement quand il est prononcé.** Chaque mot apparaît **en fondu rapide (0,2 s) avec un léger flou qui se dissipe**.
- Deux niveaux : **petits mots fins** (ligne du haut) puis **mot fort énorme en gras serré** juste en dessous
  (« getting good / **at editing** », « it's about how / **you absorb** »).
- Le bloc de texte **grossit lentement** tant qu'il est à l'écran, puis disparaît d'un coup à la coupe.
- Le texte ne fait que **répéter la voix** : jamais de phrase à lire en plus.

### Son (spectrogramme et détection d'attaques)
- **Un fond musical continu**, électro posé (nappe + rythme léger, ~86 / 172 BPM), **sous la voix**.
- **Un petit clic / tic discret à chaque mot qui apparaît** (attaques aiguës toutes les 0,3 à 0,6 s).
- **Un souffle (whoosh) court sur chaque sortie en poussée**, un coup sourd sur les gros chiffres.
- **Coupure de la musique ~2 s avant la fin** (silence presque total), puis le nom.
- Mix dense et régulier : **−12 LUFS**, écart de volume faible (LRA 4). Chez nous : **−14 LUFS** (norme des plateformes).

---

## 2. Règles pour chaque nouvelle vidéo Kadio

1. **Voix off + animations**, jamais de texte à lire. Une seule voix, naturelle (référence SIWIS réelle, voir `montage/lancement/vo/`).
2. **Couleurs** : papier `#e4e1dc` / bordeaux profond `#3b1223` pour les plans sombres (pas de noir pur) / **un seul accent rouge `#e1262d`**.
   **Jamais de noir et or.**
3. **Typo** : InterDisplay Bold (mots forts, interlettrage −0,05 em) + Instrument Sans (petits mots, étiquettes).
4. **Rythme** : un plan toutes les 1,5 à 3 s, découpé sur les groupes de mots de la voix (horodatage whisper),
   alternance plans clairs / plans sombres, sorties en poussée floutée une coupe sur deux.
5. **Images** : sujets **détourés en noir et blanc** (`rembg`, puis niveaux de gris + contraste ×1,25).
   Sources autorisées, par ordre de priorité :
   - photos de réalisations du salon (`montage/premium/photos/`) ;
   - **images libres de droit** : Mixkit (image fixe extraite d'une vidéo, licence Mixkit Free), bibliothèque `bibliotheque/` ;
     chaque nouvelle image est notée dans un `SOURCES.md` à côté des découpes ;
   - images IA déjà produites pour la campagne.
   Si aucune photo ne convient : **pictogramme au trait fin qui se dessine** sur le disque rouge.
6. **Chiffres** : énormes, en rouge, avec un coup sourd (`cut_hit_sub`).
7. **Son** : musique de fond sous la voix (baissée sous la parole), clic discret par mot, whoosh aux sorties en poussée,
   coupure de musique avant la carte de fin.
8. **Fin** : « kadio. » (point rouge) + phrase de marque + KADIO.CA ; « Devenir partenaire » pour les vidéos partenaires.
9. **Couverture** : même style (papier, disque rouge, sujet détouré, titre en gros, pastille rouge).
10. Contraintes qui restent : flouter les visages des coiffeuses et des passants sur les vidéos de travail,
    ne rien publier sans accord, mention de l'IA sur TikTok.
