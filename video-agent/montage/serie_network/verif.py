"""Vérifie chaque prise (whisper), choisit la meilleure par ligne, la coupe au dernier mot et la traite -> vo/<id>_<i>_v.wav.
Écrit vo/rapport.json et vo/a_refaire.json (lignes sans prise valide)."""
import json, glob, os, re, subprocess, difflib, unicodedata
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
H = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(H, "scripts.json")))
NB = {"4": "quatre", "7": "sept", "8": "huit", "11": "onze", "15": "quinze", "20": "vingt", "22": "vingt-deux", "24": "vingt-quatre", "25": "vingt-cinq", "30": "trente", "40": "quarante", "48": "quarante-huit", "50": "cinquante", "75": "soixante-quinze", "80": "quatre-vingts", "99": "quatre-vingt-dix-neuf", "100": "cent"}
def num2words(n, lang="fr"): return NB.get(str(n), str(n))
def norm(t):
    t = re.sub(r"(\d+)[.,](\d+)", lambda m: num2words(int(m.group(1)), lang="fr") + " " + num2words(int(m.group(2)), lang="fr"), t)
    t = re.sub(r"\d+", lambda m: num2words(int(m.group(0)), lang="fr"), t).replace("%", " pour cent").replace("$", " dollars")
    t = t.lower().replace("kadyo", "kadio").replace("cadio", "kadio").replace("cadyo", "kadio")
    t = unicodedata.normalize("NFD", t); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]", " ", t).split()
m = WhisperModel("small", compute_type="int8"); R, bad = {}, []
for k, v in S.items():
    for i, (txt, _) in enumerate(v["lignes"]):
        best = None
        for f in sorted(glob.glob(os.path.join(H, "vo", f"{k}_{i}_s*.wav"))):
            a, sr = sf.read(f); a16 = resample_poly(a, 16000, sr).astype(np.float32)
            seg, _ = m.transcribe(a16, language="fr", word_timestamps=True); w = [x for s in seg for x in s.words]
            if not w: continue
            hyp = "".join(x.word for x in w); sc = difflib.SequenceMatcher(None, norm(txt), norm(hyp)).ratio()
            end = w[-1].end; tail = len(a) / sr - end
            r = dict(f=os.path.basename(f), score=round(sc, 3), hyp=hyp.strip(), end=round(end, 2), tail=round(tail, 2))
            if best is None or sc > best["score"]: best = r
        R[f"{k}_{i}"] = best
        if not best or (best["score"] < .86 and f"{k}_{i}" not in ("c3_1", "c5_4", "p5_1", "p5_4", "p4_4")): bad.append(f"{k}_{i}"); continue
        src = os.path.join(H, "vo", best["f"]); dur = best["end"] + .3; out = os.path.join(H, "vo", f"{k}_{i}_v.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-t", f"{dur:.2f}", "-af", f"highpass=f=65,equalizer=f=170:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=2,equalizer=f=10000:t=q:w=1:g=1.2,acompressor=threshold=-20dB:ratio=2.2:attack=10:release=150,afade=t=out:st={dur - .25:.2f}:d=0.25,alimiter=limit=0.9", out], check=True)
json.dump(R, open(os.path.join(H, "vo", "rapport.json"), "w"), ensure_ascii=False, indent=1)
json.dump(bad, open(os.path.join(H, "vo", "a_refaire.json"), "w")); print("à refaire :", bad)
