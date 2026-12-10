"""Mise en situation KadioCard : la propriétaire d'Atelier Lumière, scène par scène. usage : python3 demo.py stills|clips [clés]"""
import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
K = "/home/user/daleba/video-agent/montage/kadiotv"; SC = "/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/"
W = [l.split()[3] for l in open("img/urls.txt") if l.startswith("pov1 ")][-1]
STY = ("Photorealistic cinematic vertical photo, 9:16, warm natural light, premium commercial look. The salon owner is exactly the same young Black woman as in the reference image "
       "(long black box braids, cream knit sweater). Her warm modern hair salon in Longueuil with plants, mirrors and a light wood counter. ")
S = {
 "d1": (STY + "Close-up on the counter: her hand drops a small stack of plain white paper business cards into a wastebasket already full of crumpled paper business cards, she looks slightly annoyed.",
        "She sighs and lets the paper business cards fall into the wastebasket, slight shake of the head."),
 "d2": (STY + "At the counter, a smiling young client with short natural hair in a mustard coat holds up her smartphone to scan a small elegant burgundy acrylic QR code stand on the counter; the salon owner watches smiling behind the counter.",
        "The client scans the QR stand with her phone, the phone gives a small glow, both women smile."),
 "d3": ("Photorealistic cinematic vertical photo, 9:16, warm natural light, premium commercial look, in a warm modern hair salon waiting area. Medium close-up of the client in the mustard coat sitting in the salon waiting area, looking at her smartphone with a pleased smile, thumb tapping the screen; the screen faces away from the camera.",
        "The client taps her phone twice and smiles, nods satisfied."),
 "d4": (STY + "A few weeks later at the counter, the same client in the mustard coat shows her smartphone to the salon owner, who smiles and gives a thumbs up; friendly, familiar atmosphere.",
        "The owner glances at the client's phone, smiles and gives a thumbs up, the client laughs."),
 "d5": ("Photorealistic cinematic vertical photo, 9:16, warm lamp light, premium commercial look. Evening at home, the client, now in a cozy mustard sweater, on her sofa, warm lamp light, her phone lights up in her hand and she looks at it with a small smile; the screen faces away from the camera.",
        "Her phone lights up with a notification, she looks at it, smiles and starts typing."),
 "d6": (STY + "After closing time, the salon owner sits at the counter with an open laptop, the screen facing away from the camera, a cup of tea beside her, looking satisfied and focused.",
        "She scrolls on the laptop, nods slowly with a satisfied smile, sips her tea."),
 "d7": (STY + "Daytime, the salon owner warmly welcomes the same returning client in the mustard coat at the salon door with a big smile and a friendly hug, bright and joyful.",
        "The owner opens her arms and hugs the client warmly, both laugh."),
}
C2 = [l.split()[3] for l in open("img/urls.txt") if l.startswith("d2 ")][-1]
CLI = ("The client is the same young Black woman with SHORT natural afro hair and gold earrings in a mustard coat as the client in the second reference image; "
       "she is NOT the salon owner and does NOT have braids. ")
for k in ("d3", "d5", "d7"): S[k] = (CLI + S[k][0], S[k][1])
def still(k):
    f = SC + f"dm_{k}.json"; json.dump({"prompt": S[k][0], "image_urls": [W, C2] if k in ("d3", "d5", "d7") else [W], "aspect_ratio": "9:16", "resolution": "1k"}, open(f, "w"))
    r = subprocess.run(["python3", K + "/hf2.py", "flux-2-pro", f, f"img/{k}.png"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-200:]
def clip(k):
    u = [l.split()[3] for l in open("img/urls.txt") if l.startswith(k + " ")][-1]
    f = SC + f"dmc_{k}.json"
    json.dump({"prompt": "Photorealistic cinematic commercial footage, natural motion, static or gently moving camera. " + S[k][1] + " Phone and laptop screens are not readable. No dialogue, no music, no subtitles, no text, only soft realistic ambient sound.",
               "image_url": u, "resolution": "720p", "duration": 5, "aspect_ratio": "9:16"}, open(f, "w"))
    r = subprocess.run(["python3", K + "/hf2.py", "wan/v2.7/image-to-video", f, f"vid/{k}.mp4"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-120:]
fn = {"stills": still, "clips": clip}[sys.argv[1]]
with ThreadPoolExecutor(7) as ex:
    for o in ex.map(fn, sys.argv[2:] or list(S)): print(o, flush=True)
