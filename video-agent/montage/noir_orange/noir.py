"""Style « noir & orange » (référence TikTok « je vais pas te faire un long discours ») adapté à Kadio Coiffure.
Fond noir, accent orange unique, gros titres Archivo Black révélés mot à mot, sous-titres karaoké en bas,
cartes photo qui glissent, bouton « Regarde » cliqué, mosaïque + mot géant, passage blanc par cercle orange,
mots barrés, minuteur, pastilles cochées, numéro, carte de fin orange."""
import re, unicodedata

OR, BK, WH, GR = "#ff5a14", "#0b0b0b", "#f4f1ec", "#6f6a66"
CSS = """
@font-face { font-family: AB; src: url(fonts/archivo-black-latin-400-normal.woff2); }
:root { --bg: #0b0b0b; --fg: #f4f1ec; }
.a { position: absolute; }
.sc { position: absolute; inset: 0; visibility: hidden; }
.hl { position: absolute; left: 50px; right: 50px; text-align: center; font: 400 112px/1.04 AB; text-transform: uppercase; letter-spacing: -.01em; color: #f4f1ec; }
.hl .w { margin: 0 .1em; }
.sub { position: absolute; left: 60px; right: 60px; top: 1640px; text-align: center; font: 700 42px Outfit; color: #f4f1ec; visibility: hidden; }
.sub .w { margin: 0 .13em; }
.card { position: absolute; border-radius: 36px; overflow: hidden; background: #1b1b1b; box-shadow: 0 50px 90px rgba(0,0,0,.55); }
.card img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.pill { position: absolute; display: flex; align-items: center; gap: 18px; padding: 24px 44px; border-radius: 999px; background: #ff5a14; color: #fff; font: 400 44px AB; text-transform: uppercase; white-space: nowrap; }
.ck { width: 46px; height: 46px; border-radius: 50%; background: #fff; display: flex; align-items: center; justify-content: center; }
.strike { position: absolute; height: 14px; background: #ff5a14; transform-origin: 0 50%; border-radius: 7px; }
.mono { position: absolute; font: 600 24px Outfit; letter-spacing: .18em; text-transform: uppercase; }
.top { position: absolute; top: 90px; font: 700 26px Outfit; letter-spacing: .14em; color: #fff; mix-blend-mode: difference; z-index: 50; }
"""


def _n(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)


