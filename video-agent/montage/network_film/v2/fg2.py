from PIL import Image
from multiprocessing import Pool
import os,sys
N='/tmp/claude-0/s/080754590847/scratchpad/net/'
def g(a):
    k,i=a;m=f'{N}{k}m/{i:03d}.png';o=f'{N}{k}f/{i:03d}.webp'
    if not os.path.exists(m) or os.path.exists(o): return
    im=Image.open(f'{N}{k}/{i:03d}.jpg').convert('RGB');im.putalpha(Image.open(m).convert('L').resize((1080,1920),3));im.save(o,quality=88,method=2)
if __name__=='__main__':
    for k in('k4','k5'): os.makedirs(N+k+'f',exist_ok=True)
    Pool(2).map(g,[(k,i) for k in('k4','k5') for i in range(1,151)])
