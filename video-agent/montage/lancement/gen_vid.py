"""Plans animés : Wan 2.7 (dialogues, son) et Kling 2.5 (plans muets)."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = json.load(open("urls.json"))
REAL = "Photorealistic live-action footage, natural continuous movement, real people, same characters, outfits and setting as the image. "
VOX = " Only the speaking character's lips move while talking, perfect lip-sync, natural human voice with real emotion, Quebec French accent, realistic room ambience, no music, no subtitles, no text."
W = {
 "a": ("ref", 8, 'The standing woman in the cream sweater stops smiling, glances out the window at the heavy snowfall, then looks down at her phone and scrolls, sighs and says in French, tired and annoyed female voice: "Sérieusement… il faut encore que je sorte pour aller me faire coiffer ?" The friend on the sofa sips from her mug.'),
 "b": ("ref", 8, 'The curly-haired friend on the sofa lowers her mug, smiles and says in French, relaxed amused female voice: "Mais pourquoi tu sors ? Fais venir ta coiffeuse." The woman in the cream sweater turns toward her, surprised, and says in French: "Comment ça ?"'),
 "f": ("f1", 5, 'She turns her head left and right admiring her new braids, then looks at her phone and says in French, joyful excited female voice: "Regarde ! Et je ne suis même pas sortie de chez moi !" She laughs.'),
}
K = {
 "d1": "The hairstylist smiles and gently places her hand on the client's shoulder, guiding her into the salon chair, slow camera push-in, warm welcoming mood.",
 "d2": "The hairstylist walks forward along the snowy sidewalk carrying her professional case, snowflakes falling, camera tracking alongside her, confident stride.",
 "d3": "The young man steps into the salon, stamps snow off his boots and smiles, the barber waves him in, door closes slowly behind him.",
 "e1": "The hairstylist on the doorstep smiles and steps inside with her case as the woman in the cream sweater opens the door wider and welcomes her, snow falling outside, friendly greeting.",
 "e2": "The hand moves the phone slightly toward the other phone to scan the QR code, a subtle confirmation, shallow depth of field, steady close-up.",
 "e3": "The hairstylist's hands quickly and precisely braid a long knotless box braid, fingers twisting the strands down, rat-tail comb visible, slow camera drift.",
}
def wan(k):
    im, d, a = W[k]; f = f"/tmp/claude-0/s/080754590847/scratchpad/w_{k}.json"
    json.dump({"prompt": REAL + a + VOX, "image_url": U[im], "resolution": "720p", "duration": d, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "wan/v2.7/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-200:]
def kling(k):
    f = f"/tmp/claude-0/s/080754590847/scratchpad/k_{k}.json"
    json.dump({"prompt": REAL + K[k] + " No text.", "image_url": U[k], "duration": 5, "negative_prompt": "text, watermark, distorted hands, extra fingers, morphing faces"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "kling-video/v2.5-turbo/pro/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-200:]
jobs = [(wan, k) for k in W] + [(kling, k) for k in K]
sel = sys.argv[1:]
with ThreadPoolExecutor(5) as ex:
    for o in ex.map(lambda j: j[0](j[1]), [j for j in jobs if not sel or j[1] in sel]): print(o, flush=True)
