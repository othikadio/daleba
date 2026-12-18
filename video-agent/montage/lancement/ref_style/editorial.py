"""KADIO Network — « La coiffure change au Québec », version style éditorial (affiche suisse) :
papier clair / bordeaux profond, découpes noir et blanc, un seul accent rouge, typo cinétique synchronisée mot à mot sur la voix off.
build(DU, MOTS) -> (css, body, js, VO, T)
"""
import random, re, unicodedata

RED, INK, PAP = "#e1262d", "#231a1e", "#f1ece6"
VOF = {"i0": "md_i0", "i1": "md_i1", "n0": "m0", "n1": "m1", "n2": "m2", "f0": "md_f0", "n3": "m3"}

CSS = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-600-normal.woff2); font-weight: 600; }
#root { background: #e4e1dc; font-family: ID; }
.s { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.s.lt { background: radial-gradient(120% 80% at 50% 35%, #f2f0ec 0%, #e4e1dc 60%, #d5d1cb 100%); color: #231a1e; }
.s.dk { background: radial-gradient(120% 80% at 50% 40%, #5c1f35 0%, #3b1223 60%, #2b0c19 100%); color: #f1ece6; }
.cam { position: absolute; inset: 0; transform-origin: 50% 45%; }
.ab { position: absolute; }
.cut { position: absolute; transform-origin: 50% 100%; }
.dot { position: absolute; border-radius: 50%; background: #e1262d; }
.sq { position: absolute; background: #e1262d; transform-origin: 50% 100%; }
.fr { position: absolute; border: 3px solid #e1262d; }
.bgt { position: absolute; white-space: nowrap; font: 900 300px/0.85 ID; letter-spacing: -.05em; }
.lt .bgt { color: rgba(35,26,30,.075); } .dk .bgt { color: rgba(241,236,230,.07); }
.bgt.ol { color: transparent !important; -webkit-text-stroke: 2px rgba(241,236,230,.18); }
.kp { position: absolute; white-space: nowrap; }
.kp .sm { overflow: hidden; padding-bottom: 4px; } .kp .sm span { display: inline-block; font: 400 60px/1.05 IS; letter-spacing: -.02em; }
.kp .bw { overflow: hidden; padding-bottom: 10px; margin-top: -4px; } .kp b { display: inline-block; font-family: ID; font-weight: 700; line-height: .98; letter-spacing: -.05em; }
.lab { position: absolute; font: 600 21px/1.35 IS; letter-spacing: .14em; text-transform: uppercase; white-space: nowrap; }
.lt .lab { color: rgba(35,26,30,.72); } .dk .lab { color: rgba(241,236,230,.7); }
.hd { position: absolute; left: 76px; top: 236px; font: 900 40px/0.95 ID; letter-spacing: -.02em; }
.hd small { display: block; margin-top: 14px; font: 400 18px/1.35 IS; letter-spacing: 0; width: 240px; opacity: .7; }
svg.ln { position: absolute; overflow: visible; }
.lst { position: absolute; left: 360px; }
.rcp { position: absolute; background: #f7f5f1; border: 3px solid #231a1e; padding: 46px 44px; }
.rcp .h { font: 900 46px ID; letter-spacing: .02em; } .rcp .m { font: 600 20px IS; letter-spacing: .16em; margin-top: 8px; opacity: .65; }
.rcp .r { display: flex; gap: 14px; align-items: baseline; margin-top: 44px; font: 600 26px IS; letter-spacing: .12em; }
.rcp .r i { flex: 1; border-bottom: 3px dotted rgba(35,26,30,.4); }
.rcp .r em { font-style: normal; color: #e1262d; }
"""


def _n(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", s)


def build(DU, MOTS):
    # ---------- calendrier ----------
    S = {}; t = .5
    for k in VOF:
        if k == "n3": t += .25
        S[k] = round(t, 2); t += DU[k] + .55
    T = round(S["n3"] + DU["n3"] + 3.0, 2)

    def w(k, mot, n=0):
        m = [x for x in MOTS[VOF[k]] if _n(x[0]) == _n(mot)]
        return round(S[k] + m[n][1], 2)

    VO = [dict(file=k + ".wav", t=S[k]) for k in VOF]
    H, J = [], []
    rnd = random.Random(7)
    uid = [0]

    def nid(p):
        uid[0] += 1; return f"{p}{uid[0]}"

    # ---------- briques ----------
    def pair(small, big, ts, tb, te, x=80, y=330, al="left", fs=150, col=None):
        i = nid("k"); fs = min(fs, int((1080 - 2 * x if al == "center" else 1000 - x) / (.5 * max(len(big), 1))))
        pos = f"left:0;right:0;text-align:center" if al == "center" else f"left:{x}px"
        c = f"color:{col};" if col else ""
        H.append(f'<div class="kp" id="{i}" style="{pos};top:{y}px;{c}"><div class="sm"><span>{small}</span></div><div class="bw"><b style="font-size:{fs}px">{big}</b></div></div>')
        t0 = min(ts, tb) - .02
        J.append(f'show("#{i}",{t0},{te});fin("#{i} .sm span",{ts},.4,{{yPercent:115}},{{yPercent:0,ease:"power3.out"}});'
                 f'fin("#{i} b",{tb},.5,{{yPercent:112,scale:1.06}},{{yPercent:0,scale:1,ease:"expo.out"}});'
                 f'tl.to("#{i}",{{y:-26,opacity:0,duration:.16,ease:"power2.in"}},{te - .16});tl.set("#{i}",{{y:0}},0);'
                 f'cue({tb},"type-click.wav",.12);')
        return i

    def cut(img, x, y, h, t0, te, enter="up", push=.06):
        i = nid("c")
        H.append(f'<img class="cut" id="{i}" src="{img}.png" style="left:{x}px;top:{y}px;height:{h}px">')
        a = {"up": "{y:160,opacity:0}", "right": "{x:260,opacity:0}", "left": "{x:-260,opacity:0}"}[enter]
        J.append(f'fin("#{i}",{t0},.8,{a},{{x:0,y:0,opacity:1,ease:"expo.out"}});kb("#{i}",{t0},{te - t0},{{scale:1}},{{scale:{1 + push}}});')
        return i

    def dot(cx, cy, r, t0, col=RED, snd=True):
        i = nid("d")
        H.append(f'<div class="dot" id="{i}" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;background:{col}"></div>')
        J.append(f'fin("#{i}",{t0},.65,{{scale:0}},{{scale:1,ease:"back.out(1.5)"}});' + (f'cue({t0},"pop-bubble.wav",.22);' if snd else ""))
        return i

    def sq(x, y, wd, ht, t0):
        i = nid("q")
        H.append(f'<div class="sq" id="{i}" style="left:{x}px;top:{y}px;width:{wd}px;height:{ht}px"></div>')
        J.append(f'fin("#{i}",{t0},.6,{{scaleY:0}},{{scaleY:1,ease:"expo.out"}});cue({t0},"woosh-air.wav",.18);')

    def frame(x, y, wd, ht, t0, col=RED):
        i = nid("f")
        H.append(f'<div class="fr" id="{i}" style="left:{x}px;top:{y}px;width:{wd}px;height:{ht}px;border-color:{col}"></div>')
        J.append(f'fin("#{i}",{t0},.9,{{clipPath:"inset(0% 100% 100% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",ease:"power3.inOut"}});')

    def ring(cx, cy, r, t0, te, col=RED, dash=False, sw=2.5, rot=0):
        i = nid("r"); L = round(6.2832 * r, 1)
        da = 'stroke-dasharray="6 12"' if dash else f'stroke-dasharray="{L}" stroke-dashoffset="{L}"'
        H.append(f'<svg class="ln" id="{i}" style="left:{cx - r - 4}px;top:{cy - r - 4}px" width="{2 * r + 8}" height="{2 * r + 8}"><circle cx="{r + 4}" cy="{r + 4}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" {da}/></svg>')
        if dash:
            J.append(f'fin("#{i}",{t0},.8,{{opacity:0,scale:.9}},{{opacity:1,scale:1,ease:"power2.out"}});kb("#{i}",{t0},{te - t0},{{rotation:0}},{{rotation:{rot or 35}}});')
        else:
            J.append(f'fin("#{i} circle",{t0},1.2,{{attr:{{"stroke-dashoffset":{L}}}}},{{attr:{{"stroke-dashoffset":0}},ease:"power2.inOut"}});')

    def bgt(txt, x, y, size, t0, te, dx=-90, ol=False, rot=0):
        i = nid("b")
        H.append(f'<div class="bgt{" ol" if ol else ""}" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px;transform:rotate({rot}deg)">{txt}</div>')
        J.append(f'kb("#{i}",{t0},{te - t0},{{x:0}},{{x:{dx}}});fin("#{i}",{t0},.6,{{opacity:0}},{{opacity:1}});')

    def lab(txt, x, y, t0, al="left"):
        i = nid("l"); st = f"left:{x}px" if al == "left" else f"right:{x}px;text-align:right"
        H.append(f'<div class="lab" id="{i}" style="{st};top:{y}px">{txt}</div>')
        J.append(f'fin("#{i}",{t0},.5,{{opacity:0,x:{-18 if al == "left" else 18}}},{{opacity:1,x:0,ease:"power2.out"}});')

    def cross(x, y, t0, col=INK):
        i = nid("x")
        H.append(f'<svg class="ln" id="{i}" style="left:{x - 22}px;top:{y - 22}px" width="44" height="44"><path d="M22 0v44M0 22h44" stroke="{col}" stroke-width="2" opacity=".6"/></svg>')
        J.append(f'fin("#{i}",{t0},.5,{{rotation:-90,opacity:0}},{{rotation:0,opacity:1,ease:"power3.out"}});')

    def barcode(x, y, wd, ht, t0, col=INK, vert=False):
        i = nid("bc"); xs, bars = 0, []
        while xs < wd:
            b = rnd.choice([2, 2, 3, 5, 7]); bars.append(f'<rect x="{xs}" y="0" width="{b}" height="{ht}"/>'); xs += b + rnd.choice([3, 4, 6])
        tr = f"transform:rotate(90deg);transform-origin:0 0;" if vert else ""
        H.append(f'<svg class="ln" id="{i}" style="left:{x}px;top:{y}px;{tr}" width="{wd}" height="{ht}"><g fill="{col}" opacity=".8">{"".join(bars)}</g></svg>')
        J.append(f'fin("#{i}",{t0},.6,{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",ease:"power2.out"}});')

    def qr(x, y, sz, t0, col=INK):
        i = nid("qr"); n = 21; c = sz / n; r = []
        for a in range(n):
            for b in range(n):
                fz = any(a0 <= a < a0 + 7 and b0 <= b < b0 + 7 for a0, b0 in ((0, 0), (0, 14), (14, 0)))
                if fz:
                    aa, bb = a % 7 if a < 7 else (a - 14), b % 7 if b < 7 else (b - 14)
                    on = aa in (0, 6) or bb in (0, 6) or (2 <= aa <= 4 and 2 <= bb <= 4)
                else:
                    on = rnd.random() < .45
                if on: r.append(f'<rect x="{b * c:.1f}" y="{a * c:.1f}" width="{c + .3:.1f}" height="{c + .3:.1f}"/>')
        H.append(f'<svg class="ln" id="{i}" style="left:{x}px;top:{y}px" width="{sz}" height="{sz}"><g fill="{col}">{"".join(r)}</g></svg>')
        J.append(f'fin("#{i}",{t0},.5,{{opacity:0,scale:.8}},{{opacity:1,scale:1,ease:"back.out(2)"}});')

    def header(t0, sub="Réseau de coiffeuses certifiées — chez elle, chez vous ou au salon."):
        i = nid("h")
        H.append(f'<div class="hd" id="{i}">KADIO<br>NETWORK<small>{sub}</small></div>')
        J.append(f'fin("#{i}",{t0},.5,{{opacity:0,y:-14}},{{opacity:1,y:0,ease:"power2.out"}});')

    def scene(t0, te, dark=False, punch=True, snd="whoosh-fast.wav"):
        i = nid("s")
        H.append(f'<div class="s {"dk" if dark else "lt"}" id="{i}"><div class="cam" id="{i}c">')
        J.append(f'show("#{i}",{t0},{te});kb("#{i}c",{t0},{te - t0},{{scale:1}},{{scale:1.045}});')
        if punch: J.append(f'fin("#{i}",{t0},.55,{{scale:1.1}},{{scale:1,ease:"expo.out"}});')
        if snd: J.append(f'cue({t0 - .08},"{snd}",.25);')

    def end():
        H.append("</div></div>")

    # ================= 1. Samedi matin, −22° (papier) =================
    a, b = 0, S["i1"] - .25
    scene(a, b, punch=False, snd=None)
    bgt("−22°", -60, 1170, 560, a, b, dx=-110)
    ring(720, 1060, 420, .4, b, dash=True, col=INK, sw=2)
    dot(720, 1060, 300, .35)
    ring(720, 1060, 470, .7, b, col=RED)
    cut("d3", 540, 520, 1120, .2, b)
    header(.5); lab("N°01 — 2026", 76, 250, .6, al="right"); qr(912, 300, 92, .9)
    cross(110, 1210, .8); cross(975, 640, 1.0)
    lab("Longueuil, QC — 45.53°N 73.51°O<br>Temp. ext. −22 °C · 08:42", 76, 1450, 1.0); barcode(76, 1530, 250, 42, 1.2)
    pair("samedi", "matin", w("i0", "samedi"), w("i0", "matin"), w("i0", "moins") - .05, y=560)
    pair("dehors,", "−22°", w("i0", "dehors"), w("i0", "moins"), w("i0", "encore") - .1, y=560, fs=170)
    pair("encore", "sortir ?", w("i0", "encore"), w("i0", "sortir"), w("i0", "pour") - .05, y=560)
    pair("pour se faire", "coiffer", w("i0", "pour"), w("i0", "coiffer"), b, y=560)
    end()

    # ================= 2. Et si… elle venait à vous (bordeaux) =================
    a, b = S["i1"] - .25, S["n0"] - .25
    scene(a, b, dark=True)
    bgt("À DOMICILE", 40, 1000, 300, a, b, dx=-260, ol=True)
    i = nid("pl"); H.append(f'<div class="dot" id="{i}" style="left:-280px;top:1240px;width:1640px;height:1640px;background:radial-gradient(circle at 50% 20%,#ef3a40,#b51a24 60%)"></div>')
    J.append(f'fin("#{i}",{a},1.4,{{y:380}},{{y:0,ease:"power3.out"}});')
    ring(540, 900, 300, a + .3, b, dash=True, col=PAP, sw=2, rot=-40)
    i = cut("d2", 270, 760, 960, a + .15, b, enter="right", push=.04)
    J.append(f'kb("#{i}",{a + .9},{b - a - .9},{{x:0}},{{x:-120}});')
    lab("Kadio Network — lancement", 76, 250, a + .3); lab("Coiffeuse mobile · certifiée", 76, 250, a + .5, al="right")
    cross(980, 1180, a + .6, col=PAP)
    pair("et si,", "cette fois", w("i1", "et"), w("i1", "cette"), w("i1", "c") - .05, al="center", y=430)
    pair("c'était votre", "coiffeuse", w("i1", "c"), w("i1", "coiffeuse"), w("i1", "qui") - .05, al="center", y=430)
    pair("qui venait", "à vous ?", w("i1", "qui"), w("i1", "a"), b, al="center", y=430)
    end()

    # ================= 3a. Découvrez Kadio Network (papier) =================
    a, b = S["n0"] - .25, w("n0", "votre", 0) - .12
    scene(a, b)
    bgt("NETWORK", -20, 1330, 330, a, b, dx=-200)
    frame(250, 700, 580, 740, a + .5)
    sq(290, 740, 500, 660, a + .2)
    i = nid("ph")
    H.append(f'''<svg class="ln" id="{i}" style="left:345px;top:640px" width="390" height="780" viewBox="0 0 390 780">
<rect x="4" y="4" width="382" height="772" rx="58" fill="#f2f0ec" stroke="{INK}" stroke-width="6"/>
<rect x="150" y="26" width="90" height="22" rx="11" fill="{INK}"/>
<text x="195" y="190" text-anchor="middle" font-family="ID" font-weight="900" font-size="64" fill="{INK}" letter-spacing="-2">kadio<tspan fill="{RED}">.</tspan></text>
<g fill="none" stroke="{INK}" stroke-width="3" opacity=".55"><rect x="44" y="260" width="302" height="74" rx="37"/><rect x="44" y="360" width="302" height="74" rx="37"/><rect x="44" y="460" width="302" height="74" rx="37"/></g>
<g fill="{INK}" opacity=".55"><circle cx="86" cy="297" r="12"/><circle cx="86" cy="397" r="12"/><circle cx="86" cy="497" r="12"/></g>
<rect x="44" y="600" width="302" height="92" rx="46" fill="{RED}"/>
<text x="195" y="657" text-anchor="middle" font-family="IS" font-weight="600" font-size="28" letter-spacing="4" fill="#f7f5f1">RÉSERVER</text></svg>''')
    J.append(f'fin("#{i}",{a + .35},.9,{{y:260,rotation:6,opacity:0}},{{y:0,rotation:-5,opacity:1,ease:"expo.out"}});cue({a + .35},"whoosh-cine.wav",.2);')
    header(a + .3, "Choisissez votre coiffure, votre pro, votre lieu."); qr(880, 1080, 110, a + .9)
    barcode(960, 520, 300, 40, a + 1.0, vert=True); cross(140, 1520, a + .7)
    lab("App · réservation en ligne", 76, 1530, a + .8); lab("Réseau · Québec", 76, 250, a + .6, al="right")
    pair("découvrez", "Kadio Network", w("n0", "decouvrez"), w("n0", "cadio"), w("n0", "le") - .05, y=420)
    pair("le réseau qui", "vous permet", w("n0", "le"), w("n0", "vous"), w("n0", "de") - .05, y=420)
    pair("de", "choisir", w("n0", "de"), w("n0", "choisir"), b, y=420)
    end()

    # ================= 3b. votre coiffure / pro / lieu (papier) =================
    a, b = b, S["n1"] - .25
    scene(a, b, snd="shutter.wav")
    bgt("CHOIX", 1010, 260, 420, a, b, dx=0, rot=90)
    i = nid("vl"); H.append(f'<svg class="ln" id="{i}" style="left:248px;top:520px" width="6" height="960"><path d="M3 0v960" stroke="{INK}" stroke-width="2.5" stroke-dasharray="960" stroke-dashoffset="960"/></svg>')
    J.append(f'fin("#{i} path",{a},{b - a - .5},{{attr:{{"stroke-dashoffset":960}}}},{{attr:{{"stroke-dashoffset":0}},ease:"none"}});')
    header(a, "Trois choix. Une seule app.")
    items = [("01", "coiffure", w("n0", "votre", 0), w("n0", "coiffure")), ("02", "professionnel", w("n0", "votre", 1), w("n0", "professionnel")), ("03", "lieu", w("n0", "votre", 2), w("n0", "lieu"))]
    for k, (num, big, ts, tb) in enumerate(items):
        cy = 640 + 340 * k
        dot(250, cy, 70, ts)
        i = nid("nm"); H.append(f'<div class="lab" id="{i}" style="left:190px;top:{cy - 14}px;width:120px;text-align:center;color:#f7f5f1;font-size:26px">{num}</div>')
        J.append(f'fin("#{i}",{ts + .15},.3,{{opacity:0}},{{opacity:1}});')
        pair("votre", big, ts, tb, b, x=360, y=cy - 96, fs=130)
    lab("Coiffure · pro · lieu", 76, 1530, a + .4)
    end()

    # ================= 4. Chez elle / chez vous / au salon / vous choisissez =================
    a, b = S["n1"] - .25, w("n1", "directement") - .1
    scene(a, b, snd="shutter.wav")
    bgt("CHEZ ELLE", -40, 1360, 300, a, b, dx=-160)
    dot(560, 1080, 370, a + .1, snd=False); ring(560, 1080, 430, a + .2, b, dash=True, col=INK, sw=2)
    cut("ref", 105, 760, 960, a + .05, b, push=.05)
    lab("Lieu 01 / 03", 76, 250, a + .2, al="right"); header(a + .1, "Chez votre coiffeuse.")
    pair("chez votre", "coiffeuse", w("n1", "chez", 0), w("n1", "coiffeuse"), b, y=520)
    end()
    a, b = b, w("n1", "ou") - .1
    scene(a, b, snd="shutter.wav")
    bgt("CHEZ VOUS", -40, 1360, 300, a, b, dx=-160)
    frame(210, 720, 660, 760, a + .1); sq(250, 760, 580, 680, a)
    cut("e1", 171, 640, 1100, a + .05, b, push=.05)
    lab("Lieu 02 / 03", 76, 250, a + .1, al="right"); header(a, "Directement chez vous.")
    pair("directement", "chez vous", w("n1", "directement"), w("n1", "chez", 1), b, y=440)
    end()
    a, b = b, w("n1", "c") - .1
    scene(a, b, snd="shutter.wav")
    bgt("SALON", -40, 1360, 340, a, b, dx=-160)
    dot(570, 1040, 360, a, snd=False); ring(570, 1040, 410, a + .1, b, col=RED)
    cut("d1", 170, 620, 1120, a + .05, b, push=.05)
    lab("Lieu 03 / 03", 76, 250, a + .1, al="right"); header(a, "Ou dans notre salon, à Longueuil.")
    pair("ou dans", "notre salon", w("n1", "ou"), w("n1", "notre"), b, y=440)
    end()
    a, b = b, S["n2"] - .25
    scene(a, b, dark=True)
    bgt("VOUS", -30, 1180, 560, a, b, dx=-140, ol=True)
    dot(540, 1000, 330, a + .05)
    ring(540, 1000, 400, a + .15, b, dash=True, col=PAP, sw=2)
    lab("Votre choix", 76, 250, a + .2); lab("01 · 02 · 03", 76, 250, a + .3, al="right")
    pair("c'est vous qui", "choisissez.", w("n1", "c"), w("n1", "choisissez"), b, al="center", y=880, col=PAP, fs=140)
    end()

    # ================= 5a. Professionnels formés, standards (bordeaux) =================
    a, b = S["n2"] - .25, w("n2", "des", 1) - .12
    scene(a, b, dark=True)
    bgt("STANDARDS", 0, 1150, 300, a, b, dx=-420)
    dot(700, 860, 280, a + .15, snd=False)
    ring(700, 860, 330, a + .3, b, col=PAP, sw=2)
    cut("e3", 330, 600, 1180, a + .05, b, push=.05)
    lab("Formation · 4 modules", 76, 250, a + .3); lab("Certifiée Kadio", 76, 250, a + .4, al="right")
    cross(140, 1300, a + .5, col=PAP); barcode(76, 1500, 240, 40, a + .6, col=PAP)
    pair("des professionnels", "formés", w("n2", "des"), w("n2", "formes"), w("n2", "selon") - .05, y=360)
    pair("selon les", "standards", w("n2", "selon"), w("n2", "standards"), b, y=360)
    end()

    # ================= 5b. Tarifs annoncés avant le rendez-vous (papier) =================
    a, b = b, S["f0"] - .25
    scene(a, b)
    bgt("PRIX", -30, 1320, 480, a, b, dx=-150)
    sq(200, 820, 680, 620, a)
    i = nid("rc")
    H.append(f'''<div class="rcp" id="{i}" style="left:290px;top:660px;width:500px;height:720px"><div class="h">kadio<span style="color:{RED}">.</span></div><div class="m">Reçu · rendez-vous</div>
<div class="r">Service<i></i></div><div class="r">Déplacement<i></i></div><div class="r">Total<i></i><em>Confirmé</em></div></div>''')
    J.append(f'fin("#{i}",{a + .02},.8,{{y:240,rotation:5,opacity:0}},{{y:0,rotation:-4,opacity:1,ease:"expo.out"}});cue({a + .02},"whoosh-cine.wav",.18);')
    barcode(345, 1240, 400, 70, a + .8)
    i = nid("st"); H.append(f'<svg class="ln" id="{i}" style="left:690px;top:1170px" width="190" height="190" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{RED}"/><path d="M6.5 12.5 10.5 16.5 17.5 8" fill="none" stroke="#f7f5f1" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    J.append(f'fin("#{i}",{w("n2", "annonces")},.55,{{scale:2.2,opacity:0,rotation:-25}},{{scale:1,opacity:1,rotation:0,ease:"back.out(1.8)"}});cue({w("n2", "annonces")},"cut_hit_sub.wav",.3);')
    header(a, "Le prix est connu avant de réserver."); cross(980, 700, a + .5)
    pair("des tarifs", "annoncés", w("n2", "des", 1), w("n2", "annonces"), w("n2", "avant") - .05, y=420)
    pair("avant votre", "rendez-vous", w("n2", "avant"), w("n2", "rendez"), b, y=420)
    end()

    # ================= 6. Le résultat (papier) =================
    a, b = S["f0"] - .25, S["n3"] - .3
    scene(a, b, snd="whoosh-cine.wav")
    bgt("MAGNIFIQUE", -30, 1360, 300, a, b, dx=-520)
    frame(150, 650, 780, 860, a + .4)
    dot(600, 960, 330, a + .1, snd=False)
    cut("f1", 124, 640, 1080, a + .05, b, push=.06)
    header(a + .2, "Sans même sortir de chez vous."); lab("Résultat", 76, 250, a + .3, al="right")
    cross(120, 1560, a + .6)
    pair("le", "résultat", w("f0", "le"), w("f0", "resultat"), w("f0", "une") - .05, y=430)
    pair("une coiffure", "magnifique", w("f0", "une"), w("f0", "magnifique"), w("f0", "sans") - .05, y=430)
    pair("sans même sortir", "de chez vous", w("f0", "sans"), w("f0", "chez"), b, y=430)
    J.append(f'cue({w("f0", "magnifique")},"sparkle.wav",.2);')
    end()

    # ================= 7. Fin : kadio. (bordeaux) =================
    a, b = S["n3"] - .3, T
    scene(a, b, dark=True, punch=False, snd="woosh-air.wav")
    i = nid("lg"); H.append(f'<div class="ab" id="{i}" style="left:0;right:0;top:760px;text-align:center;font:700 200px ID;letter-spacing:-.06em">kadio<span style="color:{RED}">.</span></div>')
    J.append(f'fin("#{i}",{w("n3", "cadio")},.9,{{opacity:0,scale:.92,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",ease:"expo.out"}});cue({w("n3", "cadio")},"cut_hit_sub.wav",.3);')
    i = nid("tg"); H.append(f'<div class="ab" id="{i}" style="left:0;right:0;top:1010px;text-align:center;font:400 54px IS;letter-spacing:-.01em"><span id="{i}a">votre coiffure,</span> <span id="{i}b">à votre façon.</span></div>')
    J.append(f'fin("#{i}a",{w("n3", "votre")},.5,{{opacity:0,y:20}},{{opacity:1,y:0,ease:"power3.out"}});fin("#{i}b",{w("n3", "a")},.5,{{opacity:0,y:20}},{{opacity:1,y:0,ease:"power3.out"}});')
    i = nid("ul"); H.append(f'<div class="ab" id="{i}" style="left:440px;top:1110px;width:200px;height:4px;background:{RED};transform-origin:0 50%"></div>')
    J.append(f'fin("#{i}",{w("n3", "facon")},.6,{{scaleX:0}},{{scaleX:1,ease:"power3.inOut"}});')
    lab("Kadio.ca", 0, 1180, w("n3", "facon") + .6); J[-1] = J[-1]  # centré via style ci-dessous
    H[-1] = H[-1].replace('style="left:0px;', 'style="left:0;right:0;text-align:center;letter-spacing:.32em;font-size:28px;')
    lab("Kadio Network — 2026", 76, 250, a + .3); lab("Longueuil, QC", 76, 250, a + .4, al="right")
    end()

    return CSS, "\n".join(H), "\n".join(J), VO, T
