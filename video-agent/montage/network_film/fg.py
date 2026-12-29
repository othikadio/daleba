from PIL import Image
from multiprocessing import Pool
import os,sys
N='/tmp/claude-0/s/080754590847/scratchpad/net/'
def f(i):
    i=min(i,150);im=Image.open(f'{N}d2m/{i:03d}.png')
    if im.mode!='RGBA':
        a=im.convert('L').resize((1080,1920));im=Image.open(f'{N}d2/{i:03d}.jpg').convert('RGB');im.putalpha(a)
    return im
def g(i): f(i).save(f'{N}d2f/{i:03d}.webp',quality=88,method=2)
if __name__=='__main__': print(Image.open(N+'d2m/060.png').mode,Image.open(N+'d2m/060.png').size);Pool(3).map(g,range(1,152))
