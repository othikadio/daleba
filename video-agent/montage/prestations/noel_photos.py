"""python3 noel_photos.py <dossier p*.png> <W/i> : cadrages carres des coiffures (numeros du catalogue)"""
import sys
from PIL import Image
N,W=sys.argv[1:3]
C={57:(.60,.93,.62),35:(.49,.78,.70),59:(.53,.60,.90),48:(.56,.40,.60),29:(.52,.83,.86),54:(.565,.33,.42),63:(.50,.55,.80),71:(.56,.66,.86),32:(.55,.48,.70),31:(.60,.44,.74)}
for i,(x,y,w) in C.items():
    p=Image.open(f'{N}/p{i}.png').convert('RGB');q=min(w*p.width,p.height)
    a=min(max(x*p.width-q/2,0),p.width-q);b=min(max(y*p.width-q/2,0),p.height-q)
    p.crop([int(v) for v in(a,b,a+q,b+q)]).resize((760,760),3).save(f'{W}/{i}.jpg',quality=93)
