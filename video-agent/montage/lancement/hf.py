"""Génération Higgsfield (clé injectée par le proxy de l'environnement, jamais en clair ici).
usage : python3 hf.py <endpoint> <params.json> <sortie>   ex. v1/text2image/nano-banana p.json img/s1.png"""
import json, subprocess, sys, time
API = "https://api.higgsfield.ai/"
def call(method, path, body=None):
    cmd = ["curl", "-s", "-m", "60", "-X", method, API + path]
    if body is not None: cmd += ["-H", "Content-Type: application/json", "-d", json.dumps(body)]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    try: return json.loads(out)
    except Exception: raise SystemExit("réponse illisible : " + out[:400])
def run(endpoint, params, out):
    r = call("POST", endpoint, {"params": params})
    if "id" not in r: raise SystemExit("refus : " + json.dumps(r)[:800])
    js = r["id"]; t0 = time.time()
    while True:
        time.sleep(8); s = call("GET", "v1/job-sets/" + js)
        jobs = s.get("jobs", []); st = [j.get("status") for j in jobs]
        if jobs and all(x == "completed" for x in st): break
        if any(x in ("failed", "nsfw", "canceled") for x in st): raise SystemExit(f"échec {st} {json.dumps(s)[:600]}")
        if time.time() - t0 > 1500: raise SystemExit("délai dépassé " + js)
    res = jobs[0]["results"]; url = (res.get("raw") or res.get("min"))["url"]
    subprocess.run(["curl", "-s", "-m", "300", "-o", out, url], check=True)
    print("ok", out, url)
    return url
if __name__ == "__main__":
    run(sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3])
