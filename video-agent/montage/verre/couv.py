"""Couvertures « interface lumineuse » -> couv/<id>.jpg"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
B = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(B, "..", "premium")
F = lambda w, s: ImageFont.truetype(os.path.join(P, "fonts", f"InterDisplay-{w}.otf"), s)
COUV = {"ve1": ("Ton dégradé.", "19,99 $ / mois", "clip:fade:3"), "ve2": ("Knotless.", "75 $ / mois", "clip:knot2:4"),
        "ve3": ("Le Club Kadio.", "450 pts = 20 $", "lounge"), "ve4": ("12 à 17 ans ?", "Coupe 20 $", "clip:fade:5"),
        "ve5": ("Les enfants.", "dès 11,99 $", "b10"), "ve6": ("Tes locs.", "65 $ / mois", "l3"),
        "ve7": ("Perruque invisible.", "85,99 $ / mois", "ai_perruques"), "ve8": ("Tes amies paient.", "10 $ / 100 $", "d_boucles"),
        "ve9": ("Bienvenue.", "Longueuil", "neon_wide"), "ve10": ("Twists & tresses.", "dès 55 $", "bt1")}
def src(s):
    if s.startswith("clip:"):
        _, c, t = s.split(":"); o = f"/tmp/claude-0/s/080754590847/scratchpad/c_{c}{t}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", os.path.join(B, "clips", c + ".mp4"), "-frames:v", "1", o], check=True); return o
    for d in (os.path.join(P, "photos"), os.path.join(B, "..", "noir_orange", "photos")):
        if os.path.exists(os.path.join(d, s + ".jpg")): return os.path.join(d, s + ".jpg")
def make(k):
    t, pill, ph = COUV[k]
    W = Image.new("RGB", (1080, 1920), (6, 6, 9))
    g = Image.new("RGB", (1080, 1920), (6, 6, 9)); ImageDraw.Draw(g).ellipse((90, -500, 990, 500), fill=(70, 66, 110)); W = Image.blend(W, g.filter(ImageFilter.GaussianBlur(160)), 1)
    im = ImageOps.fit(Image.open(src(ph)).convert("RGB"), (720, 1000), centering=(.5, .4))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), 60, fill=255)
    W.paste(im, (180, 520), m); d = ImageDraw.Draw(W)
    d.rounded_rectangle((180, 520, 900, 1520), 60, outline=(255, 255, 255), width=2)
    s = 130
    while F("Black", s).getlength(t) > 960: s -= 4
    d.text((540, 330), t, font=F("Black", s), fill=(244, 242, 255), anchor="mm")
    f = F("Bold", 64); L = f.getlength(pill); x0 = 540 - L / 2 - 60
    gl = Image.new("RGBA", W.size, 0); ImageDraw.Draw(gl).rounded_rectangle((x0 - 6, 1560, 1080 - x0 + 6, 1716), 80, outline=(255, 255, 255, 200), width=14)
    W.paste(gl.filter(ImageFilter.GaussianBlur(12)), (0, 0), gl.filter(ImageFilter.GaussianBlur(12)))
    d.rounded_rectangle((x0, 1566, 1080 - x0, 1710), 72, fill=(18, 18, 24), outline=(244, 242, 255), width=6)
    d.text((540, 1638), pill, font=f, fill=(244, 242, 255), anchor="mm")
    d.text((1036, 1850), "@kadiocoiffure", font=F("Bold", 30), fill=(190, 186, 210), anchor="rm")
    os.makedirs(os.path.join(B, "couv"), exist_ok=True); W.save(os.path.join(B, "couv", k + ".jpg"), quality=92)
for k in (sys.argv[1:] or COUV): make(k); print("ok", k)
