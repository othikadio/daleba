import sys
A=sys.argv;s=open('monte.py').read();s=s[:s.index("if __name__")]
exec(s)
# source, début, durée, zoom, x, y, ymin
Q=[('a',.2,3.6,1.10,.48,.46,0),('b',4.3,3.4,1.45,.30,.62,0),('a',4.9,2.9,1.22,.40,.55,0),('c',6.33,3.65,1.24,.44,.62,.155),('c',16.45,3.75,1.14,.50,.55,.10)]
X=.6;S=[0]
for q in Q: S.append(S[-1]+q[2]-X)
LG=S[-1];DUR=LG+X+2.3;N=int(DUR*F)
def vue(i,t):
    n,a,d,z0,cx,cy,ym=Q[i];u=min(max(t-S[i],0),d);z=z0*(1+.025*u/d);im=src(n,a+u);w,h=W/z,H/z
    x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,ym*H),H-h);g=z*.75
    o=cv2.warpAffine(im,np.float32([[g,0,-x*z],[0,g,-y*z]]),(W,H),flags=cv2.INTER_LANCZOS4 if z>1.33 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT);o=grade(o,n);return (o+.32*(o-cv2.GaussianBlur(o,(0,0),1.8))).clip(0,1)
def frame(n):
    t=n/F;L=[i for i in range(len(Q)) if S[i]<=t<S[i]+Q[i][2]]
    if L:
        o=vue(L[0],t)
        if len(L)>1: k=ss((t-S[L[1]])/X);o=o*(1-k)+vue(L[1],t)*k
    else: o=vue(len(Q)-1,LG+X)
    if t<.35: o=o*(.25+.75*ss(t/.35))
    if t>LG:
        u=t-LG;q=ss(u/.9);b=cv2.resize(cv2.GaussianBlur(cv2.resize(o.astype(np.float32),(270,480),interpolation=cv2.INTER_AREA),(0,0),1+10*q),(W,H));o=(o*(1-q)+b*q)*(1-.68*q)
    o=(o*VG).clip(0,1)
    if t>LG+.3:
        q=ss((t-LG-.3)/.8);w=int(740*(1+.008*(t-LG)));h=int(lg.height*w/lg.width);A=np.asarray(lg.resize((w,h),3),np.float32)/255;a=np.zeros((H,W),np.float32);x,y=540-w//2,930-h//2;a[y:y+h,x:x+w]=A[...,3];a=a[...,None]*q
        o=o*(1-a)+a*np.array([1,.985,.96],np.float32);o=o*(1-ss((t-DUR+.4)/.35))
    return Image.fromarray((o.clip(0,1)*255+.5).astype(np.uint8))
os.makedirs(A[1],exist_ok=True)
if '/' in A[2]: i,k=map(int,A[2].split('/'));L=range(i,N,k)
else: L=[int(float(v)*F) for v in A[2].split(',')]
for n in L: frame(n).save(f'{A[1]}/{n:04d}.jpg',quality=96,subsampling=0)
print(N,DUR,LG,S)
