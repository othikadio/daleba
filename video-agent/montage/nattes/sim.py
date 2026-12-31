import librosa,numpy as np,sys,glob,os
from multiprocessing import Pool
f=librosa.fft_frequencies(sr=22050);B=[(20,60),(60,120),(120,250),(250,1000),(1000,4000),(4000,11000)]
def d(y,sr=22050):
    S=np.abs(librosa.stft(y))**2;T=S.sum()+1e-9;b=np.array([10*np.log10(S[(f>=a)&(f<c)].sum()/T+1e-6) for a,c in B]);m=librosa.feature.mfcc(y=y,sr=sr,n_mfcc=13)[1:];return b,np.r_[m.mean(1),m.std(1)],len(librosa.onset.onset_detect(y=y,sr=sr))/(len(y)/sr)
def g(p):
    try:
        y,_=librosa.load(p,sr=22050,duration=75);R=[]
        for s in range(0,int(len(y)/22050)-14,6):
            z=y[s*22050:(s+14)*22050]
            if np.sqrt((z**2).mean())<.05: continue
            b,m,o=d(z);R.append((round(float(np.abs(b-b0).mean()+np.abs(m-m0).mean()/6+abs(o-o0)*.4),2),s,np.round(b,0).astype(int).tolist(),round(o,1)))
        return min(R)+(round(float(np.atleast_1d(librosa.beat.beat_track(y=y,sr=22050)[0])[0])),os.path.basename(p)) if R else None
    except Exception as e: return None
y,_=librosa.load('r.wav',sr=22050);b0,m0,o0=d(y)
if __name__=='__main__':
    print('modele',np.round(b0),o0);P=glob.glob('m/*.mp3')+glob.glob('../mt/m/*.mp3')
    for r in sorted(x for x in Pool(4).map(g,P,chunksize=1) if x): print(r)
