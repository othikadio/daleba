import subprocess,numpy as np,wave,sys
SR=48000;D=27.6;S='/home/user/daleba/video-agent/montage/premium/vi_vi5/sfx/'
def ld(p,ss=0,t=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-af',af,'-ar',str(SR),'-ac','2','-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
db=lambda x:10**(x/20)
def rms(a): 
    m=np.abs(a).max(1);v=a[m>.02*m.max()];return np.sqrt((v**2).mean())
def fade(a,i=.01,o=.05):
    n=int(i*SR);k=int(o*SR);a[:n]*=np.linspace(0,1,n)[:,None];a[-k:]*=np.linspace(1,0,k)[:,None];return a
def onset(a): e=np.abs(a).max(1);return int(np.argmax(e>.2*e.max()))
V=np.zeros((int(D*SR),2),np.float32);F=V.copy()
def put(B,a,t): i=int(t*SR);n=min(len(a),len(B)-i);B[i:i+n]+=a[:n]
AF='highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=1'
for p,s,t,at in(('0',0,None,1.1),('1',0,None,3.9),('2',0,None,10.7),('3',0,None,15.6),('4',0,1.16,21.4),('4',1.2,.98,23.7)):
    a=fade(ld(f'vo/{p}.wav',s,t,AF),.008,.04);put(V,a*db(-19)/rms(a),at)
def fx(p,at,lv,t=None,i=.005,o=.4,al=True,cut=0):
    a=ld(p,cut);k=max(0,onset(a)-int(.02*SR)) if al else 0;a=a[k:];a=a[:int(t*SR)] if t else a;a=fade(a,i,min(o,len(a)/SR/2));put(F,a*db(lv)/rms(a),at)
fx('s/2590.mp3',.62,-31,2.2,o=.8);fx('s/2826.mp3',4.35,-31,2.75,i=.15,o=.35);fx('s/2352.mp3',8.05,-38,2.6,o=1.4);fx('s/2352.mp3',11.3,-39,3,o=1.4)
fx(S+'swoosh-wind.wav',17.55,-36,1.3);fx('s/2352.mp3',18.3,-37,2.4,o=1.4);fx(S+'woosh-air.wav',22.68,-29);fx(S+'cut_hit_sub.wav',23.42,-27);fx(S+'chime.wav',23.5,-37)
M=ld('s/m168.mp3',4,D);M=M/rms(M)*db(-39);n=len(M);t=np.arange(n)/SR
e=np.interp(t,[0,.8,3,22.6,23.0,24.9,25.6,26.4,27.5,27.6],[.2,1,1,1,.7,1,2,2,0,0])[:,None];M=M*e
X=V.copy();X+=F;X[:n]+=M
out=X/np.abs(X).max()*.6;w=wave.open('mix0.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=9:linear=false -ar 48000 mix.wav',shell=True)
r=lambda a:round(20*np.log10(np.sqrt((a**2).mean())+1e-9),1);b=ld('mix.wav')
for n,x,y in(('voix',4,7.9),('voix',15.7,19.3),('pause',9.0,10.5),('pause',14.6,15.5),('pause',19.9,21.3),('fin',25.2,26.3)): print(n,x,r(b[int(x*SR):int(y*SR)]))
