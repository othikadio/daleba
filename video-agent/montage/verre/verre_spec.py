"""Série « interface lumineuse » ve1–ve6 (Kadio Coiffure). Prix : grille du salon / Club Kadio."""
BTN = {"k": "button", "beats": 5, "txt": "Réserver", "sub": "kadiocoiffure.com"}
LOGO = {"k": "logo", "beats": 5}
SPEC = {
 "ve1": {"titre": "Ton dégradé", "scenes": [
   {"k": "titre", "beats": 3, "txt": "TON DÉGRADÉ.", "or": [1], "lab": "Kadio Coiffure · Barbier"},
   {"k": "clip", "beats": 8, "src": "fade", "chip": "DÉGRADÉ · CONTOURS"},
   {"k": "dash", "beats": 7, "titre": "Repousse des cheveux", "valeur": "≈ 1 cm / mois", "bars": [["S1", 1], ["S2", 2], ["S3", 3], ["S4", 4]], "hi": 3, "hi_lab": "RETOUCHE"},
   {"k": "pills", "beats": 11, "items": [{"ic": "ciseaux", "val": 19.99, "dec": 2, "suf": " $", "lab": "Club barbier · par mois", "w": 440},
     {"ic": "check", "txt": "Coupe"}, {"ic": "check", "txt": "Barbe"}], "total": "Toujours net."},
   {"k": "duo", "beats": 5, "titre": "Des contours nets.", "items": [{"src": "b4"}, {"src": "b6"}]},
   BTN, LOGO]},
 "ve2": {"titre": "Knotless", "scenes": [
   {"k": "clip", "beats": 10, "src": "knot_tl", "chip": "EN DIRECT DU SALON", "titre": "KNOTLESS"},
   {"k": "pills", "beats": 11, "items": [{"ic": "tresse", "val": 75, "suf": " $", "lab": "Club Kadio · par mois", "w": 420},
     {"ic": "check", "txt": "Mèches"}, {"ic": "check", "txt": "Prix fixe"}], "total": "0 $ de dépôt", "total_sub": "Et en plus", "big": False},
   {"k": "tile", "beats": 6, "ic": "check", "lab": "Réservé."},
   {"k": "clip", "beats": 8, "src": "knot2", "chip": "SANS NŒUD À LA RACINE"},
   BTN, LOGO]},
 "ve3": {"titre": "Le Club Kadio", "scenes": [
   {"k": "titre", "beats": 3, "txt": "LE CLUB KADIO.", "or": [2], "lab": "Ce que tu débloques"},
   {"k": "panel", "beats": 8, "titre": "Avantages", "rows": [["goutte", "Lavage (selon forfait)"], ["check", "0 $ de dépôt"], ["etoile", "−15 % produits"], ["cadeau", "Tirage 100 $ / mois"]]},
   {"k": "pills", "beats": 11, "items": [{"ic": "etoile", "val": 450, "suf": " pts", "lab": "1 $ = 1 point", "w": 440},
     {"ic": "cadeau", "txt": "20 $", "lab": "en crédit salon"}], "total": "450 pts = 20 $", "total_sub": "Tes points deviennent", "big": False},
   {"k": "tile", "beats": 6, "ic": "ouvert", "lab": "Membre."},
   {"k": "duo", "beats": 5, "titre": "Ton salon.", "items": [{"src": "lounge"}, {"src": "neon_a"}]},
   dict(BTN, txt="Rejoindre le Club"), LOGO]},
 "ve4": {"titre": "Prix étudiants", "scenes": [
   {"k": "titre", "beats": 3, "txt": "12 À 17 ANS ?", "or": [0, 1, 2], "lab": "Prix étudiants"},
   {"k": "dash", "beats": 7, "titre": "Prix étudiants", "valeur": "Dès 10 $", "bars": [["Contours", 10], ["Coupe", 20], ["Nattes", 60]], "unit": " $", "hi": 1, "hi_lab": "TA COUPE"},
   {"k": "clip", "beats": 8, "src": "fade", "chip": "COUPE · 20 $"},
   {"k": "pills", "beats": 11, "items": [{"ic": "ciseaux", "val": 20, "suf": " $", "lab": "Ta coupe", "w": 400},
     {"ic": "check", "txt": "10 $", "lab": "Contours"}, {"ic": "tresse", "txt": "60 $", "lab": "Nattes + contours"}], "total": "Montre ça à tes parents.", "big": False},
   BTN, LOGO]},
 "ve5": {"titre": "Les enfants", "scenes": [
   {"k": "titre", "beats": 3, "txt": "L'ÉCOLE RECOMMENCE.", "or": [1], "lab": "Club Kadio · enfants", "size": 120},
   {"k": "duo", "beats": 6, "titre": "Bien coiffés.", "items": [{"src": "b10"}, {"src": "ai_enfants"}]},
   {"k": "pills", "beats": 12, "items": [{"ic": "enfant", "val": 11.99, "dec": 2, "suf": " $", "lab": "Barbier enfant · par mois", "w": 440},
     {"ic": "tresse", "val": 39.99, "dec": 2, "suf": " $", "lab": "Twists", "size": 48}, {"ic": "tresse", "val": 44.99, "dec": 2, "suf": " $", "lab": "Knotless", "size": 48}],
    "total": "−10 %", "total_sub": "Dès 2 forfaits dans la famille"},
   {"k": "duo", "beats": 5, "items": [{"src": "b12"}, {"src": "b14"}], "titre": "Prêts pour lundi."},
   BTN, LOGO]},
 "ve6": {"titre": "Tes locs", "scenes": [
   {"k": "titre", "beats": 3, "txt": "TES LOCS.", "or": [1], "lab": "Entretien · Kadio Coiffure"},
   {"k": "duo", "beats": 5, "titre": "Retwist.", "items": [{"src": "l1"}, {"src": "l5"}]},
   {"k": "panel", "beats": 7, "titre": "Entretien", "rows": [["tresse", "Retwist"], ["goutte", "Détox"], ["check", "Réparation"], ["etoile", "Soins"]]},
   {"k": "pills", "beats": 11, "items": [{"ic": "tresse", "val": 65, "suf": " $", "lab": "Club Kadio · par mois", "w": 420},
     {"ic": "check", "txt": "Propres"}, {"ic": "check", "txt": "Fortes"}], "total": "Toute l'année.", "big": False},
   {"k": "clip", "beats": 5, "src": "l3", "photo": True, "chip": "LOCS · KADIO COIFFURE"},
   BTN, LOGO]},
}

