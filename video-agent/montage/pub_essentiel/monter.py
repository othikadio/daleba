"""Pub « l'essentiel » : séquences du salon coupées sur le rythme, sans texte ni son d'origine.
usage : python3 monter.py <dossier des sources v1..v7.mp4> <sortie.mp4>"""
import subprocess as sp, sys, os
from concurrent.futures import ThreadPoolExecutor
S, OUT = sys.argv[1:3]; B = os.path.dirname(os.path.abspath(__file__)); P = B + "/../kadio-city/real/"
BEAT, T0, MUS = 2.533 / 4, 10.77, B + "/../premium/music/m476.mp3"
# (source, début, temps, vitesse) ; photo : (fichier, sens du zoom, temps)
PLAN = [("v3", 2.6, 3, 1.25), ("v2", .3, 2, 1), ("b-degrade.jpg", 1, 2), ("v6", 1.2, 2, 1.25), ("v4", 5.1, 3, 1), ("v5", .3, 2, 1.25),
        ("b-profil-barbe.jpg", -1, 2), ("v1", 1, 2, 1.5), ("v3", 12, 2, 1.25), ("b-tresses-contour.jpg", 1, 2), ("v2", 5.2, 2, 1),
        ("v6", 11.5, 2, 1.25), ("v4", 7.2, 3, 1)]
G = "eq=contrast=1.06:saturation=1.1:brightness=0.01,unsharp=5:5:0.5"
def seg(a):
    i, p, n = a; o = f"{S}/seg{i:02d}.mp4"
    if p[0].endswith(".jpg"):
        z = f"1.02+0.08*on/{n}" if p[1] > 0 else f"1.10-0.08*on/{n}"
        inp = ["-i", P + p[0]]; vf = f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30"
    else:
        # v4 : textes incrustés en bas -> on garde les 3/4 du haut
        crop = "crop=iw*0.75:ih*0.75:iw*0.25:0," if p[0] == "v4" else ""
        inp = ["-ss", str(p[1]), "-i", f"{S}/{p[0]}.mp4"]; vf = f"setpts=(PTS-STARTPTS)/{p[3]},fps=30,{crop}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,{G}"
    sp.run(["ffmpeg", "-v", "error", "-y", *inp, "-an", "-vf", vf + ",setsar=1,format=yuv420p", "-frames:v", str(n), "-r", "30", "-threads", "2", "-c:v", "libx264", "-crf", "15", "-preset", "fast", o], check=True); return o
t = 0; jobs = []
for i, p in enumerate(PLAN):
    a = round(t * BEAT * 30); t += p[2]; jobs.append((i, p, round(t * BEAT * 30) - a))
with ThreadPoolExecutor(3) as x: fs = list(x.map(seg, jobs))
D = t * BEAT; open(S + "/l.txt", "w").write("".join(f"file '{f}'\n" for f in fs))
sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", S + "/l.txt", "-ss", str(T0), "-t", f"{D}", "-i", MUS, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
        "-af", f"afade=in:d=0.02,loudnorm=I=-14:TP=-1.5:LRA=11,afade=out:st={D-.7:.2f}:d=0.7", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-map_metadata", "-1", "-movflags", "+faststart", OUT], check=True)
print(round(D, 2), "s")
