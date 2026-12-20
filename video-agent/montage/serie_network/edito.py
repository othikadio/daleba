"""Série KADIO Network — style éditorial (validé sur le lancement) :
papier clair / bordeaux, découpes N&B, un seul accent rouge, typo cinétique synchronisée mot à mot.
build(sid, spec, durs, mots) -> (css, body, js, VO, T)
Le texte affiché vient du script (orthographe juste) ; seuls les temps viennent de la transcription.
"""
import os, random, re, sys, difflib, unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lancement", "ref_style"))
from editorial import CSS as BASE_CSS, _n  # noqa: E402
from visuels import P  # icônes au trait (viewBox 24)

RED, INK, PAP = "#e1262d", "#231a1e", "#f1ece6"

CSS = BASE_CSS + """
.ico .dr { stroke-dasharray: 1; stroke-dashoffset: 1; }
.num { position: absolute; left: 0; right: 0; text-align: center; overflow: hidden; }
.num b { display: inline-block; font: 900 360px/1 ID; letter-spacing: -.06em; color: #e1262d; }
.hd small { width: 330px !important; }
.kp .w { display: inline-block; }
.it { position: absolute; text-align: center; }
.it .lb { margin-top: 22px; font: 600 24px IS; letter-spacing: .14em; text-transform: uppercase; white-space: nowrap; }
"""

# ---------- texte : remplacements d'affichage (chiffres, marque) ----------
REPL = [("kadyo card point org", "kadiocard.org"), ("kadyo card", "KadioCard"), ("quatre-vingt-quatorze dollars", "94 $"), ("quinze dollars", "15 $"), ("huitième", "8ᵉ"), ("kadyo coiffure point com", "kadiocoiffure.com"), ("cinq un quatre, neuf un neuf, cinquante-neuf soixante-dix", "514 919-5970"), ("zéro dollar", "0 $"), ("moins vingt", "−20°"), ("vingt-cinq", "25 $"), ("moitié-moitié", "50 / 50"), ("quatre-vingts par jour", "80 $ / jour"), ("vingt-quatre heures", "24 h"),
        ("quarante-huit heures", "48 h"), ("quatre modules", "4 modules"),
        ("quatre absences", "4 absences"), ("trente jours", "30 jours"), ("sept jours", "7 jours"), ("q r", "QR"), ("kadyo", "Kadio")]
REPL = [([_n(x) for x in a.split()], b) for a, b in REPL]
BB = {"de", "a", "avec", "pour", "et", "ou", "dans", "sur", "selon", "avant", "apres", "chez", "jusqua", "qui", "sans", "mais", "puis", "au", "du", "sinon", "si", "jusque"}
STOP = BB | {"la", "le", "les", "un", "une", "son", "sa", "ses", "ton", "ta", "tes", "votre", "vos", "des", "en", "il", "elle", "on", "tu", "ce", "cest", "lheure", "ne", "pas", "l", "d"}
KEEP = {"KadioCard", "Coiffure", "Kadio", "Network", "Club", "Longueuil", "Élite", "Ambassadeur", "QR"}


def _k(s):
    n = _n(s)
    return "kadio" if n in ("kadyo", "cadio", "kadio", "cadyo") else n


def tokens(text, words):
    """Mots du script avec leur instant (aligné sur la transcription, interpolé si besoin)."""
    tk = text.replace("…", "… ").split()
    a, b = [_k(t) for t in tk], [_k(w[0]) for w in words]
    tm = [None] * len(tk)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for j in range(blk.size): tm[blk.a + j] = words[blk.b + j][1]
    end = words[-1][2] if words else 1.0
    known = [(-1, 0.0)] + [(i, t) for i, t in enumerate(tm) if t is not None] + [(len(tk), end)]
    for (i0, t0), (i1, t1) in zip(known, known[1:]):
        for i in range(i0 + 1, i1): tm[i] = round(t0 + (t1 - t0) * (i - i0) / (i1 - i0), 2)
    # remplacements d'affichage
    out, i = [], 0
    while i < len(tk):
        for pat, rep in REPL:
            if [_n(x) for x in tk[i:i + len(pat)]] == pat:
                tail = re.sub(r"^.*?([,.…:;!?]*)$", r"\1", tk[i + len(pat) - 1])
                out.append([rep + tail, tm[i]]); i += len(pat); break
        else:
            out.append([tk[i], tm[i]]); i += 1
    out = nums(out)
    res = []
    for t in out:  # rattacher la ponctuation isolée (« ? », « : ») au mot précédent
        if not (_n(t[0]) or re.search(r"\d|−|%|\$", t[0])):
            if res: res[-1][0] += ("" if t[0] in ",." else " ") + t[0]
        else: res.append(t)
    return res or out


NW = {"zero": 0, "un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10, "onze": 11,
      "douze": 12, "treize": 13, "quatorze": 14, "quinze": 15, "seize": 16, "vingt": 20, "vingts": 20, "trente": 30, "quarante": 40,
      "cinquante": 50, "soixante": 60, "cent": 100, "cents": 100}


