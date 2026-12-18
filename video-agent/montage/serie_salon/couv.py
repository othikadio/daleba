"""Couvertures de la série salon -> couv/<id>.jpg"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
B = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(B, "..", "premium", "fonts")
RED, INK, PAP = (225, 38, 45), (35, 26, 30), (241, 236, 230)
IMG = {"s1": "twists", "s2": "b5", "s3": "l3", "s4": "h_croises", "s5": "crochet", "s6": "b10", "s7": "d_brillance", "s8": "tissages", "s9": "perruques", "s10": "b1"}
DIRS = [os.path.join(B, "img"), os.path.join(B, "..", "serie_network", "edimg")]
find = lambda n: next(os.path.join(x, n + ".png") for x in DIRS if os.path.exists(os.path.join(x, n + ".png")))
fb = lambda s: ImageFont.truetype(os.path.join(F, "InterDisplay-Bold.otf"), s)
fk = lambda s: ImageFont.truetype(os.path.join(F, "InterDisplay-Black.otf"), s)
sp = json.load(open(os.path.join(B, "scripts.json"))); os.makedirs(os.path.join(B, "couv"), exist_ok=True)
for i, (sid, v) in enumerate(sp.items()):
    W = Image.new("RGB", (1080, 1920), (228, 225, 220)); d = ImageDraw.Draw(W)
    d.ellipse((240, 640, 940, 1340), fill=RED)
    d.ellipse((160, 560, 1020, 1420), outline=INK, width=2)
    im = Image.open(find(IMG[sid])); im.thumbnail((900, 900))
    W.paste(im, (540 - im.width // 2, 1500 - im.height), im)
    d.text((76, 230), "KADIO\nCOIFFURE", font=fk(44), fill=INK, spacing=-4)
    d.text((1004, 240), f"N°{i + 1:02d}", font=fb(30), fill=INK, anchor="ra")
    # titre : retour à la ligne
    words, lines, cur = {"s10": "Prix étudiants"}.get(sid, v["titre"]).split(), [], ""
    for w in words:
        if fb(112).getlength((cur + " " + w).strip()) > 930: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); y = 380
    for l in lines: d.text((76, y), l, font=fb(112), fill=INK); y += 112
    pill = "CLUB KADIO" if sid in ("s1", "s7", "s8") else "KADIO COIFFURE · LONGUEUIL"
    f = fb(34); w = f.getlength(pill); d.rounded_rectangle((76, 1560, 76 + w + 70, 1636), 38, fill=RED); d.text((111, 1579), pill, font=f, fill=PAP)
    W.save(os.path.join(B, "couv", sid + ".jpg"), quality=92)
print("ok")
