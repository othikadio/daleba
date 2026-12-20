"""Horodatage des mots de chaque ligne de voix (faster-whisper) -> mots.json ; usage: python3 mots.py pv1 [pv2 ...]"""
import json, os, sys, soundfile as sf, numpy as np
from faster_whisper import WhisperModel
B = os.path.dirname(os.path.abspath(__file__)); f = os.path.join(B, "mots.json")
M = json.load(open(f)) if os.path.exists(f) else {}
m = WhisperModel("small", compute_type="int8")
for k in sys.argv[1:]:
    i = 0
    while os.path.exists(os.path.join(B, "vo", f"{k}_{i}_v.wav")):
        y, sr = sf.read(os.path.join(B, "vo", f"{k}_{i}_v.wav"), dtype="float32")
        if y.ndim > 1: y = y.mean(1)
        if sr != 16000: import librosa; y = librosa.resample(y, orig_sr=sr, target_sr=16000)
        s, _ = m.transcribe(y, language="fr", word_timestamps=True)
        w = [[x.word.strip(), round(x.start, 3), round(x.end, 3)] for seg in s for x in seg.words]
        M[f"{k}_{i}"] = w; print(k, i, " ".join(x[0] for x in w), flush=True); i += 1
json.dump(M, open(f, "w"), ensure_ascii=False)
