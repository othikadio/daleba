"""python -I sr.py <mp4> <sortie> <a> <b> <largeur> <fils> : super-resolution Real-ESRGAN (general x4v3) des images a..b"""
import sys,torch,torch.nn as nn,torch.nn.functional as F,numpy as np,subprocess,time,os
from PIL import Image
f,o,a,b,W,th=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]);torch.set_num_threads(th);S=os.path.dirname(os.path.abspath(__file__))
class N(nn.Module):
    def __init__(s,c):
        super().__init__();L=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
        for _ in range(c): L+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
        L.append(nn.Conv2d(64,48,3,1,1));s.body=nn.ModuleList(L);s.u=nn.PixelShuffle(4)
    def forward(s,x):
        y=x
        for l in s.body:y=l(y)
        return s.u(y)+F.interpolate(x,scale_factor=4,mode='nearest')
m=N(32);d=torch.load(S+'/x4v3.pth',map_location='cpu',weights_only=True);m.load_state_dict(d.get('params',d.get('params_ema')));m.eval();os.makedirs(o,exist_ok=True)
sc=float(os.environ.get('IN','1'));w,h=int(720*sc)//2*2,int(1280*sc)//2*2;H=W*16//9
p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf',f'fps=30,scale={w}:{h}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);i=0;t=time.time()
while True:
    r=p.stdout.read(w*h*3)
    if len(r)<w*h*3 or i>=b: break
    i+=1
    if i<a: continue
    q=f'{o}/{i:03d}.jpg'
    if os.path.exists(q): continue
    x=torch.frombuffer(bytearray(r),dtype=torch.uint8).view(h,w,3).permute(2,0,1)[None].float()/255
    with torch.inference_mode(), torch.autocast('cpu',dtype=torch.bfloat16,enabled=os.environ.get('BF')=='1'): y=m(x)
    y=(y.float().clamp(0,1)[0].permute(1,2,0).numpy()*255).round().astype('uint8');Image.blend(Image.fromarray(np.frombuffer(r,np.uint8).reshape(h,w,3)).resize((W,H),Image.LANCZOS),Image.fromarray(y).resize((W,H),Image.LANCZOS),.68).save(q,quality=95,subsampling=0);print(i,round(time.time()-t,1),flush=True);t=time.time()
p.kill()
