# Suivi montage

## Ce que tu aimes
- ★ Style « montage dynamique » validé (voir STYLES.md, Méthode validée) + variante calme face caméra
- Couvertures avec mots-clés en gros pour le fil ; musique de fond légère différente à chaque vidéo ; une voix à la fois
- Personnage Kadi (torse), Anatomie, Mosaïque, Papier & encre, vidéos explicatives avec voix
- Motion design « verre premium » bleu nuit (style A dans STYLES.md)
- Face caméra + cartes blanches simples + chrono (style B)
- Sous-titres mot par mot, sons calés, découpage serré

## Ce que tu n'aimes pas
- MODE HIVER, Ligne Kadio, galerie / film barbier, effets « Apple » A/B/C, photos retouchées
- Voix designées (OmniVoice instruct) ; trop d'effets sur une vidéo face caméra (« on a du mal à suivre »)

## Vidéos en cours
- abonnements-kadio : v1 animée + sons (28 s)
- club-kadio-v2 : remontage animé de la vidéo Club Kadio (52 s) — à valider
- campagne des fêtes : 10 vidéos — plan dans plans/fetes-10-videos.md, à valider

- menu-kadio : 5 vidéos motion design (abonnements, famille, privilèges, tresses, locs/barbier) — livrées, à valider

## Outils installés
- 44 skills dans `.claude/skills/` (short-editing, hyperframes, remotion, earshot…)
- Hyperframes CLI testé : rendu 1080×1920 OK (`templates/verre-premium/apercu.mp4`)

## À brancher
- Voix clonée en local (Chatterbox) — OK, échantillon à valider
- Postiz (publication) — clé à ajouter dans les secrets de l'environnement
- Dossier « montage vidéo » de l'ordi — via Remote Control

## 28 nov. 2026
- Style validé et sauvegardé (STYLES.md + styles/montage-dynamique.md) ; bibliothèque de plans (592) et de musiques (49)
- Publiés : talk1 (entretien locks 65 $) et talk2 (abonnement) avec couvertures
- Bibliothèque d'effets : montage/effets (23 effets + détourage) — démo `premium/build.py effets` pas encore rendue
- Série services 5 vidéos livrée (exports/kadio-serv_<nom>-publication.mp4, couverture incluse) — à valider puis publier.
  Effets de fin variés : commentaires (nattes), curseur (locks), touches RDV (coupe créative), note vocale (twists), carte app (coupe+barbe).
  Prononciation : « lock » au singulier sort « loque » → dire « mèche » ; « lok » ne suffit pas.

## 1er déc. 2026 — publiés (Facebook, Instagram, TikTok, Google)
- Barbier « Le dégradé en 10 secondes » (version simple, sans illustrations)
- Départ de microlocs sur cheveux naturels · Préparation de pose de perruque · Réparation de microlocs · Nattes collées · Nattes collées design zigzag
- Style retenu pour les vidéos filmées : vidéo entière (ne pas couper), titre au début + 2–4 pastilles « détails du travail », zoom lent, pas de gros mots ni d'illustrations.
- À faire par Kadio : remettre en privé les 16 vidéos Drive ouvertes par lien.

## 18 déc. 2026 — style éditorial (nouveau style par défaut)
- Kadio : « C'est exactement comme ça que j'aime les vidéos » → `styles/editorial-reference.md`, en tête de STYLES.md.
- **KADIO Network, à garder pour plus tard** (« quand je vais te dire de ressortir les vidéos de Network, on réutilise celles-là ») :
  lancement `exports/kadio-lancement_ed-publication.mp4` + série `exports/kadio-ed_{c1..c5,p1..p5}-publication.mp4`
  (couvertures `montage/serie_network/couv_ed/`, légendes `montage/serie_network/legendes.json`). Rien de publié.
- En cours : 10 vidéos salon Kadio Coiffure dans le même style (services + abonnements Club Kadio) — `montage/serie_salon/`.

### Série salon Kadio Coiffure (18 déc. 2026) — terminée, non publiée
- 10 vidéos style éditorial : `exports/kadio-sa_s1..s10-publication.mp4` (28 à 46 s, −14,2 à −14,6 LUFS).
- Sujets : Club Kadio, barbier, locs, nattes et design, twists et knotless, famille, privilèges, parrainage et tirage, mise en plis et perruques, prix étudiants / tissages / crochet.
- Sources : `montage/serie_salon/` (scripts.json, img/, vo/, mots.json, verif.py, couv.py → couv/). Rendu : `premium/rendre.sh sa_<id> ../serie_salon/couv/<id>.jpg`.
- Prix tirés de `montage/menu-kadio/videos.json`. Voix : base SIWIS (CC BY 4.0). Prononciation : écrire « lok » pour locs.
- Attend l'accord d'Othi avant toute publication.

