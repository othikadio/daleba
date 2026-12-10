import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
K = "/home/user/daleba/video-agent/montage/kadiotv"
A = [l.split()[2] for l in open(K + "/img_urls.txt") if "anchor" in l][0]
T = ('3D animated TV news anchor seated at his news desk on a plain solid green chroma key background; the green background stays perfectly flat and unchanged, static camera, same framing. '
     'He speaks directly to the camera in French with a deep, warm, smooth, articulate male news-anchor voice, Quebec French accent, perfect lip-sync, natural head movements and subtle hand gestures on the desk. {g} '
     'He says: "{l}" No music, no subtitles, no text.')
L = {
 "b0": (6, "Curious look, then a knowing friendly nod.", "Des pellicules et des plaques à la racine ? Kadio Coiffure a la solution."),
 "b1": (5, "Turns slightly as if introducing a live report.", "Chez Kadio, on prépare un soin à l'argile jaune."),
 "b2": (5, "Explains calmly, small hand gesture.", "Elle est appliquée directement sur la racine."),
 "b3": (6, "Confident, counts on his fingers.", "L'argile absorbe le sébum, détache les plaques et apaise le cuir chevelu."),
 "b4": (5, "Impressed, raises his eyebrows, smiles.", "Résultat : des racines propres et des locks légères."),
 "b5": (5, "Warm closing smile, small wave at the end.", "Réservez votre soin à l'argile chez Kadio Coiffure !"),
}
def go(k):
    d, g, l = L[k]
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/arg_{k}.json"
    json.dump({"prompt": T.format(g=g, l=l), "image_url": A, "resolution": "720p", "duration": d, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", K + "/hf2.py", "wan/v2.7/image-to-video", f, f"/home/user/daleba/video-agent/montage/argile/vid/{k}.mp4"], capture_output=True, text=True, cwd=K)
    return k + " " + (r.stdout + r.stderr).strip()[-160:]
json.dump({k: v[2] for k, v in L.items()}, open("/home/user/daleba/video-agent/montage/argile/lignes_anchor.json", "w"), ensure_ascii=False, indent=1)
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(go, sys.argv[1:] or list(L)): print(o, flush=True)
