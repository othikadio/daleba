import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageChops
from multiprocessing import Pool
def a(i):
    im=Image.open(f'A/{i:03d}.jpg').convert('RGB');m=Image.open(f'Am/{i:03d}.png').resize((1080,1920),3)
    m=m.point(lambda v:0 if v<50 else min(255,int((v-50)*255/190)))
    if 52<=i<=122:  # pot en verre qui touche la tete a droite
        d=(i-100)*.27;q=[(376,206),(384,216),(396,230),(408,247),(418,266),(428,290),(436,320),(540,320),(540,150),(376,150)]
        k=Image.new('L',(1080,1920),0);ImageDraw.Draw(k).polygon([(x*2+2,(y+d)*2) for x,y in q],fill=255)
        m=ImageChops.subtract(m,k.filter(ImageFilter.GaussianBlur(3)))
    im.save(f'W/b/{i:03d}.jpg',quality=88);o=im.copy();o.putalpha(m);o.save(f'W/f/{i:03d}.webp',quality=90,method=1)
def t(i): Image.open(f'T/{i:03d}.jpg').save(f'W/t/{i:03d}.jpg',quality=92)
with Pool(4) as p: p.map(a,range(1,218));p.map(t,range(1,71))
