import sys,json,math,os
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=720,1280,24;DUR=27.6;N=int(DUR*FPS)
T=dict(feu=.7,w=3.7,c=8.0,b=11.2,m=17.4,noir=22.75,logo=23.45)
SUB=[(1.1,2.1,"On me dit souvent"),(2.1,3.4,"que j’ai des mains magiques."),(3.9,5.9,"Pourtant, il n’y a que de l’eau,"),(5.7,6.65,"des plantes,"),(6.65,8.5,"et ce que nos mères\nnous ont appris."),(10.7,12.45,"Ce que tu vois en une seconde,"),(12.45,14.7,"mes mains ont mis des années\nà l’apprendre."),(15.6,16.75,"Mais le vrai tour,"),(16.75,18.0,"il n’est pas dans les cheveux."),(18.0,20.6,"Il est là,\nquand elle se regarde."),(21.4,22.75,"Ce n’est pas de la magie.")]
def ss(x): x=max(0.,min(1.,x));return x*x*(3-2*x)
C={}
def rd(p):
    if p not in C: C[p]=cv2.imread(p,-1)[...,[2,1,0,3]].astype(np.float32)/255
    return C[p]
def plate(n):
    k='L'+n
    if k not in C:
        a=rd(f'r/{n}.png');c=np.zeros((H,W,4),np.float32);c[H-a.shape[0]:]=a;C[k]=c
    return C[k]
def patch(base,name,x0,y0,al=1):
    g=lambda q:cv2.imread(f'r/{q}.png',-1)[...,[2,1,0,3]].astype(np.float32)/255
    if os.path.exists(f'r/{name}.png'): a=g(name)
    else: k=int(name[1:]);a=(g(f'{name[0]}{k-1:03d}')+g(f'{name[0]}{k+1:03d}'))/2
    h,w=a.shape[:2];m=np.zeros((h,w),np.float32);m[8:-8,8:-8]=1
    if x0+w>=W: m[8:-8,8:]=1
    m=cv2.GaussianBlur(m,(0,0),3)[...,None]*al;b=base.copy();r=b[y0:y0+h,x0:x0+w];b[y0:y0+h,x0:x0+w]=r*(1-m)+a*m;return b
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
FX,FY=136,717
def flk(t): return 1+.035*math.sin(t*9.1)+.03*math.sin(t*14.7+1)+.02*math.sin(t*23.3+2)
def lum(t):
    a=ss((t-T['feu'])/.55)
    if t>T['noir']: a*=1-ss((t-T['noir'])/.28)
    return a
def bgimg():
    b=cv2.resize(cv2.imread('d6/001.png')[...,::-1],(936,1664))[30:1310,140:860].astype(np.float32)/255
    b=cv2.GaussianBlur(b,(0,0),26)**1.6*np.array([.30,.19,.12],np.float32);return b
BG=bgimg();NP=len([f for f in os.listdir('pim')])
D=np.exp(-(np.hypot(xx-150,yy-700)/620)**2*1.3);GL=np.exp(-(np.hypot(xx-FX,yy-690)/170)**1.1)[...,None]*np.array([1,.5,.16],np.float32)
def person(t):
    P=6.4;u=(t%P)/P;u=(1-math.cos(2*math.pi*u))/2;i=1+int(round(u*(NP-1)))
    a=cv2.imread(f'pi/{i:03d}.png')[...,::-1].astype(np.float32)/255;m=cv2.imread(f'pim/{i:03d}.png',0).astype(np.float32)/255
    M=np.float32([[1.3*a.shape[1]/720 if 0 else 1.3,0,-140],[0,1.3,-30]])
    return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC).clip(0,1),cv2.warpAffine(m,M,(W,H)).clip(0,1)[...,None]
