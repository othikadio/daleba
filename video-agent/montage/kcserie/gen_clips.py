import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "."); from plans_ep1 import PLANS
U = {}
for l in open("img/urls.txt"):
    p = l.split()
    if len(p) >= 3 and p[0] == "ok": U[p[1].split("/")[1][:-4]] = p[2]
SC = "/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/"
def go(p):
    k, refs, d, img, act, lines = p
    talk = " ".join(f'{who} says in French, {voice}, natural and expressive: "{txt}"' for who, voice, txt in lines)
    pr = ("Semi-realistic 3D animated feature film, smooth natural character animation, same characters and style as the image, warm cinematic lighting. "
          + act + " " + (talk + " Only the speaking character's lips move while they talk, perfect lip-sync, natural French from Quebec, realistic salon ambience, no music, no subtitles, no text."
                         if lines else "No dialogue, only soft realistic ambient sound, no music, no subtitles, no text."))
    f = SC + f"cl_{k}.json"; json.dump({"prompt": pr, "image_url": U[k], "resolution": "720p", "duration": d, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "wan/v2.7/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-140:]
ks = sys.argv[1:]
with ThreadPoolExecutor(5) as ex:
    for o in ex.map(go, [p for p in PLANS if not ks or p[0] in ks]): print(o, flush=True)
