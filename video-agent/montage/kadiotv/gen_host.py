import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
HOST = open("img_urls.txt").read().split()[2]
T = ('3D animated TV show host on a plain solid green chroma key background; the green background stays perfectly flat and unchanged, static camera, waist-up framing kept. '
     'He holds the microphone and speaks energetically to the camera in French with a warm, lively male TV-presenter voice, Quebec French accent, perfect lip-sync, natural expressive gestures. {g} '
     'He says: "{l}" No music, no subtitles, no text.')
G_P = "While talking he turns slightly and points with his free hand toward the upper left of the frame, as if showing something on a big screen beside him, then looks back at the camera."
G_W = "He opens his free arm in a big welcoming gesture."
L = {
 "h0": (G_W, "Bonsoir tout le monde ! Bienvenue chez Kadio Coiffure, à Longueuil !"),
 "h1": (G_P, "Regardez ces knotless : légères, bien nettes, avec des boucles au bout !"),
 "h2": (G_P, "Ici, des nattes collées : des lignes parfaites, du front jusqu'à la nuque."),
 "h3": (G_P, "Et ça ? Un motif tracé à la main. Ça, c'est de l'art !"),
 "h4": (G_P, "Pour les gars : des barrel twists, un dégradé, et une raie dessinée."),
 "h5": (G_P, "Regardez ce contour… net, droit, au millimètre près !"),
 "h6": (G_P, "Et ces locks bordeaux ? Une couleur qui fait tourner les têtes !"),
 "h7": (G_W, "Kadio Coiffure, à Longueuil. Réservez votre place dès maintenant !"),
}
def go(k):
    g, l = L[k]
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/h_{k}.json"
    json.dump({"prompt": T.format(g=g, l=l), "image_url": HOST, "resolution": "720p", "duration": 5, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "wan/v2.7/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[:120]
with ThreadPoolExecutor(4) as ex:
    for o in ex.map(go, sys.argv[1:] or list(L)): print(o, flush=True)
json.dump({k: v[1] for k, v in L.items()}, open("lignes.json", "w"), ensure_ascii=False, indent=1)
