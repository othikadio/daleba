"""Présentateur KADIO 20H lèvres synchronisées sur NOTRE voix (audio_url) — usage : python3 gen_anchor_voix.py c0 c1 ...
Lit vo2/final/cX.wav, envoie l'audio à Higgsfield, génère vid2/cX.mp4 (Wan 2.7, fond vert)."""
import json, sys, subprocess, math, os
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(H, "..", "kadiotv")
A = [l.split()[2] for l in open(os.path.join(K, "img_urls.txt")) if "anchor" in l][0]
GEST = ["Curious look, then a knowing friendly nod.", "Turns slightly as if introducing a live report.", "Explains calmly, small hand gestures.",
        "Confident, counts on his fingers.", "Friendly, open hand gesture toward the viewer.", "Impressed, raises his eyebrows, smiles.", "Warm closing smile, small wave at the end."]
T = ('3D animated TV news anchor seated at his news desk on a plain solid green chroma key background; the green background stays perfectly flat and unchanged, static camera, same framing. '
     'He speaks directly to the camera, perfect lip-sync with the provided audio, natural relaxed head movements, blinking and subtle hand gestures on the desk. {g} No music, no subtitles, no text.')
def up(wav):
    u = json.loads(subprocess.check_output(["curl", "-s", "-m", "60", "-X", "POST", "https://api.higgsfield.ai/files/generate-upload-url", "-H", "Content-Type: application/json", "-d", '{"content_type":"audio/wav"}']))
    h = sum([["-H", f"{k}: {v}"] for k, v in u["upload_headers"].items()], [])
    r = subprocess.run(["curl", "-s", "-m", "120", "-w", "%{http_code}", "-X", "PUT", u["upload_url"], *h, "--upload-file", wav], capture_output=True, text=True)
    assert r.stdout.endswith("200"), r.stdout
    return u["public_url"]
def go(k):
    i = int(k[1:]); wav = os.path.join(H, "vo2", "final", k + ".wav")
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav]))
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/argv_{k}.json"
    json.dump({"prompt": T.format(g=GEST[i]), "image_url": A, "audio_url": up(wav), "resolution": "720p", "duration": min(10, math.ceil(d + .4)), "aspect_ratio": "9:16"}, open(f, "w"))
    os.makedirs(os.path.join(H, "vid2"), exist_ok=True)
    r = subprocess.run(["python3", os.path.join(K, "hf2.py"), "wan/v2.7/image-to-video", f, os.path.join(H, "vid2", k + ".mp4")], capture_output=True, text=True, cwd=K)
    return k + " " + (r.stdout + r.stderr).strip()[-220:]
with ThreadPoolExecutor(7) as ex:
    for o in ex.map(go, sys.argv[1:]): print(o, flush=True)
