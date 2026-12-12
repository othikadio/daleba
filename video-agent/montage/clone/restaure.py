"""Restauration du visage image par image (GFPGAN 1.4 en ONNX, détection YuNet), gratuit et sur processeur.
usage : python3 restaure.py <entrée.mp4> <sortie_sans_son.mp4> <gfpgan.onnx> <yunet.onnx> [force 0-1]
La vidéo est d'abord agrandie en 1080x1920, le visage est aligné, restauré puis recollé avec un masque adouci."""
import sys, subprocess, numpy as np, cv2, onnxruntime as ort

src, dst, gfp, yun = sys.argv[1:5]; force = float(sys.argv[5]) if len(sys.argv) > 5 else 0.8
W, H = 1080, 1920
T = np.array([[192.98138, 239.94708], [318.90277, 240.1936], [256.63416, 314.01935], [201.26117, 371.41043], [313.08905, 371.15118]], np.float32)
sess = ort.InferenceSession(gfp, providers=["CPUExecutionProvider"]); iname = sess.get_inputs()[0].name
det = cv2.FaceDetectorYN.create(yun, "", (W, H), 0.6, 0.3, 5000)
# masque adouci du visage dans l'espace aligné 512x512
m = np.zeros((512, 512), np.float32); cv2.ellipse(m, (256, 300), (190, 230), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 22)

cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 25
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
last = None; n = 0
while True:
    ok, f = cap.read()
    if not ok: break
    f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4)
    _, faces = det.detect(f)
    if faces is not None and len(faces):
        p = faces[0][4:14].reshape(5, 2).astype(np.float32)
        last = p if last is None else .6 * p + .4 * last  # lissage des points pour éviter le tremblement
    if last is not None:
        A, _ = cv2.estimateAffinePartial2D(last, T, method=cv2.LMEDS)
        face = cv2.warpAffine(f, A, (512, 512), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        x = cv2.cvtColor(face, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.; x = (x - .5) / .5
        y = sess.run(None, {iname: x.transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)
        y = np.clip((y * .5 + .5) * 255, 0, 255).astype(np.uint8); y = cv2.cvtColor(y, cv2.COLOR_RGB2BGR)
        Ai = cv2.invertAffineTransform(A)
        back = cv2.warpAffine(y, Ai, (W, H), flags=cv2.INTER_LINEAR)
        mm = cv2.warpAffine(m, Ai, (W, H))[..., None] * force
        f = (back.astype(np.float32) * mm + f.astype(np.float32) * (1 - mm)).astype(np.uint8)
    enc.stdin.write(f.tobytes()); n += 1
enc.stdin.close(); enc.wait(); print("ok", n, "images")
