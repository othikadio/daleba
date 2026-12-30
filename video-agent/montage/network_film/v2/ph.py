import json,sys,torch,numpy as np,re
from PIL import Image,ImageOps
src=open('/tmp/claude-0/s/080754590847/scratchpad/net/sr/sr.py').read();exec("import torch.nn as nn,torch.nn.functional as F\n"+src[src.index('class N'):src.index('m=N(32)')]);torch.set_num_threads(2)
S='/tmp/claude-0/s/080754590847/scratchpad/net/';m=N(32);m.load_state_dict(torch.load(S+'sr/x4v3.pth',map_location='cpu',weights_only=True)['params']);m.eval()
C={57:(.60,.93,.62,'h_nattes'),35:(.49,.78,.70,'h_twists'),59:(.53,.60,.90,'s_stitch'),48:(.56,.40,.60,'s_creative'),29:(.52,.83,.86,'ext_apres'),63:(.50,.55,.80,'b_degrade'),32:(.55,.48,.70,'h_croises')}
for i,(x,y,w,n) in C.items():
    p=Image.open(f'{S}../noel/p{i}.png').convert('RGB');q=min(w*p.width,p.height);a=min(max(x*p.width-q/2,0),p.width-q);b=min(max(y*p.height-q/2,0),p.height-q);c=p.crop([int(v) for v in(a,b,a+q,b+q)])
    o=c.resize((1080,1080),3);z=c.resize((560,560),Image.LANCZOS) if c.width>560 else c
    with torch.inference_mode(),torch.autocast('cpu',dtype=torch.bfloat16): r=m(torch.from_numpy(np.asarray(z)).permute(2,0,1)[None].float()/255)
    r=Image.fromarray((r.float().clamp(0,1)[0].permute(1,2,0).numpy()*255).astype('uint8')).resize((1080,1080),Image.LANCZOS);Image.blend(o,r,.5).save(f'{S}W3/i/{n}.jpg',quality=95);print(n,c.size,flush=True)
