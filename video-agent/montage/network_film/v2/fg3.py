from PIL import Image
from multiprocessing import Pool
import os
N='/tmp/claude-0/s/080754590847/scratchpad/net/'
MD={'d2':'h/d2m','k4':'k4m','k5':'k5m'}
def g(a):
    k,i=a;m=f'{N}{MD[k]}/{i:03d}.png';o=f'{N}h/{k}f/{i:03d}.webp';j=f'{N}h/{k}/{i:03d}.jpg'
    if os.path.exists(o) or not os.path.exists(j): return
    if not os.path.exists(m): m=f'{N}{MD[k]}/{i-1:03d}.png'
    if not os.path.exists(m): m=m.replace(f'{i-1:03d}',f'{i+1:03d}')
    im=Image.open(j).convert('RGB');im.putalpha(Image.open(m).convert('L').resize(im.size,3));im.save(o,quality=93,method=1)
if __name__=='__main__':
    for k in MD: os.makedirs(N+f'h/{k}f',exist_ok=True)
    Pool(2).map(g,[(k,i) for k in MD for i in range(1,151)],chunksize=8)
