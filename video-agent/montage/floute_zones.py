"""Floute des zones fixes (personnes au fond, reflets du miroir) dans une vidéo de travail, sans toucher à la coiffure.
usage : python3 floute_zones.py <entrée.mp4> <sortie.mp4> '<zones JSON>' [fps_sortie]
zones : [[t0, t1, x0, y0, x1, y1], ...] en secondes et en pixels de l'image d'origine ; bord adouci."""
import sys, json, subprocess, numpy as np, cv2
src, dst, Z = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]); fout = sys.argv[4] if len(sys.argv) > 4 else None
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 30
ok, f = cap.read(); H, W = f.shape[:2]
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-"] + (["-vf", f"fps={fout}"] if fout else [])
enc = subprocess.Popen(cmd + ["-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
n = 0
while ok:
    t = n / fps; act = [z for z in Z if z[0] <= t < z[1]]
    if act:
        m = np.zeros((H, W), np.float32)
        for _, _, x0, y0, x1, y1 in act: m[y0:y1, x0:x1] = 1
        m = cv2.GaussianBlur(m, (0, 0), 14)[..., None]
        f = (cv2.GaussianBlur(f, (0, 0), 22) * m + f * (1 - m)).astype(np.uint8)
    enc.stdin.write(f.tobytes()); n += 1; ok, f = cap.read()
enc.stdin.close(); enc.wait(); print("ok", n, "images")
