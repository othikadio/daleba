"""python3 mixer.py <images> <voix.wav> <T.json> <musique m614> <sortie.mp4> : montee musicale 69,85 s calee sur 40,00 s"""
import subprocess,sys,os,json
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../premium/no_o5/sfx/';im,vo,tj,mu,dst=sys.argv[1:];T=json.load(open(tj))
GAIN=os.environ.get('GAIN','0')
E=[('neon_flick',.3,-19),('woosh-air',4.15,-13),('whoosh-cine',4.6,-14),*[('sweep-small',5+k*.44,-20) for k in range(1,7)],('whoosh-fast',T['1'][2]-.15,-16),('sparkle',T['1'][2]+.4,-20),
('whoosh-cine',9.6,-15),('cut_hit_sub',10.05,-13),('swoosh-wind',10.8,-14),*[('pop-bubble',12.1+i*.13,-24) for i in range(1,12,2)],('chime',12.0,-20),('whoosh-fast',14.7,-15),('woosh-air',15.1,-16),('click',16.75,-13),('sweep-small',17,-17),
*[('whoosh-fast',t-.1,-18) for t in T['3'][1:]],('woosh-air',T['4'][0]-.1,-16),('click',T['4'][0]+1,-13),('chime',T['4'][0]+1.6,-17),('whoosh-cine',24.55,-15),('cut_hit_sub',25,-13),('notif-positive',25.9,-13),('woosh-air',26.6,-19),*[('pop-bubble',27+i*.42,-25) for i in range(12)],
('whoosh-fast',T['5'][2]-.2,-17),('whoosh-cine',T['5'][3]-.4,-15),('swoosh-wind',34.4,-13),('swoosh-wind',36,-16),('sparkle',37.6,-18),('whoosh-cine',39.35,-9),('cut_hit_sub',40,-7),('bass',40,-12),('sparkle',41,-15),('cut_hit_sub',43,-12),('chime',43.35,-17)]
c=['ffmpeg','-v','error','-y','-framerate','30','-i',im+'/%04d.jpg','-ss','29.85','-t','45','-i',mu,'-i',vo]
f=["[1:a]aresample=48000,volume='if(lt(t,34),1.5,if(lt(t,39.7),1.5-(t-34)*.03,1.05))':eval=frame,afade=t=in:d=1,afade=t=out:st=43.9:d=1.1[m]",
"[2:a]aresample=48000,asplit[v0][k];[v0]aformat=channel_layouts=stereo,aecho=1:.18:38|61:.12|.08,volume=2.7[v];[m][k]sidechaincompress=threshold=.02:ratio=6:attack=40:release=450[md]"]
for i,(n,t,g) in enumerate(E): c+=['-i',F+n+'.wav'];f.append(f'[{i+3}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(max(0,t)*1000)}:all=1[e{i}]')
f.append('[md][v]'+''.join(f'[e{i}]' for i in range(len(E)))+f'amix=inputs={len(E)+2}:normalize=0:duration=first,volume='+GAIN+'dB,alimiter=limit=.79:level=0:attack=3:release=80[a]')
subprocess.run(c+['-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-t','45','-movflags','+faststart',dst],check=True)
