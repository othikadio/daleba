import subprocess,numpy as np,wave
SR=48000;B=.4615;D=29*B;X=np.zeros((int(D*SR),2),np.float32);S='/home/user/daleba/video-agent/montage/premium/vi_vi5/sfx/'
def ld(p,ss=0,t=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-af',af,'-ar',str(SR),'-ac','2','-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda a:np.sqrt((a**2).mean())+1e-9;db=lambda x:10**(x/20)
m=ld('../mt/m/403.mp3',14.78-2*B,D);k=int(2*B*SR);m[:k]*=db(-20)/rms(m[:k])*db(-3);r=rms(m[k:int(12*SR)]);m[k:]*=db(-16)/r
t=np.arange(len(m))/SR;m*=np.interp(t,[0,.15,D-1.1,D-.05],[0,1,1,0])[:,None];X[:len(m)]+=m
def put(p,at,dur,lv,fi=.03,fo=.08,al=False):
    a=ld(S+p)
    if al: e=np.abs(a).max(1);a=a[max(0,int(np.argmax(e>.25*e.max()))-480):]
    while len(a)<dur*SR and not al: a=np.concatenate([a,a])
    a=a[:int(dur*SR)];n=len(a);a=a*db(lv)/rms(a);g=np.minimum(1,np.minimum(np.arange(n)/(fi*SR),(n-np.arange(n))/(fo*SR)));i=int(at*SR);n=min(n,len(X)-i);X[i:i+n]+=(a*g[:,None])[:n]
T=np.cumsum([0,2,1,.5,.5,1,2,1,.5,.5,1,2,1,.5,.5,1,2,.5,.5,1,.5,.5,1,4])*B
for i in(4,5,9,10,18,21): put('whoosh-fast.wav',max(0,T[i]-.09),.4,-23,.02,.2,True)
put('cut_hit_sub.wav',T[1],.8,-18,.001,.3,True);put('whoosh-cine.wav',T[15]-.5,.95,-22,.2,.3);put('cut_hit_sub.wav',T[15],1,-16,.001,.3,True);put('sparkle.wav',T[17]+.02,1.1,-30,.01,.5,True)
put('cut_hit_sub.wav',T[22],1,-18,.001,.3,True);put('cut_hit_sub.wav',T[23],1,-20,.001,.4,True)
w=wave.open('mix0.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((X/np.abs(X).max()*.7*32767).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:linear=true -ar 48000 mix.wav',shell=True)
