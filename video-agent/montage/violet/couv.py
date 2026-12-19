"""Couvertures « violet » -> couv/<id>.jpg"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); from scripts import S
P = os.path.join(B, "..", "premium", "fonts"); F = lambda w, s: ImageFont.truetype(os.path.join(P, f"InterDisplay-{w}.otf"), s)
def make(k):
    s = S[k]; W = Image.new("RGB", (1080, 1920), (233, 232, 235)); d = ImageDraw.Draw(W)
    sh = Image.new("RGBA", W.size, 0); ImageDraw.Draw(sh).rounded_rectangle((170, 640, 910, 1420), 50, fill=(58, 26, 71, 120))
    W.paste(sh.filter(ImageFilter.GaussianBlur(45)), (0, 50), sh.filter(ImageFilter.GaussianBlur(45)))
    c = Image.new("RGB", (740, 780)); cd = ImageDraw.Draw(c)
    for y in range(780): cd.line((0, y, 740, y), fill=(int(111 - 50 * y / 780), int(63 - 37 * y / 780), int(134 - 63 * y / 780)))
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 739, 779), 50, fill=255); W.paste(c, (170, 640), m)
    im = Image.open(os.path.join(B, "..", "vitrine", "cut", s["photos"][1] + ".png")).convert("RGBA"); im.thumbnail((680, 820))
    g = ImageOps.grayscale(im.convert("RGB")).convert("RGBA"); g.putalpha(im.split()[3]); W.paste(g, (540 - g.width // 2, 1420 - g.height), g)
    t = s["titre"]; z = 120
    while F("Black", z).getlength(t) > 960: z -= 4
    tl = Image.new("RGBA", (1080, 300), 0); ImageDraw.Draw(tl).text((540, 150), t, font=F("Black", z), fill=(90, 45, 110), anchor="mm")
    tl = tl.transform(tl.size, Image.AFFINE, (1, .2, -30, 0, 1, 0)); W.paste(tl, (0, 260), tl)
    d.rounded_rectangle((300, 1500, 780, 1610), 55, fill=(90, 45, 110)); d.text((540, 1555), "Kadio Coiffure", font=F("Bold", 50), fill=(255, 255, 255), anchor="mm")
    d.text((540, 1690), "Longueuil · kadiocoiffure.com", font=F("Bold", 38), fill=(110, 100, 115), anchor="mm")
    os.makedirs(os.path.join(B, "couv"), exist_ok=True); W.save(os.path.join(B, "couv", k + ".jpg"), quality=92)
for k in (sys.argv[1:] or S): make(k); print("ok", k)