## Série noir & orange o1–o10 (18 déc. 2026) — terminée, non publiée
- `exports/kadio-no_o{1..10}-publication.mp4` (27–43 s, −14.2 à −14.5 LUFS), couvertures `montage/noir_orange/couv_serie.py`.
- Moteur : `montage/noir_orange/serie.py` + `serie_spec.py` ; build `premium/build.py no_oX`.
- Calendrier : `publication/calendrier-quotidien.json` (1/jour à 15 h, du 19 déc. au 8 janv., alterné noir & orange / éditorial).
- Programmation Postiz en attente de la clé (Network secrets, api.postiz.com, en-tête Authorization).
- 18 déc. : PROGRAMMÉ sur Postiz (FB + IG + TikTok, 63 posts en file) — noir & orange no_n + o1–o10 à 19 h 15 du 18 au 28 déc. (`publication/calendrier-noir.json`), salon sa_s1–s10 à 15 h du 19 au 28 déc. (`publication/calendrier-salon-final.json`). La clé Postiz est sur l'environnement « kadio Coiffure ».

## Série « interface lumineuse » ve1–ve10 (19 déc. 2026) — terminée, non programmée
- 3ᵉ style d'après le modèle mc-visuals envoyé par Kadio (`styles/interface-lumineuse.md`), musique m989 + bruitages, sans voix.
- `exports/kadio-ve_ve{1..10}-publication.mp4` (19–24 s, −14 LUFS). Clips du salon : dégradé + knotless (recadrés, sans passants).
- 18 déc. : PROGRAMMÉ sur Postiz — ve1 le 18 déc. à 20 h 45, ve2–ve10 à 12 h du 19 au 27 déc. (`publication/calendrier-verre.json`). La vidéo « long discours » de 19 h 15 est publiée (FB, IG, TikTok).
- 18 déc. 20 h 19 : série salon recalée — s1 publiée tout de suite (FB, IG, TikTok), s2–s10 à 15 h du 19 au 27 déc.

## Série « vitrine » vi1–vi10 (18 déc. 2026)
- 4ᵉ style d'après le modèle « vitrine de produits » envoyé par Kadio (`styles/vitrine.md`), musique m1068 + bruitages, sans voix.
- Services : dégradé, tresses, locs, nattes, coupe + barbe, enfants, perruque, 12-17 ans, Club Kadio, parrainage (vrais prix seulement).
- `exports/kadio-vi_vi{1..10}-publication.mp4` (≈ 19 s, −14 LUFS). Détourages `montage/vitrine/cut/`.
- Postiz (FB + IG + TikTok) : vi1 le 18 déc. à 21 h 45, vi2–vi10 à 17 h 30 du 19 au 27 déc. (`publication/calendrier-vitrine.json`).

## Série « violet » pv1–pv10 (18-19 déc. 2026)
- 5ᵉ style d'après la vidéo de référence (voix off + typo cinétique), `styles/violet.md`. Photos variées : 3 différentes par vidéo.
- `exports/kadio-pv_pv{1..10}-publication.mp4` (≈ 21-24 s, −14,5 LUFS). Voix SIWIS (CC BY 4.0).
- Postiz : pv1 publiée le 18 déc. à 23 h 30 (FB, IG, TikTok) ; pv2–pv10 à 20 h 30 du 19 au 27 déc. (`publication/calendrier-violet.json`).

## KadioCard — 10 vidéos, 5 styles (20 déc. 2026) — terminées, NON programmées
- Demande : utiliser chacune des 5 vidéos de référence pour présenter kadiocard.org de manières différentes (2 vidéos par style).
- Violet (voix) : `kv_kc1` carte papier → téléphone, `kv_kc2` fidélité / tampons / rappels. Textes `montage/kadiocard5/scripts.py`.
- Éditorial (voix) : `ke_k3` KadioCard en 30 secondes, `ke_k4` ton espace commerçant + prix.
- Showreel (musique) : `kx_kc5` ce que fait KadioCard, `kx_kc6` comment ça marche en 6 étapes.
- Lecteur / paroles (musique) : `kx_kc7` « Dans leur téléphone », `kx_kc8` « Huit visites ».
- Assistant (musique) : `kx_kc9` « Comment faire revenir mes clients ? », `kx_kc10` « Combien coûte KadioCard ? » (94 / 268 / 458 $ puis 15 / 39 / 79 $ par mois).
- Fichiers : `exports/kadio-{kv_kc1,kv_kc2,ke_k3,ke_k4,kx_kc5..kx_kc10}-publication.mp4`. Voix SIWIS (CC BY 4.0).
- Pas de publication sur les comptes Kadio Coiffure sans accord : demander où publier.

