import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
U = {l.split()[1].split("/")[1][:-4]: l.split()[2] for l in open("img_urls.txt")}
T = "3D animated feature film, smooth natural character animation, same characters and style as the image. {a} Only the speaking character's lips move while talking, perfect lip-sync, natural human voice with real emotion, Quebec French accent, realistic room ambience, no music, no subtitles, no text."
S = {
 "w01": ("s1", 5, 'The woman in the mustard cardigan leans toward her husband holding out her phone and says in French, hopeful and a bit pleading, female voice: "Regarde, juste deux minutes…" The husband keeps eating.'),
 "w03": ("b1", 5, 'The heavyset barbershop owner behind the counter licks his thumb, counts the cash and says in French with a deep, smug male voice, without looking up: "Soixante pour cent pour moi. Comme d\'hab." The young barber stays silent, tense.'),
 "w04": ("b2", 5, 'The young barber looks at the few bills in his hand, jaw clenched, and mutters bitterly in French, low male voice: "Comme d\'hab…" Then he shakes his head.'),
 "w05": ("c1", 5, 'The young woman with braids reads a message on her phone and says in French, exasperated female voice: "Désolée, j\'annule… Encore ?!" The toddler on her hip whimpers.'),
 "w06": ("c2", 5, 'Sitting on the floor among braiding hair packs, the young woman lets her head fall back and sighs, then says in French with a tired female voice: "La troisième cette semaine…"'),
 "w07": ("d1", 5, 'Alone in the dark back room, the young barber scrolls on his phone, his eyes widen and he says quietly in French, male voice, surprised and hopeful: "Mes clients, mon horaire… pour vrai ?"'),
 "w08": ("d2", 5, 'At night on the couch with the toddler asleep on her lap, the young woman reads her phone and whispers in French, female voice, hopeful: "Le dépôt est payé à la réservation ?" A small smile.'),
 "w09": ("e1", 5, 'In the bright salon the barber in the black apron brushes the little boy\'s hair, the boy grins at his new haircut; the barber smiles and says in French, warm friendly male voice: "Et voilà, champion. C\'est réglé dans l\'appli."'),
 "w10": ("e2", 5, 'The woman with braids opens the door; the arriving client smiles, shows her phone and says in French, cheerful female voice: "Pile à l\'heure, comme prévu !" The woman with braids laughs.'),
 "w11": ("s9", 8, 'Night kitchen, the phone on the table lights up. The husband looks at it and asks in French, male voice, curious: "C\'est quoi, ça ?" The woman in the mustard cardigan answers calmly in French, female voice, with a proud smile: "Ma première cliente." The husband smiles warmly and says in French: "Montre-moi ça."'),
}
def go(k):
    im, d, a = S[k]
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/w_{k}.json"
    json.dump({"prompt": T.format(a=a), "image_url": U[im], "resolution": "720p", "duration": d, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "wan/v2.7/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[:160]
with ThreadPoolExecutor(5) as ex:
    for o in ex.map(go, sys.argv[1:] or list(S)): print(o, flush=True)
