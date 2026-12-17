"""Images clés de la pub « La coiffure change au Québec » (Soul, plateforme Higgsfield)."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
STY = "Photorealistic cinematic film still, shot on 35mm, vertical 9:16, natural skin texture, real people, Quebec in winter, soft natural light, no text, no logos, no watermark. "
NAO = "NAOMIE, a dark-skinned Black woman in her mid-twenties, oversized cream knit sweater, small gold stud earrings"
S = {
 "d1": "A bright, tidy home hair studio in a Montreal apartment: a smiling Black female hairstylist in her thirties with neat box braids in a high bun, black apron, warmly welcomes a young female client at the door of her studio, salon chair, mirror and plants behind, winter light from the window.",
 "d2": "A Black female hairstylist in her thirties with neat box braids in a high bun, wearing a long camel winter coat and a knit hat, walks confidently on a snowy residential street in Longueuil carrying a black professional hairdressing case, snowflakes falling, brick duplexes with outdoor staircases, late afternoon.",
 "d3": "A young Black man in a winter parka, snow on his shoulders, opens the glass door and enters a warm modern hair salon with an orange velvet bench, tropical leaf wallpaper and plants, a barber greets him with a smile.",
 "e1": "Over-the-shoulder shot from behind " + NAO + ", natural 4C hair puff, as she opens her apartment front door; on the doorstep stands a smiling Black female hairstylist with box braids in a bun, camel coat dusted with snow, holding a black professional hairdressing case, snow falling behind her.",
 "e2": "Close-up of hands: a hairstylist's hand holds a smartphone scanning a QR code displayed on the client's smartphone, in a cozy living room, shallow depth of field, screens plain bright white.",
 "e3": "Extreme close-up of a hairstylist's hands braiding long knotless box braids on a dark-skinned Black woman's head seen from behind, very neat square parts, rat-tail comb, cream knit sweater on the client's shoulders, warm lamp light, cozy living room.",
 "f1": NAO + ", now with fresh long knotless box braids, stands in front of a mirror in her cozy apartment, turning her head and smiling widely, admiring her new braids, holding her smartphone in front of her for a video call, snowy window behind, joyful.",
}
def go(k):
    f = f"/tmp/claude-0/s/080754590847/scratchpad/st_{k}.json"
    json.dump({"prompt": STY + S[k], "aspect_ratio": "9:16", "resolution": "1080p"}, open(f, "w"))
    r = subprocess.run(["python3", "hf2.py", "higgsfield-ai/soul/standard", f, f"img/{k}.png"], capture_output=True, text=True)
    return k + " " + (r.stdout + r.stderr).strip()[-220:]
with ThreadPoolExecutor(4) as ex:
    for o in ex.map(go, sys.argv[1:] or list(S)): print(o, flush=True)