def _pieces(w):
    s = unicodedata.normalize("NFD", w.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[,.…:;!?]+$", "", s); ps = s.split("-")
    return ps if ps and all(p in NW for p in ps) else None


def _val(ps):
    cur, prev = 0, None
    for p in ps:
        if p in ("cent", "cents"): cur = (cur or 1) * 100
        elif p in ("vingt", "vingts") and prev == "quatre": cur += 76
        else: cur += NW[p]
        prev = p
    return cur


def nums(out):
    """Nombres dits en toutes lettres -> chiffres à l'écran (prix, pourcentages, âges)."""
    res, i = [], 0
    pu = lambda w: re.sub(r"^.*?([,.…:;!?]*)$", r"\1", w)
    while i < len(out):
        j, ps = i, []
        while j < len(out) and _pieces(out[j][0]) and not (j > i and pu(out[j - 1][0])):
            ps += _pieces(out[j][0]); j += 1
        if j == i: res.append(out[i]); i += 1; continue
        v = _val(ps); nx = _n(out[j][0]) if j < len(out) else ""; last = out[j - 1][0]
        if nx in ("dollars", "dollar") and not pu(last):
            k, cs = j + 1, []
            while k < len(out) and _pieces(out[k][0]) and not (k > j + 1 and pu(out[k - 1][0])): cs += _pieces(out[k][0]); k += 1
            if cs and _val(cs) < 100 and not pu(out[j][0]):
                txt, tail, j2 = f"{v},{_val(cs):02d} $", pu(out[k - 1][0]), k
            else: txt, tail, j2 = f"{v} $", pu(out[j][0]), j + 1
        elif nx == "pour" and j + 1 < len(out) and _n(out[j + 1][0]) == "cent":
            txt, tail, j2 = f"{v} %", pu(out[j + 1][0]), j + 2
        elif v >= 10 or nx in ("ans", "forfaits", "points", "jours", "heures"):
            txt, tail, j2 = str(v), pu(last), j
        else:
            res.extend(out[i:j]); i = j; continue
        if res and _n(res[-1][0]) == "moins" and not pu(res[-1][0]) and not (len(res) > 1 and _n(res[-2][0]) == "au"):
            t0 = res.pop()[1]; txt = "−" + txt
        else: t0 = out[i][1]
        res.append([txt + tail, t0]); i = j2
    return res


def chunks(tk):
    ch, cur = [], []
    for i, (w, t) in enumerate(tk):
        cur.append((w, t)); nxt = _n(tk[i + 1][0]) if i + 1 < len(tk) else None
        if re.search(r"[,.…:;!?]$", w) or len(cur) >= 4 or (len(cur) >= 2 and nxt in BB) or nxt is None:
            ch.append(cur); cur = []
    if cur: ch.append(cur)
    res = []  # fusionner les morceaux trop courts ou d'un seul mot-outil
    for c in ch:
        if res and (len(res[-1]) == 1 and _n(res[-1][0][0]) in STOP):
            res[-1] = res[-1] + c
        else: res.append(c)
    WEAK = {"le", "la", "les", "un", "une", "ton", "ta", "tes", "son", "sa", "ses", "votre", "vos", "de", "du", "des", "au", "aux", "se", "te", "ce", "et", "ou", "a", "detre", "etre", "est", "sont", "meme", "il", "ils", "elle", "tu", "vous", "qui", "que", "ny", "yen"}
    for k in range(len(res) - 1):
        while len(res[k]) > 1 and _n(res[k][-1][0]) in WEAK and not re.search(r"[,.…:;!?]$", res[k][-1][0]):
            res[k + 1].insert(0, res[k].pop())
    res = [c for c in res if c]
    out = []
    for c in res:
        if out and c[0][1] - out[-1][0][1] < .42 and len(out[-1]) + len(c) <= 5: out[-1] = out[-1] + c
        else: out.append(c)
    return out


def clean(s):
    return re.sub(r"[,.…:;!]+$", "", s.strip()).strip()


def split_big(c):
    nb = 1
    if len(c) >= 2 and _n(c[-1][0]) in STOP: nb = 2
    small = " ".join(w for w, _ in c[:-nb]); big = " ".join(w for w, _ in c[-nb:])
    return clean(small), clean(big), c[0][1], c[-nb][1]


def low(s, first):
    if not first or not s: return s
    w = s.split()[0]
    return s if w in KEEP or w.isupper() else s[0].lower() + s[1:]


# ---------- scènes par clé visuelle ----------
def ph(img, bg, shape="dot", lab=""): return dict(t="photo", img=img, bg=bg, shape=shape, lab=lab)
def icn(ic, bg, lab="", x=False): return dict(t="icon", ic=ic, bg=bg, lab=lab, x=x)
def num(n, bg, lab="", ic=None): return dict(t="num", n=n, bg=bg, lab=lab, ic=ic)
def mul(items, bg, lab="", ring=False): return dict(t="multi", items=items, bg=bg, lab=lab, ring=ring)
def tel(scr, bg, lab=""): return dict(t="phone", scr=scr, bg=bg, lab=lab)
def card(img, bg, lab=""): return dict(t="card", img=img, bg=bg, lab=lab)


KEYS = {
    "hiver": ph("d3", "−20°", "dot", "Longueuil, QC — temp. ext. −20 °C"),
    "trajet": ph("d2", "EN ROUTE", "sq", "Coiffeuse mobile · certifiée"),
    "mallette": ph("e1", "À L'HEURE", "dot", "Matériel professionnel"),
    "cocon": ph("ref", "AU CHAUD", "sq", "Chez vous · à votre rythme"),
    "deplacement": icn("car", "DISTANCE", "Frais affichés avant de réserver"),
    "club": icn("cr", "CLUB", "Club Kadio · membres"),
    "coeur": ph("f1", "CHEZ VOUS", "dot", "Votre coiffure, à votre façon"),
    "trois": num("3", "TROIS", "Trois façons de se faire coiffer"),
    "carte": icn("map", "PRÈS DE VOUS", "Carte du réseau"),
    "salon": ph("d1", "LONGUEUIL", "dot", "Salon Kadio · Longueuil"),
    "calendrier": icn("ca", "HORAIRE", "Votre horaire · votre budget"),
    "orbite": mul([("st", "Chez elle"), ("ho", "Chez vous"), ("sc", "Au salon")], "CHOIX", "Une seule application", ring=True),
    "tel_intro": tel("intro", "SIMPLE", "Réservation en ligne"),
    "tel_coiffure": tel("coiffure", "COIFFURE", "Étape 01 — la coiffure"),
    "tel_carte": tel("carte", "CARTE", "Étape 02 — la professionnelle"),
    "tel_heure": tel("heure", "HORAIRE", "Étape 03 — le lieu et l'heure"),
    "tel_depot": tel("depot", "DÉPÔT", "Étape 04 — dépôt en ligne"),
    "qr": icn("qr", "CHECK-IN", "Code QR · arrivée"),
    "paiement": icn("wa", "ZÉRO CASH", "Paiement dans l'application"),
    "etiquette": icn("doc", "PRIX", "Prix connu avant de réserver"),
    "tel_prix": tel("prix", "AFFICHÉ", "Prix du service affiché"),
    "depot": num("20 %", "DÉPÔT", "Dépôt à la réservation", "ca$"),
    "horloge": num("24 h", "ANNULATION", "Annulation", "ck"),
    "bouclier": icn("sh", "CONFIANCE", "Standard Kadio"),
    "modules": mul([("doc", "Standard"), ("he", "Client"), ("sc", "Outils"), ("sh", "Hygiène")], "FORMATION", "Formation · 4 modules"),
    "quatrevingt": num("80 %", "QUIZ", "Note minimale au quiz", "ok"),
    "badge": icn("cr", "CERTIFIÉE", "Certificat Kadio"),
    "outils": ph("d_peigne", "HYGIÈNE", "sq", "Outils stérilisés"),
    "etoiles": mul([("star", ""), ("star", ""), ("star", ""), ("star", ""), ("star", "")], "NOTE", "Note après chaque rendez-vous"),
    "retouche": num("48 h", "RETOUCHE", "Retouche gratuite", "pen"),
    "talent": ph("h_nattes", "TALENT", "dot", "Ton travail"),
    "chaos": mul([("msg", "Messages"), ("bell", "Relances"), ("cash", "Paiements"), ("us", "Clients")], "CHAOS", "Avant Kadio"),
    "hub": icn("ph", "KADIO", "On s'occupe de tout"),
    "hub4": mul([("ph", "Application"), ("map", "Visibilité"), ("ca", "Réservations"), ("wa", "Paiements")], "RÉSEAU", "Ce que Kadio te donne", ring=True),
    "apport": mul([("he", "Ton talent"), ("ck", "Ton temps"), ("su", "Ton matériel")], "TOI", "Ce que tu apportes"),
    "clientele": ph("s_locks", "TA CLIENTÈLE", "sq", "Contrat non exclusif"),
    "etiquette100": num("100 $", "EXEMPLE", "Service avant taxes"),
    "split75": num("75 / 25", "TA PART", "Chez toi ou chez le client"),
    "deplacement100": num("100 %", "DÉPLACEMENT", "Frais de déplacement", "car"),
    "split50": num("50 / 50", "SALON", "Salon Kadio · Longueuil"),
    "chaise": num("15 $/h", "CHAISE", "Ou 80 $ / jour · 0 commission", "ch"),
    "pourboire": num("100 %", "POURBOIRE", "Pourboires", "he"),
    "portefeuille": icn("wa", "VIREMENT", "Portefeuille partenaire"),
    "toi": ph("s_design", "TOI", "dot", "À ta façon"),
    "trois_p": mul([("st", "Au salon"), ("ho", "Chez toi"), ("car", "Chez le client")], "TROIS MODES", "Trois façons de travailler"),
    "combiner": icn("map", "COMBINE", "Ton propre local · ou pas"),
    "patronne": ph("d1", "AUTONOME", "sq", "Travailleuse autonome"),
    "niveaux": mul([("star", "Partenaire"), ("cr", "Élite"), ("spark", "Ambassadeur")], "NIVEAUX", "Monte de niveau"),
    "etapes": mul([("doc", "Candidature"), ("pen", "Contrat"), ("tr", "Formation"), ("map", "Carte")], "ÉTAPES", "Devenir partenaire"),
    "contrat": icn("pen", "CONTRAT", "Contrat de partenaire"),
    "apport2": ph("d2", "MATÉRIEL", "sq", "Matériel · assurance responsabilité civile"),
    "nocash": icn("cash", "ZÉRO CASH", "Fini l'argent comptant", x=True),
}
OVR = {("c1", "cocon"): ph("mk_famille", "AU CHAUD", "sq", "Chez vous · les enfants à côté"),
       ("c2", "orbite"): ph("mk_sourire", "CHOIX", "dot", "Une seule application · trois possibilités"),
       ("c4", "paiement"): ph("mk_carte", "SANS SURPRISE", "sq", "Le reste se paie dans l'application"),
       ("c5", "outils"): ph("mk_peigne", "HYGIÈNE", "sq", "Outils stérilisés · ponctualité · écoute"),
       ("p3", "patronne"): ph("mk_patronne", "AUTONOME", "dot", "Travailleuse autonome"),
       ("p3", "niveaux"): ph("mk_bravo", "NIVEAUX", "sq", "Partenaire · Élite · Ambassadeur"),
       ("p5", "nocash"): ph("mk_billets", "ZÉRO CASH", "dot", "Fini l'argent comptant"),
("c2", "trajet"): ph("e1", "À DOMICILE", "sq", "Elle vient chez vous"),
       ("c2", "carte"): ph("h_twists", "PRÈS DE VOUS", "dot", "Chez votre coiffeuse partenaire"),
       ("c5", "retouche"): ph("d_boucles", "RETOUCHE", "dot", "Retouche gratuite · 48 h"),
       ("p1", "coeur"): ph("e3", "REJOINS", "dot", "Devenir partenaire"),
       ("p4", "coeur"): ph("s_creative", "REJOINS", "dot", "Devenir partenaire"),
       ("p4", "carte"): ph("h_locks", "OUVERTE", "sq", "Ton profil sur la carte"),
       ("p5", "bouclier"): ph("mk_attente", "4 / 30", "sq", "4 absences en 30 jours · client bloqué"),
       ("c4", "club"): num("11,99 $", "CLUB", "Dès 11,99 $ / mois", "cr"),
       ("p2", "bouclier"): icn("sh", "PROTÉGÉE", "Rabais payés par Kadio")}

KCKEYS = {
    "kc_papier": ph("kc_d1", "PAPIER", "dot", "Carte papier · direction poubelle"),
    "kc_scan": ph("kc_d2", "SCAN", "sq", "Le code QR sur ton comptoir"),
    "kc_tel": tel("kcard", "TÉLÉPHONE", "Ta carte · dans son téléphone"),
    "kc_noapp": icn("ph", "ZÉRO APP", "Aucune application à installer"),
    "kc_tampons": num("8ᵉ", "OFFERT", "1 visite = 1 tampon · tu fixes les règles", "star"),
    "kc_fin": ph("kc_d3", "KADIOCARD", "dot", "La carte qui ne se perd jamais"),
    "kc_toi": ph("kc_d6", "TOI", "sq", "Ton espace commerçant"),
    "kc_dash": tel("kdash", "TOUT VOIR", "Scans · cartes ajoutées · visites"),
    "kc_rappel": icn("bell", "RAPPEL", "Offre Pro · si le client l'a accepté"),
    "kc_94": num("94 $", "1ER MOIS", "Clé en main · 94 $, 268 $ ou 458 $", "ca$"),
    "kc_15": num("15 $", "PAR MOIS", "Puis 15 $, 39 $ ou 79 $ par mois", "ca"),
    "kc_cta": ph("kc_pov1", "CRÉE TA CARTE", "dot", "kadiocard.org"),
}
TI = "Prix de départ par mois · taxes incluses"; TS = "À la visite · taxes en sus"
SKEYS = {
    "club_hook": ph("mk_sourire", "CLUB", "dot", "Club Kadio · abonnement mensuel"),
    "salon_card": card("lounge.jpg", "LONGUEUIL", "Kadio Coiffure · 615 Antoinette-Robidoux"),
    "forfaits": mul([("sc", "Barbier"), ("spark", "Tresses"), ("he", "Twists"), ("star", "Locs"), ("cr", "Perruque")], "FORFAITS", "Cinq familles de forfaits"),
    "num_1199": num("11,99 $", "DÈS", TI, "cr"),
    "calendrier": icn("ca", "TOUT LE MOIS", "Ton horaire · ta place réservée"),
    "coeur_s": ph("twists", "ABONNE-TOI", "dot", "kadiocoiffure.com"),
    "barbe_hook": ph("b5", "BARBIER", "dot", "Coupe · barbe · contours"),
    "num_60": num("60 $", "À LA VISITE", "Coupe + barbe · taxes incluses", "sc"),
    "num_1999": num("19,99 $", "CLUB", TI, "cr"),
    "barbe_liste": ph("b4", "BARBE", "sq", "Coupe simple 18,99 $ · barbe 23,98 $ / mois"),
    "contours": ph("l2", "CONTOURS", "dot", "Contours nets · toute l'année"),
    "salon_neon": card("neon_a.jpg", "RÉSERVE", "Kadio Coiffure · Longueuil"),
    "locs_hook": ph("l3", "LOCS", "dot", "Entretien des locs"),
    "locs_soins": mul([("sc", "Retwist"), ("pen", "Interlock"), ("sh", "Réparation"), ("spark", "Détox")], "SOINS", "Nos soins locs"),
    "num_150": num("150 $", "RETWIST", "Retwist au gel · tête complète · " + "taxes en sus"),
    "locs_lavage": ph("entretien-locs", "LAVAGE", "sq", "Lavage 30 $ · détox 75 $ · taxes en sus"),
    "num_65": num("65 $", "CLUB", TI, "cr"),
    "microlocs": ph("h_locks", "MICROLOCS", "dot", "Microlocs · sisterlocks · dès 74,99 $ / mois"),
    "locs_fin": ph("s_locks", "TOUTE L'ANNÉE", "sq", "Des locs fortes et bien dessinées"),
    "nattes_hook": ph("h_croises", "NATTES", "dot", "Tracées à la main"),
    "nattes_choix": ph("b1", "DESIGN", "sq", "Design simple · super design"),
    "num_30": num("30 $", "DÈS", "Design simple · super design dès 40 $ · taxes en sus"),
    "barrel": ph("bt1", "BARREL", "dot", "Nattes & barrel twists · dès 74,99 $ / mois"),
    "nattes_fin": ph("b13", "NOUVEAU LOOK", "sq", "À chaque rendez-vous"),
    "twists_hook": ph("crochet", "PROTECTRICES", "dot", "Knotless · twists · tresses longues"),
    "num_55": num("55 $", "DÈS", "Demi-tête ou tête complète · " + "taxes en sus"),
    "knotless": ph("twists", "KNOTLESS", "sq", "Knotless signature · dès 75 $ / mois"),
    "twists_courts": ph("bt3", "TWISTS", "dot", "Twists & tresses courtes · dès 55 $ / mois"),
    "twists_fin": ph("s_creative", "PRÊTE", "sq", "Cheveux protégés"),
    "famille_hook": ph("mk_famille", "FAMILLE", "dot", "Toute la famille au même endroit"),
    "enfant_barbier": ph("b10", "ENFANTS", "sq", "Barbier enfant · dès 11,99 $ / mois"),
    "enfant_tresses": ph("enfants", "ENFANTS", "dot", "Twists 39,99 $ · tresses rapides 49,99 $ / mois"),
    "duos": ph("l1", "DUOS", "sq", "Locs + barbier · dès 78,99 $ / mois"),
    "num_10": num("−10 %", "FAMILLE", "Dès 2 forfaits dans la même famille", "us"),
    "famille_fin": ph("b12", "ENSEMBLE", "dot", "Kadio Coiffure · Longueuil"),
    "priv_hook": ph("mk_bravo", "MEMBRE", "dot", "Les privilèges du Club Kadio"),
    "lavage": ph("d_brillance", "LAVAGE", "sq", "1 lavage offert / semaine · selon forfait"),
    "num_0": num("0 $", "DÉPÔT", "Aucun dépôt pour les membres", "ca$"),
    "num_15": num("−15 %", "PRODUITS", "Sur les produits", "gift"),
    "points": num("450 pts", "POINTS", "1 $ = 1 point · 450 points = 20 $", "star"),
    "priv_fin": ph("mk_sourire", "GAGNE", "sq", "Plus tu viens, plus tu gagnes"),
    "parrain_hook": ph("tissages", "PARRAINAGE", "dot", "Membres du Club Kadio"),
    "parrain": num("10 $", "PARRAINAGE", "Par tranche de 100 $ dépensés par ta filleule", "he"),
    "tirage": num("100 $", "TIRAGE", "Crédit salon · tirage mensuel", "gift"),
    "billet": icn("doc", "1 VISITE", "1 visite = 1 billet"),
    "parrain_fin": ph("mk_bravo", "RÉCOMPENSES", "sq", "Ta coiffure · et des récompenses"),
    "plis_hook": ph("d_brillance", "STYLE", "dot", "Sans abîmer tes cheveux"),
    "plis": ph("d_boucles", "MISE EN PLIS", "sq", "Brushing · boucles · dès 49,99 $ / mois"),
    "pixie": ph("d_salon", "PIXIE", "dot", "Pixie cut au fer · dès 39,99 $ / mois"),
    "perruque": ph("perruques", "PERRUQUE", "sq", "Pose de perruque · dès 85,99 $ / mois"),
    "perruque_nattes": num("119,99 $", "POSE + NATTES", TI, "cr"),
    "plis_fin": ph("tissages", "QUAND TU VEUX", "dot", "Un nouveau style"),
    "etud_hook": ph("b1", "ÉTUDIANTS", "dot", "Prix étudiants · 12 à 17 ans"),
    "etud_coupe": num("20 $", "COUPE", "Coupe 20 $ · contours 10 $ · étudiants", "sc"),
    "etud_nattes": ph("etudiants", "60 $", "sq", "Nattes ou barrels + contours · 60 $"),
    "tissages": ph("tissages", "TISSAGES", "dot", "Tissages dès 120 $ · taxes en sus"),
    "crochet": ph("crochet", "CROCHET", "sq", "Pose au crochet dès 130 $ · taxes en sus"),
    "telephone": card("porte.jpg", "APPELLE", "514 919-5970 · kadiocoiffure.com"),
}
OVR.update({("s4", "meches"): ph("nattes-super", "MÈCHES", "dot", "Mèches incluses"),
            ("s5", "meches"): ph("h_twists", "MÈCHES", "dot", "Mèches incluses dans le prix")})


class Ctx:
    def __init__(self, seed):
        self.H, self.J, self.u, self.rnd = [], [], 0, random.Random(seed)

    def nid(self, p): self.u += 1; return f"{p}{self.u}"

    # ---- briques (mêmes règles que le lancement) ----
    def pair(self, small, big, te, x=80, y=430, al="left", fs=150, col=None):
        """small / big : listes [(mot, instant)] ; chaque mot apparaît quand il est prononcé (fondu + flou qui se dissipe)."""
        H, J = self.H, self.J; i = self.nid("k")
        bt = " ".join(w for w, _ in big)
        fs = max(70, min(fs, int((1080 - 2 * x if al == "center" else 1000 - x) / (.5 * max(len(bt), 1)))))
        pos = "left:0;right:0;text-align:center;transform-origin:50% 0" if al == "center" else f"left:{x}px;transform-origin:0 0"
        c = f"color:{col};" if col else ""
        sp = lambda ws, p: " ".join(f'<span class="w" id="{i}{p}{n}">{w}</span>' for n, (w, _) in enumerate(ws))
        sm = f'<div class="sm"><span>{sp(small, "s")}</span></div>' if small else ""
        H.append(f'<div class="kp" id="{i}" style="{pos};top:{y}px;{c}">{sm}<div class="bw"><b style="font-size:{fs}px">{sp(big, "b")}</b></div></div>')
        t0 = round(min(t for _, t in small + big) - .02, 2)
        J.append(f'show("#{i}",{t0},{te});kb("#{i}",{t0},{round(te - t0, 2)},{{scale:1}},{{scale:1.07}});')
        for p, ws in (("s", small), ("b", big)):
            for n, (w, t) in enumerate(ws):
                J.append(f'fin("#{i}{p}{n}",{t},.26,{{opacity:0,y:14,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"power2.out"}});cue({t},"type-click.wav",{.11 if p == "b" else .06});')

    def cut(self, img, x, y, h, t0, te, push=.06):
        i = self.nid("c")
        self.H.append(f'<img class="cut" id="{i}" src="{img}.png" style="left:{x}px;top:{y}px;height:{h}px">')
        self.J.append(f'fin("#{i}",{t0},.8,{{y:160,opacity:0}},{{y:0,opacity:1,ease:"expo.out"}});kb("#{i}",{t0},{te - t0},{{scale:1}},{{scale:{1 + push}}});')

    def dot(self, cx, cy, r, t0, col=RED, snd=True):
        i = self.nid("d")
        self.H.append(f'<div class="dot" id="{i}" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;background:{col}"></div>')
        self.J.append(f'fin("#{i}",{t0},.65,{{scale:0}},{{scale:1,ease:"back.out(1.5)"}});' + (f'cue({t0},"pop-bubble.wav",.2);' if snd else ""))

    def sq(self, x, y, w, h, t0):
        i = self.nid("q")
        self.H.append(f'<div class="sq" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>')
        self.J.append(f'fin("#{i}",{t0},.6,{{scaleY:0}},{{scaleY:1,ease:"expo.out"}});cue({t0},"woosh-air.wav",.16);')

    def frame(self, x, y, w, h, t0, col=RED):
        i = self.nid("f")
        self.H.append(f'<div class="fr" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{col}"></div>')
        self.J.append(f'fin("#{i}",{t0},.9,{{clipPath:"inset(0% 100% 100% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",ease:"power3.inOut"}});')

    def ring(self, cx, cy, r, t0, te, col=RED, dash=False, sw=2.5, rot=35):
        i = self.nid("r"); L = round(6.2832 * r, 1)
        da = 'stroke-dasharray="6 12"' if dash else f'stroke-dasharray="{L}" stroke-dashoffset="{L}"'
        self.H.append(f'<svg class="ln" id="{i}" style="left:{cx - r - 4}px;top:{cy - r - 4}px" width="{2 * r + 8}" height="{2 * r + 8}"><circle cx="{r + 4}" cy="{r + 4}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" {da}/></svg>')
        if dash: self.J.append(f'fin("#{i}",{t0},.8,{{opacity:0,scale:.9}},{{opacity:1,scale:1,ease:"power2.out"}});kb("#{i}",{t0},{te - t0},{{rotation:0}},{{rotation:{rot}}});')
        else: self.J.append(f'fin("#{i} circle",{t0},1.2,{{attr:{{"stroke-dashoffset":{L}}}}},{{attr:{{"stroke-dashoffset":0}},ease:"power2.inOut"}});')

    def bgt(self, txt, x, y, size, t0, te, dx=-120, ol=False):
        i = self.nid("b")
        self.H.append(f'<div class="bgt{" ol" if ol else ""}" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px">{txt}</div>')
        self.J.append(f'kb("#{i}",{t0},{te - t0},{{x:0}},{{x:{dx}}});fin("#{i}",{t0},.6,{{opacity:0}},{{opacity:1}});')

    def lab(self, txt, x, y, t0, al="left", extra=""):
        i = self.nid("l"); st = f"left:{x}px" if al == "left" else (f"right:{x}px;text-align:right" if al == "right" else "left:0;right:0;text-align:center")
        self.H.append(f'<div class="lab" id="{i}" style="{st};top:{y}px;{extra}">{txt}</div>')
        dx = -18 if al == "left" else (18 if al == "right" else 0)
        self.J.append(f'fin("#{i}",{t0},.5,{{opacity:0,x:{dx}}},{{opacity:1,x:0,ease:"power2.out"}});')

    def cross(self, x, y, t0, col=INK):
        i = self.nid("x")
        self.H.append(f'<svg class="ln" id="{i}" style="left:{x - 22}px;top:{y - 22}px" width="44" height="44"><path d="M22 0v44M0 22h44" stroke="{col}" stroke-width="2" opacity=".6"/></svg>')
        self.J.append(f'fin("#{i}",{t0},.5,{{rotation:-90,opacity:0}},{{rotation:0,opacity:1,ease:"power3.out"}});')

    def barcode(self, x, y, w, h, t0, col=INK, vert=False):
        i = self.nid("bc"); xs, bars = 0, []
        while xs < w:
            b = self.rnd.choice([2, 2, 3, 5, 7]); bars.append(f'<rect x="{xs}" y="0" width="{b}" height="{h}"/>'); xs += b + self.rnd.choice([3, 4, 6])
        tr = "transform:rotate(90deg);transform-origin:0 0;" if vert else ""
        self.H.append(f'<svg class="ln" id="{i}" style="left:{x}px;top:{y}px;{tr}" width="{w}" height="{h}"><g fill="{col}" opacity=".8">{"".join(bars)}</g></svg>')
        self.J.append(f'fin("#{i}",{t0},.6,{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",ease:"power2.out"}});')

    def qr(self, x, y, sz, t0, col=INK):
        i = self.nid("qr"); n = 21; c = sz / n; r = []
        for a in range(n):
            for b in range(n):
                if any(a0 <= a < a0 + 7 and b0 <= b < b0 + 7 for a0, b0 in ((0, 0), (0, 14), (14, 0))):
                    aa, bb = (a if a < 7 else a - 14), (b if b < 7 else b - 14)
                    on = aa in (0, 6) or bb in (0, 6) or (2 <= aa <= 4 and 2 <= bb <= 4)
                else: on = self.rnd.random() < .45
                if on: r.append(f'<rect x="{b * c:.1f}" y="{a * c:.1f}" width="{c + .3:.1f}" height="{c + .3:.1f}"/>')
        self.H.append(f'<svg class="ln" id="{i}" style="left:{x}px;top:{y}px" width="{sz}" height="{sz}"><g fill="{col}">{"".join(r)}</g></svg>')
        self.J.append(f'fin("#{i}",{t0},.5,{{opacity:0,scale:.8}},{{opacity:1,scale:1,ease:"back.out(2)"}});')

    def header(self, t0, sub):
        i = self.nid("h")
        br = "CARD" if getattr(self, "kc", False) else ("COIFFURE" if getattr(self, "salon", False) else "NETWORK")
        self.H.append(f'<div class="hd" id="{i}">KADIO<br>{br}<small>{sub}</small></div>')
        self.J.append(f'fin("#{i}",{t0},.5,{{opacity:0,y:-14}},{{opacity:1,y:0,ease:"power2.out"}});')

    def icon(self, k, x, y, sz, t0, col=INK, sw=.32, d=1.1, cross=False):
        i = self.nid("ic"); body = P[k]
        body = re.sub(r"<(path|circle|rect)", r'<\1 class="dr" pathLength="1"', body)
        xx = '<path class="dr" pathLength="1" d="M3 3 21 21" stroke="#e1262d" stroke-width=".9"/>' if cross else ""
        self.H.append(f'<svg class="ln ico" id="{i}" style="left:{x}px;top:{y}px" width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}{xx}</svg>')
        self.J.append(f'tl.fromTo("#{i} .dr",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d},ease:"power2.inOut",stagger:.08,immediateRender:false}},{t0});tl.set("#{i} .dr",{{strokeDashoffset:1}},0);')
        return i

    def scene(self, t0, te, dark=False, punch=True, snd="whoosh-fast.wav", exitpush=False):
        i = self.nid("s")
        self.H.append(f'<div class="s {"dk" if dark else "lt"}" id="{i}"><div class="cam" id="{i}x"><div class="cam" id="{i}c">')
        self.J.append(f'show("#{i}",{t0},{te});kb("#{i}c",{t0},{round(te - t0, 2)},{{scale:1}},{{scale:1.05}});')
        if punch: self.J.append(f'fin("#{i}",{t0},.5,{{scale:1.12}},{{scale:1,ease:"expo.out"}});')
        if snd: self.J.append(f'cue({max(0, round(t0 - .06, 2))},"{snd}",.2);')
        if exitpush:  # sortie en poussée : tout monte et grossit avec un flou de mouvement, puis coupe
            self.J.append(f'tl.fromTo("#{i}x",{{y:0,scale:1,filter:"blur(0px)"}},{{y:-220,scale:1.16,filter:"blur(10px)",duration:.3,ease:"power2.in",immediateRender:false}},{round(te - .3, 2)});tl.set("#{i}x",{{y:0,scale:1,filter:"blur(0px)"}},0);cue({round(te - .32, 2)},"whoosh-fast.wav",.26);')

    def end(self): self.H.append("</div></div></div>")

    def phone(self, scr, t0, dark, close=False):
        i = self.nid("ph"); fill = "#f2f0ec"
        BG = "#6e1023"
        S = {
            "kcard": f'<rect x="30" y="120" width="330" height="210" rx="22" fill="{BG}"/><text x="56" y="160" font-family="IS" font-weight="600" font-size="16" letter-spacing="3" fill="#f3dfe3">KADIO CARD</text>'
                     f'<text x="56" y="215" font-family="ID" font-weight="900" font-size="34" fill="#fff">Atelier Lumière</text><text x="56" y="255" font-family="IS" font-weight="600" font-size="15" letter-spacing="2" fill="#f3dfe3">5 / 8 VISITES</text>'
                     + "".join(f'<circle cx="{66 + 34 * q}" cy="290" r="11" fill="{"#fff" if q < 5 else "none"}" stroke="#fff" stroke-width="2"/>' for q in range(8))
                     + f'<text x="44" y="420" font-family="IS" font-weight="600" font-size="22" letter-spacing="3" fill="{INK}" opacity=".6">AJOUTÉE AU TÉLÉPHONE</text>'
                     + "".join(f'<rect x="44" y="{460 + 86 * q}" width="302" height="66" rx="33" fill="none" stroke="{INK}" stroke-width="3" opacity=".55"/><text x="195" y="{502 + 86 * q}" text-anchor="middle" font-family="IS" font-weight="600" font-size="24" fill="{INK}">{t}</text>' for q, t in enumerate(["Appeler", "Écrire", "Itinéraire"])),
            "kdash": f'<text x="44" y="150" font-family="IS" font-weight="600" font-size="24" letter-spacing="4" fill="{INK}" opacity=".6">TON ESPACE</text>'
                     + "".join(f'<rect x="44" y="{190 + 120 * q}" width="302" height="100" rx="20" fill="none" stroke="{RED if q == 3 else INK}" stroke-width="3" opacity="{1 if q == 3 else .55}"/><text x="70" y="{250 + 120 * q}" font-family="IS" font-weight="600" font-size="26" fill="{INK}">{t}</text>' for q, t in enumerate(["Scans", "Cartes ajoutées", "Visites", "Prochain rappel"]))
                     + "".join(f'<rect x="{250 + 22 * j}" y="{240 + 120 * q - 8 * j}" width="14" height="{14 + 8 * j}" fill="{RED if q == 3 else INK}" opacity=".8"/>' for q in range(3) for j in range(4)),
            "intro": f'<text x="195" y="190" text-anchor="middle" font-family="ID" font-weight="900" font-size="64" fill="{INK}" letter-spacing="-2">kadio<tspan fill="{RED}">.</tspan></text>'
                     f'<g fill="none" stroke="{INK}" stroke-width="3" opacity=".55"><rect x="44" y="260" width="302" height="74" rx="37"/><rect x="44" y="360" width="302" height="74" rx="37"/><rect x="44" y="460" width="302" height="74" rx="37"/></g>'
                     f'<rect x="44" y="600" width="302" height="92" rx="46" fill="{RED}"/><text x="195" y="657" text-anchor="middle" font-family="IS" font-weight="600" font-size="28" letter-spacing="4" fill="#f7f5f1">RÉSERVER</text>',
            "coiffure": f'<text x="44" y="150" font-family="IS" font-weight="600" font-size="24" letter-spacing="4" fill="{INK}" opacity=".6">01 · COIFFURE</text>'
                        + "".join(f'<rect x="44" y="{200 + 110 * k}" width="302" height="84" rx="42" fill="{RED if k == 0 else "none"}" stroke="{INK if k else RED}" stroke-width="3" opacity="{1 if k == 0 else .6}"/><text x="195" y="{252 + 110 * k}" text-anchor="middle" font-family="ID" font-weight="700" font-size="34" fill="{"#f7f5f1" if k == 0 else INK}">{n}</text>' for k, n in enumerate(["Tresses", "Twists", "Locs", "Barbier"])),
            "carte": f'<text x="44" y="150" font-family="IS" font-weight="600" font-size="24" letter-spacing="4" fill="{INK}" opacity=".6">02 · PRÈS DE VOUS</text>'
                     f'<rect x="44" y="190" width="302" height="480" rx="26" fill="none" stroke="{INK}" stroke-width="3" opacity=".55"/>'
                     f'<path d="M44 330 C140 300 220 420 346 380 M150 190 C170 330 120 500 190 670 M44 560 L346 470" fill="none" stroke="{INK}" stroke-width="2" opacity=".35"/>'
                     + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(110, 280, 14, INK), (280, 470, 14, INK), (130, 580, 14, INK), (230, 360, 26, RED)])
                     + f'<circle cx="230" cy="360" r="46" fill="none" stroke="{RED}" stroke-width="3"/>',
            "heure": f'<text x="44" y="150" font-family="IS" font-weight="600" font-size="24" letter-spacing="4" fill="{INK}" opacity=".6">03 · L\'HEURE</text>'
                     + "".join(f'<rect x="{44 + 160 * (k % 2)}" y="{200 + 120 * (k // 2)}" width="142" height="92" rx="20" fill="{RED if k == 3 else "none"}" stroke="{RED if k == 3 else INK}" stroke-width="3" opacity="{1 if k == 3 else .55}"/><text x="{115 + 160 * (k % 2)}" y="{258 + 120 * (k // 2)}" text-anchor="middle" font-family="ID" font-weight="700" font-size="34" fill="{"#f7f5f1" if k == 3 else INK}">{h}</text>' for k, h in enumerate(["9:00", "10:30", "13:00", "14:30", "16:00", "18:00"])),
            "depot": f'<text x="195" y="170" text-anchor="middle" font-family="IS" font-weight="600" font-size="24" letter-spacing="4" fill="{INK}" opacity=".6">04 · DÉPÔT EN LIGNE</text>'
                     f'<text x="195" y="380" text-anchor="middle" font-family="ID" font-weight="900" font-size="150" letter-spacing="-6" fill="{RED}">20 %</text>'
                     f'<path d="M44 450 H346" stroke="{INK}" stroke-width="2" stroke-dasharray="4 8" opacity=".5"/>'
                     f'<rect x="44" y="560" width="302" height="92" rx="46" fill="{INK}"/><text x="195" y="617" text-anchor="middle" font-family="IS" font-weight="600" font-size="28" letter-spacing="4" fill="#f7f5f1">RÉSERVÉ ✓</text>',
            "prix": f'<text x="44" y="150" font-family="IS" font-weight="600" font-size="24" letter-spacing="4" fill="{INK}" opacity=".6">PRIX DU SERVICE</text>'
                    + "".join(f'<text x="44" y="{250 + 90 * k}" font-family="IS" font-weight="600" font-size="28" fill="{INK}">{n}</text><path d="M{60 + 16 * len(n)} {250 + 90 * k} H346" stroke="{INK}" stroke-width="2" stroke-dasharray="3 7" opacity=".45"/>' for k, n in enumerate(["Service", "Dépôt 20 %", "Déplacement"]))
                    + f'<rect x="44" y="560" width="302" height="92" rx="46" fill="{RED}"/><text x="195" y="617" text-anchor="middle" font-family="IS" font-weight="600" font-size="28" letter-spacing="4" fill="#f7f5f1">PRIX AFFICHÉ</text>',
        }
        self.H.append(f'<svg class="ln" id="{i}" style="left:{280 if close else 345}px;top:{600 if close else 700}px" width="{520 if close else 390}" height="{1040 if close else 780}" viewBox="0 0 390 780"><rect x="4" y="4" width="382" height="772" rx="58" fill="{fill}" stroke="{INK}" stroke-width="6"/><rect x="150" y="26" width="90" height="22" rx="11" fill="{INK}"/>{S[scr]}</svg>')
        self.J.append(f'fin("#{i}",{t0},.9,{{y:260,rotation:6,opacity:0}},{{y:0,rotation:-5,opacity:1,ease:"expo.out"}});cue({t0},"whoosh-cine.wav",.18);')


