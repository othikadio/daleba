# Catalogue PDF des photos du salon : python3 catalogue.py dans un dossier temporaire (crée i.html), puis node pdf.cjs (adapter le chemin de i.html)
import json,os,html
from PIL import Image,ImageOps
K=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'photos.json')))
G='/home/user/daleba/video-agent/montage/kadiotv/src/'; F='/home/user/daleba/video-agent/montage/premium/fonts/'
SEC=[
("Dégradés, coupes et barbe","Coupe + barbe : 60 $ · 12-17 ans : coupe 20 $, contours 10 $",[(9,"Dégradé et barbe"),(11,"Dégradé haut et barbe"),(63,"Dégradé bas et barbe"),(38,"Dégradé afro et barbe"),(13,"Dégradé, dessus texturé"),(14,"Dégradé texturé, profil"),(15,"Taper texturé"),(16,"Taper texturé, de près"),(10,"Boucles et taper"),(41,"Dégradé afro et contours"),(37,"Contours et barbe pleine"),(40,"Contours et barbe taillée"),(62,"Coupe rase et contours"),(64,"Coupe rase et barbe courte"),(12,"Coupe rase et barbe"),(82,"Afro court et contours"),(93,"Coupe rase, contours nets"),(94,"Coupe rase, vue de profil"),(95,"Coupe rase, tempe"),(96,"Coupe rase, autre profil"),(48,"Coupe courte bouclée, motif rasé")]),
("Coupes enfants","",[(4,"Dégradé enfant"),(6,"Dégradé enfant, profil"),(5,"Dégradé enfant, nuque"),(56,"Coupe enfant et contours")]),
("Barrel twists et waves","12-17 ans : barrels + contours 60 $",[(17,"Barrel twists, vue du dessus"),(18,"Barrel twists et contours"),(19,"Barrel twists et dégradé"),(20,"Barrel twists, profil"),(21,"Barrel twists, raies dessinées"),(49,"Barrel twists et dégradé"),(55,"Waves tressées et dégradé"),(71,"Twists plaqués et dégradé")]),
("Nattes et stitch braids","Nattes simples dès 30 $ · Super design dès 40 $",[(3,"Nattes et dégradé"),(65,"Nattes et contours"),(7,"Nattes et dégradé, profil"),(8,"Nattes et dégradé, dessus"),(31,"Nattes en chignon et dégradé"),(34,"Nattes collées"),(36,"Nattes zigzag"),(59,"Nattes design et dégradé"),(57,"Stitch braids"),(G+'swirl.png',"Nattes en spirale"),(52,"Nattes et mèches ondulées"),(32,"Nattes croisées"),(51,"Nattes croisées, de face")]),
("Tresses, knotless et twists","Twists et knotless dès 55 $, mèches incluses",[(54,"Knotless longues"),(G+'knotless.png',"Knotless, bouts bouclés rouges"),(91,"Tresses longues, en cours"),(92,"Tresses longues, de près"),(35,"Twists")]),
("Locs","Retwist au gel, tête complète : 150 $ · Lavage 30 $ · Détox 75 $",[(39,"Locs colorées et dégradé"),(50,"Locs mi-longues"),(33,"Locs coiffées"),(90,"Retwist, raies nettes"),(60,"Retwist, locs courtes"),(61,"Entretien des locs au bac"),(0,"Locs, pose en cours"),(1,"Locs, pose en cours, de dos"),(2,"Locs, pose en cours, de près"),(30,"Extensions de locs, avant"),(58,"Extensions de locs, pendant"),(29,"Extensions de locs, après")]),
("Coiffage lisse et ondulé","",[(22,"Ondulations souples"),(23,"Lissé brillant"),(24,"Lissé, pointes bouclées"),(25,"Ondulé, vue de dos"),(26,"Ondulé, profil"),(27,"Raie et lissé"),(28,"Coiffage terminé")]),
("Le salon","615 Antoinette-Robidoux, Longueuil",[(43,"Le néon Kadio Coiffure"),(44,"Le néon et le coin attente"),(45,"Le mur tropical"),(42,"Le coin attente"),(46,"L'entrée du salon")]),
]
def im(x,n):
    f=x if isinstance(x,str) else K[x]
    i=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    if isinstance(x,str): i=i.crop((0,0,i.width,int(i.height*.93)))
    i.thumbnail((1100,1400)); i.save(n,quality=86)
e=html.escape; pg=[]; n=0; tot=sum(len(s[2]) for s in SEC)
ids=[x for s in SEC for x,_ in s[2]]; assert len(ids)==len(set(ids))
im(43,'cov.jpg')
for t,p,L in SEC:
    for q in range(0,len(L),4):
        c=''
        for x,nm in L[q:q+4]:
            n+=1; im(x,f'p{n}.jpg'); c+=f'<figure><div><img src="p{n}.jpg"></div><figcaption><i>{n:02d}</i>{e(nm)}</figcaption></figure>'
        pg.append(f'<section><header><h2>{e(t)}</h2><p>{e(p)}</p></header><main class="n{len(L[q:q+4])}">{c}</main></section>')
css=f"""@font-face{{font-family:D;src:url(file://{F}InterDisplay-Bold.otf)}}@font-face{{font-family:B;src:url(file://{F}InterDisplay-Black.otf)}}
@page{{size:A4;margin:0}}*{{margin:0;box-sizing:border-box}}body{{font-family:D;color:#2a1216}}
section{{width:210mm;height:296.8mm;padding:12mm;break-after:page;background:#f7f3ee;overflow:hidden}}section:last-child{{break-after:auto}}
header{{height:22mm}}h2{{font:9mm B;letter-spacing:-.02em;color:#6e1023}}header p{{font-size:4mm;margin-top:1.5mm}}
main{{display:grid;grid-template-columns:90mm 90mm;gap:5mm 6mm}}figure div{{width:90mm;height:115mm;display:flex;align-items:flex-end;justify-content:center}}
figure img{{max-width:90mm;max-height:115mm;border-radius:3mm}}figcaption{{font-size:4.4mm;margin-top:2mm;height:6mm;text-align:center}}figcaption i{{font-style:normal;color:#b3263f;margin-right:2mm}}
main.n1{{grid-template-columns:186mm}}main.n1 figure div{{width:186mm;height:225mm;align-items:center}}main.n1 img{{max-width:186mm;max-height:225mm;width:100%;height:100%;object-fit:contain}}
.c{{background:#6e1023;color:#fff;padding:18mm}}.c img{{width:174mm;height:170mm;object-fit:cover;border-radius:4mm}}.c h1{{font:19mm/1 B;letter-spacing:-.03em;margin:14mm 0 5mm}}.c p{{font-size:5.4mm;line-height:1.5}}"""
cov=f'<section class="c"><img src="cov.jpg"><h1>Kadio Coiffure</h1><p>Catalogue des coiffures, {tot} photos du salon<br>615 Antoinette-Robidoux, Longueuil<br>514 919-5970 · kadiocoiffure.com</p></section>'
open('i.html','w').write(f'<meta charset=utf-8><style>{css}</style>{cov}{"".join(pg)}'); print(tot,len(pg)+1)