SPEC.update({
 "ve7": {"titre": "Une perruque invisible", "scenes": [
   {"k": "titre", "beats": 3, "txt": "UNE PERRUQUE INVISIBLE.", "or": [2], "lab": "Pose de perruque", "size": 120},
   {"k": "panel", "beats": 6, "titre": "Le secret", "rows": [["check", "La pose"], ["goutte", "La lace bien collée"], ["etoile", "Une ligne naturelle"]]},
   {"k": "pills", "beats": 11, "items": [{"ic": "etoile", "val": 85.99, "dec": 2, "suf": " $", "lab": "Pose · Club Kadio / mois", "w": 440},
     {"ic": "tresse", "txt": "119,99 $", "lab": "avec nattes", "size": 46}], "total": "Personne ne voit.", "big": False},
   {"k": "duo", "beats": 5, "titre": "Naturelle.", "items": [{"src": "ai_perruques"}, {"src": "ai_tissages"}]},
   BTN, LOGO]},
 "ve8": {"titre": "Tes amies paient", "scenes": [
   {"k": "titre", "beats": 3, "txt": "TES AMIES PAIENT TA COIFFURE.", "or": [1, 2], "lab": "Parrainage · Club Kadio", "size": 112},
   {"k": "pills", "beats": 11, "items": [{"ic": "cadeau", "val": 10, "suf": " $", "lab": "pour toi, par tranche de 100 $", "w": 400},
     {"ic": "enfant", "txt": "Amie 1"}, {"ic": "enfant", "txt": "Amie 2"}], "total": "Ça monte vite.", "big": False},
   {"k": "tile", "beats": 6, "ic": "cadeau", "lab": "Tirage 100 $ / mois"},
   {"k": "duo", "beats": 5, "titre": "Entre amies.", "items": [{"src": "d_boucles"}, {"src": "ai_twists"}]},
   dict(BTN, txt="Rejoindre le Club"), LOGO]},
 "ve9": {"titre": "Bienvenue chez Kadio", "scenes": [
   {"k": "titre", "beats": 3, "txt": "UN ENDROIT À LONGUEUIL.", "or": [2, 3], "lab": "Kadio Coiffure", "size": 120},
   {"k": "duo", "beats": 5, "titre": "Les néons.", "items": [{"src": "neon_a"}, {"src": "lounge"}]},
   {"k": "clip", "beats": 6, "src": "neon_wide", "photo": True, "chip": "615 ANTOINETTE-ROBIDOUX"},
   {"k": "panel", "beats": 7, "titre": "Ici", "rows": [["ciseaux", "Barbier"], ["tresse", "Tresses & twists"], ["goutte", "Locs"], ["etoile", "Perruques"]]},
   {"k": "tile", "beats": 6, "ic": "check", "lab": "Bienvenue."},
   dict(BTN, txt="Passe nous voir"), LOGO]},
 "ve10": {"titre": "Twists et tresses", "scenes": [
   {"k": "clip", "beats": 8, "src": "knot2", "titre": "TWISTS & TRESSES", "chip": "KADIO COIFFURE"},
   {"k": "pills", "beats": 11, "items": [{"ic": "tresse", "val": 55, "pre": "dès ", "suf": " $", "lab": "Twists · knotless · longues", "w": 460, "size": 60},
     {"ic": "check", "txt": "Mèches", "lab": "incluses"}, {"ic": "check", "txt": "Prix", "lab": "affiché"}], "total": "Zéro surprise.", "big": False},
   {"k": "duo", "beats": 5, "titre": "Le résultat.", "items": [{"src": "bt1"}, {"src": "bt5"}]},
   {"k": "tile", "beats": 6, "ic": "check", "lab": "Réservé."},
   BTN, LOGO]},
})
