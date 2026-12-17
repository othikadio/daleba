"""Couvertures (aperçu du fil TikTok / Instagram) : gros mots-clés lisibles, dans la zone sûre centrale.
usage : python3 couverture.py <nom>  -> couvertures/<nom>.jpg (1080x1920)"""
import json, os, sys, asyncio
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, "..", "montage", "premium", "fonts")
C = {
 "talk1": dict(fond="fond_talk1.jpg", a="#0f5c45", b="#e8b04a", serif="cormorant-garamond-latin-600-italic.woff2",
   l=[("s", "ENTRETIEN"), ("B", "LOCKS"), ("I", "dès 65 $ / mois")], pill="Places limitées"),
 "talk2": dict(fond="fond_talk2.jpg", a="#1f3cff", b="#ffffff", serif="bodoni-moda-latin-700-italic.woff2",
   l=[("s", "DOIS-JE"), ("I", "m'abonner"), ("B", "AVANT DE VENIR ?")], pill="La réponse en 5 s"),
}

PH = "../montage/premium/photos/"
C.update({
 "serv_stitch": dict(fond=PH + "s_stitch.jpg", a="#0e8fa3", b="#7ff0f7", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "NATTES"), ("B", "DESIGN"), ("I", "croisé")], pill="Dès 60 $"),
 "serv_locks": dict(fond=PH + "s_locks.jpg", a="#8a3b12", b="#f0a36b", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "ENTRETIEN"), ("B", "LOCKS"), ("I", "retwist + soin")], pill="65 $ / mois"),
 "serv_creative": dict(fond=PH + "s_creative.jpg", a="#c2185b", b="#ffa3c8", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "COUPE"), ("B", "CRÉATIVE"), ("I", "un cœur tracé")], pill="Sur rendez-vous"),
 "serv_design": dict(fond=PH + "s_design.jpg", a="#d4a017", b="#f7dc7c", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "TWISTS"), ("B", "& CONTOUR"), ("I", "lignes parfaites")], pill="Dès 55 $"),
 "doc_defri": dict(fond=PH + "d_boucles.jpg", a="#b3122a", b="#ffd9de", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "DÉFRISAGE"), ("B", "MISE EN PLIS"), ("I", "& boucles souples")], pill="Sur rendez-vous"),
 "serv_defri": dict(fond=PH + "d_fin.jpg", a="#a8864a", b="#e9cf9a", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "DÉFRISAGE"), ("B", "MISE EN PLIS"), ("I", "& boucles souples")], pill="Sur rendez-vous"),
 "serv_network": dict(fond=PH + "s_stitch.jpg", a="#B8922A", b="#f0d488", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "KADIO NETWORK"), ("B", "DISPONIBLE"), ("I", "Longueuil · St-Jérôme · Montréal")], pill="Réserve en 60 s"),
 "serv_lance": dict(fond=PH + "s_design.jpg", a="#B8922A", b="#f0d488", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "TWISTS SAMEDI ?"), ("B", "KADIO NETWORK"), ("I", "une seule appli pour réserver")], pill="Reçois l’avis de lancement"),
 "serv_codes": dict(fond=PH + "s_creative.jpg", a="#B8922A", b="#f0d488", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "5 MESSAGES, 0 RÉPONSE ?"), ("B", "KADIO NETWORK"), ("I", "la bonne personne, près de chez toi")], pill="4,6 ★ · 78 avis"),
 "barbvid": dict(fond="fond_barbvid.jpg", a="#ff7a1a", b="#ffb27a", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "LE DÉGRADÉ"), ("B", "EN 10 SECONDES"), ("I", "du zéro à la peau")], pill="Coupe 50 $"),
 "sv_locs": dict(fond="fond_sv_locs.jpg", a="#d2763a", b="#f0a36b", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "DÉPART DE"), ("B", "MICROLOCS"), ("I", "sur cheveux naturels")], pill="Kadio Coiffure · Longueuil"),
 "sv_tresses": dict(fond="fond_sv_tresses.jpg", a="#8e5cff", b="#c9b3ff", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "PRÉPARATION"), ("B", "POSE PERRUQUE"), ("I", "le avant, base plate")], pill="Kadio Coiffure · Longueuil"),
 "sv_micro": dict(fond="fond_sv_micro.jpg", a="#c9962e", b="#f3d48a", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "RÉPARATION DE"), ("B", "MICROLOCS"), ("I", "racine par racine")], pill="Sur rendez-vous"),
 "sv_nattes": dict(fond="fond_sv_nattes.jpg", a="#13b5a6", b="#8ff0e6", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "NATTES"), ("B", "COLLÉES"), ("I", "le processus, en détail")], pill="Dès 40 $"),
 "sv_design": dict(fond="fond_sv_design.jpg", a="#ff3d6e", b="#ffa3b8", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "NATTES COLLÉES"), ("B", "ZIGZAG"), ("I", "motif tracé à la main")], pill="Dès 60 $"),
 "sv_entretien": dict(fond="fond_sv_entretien.jpg", a="#3fae6a", b="#9be3b4", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "ENTRETIEN DE"), ("B", "MICROLOCS"), ("I", "racine par racine")], pill="Sur rendez-vous"),
 "sv_perruque": dict(fond="fond_sv_perruque.jpg", a="#c86bd6", b="#ecb8f3", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "POSE DE PERRUQUE"), ("B", "FINITION"), ("I", "coupe sur mesure")], pill="Kadio Coiffure · Longueuil"),
 "sv_barbier": dict(fond="fond_sv_barbier.jpg", a="#e0a43c", b="#f5d08c", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "COUPE BARBIER"), ("B", "FINITIONS"), ("I", "contour net")], pill="Coupe 50 $"),
 "sv_anc1": dict(fond="fond_sv_anc1.jpg", a="#d8b26a", b="#f3dca8", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "KADIO COIFFURE"), ("B", "FRENCH CURLS"), ("I", "boucles légères")], pill="Sur rendez-vous"),
