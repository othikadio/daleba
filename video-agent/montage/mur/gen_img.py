import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
REF = "https://d3u0tzju9qaucj.cloudfront.net/e9c4fa2f-b678-49c7-9e99-bf1468dd4267/01a236ee-d77f-76d8-a4f0-2e94919c9ce2/b95faeb1-88e9-42e5-accf-c9bf28221be5.png"
STY = "Stylized 3D animated feature film still, same two characters and same art style as the reference image (woman: natural hair high puff, mustard yellow cardigan, white t-shirt, gold hoops; man: short fade, light beard, sage green henley). Soft subsurface skin, cinematic lighting, shallow depth of field, vertical composition, no text. "
S = {
 "s2": "Close-up on the husband at the kitchen table at night, warm pendant light, he raises one hand dismissively without looking at her, lips mid-word, slightly annoyed bored face, spoon in bowl.",
 "s3": "Emotional close-up of the woman's face in the warm kitchen light, her hopeful smile fading, eyes glistening, lowering her phone, heartbroken but silent.",
 "s4": "Wide shot of the same night kitchen: a tall wall of heavy grey stone blocks has risen in the middle of the wooden table between the two characters, separating them completely. The husband on the right side keeps eating looking at his phone, the woman on the left side stands alone looking up at the wall. Dramatic, symbolic.",
 "s5": "The woman alone against a huge cold grey stone wall in dim blue moonlight, her palm pressed on the stones, small and lonely, looking up, melancholic.",
 "s6": "Late night living room, a wall clock shows 11 o'clock, the woman sits on the couch braiding a little girl's hair (girl seen from behind, cornrows in progress), her hands quick and precise, warm lamp light, tired but skilled and focused.",
 "s7": "Over-the-shoulder night shot on the couch: the woman holds her smartphone, the screen glows bright plain white and faces the camera, her face is lit by the screen, a small hopeful smile appears.",
 "s8": "Bright modern hair salon in the daytime, warm gold and black decor, the woman wearing a black apron braids a smiling client sitting in the salon chair, confident and proud, mirror and ring lights in background.",
 "s9": "Same night kitchen and same framing as the reference: both seated at the wooden table, her phone lying on the table lights up with a glowing notification, the husband stops eating and looks at the glowing phone, surprised, the woman smiles quietly and calmly.",
 "s10": "Close-up of the woman at the night kitchen table, warm pendant light, a quiet proud confident smile, chin up, eyes shining, empowered.",
}
def go(k):
    p = {"prompt": STY + S[k], "input_images": [{"type": "image_url", "image_url": REF}], "aspect_ratio": "9:16"}
    f = f"/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad/p_{k}.json"; json.dump(p, open(f, "w"))
    r = subprocess.run(["python3", "hf.py", "v1/text2image/nano-banana", f, f"img/{k}.png"], capture_output=True, text=True)
    return k, (r.stdout + r.stderr).strip()
ks = sys.argv[1:] or list(S)
with ThreadPoolExecutor(5) as ex:
    for k, o in ex.map(go, ks): print(k, o)
