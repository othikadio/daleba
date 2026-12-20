"""Style « violet » : voix off rapide + typographie cinétique (mots en italique gras), fond gris clair,
lignes pointillées qui dérivent, cartes violettes d'où sortent des coiffures détourées, liste à points.
D'après une vidéo de référence envoyée par Kadio (déc. 2026) ; seul le style est repris, aucune personne ni marque."""
import random

PU, PU2, GRY, INK = "#5a2d6e", "#7b4a91", "#8d8794", "#2b2230"

CSS = """
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
body { background: #e9e8eb; }
#root { background: #e9e8eb; overflow: hidden; font-family: InterD, sans-serif; color: #2b2230; }
#bg { position: absolute; inset: 0; background: radial-gradient(ellipse 120% 80% at 50% 40%, #f3f2f4, #e3e1e5 70%, #d8d5da); }
#grain { position: absolute; inset: 0; opacity: .04; mix-blend-mode: multiply; pointer-events: none; z-index: 90;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='256' height='256'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='256' height='256' filter='url(%23n)'/></svg>"); }
.a { position: absolute; }
.sc { position: absolute; inset: 0; visibility: hidden; perspective: 1600px; }
.w { position: absolute; display: block; white-space: normal; left: 0; right: 0; text-align: center; font-weight: 900; font-style: italic; letter-spacing: -.045em; line-height: .95; }
.sm { font: italic 700 54px InterD; color: #8d8794; letter-spacing: -.02em; }
.kin { color: #5a2d6e; text-shadow: 0 10px 24px rgba(90,45,110,.22); }
.pill { display: inline-block; padding: 6px 34px 14px; border-radius: 34px; background: linear-gradient(160deg,#7b4a91,#4a2259); color: #fff;
  box-shadow: 0 18px 40px rgba(74,34,89,.35), inset 0 2px 0 rgba(255,255,255,.18); }
.card { position: absolute; border-radius: 40px; background: linear-gradient(150deg,#6f3f86 0%,#4a2259 55%,#3a1a47 100%);
  box-shadow: 0 50px 100px rgba(58,26,71,.35), inset 0 2px 0 rgba(255,255,255,.15); }
.cut { position: absolute; object-fit: contain; object-position: 50% 100%; }
.gray { filter: grayscale(1) contrast(1.12) brightness(1.02) drop-shadow(0 30px 40px rgba(0,0,0,.25)); }
.sil { filter: grayscale(1) brightness(.16) contrast(1.4) drop-shadow(0 20px 30px rgba(0,0,0,.3)); }
.li { position: absolute; left: 150px; display: flex; align-items: center; gap: 26px; font: 700 46px InterD; color: #3d3343; }
.li i { width: 26px; height: 26px; border-radius: 50%; background: #3d3343; flex: none; }
.wm { position: absolute; right: 44px; bottom: 56px; font: 700 26px InterD; color: rgba(43,34,48,.45); text-align: right; z-index: 80; line-height: 1.25; }
.wm b { display: block; font: 900 30px InterD; color: rgba(43,34,48,.7); }
"""

ICON = '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="#5a2d6e" stroke-width="2" stroke-linecap="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.6 7.6L20 18M8.6 16.4L20 6"/></svg>'
QR = '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="#5a2d6e"><rect x="2" y="2" width="8" height="8" rx="1.5"/><rect x="14" y="2" width="8" height="8" rx="1.5"/><rect x="2" y="14" width="8" height="8" rx="1.5"/><rect x="4.5" y="4.5" width="3" height="3" fill="#fff"/><rect x="16.5" y="4.5" width="3" height="3" fill="#fff"/><rect x="4.5" y="16.5" width="3" height="3" fill="#fff"/><rect x="14" y="14" width="3" height="3"/><rect x="19" y="14" width="3" height="3"/><rect x="16.5" y="16.5" width="3" height="3"/><rect x="14" y="19" width="3" height="3"/><rect x="19" y="19" width="3" height="3"/></svg>'
ICONS = {"ciseaux": ICON, "qr": QR}


