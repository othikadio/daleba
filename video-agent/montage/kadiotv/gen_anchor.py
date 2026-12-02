import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
A = [l.split()[2] for l in open("img_urls.txt") if "anchor" in l][0]
T = ('3D animated TV news anchor seated at his news desk on a plain solid green chroma key background; the green background stays perfectly flat and unchanged, static camera, same framing. '
     'He speaks directly to the camera in French with a deep, warm, smooth, articulate male news-anchor voice, Quebec French accent, perfect lip-sync, natural head movements and subtle hand gestures on the desk. {g} '
     'He says: "{l}" No music, no subtitles, no text.')
L = {
 "a0": (5, "Serious but friendly opening, slight nod.", "Bonsoir. Il est vingt heures, voici le journal de Kadio Coiffure."),
 "a1": (5, "Raises an eyebrow, half-smile.", "À la une ce soir : une épidémie de belles coiffures frappe Longueuil."),
 "a2": (6, "Glances at his paper, then back to camera, impressed.", "Premier sujet : des knotless légères, avec des boucles au bout. C'est magnifique."),
 "a3": (5, "Deadpan, then a tiny smile.", "Des nattes collées si droites… que même les règles d'école sont jalouses."),
 "a4": (5, "Leans in slightly, admiring.", "Sur cette tête, un motif tracé à la main. Les experts parlent d'œuvre d'art."),
 "a5": (6, "Confident, points forward briefly.", "Côté messieurs : barrel twists, dégradé, contour au millimètre. Aucun cheveu n'a dépassé."),
 "a6": (6, "Mock-serious weather-report tone, wags a finger.", "La météo capillaire : risque de frisottis élevé. Protégez vos tresses avec un bonnet."),
 "a7": (5, "Turns slightly as if introducing a live report.", "Et en direct du salon : des mèches bordeaux qui font tourner les têtes."),
 "a8": (6, "Warm closing smile, small wave at the end.", "C'était le journal de Kadio Coiffure. Réservez votre place… et à demain, même heure !"),
}
def go(k):
    d, g, l = L[k]
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/a_{k}.json"
    json.dump({"prompt": T.format(g=g, l=l), "image_url": A, "resolution": "720p", "duration": d, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "wan/v2.7/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[:100]
json.dump({k: v[2] for k, v in L.items()}, open("lignes20h.json", "w"), ensure_ascii=False, indent=1)
with ThreadPoolExecutor(5) as ex:
    for o in ex.map(go, sys.argv[1:] or list(L)): print(o, flush=True)
