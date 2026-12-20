"""10 vidéos KadioCard (kadiocard.org) en 5 styles. Faits : scan du code QR au comptoir, le client entre son nom,
la carte s'ajoute dans son téléphone sans application ; tampon à chaque visite (8ᵉ soin offert, règles fixées par le commerçant)
ou carte à points ; offre Pro : rappel pour reprendre rendez-vous si le client l'a accepté ; espace commerçant (scans, cartes
ajoutées, visites, prochain rappel) ; 1er mois clé en main 94 / 268 / 458 $, puis 15 / 39 / 79 $ par mois.
« Kadyo Card » = orthographe phonétique pour la voix."""
BRAND = {"n1": "Kadio", "n2": "Card", "sub": "kadiocard.org", "pref": "une seule carte peut", "pill": "CARD", "ic": "qr",
         "m1": "c'est", "m2": "simple", "e1": "crée", "e2": "ta carte", "e3": "kadiocard.org",
         "end": ["Kadio", "CARD", "kadiocard.org", "1er mois clé en main dès 94 $", "Puis dès 15 $ / mois"]}
# --- style violet (voix off + typo cinétique) ---
V = {
 "kc1": dict(BRAND, titre="Ta carte ne finit plus à la poubelle", photos=["kc_d1", "kc_d6", "kc_d7"],
   list=["scan du code", "son nom", "dans son téléphone", "aucune app", "appel en 1 geste"],
   hook=("à la", "poubelle ?"), fix="vivre dans leur téléphone", kin="zéro carte perdue", big_s="ne se perd", big="jamais",
   l=["T'as déjà donné ta carte d'affaires, pour la retrouver à la poubelle ?", "Voici Kadyo Card.",
      "Ton client scanne le code, et entre son nom.", "Ta carte s'ajoute dans son téléphone, sans application.",
      "Appeler, écrire, venir te voir : en un seul geste.", "Kadyo Card ne se perd jamais.", "C'est simple.",
      "Crée ta carte sur Kadyo Card point org."]),
 "kc2": dict(BRAND, titre="Fais revenir tes clients", photos=["kc_d4", "kc_d3", "kc_d2"],
   list=["1 visite = 1 tampon", "8ᵉ visite offerte", "tes règles", "carte à points", "rappel (offre Pro)"],
   hook=("qui ne", "reviennent pas ?"), fix="les faire revenir", kin="clients fidèles", big_s="les fait", big="revenir",
   l=["T'as déjà eu des clients qui ne reviennent jamais ?", "Voici Kadyo Card.",
      "Un tampon à chaque visite.", "Au huitième, le soin est offert. C'est toi qui fixes les règles.",
      "Ou une carte à points, pour cumuler des récompenses.", "Et avec l'offre Pro, un rappel pour revenir, s'il l'accepte.",
      "C'est simple.", "Crée ta carte sur Kadyo Card point org."]),
}
# --- style éditorial (moteur serie_network/edito.py, sid k3 / k4) ---
E = {
 "k3": {"titre": "KadioCard en 30 secondes", "lignes": [
   ["Une carte d'affaires en papier… ça se perd. Ça se jette.", "kc_papier"],
   ["Avec Kadyo Card, ton client scanne le code sur ton comptoir.", "kc_scan"],
   ["Il entre son nom… et ta carte s'ajoute dans son téléphone.", "kc_tel"],
   ["Aucune application à installer.", "kc_noapp"],
   ["À chaque visite, un tampon. Au huitième, le soin est offert.", "kc_tampons"],
   ["Kadyo Card. La carte qui ne se perd jamais.", "kc_fin"]]},
 "k4": {"titre": "Ton espace KadioCard", "lignes": [
   ["Et toi, commerçant, tu vois tout.", "kc_toi"],
   ["Les scans, les cartes ajoutées, les visites… et le prochain rappel.", "kc_dash"],
   ["Avec l'offre Pro, tes clients reçoivent un rappel pour revenir, s'ils l'ont accepté.", "kc_rappel"],
   ["Premier mois clé en main : dès quatre-vingt-quatorze dollars.", "kc_94"],
   ["Puis dès quinze dollars par mois.", "kc_15"],
   ["Crée ta carte sur Kadyo Card point org.", "kc_cta"]]},
}
