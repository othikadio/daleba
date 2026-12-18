"""Série « noir & orange » o1..o10 : textes (voix off) + blocs d'animation.
Chaque bloc : t = type, l = lignes de voix qu'il couvre, + paramètres. Les clés (key) sont le début d'un mot dit.
Prix : montage/menu-kadio/videos.json."""
import json, os

FIN = "Nous, c'est Kadyo Coiffure, à Longueuil."
RES = "Réserve sur Kadyo Coiffure point com. Le numéro est juste là."

SPEC = {
 "o1": {"titre": "Le vrai prix de tes tresses", "lignes": [
    "On va parler du vrai prix de tes tresses.",
    "Pas le prix qu'on t'annonce. Le prix que tu paies vraiment.",
    "Chez Kadyo Coiffure, les mèches sont incluses. Le prix est affiché. Et il n'y a pas de surprise à la fin.",
    "Twists, knotless ou tresses longues : dès cinquante-cinq dollars.",
    "Et avec le Club Kadyo, tes knotless, c'est à partir de soixante-quinze dollars par mois.",
    "Bref : le prix que tu vois, c'est le prix que tu paies.",
    RES, FIN],
  "blocs": [
    {"t": "titre", "l": [0, 1], "lignes": [["LE VRAI PRIX", "w", 0], ["DE TES TRESSES.", "o", 0], ["LE PRIX ANNONCÉ", "g", 1], ["LE PRIX PAYÉ.", "o", 1, "paies"]], "barre": [2]},
    {"t": "pastilles", "l": [2], "titre": ["CHEZ KADIO", 2], "items": [["MÈCHES INCLUSES", 2, "meches"], ["PRIX AFFICHÉ", 2, "affiche"], ["ZÉRO SURPRISE", 2, "surprise"]]},
    {"t": "cartes", "l": [3], "items": [["ai_twists", "TWISTS", "MÈCHES INCLUSES", 3, "twists"], ["ai_abo-tresses", "KNOTLESS", "", 3, "knotless"], ["ai_crochet", "TRESSES", "LONGUES", 3, "tresses"]], "prix": ["DÈS 55 $", 3, "cinquante"]},
    {"t": "compteur", "l": [4], "n": 75, "suf": "$ / MOIS", "lab": "KNOTLESS SIGNATURE · CLUB KADIO", "titre": ["AVEC LE CLUB", 4], "key": [4, "soixante"]},
    {"t": "titre", "l": [5], "lignes": [["LE PRIX QUE", "w", 5], ["TU VOIS", "o", 5], ["=", "w", 5, "c"], ["LE PRIX QUE", "w", 5], ["TU PAIES.", "o", 5]]},
    {"t": "contact", "l": [6]}, {"t": "fin", "l": [7]}]},

 "o2": {"titre": "3 erreurs qui abîment tes locs", "lignes": [
    "Trois erreurs qui abîment tes locs. La troisième, tout le monde la fait.",
    "Un : faire ton retwist trop serré. Ça tire sur la racine.",
    "Deux : attendre trois mois avant ton entretien.",
    "Trois : laver tes locs… et ne pas bien les sécher.",
    "Résultat : des racines fragiles, et des locs qui s'affinent.",
    "Chez Kadyo Coiffure, on fait le retwist, la détox et la réparation.",
    "Avec le Club Kadyo, l'entretien de tes locs, c'est à partir de soixante-cinq dollars par mois.",
    "Tes locs restent propres et fortes, toute l'année.",
    RES, FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["3 ERREURS", "o", 0], ["QUI ABÎMENT", "w", 0], ["TES LOCS.", "w", 0]], "photo": "l3"},
    {"t": "liste", "l": [1, 2, 3], "mark": "x", "titre": ["À ÉVITER", 1], "items": [["01", "TROP SERRÉ", 1, "trop"], ["02", "ATTENDRE 3 MOIS", 2, "attendre"], ["03", "MAL SÉCHER", 3, "secher"]]},
    {"t": "question", "l": [4], "q": ["RÉSULTAT ?", 4], "vrai": [[["RACINES", "w"], ["FRAGILES.", "o"]], 4], "photo": "h_locks"},
    {"t": "blanc", "l": [5], "items": [["01 — RETWIST", "l3", 5, "retwist"], ["02 — DÉTOX", "ai_soins-locs", 5, "detox"], ["03 — RÉPARATION", "s_locks", 5, "reparation"]], "mot": ["SOINS.", 5, "reparation", True]},
    {"t": "compteur", "l": [6], "n": 65, "suf": "$ / MOIS", "lab": "ENTRETIEN DES LOCS · CLUB KADIO", "titre": ["CLUB KADIO", 6], "key": [6, "soixante"]},
    {"t": "bandeau", "l": [7], "mot": ["TOUTE L'ANNÉE.", 7], "photos": ["l3", "h_locks", "s_locks", "l1", "ai_entretien-locs", "l5", "ai_abo-locs"]},
    {"t": "contact", "l": [8]}, {"t": "fin", "l": [9]}]},

 "o3": {"titre": "Pourquoi ton dégradé ne tient pas", "lignes": [
    "Ton dégradé est parfait le jour même… et deux semaines après, plus rien.",
    "C'est normal : tes cheveux poussent d'environ un centimètre par mois.",
    "Et sur un dégradé, un centimètre, ça se voit tout de suite.",
    "Le secret ? Passer chez ton barbier régulièrement.",
    "Coupe et barbe : soixante dollars à la visite.",
    "Avec le Club Kadyo : à partir de dix-neuf dollars quatre-vingt-dix-neuf par mois.",
    "Ton dégradé reste propre, tout le mois.",
    RES, FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["TON DÉGRADÉ", "w", 0], ["PARFAIT.", "o", 0], ["2 SEMAINES APRÈS ?", "g", 0, "semaines"]], "barre": [1], "barre_key": [0, "rien"], "photo": "b7"},
    {"t": "compteur", "l": [1], "n": 1, "suf": "CM / MOIS", "lab": "POUSSE MOYENNE DES CHEVEUX", "titre": ["C'EST NORMAL", 1], "key": [1, "centimetre"]},
    {"t": "cartes", "l": [2], "items": [["b6", "1 CM", "ÇA SE VOIT.", 2, "degrade"]]},
    {"t": "question", "l": [3], "q": ["LE SECRET ?", 3], "vrai": [[["LE BARBIER,", "w"], ["RÉGULIÈREMENT.", "o"]], 3], "photo": "b2"},
    {"t": "prix", "l": [4, 5], "items": [["COUPE + BARBE · À LA VISITE", "60 $", "", 4, "soixante"], ["CLUB KADIO · PRIX DE DÉPART", "19,99 $", "/ MOIS", 5, "dix"]], "barre": True},
    {"t": "bandeau", "l": [6], "mot": ["TOUT LE MOIS.", 6], "photos": ["b7", "b2", "b6", "b4", "b8", "l2", "b11"]},
    {"t": "contact", "l": [7]}, {"t": "fin", "l": [8]}]},

 "o4": {"titre": "Le Club Kadio en 30 secondes", "lignes": [
    "Le Club Kadyo, en trente secondes. Chrono.",
    "Un : un lavage offert chaque semaine, selon ton forfait.",
    "Deux : zéro dollar de dépôt quand tu réserves.",
    "Trois : moins quinze pour cent sur les produits.",
    "Quatre : chaque dollar dépensé te donne un point.",
    "Et quatre cent cinquante points, c'est vingt dollars.",
    "Et chaque mois, un tirage : cent dollars en crédit salon.",
    "Trente secondes. Je t'avais dit.",
    "Abonne-toi sur Kadyo Coiffure point com.", FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["LE CLUB KADIO", "w", 0], ["EN 30 SECONDES.", "o", 0]], "chrono": True},
    {"t": "liste", "l": [1, 2, 3, 4], "mark": "ok", "chrono": True, "items": [["01", "LAVAGE OFFERT", 1, "lavage"], ["02", "0 $ DE DÉPÔT", 2, "zero"], ["03", "−15 % PRODUITS", 3, "moins"], ["04", "1 $ = 1 POINT", 4, "point"]]},
    {"t": "compteur", "l": [5], "n": 450, "suf": "POINTS = 20 $", "lab": "TES POINTS DEVIENNENT DES DOLLARS", "key": [5, "quatre"], "chrono": True},
    {"t": "bandeau", "l": [6], "mot": ["100 $ À GAGNER.", 6], "chrono": True},
    {"t": "titre", "l": [7], "lignes": [["30 SECONDES.", "o", 7], ["JE T'AVAIS DIT.", "w", 7]], "chrono_fin": True},
    {"t": "contact", "l": [8]}, {"t": "fin", "l": [9]}]},

 "o5": {"titre": "Une coiffeuse de confiance", "lignes": [
    "Tu cherches une coiffeuse… mais t'as peur de repartir déçue ?",
    "On connaît ça : le rendez-vous en retard, le prix qui change, et le résultat qui ressemble pas à la photo.",
    "Chez Kadyo Coiffure, tu vois nos vraies réalisations avant de réserver.",
    "Le prix est affiché, et les mèches sont incluses.",
    "Et tout ça, c'est fait ici, à Longueuil.",
    RES, FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["TU CHERCHES", "w", 0], ["UNE COIFFEUSE ?", "o", 0]], "photo": "d_boucles"},
    {"t": "pastilles", "l": [1], "mode": "x", "titre": ["ON CONNAÎT ÇA", 1], "items": [["EN RETARD", 1, "retard"], ["PRIX QUI CHANGE", 1, "prix"], ["PAS COMME LA PHOTO", 1, "resultat"]]},
    {"t": "cartes", "l": [2], "items": [["d_boucles", "VRAIES", "RÉALISATIONS", 2, "chez"], ["h_twists", "TWISTS", "", 2, "vraies"], ["d_brillance", "BRUSHING", "", 2, "reserver"]]},
    {"t": "pastilles", "l": [3], "titre": ["CHEZ KADIO", 3], "items": [["PRIX AFFICHÉ", 3, "affiche"], ["MÈCHES INCLUSES", 3, "meches"]]},
    {"t": "mosaique", "l": [4], "mot": ["ICI.", 4, "ici"]},
    {"t": "contact", "l": [5]}, {"t": "fin", "l": [6]}]},

 "o6": {"titre": "Les enfants bien coiffés pour l'école", "lignes": [
    "Les vacances finissent, et l'école recommence en janvier.",
    "Tu veux vraiment passer ton dimanche soir à coiffer les enfants ?",
    "Chez Kadyo Coiffure, on s'en occupe.",
    "Barbier enfant : à partir de onze dollars quatre-vingt-dix-neuf par mois. Twists enfant : trente-neuf dollars quatre-vingt-dix-neuf.",
    "Knotless enfant : quarante-quatre dollars quatre-vingt-dix-neuf par mois.",
    "Et dès deux forfaits dans la même famille : moins dix pour cent.",
    "Des enfants bien coiffés, toute l'année.",
    RES, FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["L'ÉCOLE", "w", 0], ["RECOMMENCE.", "o", 0]], "photo": "b10"},
    {"t": "question", "l": [1, 2], "q": ["DIMANCHE SOIR ?", 1], "faux": ["COIFFER LES ENFANTS", 1], "vrai": [[["ON S'EN", "w"], ["OCCUPE.", "o"]], 2], "photo": "b12"},
    {"t": "cartes", "l": [3, 4], "items": [["b10", "BARBIER", "ENFANT · 11,99 $", 3, "barbier"], ["ai_enfants", "TWISTS", "ENFANT · 39,99 $", 3, "twists"], ["ai_nattes-simple", "KNOTLESS", "ENFANT · 44,99 $", 4, "knotless"]], "prix": ["PAR MOIS · CLUB KADIO", 3, "barbier"]},
    {"t": "compteur", "l": [5], "n": 10, "pre": "−", "suf": "%", "lab": "DÈS 2 FORFAITS DANS LA MÊME FAMILLE", "titre": ["EN FAMILLE", 5], "key": [5, "moins"]},
    {"t": "bandeau", "l": [6], "mot": ["TOUTE L'ANNÉE.", 6], "photos": ["b10", "b12", "b11", "ai_enfants", "bt5", "b14", "ai_nattes-simple"]},
    {"t": "contact", "l": [7]}, {"t": "fin", "l": [8]}]},

 "o7": {"titre": "Ta coiffure payée par tes amies", "lignes": [
    "Et si ta prochaine coiffure était payée par tes amies ?",
    "Tu es membre du Club Kadyo ? Tu parraines une amie.",
    "Pour chaque tranche de cent dollars qu'elle dépense, tu reçois dix dollars.",
    "Trois amies… ça monte vite.",
    "Et chaque visite te donne un billet pour le tirage du mois : cent dollars en crédit salon.",
    "Ta coiffure est payée, et en plus, des récompenses.",
    RES, FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["ET SI TES AMIES", "w", 0], ["PAYAIENT", "o", 0], ["TA COIFFURE ?", "w", 0]], "bouton": False},
    {"t": "pastilles", "l": [1], "titre": ["PARRAINAGE", 1], "items": [["MEMBRE DU CLUB", 1, "membre"], ["TU PARRAINES", 1, "parraines"]]},
    {"t": "prix", "l": [2], "items": [["ELLE DÉPENSE", "100 $", "", 2, "cent"], ["TU REÇOIS", "10 $", "", 2, "recois"]], "barre": False},
    {"t": "mosaique", "l": [3], "mot": ["×3.", 3, "trois"], "photos": ["ai_twists", "d_boucles", "ai_abo-tresses", "d_brillance", "ai_crochet", "h_twists", "ai_perruques", "d_fin", "ai_tissages", "d_salon", "ai_soins-locs", "d_dessus"]},
    {"t": "compteur", "l": [4], "n": 100, "suf": "$", "lab": "TIRAGE DU MOIS · 1 VISITE = 1 BILLET", "titre": ["TIRAGE", 4], "key": [4, "cent"]},
    {"t": "titre", "l": [5], "lignes": [["TA COIFFURE", "w", 5], ["+ DES", "w", 5], ["RÉCOMPENSES.", "o", 5]]},
    {"t": "contact", "l": [6]}, {"t": "fin", "l": [7]}]},

 "o8": {"titre": "Une perruque qui ne se voit pas", "lignes": [
    "Une perruque, c'est beau… sauf quand ça se voit.",
    "Le secret, c'est la pose : la lace bien collée, et une ligne naturelle.",
    "Chez Kadyo Coiffure, la pose de perruque, c'est à partir de quatre-vingt-cinq dollars quatre-vingt-dix-neuf par mois.",
    "Avec des nattes en dessous : cent dix-neuf dollars quatre-vingt-dix-neuf.",
    "Résultat : personne ne voit la différence.",
    RES, FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["UNE PERRUQUE,", "w", 0], ["C'EST BEAU…", "o", 0], ["SAUF QUAND", "w", 0, "sauf"], ["ÇA SE VOIT.", "g", 0, "voit"]], "barre": [3]},
    {"t": "liste", "l": [1], "mark": "ok", "titre": ["LE SECRET", 1], "items": [["01", "LA POSE", 1, "pose"], ["02", "LA LACE", 1, "lace"], ["03", "LA LIGNE", 1, "ligne"]]},
    {"t": "compteur", "l": [2], "n": "85,99", "suf": "$ / MOIS", "lab": "POSE DE PERRUQUE · CLUB KADIO", "titre": ["CHEZ KADIO", 2], "key": [2, "quatre"]},
    {"t": "cartes", "l": [3], "items": [["ai_perruques", "POSE", "+ NATTES", 3, "nattes"]], "prix": ["119,99 $ / MOIS", 3, "cent"]},
    {"t": "question", "l": [4], "q": ["RÉSULTAT ?", 4], "vrai": [[["PERSONNE", "w"], ["NE VOIT RIEN.", "o"]], 4], "photo": "ai_tissages", "minuteur": False},
    {"t": "contact", "l": [5]}, {"t": "fin", "l": [6]}]},

 "o9": {"titre": "Prix étudiants : ta coupe à 20 $", "lignes": [
    "T'as entre douze et dix-sept ans ? Écoute bien.",
    "Ta coupe chez Kadyo Coiffure : vingt dollars.",
    "Les contours : dix dollars.",
    "Nattes ou barrels avec contours : soixante dollars.",
    "Montre ça à tes parents. Ils vont dire oui.",
    "Réserve au cinq un quatre, neuf un neuf, cinquante-neuf soixante-dix.", FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["12 À 17 ANS ?", "o", 0], ["ÉCOUTE BIEN.", "w", 0]], "photo": "b1"},
    {"t": "compteur", "l": [1], "n": 20, "suf": "$", "lab": "COUPE · PRIX ÉTUDIANT", "titre": ["TA COUPE", 1], "key": [1, "vingt"]},
    {"t": "cartes", "l": [2, 3], "items": [["b13", "CONTOURS", "10 $", 2, "contours"], ["h_nattes", "NATTES", "+ CONTOURS · 60 $", 3, "nattes"], ["bt1", "BARRELS", "+ CONTOURS · 60 $", 3, "barrels"]]},
    {"t": "question", "l": [4], "q": ["MONTRE ÇA", 4], "vrai": [[["À TES", "w"], ["PARENTS.", "o"]], 4], "photo": "b1", "minuteur": [4, "oui", "ILS DISENT OUI."]},
    {"t": "contact", "l": [5], "num_key": [5, "cinq"]}, {"t": "fin", "l": [6]}]},

 "o10": {"titre": "Bienvenue chez Kadio Coiffure", "lignes": [
    "Je vais te montrer un endroit, à Longueuil. Regarde.",
    "Ici, il y a des néons, des plantes, et un canapé orange.",
    "Il y a le barbier, les tresses, et l'entretien des locs.",
    "Et surtout, il y a toi, qui repars avec la coiffure que tu voulais.",
    "C'est au six cent quinze, rue Antoinette-Robidoux.",
    "Passe nous voir, ou réserve en ligne.", FIN],
  "blocs": [
    {"t": "titre", "l": [0], "lignes": [["UN ENDROIT", "w", 0], ["À LONGUEUIL.", "o", 0]], "bouton": "regarde"},
    {"t": "cartes", "l": [1], "items": [["neon_a", "LES NÉONS", "", 1, "ici"], ["lounge", "LES PLANTES", "", 1, "plantes"], ["neon_wide", "LE CANAPÉ", "ORANGE", 1, "canape"]]},
    {"t": "blanc", "l": [2], "items": [["01 — BARBIER", "b4", 2, "barbier"], ["02 — TRESSES", "h_croises", 2, "tresses"], ["03 — LOCS", "l3", 2, "locs"]], "mot": ["TOUT.", 2, "locs", True]},
    {"t": "mosaique", "l": [3], "mot": ["TOI.", 3, "toi"]},
    {"t": "titre", "l": [4], "lignes": [["615", "o", 4], ["ANTOINETTE-", "w", 4], ["ROBIDOUX", "w", 4]], "photo": "porte"},
    {"t": "contact", "l": [5]}, {"t": "fin", "l": [6]}]},
}

PAROLE = [("locs", "lok"), ("Locs", "Lok"), ("la lace", "la lèsse")]


def ecrire():
    H = os.path.dirname(os.path.abspath(__file__))
    S = json.load(open(os.path.join(H, "scripts.json")))
    for k, v in SPEC.items(): S[k] = {"titre": v["titre"], "lignes": [[t, ""] for t in v["lignes"]]}
    json.dump(S, open(os.path.join(H, "scripts.json"), "w"), ensure_ascii=False, indent=1)
    J = []
    for k, v in SPEC.items():
        for i, t in enumerate(v["lignes"]):
            for a, b in PAROLE: t = t.replace(a, b)
            J.append(dict(text=t, out=os.path.join(H, "vo", f"{k}_{i}_s7.wav"), ref="/home/user/daleba/video-agent/montage/lancement/vo/ref_siwis_real.wav", seed=7, ex=.55, cfg=.4, temp=.8))
    json.dump(J, open(os.path.join(H, "vo", "jobs_serie.json"), "w"), ensure_ascii=False, indent=0)
    print(len(J), "voix")


if __name__ == "__main__": ecrire()
