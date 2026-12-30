"""GAIN=x python3 mixer.py <images|noir> <voix2.wav> <V.json> <musique m614> <sortie> : la montee (69,85 s) tombe sur l'apparition du logo (ligne 5)"""
import subprocess,sys,os,json
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../../premium/no_o5/sfx/';im,vo,vj,mu,dst=sys.argv[1:];V=json.load(open(vj));c=lambda i,k=0:V[i]['c'][k];END=V[16]['e']+2.6;K=V[5]['e']+.05;S=lambda i:V[i]['s']-.12
E=[('woosh-air',.3,-18),('neon_flick',1.1,-19),('chime',c(0)+.6,-22)]
for i in(1,2,3,4,6,8,9,10,11,12,13,14,15): E.append(('whoosh-fast' if i%2 else 'swoosh-wind',S(i)-.3,-17))
for i in(1,2,9): E.append(('woosh-air',S(i+1)-1.2,-20))
E+=[('cut_hit_sub',c(3)+.35,-14),('pop-hard',c(4),-20),('pop-hard',c(4,1),-20),('swoosh-wind',K-1.2,-13),('whoosh-cine',K-.65,-11),('cut_hit_sub',K,-7),('sparkle',K+.5,-17),
('pop-hard',c(6)+1.2,-20),('pop-hard',S(7)+.1,-20),('sweep-small',c(7,1)-.2,-24),('sweep-small',c(7,2)-.2,-24),('whoosh-fast',c(8,2)-.15,-18),('whoosh-fast',c(8,3)-.15,-18),*[('pop-bubble',S(10)+.35+j*.14,-24) for j in range(6)],('notif-positive',c(10,1)+.2,-17),
*[('pop-bubble',S(11)+.8+j*.25,-26) for j in range(10)],('neon_flick',c(11,1)-.2,-21),('sparkle',V[12]['n']+.7,-18),('cut_hit_sub',V[12]['n']+.75,-15),*[('sweep-small',c(13)+j*.72,-22) for j in range(1,6)],*[('pop-bubble',S(14)+.1+j*.09,-24) for j in range(8)],('cut_hit_sub',V[14]['e'],-14),
('pop-hard',c(15),-20),('pop-hard',c(15,1),-20),('chime',c(15,2)+.4,-17),('whoosh-cine',S(16)-.5,-13),('cut_hit_sub',c(16)-.1,-13),('chime',V[16]['e']+.2,-15)]
noir=im=='noir';A=['-f','lavfi','-i',f'color=black:s=108x192:r=30:d={END}'] if noir else ['-framerate','30','-i',im+'/%04d.jpg']
a=['ffmpeg','-v','error','-y',*A,'-ss',str(round(69.85-K,2)),'-t',str(END),'-i',mu,'-i',vo]
f=[f"[1:a]aresample=48000,volume='if(lt(t,{K-.1}),.62,if(lt(t,{K+1.2}),.55,.29))':eval=frame,afade=t=in:d=1,afade=t=out:st={END-1.6}:d=1.6[m]",
"[2:a]aresample=48000,asplit[v0][k];[v0]aformat=channel_layouts=stereo,volume=3[v];[m][k]sidechaincompress=threshold=.015:ratio=10:attack=40:release=500[md]"]
for i,(n,t,g) in enumerate(E): a+=['-i',F+n+'.wav'];f.append(f'[{i+3}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g-6 if n!='cut_hit_sub' or abs(t-K)>.1 else g-3}dB,adelay={int(max(0,t)*1000)}:all=1[e{i}]')
f.append('[md][v]'+''.join(f'[e{i}]' for i in range(len(E)))+f"amix=inputs={len(E)+2}:normalize=0:duration=first,volume={os.environ.get('GAIN','0')}dB,alimiter=limit=.79:level=0:attack=3:release=80[a]")
subprocess.run(a+['-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','15','-preset','ultrafast' if noir else 'fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-t',str(END),'-movflags','+faststart',dst],check=True)
