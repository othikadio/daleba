"""Coupe la fin de chaque voix juste après le dernier mot reconnu (retire le charabia de fin)"""
import json, os, sys, soundfile as sf
B = os.path.dirname(os.path.abspath(__file__)); M = json.load(open(os.path.join(B, "mots.json")))
for k in sys.argv[1:]:
    i = 0
    while f"{k}_{i}" in M:
        f = os.path.join(B, "vo", f"{k}_{i}_v.wav"); y, sr = sf.read(f); end = M[f"{k}_{i}"][-1][2] + .15
        if len(y) / sr > end + .2:
            n = int(end * sr); y = y[:n].copy(); r = int(.04 * sr); y[-r:] *= __import__("numpy").linspace(1, 0, r)[:, None] if y.ndim > 1 else __import__("numpy").linspace(1, 0, r)
            sf.write(f, y, sr); print(k, i, "coupé à", round(end, 2))
        i += 1
