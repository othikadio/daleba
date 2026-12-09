"""Plateforme Higgsfield (platform.higgsfield.ai) — clé injectée par le proxy, jamais en clair ici.
usage : python3 hf2.py <chemin-modèle> <params.json> <sortie>"""
import json, subprocess, sys, time
API = "https://platform.higgsfield.ai/"
def call(method, path, body=None):
    cmd = ["curl", "-s", "-m", "90", "-X", method, API + path]
    if body is not None:
        import tempfile
        tf = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, dir="/tmp/claude-0/-home-user-daleba/5cb6c19f-73be-5ced-b2f4-13ab7e9423d2/scratchpad"); json.dump(body, tf); tf.close()
        cmd += ["-H", "Content-Type: application/json", "--data-binary", "@" + tf.name]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    try: return json.loads(out)
    except Exception: raise SystemExit("réponse illisible : " + out[:400])
def run(model, params, out):
    r = call("POST", model, params)
    rid = r.get("request_id")
    if not rid: raise SystemExit("refus : " + json.dumps(r)[:800])
    t0 = time.time()
    while True:
        time.sleep(10); s = call("GET", f"requests/{rid}/status"); st = s.get("status", "")
        if st in ("completed", "COMPLETED"): break
        if st.lower() in ("failed", "nsfw", "canceled", "cancelled", "error"): raise SystemExit("échec " + json.dumps(s)[:800])
        if time.time() - t0 > 1800: raise SystemExit("délai dépassé " + rid)
    url = (s.get("video") or {}).get("url") or ((s.get("images") or [{}])[0]).get("url")
    r = subprocess.run(["curl", "-s", "-m", "600", "-w", "%{http_code}", "-o", out, url], capture_output=True, text=True)
    print("ok" if r.stdout == "200" else "téléchargement " + r.stdout, out, url)
if __name__ == "__main__":
    run(sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3])