class N:
    def __init__(self, durs, mots, gap=.32):
        self.H, self.J = [], []; self.k = 0
        self.S, t = [], .45
        for d in durs: self.S.append(round(t, 2)); t += d + gap
        self.TE = round(t, 2); self.durs = durs
        self.W = []
        for i in range(len(durs)):  # mots du script + temps de début (edito.tokens) -> (mot, début, fin)
            m = mots[i]; self.W.append([(w, self.S[i] + a, self.S[i] + (m[j + 1][1] if j + 1 < len(m) else durs[i])) for j, (w, a) in enumerate(m)])

    def id(self, p): self.k += 1; return f"{p}{self.k}"

    def at(self, i, key, occ=0, end=False):
        """temps absolu du mot de la ligne i qui commence par key (normalisé)"""
        key = _n(key); n = 0
        for w, a, b in self.W[i]:
            if _n(w).startswith(key):
                if n == occ: return round(b if end else a, 2)
                n += 1
        return round(self.S[i] + (self.durs[i] if end else 0), 2)

    def ln_end(self, i): return round(self.S[i] + self.durs[i], 2)

    # ---------- briques ----------
    def scene(self, a, b, bg=None):
        i = self.id("sc"); st = f"background:{bg}" if bg else ""
        self.H.append(f'<div class="sc" id="{i}" style="{st}">'); self.J.append(f'show("#{i}",{a},{b});'); return i

    def close(self): self.H.append("</div>")

    def words(self, txt, y, times, size=112, col=WH, colors=None, lh=1.04, sx=0):
        """titre : chaque mot apparaît (flou -> net) à son temps"""
        i = self.id("hl"); ws = txt.split(); out = []
        for j, w in enumerate(ws):
            c = (colors or {}).get(j, col)
            out.append(f'<span class="w" id="{i}w{j}" style="color:{c}">{w}</span>')
            t = times[j] if j < len(times) else times[-1]
            self.J.append(f'fin("#{i}w{j}",{t},.38,{{opacity:0,y:26,filter:"blur(16px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"power3.out"}});cue({t},"type-click.wav",.12);')
        self.H.append(f'<div class="hl" id="{i}" style="top:{y}px;font-size:{size}px;line-height:{lh}">{" ".join(out)}</div>')
        return i

    def out(self, sel, t, d=.3):
        self.J.append(f'tl.to("{sel}",{{opacity:0,filter:"blur(14px)",y:-30,duration:{d},ease:"power2.in"}},{t});')

    def strike(self, x, y, w, t, d=.35):
        i = self.id("st"); self.H.append(f'<div class="strike" id="{i}" style="left:{x}px;top:{y}px;width:{w}px"></div>')
        self.J.append(f'fin("#{i}",{t},{d},{{scaleX:0}},{{scaleX:1,ease:"power3.inOut"}});cue({t},"sweep-small.wav",.25);')
        return i

    def card(self, img, x, y, w, h, t_in, t_out=None, frm="right", pos="50% 50%"):
        i = self.id("cd")
        self.H.append(f'<div class="card" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="photos/{img}.jpg" style="object-position:{pos}"></div>')
        a = {"right": "{x:1100,rotation:8,opacity:1}", "fade": "{opacity:0,scale:1.06}", "up": "{y:900,rotation:-4,opacity:1}"}[frm]
        self.J.append(f'fin("#{i}",{t_in},.55,{a},{{x:0,y:0,rotation:0,opacity:1,scale:1,ease:"expo.out"}});kb("#{i} img",{t_in},{(t_out or t_in + 3) - t_in + .6},{{scale:1.04}},{{scale:1.14}});')
        if frm == "right": self.J.append(f'cue({t_in},"whoosh-fast.wav",.28);')
        if t_out: self.J.append(f'tl.to("#{i}",{{x:-1150,rotation:-7,filter:"blur(8px)",duration:.5,ease:"expo.in"}},{t_out - .25});')
        return i

    def pill(self, txt, cx, cy, t, check=True, col=OR, fg="#fff"):
        i = self.id("pl"); ck = f'<span class="ck"><svg width="28" height="28" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="{OR}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>' if check else ""
        self.H.append(f'<div class="pill" id="{i}" style="left:{cx}px;top:{cy}px;transform:translate(-50%,-50%);background:{col};color:{fg}">{txt}{ck}</div>')
        self.J.append(f'fin("#{i}",{t},.45,{{opacity:0,scale:.6,xPercent:-50,yPercent:-50}},{{opacity:1,scale:1,xPercent:-50,yPercent:-50,ease:"back.out(2.2)"}});cue({t},"pop-bubble.wav",.3);')
        return i

    def subs(self, ends, zones=()):
        """sous-titres karaoké : 3-4 mots par groupe, mot courant en orange"""
        for li, ws in enumerate(self.W):
            grp, cur = [], []
            for w in ws:
                cur.append(w)
                if len(cur) >= 4 or w[0].endswith((",", ".", "?", "!")): grp.append(cur); cur = []
            if cur: grp.append(cur)
            for g, gw in enumerate(grp):
                base, hi = WH, OR
                for za, zb, zbase, zhi in zones:
                    if za <= gw[0][1] < zb: base, hi = zbase, zhi
                a = gw[0][1] - .05; b = grp[g + 1][0][1] - .05 if g + 1 < len(grp) else min(gw[-1][2] + .35, ends[li])
                i = self.id("sb"); sp = []
                for j, (w, ta, tb) in enumerate(gw):
                    sp.append(f'<span class="w" id="{i}w{j}">{w}</span>')
                    self.J.append(f'tl.set("#{i}w{j}",{{color:"{hi}"}},{round(ta, 2)});')
                    if j + 1 < len(gw): self.J.append(f'tl.set("#{i}w{j}",{{color:"{base}"}},{round(gw[j + 1][1], 2)});')
                    self.J.append(f'tl.set("#{i}w{j}",{{color:"{base}"}},0);')
                self.H.append(f'<div class="sub" id="{i}">{" ".join(sp)}</div>')
                self.J.append(f'show("#{i}",{round(a, 2)},{round(b, 2)});')

    def phone(self, x, y, w, inner, t, frm="up"):
        i = self.id("ph"); h = int(w * 2.05)
        self.H.append(f'<div class="a" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{int(w * .16)}px;background:#151515;border:6px solid #2c2c2c;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6)">{inner}<div class="a" style="left:{w // 2 - 50}px;top:14px;width:100px;height:26px;border-radius:13px;background:#000"></div></div>')
        self.J.append(f'fin("#{i}",{t},.7,{{y:700,rotation:6,opacity:0}},{{y:0,rotation:0,opacity:1,ease:"expo.out"}});cue({t},"woosh-air.wav",.25);')
        return i