_HERE = os.path.dirname(os.path.abspath(__file__))
IMGDIRS = [os.path.join(_HERE, "edimg"), os.path.join(_HERE, "..", "serie_salon", "img"), os.path.join(_HERE, "..", "vitrine", "cut")]


def imgpath(f):
    for d in IMGDIRS:
        if os.path.exists(os.path.join(d, f)): return os.path.join(d, f)
    raise FileNotFoundError(f)


def hero(C, v, key, a, b, k, dk, ink):
    H, J = C.H, C.J
    if v["t"] == "photo":
        from PIL import Image
        iw, ih = Image.open(imgpath(v["img"] + ".png")).size
        h = min(800, int(980 * ih / iw))
        if k % 2 == 0:
            shape = v["shape"] if (k // 2) % 2 == 0 else ("sq" if v["shape"] == "dot" else "dot")
            if shape == "dot": C.dot(580, 1060, 340, a + .08, snd=False); C.ring(580, 1060, 410, a + .2, b, dash=True, col=ink, sw=2)
            else: C.frame(200, 700, 680, 760, a + .25); C.sq(240, 740, 600, 680, a + .04)
            C.cut(v["img"], int(540 - h * iw / ih / 2), 1500 - h, h, a + .04, b)
        else:  # plan rapproché
            h2 = int(h * 1.45); w2 = int(h2 * iw / ih)
            if w2 > 1250: w2 = 1250; h2 = int(w2 * ih / iw)
            C.frame(110, 640, 860, 980, a + .1); C.dot(230, 900, 120, a + .05)
            C.cut(v["img"], int(560 - w2 / 2), 1990 - h2, h2, a + .03, b, push=.08)
    elif v["t"] == "card":
        i = C.nid("cd")
        if k % 2 == 0: x, y, w, h, rot = 250, 660, 580, 772, -3
        else: x, y, w, h, rot = 150, 600, 780, 1037, 2
        C.frame(x - 40, y - 40, w + 80, h + 80, a + .2)
        H.append(f'<div class="ab" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;transform:rotate({rot}deg);box-shadow:0 30px 60px rgba(0,0,0,.25)"><img id="{i}i" src="{v['img']}" style="width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.15)"></div>')
        J.append(f'fin("#{i}",{a + .05},.8,{{y:180,opacity:0,rotation:{rot + 6}}},{{y:0,opacity:1,rotation:{rot},ease:"expo.out"}});kb("#{i}i",{a},{b - a},{{scale:1.02}},{{scale:1.1}});')
        C.dot(x + w - 10, y + 30, 46, a + .5)
    elif v["t"] == "icon":
        if k % 2 == 0:
            C.dot(560, 1090, 300, a + .08); C.ring(560, 1090, 360, a + .25, b, col=ink, sw=2)
            C.icon(v["ic"], 300, 830, 520, a + .2, col=PAP, sw=.42, cross=v.get("x"))
            C.ring(560, 1090, 440, a + .15, b, dash=True, col=ink, sw=2)
        else:
            C.frame(130, 690, 820, 820, a + .15); C.sq(170, 730, 740, 740, a + .03)
            C.icon(v["ic"], 290, 850, 500, a + .12, col=PAP, sw=.5, d=.8, cross=v.get("x"))
    elif v["t"] == "num":
        if k % 2 == 0:
            C.ring(540, 1040, 400, a + .15, b, dash=True, col=ink, sw=2); C.ring(540, 1040, 330, a + .3, b, col=ink, sw=2)
            i = C.nid("n"); fs = min(360, int(960 / (.56 * len(v["n"]))))
            H.append(f'<div class="num" id="{i}" style="top:{1040 - int(fs * .55)}px"><b style="font-size:{fs}px">{v["n"]}</b></div>')
            J.append(f'fin("#{i} b",{a + .15},.6,{{yPercent:105,scale:1.08}},{{yPercent:0,scale:1,ease:"expo.out"}});cue({a + .15},"cut_hit_sub.wav",.22);')
            if v.get("ic"): C.dot(820, 1340, 90, a + .5); C.icon(v["ic"], 760, 1280, 120, a + .6, col=PAP, sw=1.6, d=.6)
        else:
            C.dot(540, 1060, 400, a + .03, snd=False); C.ring(540, 1060, 470, a + .15, b, dash=True, col=ink, sw=2)
            i = C.nid("n"); fs = min(300, int(720 / (.56 * len(v["n"]))))
            H.append(f'<div class="num" id="{i}" style="top:{1060 - int(fs * .55)}px"><b style="font-size:{fs}px;color:#f7f5f1">{v["n"]}</b></div>')
            J.append(f'fin("#{i} b",{a + .1},.55,{{opacity:0,scale:.8,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",ease:"expo.out"}});cue({a + .1},"cut_hit_sub.wav",.2);')
    elif v["t"] == "multi":
        it = v["items"]; n = len(it)
        pts = [(140 + 200 * j, 1060) for j in range(5)] if n == 5 else ([(330, 860), (750, 860), (330, 1280), (750, 1280)] if n == 4 else [(540, 820), (290, 1240), (790, 1240)])
        if v.get("ring") or k % 2: C.ring(540, 1060 if n != 3 else 1100, 330, a + .15, b, dash=True, col=ink, sw=2)
        else:
            i = C.nid("ml"); seq = pts + [pts[0]] if n == 3 else ([pts[0], pts[1], pts[3], pts[2], pts[0]] if n == 4 else pts)
            H.append(f'<svg class="ln" id="{i}" style="left:0;top:0" width="1080" height="1920"><polyline points="{" ".join(f"{x},{y}" for x, y in seq)}" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="6 10" opacity=".55"/></svg>')
            J.append(f'fin("#{i}",{a + .15},.6,{{opacity:0}},{{opacity:1}});')
        for j, ((ic, lb), (x, y)) in enumerate(zip(it, pts)):
            tk = v["_tk"][j]
            if tk >= b - .2: continue
            tk = max(tk, a + .05); rr = 82 if n == 5 else 120
            red = j == n - 1 or n == 5 or key in ("orbite", "hub4")
            C.dot(x, y, rr, tk, col=RED if red else (PAP if dk else INK), snd=tk > a + .06)
            C.icon(ic, x - int(rr * .62), y - int(rr * .62), int(rr * 1.24), tk + .1, col=PAP if (red or not dk) else INK, sw=1.5, d=.5)
            if lb:
                q = C.nid("lb"); H.append(f'<div class="lab" id="{q}" style="left:{x - 200}px;width:400px;text-align:center;top:{y + rr + 18}px;color:{ink}">{lb}</div>')
                J.append(f'fin("#{q}",{tk + .15},.35,{{opacity:0,y:12}},{{opacity:1,y:0}});')
    elif v["t"] == "phone":
        C.frame(230, 760, 620, 760, a + .25); C.sq(270, 800, 540, 680, a + .05)
        C.phone(v["scr"], a + .12, dk, close=k % 2 == 1)
        if k % 2 == 0 and C.rnd.random() < .5: C.qr(890, 1120, 100, a + .7)


def build(sid, spec, durs, mots):
    C = Ctx(sum(map(ord, sid))); H, J = C.H, C.J
    partner = sid.startswith("p"); kc = sid.startswith("k"); salon = sid.startswith("s") or kc; C.salon = salon; C.kc = kc; N = len(spec["lignes"])
    S, t = [], .5
    for d in durs: S.append(round(t, 2)); t += d + .45
    TE = round(t + .1, 2); T = round(TE + 4.2, 2)
    VO = [dict(file=f"l{i}.wav", t=S[i]) for i in range(N)]
    vnum = int(sid[1:]) if salon else {"c1": 1, "c2": 2, "c3": 3, "c4": 4, "c5": 5, "p1": 6, "p2": 7, "p3": 8, "p4": 9, "p5": 10}[sid]
    g = 0; prev_push = False; nshots = 0
    for li, ((text, key), d) in enumerate(zip(spec["lignes"], durs)):
        la = 0 if li == 0 else round(S[li] - .22, 2); lb = round(S[li + 1] - .22, 2) if li + 1 < N else TE
        v = dict(OVR.get((sid, key)) or (KCKEYS.get(key) if kc else None) or (SKEYS.get(key) if salon else None) or KEYS[key])
        ch = chunks(tokens(text, mots.get(f"{sid}_{li}", [])))
        # groupes de mots -> plans de 1,5 à 3 s
        shots, cur = [], [ch[0]]
        for c in ch[1:]:
            st = S[li] + c[0][1]
            if st - (S[li] + cur[0][0][1]) >= 1.6 and lb - st >= 1.1: shots.append(cur); cur = [c]
            else: cur.append(c)
        shots.append(cur)
        if v["t"] == "multi":  # items répartis sur la phrase
            n = len(v["items"]); v["_tk"] = [round(la + .3 + max(.6, (lb - la) - 1.4) * j / n, 2) for j in range(n)]
        for k, sh in enumerate(shots):
            a = la if k == 0 else round(S[li] + sh[0][0][1] - .08, 2)
            b = round(S[li] + shots[k + 1][0][0][1] - .08, 2) if k + 1 < len(shots) else lb
            dk = g % 3 == 2; ink = PAP if dk else INK; last = li == N - 1 and k == len(shots) - 1
            push = (g % 2 == 1) and not last
            C.scene(a, b, dark=dk, punch=g > 0 and not prev_push, snd=None if (g == 0 or prev_push) else "shutter.wav", exitpush=push)
            prev_push = push; g += 1
            # grand mot de fond sur deux lignes qui glissent en sens opposés
            bigw = max((clean(split_big(c)[1]) for c in sh), key=len).upper()
            w1 = v["bg"] if k == 0 else bigw
            fs1 = 300 if len(w1) > 6 else 380
            C.bgt(w1, -40, 1170, fs1, a, b, dx=-(160 + 20 * len(w1)), ol=dk)
            C.bgt(w1, -600, 1170 + int(fs1 * .82), fs1, a, b, dx=160 + 20 * len(w1), ol=dk)
            if dk: C.lab("KadioCard — commerçants" if kc else "Kadio Coiffure — Longueuil" if salon else "Kadio Network — " + ("partenaires" if partner else "clients"), 76, 250, a + .15)
            else: C.header(a + .1, spec["titre"])
            C.lab(f"N°{vnum:02d} — {li + 1:02d}/{N:02d}", 76, 250, a + .2, al="right")
            C.lab(v["lab"], 76, 1520, a + .4)
            r = C.rnd.random()
            if r < .3: C.barcode(76, 1562, 220, 34, a + .6, col=ink)
            elif r < .55: C.cross(980, 1220, a + .5, col=ink)
            elif r < .7: C.dot(990, 660, 22, a + .4, snd=False)
            hero(C, v, key, a, b, k, dk, ink)
            for q, c in enumerate(sh):
                cut = 1 if not (len(c) >= 2 and _n(c[-1][0]) in STOP) else 2
                ws = [[clean(w), round(S[li] + tt, 2)] for w, tt in c]
                ws = [w for w in ws if w[0]]
                if not ws: continue
                if q == 0 and k == 0 and ws[0][0].split()[0] not in KEEP and not ws[0][0].isupper(): ws[0][0] = ws[0][0][0].lower() + ws[0][0][1:]
                cut = min(cut, len(ws)); small, big = ws[:-cut], ws[-cut:]
                nxt = round(S[li] + sh[q + 1][0][1] - .04, 2) if q + 1 < len(sh) else b
                C.pair(small, big, max(nxt, big[-1][1] + .35), y=420, col=ink)
            if key == "coeur" and k == 0: J.append(f'cue({round(S[li] + 1.0, 2)},"sparkle.wav",.2);')
            C.end(); nshots += 1
    # ---------- fin ----------
    a, b = TE, T
    C.scene(a, b, dark=True, punch=False, snd=None)
    i = C.nid("lg"); H.append(f'<div class="ab" id="{i}" style="left:0;right:0;top:700px;text-align:center;font:700 200px ID;letter-spacing:-.06em">kadio<span style="color:{RED}">.</span></div>')
    J.append(f'fin("#{i}",{a + .5},.9,{{opacity:0,scale:.92,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",ease:"expo.out"}});cue({a + .5},"cut_hit_sub.wav",.32);')
    if salon:
        i = C.nid("sb"); H.append(f'<div class="ab" id="{i}" style="left:0;right:0;top:930px;text-align:center;font:600 40px IS;letter-spacing:.42em">{'CARD' if kc else 'COIFFURE'}</div>')
        J.append(f'fin("#{i}",{a + .9},.5,{{opacity:0,letterSpacing:"0.8em"}},{{opacity:1,letterSpacing:"0.42em",ease:"power3.out"}});')
        tag = ("ta carte,", "dans leur téléphone.") if kc else ("ta coiffure,", "à ta façon.")
        ty = 1030
    else:
        tag = ("ton talent mérite", "d'être découvert.") if partner else ("votre coiffure,", "à votre façon.")
        ty = 950
    i = C.nid("tg"); H.append(f'<div class="ab" id="{i}" style="left:0;right:0;top:{ty}px;text-align:center;font:400 54px IS;letter-spacing:-.01em"><span id="{i}a">{tag[0]}</span> <span id="{i}b">{tag[1]}</span></div>')
    J.append(f'fin("#{i}a",{a + 1.1},.5,{{opacity:0,y:20,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"power3.out"}});fin("#{i}b",{a + 1.5},.5,{{opacity:0,y:20,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"power3.out"}});')
    i = C.nid("ul"); H.append(f'<div class="ab" id="{i}" style="left:440px;top:{ty + 100}px;width:200px;height:4px;background:{RED};transform-origin:0 50%"></div>')
    J.append(f'fin("#{i}",{a + 1.9},.6,{{scaleX:0}},{{scaleX:1,ease:"power3.inOut"}});')
    if partner or salon:
        lbl = "Crée ta carte" if kc else "Réserve ta place" if salon else "Devenir partenaire"; cy = 1210 if salon else 1140
        i = C.nid("cta"); H.append(f'<div class="ab" id="{i}" style="left:0;right:0;top:{cy}px;text-align:center"><span style="display:inline-block;padding:22px 54px;border-radius:999px;background:{RED};color:#f7f5f1;font:600 34px IS;letter-spacing:.12em;text-transform:uppercase">{lbl}</span></div>')
        J.append(f'fin("#{i}",{a + 2.2},.6,{{opacity:0,scale:.85}},{{opacity:1,scale:1,ease:"back.out(1.8)"}});cue({a + 2.2},"pop-bubble.wav",.2);')
    if kc:
        C.lab("kadiocard.org", 0, 1370, a + 2.4, al="center", extra="letter-spacing:.32em;font-size:32px")
        C.lab("1er mois clé en main dès 94 $ · puis dès 15 $ / mois", 0, 1430, a + 2.6, al="center", extra="letter-spacing:.12em;font-size:24px")
        C.lab("KadioCard — 2026", 76, 250, a + .3); C.lab("Pour les commerçants", 76, 250, a + .4, al="right")
    elif salon:
        C.lab("kadiocoiffure.com", 0, 1370, a + 2.4, al="center", extra="letter-spacing:.32em;font-size:28px")
        C.lab("514 919-5970", 0, 1420, a + 2.55, al="center", extra="letter-spacing:.32em;font-size:28px")
        C.lab("615 Antoinette-Robidoux · Longueuil", 0, 1470, a + 2.7, al="center", extra="letter-spacing:.2em;font-size:24px")
        C.lab("Kadio Coiffure — 2026", 76, 250, a + .3); C.lab("Longueuil, QC", 76, 250, a + .4, al="right")
    else:
        C.lab("Kadio.ca", 0, 1290 if partner else 1130, a + 2.4, al="center", extra="letter-spacing:.32em;font-size:28px")
        C.lab("Kadio Network — 2026", 76, 250, a + .3); C.lab("Longueuil, QC", 76, 250, a + .4, al="right")
    C.end()
    return CSS, "\n".join(H), "\n".join(J), VO, T
