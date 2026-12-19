"""Traitement des voix brutes vo/<k>_<i>.wav -> vo/<k>_<i>_v.wav (coupe des silences, tonalité, accélération 8 %)"""
import os, sys, subprocess
B = os.path.dirname(os.path.abspath(__file__))
AF = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
      "highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9500:t=q:w=1:g=1.5,"
      "acompressor=threshold=-18dB:ratio=3:attack=5:release=80,atempo=1.08,alimiter=limit=0.9")
for k in sys.argv[1:]:
    i = 0
    while True:
        src = os.path.join(B, "vo", f"{k}_{i}.wav")
        if k != "pv1" and i in (6, 7): src = os.path.join(B, "vo", f"pv1_{i}.wav")
        if not os.path.exists(src): break
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", AF, "-ar", "48000", os.path.join(B, "vo", f"{k}_{i}_v.wav")], check=True); i += 1
    print(k, i)
