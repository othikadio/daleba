import cv2,numpy as np,sys,os,glob
from PIL import Image
cv2.setNumThreads(1);W,H,F=1080,1920,30;B=.5175
# source, début, temps, vitesse, zoom début→fin, centre x,y, entrée
P=[('b2.8',.06,4,.5,1.85,2.15,.10,.74,''),
('a',.25,2,1,1.18,1.32,.52,.42,'flash'),('a',1.0,1,1,2.3,2.5,.50,.40,'punch'),('b',4.2,1,1,1.7,1.8,.12,.72,'punch'),('a',3.75,1,1,1.6,1.7,.10,.74,'whip'),('b',.9,1,1,2.2,2.35,.60,.50,'punch'),('a',5.6,2,1,1.10,1.22,.45,.50,'whip'),
('c',6.4,2,1,1.22,1.32,.44,.62,'flash'),('c',1.0,1,1,1.75,1.9,.40,.42,'punch'),('c',16.45,1,1,2.0,2.1,.56,.80,'punch'),('c',12.9,2,1,1.32,1.5,.46,.60,'whip'),('c',4.6,1,1,1.7,1.8,.36,.50,'punch'),('c',15.08,1,1,1.8,1.95,.46,.60,'punch'),('c',8.9,2,1,1.55,2.0,.44,.60,'whip'),('c',17.6,4,.98,1.14,1.24,.50,.52,'flash')]
T=[0]
for p in P: T.append(T[-1]+p[2]*B)
LG=T[-1];DUR=LG+5*B;N=int(DUR*F)
ss=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x)))
def src(s,t):
    if s in 'abc': d,r,k='f'+s,30,None
    else: d,r='fs/'+s,60
    n=len(os.listdir(d));f=f'{max(1,min(n,1+int(round(t*r)))):03d}.jpg';d='hc' if s=='c' and os.path.exists('hc/'+f) else d;im=cv2.imread(f'{d}/{f}')[...,::-1];return (im if im.shape[1]==1440 else cv2.resize(im,(1440,2560),interpolation=cv2.INTER_CUBIC)).astype(np.float32)/255
def grade(o,s):
    o=o*(np.array([1.03,1.0,.97],np.float32) if s[0]!='c' else np.array([1.02,.99,1.0],np.float32))*1.04
    l=o@np.array([.3,.59,.11],np.float32);o=l[...,None]+(o-l[...,None])*1.10
    c=o.clip(0,1);o=c*.45+.55*(c*c*(3-2*c));return o.clip(0,1)
def flou(im):  # personne en arrière-plan
    m=np.zeros((H,W),np.float32);cv2.ellipse(m,(1040,340),(95,190),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),22)[...,None];return im*(1-m)+cv2.GaussianBlur(im,(0,0),34)*m
def plan(i,t):
    s,a,b,v,z0,z1,cx,cy,e=P[i];u=t-T[i];d=b*B;q=u/d;im=src(s,a+u*v)
    z=z0+(z1-z0)*ss(q)*1.0;cyy=cy
    if e=='punch': z*=1+.10*np.exp(-u*16)
    if e=='flash': z*=1+.16*np.exp(-u*11)
    dx=0
    if e=='whip': dx=.9*np.exp(-u*24)
    if i+1<len(P) and P[i+1][8]=='whip' and d-u<.10: dx=-.55*((.10-(d-u))/.10)**2
    w,h=W/z,H/z;x=min(max(cx*W-w/2,0),W-w);y=min(max(cyy*H-h/2,0),H-h)
    if s=='c': y=max(y,(.155 if a<17 else .10)*H);y=min(y,H-h)
    g=1.75*0+z*.75;M=np.float32([[g,0,-x*z+dx*W],[0,g,-y*z]]);o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4 if z>1.33 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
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
