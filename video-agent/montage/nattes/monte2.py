import cv2,numpy as np,sys,os,glob
from PIL import Image
cv2.setNumThreads(1);W,H,F=1080,1920,30;B=.4615
# source, début, temps, vitesse, zoom début→fin, centre x,y, entrée
P=[('b',4.6,2,1.2,1.7,2.5,.12,.75,'',0,0),
('a',.2,1,1,1.15,1.35,.52,.42,'flash',-3,0),('a',4.95,.5,1.3,2.3,2.5,.15,.75,'punch',4,0),('b',5.1,.5,1.3,2.5,2.7,.12,.76,'punch',-4,0),('b',.9,1,1,2.0,2.4,.60,.48,'whip',0,6),('a',1.4,2,6.2,1.02,1.12,.45,.55,'whipv',0,0),
('b',6.2,1,1.3,1.9,2.2,.14,.71,'punch',3,-2),('a',2.0,.5,1,2.7,2.9,.52,.38,'punch',-5,0),('a',.4,.5,1,2.0,2.2,.46,.48,'punch',5,0),('b',7.3,1,1.3,2.4,2.1,.11,.70,'whip',0,0),('b',.2,2,8.2,1.04,1.16,.42,.55,'whipv',0,0),
('a',6.4,1,1.3,2.0,2.4,.17,.72,'punch',-3,2),('b',2.2,.5,1,2.4,2.6,.60,.45,'punch',4,0),('a',5.4,.5,1.3,2.6,2.8,.15,.75,'punch',-4,0),('b',8.0,1,1.2,1.7,2.9,.12,.71,'punch',0,8),
('c',6.4,2,1,1.6,1.22,.44,.62,'flash',0,0),('c',1.0,.5,1,1.8,2.0,.40,.42,'punch',4,0),('c',16.45,.5,1,2.0,2.2,.56,.80,'punch',-3,0),('c',12.9,1,1.8,1.32,1.6,.46,.60,'whip',0,0),('c',4.6,.5,1,1.7,1.9,.36,.50,'punch',-5,0),('c',15.08,.5,1,1.9,2.1,.46,.60,'punch',5,0),('c',8.9,1,1.8,1.5,2.1,.44,.60,'whipv',0,4),('c',17.6,4,.98,1.30,1.14,.50,.52,'flash',0,0)]
T=[0]
for p in P: T.append(T[-1]+p[2]*B)
LG=T[-1];DUR=LG+4*B;N=int(DUR*F)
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
    s,a,b,v,z0,z1,cx,cy,e,r0,r1=P[i];u=t-T[i];d=b*B;q=u/d
    im=src(s,a+u*v) if v<3 else sum(src(s,a+(u+j/90)*v) for j in range(3))/3
    z=z0+(z1-z0)*(q**.8 if q>0 else 0);z*=1+.045*np.exp(-((t/B)%1)*B*13)*(b>=2 or i==0);cyy=cy
    if e=='punch': z*=1+.22*np.exp(-u*15)
    if e=='flash': z*=1+.34*np.exp(-u*10)
    dx=dy=0;nx=P[i+1][8] if i+1<len(P) else ''
    if e=='whipv': dy=-.8*np.exp(-u*24)
    if nx=='whipv' and d-u<.10: dy=.5*((.10-(d-u))/.10)**2
    zi=0
    if nx in('punch','flash') and d-u<.085: zi=((.085-(d-u))/.085)**2;z*=1+.22*zi
    rot=(r0+(r1-r0)*q if r1 else r0*np.exp(-u*9))+ (5*np.exp(-u*14)*(1 if i%2 else -1) if e in('punch','flash') else 0)
    if e=='whip': dx=.9*np.exp(-u*24)
    if i+1<len(P) and P[i+1][8]=='whip' and d-u<.10: dx=-.55*((.10-(d-u))/.10)**2
    w,h=W/z,H/z;x=min(max(cx*W-w/2,0),W-w);y=min(max(cyy*H-h/2,0),H-h)
    if s=='c': y=max(y,(.155 if a<17 else .10)*H);y=min(y,H-h)
    g=z*.75;rr=abs(np.deg2rad(rot));c0=1+1.05*np.sin(rr);R=cv2.getRotationMatrix2D((W/2,H/2),rot,c0);M=np.float32(R@np.array([[g,0,-x*z+dx*W],[0,g,-y*z+dy*H],[0,0,1]]));o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4 if z>1.33 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
    o=grade(o,s);bl=cv2.GaussianBlur(o,(0,0),1.2+.5*z);o=(o+(.35+.2*(z-1))*(o-bl)).clip(0,1)
    k=int(abs(dx)*330)
    if k>4: o=cv2.blur(o,(k,1))
    k=int(abs(dy)*420)
    if k>4: o=cv2.blur(o,(1,k))
    kz=max(zi,np.exp(-u*22) if e in('punch','flash') else 0)
    if kz>.12:
        ac=o.copy()
        for n in range(1,6): ac+=cv2.warpAffine(o,cv2.getRotationMatrix2D((W/2,H/2),0,1+.022*n*kz),(W,H))
        o=ac/6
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
