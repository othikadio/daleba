"""Textes des 6 vidéos KadioCard « musique seule » (2 par style). Images : kcv_* = kcviral/img, kcs_* = kcserie/img.
Faits utilisés (seulement ceux de KadioCard) : carte dans le téléphone du client, QR au comptoir, aucune app à
télécharger, tampons / points, rappels, statistiques ; 1er mois clé en main dès 94 $, puis dès 15 $ / mois."""
PRIX = "1er mois clé en main dès 94 $<br>puis dès 15 $ / mois"

SPEC = {
    # ---- Showreel : « ce que fait KadioCard »
    "kc5": dict(style="sr", titre="Ce que fait KadioCard", notif="Ta carte de fidélité est prête.", pill="KadioCard, 2026",
                photo3="kcv_pov2", titre3="Ta carte.<br>Dans leur<br>téléphone.",
                bulles=["T'as encore ta carte ?", "Euh… je l'ai perdue.", "C'est quoi ton numéro déjà ?", "Elle est dans l'autre sac…", "On recommence à zéro ?"],
                fleche="Il y a plus simple.", hint="Une demande.", prompt="Crée ma carte de fidélité",
                nuage=["kcv_d2", "kcv_d3", "kcv_d4", "kcv_pov1", "kcv_satisfying", "kcv_d6", "kcv_d7", "kcv_d5"], cap6="Tes clients l'ont sur eux.",
                lhead="Avec KadioCard", liste=[("tel", "Dans le téléphone"), ("check", "Aucune app"), ("etoile", "Tampons"), ("carte", "Carte à points"), ("cloche", "Rappels"), ("stats", "Statistiques")],
                prix=PRIX),
    # ---- Showreel : « comment ça marche »
    "kc6": dict(style="sr", titre="Comment ça marche", notif="Nouveau tampon : 5 / 8 visites", pill="Comment ça marche",
                photo3="kcv_rush", titre3="Zéro papier.<br>Zéro app.",
                bulles=["Mes clients ne reviennent pas…", "Les cartes papier se perdent.", "Une app ? Personne ne la télécharge.", "Je fais comment ?"],
                fleche="Regarde.", hint="Pour ton commerce.", prompt="Installe KadioCard chez moi",
                nuage=["kcs_G", "kcv_d2", "kcs_I", "kcs_R", "kcv_unboxing2", "kcv_geant", "kcs_E", "kcv_d6"], cap6="Le client scanne. C'est tout.",
                lhead="En 6 étapes", liste=[("carte", "On crée ta carte"), ("qr", "Ton QR au comptoir"), ("check", "Le client scanne"), ("tel", "Carte dans son tél."), ("etoile", "Un tampon par visite"), ("cadeau", "Il revient")],
                prix=PRIX),
    # ---- Lecteur / paroles
    "kc7": dict(style="ly", titre="Dans leur téléphone", cartes=["kcv_pov1", "kcv_d4", "kcv_satisfying"], pochette="kcv_carte",
                paroles=["ta carte", "dans leur", "téléphone", "jamais perdue", "jamais oubliée", "toujours là", "à chaque visite"],
                gros=["Plus de carte", "qui se perd", "<em>au fond du sac</em>"], nb="kcv_d1",
                bulle="Oh ! Ma carte est déjà là.", plein=5, prix=PRIX),
    "kc8": dict(style="ly", titre="Huit visites", cartes=["kcv_d2", "kcs_I", "kcv_d7"], pochette="kcv_carte",
                paroles=["un scan", "un tampon", "deux, trois…", "huit visites", "un soin", "offert"],
                gros=["Chaque visite", "compte", "<em>pour de vrai</em>"], nb="kcv_d2",
                bulle="8ᵉ tampon : ton soin est offert !", plein=8, prix=PRIX),
    # ---- Assistant
    "kc9": dict(style="ai", titre="La bonne question", intro="Tout commence par une seule question", intro_g=[3, 4, 5],
                salut="Salut,", pret="prêt quand tu l'es.", question="Comment faire revenir mes clients ?",
                reponse="Une idée simple : une carte de fidélité directement dans leur téléphone.",
                grille=["kcv_d2", "kcv_satisfying", "kcv_pov1", "kcv_d4", "kcs_I", "kcv_d6"],
                points_titre="Comment ça marche", points=[("qr", "Le client scanne ton QR"), ("tel", "Sa carte s'ajoute au tél."), ("etoile", "Un tampon par visite"), ("check", "Aucune app à télécharger"), ("cloche", "Des rappels pour revenir")],
                prix=PRIX),
    "kc10": dict(style="ai", titre="Combien ça coûte", intro="Une question claire mérite une réponse claire", intro_g=[4, 5, 6],
                 salut="Bonjour,", pret="qu'est-ce qu'on regarde ?", question="Combien coûte KadioCard ?",
                 reponse="Un premier mois clé en main, puis un petit forfait chaque mois.",
                 grille=["kcv_geant", "kcv_unboxing2", "kcv_rush", "kcv_d5", "kcs_G", "kcv_d3"],
                 points_titre="Trois formules", points_sous="1er mois clé en main, puis par mois",
                 prix_cartes=[("94 $", "puis<br>15 $ / mois"), ("268 $", "puis<br>39 $ / mois"), ("458 $", "puis<br>79 $ / mois")],
                 prix="Tout est sur kadiocard.org"),
}
