"""Vérifie chaque prise (whisper), garde la meilleure par ligne, la coupe au dernier mot, la traite -> vo/<id>_<i>_v.wav,
et écrit les temps des mots dans mots.json. Lignes sans bonne prise -> vo/a_refaire.json."""
import json, glob, os, re, subprocess, difflib, unicodedata, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
from num2words import num2words
H = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(H, "scripts.json")))
ONLY = sys.argv[1:]  # ex. s1_3 s2_0 : ne refaire que ces lignes
def n2w(m): return num2words(int(m.group(0)), lang="fr")
def norm(t):
    t = t.replace("\u202f", " ").replace("−", " moins ")
    t = re.sub(r"(\d)\s(\d{3})", r"\1\2", t)
    t = re.sub(r"\$\s*(\d+(?:[.,]\d+)?)", r"\1 $", t)
    t = re.sub(r"(\d+)[.,](\d+)\s*\$", r"\1 dollars \2", t)
    t = re.sub(r"\.(com|ca)\b", r" point \1", t)
    t = re.sub(r"\blocks\b", "locs", t, flags=re.I)
    t = re.sub(r"(\d+)[.,](\d+)", lambda m: num2words(int(m.group(1)), lang="fr") + " " + num2words(int(m.group(2)), lang="fr"), t)
    t = re.sub(r"\d+", n2w, t).replace("%", " pour cent").replace("$", " dollars")
    t = t.lower().replace("kadyo", "kadio").replace("cadio", "kadio").replace("cadyo", "kadio").replace("-", " ")
    t = unicodedata.normalize("NFD", t); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-z0-9 ]", " ", t).split()
    SYN = {"loques": "locs", "loque": "locs", "lok": "locs", "loc": "locs", "lock": "locs", "lox": "locs", "loks": "locs", "cardio": "kadio", "kadiou": "kadio", "nats": "nattes", "nat": "nattes", "nates": "nattes"}
    return [SYN.get(w, w) for w in t]
m = WhisperModel("small", compute_type="int8")
RP = os.path.join(H, "vo", "rapport.json"); MP = os.path.join(H, "mots.json")
R = json.load(open(RP)) if ONLY and os.path.exists(RP) else {}
MO = json.load(open(MP)) if ONLY and os.path.exists(MP) else {}
bad = []
for k, v in S.items():
    for i, (txt, _) in enumerate(v["lignes"]):
        lid = f"{k}_{i}"
        if ONLY and lid not in ONLY: continue
        best = None
        for f in sorted(glob.glob(os.path.join(H, "vo", f"{lid}_s*.wav"))):
            a, sr = sf.read(f)
            if a.ndim > 1: a = a.mean(1)
            a16 = resample_poly(a, 16000, sr).astype(np.float32)
            seg, _ = m.transcribe(a16, language="fr", word_timestamps=True); w = [x for s in seg for x in s.words]
            if not w: continue
            hyp = "".join(x.word for x in w); sc = difflib.SequenceMatcher(None, norm(txt), norm(hyp)).ratio()
            r = dict(f=os.path.basename(f), score=round(sc, 3), hyp=hyp.strip(), end=round(w[-1].end, 2), dur=round(len(a) / sr, 2),
                     words=[[x.word.strip(), round(x.start, 2), round(x.end, 2)] for x in w])
            if best is None or sc > best["score"]: best = r
        if not best or best["score"] < .86: bad.append(lid)
        if not best: continue
        words = best.pop("words"); R[lid] = best
        src = os.path.join(H, "vo", best["f"]); dur = min(best["end"] + .3, best["dur"]); out = os.path.join(H, "vo", f"{lid}_v.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-t", f"{dur:.2f}", "-af", f"highpass=f=65,equalizer=f=170:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=2,equalizer=f=10000:t=q:w=1:g=1.2,acompressor=threshold=-20dB:ratio=2.2:attack=10:release=150,afade=t=out:st={dur - .25:.2f}:d=0.25,alimiter=limit=0.9", out], check=True)
        MO[lid] = words
        print(lid, best["score"], best["f"], "|", best["hyp"], flush=True)
json.dump(R, open(RP, "w"), ensure_ascii=False, indent=1)
json.dump(MO, open(MP, "w"), ensure_ascii=False)
json.dump(bad, open(os.path.join(H, "vo", "a_refaire.json"), "w")); print("à refaire :", bad)
