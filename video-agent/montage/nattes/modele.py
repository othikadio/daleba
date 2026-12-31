import cv2,numpy as np,os
from PIL import Image
B=.4615;f=lambda b:int(round(b*B*30));a,b,c,d=f(13),f(23),f(28),f(32);W,H=1080,1920
os.makedirs('om',exist_ok=True);[os.remove('om/'+x) for x in os.listdir('om')]
R=lambda i,p:os.link(p,f'om/{i:04d}.jpg') if p[0]!='/' else open(f'om/{i:04d}.jpg','wb').write(open(p,'rb').read())
for i in range(a): R(i,f'qs/{204+i:04d}.jpg')
for i in range(a,b): R(i,f'qc/{450+i-a:04d}.jpg')
last=cv2.imread(f'qc/{450+b-a-1:04d}.jpg').astype(np.float32)/255;s0=cv2.resize(last,(270,480),interpolation=cv2.INTER_AREA)
lg=Image.open('/home/user/daleba/public/assets/logo-kadio-blanc.png').convert('RGBA');lg=lg.crop(lg.getbbox());ss=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x)))
for i in range(b,c):
    u=(i-b)/30;q=ss(u/.5);o=(last*(1-q)+cv2.resize(cv2.GaussianBlur(s0,(0,0),1+10*q),(W,H))*q)*(1-.66*q);w=int(760*(1+.008*u));h=int(lg.height*w/lg.width);A=np.asarray(lg.resize((w,h),3),np.float32)/255
    m=np.zeros((H,W),np.float32);x,y=540-w//2,930-h//2;m[y:y+h,x:x+w]=A[...,3];m=m[...,None]*ss((u-.1)/.45);o=o*(1-m)+m*np.array([.96,.985,1],np.float32);cv2.imwrite(f'om/{i:04d}.jpg',(o.clip(0,1)*255+.5).astype(np.uint8),[1,96])
for i in range(c,d): R(i,'/home/user/daleba/video-agent/exports/kadio-nattes-couverture.jpg')
print(a,b,c,d,d/30)