## Pub « l'essentiel » (23 déc. 2026)
- `montage/pub_essentiel/monter.py` → `exports/kadio-pub-essentiel.mp4` (18,4 s) : séquences du salon coupées sur le rythme, sans texte, sans voix ni son d'origine, musique trap m476 (Mixkit). Non programmée.

## Style « prestation » : exemple twists (24 déc. 2026)
- `montage/prestations/` → `exports/kadio-twists-prestation.mp4` (13,7 s, 123 BPM, m130). Texte derrière la tête (détourage RVM), trait lumineux, tuile, cercle avec fiches, réservation.
- Étapes : images de la vidéo dans `A/` et `T/`, `mat.py` (rvm_resnet50_fp32.onnx), `prep.py`, copier `index.html` dans `W/` avec les polices, `rendre.cjs W out i/4`, `mixer.py out sortie.mp4`.
- En attente de l'avis du client avant de décliner les autres prestations. Non programmée.

## Récap Joyeux Noël (25 déc. 2026)
- `montage/prestations/noel.html` + `noel_photos.py` + `mixer_noel.py` → `exports/kadio-joyeux-noel.mp4` (20 s, 120 BPM, christmas-dance). Style « prestation » : 10 coiffures en boules de Noël, puis sapin, puis néon du salon. Non publiée.
- Publiée le 25 déc. 2026 vers 12 h 08 via Postiz (FB, IG, TikTok du salon) : `publication/calendrier-noel.json`.

## Film de lancement KADIO NETWORK (29 déc. 2026)
- `exports/kadio-network-lancement.mp4` : 45 s, 1080x1920. Sources : `montage/network_film/` (index.html = scènes, voix.py = découpe et calage de la voix, mixer.py avec GAIN=2.2).
- Vrai logo KADIO (mot en Cormorant 700, noir sur rond blanc), redessiné depuis la capture envoyée : `public/assets/logo-kadio-rond.png`. L'emblème au masque n'est plus à utiliser pour Network.
- Musique Mixkit 614 dès 29,85 s (montée à 69,85 s = 40,00 s du film). Fauteuil : Mixkit 43236. Personnes générées par IA (`montage/lancement/vid`). Voix : base SIWIS (CC BY 4.0), prise 11, vitesse x1,1. Carte : Natural Earth (domaine public).
- Non publié. À la publication : CONTENU_IA=1 et crédit de la voix.

## Film KADIO Network v2 (29 déc. 2026) — remplace la version de 45 s
- `exports/kadio-network-film-v2.mp4` : 74 s, 1080x1920, style « Noël / prestation », texte fourni par le client, site KADIO.CA. Sources : `montage/network_film/v2/` (mixer.py avec GAIN=5.7).
- Logo = le mot KADIO seul, sans rond : `public/assets/logo-kadio-blanc.png` et `logo-kadio-noir.png`.
- Clips IA : `lancement/vid` (a, d1, d2, e1, f), `kcviral/vid` (d3, d4, d5), `kcserie/vid/Q` ; photos réelles du salon et des coiffures. Voix base SIWIS (CC BY 4.0). Musique Mixkit 614.
- Non publié. À la publication : CONTENU_IA=1 et crédit de la voix.

## Film KADIO Network v3 (30 déc. 2026) — version à utiliser
- `exports/kadio-network-film-v3.mp4` : 75 s, 1440x2560. « Gardez 75 % de la prestation » (sans condition, à la demande du client). Musique environ 19 dB sous la voix dans les pauses. GAIN=-7.2.
- Clips à vitesse réelle, une image source par image ; clips 24 i/s passés à 30 par interpolation ; gros plans 720p améliorés avec Real-ESRGAN (`sr.py`, mélange 68 %) ; photos de coiffures (`ph.py`).
- Non publié. À la publication : CONTENU_IA=1 et crédit « Voix : base SIWIS (CC BY 4.0) ».

