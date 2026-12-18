"""Couvertures de la série en style éditorial -> couv_ed/<id>.jpg"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
B = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(B, "..", "premium", "fonts")
RED, INK, PAP = (225, 38, 45), (35, 26, 30), (241, 236, 230)
IMG = {"c1": "d3", "c2": "d1", "c3": "e1", "c4": "ref", "c5": "e3", "p1": "h_nattes", "p2": "s_design", "p3": "s_locks", "p4": "s_creative", "p5": "d2"}
fb = lambda s: ImageFont.truetype(os.path.join(F, "InterDisplay-Bold.otf"), s)
fk = lambda s: ImageFont.truetype(os.path.join(F, "InterDisplay-Black.otf"), s)
sp = json.load(open(os.path.join(B, "scripts.json"))); os.makedirs(os.path.join(B, "couv_ed"), exist_ok=True)
for i, (sid, v) in enumerate(sp.items()):
    W = Image.new("RGB", (1080, 1920), (228, 225, 220)); d = ImageDraw.Draw(W)
    d.ellipse((240, 640, 940, 1340), fill=RED)
    d.ellipse((160, 560, 1020, 1420), outline=INK, width=2)
    im = Image.open(os.path.join(B, "edimg", IMG[sid] + ".png")); im.thumbnail((900, 900))
    W.paste(im, (540 - im.width // 2, 1500 - im.height), im)
    d.text((76, 230), "KADIO\nNETWORK", font=fk(44), fill=INK, spacing=-4)
    d.text((1004, 240), f"N°{i + 1:02d}", font=fb(30), fill=INK, anchor="ra")
    # titre : retour à la ligne
    words, lines, cur = v["titre"].split(), [], ""
    for w in words:
        if fb(112).getlength((cur + " " + w).strip()) > 930: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); y = 380
    for l in lines: d.text((76, y), l, font=fb(112), fill=INK); y += 112
    pill = "DEVENIR PARTENAIRE" if sid.startswith("p") else "POUR LES CLIENTS"
    f = fb(34); w = f.getlength(pill); d.rounded_rectangle((76, 1560, 76 + w + 70, 1636), 38, fill=RED); d.text((111, 1579), pill, font=f, fill=PAP)
    W.save(os.path.join(B, "couv_ed", sid + ".jpg"), quality=92)
print("ok")