COR=json.load(open('cor.json'))
def client(fg,k,t):
    q=np.float32(COR[k]); 
    if (q[1]-q[0])[0]<=4: return fg
    i=1+min(118,int((t-T['m'])*24*.8)) ;c=cv2.imread(f'd3/{i:03d}.png')[...,::-1].astype(np.float32)/255
    c=c[70:640,90:660][:,::-1].copy();n=570;src=np.float32([[0,0],[n,0],[n,n],[0,n]])
    Y,X=np.mgrid[0:n,0:n];r=np.hypot(X-n/2,Y-n/2)/(n/2);m=np.clip((.985-r)/.012,0,1).astype(np.float32)
    c=c**1.12*np.array([1.05,.88,.70],np.float32)*(1-.35*r[...,None]**3)*.98
    c+=np.clip(1-abs((X+Y*.45)/n-.42)/.07,0,1)[...,None].astype(np.float32)*.045
    A=cv2.getPerspectiveTransform(src,q);ci=cv2.warpPerspective(c.astype(np.float32),A,(W,H),flags=cv2.INTER_AREA);mm=cv2.warpPerspective(m,A,(W,H))[...,None]
    o=fg.copy();o[...,:3]=o[...,:3]*(1-mm)+ci.clip(0,1)*mm;return o
def table(t):
    f=lambda s:int(round((t-s)*FPS))
    if t<T['w']: b=plate('P1')
    elif t<T['c']:
        k=f(T['w'])
        if k<=97: al=ss(k/10)*(1-ss((k-88)/9)); b=patch(plate('P1') if k<60 else plate('P2'),f'W{k:03d}',140,480,1 if 10<=k<=88 else al)
        else: b=plate('P2')
    elif t<T['b']:
        k=f(T['c']); b=patch(plate('P3'),f'C{k:03d}',140,780) if k<60 else plate('P3'); q=ss((k+1)/14); b=plate('P2')*(1-q)+b*q
    elif t<T['m']:
        k=f(T['b']); b=patch(plate('P3'),f'B{k:03d}',140,940) if k<84 else plate('P4')
    else:
        k=f(T['m']); b=patch(plate('P4'),f'M{k:03d}',390,530) if k<34 else plate('P5'); b=client(b,min(k,33),t)
    return b
def flame(o,t,a):
    if a<=.01: return o
    h=50*a*(1+.10*math.sin(t*8.3)+.07*math.sin(t*13.9));dx=3.2*math.sin(t*3.7)+1.6*math.sin(t*9.7)
    v=(FY+7-yy)/h;vc=np.clip(v,0,1);w=11.5*np.sin(np.pi*vc**.62).clip(0,1)**.9*(1-.25*vc)+.01;c=FX+dx*vc**1.6;d=np.abs(xx-c)/w;ins=((v>0)&(v<1))
    m=np.clip((1-d)*2.6,0,1)*ins;m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.3)[...,None]
    core=np.clip(1-d*1.1,0,1)*np.clip(vc*3-.35,0,1);col=np.stack([np.ones_like(vc),.58+.38*core,.16+.62*core],-1);bl=np.clip(1-vc*5,0,1)[...,None];col=col*(1-bl*.7)+np.array([.25,.35,.95],np.float32)*bl*.55
    return o*(1-m)+col*m
