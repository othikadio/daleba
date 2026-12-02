import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
U = {l.split()[1].split("/")[1][:-4]: l.split()[2] for l in open("img_urls.txt")}
STY = "3D animated feature film, smooth natural character animation, expressive faces, same characters and style as the image, cinematic lighting, no text, no subtitles. "
S = {
 "v02": ("s3", 6, "Close-up of the woman at the night kitchen table. She lowers her phone and says one short sentence quietly with a hurt look (mouth moves for about 1.5 seconds at the start), then she looks down silently while an off-screen voice answers. Her eyes glisten."),
 "v03": ("s4", 6, "The heavy stone wall in the middle of the table grows taller block by block with dust falling, the camera slowly pushes in; the woman steps back and looks up at it in shock, the husband on the other side keeps looking at his phone. Nobody speaks."),
 "v04": ("s5", 5, "The woman alone against the huge cold stone wall in blue moonlight presses her palm on the stones, takes a breath and whispers a short sentence (lips move briefly), then looks up with determination."),
 "v05": ("s6", 8, "Late night living room. The woman braids the little girl's hair with quick precise hands. The little girl, seen from behind, speaks excitedly for the first 3 seconds turning her head slightly; then the woman laughs softly and answers with a short sentence while continuing to braid."),
 "v06": ("s7", 7, "Night on the couch. The woman reads her glowing phone and murmurs to herself while scrolling with her thumb (lips moving gently for about 4 seconds), then she pauses, a hopeful smile grows and she says a short question to herself."),
 "v09": ("s8", 7, "Bright hair salon. The woman in the black apron finishes the braids of the client in the chair; the client turns her head to the mirror, delighted, and speaks happily for 2 seconds; the woman smiles proudly and answers with a short sentence."),
 "v10": ("s9", 8, "Night kitchen. The phone on the table vibrates and lights up. The husband stops eating, looks at the phone and asks a very short question; the woman answers calmly with a short sentence and a quiet smile; the husband looks at her, surprised, then smiles warmly and says a short sentence."),
 "v11": ("s4", 6, "The stone wall in the middle of the table crumbles into glowing golden dust and disappears completely. The husband turns toward the woman and gently reaches for her hand across the table; they look at each other and smile. Warm light. Nobody speaks."),
}
def go(k):
    im, d, p = S[k]
    body = {"prompt": STY + p, "image_url": U[im], "sound": "off", "duration": d, "cfg_scale": 0.5, "multi_shots": False}
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/k_{k}.json"; json.dump(body, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "kling-video/v3.0/std/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k, (r.stdout + r.stderr).strip()[-300:]
ks = sys.argv[1:] or list(S)
with ThreadPoolExecutor(4) as ex:
    for k, o in ex.map(go, ks): print(k, o, flush=True)
