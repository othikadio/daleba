"""python3 -I voix.py <dossier net> : verifie les prises (faster-whisper), decoupe chaque phrase, la place -> W/data.js + voix.wav"""
import sys,json,re,glob,os,difflib,subprocess
from faster_whisper import WhisperModel
import numpy as np
N=sys.argv[1]+'/';SR=48000
# (ligne, [(premier mot de la phrase, instant vise)])
P={0:[("Ça a commencé doucement",.45),("Un fauteuil",2.15),("Une vision",3.05),("Une ambition",3.95)],1:[("Client après client",5.1),("Coiffure après coiffure",6.45),("Votre confiance nous a fait grandir",7.9)],
2:[("Aujourd'hui, notre vision dépasse les murs de notre salon",10.6)],3:[("La qualité professionnelle",15.4),("Chez vous",17.75),("Chez un professionnel certifié",18.9),("Ou directement au salon",20.6)],
4:[("Vous choisissez",22.2),("Nous veillons à la qualité",23.1)],5:[("Gardez votre indépendance",25.3),("Gagnez en visibilité",27.5),("Développez votre clientèle",29.5),("Bénéficiez de la force d'un réseau",31.7)],
6:[("Nous avançons lentement, mais sûrement",35.35),("La qualité reste notre priorité",37.7)]}
nz=lambda s:re.sub(r"[^a-zà-ÿ]","",s.lower())
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
AF="atempo=1.1,highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-2,aresample=48000"
load=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',AF,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
lo16=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
out=np.zeros(45*SR,np.float32);T={};end=0
for l,ph in P.items():
    ref=nz(''.join(p for p,_ in ph));best=None
    for f in sorted(glob.glob(f'{N}vo/{l}_s*.wav')):
        w=[x for s in M.transcribe(lo16(f),language='fr',word_timestamps=True)[0] for x in s.words];[setattr(x,'start',x.start/1.1) or setattr(x,'end',x.end/1.1) for x in w];r=difflib.SequenceMatcher(None,ref,nz(''.join(x.word for x in w))).ratio();print(l,os.path.basename(f),round(r,3),''.join(x.word for x in w))
        if best is None or r>best[0]+.004: best=(r,f,w)
    r,f,w=best;a=load(f);cum=0;c=0;cuts=[0]          # frontieres : silence le plus calme pres du debut du mot
    e=np.sqrt(np.convolve(a**2,np.ones(960)/960,'same'))
    for p,_ in ph[:-1]:
        cum+=len(nz(p));k=min(range(1,len(w)+1),key=lambda i:abs(len(nz(''.join(x.word for x in w[:i])))-cum));x0=int((w[k-1].end-.18)*SR);x1=int((w[k].start+.18)*SR) if k<len(w) else len(a);x0=max(cuts[-1]+4000,x0);cuts.append(x0+int(np.argmin(e[x0:max(x1,x0+10)])))
    cum+=len(nz(ph[-1][0]));k=min(range(1,len(w)+1),key=lambda i:abs(len(nz(''.join(x.word for x in w[:i])))-cum));cuts.append(min(len(a),int((w[k-1].end+.12)*SR)));T[l]=[]
    for i,(p,t) in enumerate(ph):
        s=a[cuts[i]:cuts[i+1]];q=e[cuts[i]:cuts[i+1]];on=np.where(q>.012)[0];s=s[max(0,on[0]-1400):on[-1]+2800].copy();n=700;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n)
        t=max(t,end+.1);k=int(t*SR);out[k:k+len(s)]+=s[:len(out)-k];end=t+len(s)/SR;T[l].append(round(t,2));print('   %5.2f -> %5.2f  %s'%(t,end,p))
json.dump(T,open(N+'T.json','w'))
import wave
v=wave.open(N+'voix.wav','wb');v.setnchannels(1);v.setsampwidth(2);v.setframerate(SR);v.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes())
q=open(N+'W/qc.json').read()
cue=dict(w1=T[0][1:],w2=T[1][2],w3=T[2][0]+1.2,lieux=T[3][1:],choix=T[4][0],pro=T[5],fin=[41.7,43.0])
open(N+'W/data.js','w').write(f'const QC={q};\nconst CUE={json.dumps(cue)};');print(cue)
