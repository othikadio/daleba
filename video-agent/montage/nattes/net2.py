import sys,os,cv2,numpy as np,json
cv2.setNumThreads(1);W,H,F=1080,1920,30;n,out=sys.argv[1],sys.argv[2];N=len(os.listdir('f'+n))
def traj():
    p=f'tr_{n}.npy'
    if os.path.exists(p): return np.load(p)
    T=[[0,0,0]];pr=None
    for i in range(1,N+1):
        g=cv2.resize(cv2.imread(f'f{n}/{i:03d}.jpg',0),(360,640))
        if pr is not None:
            a=cv2.goodFeaturesToTrack(pr,300,.01,8);b,st,_=cv2.calcOpticalFlowPyrLK(pr,g,a,None);k=st[:,0]==1;M,_=cv2.estimateAffinePartial2D(a[k],b[k],ransacReprojThreshold=1.5)
            if M is None: M=np.eye(2,3)
            c=M@np.array([180,320,1.])-np.array([180,320]);T.append([c[0]/360,c[1]/640,np.arctan2(M[1,0],M[0,0])])
        pr=g
    T=np.cumsum(T,0);np.save(p,T);return T
def lisse(T,s=16):
    x=np.arange(-45,46);k=np.exp(-x**2/2/s**2);k/=k.sum();P=np.pad(T,((45,45),(0,0)),mode='edge');return np.stack([np.convolve(P[:,j],k,'valid') for j in range(3)],1)
T=traj();D=lisse(T)-T;D[:,:2]=np.clip(D[:,:2],-.022,.022);D[:,2]=np.clip(D[:,2],-.012,.012)
def img(i):
    p=f'hc/{i:03d}.jpg' if n=='c' and os.path.exists(f'hc/{i:03d}.jpg') else f'f{n}/{i:03d}.jpg';im=cv2.imread(p)
    return (im if im.shape[1]==1440 else cv2.resize(im,(1440,2560),interpolation=cv2.INTER_CUBIC)).astype(np.float32)/255
def frame(i):
    t=(i-1)/F;im=img(i);dx,dy,r=D[i-1]
    if n=='c' and os.environ.get('SERRE'): z=1.42;cy=.262+.5/z;cx=.485
    elif n=='c': z=1.20;k=min(max((t-14.8)/1.8,0),1);k=k*k*(3-2*k);cy=(.158+(.103-.158)*k)+.5/z;cx=.5
    else: z=1.06;cy=cx=.5
    g=z*.75;R=cv2.getRotationMatrix2D((720,1280),-np.degrees(r),1);R=np.vstack([R,[0,0,1]])
    S=np.array([[g,0,W/2-cx*1440*g+dx*W*z],[0,g,H/2-cy*2560*g+dy*H*z],[0,0,1.]]);o=cv2.warpAffine(im,(S@R)[:2],(W,H),flags=cv2.INTER_AREA if g<1 else cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    o=o*np.array([.985,1.0,1.015],np.float32)*1.04 # BGR, un peu plus chaud
    l=(o@np.array([.114,.587,.299],np.float32))[...,None];o=l+(o-l)*1.07;c=o.clip(0,1);o=c*.68+.32*(c*c*(3-2*c))
    l=o@np.array([.114,.587,.299],np.float32);loc=l-cv2.GaussianBlur(l,(0,0),28);fin=l-cv2.GaussianBlur(l,(0,0),1.5);fin=np.sign(fin)*np.maximum(np.abs(fin)-.004,0)
    return ((o+(.16*loc+.75*fin)[...,None]).clip(0,1)*255+.5).astype(np.uint8)
os.makedirs(out,exist_ok=True)
if '/' in sys.argv[3]: a,k=map(int,sys.argv[3].split('/'));L=range(1+a,N+1,k)
else: L=map(int,sys.argv[3].split(','))
for i in L: cv2.imwrite(f'{out}/{i:04d}.jpg',frame(i),[cv2.IMWRITE_JPEG_QUALITY,96])
print(n,N,'correction max',np.abs(D).max(0).round(4))