"sv_anc2": dict(fond="fond_sv_anc2.jpg", a="#c2185b", b="#f48fb1", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "KNOTLESS"), ("B", "BOUCLÉES"), ("I", "boucles au bout")], pill="Sur rendez-vous"),
"sv_anc3": dict(fond="fond_sv_anc3.jpg", a="#2b8bff", b="#9cc8ff", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "BARREL TWISTS"), ("B", "SUR LOCKS"), ("I", "une par une")], pill="Sur rendez-vous"),
"sv_anc4": dict(fond="fond_sv_anc4.jpg", a="#13a89e", b="#8ff0e6", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "KADIO COIFFURE"), ("B", "FLAT TWISTS"), ("I", "torsadés à plat")], pill="Sur rendez-vous"),
"sv_anc5": dict(fond="fond_sv_anc5.jpg", a="#8e5cff", b="#c9b3ff", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "TRESSES"), ("B", "FULANI"), ("I", "+ contour barbier")], pill="Sur rendez-vous"),
"serv_fetes": dict(fond="fond_serv_fetes.jpg", a="#a3081c", b="#f2c230", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "PRÊTE POUR"), ("B", "LES FÊTES"), ("I", "tes cheveux sont prêts ?")], pill="Réserve ta place"),
"braids": dict(fond="fond_braids.jpg", a="#b8860b", b="#f2c46b", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "BOHO"), ("B", "BRAIDS"), ("I", "parts design & boucles")], pill="Sur rendez-vous"),
"repousse": dict(fond="fond_repousse.jpg", a="#b8860b", b="#f2c46b", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "REPOUSSES DE"), ("B", "PETITES LOCS"), ("I", "racine par racine")], pill="Sur rendez-vous"),
"argile": dict(fond="fond_argile.jpg", a="#b8860b", b="#f2c230", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "PLAQUES, PELLICULES ?"), ("B", "ARGILE"), ("I", "jaune sur la racine")], pill="Soin sur rendez-vous"),
"sv_anc6": dict(fond="fond_sv_anc6.jpg", a="#e0601f", b="#ffb48a", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "NATTES"), ("B", "DESIGN"), ("I", "tracé à la main")], pill="Dès 60 $"),
"sv_dos": dict(fond="fond_sv_dos.jpg", a="#4a8fe0", b="#a9cbf5", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "LOCKS"), ("B", "VUE DE DOS"), ("I", "séparations bien carrées")], pill="Club locks 65 $/mois"),
 "contrat": dict(fond=PH + "s_locks.jpg", a="#B8922A", b="#f0d488", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "PARTENAIRES"), ("B", "TON CONTRAT"), ("I", "expliqué point par point")], pill="Règles · paiement · niveaux"),
 "mur": dict(fond="fond_mur.jpg", a="#B8922A", b="#f0d488", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "« ÇA PAYE PAS »"), ("B", "LE MUR"), ("I", "prends ta vie en main")], pill="Kadio Network · partenaires"),
 "kadiotv": dict(fond="fond_kadiotv.jpg", a="#1a2cff", b="#c9d4ff", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "KADIO TV"), ("B", "NOS ŒUVRES"), ("I", "tresses · twists · coupes")], pill="Kadio Coiffure · Longueuil"),
 "k20h": dict(fond="fond_k20h.jpg", a="#ff2d55", b="#ffd0da", serif="cormorant-garamond-latin-600-italic.woff2", l=[("s", "FLASH SPÉCIAL"), ("B", "KADIO 20H"), ("I", "le journal de la coiffure")], pill="Météo capillaire incluse"),
 "kcard": dict(fond="fond_kcard_v2.jpg", a="#9E1B2C", b="#D6C7B2", serif="playfair-display-latin-500-italic.woff2", l=[("s", "CARTE D'AFFAIRES"), ("B", "KADIO CARD"), ("I", "qui ne se perd jamais")], pill="Rappels · fidélité · points", brand="KADIOCARD.ORG"),
 "kcard2": dict(fond="fond_kcard_v2.jpg", a="#9E1B2C", b="#D6C7B2", serif="playfair-display-latin-500-italic.woff2", l=[("s", "TA CARTE TRAVAILLE"), ("B", "KADIO CARD"), ("I", "pendant que tu dors")], pill="Rappels · fidélité · stats", brand="KADIOCARD.ORG"),
 "kcard_en": dict(fond="fond_kcard_v2.jpg", a="#9E1B2C", b="#D6C7B2", serif="playfair-display-latin-500-italic.woff2", l=[("s", "DIGITAL BUSINESS CARD"), ("B", "KADIO CARD"), ("I", "that never gets lost")], pill="Reminders · loyalty · points", brand="KADIOCARD.ORG"),
 "kcard2_en": dict(fond="fond_kcard_v2.jpg", a="#9E1B2C", b="#D6C7B2", serif="playfair-display-latin-500-italic.woff2", l=[("s", "YOUR CARD WORKS"), ("B", "KADIO CARD"), ("I", "while you sleep")], pill="Reminders · loyalty · stats", brand="KADIOCARD.ORG"),
 "kcep1": dict(fond="fond_kcep1.jpg", a="#9E1B2C", b="#D6C7B2", serif="playfair-display-latin-500-italic.woff2", l=[("s", "PARTIE 1"), ("B", "L'ENVELOPPE"), ("I", "interdite")], pill="Une série KadioCard", brand="KADIOCARD.ORG"),
 "serv_coupe": dict(fond=PH + "s_coupe.jpg", a="#13294b", b="#9cc2ff", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "COUPE"), ("B", "& BARBE"), ("I", "nette & dessinée")], pill="50 $ · 60 $"),
 "noel1": dict(fond=PH + "h_croises.jpg", a="#b8860b", b="#f2c46b", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "TON LOOK"), ("B", "DES FÊTES"), ("I", "réserve ta place")], pill="514 919-5970"),
 "merci": dict(fond=PH + "h_twists.jpg", a="#b8860b", b="#f2c46b", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "MERCI POUR"), ("B", "2026"), ("I", "joyeuses fêtes")], pill="On se retrouve en 2027"),
 "services": dict(fond=PH + "h_croises.jpg", a="#ff5a5f", b="#ffb3d1", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "KADIO COIFFURE"), ("B", "NOS SERVICES"), ("I", "tresses · locs · barbier")], pill="514 919-5970"),
    "lancement": dict(fond="../montage/lancement/img/f1.png", a="#9b2c50", b="#ffc9d4", serif="bodoni-moda-latin-700-italic.woff2", l=[("s", "KADIO NETWORK"), ("B", "LA COIFFURE"), ("I", "change au Québec")], pill="KADIO.CA", brand="RÉSEAU DE COIFFEUSES"),
})
n = sys.argv[1]; c = C[n]
lines = "".join(f'<div class="{k}"' + (f' style="font-size:{min(190, int(1550 / len(t)))}px;white-space:nowrap"' if k == "B" else f' style="font-size:{min(150, int(1650 / len(t)))}px;white-space:nowrap"' if k == "I" else "") + f'>{t}</div>' for k, t in c["l"])
html = f"""<html><head><meta charset="utf-8"><style>
@font-face {{ font-family: ID; src: url(file://{F}/InterDisplay-Black.otf); font-weight: 900; }}
@font-face {{ font-family: ID; src: url(file://{F}/InterDisplay-Bold.otf); font-weight: 700; }}
@font-face {{ font-family: SR; src: url(file://{F}/{c['serif']}); font-style: italic; }}
body {{ margin: 0; width: 1080px; height: 1920px; position: relative; overflow: hidden; font-family: ID; }}
.bg {{ position: absolute; inset: 0; background: url(file://{H}/{c['fond']}) center/cover; filter: brightness(.62) saturate(.9); }}
.sh {{ position: absolute; inset: 0; background: radial-gradient(80% 40% at 50% 66%, rgba(0,0,0,.55), rgba(0,0,0,0) 75%); }}
.box {{ position: absolute; left: 60px; right: 60px; top: 1260px; transform: translateY(-50%); text-align: center; color: #fff; }}
.s {{ font: 900 64px ID; letter-spacing: .28em; margin-bottom: 18px; text-shadow: 0 4px 24px rgba(0,0,0,.6); }}
.B {{ font: 900 190px/0.92 ID; letter-spacing: -.05em; text-shadow: 0 8px 40px rgba(0,0,0,.6); }}
.I {{ font: italic 700 150px/1.05 SR; color: {c['b']}; text-shadow: 0 6px 30px rgba(0,0,0,.7); }}
.pill {{ display: inline-block; margin-top: 46px; padding: 24px 50px; border-radius: 999px; background: {c['a']}; color: #fff; font: 900 50px ID; }}
.brand {{ margin-top: 30px; color: rgba(255,255,255,.9); font: 900 34px ID; letter-spacing: .3em; }}
</style></head><body><div class="bg"></div><div class="sh"></div>
<div class="box">{lines}<div class="pill">{c["pill"]}</div><div class="brand">{c.get("brand", "KADIO COIFFURE")}</div></div></body></html>"""
open(os.path.join(H, n + ".html"), "w").write(html)
import subprocess
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto(process.argv[1]);await p.waitForTimeout(600);await p.screenshot({path:process.argv[2],type:'jpeg',quality:92});await b.close();})();"
subprocess.run(["node", "-e", js, "file://" + os.path.join(H, n + ".html"), os.path.join(H, n + ".jpg")], check=True, env=dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"]).decode().strip()))
os.remove(os.path.join(H, n + ".html")); print("ok", n)
