"""python3 -I voix.py <dossier net> : verifie les 17 lignes, les enchaine, mesure le debut de chaque morceau -> W3/data.js + voix3.wav"""
import sys,json,re,os,difflib,subprocess,glob,wave
from faster_whisper import WhisperModel
import numpy as np
N=sys.argv[1]+'/';SR=48000;SP=1.04;TX=json.load(open(N+'v2/texte.json'))
# morceaux dont on a besoin de l'instant (mots de debut), pause avant la ligne
C={1:["sans quitter"],2:["sans renoncer"],4:["et les clients"],7:["Moins","Des réservations"],8:["chez vous","chez un professionnel","ou dans"],10:["De nouveaux"],11:["La crédibilité"],13:["parce que"],15:["ou rejoindre","rendez-vous sur"],16:["La liberté","la confiance"]}
KEY={5:"Kadyo",12:"soixante"};GAP={0:.7,1:.45,3:.45,5:.5,6:1.35,9:.5,13:.6,14:.5,16:.75}
nz=lambda s:re.sub(r"[^a-z0-9à-ÿœ]","",s.lower().replace("75%","soixantequinzepourcent"))
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
def dec(f,r,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(r),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
AF=f"atempo={SP},highpass=f=75,afftdn=nr=10:nf=-48,equalizer=f=210:t=q:w=1:g=1.8,equalizer=f=420:t=q:w=1.2:g=-1.5,equalizer=f=3400:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,aexciter=amount=1.3:freq=6500:drive=5,deesser=i=.25,loudnorm=I=-16:TP=-2,aresample=48000"
parts=[];V=[];t=0
for l,txt in enumerate(TX):
    ref=nz(txt);best=None
    for f in sorted(glob.glob(f'{N}v2/{l}_s*.wav')):
        w=[x for s in M.transcribe(dec(f,16000),language='fr',word_timestamps=True)[0] for x in s.words];h=''.join(x.word for x in w);r=difflib.SequenceMatcher(None,ref,nz(h),autojunk=False).ratio()
        print(l,os.path.basename(f),round(r,3),h)
        if best is None or r>best[0]+.004: best=(r,f,w)
    r,f,w=best;a=dec(f,SR,AF);acc=[];c=0;hy=nz(''.join(x.word for x in w));mt=difflib.SequenceMatcher(None,ref,hy,autojunk=False).get_matching_blocks()
    st=[];
    for x in w: st.append(c);c+=len(nz(x.word))
    def at(frag):
        i=ref.index(nz(frag));j=next((b.b+max(0,i-b.a) for b in mt if b.size and b.a+b.size>i),len(hy)-1);k=max(q for q in range(len(w)) if st[q]<=j);return w[k].start/SP
    end_i=mt[-2].b+mt[-2].size;ke=max(q for q in range(len(w)) if st[q]<end_i);e=np.sqrt(np.convolve(a**2,np.ones(960)/960,'same'));on=int(np.where(e>.012)[0][0]);x0=max(0,on-1400);x1=min(len(a),int((w[ke].end/SP+.16)*SR));s=a[x0:x1].copy();n=900;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n)
    t+=GAP.get(l,.26);g=lambda q:round(t+max(0,q-x0/SR),2);V.append(dict(s=round(t,2),e=round(t+len(s)/SR,2),c=[round(t+(on-x0)/SR,2)]+[g(at(z)) for z in C.get(l,[])],**({'n':g(at(KEY[l]))} if l in KEY else {})));parts.append((t,s));t+=len(s)/SR
out=np.zeros(int((t+2.6)*SR),np.float32)
for q,s in parts: k=int(q*SR);out[k:k+len(s)]+=s
v=wave.open(N+'voix3.wav','wb');v.setnchannels(1);v.setsampwidth(2);v.setframerate(SR);v.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes())
json.dump(V,open(N+'V3.json','w'));open(N+'W3/data.js','w').write('const V='+json.dumps(V)+';')
for i,q in enumerate(V): print(i,q)
