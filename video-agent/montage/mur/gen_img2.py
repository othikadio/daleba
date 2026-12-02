import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
U = {l.split()[1].split("/")[1][:-4]: l.split()[2] for l in open("img_urls.txt")}
STY = "Stylized 3D animated feature film still, same art style and the SAME character as the reference image (same face, hair, clothes), cinematic lighting, vertical composition, no text. "
M = "Malik, the young Black barber with short twists, fade, thin mustache, black t-shirt and silver chain"
N = "Nadia, the young Black woman with long knotless braids tied up, lilac hoodie and gold nose stud"
S = {
 "b2": ("b1", f"Close-up of {M} in the barbershop, neon glow, jaw clenched, looking down at the few bills in his hand, frustrated and humiliated."),
 "c2": ("c1", f"{N} sits on the floor of her small home salon among packs of braiding hair, phone in hand, exhausted, the toddler playing behind her, late afternoon light."),
 "d1": ("b1", f"{M} sits alone in the back room of the barbershop on a stool at night, his face lit by his phone screen, eyebrows raised, curious and hopeful."),
 "d2": ("c1", f"Night. {N} on her couch in the dark living room, the toddler asleep on her lap, her face lit by the phone screen, a small hopeful smile."),
 "e1": ("b1", f"A bright, warm, modern hair salon with gold and black decor. {M}, now wearing a black apron with a small gold K logo, finishes a fresh haircut on a smiling young client in the chair; the client holds up his phone. Proud and relaxed."),
 "e2": ("c1", f"Daytime. {N}, smiling and confident, opens the door of her tidy, organized home salon to welcome a smiling client who arrives on time, the client shows her phone. Warm light, the salon is clean now."),
}
def go(k):
    ref, p = S[k]
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/i_{k}.json"
    json.dump({"prompt": STY + p, "image_urls": [U[ref]], "aspect_ratio": "9:16", "resolution": "1k"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "flux-2-pro", f, f"img/{k}.png"], capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(go, sys.argv[1:] or list(S)): print(o, flush=True)
