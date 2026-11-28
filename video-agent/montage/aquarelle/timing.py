"""Écrit timing.js (débuts et durées des phrases) à partir des voix, ou d'estimations si elles manquent."""
import json, os, subprocess
S = json.load(open("vo/script.json")); starts, durs, t = [], [], 1.0
for i, s in enumerate(S):
    f = f"vo/v_{i}.wav"
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip()) if os.path.exists(f) else len(s) * .065
    starts.append(round(t, 2)); durs.append(round(d, 2)); t += d + (1.4 if i in (0, 1, 2) else .9)
dur = round(starts[-1] + durs[-1] + 3.4, 2)
subs = [s.replace("Kadio", "Kadio") for s in S]
open("timing.js", "w").write("const TIMING = " + json.dumps({"starts": starts, "durs": durs, "texts": subs, "dur": dur}, ensure_ascii=False) + ";\n")
json.dump([{"t": a, "file": f"v_{i}.wav"} for i, a in enumerate(starts)], open("vo.json", "w"))
json.dump({"starts": starts, "durs": durs, "dur": dur}, open("timing.json", "w"))
print(starts, dur)
