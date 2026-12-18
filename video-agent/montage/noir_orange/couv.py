"""Couverture noir & orange -> couv.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps
B = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(B, "..", "premium")
OR, WH, BK = (255, 90, 20), (244, 241, 236), (11, 11, 11)
ab = lambda s: ImageFont.truetype(os.path.join(P, "fonts", "archivo-black-latin-400-normal.woff"), s)
W = Image.new("RGB", (1080, 1920), BK); d = ImageDraw.Draw(W)
ph = ImageOps.fit(Image.open(os.path.join(P, "photos", "b7.jpg")).convert("RGB"), (760, 940), centering=(.5, .3))
m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *ph.size), 36, fill=255)
W.paste(ph, (160, 820), m)
for y, t, c in ((250, "JE VAIS PAS", WH), (380, "TE FAIRE UN", WH), (510, "LONG", OR), (640, "DISCOURS.", OR)):
    d.text((540, y), t, font=ab(124), fill=c, anchor="ma")
d.rounded_rectangle((330, 562, 750, 576), 7, fill=WH); d.rounded_rectangle((140, 698, 940, 712), 7, fill=WH)
d.rounded_rectangle((330, 1680, 750, 1780), 50, fill=OR); d.polygon([(395, 1710), (395, 1750), (428, 1730)], fill=(255, 255, 255)); d.text((570, 1705), "REGARDE", font=ab(44), fill=(255, 255, 255), anchor="ma")
W.save(os.path.join(B, "couv.jpg"), quality=92); print("ok")
