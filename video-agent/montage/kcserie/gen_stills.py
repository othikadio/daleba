import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "."); from plans_ep1 import PLANS, STY
U = dict(l.split() for l in open("ref/urls.txt"))
SC = "/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/"
def go(p):
    k, refs, d, img, act, lines = p
    if img is None: return k + " (test1)"
    f = SC + f"st_{k}.json"; json.dump({"prompt": STY + img, "image_urls": [U[r] for r in refs], "aspect_ratio": "9:16", "resolution": "1k"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "flux-2-pro", f, f"img/{k}.png"], capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()[-220:]
ks = sys.argv[1:]
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(go, [p for p in PLANS if not ks or p[0] in ks]): print(o, flush=True)
