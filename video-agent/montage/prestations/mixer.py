"""python3 mixer.py <dossier images> <sortie.mp4> : musique + effets cales sur les temps (123 BPM)"""
import subprocess,sys,os
H=os.path.dirname(os.path.abspath(__file__));P=H+'/../premium';F=P+'/no_o5/sfx/';B=60/123;D=28*B
E=[('woosh-air',0,-13),('pop-hard',2*B,-15),('pop-bubble',3*B,-14),('pop-bubble',3.5*B,-15),('whoosh-fast',8*B-.25,-9),('sweep-small',9*B,-15),
('whoosh-cine',12*B-.55,-12),('cut_hit_sub',12*B,-6),*[('pop-bubble',(12+k-1)*B,-15) for k in(4,4.5,5)],('pop-long',16*B,-15),('shutter',17.5*B,-15),('shutter',17.75*B,-16),('neon_flick',18*B,-14),
('whoosh-fast',20*B-.25,-10),('cut_hit_sub',22*B,-8),('pop-hard',23*B,-14),('chime',23.6*B,-17)]
c=['ffmpeg','-v','error','-y','-framerate','30','-i',sys.argv[1]+'/%04d.jpg','-ss','28.08','-t',str(D),'-i',P+'/music/m130.mp3']
f=[f'[1:a]aresample=48000,volume=-3dB,afade=t=out:st={D-.35}:d=0.35[m]']
for i,(n,t,g) in enumerate(E): c+=['-i',F+n+'.wav'];f.append(f'[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(max(0,t)*1000)}:all=1[e{i}]')
f.append('[m]'+''.join(f'[e{i}]' for i in range(len(E)))+f'amix=inputs={len(E)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]')
subprocess.run(c+['-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-t',str(D),'-movflags','+faststart',sys.argv[2]],check=True)
