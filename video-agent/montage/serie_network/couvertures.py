"""Couvertures de la série KADIO Network (1080x1920), style motion design, sans noir ni or."""
import json, os, subprocess, sys
import visuels as V
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, "..", "premium", "fonts")
S = json.load(open(os.path.join(H, "scripts.json")))
IC = {"c1": "ho", "c2": "st", "c3": "ph", "c4": "ca$", "c5": "sh", "p1": "br", "p2": "wa", "p3": "ca", "p4": "doc", "p5": "cash"}
BG = {"c1": "#2f5bff", "c2": "#ff5a5f", "c3": "#7c5cff", "c4": "#12b886", "c5": "#2f5bff", "p1": "#ff5a5f", "p2": "#12b886", "p3": "#7c5cff", "p4": "#2f5bff", "p5": "#ff5a5f"}
os.makedirs(os.path.join(H, "couv"), exist_ok=True)
for k in (sys.argv[1:] or S):
    t = S[k]["titre"]; pub = "POUR LES CLIENTS" if S[k]["public"] == "clients" else "DEVENIR PARTENAIRE"
    html = f"""<html><head><meta charset="utf-8"><style>
@font-face {{ font-family: ID; src: url(file://{F}/InterDisplay-Black.otf); font-weight: 900; }}
body {{ margin: 0; width: 1080px; height: 1920px; background: {BG[k]}; font-family: ID; color: #fff; position: relative; overflow: hidden; }}
.b {{ position: absolute; top: 160px; left: 0; right: 0; text-align: center; font: 900 44px ID; letter-spacing: .32em; }}
.c {{ position: absolute; left: 290px; top: 420px; width: 500px; height: 500px; border-radius: 50%; background: rgba(255,255,255,.22); padding: 120px; box-sizing: border-box; }}
.t {{ position: absolute; left: 70px; right: 70px; top: 1040px; text-align: center; font: 900 {min(150, int(3900 / len(t)))}px/1.02 ID; letter-spacing: -.02em; }}
.p {{ position: absolute; left: 50%; top: 1600px; transform: translateX(-50%); padding: 26px 56px; border-radius: 999px; background: #fff4e6; color: #7a1f3d; font: 900 44px ID; white-space: nowrap; letter-spacing: .08em; }}
.n {{ position: absolute; right: 70px; top: 60px; font: 900 40px ID; opacity: .7; }}
</style></head><body><div class="b">KADIO NETWORK</div><div class="c">{V.ic(IC[k])}</div><div class="t">{t}</div><div class="p">{pub}</div></body></html>"""
    f = os.path.join(H, "couv", k + ".html"); open(f, "w").write(html)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto(process.argv[1]);await p.waitForTimeout(500);await p.screenshot({path:process.argv[2],type:'jpeg',quality:92});await b.close();})();"
    subprocess.run(["node", "-e", js, "file://" + f, os.path.join(H, "couv", k + ".jpg")], check=True, env=dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"]).decode().strip()))
    os.remove(f); print("ok", k)
