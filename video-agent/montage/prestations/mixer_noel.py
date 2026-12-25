"""python3 mixer_noel.py <images> <sortie.mp4> : christmas-dance (120 BPM, montee a 20 s = arrivee des coiffures)"""
import subprocess,sys,os
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../premium/no_o5/sfx/';B=.5;D=20
E=[('woosh-air',0,-13),('chime',1.5*B,-14),('pop-hard',2.5*B,-16),('pop-hard',3*B,-17),('whoosh-fast',8*B-.25,-10),('sparkle',10.2*B,-16),('whoosh-cine',12*B-.55,-12),('cut_hit_sub',12*B,-7),
*[('sweep-small',(14+k)*B,-17) for k in range(9)],('whoosh-fast',23.5*B-.25,-12),*[('pop-bubble',23.5*B+.06*i+.1,-18) for i in range(0,10,2)],('sparkle',23.5*B+1.4,-13),
('whoosh-cine',30*B-.5,-13),('neon_flick',30*B+.1,-14),('cut_hit_sub',32*B,-8),('chime',33*B,-15)]
c=['ffmpeg','-v','error','-y','-framerate','30','-i',sys.argv[1]+'/%04d.jpg','-ss','14.02','-t',str(D),'-i',H+'/../prospects-noel/music/christmas-dance.mp3']
f=[f'[1:a]aresample=48000,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=in:d=0.08,afade=t=out:st={D-1.2}:d=1.2[m]']
for i,(n,t,g) in enumerate(E): c+=['-i',F+n+'.wav'];f.append(f'[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(max(0,t)*1000)}:all=1[e{i}]')
f.append('[m]'+''.join(f'[e{i}]' for i in range(len(E)))+f'amix=inputs={len(E)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]')
subprocess.run(c+['-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-t',str(D),'-movflags','+faststart',sys.argv[2]],check=True)
