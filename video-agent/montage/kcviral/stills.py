"""5 formats viraux KadioCard (rush, unboxing, géant, satisfying, pov) — images de départ (flux-2-pro + carte en référence)."""
import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
K = "/home/user/daleba/video-agent/montage/kadiotv"; SC = "/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/"
REF = dict(l.split() for l in open("img/ref_urls.txt"))["carte"]
PH = ("a modern black smartphone whose screen shows exactly the digital loyalty business card from the reference image: deep burgundy card, "
      "'KADIO CARD' in small white serif capitals at top left, 'Atelier Lumière' in large white serif, a row of eight empty circles, a soft pale circle at top right")
STY = "Photorealistic cinematic vertical photo, 9:16, natural skin tones, premium commercial look, sharp focus on the phone screen. "
P = {
 "rush": STY + "Inside an upscale boutique in Montréal with warm light, a crowd of stylish young Black and mixed-race adults excitedly crowding and reaching toward " + PH + ", standing upright on a small display stand on a marble counter in the foreground; joyful frenzy, some laughing, several hands reaching for it, phones raised.",
 "unboxing": "Photorealistic cinematic vertical photo, 9:16, premium commercial look. A bright minimalist white gallery with cream travertine floor, a tall round travertine pedestal in the center covered by an ivory silk cloth hiding a small object, a crowd of elegantly dressed Black guests in cream and beige standing behind in a semicircle, curious, some holding up their phones to film.",
 "unboxing2": STY + "Bright minimalist white gallery, close-up on a round travertine pedestal on which stands upright " + PH + ", under a soft spotlight, an ivory silk cloth just pulled away still floating behind it, blurred elegant Black guests in cream outfits in the background applauding.",
 "geant": STY + "Wide shot, golden hour on Place Jacques-Cartier in Old Montréal with stone buildings. In the middle of the square stands a GIANT smartphone sculpture, as tall as a three-storey building, upright on its short edge, its huge screen facing the viewer and displaying the burgundy KADIO CARD loyalty card from the reference image ('Atelier Lumière', eight empty circles). Tiny pedestrians at its base look up and take photos, realistic scale and shadows.",
 "geant_old": STY + "Golden hour on Place Jacques-Cartier in Old Montréal, stone buildings, a gigantic " + PH + " as tall as a three-storey building standing upright on the cobblestones, realistic scale, pedestrians walking around its base and looking up, some taking photos.",
 "satisfying": STY + "Extreme macro close-up, " + PH + " lying on burgundy velvet, a woman's hand with glossy burgundy manicured nails gently approaching the screen with one finger, soft studio light, shallow depth of field, luxurious ASMR product shot.",
 "pov1": STY + "Morning in a warm modern hair salon in Longueuil, a smiling young Black woman salon owner with long braids, wearing a cream knit sweater, standing behind her counter holding " + PH + ", showing it toward the camera, plants and mirrors in the soft-focus background.",
 "pov2": STY + "Evening on a café terrace in Montréal with city lights bokeh, the same young Black woman with long braids in a cream knit sweater sits relaxed with a coffee, smiling as she looks at " + PH + " in her hand.",
}
def go(k):
    body = {"prompt": P[k], "aspect_ratio": "9:16", "resolution": "1k"}
    if k != "unboxing": body["image_urls"] = [REF]
    f = SC + f"kv_{k}.json"; json.dump(body, open(f, "w"))
    r = subprocess.run(["python3", K + "/hf2.py", "flux-2-pro", f, f"img/{k}.png"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-200:]
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(go, sys.argv[1:] or list(P)): print(o, flush=True)