SMK=[]
def frame(n):
    t=n/FPS;g=lum(t);k=g*(flk(t) if g>.5 else 1);im=None
    if t<T['logo']+.5:
        b=BG*(.38+.62*k);p,a=person(t);l=(.16+.16*(1-g)+1.0*D*k)[...,None];pc=p**1.25*l*(np.array([1.12,.80,.55],np.float32)*g+np.array([.62,.60,.62],np.float32)*(1-g))
        o=b*(1-a)+pc*a
        f=table(t)
        if g<1:
            u=plate('P0') if t<5 else plate('P6')
            if t>5: u=client(u,33,t);u[...,:3]*=.8
            f=u*(1-g)+f*g
        fa=f[...,3:];o=o*(1-fa)+f[...,:3]*(1 if g<.5 else .97+.35*(k/g-1)*1)*fa
        o=1-(1-o.clip(0,1))*(1-GL*.5*k).clip(0,1);o=flame(o,t,g)
        if t>T['noir']+.1:
            s=(t-T['noir']-.1);v=(FY-yy);h=260*ss(s/.9)+1;m=np.exp(-((xx-FX-9*np.sin(v/34+s*3)*np.clip(v/90,0,1))/(3+v.clip(0)/28))**2)*((v>0)&(v<h))*np.clip(1-v/h,0,1)*.38*(1-ss((s-.4)/.8));o=o+cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]*np.array([.9,.85,.8],np.float32)
            o*=1-ss((t-T['noir']-.35)/.75)
        vg=1-.45*((np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.35)**2.6)[...,None];o*=vg;o=o.clip(0,1);o=o*.55+.45*(o*o*(3-2*o))*1.04
        z=1+.045*(t/T['noir']) # lent rapprochement
        o=o.clip(0,1).astype(np.float32);M=cv2.getRotationMatrix2D((W/2,H*.62),0,z);M=np.diag([1.5,1.5]).astype(np.float64)@M;o=cv2.warpAffine(o,M,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).clip(0,1)
        bl=cv2.GaussianBlur(o,(0,0),1.6);o=(o+.45*(o-bl)).clip(0,1)
        r=np.random.default_rng(n);o=(o+cv2.resize(r.normal(0,.011,(960,540)).astype(np.float32),(1080,1920))[...,None]).clip(0,1)
        im=Image.fromarray((o*255+.5).astype(np.uint8))
    else: im=Image.new('RGB',(1080,1920))
    if t>T['logo']:
        q=ss((t-T['logo'])/.7);L=Image.new('RGBA',(1080,1920));lg=Image.open('/home/user/daleba/public/assets/logo-kadio-blanc.png').convert('RGBA');lg=lg.crop(lg.getbbox());w=int(700*(1+.03*(t-T['logo'])/4));lg=lg.resize((w,int(lg.height*w/lg.width)),3)
        gl=np.exp(-((np.mgrid[0:192,0:108][1]-54)/46)**2-((np.mgrid[0:192,0:108][0]-92)/30)**2);g2=cv2.resize((gl*q*.42).astype(np.float32),(1080,1920))[...,None]*np.array([.75,.28,.1],np.float32)*255
        im=Image.fromarray((np.asarray(im,np.float32)+g2).clip(0,255).astype(np.uint8)).convert('RGBA');L.paste(lg,(540-w//2,920-lg.height//2));q2=ss((t-T['logo']-.95)/.6)
        if q2>0:
            d=ImageDraw.Draw(L);d.text((540,920+lg.height//2+90),"Ce n’est pas de la magie.",font=ImageFont.truetype('playfair-display-latin-500-italic.ttf',50),anchor='mm',fill=(255,214,184,int(255*q2)));d.text((540,920+lg.height//2+180),"kadiocoiffure.com",font=ImageFont.truetype('instrument-sans-latin-600-normal.ttf',38),anchor='mm',fill=(255,248,240,int(230*q2)))
            
        A=np.asarray(L).copy(); A[...,3]=(A[...,3]*q).astype(np.uint8);im=Image.alpha_composite(im,Image.fromarray(A)).convert('RGB')
    for a,b,s in SUB:
        if a<=t<b:
            q=ss((t-a)/.14)*(1-ss((t-b+.1)/.1));L=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(L);f=ImageFont.truetype('instrument-sans-latin-600-normal.ttf',56);kw=dict(font=f,anchor='mm',align='center',spacing=14)
            d.multiline_text((540,165),s,fill=(0,0,0,210),**kw);L=Image.fromarray(cv2.GaussianBlur(np.asarray(L),(0,0),9));d=ImageDraw.Draw(L);d.multiline_text((540,160),s,fill=(255,249,241,255),**kw)
            A=np.asarray(L).copy();A[...,3]=(A[...,3]*q).astype(np.uint8);im=Image.alpha_composite(im.convert('RGBA'),Image.fromarray(A)).convert('RGB')
    return im
if __name__=='__main__':
    cv2.setNumThreads(1);out=sys.argv[1];os.makedirs(out,exist_ok=True)
    if '/' in sys.argv[2]: i,k=map(int,sys.argv[2].split('/'));L=range(i,N,k)
    else: L=[int(float(x)*FPS) for x in sys.argv[2].split(',')]
    for n in L: frame(n).save(f'{out}/{n:04d}.jpg',quality=96,subsampling=0)
