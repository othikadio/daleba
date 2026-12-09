import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = dict(l.split() for l in open("urls.txt")); SC = "/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/"
def go(k):
    f = SC + f"tz_{k}.json"; json.dump({"video_url": U[k], "upscale_factor": 2}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "topaz/upscale/video", f, f"tz_{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-120:]
with ThreadPoolExecutor(5) as ex:
    for o in ex.map(go, sys.argv[1:]): print(o, flush=True)