def build(spec, durs, mots):
    """spec : fiche de scripts.py ; durs : durée de chaque ligne de voix ; mots : [[mot, début, fin], ...] par ligne"""
    H, J, VO = [], [], []
    n = [0]
    def nid(p):
        n[0] += 1; return f"{p}{n[0]}"
    def fin(sel, t, d, f, to): J.append(f'fin("{sel}",{t:.3f},{d},{{{f}}},{{{to}}});')
    def to(sel, t, d, props, ease="expo.inOut"): J.append(f'tl.to("{sel}",{{{props},duration:{d},ease:"{ease}"}},{t:.3f});')
    def cue(t, f, g): J.append(f'cue({t:.3f},"{f}",{g});')
    def scene(a, b):
        i = nid("s"); H.append(f'<div class="sc" id="{i}">'); J.append(f'show("#{i}",{a:.3f},{b:.3f});'); return i
    def pop(sel, t, d=.4, big=False):
        fin(sel, t, d, f'opacity:0,y:{40 if big else 24},scale:{.7 if big else .85},filter:"blur(12px)"', 'opacity:1,y:0,scale:1,filter:"blur(0px)",ease:"back.out(1.8)"')
    def out(sel, t, d=.25):
        to(sel, t, d, 'opacity:0,scale:1.08,filter:"blur(14px)"', "power2.in")

    # temps de chaque ligne de voix
    T0, gap = .35, .12; starts = []
    t = T0
    for i, d in enumerate(durs):
        starts.append(round(t, 3)); VO.append({"file": f"l{i}.wav", "t": round(t, 3)}); t += d + gap
    tend = t
    W = lambda i: [(w, starts[i] + a, starts[i] + b) for w, a, b in mots[i]]   # mots en temps absolu
    def at(i, frac): return starts[i] + durs[i] * frac
    P = spec["photos"]
    g = lambda k, d: spec.get(k, d)
    E = spec.get("end", ["Kadio", "COIFFURE", "kadiocoiffure.com", "514 919-5970", "615 Antoinette-Robidoux · Longueuil"])

    H.append('<div id="bg" class="a"></div>')
    # lignes pointillées qui dérivent
    paths = ["M-100,260 C200,120 420,420 760,180 S1100,60 1250,200", "M-80,1500 C260,1380 380,1760 720,1600 S1060,1380 1200,1480", "M900,-50 C760,300 1100,520 980,900"]
    H.append('<svg class="a" style="left:0;top:0;overflow:visible" width="1080" height="1920">' + "".join(
        f'<path id="dl{j}" d="{p}" fill="none" stroke="#8d8794" stroke-width="4" stroke-dasharray="16 14" stroke-linecap="round" opacity=".55"/>' for j, p in enumerate(paths)) + "</svg>")
    T = round(tend + 2.6, 2)
    for j in range(3):
        J.append(f'tl.fromTo("#dl{j}",{{strokeDashoffset:0,x:0}},{{strokeDashoffset:{-600 - j * 200},x:{(-1) ** j * 60},duration:{T},ease:"none"}},0);')
    H.append(f'<div class="wm" id="wm"><b>{g("wm1", "Kadio Coiffure")}</b>{g("wm2", "@kadiocoiffure")}</div>')

    # ---------- ligne 0a : accroche (petits mots gris puis pastille violette)
    ws = W(0); split = at(0, .5)
    i0 = [k for k, (_, a, _) in enumerate(ws) if a < split]
    a0, b0 = starts[0] - .05, split
    scene(a0, b0)
    h0, h1 = spec["hook"]
    tx = spec["l"][0].replace("?", "").split()
    hk = [j for j, w in enumerate(tx) if w.lower().strip(",.") == h0.lower().split()[0]]
    first = tx[:min(hk[0] if hk else 3, 5)] or tx[:3]
    sm = nid("h")
    H.append(f'<div class="w sm" style="top:760px">' + " ".join(f'<span id="{sm}_{k}" style="display:inline-block">{w}</span>' for k, w in enumerate(first)) + "</div>")
    for k in range(len(first)):
        tk = ws[min(k, len(ws) - 1)][1]; pop(f"#{sm}_{k}", tk); cue(tk, "type-click.wav", .14)
    pv = nid("pv")
    H.append(f'<div class="w" id="{pv}" style="top:850px"><span class="pill"><span style="font:italic 700 40px InterD;display:block;margin-bottom:-4px;opacity:.85">{h0}</span><span style="font:italic 900 92px InterD;letter-spacing:-.045em">{h1}</span></span></div>')
    tp = ws[min(len(i0) - 1, len(first))][1] if len(i0) > len(first) else at(0, .3)
    pop(f"#{pv}", tp, .45, True); cue(tp, "pop-bubble.wav", .3)
    out(f"#{pv}", b0 - .22); out(f'#{sm}_0, [id^={sm}_]', b0 - .22)
    H.append("</div>")

    # ---------- ligne 0b : la carte violette d'où sort la silhouette
    a1, b1 = split, starts[1] - .02
    scene(a1, b1)
    cd = nid("cd")
    H.append(f'<div class="card" id="{cd}" style="left:250px;top:620px;width:580px;height:780px"></div>')
    H.append(f'<div class="a" style="left:250px;top:0;width:580px;height:1130px;overflow:hidden"><img class="cut sil" id="{cd}s" src="cut/{P[0]}.png" style="left:-20px;top:330px;width:620px;height:900px"></div>')
    fz = 112 if len(spec["fix"]) <= 12 else 84
    H.append(f'<div class="w" id="{cd}t" style="top:{1170 if fz == 112 else 1150}px;left:270px;right:270px;color:#fff"><div style="font:italic 700 40px InterD;color:#d9cce0">{g("pref", "un seul salon peut")}</div><div style="font:italic 900 {fz}px InterD;letter-spacing:-.05em;line-height:.95">{spec["fix"]}</div></div>')
    fin(f"#{cd}", a1, .5, 'scaleY:.15,scaleX:.6,opacity:0', 'scaleY:1,scaleX:1,opacity:1,ease:"expo.out"')
    fin(f"#{cd}s", a1 + .18, .7, 'y:420,opacity:0', 'y:0,opacity:1,ease:"expo.out"')
    pop(f"#{cd}t", a1 + .45, .45, True)
    cue(a1, "whoosh-fast.wav", .3); cue(a1 + .45, "cut_hit_sub.wav", .35)
    to(f"#{cd}, #{cd}t", b1 - .3, .3, 'scale:.5,opacity:0,y:-200,filter:"blur(16px)"', "power3.in")
    to(f"#{cd}s", b1 - .3, .3, "scale:.5,opacity:0,y:-200", "power3.in")
    H.append("</div>")

    # ---------- lignes 1-4 : carte nom + liste à points
    a2, b2 = starts[1], starts[5] - .02
    scene(a2, b2)
    nc = nid("nc")
    H.append(f'<div class="card" id="{nc}" style="left:110px;top:520px;width:860px;height:440px;overflow:hidden"></div>')
    H.append(f'<div class="w" id="{nc}t1" style="top:610px;color:#fff;font-size:150px;text-align:left;left:150px">{g("n1", "Kadio")}</div>')
    H.append(f'<img class="cut gray" id="{nc}p" src="cut/{P[1]}.png" style="left:560px;top:330px;width:400px;height:630px">')
    H.append(f'<div class="w" id="{nc}t2" style="top:760px;color:#fff;font-size:118px;text-align:left;left:150px">{g("n2", "Coiffure")}</div>')
    H.append(f'<div class="a" id="{nc}u" style="left:156px;top:900px;font:700 32px InterD;color:#d9cce0">{g("sub", "Longueuil · Rive-Sud")}</div>')
    fin(f"#{nc}", a2, .5, 'scaleX:.2,scaleY:.3,opacity:0', 'scaleX:1,scaleY:1,opacity:1,ease:"expo.out"')
    fin(f"#{nc}t1", a2 + .15, .45, 'x:-80,opacity:0,filter:"blur(14px)"', 'x:0,opacity:1,filter:"blur(0px)",ease:"expo.out"')
    fin(f"#{nc}t2", a2 + .25, .45, 'x:-80,opacity:0,filter:"blur(14px)"', 'x:0,opacity:1,filter:"blur(0px)",ease:"expo.out"')
    fin(f"#{nc}p", a2 + .2, .6, 'y:300,opacity:0', 'y:0,opacity:1,ease:"expo.out"')
    fin(f"#{nc}u", a2 + .45, .4, 'opacity:0', 'opacity:1')
    cue(a2, "whoosh-fast.wav", .28); cue(a2 + .2, "pop-bubble.wav", .25)
    # liste : ligne verticale + points
    L = spec["list"]; ln = nid("ln")
    H.append(f'<div class="a" id="{ln}" style="left:162px;top:980px;width:4px;height:{len(L) * 92}px;background:#3d3343;transform-origin:50% 0"></div>')
    times = []
    w2, w3, w4 = W(2), W(3), W(4)
    k3 = len(w2)
    for k in range(min(3, len(L))):
        times.append(w2[min(k * max(1, k3 // 3), k3 - 1)][1])
    times.append(starts[3] + .1); times.append(starts[4] + .1)
    for k, it in enumerate(L):
        li = nid("li"); tk = times[k]
        H.append(f'<div class="li" id="{li}" style="top:{1000 + k * 92}px"><i></i><span>{it}</span></div>')
        fin(f"#{li}", tk, .35, 'opacity:0,x:-30,filter:"blur(8px)"', 'opacity:1,x:0,filter:"blur(0px)",ease:"expo.out"')
        J.append(f'tl.fromTo("#{ln}",{{scaleY:{k / len(L):.3f}}},{{scaleY:{(k + 1) / len(L):.3f},duration:.3,ease:"power2.out"}},{tk:.3f});')
        cue(tk, "click.wav", .3)
    J.append(f'tl.set("#{ln}",{{scaleY:0}},0);')
    to(f"#{nc}, #{nc}t1, #{nc}t2, #{nc}p, #{nc}u", b2 - .35, .35, 'x:-1100', "power3.in")
    to(f'#{ln}, [id^=li]', b2 - .3, .3, 'opacity:0,x:-200', "power3.in")
    cue(b2 - .35, "whoosh-fast.wav", .25)
    H.append("</div>")

    # ---------- ligne 5a : mot cinétique
    a3 = starts[5]; s5 = at(5, .45)
    scene(a3, s5)
    kw = spec["kin"].split(" "); kn = nid("kn")
    H.append(f'<div class="w" style="top:820px"><div class="sm" id="{kn}a">&nbsp;</div><div class="kin" style="font-size:{150 if len(spec["kin"]) < 12 else 118}px">' + " ".join(
        f'<span id="{kn}{j}" style="display:inline-block">{w}</span>' for j, w in enumerate(kw)) + "</div></div>")
    pop(f"#{kn}a", a3); cue(a3, "type-click.wav", .15)
    for j in range(len(kw)):
        pop(f"#{kn}{j}", a3 + .12 + j * .14, .4, True); cue(a3 + .12 + j * .14, "pop-bubble.wav", .2)
    out(f"#{kn}a, [id^={kn}]", s5 - .22)
    H.append("</div>")

    # ---------- ligne 5b : grande photo noir et blanc + « KADIO fait tout »
    b5 = starts[6] - .02
    scene(s5, b5)
    bp = nid("bp")
    H.append(f'<img class="cut gray" id="{bp}" src="cut/{P[2]}.png" style="left:40px;top:620px;width:1000px;height:1300px">')
    H.append(f'<div class="w" id="{bp}t" style="top:330px"><span class="pill" style="font:italic 900 56px InterD;padding:4px 26px 10px">{g("pill", "KADIO")}</span> <span class="sm" style="color:{INK}">{g("big_s", "fait")}</span>'
             f'<div class="kin" id="{bp}b" style="font-size:150px;margin-top:6px">{spec["big"]}</div></div>')
    fin(f"#{bp}", s5, .7, 'scale:1.15,y:120,opacity:0,filter:"grayscale(1) contrast(1.12) blur(18px)"', 'scale:1,y:0,opacity:1,filter:"grayscale(1) contrast(1.12) blur(0px)",ease:"expo.out"')
    J.append(f'tl.to("#{bp}",{{scale:1.06,duration:{b5 - s5:.2f},ease:"none"}},{s5 + .7:.3f});')
    pop(f"#{bp}t", s5 + .2, .4, True); cue(s5, "cut_hit_sub.wav", .4); cue(s5 + .2, "pop-bubble.wav", .22)
    to(f"#{bp}t", b5 - .3, .3, 'opacity:0,filter:"blur(22px)",x:60', "power2.in")
    to(f"#{bp}", b5 - .3, .3, 'opacity:0,filter:"grayscale(1) contrast(1.12) blur(22px)",x:60', "power2.in")
    H.append("</div>")

    # ---------- ligne 6 : petite boîte violette d'où sort l'outil + « c'est notre métier »
    a6, b6 = starts[6], starts[7] - .02
    scene(a6, b6)
    bx = nid("bx")
    H.append(f'<div class="a" id="{bx}i" style="left:430px;top:640px;width:220px;height:220px">{ICONS[g("ic", "ciseaux")]}</div>')
    H.append(f'<div class="card" id="{bx}" style="left:300px;top:780px;width:480px;height:190px;border-radius:36px"></div>')
    H.append(f'<div class="w" id="{bx}t" style="top:1040px"><div class="sm">{g("m1", "c\'est notre")}</div><div class="kin" style="font-size:150px">{g("m2", "métier")}</div></div>')
    fin(f"#{bx}", a6, .45, 'scaleX:.3,opacity:0', 'scaleX:1,opacity:1,ease:"expo.out"')
    J.append(f'tl.set("#{bx}i",{{filter:"drop-shadow(0 20px 30px rgba(74,34,89,.5))"}},0);')
    fin(f"#{bx}i", a6 + .15, .55, 'y:180,opacity:0,rotation:-30', 'y:0,opacity:1,rotation:0,ease:"back.out(1.6)"')
    pop(f"#{bx}t", a6 + .3, .45, True); cue(a6, "whoosh-fast.wav", .25); cue(a6 + .3, "pop-bubble.wav", .25)
    out(f"#{bx}, #{bx}i, #{bx}t", b6 - .25)
    H.append("</div>")

    # ---------- ligne 7 : « on te fait quelque chose de beau ? » puis fin
    a7 = starts[7]; e7 = tend
    scene(a7, e7)
    fb = nid("fb")
    H.append(f'<div class="w" style="top:780px"><div class="sm" id="{fb}a">{g("e1", "on te fait")}</div><div class="kin" id="{fb}b" style="font-size:140px">{g("e2", "quelque chose")}</div>'
             f'<div style="margin-top:14px"><span class="pill" id="{fb}c" style="font:italic 900 58px InterD;padding:4px 30px 12px">{g("e3", "de beau ?")}</span></div></div>')
    w7 = W(7); n7 = len(w7)
    pop(f"#{fb}a", a7 + .05); pop(f"#{fb}b", w7[min(4, n7 - 1)][1] if n7 > 4 else at(7, .4), .45, True); pop(f"#{fb}c", w7[-2][1] if n7 > 2 else at(7, .75), .45, True)
    cue(a7 + .05, "type-click.wav", .15); cue(at(7, .4), "pop-bubble.wav", .22); cue(at(7, .78), "pop-bubble.wav", .25)
    out(f"#{fb}a, #{fb}b, #{fb}c", e7 - .25)
    H.append("</div>")

    scene(e7, T + 1)
    lg = nid("lg")
    H.append(f'<div class="card" id="{lg}c" style="left:140px;top:640px;width:800px;height:560px"></div>'
             f'<div class="w" id="{lg}" style="top:720px;color:#fff"><div style="font-size:170px">{E[0]}</div><div style="font:700 44px InterD;letter-spacing:.4em;color:#d9cce0;font-style:normal">{E[1]}</div>'
             f'<div style="font:700 40px InterD;margin-top:60px;font-style:normal">{E[2]}</div><div style="font:900 52px InterD;margin-top:16px;font-style:normal">{E[3]}</div></div>'
             f'<div class="a" id="{lg}a" style="left:0;right:0;top:1250px;text-align:center;font:700 34px InterD;color:#6b6371">{E[4]}</div>')
    fin(f"#{lg}c", e7, .5, 'scaleY:.2,scaleX:.5,opacity:0', 'scaleY:1,scaleX:1,opacity:1,ease:"expo.out"')
    pop(f"#{lg}", e7 + .15, .5, True); fin(f"#{lg}a", e7 + .5, .4, 'opacity:0,y:20', 'opacity:1,y:0')
    cue(e7, "cut_hit_sub.wav", .45); cue(e7 + .15, "sparkle.wav", .25)
    to("#wm", e7, .3, "opacity:0", "power2.out")
    H.append("</div>")
    return CSS, "".join(H), "".join(J), VO, T
