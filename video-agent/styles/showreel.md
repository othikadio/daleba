# Style « Showreel » (musique seule)

D'après une vidéo de référence envoyée par Kadio (déc. 2026). Création originale : aucune marque, interface ni personne de la référence.

- Musique m130 démarrée à 15,68 s (123 BPM, un temps = 0,488 s) ; toutes les scènes changent sur un temps, avec un « whoosh » juste avant.
- Scènes (≈ 20,5 s) : icône d'app + notification → pastille vert-citron qui s'allonge → photo plein écran + icônes colorées qui volent + gros titre
  → bulles de discussion (le problème) → flèche néon rose qui se dessine + phrase → boîte de saisie qui tape la demande, bouton envoyer
  → nuage de photos qui tourne en 3D → liste qui défile avec mise au point → nom sur fond noir tramé, site, prix réels.
- Moteur : `montage/kcstyles/kcstyles.py` `showreel(spec)`, textes dans `montage/kcstyles/kc_spec.py`, `premium/build.py kx_<id>`.
- Rendu : `premium/rendre.sh kx_<id> <couverture.jpg>`.