## Film KADIO Network v4 (30 déc. 2026) — version à utiliser
- `exports/kadio-network-film-v4.mp4` : identique à la v3, mais le site est kadiocoiffure.com (voix et écrans), à la demande du client. Non publié.
- 30 déc. : publication demandée (FB Kadio Coiffure, IG, TikTok), bloquée : Postiz répond « No subscription found » (401). Légende prête dans `publication/calendrier-network.json`, mode now, CONTENU_IA=1.
- 30 déc. 05:57 UTC : **publié** (Postiz réactivé). FB https://www.facebook.com/reel/1124849520605627 · IG https://www.instagram.com/reel/Dhj9DSyCpZT/ · TikTok @kadiocoiffure.
- À savoir : les 8 publications du salon prévues du 27 au 29 déc. (UTC) sont en ERROR sur les 3 comptes (abonnement Postiz expiré). Non relancées, en attente de la décision du client.

## « Ce n'est pas de la magie » — aperçu visuel (30 déc. 2026)
- `exports/kadio-pas-de-la-magie-apercu.mp4` : 28 s, 1080x1920, un seul plan. Sources dans `montage/pas_de_la_magie/` (Blender bpy 5.3 : `sc.py`, `anim.py` ; assemblage `film.py` ; son `son.py`).
- Doublure IA (clip d6), cliente IA dans le miroir (clip d3), objets 3D, voix SIWIS (CC BY 4.0), musique Mixkit 168. Aperçu seulement, non publié : la version finale doit montrer le client et de vraies coiffures.

## Montage dégradé (30 déc. 2026)
- `montage/degrade/` → `exports/kadio-degrade-montage.mp4` (16 s, 1080x1920, 135 BPM, Mixkit 445 « 21 » dès 12,46 s). Deux clips réels du client, sans écriture ni voix, logo KADIO à la fin. Personne en arrière-plan floutée. Non publié.
- 30 déc. 19:29 UTC : **publié**. FB https://www.facebook.com/reel/2302702147314288 · IG https://www.instagram.com/reel/DhlZ-6DIZ1W/ · TikTok @kadiocoiffure (CONTENU_IA=0, images réelles).

## Montage nattes collées (30 déc. 2026)
- `montage/nattes/` → `exports/kadio-nattes-montage.mp4` (16,3 s, 1080x1920, 116 BPM, Mixkit 412 « OVO » dès 8,98 s). Travail en cours puis résultat avec perles ; sans écriture ni voix ; aucun visage visible (reflets du miroir recadrés). Clip 3 (720p) amélioré avec Real-ESRGAN.
- Couverture approuvée : `exports/kadio-nattes-couverture.jpg`, aussi placée dans les 7 dernières images de la vidéo (vignette Postiz : `couverture_ms` 16150). Non publié.
- **v2 dynamique** (demande du client : plus dynamique, montrer le travail) : `monte2.py` + `son2.py` → `exports/kadio-nattes-montage-v2.mp4` (13,6 s, 130 BPM, Mixkit 403 dès 13,86 s). 23 plans, 15 de travail puis 8 de résultat ; accélérés, zooms et rotations sur le temps. `couverture_ms` 13500. Non publié.
- **v3 calme** (le client a trouvé la v2 beaucoup trop dynamique : presque pas d'effets) : `calme.py` → `exports/kadio-nattes-montage-v3.mp4` (17,4 s, Mixkit 101 « Smooth Grooves »). 5 plans longs à vitesse réelle, fondus. `couverture_ms` 17330. Non publié. Préférence à retenir pour les prestations : plans longs, on voit le travail puis le résultat.
- **Version à utiliser, sans montage** (demande du client : « ne fais aucun montage », seulement ajuster et rendre net) : `net.py` + `sr.py` → `exports/kadio-nattes-net.mp4` (37,3 s). Trois clips complets bout à bout, stabilisés, couleurs corrigées, clip 3 en Real-ESRGAN, visages du miroir hors cadre, musique Mixkit 101. `couverture_ms` 37150. Non publié.
- **Version d'après le modèle du client** (`modele.py`, `net2.py`) : `exports/kadio-nattes-final.mp4` (14,8 s, Mixkit 293) et `kadio-nattes-sans-musique.mp4`. Remplace les versions précédentes. Non publié. `couverture_ms` 14000.
- **Format à suivre pour les prochaines prestations** : 2 plans longs, presque fixes, sur la coiffure finie ; coupe simple ; image nette ; logo KADIO ; couverture couleur avec la coiffure et son nom. Musique rap/urbaine (basse lourde, environ 99 ou 130 BPM), pas de « smooth ».
