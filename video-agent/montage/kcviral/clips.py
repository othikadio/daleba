import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
K = "/home/user/daleba/video-agent/montage/kadiotv"; SC = "/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/"
U = {}
for l in open("img/urls.txt"):
    p = l.split()
    if len(p) >= 4 and p[1] == "ok": U[p[0]] = p[3]
N = " The phone screen content stays exactly the same and sharp, no text changes. No dialogue, no music, no subtitles, only realistic ambient sound."
M = {
 "rush": (5, "Handheld camera, the excited crowd surges forward, hands grabbing and reaching for the phone on the stand, people laughing and jostling playfully, energetic frenzy." + N),
 "unboxing": (5, "Slow push-in toward the covered pedestal; a hand pulls the ivory silk cloth off in one elegant sweeping motion, revealing a smartphone standing on the pedestal; the guests gasp and raise their phones." + N),
 "unboxing2": (5, "Slow cinematic orbit around the phone on the pedestal, the silk cloth floats down behind it, guests applaud in the background, soft spotlight glow." + N),
 "geant": (6, "Slow cinematic drone shot rising and pulling back to reveal the giant phone dominating the square, pedestrians walk around, stop, look up and take photos, birds fly past." + N),
 "satisfying": (6, "Ultra slow motion macro ASMR: the manicured finger softly taps the screen, a gentle ripple of light glides across the card, slow rack focus over the glossy phone edges and the velvet texture, very satisfying smooth movement." + N),
 "pov1": (5, "The woman smiles warmly, turns the phone toward a client off-screen, nods happily, natural small movements, morning light in the salon." + N),
 "pov2": (5, "The woman sips her coffee, glances at the phone as it lights up with a notification, smiles with satisfaction, city lights twinkle in the background." + N),
}
def go(k):
    d, pr = M[k]; f = SC + f"kvc_{k}.json"
    json.dump({"prompt": "Photorealistic cinematic commercial footage, natural motion. " + pr, "image_url": U[k], "resolution": "720p", "duration": d, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", K + "/hf2.py", "wan/v2.7/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-120:]
with ThreadPoolExecutor(7) as ex:
    for o in ex.map(go, sys.argv[1:] or list(M)): print(o, flush=True)