def build(durs, mots):
    C = N(durs, mots); H, J, S, at = C.H, C.J, C.S, C.at
    E = [C.ln_end(i) for i in range(len(durs))]
    nx = lambda i: round(S[i + 1] - .12, 2) if i + 1 < len(S) else C.TE
    T_END = C.TE; T = round(T_END + 3.6, 2)

    # ---------- 0. « je vais pas te faire un long discours » + bouton REGARDE ----------
    a, b = 0, round(S[1] - .05, 2)
    C.scene(a, b)
    w0 = [at(0, k) for k in ("je", "vais", "pas", "te", "faire", "un", "long", "discours")]
    h1 = C.words("JE VAIS PAS TE FAIRE UN", 520, w0[:6], size=118)
    h2 = C.words("LONG DISCOURS.", 790, w0[6:], size=118, col=OR)
    s1 = C.strike(70, 850, 940, at(0, "discours", end=True) + .05)
    tR = at(0, "regarde"); C.out(f"#{h1},#{h2},#{s1}", tR - .35)
    i = C.id("rg")
    H.append(f'<div class="a" id="{i}" style="left:390px;top:900px;width:300px;height:104px;border-radius:52px;background:{OR}"></div>')
    H.append(f'<div class="a" id="{i}t" style="left:390px;top:900px;width:300px;height:104px;display:flex;align-items:center;justify-content:center;gap:14px;font:400 40px AB;color:#fff">▶ REGARDE</div>')
    J.append(f'fin("#{i},#{i}t",{tR},.45,{{scale:.4,opacity:0}},{{scale:1,opacity:1,ease:"back.out(2)"}});cue({tR},"pop-bubble.wav",.3);')
    # curseur qui clique
    tC = at(0, "plutot")
    H.append(f'<svg class="a" id="{i}c" style="left:0;top:0" width="70" height="90" viewBox="0 0 24 30"><path d="M2 2 L2 24 L8 18 L12 28 L16 26 L12 17 L20 17 Z" fill="#fff" stroke="#000" stroke-width="1.4"/></svg>')
    J.append(f'fin("#{i}c",{tR + .1},.7,{{x:820,y:1400,opacity:0}},{{x:560,y:960,opacity:1,ease:"power3.out"}});')
    J.append(f'tl.to("#{i}c",{{scale:.8,duration:.08,yoyo:true,repeat:1}},{tC});tl.to("#{i}",{{scale:.92,duration:.08,yoyo:true,repeat:1}},{tC});cue({tC},"click.wav",.5);')
    # le bouton devient la carte
    J.append(f'tl.to("#{i}t,#{i}c",{{opacity:0,duration:.15}},{tC + .18});')
    J.append(f'tl.to("#{i}",{{left:160,top:500,width:760,height:1010,borderRadius:36,duration:.55,ease:"expo.inOut"}},{tC + .2});cue({tC + .2},"whoosh-cine.wav",.3);')
    C.close()

    # ---------- 1-3. cartes des réalisations ----------
    a, b = round(S[1] - .05, 2), round(S[4] - .1, 2)
    C.scene(a, b)
    seq = [("b7", 1, "dégradé", "DÉGRADÉ", "AU BARBIER", "50% 30%"), ("h_croises", 1, "nattes", "NATTES", "+ DESIGN", "50% 50%"),
           ("h_twists", 2, "twists", "TWISTS", "", "50% 40%"), ("l3", 2, "retwist", "RETWIST", "DE LOCS", "50% 30%"),
           ("d_boucles", 3, "mise", "MISE EN PLIS", "COMPLÈTE", "50% 40%")]
    ts = [at(li, k) - .15 for _, li, k, *_ in seq]; ts[0] = a
    for j, (img, li, k, t1, t2, pos) in enumerate(seq):
        ta = ts[j]; tb = ts[j + 1] if j + 1 < len(seq) else None
        C.card(img, 160, 500, 760, 1010, ta, tb, frm="fade" if j == 0 else "right", pos=pos)
        hl = C.words(t1, 250, [ta + .15] * 3, size=120)
        h2 = C.words(t2, 380, [ta + .35] * 3, size=84, col=OR) if t2 else None
        lb = C.id("lb"); H.append(f'<div class="mono" id="{lb}" style="left:200px;top:1440px;color:#fff;background:rgba(0,0,0,.55);padding:10px 18px;border-radius:10px">0{j + 1} / 05</div>')
        J.append(f'fin("#{lb}",{ta + .4},.3,{{opacity:0}},{{opacity:1}});')
        if tb: C.out(f"#{hl}" + (f",#{h2}" if h2 else "") + f",#{lb}", tb - .1, .2)
    C.close()

    # ---------- 4. mosaïque + KADIO. ----------
    a, b = round(S[4] - .1, 2), round(E[4] + .35, 2)
    C.scene(a, b)
    G = ["b1", "s_design", "h_locks", "b4", "d_brillance", "bt3", "l2", "h_nattes", "b13", "s_locks", "d_fin", "b10"]
    gi = C.id("gr"); H.append(f'<div class="a" id="{gi}" style="inset:0">')
    for j, g in enumerate(G):
        x = 66 + (j % 3) * 324; y = 200 + (j // 3) * 350
        q = C.id("g"); H.append(f'<div class="card" id="{q}" style="left:{x}px;top:{y}px;width:300px;height:330px;border-radius:22px"><img src="photos/{g}.jpg"></div>')
        J.append(f'fin("#{q}",{a + .03 * j},.5,{{scale:.4,opacity:0,rotation:{(-1) ** j * 6}}},{{scale:1,opacity:1,rotation:0,ease:"expo.out"}});')
    H.append("</div>"); J.append(f'cue({a},"swoosh-wind.wav",.3);')
    tK = at(4, "kad")
    J.append(f'tl.to("#{gi}",{{filter:"blur(7px) brightness(.4)",scale:1.06,duration:.4}},{tK - .1});')
    k = C.id("kd"); H.append(f'<div class="a" id="{k}" style="left:0;right:0;top:760px;text-align:center;font:400 250px AB;color:{OR};letter-spacing:-.03em">KADIO.</div>')
    J.append(f'fin("#{k}",{tK},.4,{{scale:1.5,opacity:0}},{{scale:1,opacity:1,ease:"expo.out"}});cue({tK},"cut_hit_sub.wav",.4);')
    # cercle orange qui envahit l'écran -> section blanche
    tW = round(E[4] + .05, 2); c = C.id("ci")
    H.append(f'<div class="a" id="{c}" style="left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:{OR}"></div>')
    J.append(f'fin("#{c}",{tW},.42,{{scale:0}},{{scale:4.2,ease:"expo.in"}});cue({tW},"whoosh-cine.wav",.32);')
    C.close()

    # ---------- 5. section blanche : contours, finitions, détails, tout ----------
    a, b = round(E[4] + .35, 2), round(S[6] - .1, 2)
    C.scene(a, b, bg=WH)
    ci = C.id("cw"); H.append(f'<div class="a" id="{ci}" style="left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:{OR}"></div>')
    J.append(f'fin("#{ci}",{a},.4,{{scale:4.2}},{{scale:0,ease:"expo.out"}});')
    items = [("contours", "01 — LES CONTOURS", None), ("finitions", "02 — LES FINITIONS", "l2"), ("details", "03 — LES DÉTAILS", "s_design")]
    for j, (kw, lab, img) in enumerate(items):
        t = at(5, kw) if kw != "details" else at(5, "det")
        x = 52 + j * 333; y = 760
        lb = C.id("ml"); H.append(f'<div class="mono" id="{lb}" style="left:{x}px;top:{y - 50}px;color:{BK};font-size:20px">{lab}</div>')
        q = C.id("bc")
        inner = f'<img src="photos/{img}.jpg">' if img else f'<div class="a" style="inset:0;display:flex;align-items:center;justify-content:center;font:400 40px AB;color:#fff">CONT<span style="color:{OR}">O</span>URS</div>'
        H.append(f'<div class="card" id="{q}" style="left:{x}px;top:{y}px;width:310px;height:310px;border-radius:26px;background:{BK};box-shadow:0 30px 60px rgba(0,0,0,.18)">{inner}</div>')
        J.append(f'fin("#{q}",{t},.5,{{y:120,opacity:0,scale:.85}},{{y:0,opacity:1,scale:1,ease:"expo.out"}});fin("#{lb}",{t + .1},.3,{{opacity:0,x:-14}},{{opacity:1,x:0}});cue({t},"pop-hard.wav",.25);')
    tT = at(5, "tout")
    C.words("TOUT.", 1200, [tT], size=210, col=BK)
    J.append(f'cue({tT},"cut_hit_sub.wav",.3);')
    C.close()

    # ---------- 6-8. le plus dur ? / se retournent / minuteur / ça marche ----------
    a, b = round(S[6] - .1, 2), round(S[9] - .1, 2)
    C.scene(a, b)
    C.words("LE PLUS DUR ?", 260, [at(6, "le"), at(6, "plus"), at(6, "dur")], size=104)
    C.words("FAIRE LA COIFFURE", 400, [at(6, "faire")] * 2 + [at(6, "coiffure")], size=76, col=GR)
    C.strike(170, 432, 740, at(6, "coiffure", end=True))
    C.words("LES GENS SE", 540, [at(7, "les"), at(7, "gens"), at(7, "se")], size=92)
    C.words("RETOURNENT.", 640, [at(7, "retournent")], size=108, col=OR)
    ph = C.phone(375, 880, 330, '<img class="a" src="photos/b5.jpg" style="inset:0;width:100%;height:100%;object-fit:cover">', at(7, "retournent") - .1)
    tM = S[8]
    J.append(f'tl.to("#{ph}",{{x:-235,duration:.6,ease:"expo.inOut"}},{tM});')
    tm = C.id("tm")
    H.append(f'<svg class="a" id="{tm}r" style="left:560px;top:1000px" width="340" height="340" viewBox="0 0 340 340"><circle cx="170" cy="170" r="150" fill="none" stroke="#2a2a2a" stroke-width="14"/><circle id="{tm}p" cx="170" cy="170" r="150" fill="none" stroke="{OR}" stroke-width="14" stroke-linecap="round" pathLength="1" stroke-dasharray="1" transform="rotate(-90 170 170)"/></svg>')
    H.append(f'<div class="a" id="{tm}t" style="left:560px;top:1120px;width:340px;text-align:center;font:400 84px AB;color:#fff">00:00</div>')
    tOK = at(8, "marche")
    J.append(f'fin("#{tm}r,#{tm}t",{tM + .2},.5,{{scale:.5,opacity:0}},{{scale:1,opacity:1,ease:"back.out(1.8)"}});')
    J.append(f'kb("#{tm}p",{tM + .2},{tOK - tM - .2},{{strokeDashoffset:1}},{{strokeDashoffset:.15}});')
    s0 = int(tM)
    for s in range(s0, int(tOK) + 1):
        J.append(f'tl.set("#{tm}t",{{textContent:"00:{s:02d}"}},{max(tM + .2, s)});')
        if s > s0: J.append(f'cue({s},"fit_tick_domino.wav",.18);')
    J.append(f'tl.set("#{tm}t",{{textContent:"00:{s0:02d}"}},0);')
    J.append(f'tl.to("#{tm}r,#{tm}t",{{scale:.3,opacity:0,duration:.2}},{tOK - .15});')
    ok = C.id("ok")
    H.append(f'<div class="a" id="{ok}" style="left:610px;top:1050px;width:240px;height:240px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center"><svg width="140" height="140" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
    H.append(f'<div class="a" id="{ok}t" style="left:500px;top:1330px;width:460px;text-align:center;font:400 64px AB;color:#fff">ÇA MARCHE.</div>')
    J.append(f'fin("#{ok}",{tOK},.5,{{scale:0,rotation:-40}},{{scale:1,rotation:0,ease:"back.out(2.4)"}});fin("#{ok}t",{tOK + .15},.4,{{opacity:0,y:20}},{{opacity:1,y:0}});cue({tOK},"notif-positive.wav",.35);')
    C.close()

    # ---------- 9. t'as… pastilles cochées ----------
    a, b = round(S[9] - .1, 2), round(S[10] - .1, 2)
    C.scene(a, b)
    C.words("T'AS...", 420, [at(9, "tas") if at(9, "tas") != S[9] else S[9] + .3], size=150)
    for j, (kw, txt) in enumerate([("mariage", "UN MARIAGE"), ("rentree", "UNE RENTRÉE"), ("shooting", "UN SHOOTING"), ("envie", "ENVIE DE CHANGER")]):
        C.pill(txt, 540, 760 + j * 150, at(9, kw))
    C.close()

    # ---------- 10. bandeau « comme ça ? » ----------
    a, b = round(S[10] - .1, 2), round(S[11] - .1, 2)
    C.scene(a, b)
    R1 = ["b1", "h_croises", "d_brillance", "b7", "l3", "s_design", "b13"]; R2 = ["h_twists", "b4", "d_boucles", "s_locks", "bt1", "l2", "h_nattes"]
    for r, (row, y, dx) in enumerate([(R1, 330, -700), (R2, 1150, 700)]):
        q = C.id("rw"); H.append(f'<div class="a" id="{q}" style="left:{-120 if dx < 0 else -820}px;top:{y}px;width:2700px;height:420px">' + "".join(f'<div class="card" style="left:{j * 350}px;top:0;width:330px;height:420px;border-radius:24px"><img src="photos/{g}.jpg"></div>' for j, g in enumerate(row)) + "</div>")
        J.append(f'kb("#{q}",{a},{b - a + .2},{{x:0}},{{x:{dx}}});')
    bd = C.id("bd"); H.append(f'<div class="a" id="{bd}" style="left:0;top:800px;width:1080px;height:300px;background:{OR};transform-origin:50% 50%"></div>')
    J.append(f'fin("#{bd}",{a},.35,{{scaleY:0}},{{scaleY:1,ease:"expo.out"}});cue({a},"whoosh-fast.wav",.3);')
    C.words("COMME ÇA ?", 880, [at(10, "comme"), at(10, "ca")], size=128)
    C.close()

    # ---------- 11-12. réserve / le numéro ----------
    a, b = round(S[11] - .1, 2), round(S[13] - .1, 2)
    C.scene(a, b)
    scr = (f'<div class="a" style="left:0;right:0;top:0;height:150px;background:#1f1f1f"></div>'
           f'<div class="a" style="left:30px;top:66px;font:700 26px Outfit;color:#fff">Kadio Coiffure</div>'
           f'<div class="a" id="bub1" style="right:24px;top:210px;max-width:260px;padding:16px 20px;border-radius:22px 22px 4px 22px;background:{OR};font:600 24px Outfit;color:#fff">Bonjour ! Je voudrais réserver</div>'
           f'<div class="a" id="bub2" style="left:24px;top:330px;max-width:260px;padding:16px 20px;border-radius:22px 22px 22px 4px;background:#2b2b2b;font:600 24px Outfit;color:#fff">Avec plaisir ! Quel jour te convient ?</div>'
           f'<div class="a" style="left:24px;right:24px;bottom:30px;height:64px;border-radius:32px;background:#232323"></div>')
    ph = C.phone(110, 560, 380, scr, a + .1)
    J.append(f'fin("#bub1",{a + .7},.35,{{opacity:0,y:20,scale:.9}},{{opacity:1,y:0,scale:1,ease:"back.out(2)"}});cue({a + .7},"pop-bubble.wav",.22);')
    J.append(f'fin("#bub2",{a + 1.5},.35,{{opacity:0,y:20,scale:.9}},{{opacity:1,y:0,scale:1,ease:"back.out(2)"}});cue({a + 1.5},"pop-bubble.wav",.22);')
    C.words("KADIOCOIFFURE.COM", 300, [at(11, "kad")], size=78)
    tN = at(11, "numero")
    nm = C.id("nm")
    H.append(f'<div class="a" id="{nm}" style="left:540px;top:930px;font:400 78px/1.1 AB;color:#fff">514<br>919-5970</div>')
    H.append(f'<div class="a" id="{nm}u" style="left:540px;top:1130px;width:440px;height:12px;background:{OR};border-radius:6px;transform-origin:0 50%"></div>')
    H.append(f'<svg class="a" id="{nm}a" style="left:500px;top:1160px" width="160" height="120" viewBox="0 0 160 120"><path class="dr" pathLength="1" d="M150 10 C120 90 70 100 20 80" fill="none" stroke="{OR}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1" /><path d="M20 80 l26 -22 M20 80 l32 10" stroke="{OR}" stroke-width="8" stroke-linecap="round"/></svg>')
    J.append(f'fin("#{nm}",{tN},.45,{{opacity:0,x:60,filter:"blur(12px)"}},{{opacity:1,x:0,filter:"blur(0px)",ease:"expo.out"}});cue({tN},"cut_hit_sub.wav",.3);')
    J.append(f'fin("#{nm}u",{tN + .3},.4,{{scaleX:0}},{{scaleX:1,ease:"power3.inOut"}});fin("#{nm}a",{tN + .45},.4,{{opacity:0}},{{opacity:1}});')
    C.words("ON S'OCCUPE DE TOI.", 1440, [at(12, "on"), at(12, "soccupe"), at(12, "de"), at(12, "toi")], size=74, colors={3: OR})
    C.close()

    # ---------- 13 + fin : carte orange ----------
    a = round(S[13] - .1, 2)
    C.scene(a, T, bg=OR)
    J.append(f'cue({a},"whoosh-cine.wav",.3);')
    k = C.id("fn")
    H.append(f'<div class="a" id="{k}" style="left:0;right:0;top:640px;text-align:center;font:400 240px AB;color:{BK};letter-spacing:-.03em">KADIO</div>')
    H.append(f'<div class="a" id="{k}b" style="left:0;right:0;top:900px;text-align:center;font:400 84px AB;color:{BK};letter-spacing:.2em">COIFFURE</div>')
    H.append(f'<div class="a" id="{k}p" style="left:0;right:0;top:1080px;text-align:center"><span style="display:inline-block;padding:24px 56px;border-radius:999px;background:{BK};color:#fff;font:400 52px AB">514 919-5970</span></div>')
    H.append(f'<div class="a" id="{k}s" style="left:0;right:0;top:1250px;text-align:center;font:700 34px Outfit;color:{BK};letter-spacing:.06em">kadiocoiffure.com · Longueuil</div>')
    tk = at(13, "kad")
    J.append(f'fin("#{k}",{tk},.5,{{opacity:0,y:60,scale:1.1}},{{opacity:1,y:0,scale:1,ease:"expo.out"}});cue({tk},"cut_hit_sub.wav",.4);')
    J.append(f'fin("#{k}b",{tk + .3},.45,{{opacity:0,letterSpacing:"0.6em"}},{{opacity:1,letterSpacing:"0.2em",ease:"power3.out"}});')
    J.append(f'fin("#{k}p",{tk + .8},.5,{{opacity:0,scale:.7}},{{opacity:1,scale:1,ease:"back.out(2)"}});cue({tk + .8},"pop-bubble.wav",.3);fin("#{k}s",{tk + 1.1},.4,{{opacity:0,y:16}},{{opacity:1,y:0}});')
    C.close()

    # ---------- en-tête permanent + sous-titres ----------
    H.append(f'<div class="top" id="tp1" style="left:60px">KADIO COIFFURE</div><div class="top" id="tp2" style="right:60px">@kadiocoiffure</div>')
    J.append(f'show("#tp1,#tp2",0,{a});')
    C.subs([nx(i) for i in range(len(durs))], zones=[(E[4] + .3, S[6] - .1, BK, OR), (S[13] - .15, 999, BK, "#fff")])
    VO = [dict(file=f"l{i}.wav", t=S[i]) for i in range(len(durs))]
    return CSS, "\n".join(H), "\n".join(J), VO, T
