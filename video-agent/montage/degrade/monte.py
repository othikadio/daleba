import cv2,numpy as np,sys,os,glob
from PIL import Image
cv2.setNumThreads(1);W,H,F=1080,1920,24;B=.4444
# source, début, temps, vitesse, zoom début→fin, centre x,y, entrée
P=[('b1.6',.1,4,.5,1.75,2.05,.70,.50,''),
('a',.12,2,1,1.0,1.07,.5,.45,'flash'),('b',.45,1,1,1.5,1.58,.60,.42,'punch'),('b',2.9,1,1,1.14,1.18,.42,.42,'punch'),
('a',2.45,2,1,1.45,1.6,.66,.45,'whip'),('b',3.6,2,1,1.14,1.2,.42,.42,'punch'),('a',4.55,2,1,1.0,1.06,.5,.42,'whip'),
('a',5.5,2,1,1.6,1.75,.78,.42,'punch'),('b',4.5,1,1,1.35,1.4,.60,.45,'whip'),('b',5.2,1,1,2.0,2.1,.72,.50,'punch'),
('a',1.35,1,1,2.0,2.1,.66,.46,'punch'),('a',3.4,1,1,1.25,1.3,.62,.42,'punch'),('b2.5',.05,2,.6,1.6,1.9,.68,.48,'whip'),
('b',5.9,2,1,2.0,2.0,.52,.30,'punch'),('b',6.5,2,1,1.14,1.22,.42,.42,'punch'),('a6.0',.02,4,.72,1.04,1.2,.52,.42,'whip')]
T=[0]
for p in P: T.append(T[-1]+p[2]*B)
LG=T[-1];DUR=LG+7*B;N=int(DUR*F)
ss=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x)))
def src(s,t):
    if s in 'ab': d,r,k='f'+s,24,None
    else: d,r='fs/'+s,72
    n=len(os.listdir(d));return cv2.imread(f'{d}/{max(1,min(n,1+int(round(t*r)))):03d}.jpg')[...,::-1].astype(np.float32)/255
def grade(o,s):
    if s[0]=='b': o=o*np.array([1.0,.975,1.0],np.float32)
    else: o=o*np.array([1.02,.985,.985],np.float32)
    l=o@np.array([.3,.59,.11],np.float32);o=l[...,None]+(o-l[...,None])*1.10
    c=o.clip(0,1);o=c*.45+.55*(c*c*(3-2*c));return o.clip(0,1)
def flou(im):  # personne en arrière-plan
    m=np.zeros((H,W),np.float32);cv2.ellipse(m,(1040,340),(95,190),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),22)[...,None];return im*(1-m)+cv2.GaussianBlur(im,(0,0),34)*m
def plan(i,t):
    s,a,b,v,z0,z1,cx,cy,e=P[i];u=t-T[i];d=b*B;q=u/d;im=src(s,a+u*v)
    if s[0]=='b': im=flou(im)
    z=z0+(z1-z0)*ss(q)*1.0;cyy=cy
    if i==13: cyy=.27+.13*ss(q)
    if e=='punch': z*=1+.10*np.exp(-u*16)
    if e=='flash': z*=1+.16*np.exp(-u*11)
    dx=0
    if e=='whip': dx=.9*np.exp(-u*24)
    if i+1<len(P) and P[i+1][8]=='whip' and d-u<.10: dx=-.55*((.10-(d-u))/.10)**2
    w,h=W/z,H/z;x=min(max(cx*W-w/2,0),W-w);y=min(max(cyy*H-h/2,0),H-h)
    if s[0]=='b' and z<1.3: x=min(x,W*.955-w) if W*.955-w>0 else 0
    M=np.float32([[z,0,-x*z+dx*W],[0,z,-y*z]]);o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4 if z>1.02 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    o=grade(o,s);bl=cv2.GaussianBlur(o,(0,0),1.2+.5*z);o=(o+(.35+.2*(z-1))*(o-bl)).clip(0,1)
    k=int(abs(dx)*330)
    if k>4: o=cv2.blur(o,(k,1))
    if e=='flash': f=.75*np.exp(-u*13);o=o+(1-o)*f
    return o
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=1-.30*(np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.3)[...,None]**2.4
lg=Image.open('/home/user/daleba/public/assets/logo-kadio-blanc.png').convert('RGBA');lg=lg.crop(lg.getbbox())
def frame(n):
    t=n/F
    if t<LG:
        i=max(k for k in range(len(P)) if T[k]<=t+1e-6);o=plan(i,t)
        if i==0: o=o*(.55+.45*ss(t/.5))
    else:
        u=t-LG;o=plan(len(P)-1,LG-.001);q=ss(u/.45);s=cv2.resize(o,(270,480),interpolation=cv2.INTER_AREA);s=cv2.GaussianBlur(s,(0,0),1+11*q);o=o*(1-q)+cv2.resize(s,(W,H))*q;o=o*(1-.68*q)
    o=(o*VG).clip(0,1)
    if t>=LG:
        u=t-LG;q=ss((u-.05)/.35);w=int(760*(1+.10*np.exp(-u*7)+.012*u));h=int(lg.height*w/lg.width);A=np.asarray(lg.resize((w,h),3),np.float32)/255;x,y=540-w//2,930-h//2
        a=np.zeros((H,W),np.float32);a[y:y+h,x:x+w]=A[...,3];gl=cv2.GaussianBlur(cv2.resize(a,(270,480)),(0,0),7);gl=cv2.resize(gl,(W,H))[...,None]*np.array([1,.55,.28],np.float32)*.55*q
        o=1-(1-o)*(1-gl.clip(0,1));a=a[...,None]*q;o=o*(1-a)+a*np.array([1,.985,.96],np.float32);o*=1-ss((t-DUR+.35)/.3)
    return Image.fromarray((o.clip(0,1)*255+.5).astype(np.uint8))
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    if '/' in sys.argv[2]: i,k=map(int,sys.argv[2].split('/'));L=range(i,N,k)
    elif sys.argv[2]=='mid': L=[int((T[i]+.55*P[i][2]*B)*F) for i in range(len(P))]+[int((LG+1.3)*F)]
    for n in L: frame(n).save(f'{sys.argv[1]}/{n:04d}.jpg',quality=96,subsampling=0)
    print(N,DUR,LG)
