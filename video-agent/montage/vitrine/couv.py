"""Couvertures « vitrine » -> couv/<id>.jpg"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vitrine_spec import SPEC
B = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(B, "..", "premium")
F = lambda w, s: ImageFont.truetype(os.path.join(P, "fonts", f"InterDisplay-{w}.otf"), s)
TINT = {"vi1": (147,163,142), "vi2": (239,106,47), "vi3": (141,161,179), "vi4": (59,58,62), "vi5": (147,163,142), "vi6": (141,161,179),
        "vi7": (239,106,47), "vi8": (59,58,62), "vi9": (239,106,47), "vi10": (147,163,142)}
def make(k):
    s = SPEC[k]; W = Image.new("RGB", (1080, 1920))
    for y in range(1920):
        f = y / 1919; ImageDraw.Draw(W).line((0, y, 1080, y), fill=tuple(int(a + (b - a) * f) for a, b in zip((247,247,245), (217,230,229))))
    sh = Image.new("RGBA", W.size, 0); ImageDraw.Draw(sh).rounded_rectangle((150, 560, 930, 1340), 70, fill=(40,60,60,90))
    W.paste(sh.filter(ImageFilter.GaussianBlur(40)), (0, 40), sh.filter(ImageFilter.GaussianBlur(40)))
    t = Image.new("RGB", (780, 780), TINT[k]); hl = Image.new("L", (780, 780), 0); ImageDraw.Draw(hl).ellipse((-200, -300, 600, 400), fill=110)
    t = Image.composite(Image.new("RGB", t.size, (255,255,255)), t, hl.filter(ImageFilter.GaussianBlur(120)))
    m = Image.new("L", t.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 779, 779), 70, fill=255); W.paste(t, (150, 540), m)
    c = Image.open(os.path.join(B, "cut", s["variantes"][0][0] + ".png")); c.thumbnail((640, 640))
    W.paste(c, (540 - c.width // 2, 540 + 760 - c.height), c)
    d = ImageDraw.Draw(W); z = 130
    while F("Black", z).getlength(s["titre"]) > 960: z -= 4
    d.text((540, 340), s["titre"], font=F("Black", z), fill=(29,29,31), anchor="mm")
    f = F("Bold", 58); L = f.getlength(s["sous"]); x0 = 540 - L / 2 - 50
    d.rounded_rectangle((x0, 1440, 1080 - x0, 1570), 65, fill=(255,106,43)); d.text((540, 1505), s["sous"], font=f, fill=(255,255,255), anchor="mm")
    d.text((540, 1650), "kadio coiffure · Longueuil", font=F("Bold", 40), fill=(110,110,115), anchor="mm")
    os.makedirs(os.path.join(B, "couv"), exist_ok=True); W.save(os.path.join(B, "couv", k + ".jpg"), quality=92)
for k in (sys.argv[1:] or SPEC): make(k); print("ok", k)
