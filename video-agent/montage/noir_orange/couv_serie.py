"""Couvertures noir & orange de la série o1–o10 -> couv/<id>.jpg"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
B = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(B, "..", "premium")
OR, WH, BK, GR = (255, 90, 20), (244, 241, 236), (11, 11, 11), (111, 106, 102)
C = {"w": WH, "o": OR, "g": GR}
ab = lambda s: ImageFont.truetype(os.path.join(P, "fonts", "archivo-black-latin-400-normal.woff"), s)
# id: (lignes [(texte, couleur, barré)], photo, centrage vertical)
COUV = {
 "o1": ([("LE VRAI PRIX", "w", 0), ("DE TES", "w", 0), ("TRESSES.", "o", 0)], "ai_twists", .3),
 "o2": ([("3 ERREURS", "o", 0), ("QUI ABÎMENT", "w", 0), ("TES LOCS.", "w", 0)], "l3", .3),
 "o3": ([("TON DÉGRADÉ", "w", 0), ("NE TIENT", "w", 0), ("PAS ?", "o", 0)], "b7", .3),
 "o4": ([("LE CLUB", "w", 0), ("KADIO EN", "w", 0), ("30 SEC.", "o", 0)], "lounge", .5),
 "o5": ([("UNE COIFFEUSE", "w", 0), ("DE", "w", 0), ("CONFIANCE.", "o", 0)], "d_boucles", .3),
 "o6": ([("L'ÉCOLE", "w", 0), ("RECOMMENCE.", "o", 0)], "ai_enfants", .3),
 "o7": ([("TA COIFFURE", "w", 0), ("PAYÉE PAR", "w", 0), ("TES AMIES ?", "o", 0)], "ai_tissages", .3),
 "o8": ([("UNE PERRUQUE", "w", 0), ("QUI SE", "w", 0), ("VOIT.", "g", 1), ("INVISIBLE.", "o", 0)], "ai_perruques", .3),
 "o9": ([("12 À 17 ANS ?", "o", 0), ("TA COUPE", "w", 0), ("À 20 $.", "w", 0)], "b1", .3),
 "o10": ([("UN ENDROIT", "w", 0), ("À", "w", 0), ("LONGUEUIL.", "o", 0)], "neon_wide", .5),
}
def img(n):
    for d in (os.path.join(B, "photos"), os.path.join(P, "photos")):
        f = os.path.join(d, n + ".jpg")
        if os.path.exists(f): return f
    raise FileNotFoundError(n)
def fit(t, mx=124, w=900):
    s = mx
    while ab(s).getlength(t) > w: s -= 4
    return s
def make(k):
    lig, ph, cy = COUV[k]
    W = Image.new("RGB", (1080, 1920), BK); d = ImageDraw.Draw(W)
    y0 = 230; ys = []
    for t, c, x in lig:
        s = fit(t); ys.append((y0, t, c, x, s)); y0 += int(s * 1.08)
    top = max(y0 + 50, 820); h = 1620 - top
    im = ImageOps.fit(Image.open(img(ph)).convert("RGB"), (760, h), centering=(.5, cy))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), 36, fill=255)
    W.paste(im, (160, top), m)
    for y, t, c, x, s in ys:
        d.text((540, y), t, font=ab(s), fill=C[c], anchor="ma")
        if x:
            L = ab(s).getlength(t); ym = y + int(s * .52)
            d.rounded_rectangle((540 - L / 2 - 10, ym - 7, 540 + L / 2 + 10, ym + 7), 7, fill=OR)
    d.rounded_rectangle((330, 1680, 750, 1780), 50, fill=OR); d.polygon([(395, 1710), (395, 1750), (428, 1730)], fill=(255, 255, 255))
    d.text((570, 1705), "REGARDE", font=ab(44), fill=(255, 255, 255), anchor="ma")
    os.makedirs(os.path.join(B, "couv"), exist_ok=True)
    W.save(os.path.join(B, "couv", k + ".jpg"), quality=92)
for k in (sys.argv[1:] or COUV): make(k); print("ok", k)
