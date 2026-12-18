"""Moteur générique du style « noir & orange » : une vidéo = une liste de blocs (voir serie_spec.py).
Réutilise les briques de noir.py (titres mot à mot, barres, cartes, pastilles, sous-titres karaoké, téléphone)."""
from noir import N, CSS, OR, BK, WH, GR, _n

PH = lambda g: f"photos/{g}.jpg"
DEF_G = ["b1", "s_design", "h_locks", "b4", "d_brillance", "bt3", "l2", "h_nattes", "b13", "s_locks", "d_fin", "b10"]
DEF_R = (["b1", "h_croises", "d_brillance", "b7", "l3", "s_design", "b13"], ["h_twists", "b4", "d_boucles", "s_locks", "bt1", "l2", "h_nattes"])
CHECK = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/></svg>'


class S2(N):
    def __init__(self, durs, mots):
        super().__init__(durs, mots); self.ptr = {}

    def seq(self, li, txt, key=None):
        """temps de chaque mot affiché, en suivant les mots dits de la ligne li (pointeur partagé)"""
        W = self.W[li]; p = self.ptr.get(li, 0); out = []
        if key:
            for j in range(len(W)):
                if _n(W[j][0]).startswith(_n(key)): p = j; break
        prev = W[p][1] if p < len(W) else self.S[li]
        for dw in txt.split():
            k = _n(dw)[:4]; hit = None
            if k:
                for j in range(p, min(p + 6, len(W))):
                    t = _n(W[j][0])
                    if t and (t.startswith(k) or k.startswith(t[:4])): hit = j; break
            if hit is not None: prev = W[hit][1]; p = hit + 1
            else: prev = prev + .1
            out.append(round(prev, 2))
        self.ptr[li] = p
        return out


def fsz(txt, mx=130, w=960):
    return int(min(mx, w / (.78 * max(len(txt), 1))))


def build(durs, mots, spec):
    C = S2(durs, mots); H, J, S, at = C.H, C.J, C.S, C.at
    BL = spec["blocs"]; NL = len(durs)
    E = [C.ln_end(i) for i in range(NL)]
    T = round(C.TE + 3.4, 2)
    A = [0] + [round(S[b["l"][0]] - .1, 2) for b in BL[1:]]
    B = A[1:] + [T]
    zones = []
    t0chrono = None

    for bi, bl in enumerate(BL):
        a, b, t = A[bi], B[bi], bl["t"]; L = bl["l"]
        nxt = BL[bi + 1]["t"] if bi + 1 < len(BL) else None
        C.scene(a, b, bg=WH if t == "blanc" else (OR if t == "fin" else None))
        if t == "blanc": zones.append((a + .2, b, BK, OR))
        if t == "fin": zones.append((a, 999, BK, "#fff"))

        # ------------------------------------------------------------------ titre
        if t == "titre":
            lines = bl["lignes"]; n = len(lines)
            sizes = [fsz(x[0], 132 if n <= 2 else 118) for x in lines]
            has_ph = bool(bl.get("photo")) or bool(bl.get("bouton"))
            tot = sum(int(s * 1.1) for s in sizes)
            y = (330 if has_ph else 960 - tot // 2 - 60)
            ids, ys = [], []
            for x, s in zip(lines, sizes):
                txt, col, li = x[0], x[1], x[2]; key = x[3] if len(x) > 3 and x[3] != "c" else None
                ts = C.seq(li, txt, key)
                c = {"w": WH, "o": OR, "g": GR}[col]
                ids.append(C.words(txt, y, ts, size=s, col=c)); ys.append((y, s, txt, ts)); y += int(s * 1.1)
            for k in bl.get("barre", []):
                yy, s, txt, ts = ys[k]; w = min(980, int(.74 * s * len(txt))); tb = at(*bl["barre_key"]) if bl.get("barre_key") else round(ts[-1] + .35, 2)
                C.strike(540 - w // 2, yy + int(s * .45), w, tb)
            if bl.get("photo"):
                ph = bl["photo"]; ty = y + 50; hh = min(1520 - ty, 900); ww = int(hh * .76)
                C.card(ph, 540 - ww // 2, ty, ww, hh, round(a + .5 if bi else 1.0, 2), frm="up")
            if bl.get("bouton"):
                tR = at(L[0], bl["bouton"]); i = C.id("rg")
                H.append(f'<div class="a" id="{i}" style="left:390px;top:1150px;width:300px;height:104px;border-radius:52px;background:{OR}"></div>')
                H.append(f'<div class="a" id="{i}t" style="left:390px;top:1150px;width:300px;height:104px;display:flex;align-items:center;justify-content:center;font:400 40px AB;color:#fff">▶ REGARDE</div>')
                J.append(f'fin("#{i},#{i}t",{tR},.4,{{scale:.4,opacity:0}},{{scale:1,opacity:1,ease:"back.out(2)"}});cue({tR},"pop-bubble.wav",.3);')
                tC = round(min(tR + .7, b - .7), 2)
                H.append(f'<svg class="a" id="{i}c" style="left:0;top:0" width="70" height="90" viewBox="0 0 24 30"><path d="M2 2 L2 24 L8 18 L12 28 L16 26 L12 17 L20 17 Z" fill="#fff" stroke="#000" stroke-width="1.4"/></svg>')
                J.append(f'fin("#{i}c",{tR + .05},.5,{{x:820,y:1600,opacity:0}},{{x:560,y:1210,opacity:1,ease:"power3.out"}});')
                J.append(f'tl.to("#{i}c",{{scale:.8,duration:.08,yoyo:true,repeat:1}},{tC});tl.to("#{i}",{{scale:.92,duration:.08,yoyo:true,repeat:1}},{tC});cue({tC},"click.wav",.5);')
                J.append(f'tl.to("#{i}t,#{i}c",{{opacity:0,duration:.15}},{tC + .15});')
                J.append(f'tl.to("{",".join("#" + x for x in ids)}",{{opacity:0,filter:"blur(12px)",duration:.3}},{tC + .1});')
                J.append(f'tl.to("#{i}",{{left:160,top:500,width:760,height:1010,borderRadius:36,duration:.5,ease:"expo.inOut"}},{tC + .15});cue({tC + .15},"whoosh-cine.wav",.3);')
            if bl.get("chrono"): t0chrono = a

        # ------------------------------------------------------------------ cartes
        elif t == "cartes":
            it = bl["items"]; ts = [round(at(x[3], x[4]) - .15, 2) for x in it]; ts[0] = a
            for j, (img, t1, t2, li, k) in enumerate(it):
                ta = ts[j]; tb = ts[j + 1] if j + 1 < len(it) else None
                C.card(img, 160, 500, 760, 1010, ta, tb, frm="fade" if j == 0 else "right")
                hl = C.words(t1, 250, [ta + .15] * 4, size=fsz(t1, 120))
                h2 = C.words(t2, 385, [ta + .35] * 6, size=fsz(t2, 80), col=OR) if t2 else None
                lb = C.id("lb"); H.append(f'<div class="mono" id="{lb}" style="left:200px;top:1440px;color:#fff;background:rgba(0,0,0,.55);padding:10px 18px;border-radius:10px">0{j + 1} / 0{len(it)}</div>')
                J.append(f'fin("#{lb}",{ta + .4},.3,{{opacity:0}},{{opacity:1}});')
                if tb: C.out(f"#{hl}" + (f",#{h2}" if h2 else "") + f",#{lb}", tb - .1, .2)
            if bl.get("prix"):
                txt, li, k = bl["prix"]; tp = at(li, k); i = C.id("pp")
                H.append(f'<div class="pill" id="{i}" style="left:540px;top:1430px;transform:translate(-50%,-50%);font-size:46px">{txt}</div>')
                J.append(f'fin("#{i}",{tp},.45,{{opacity:0,scale:.6,xPercent:-50,yPercent:-50}},{{opacity:1,scale:1,xPercent:-50,yPercent:-50,ease:"back.out(2.2)"}});cue({tp},"pop-bubble.wav",.3);')

        # ------------------------------------------------------------------ pastilles
        elif t == "pastilles":
            if bl.get("titre"):
                tx, li = bl["titre"]; C.words(tx, 420, C.seq(li, tx), size=fsz(tx, 130))
            x_mode = bl.get("mode") == "x"; n = len(bl["items"]); y0 = 760 if n > 2 else 820
            for j, (tx, li, k) in enumerate(bl["items"]):
                tk = at(li, k)
                if x_mode:
                    i = C.id("px")
                    H.append(f'<div class="pill" id="{i}" style="left:540px;top:{y0 + j * 160}px;transform:translate(-50%,-50%);background:#262626;color:#bdb6b0">{tx}<span class="ck" style="background:{OR}">{CROSS.format(s=26, c="#fff")}</span></div>')
                    J.append(f'fin("#{i}",{tk},.45,{{opacity:0,scale:.6,xPercent:-50,yPercent:-50}},{{opacity:1,scale:1,xPercent:-50,yPercent:-50,ease:"back.out(2.2)"}});cue({tk},"pop-hard.wav",.28);')
                    J.append(f'tl.to("#{i}",{{rotation:{(-1) ** j * 2},duration:.2}},{tk + .4});')
                else:
                    C.pill(tx, 540, y0 + j * 160, tk)

        # ------------------------------------------------------------------ liste numérotée
        elif t == "liste":
            if bl.get("titre"):
                tx, li = bl["titre"]; C.words(tx, 300, C.seq(li, tx), size=fsz(tx, 120), col=OR)
            mk = bl.get("mark", "ok")
            for j, (num, tx, li, k) in enumerate(bl["items"]):
                tk = at(li, k) - .1; y = 600 + j * 260 if len(bl["items"]) <= 3 else 520 + j * 230
                i = C.id("li")
                ico = (CROSS if mk == "x" else CHECK).format(s=60, c="#fff")
                H.append(f'<div class="a" id="{i}" style="left:60px;right:60px;top:{y}px;height:190px;border-radius:30px;background:#171717;display:flex;align-items:center;gap:34px;padding:0 34px">'
                         f'<span style="font:400 96px AB;color:{OR};min-width:150px">{num}</span><span style="font:400 {fsz(tx, 62, 560)}px AB;color:#fff;flex:1">{tx}</span>'
                         f'<span id="{i}m" style="width:96px;height:96px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center">{ico}</span></div>')
                J.append(f'fin("#{i}",{tk},.5,{{x:-1100}},{{x:0,ease:"expo.out"}});cue({tk},"whoosh-fast.wav",.25);')
                J.append(f'fin("#{i}m",{tk + .45},.4,{{scale:0,rotation:-60}},{{scale:1,rotation:0,ease:"back.out(2.4)"}});cue({tk + .45},"{"pop-hard" if mk == "x" else "pop-bubble"}.wav",.28);')

        # ------------------------------------------------------------------ compteur
        elif t == "compteur":
            li, k = bl["key"]; tk = at(li, k); n = bl["n"]
            if bl.get("titre"):
                tx, l2 = bl["titre"]; C.words(tx, 330, C.seq(l2, tx), size=fsz(tx, 110))
            i = C.id("ct"); pre = bl.get("pre", "")
            H.append(f'<svg class="a" id="{i}r" style="left:140px;top:560px" width="800" height="800" viewBox="0 0 800 800"><circle cx="400" cy="400" r="380" fill="none" stroke="#2a2a2a" stroke-width="3" stroke-dasharray="6 14"/><circle id="{i}p" cx="400" cy="400" r="340" fill="none" stroke="{OR}" stroke-width="16" stroke-linecap="round" pathLength="1" stroke-dasharray="1" transform="rotate(-90 400 400)"/></svg>')
            sz = 260 if len(str(n)) <= 3 else 200
            H.append(f'<div class="a" id="{i}" style="left:0;right:0;top:{870 - sz // 2}px;text-align:center;font:400 {sz}px AB;color:{OR};letter-spacing:-.03em">{pre}0</div>')
            H.append(f'<div class="a" id="{i}s" style="left:0;right:0;top:{900 + sz // 2}px;text-align:center;font:400 64px AB;color:#fff">{bl["suf"]}</div>')
            H.append(f'<div class="mono" id="{i}l" style="left:0;right:0;top:1430px;text-align:center;color:#bdb6b0">{bl["lab"]}</div>')
            J.append(f'fin("#{i}r",{a + .1},.6,{{scale:.6,opacity:0,rotation:-30}},{{scale:1,opacity:1,rotation:0,ease:"expo.out"}});')
            J.append(f'kb("#{i}p",{tk},.9,{{strokeDashoffset:1}},{{strokeDashoffset:0}});')
            if isinstance(n, str):  # « 85,99 »
                ent, dec = n.split(","); steps = 12
                for s in range(steps + 1):
                    v = int(int(ent) * s / steps); J.append(f'tl.set("#{i}",{{textContent:"{pre}{v},{dec if s == steps else "00"}"}},{round(tk + .9 * s / steps, 2)});')
            else:
                steps = min(14, max(n, 1))
                for s in range(steps + 1):
                    J.append(f'tl.set("#{i}",{{textContent:"{pre}{int(round(n * s / steps))}"}},{round(tk + .9 * s / steps, 2)});')
                    if s % 3 == 1: J.append(f'cue({round(tk + .9 * s / steps, 2)},"fit_tick_domino.wav",.14);')
            J.append(f'tl.set("#{i}",{{textContent:"{pre}0"}},0);')
            J.append(f'tl.to("#{i}",{{scale:1.12,duration:.12,yoyo:true,repeat:1}},{tk + .9});cue({tk + .9},"cut_hit_sub.wav",.35);')
            J.append(f'fin("#{i}s",{tk + .95},.4,{{opacity:0,y:24}},{{opacity:1,y:0,ease:"power3.out"}});fin("#{i}l",{tk + 1.1},.4,{{opacity:0}},{{opacity:1}});')

        # ------------------------------------------------------------------ prix (barré puis nouveau)
        elif t == "prix":
            it = bl["items"]; y0 = 520 if len(it) == 2 else 420
            for j, (lab, pr, suf, li, k) in enumerate(it):
                tk = at(li, k) - .1; y = y0 + j * 470; last = j == len(it) - 1
                i = C.id("pr")
                H.append(f'<div class="mono" id="{i}l" style="left:0;right:0;top:{y}px;text-align:center;color:#bdb6b0;font-size:28px">{lab}</div>')
                H.append(f'<div class="a" id="{i}" style="left:0;right:0;top:{y + 60}px;text-align:center;font:400 {200 if len(pr) < 6 else 170}px AB;color:{OR if last else WH};letter-spacing:-.03em">{pr}<span style="font-size:60px;color:#fff"> {suf}</span></div>')
                J.append(f'fin("#{i}l",{tk},.35,{{opacity:0,y:16}},{{opacity:1,y:0}});fin("#{i}",{tk + .05},.5,{{opacity:0,scale:1.4,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",ease:"expo.out"}});cue({tk + .05},"cut_hit_sub.wav",.32);')
                if bl.get("barre") and not last:
                    tn = at(it[j + 1][3], it[j + 1][4]) - .2
                    J.append(f'tl.to("#{i}",{{color:"{GR}",scale:.8,duration:.3}},{tn});')
                    C.strike(300, y + 160, 480, tn + .1)
                if last and len(it) > 1:
                    q = C.id("pk"); H.append(f'<div class="a" id="{q}" style="left:850px;top:{y + 20}px;width:130px;height:130px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center">{CHECK.format(s=80, c="#fff")}</div>')
                    J.append(f'fin("#{q}",{tk + .6},.45,{{scale:0,rotation:-50}},{{scale:1,rotation:0,ease:"back.out(2.4)"}});cue({tk + .6},"notif-positive.wav",.3);')
                if not bl.get("barre") and j == 0 and len(it) > 1:
                    q = C.id("ar"); H.append(f'<div class="a" id="{q}" style="left:0;right:0;top:{y + 330}px;text-align:center;font:400 90px AB;color:{OR}">↓</div>')
                    J.append(f'fin("#{q}",{at(it[1][3], it[1][4]) - .4},.4,{{opacity:0,y:-30}},{{opacity:1,y:0,ease:"back.out(2)"}});')

        # ------------------------------------------------------------------ question (+ faux barré, vrai, téléphone, minuteur)
        elif t == "question":
            q, li = bl["q"]; C.words(q, 260, C.seq(li, q), size=fsz(q, 110))
            y = 400
            if bl.get("faux"):
                fx, li2 = bl["faux"]; ts = C.seq(li2, fx); s = fsz(fx, 78)
                C.words(fx, y, ts, size=s, col=GR); w = min(940, int(.74 * s * len(fx))); C.strike(540 - w // 2, y + int(s * .45), w, ts[-1] + .4); y += 140
            (vl, li3) = bl["vrai"]; tv = None
            for txt, col in vl:
                ts = C.seq(li3, txt); tv = tv or ts[0]; s = fsz(txt, 108)
                C.words(txt, y, ts, size=s, col=OR if col == "o" else WH); y += int(s * 1.05)
            ph = bl.get("photo")
            if ph:
                pid = C.phone(375, 880, 330, f'<img class="a" src="{PH(ph)}" style="inset:0;width:100%;height:100%;object-fit:cover">', round(tv - .1, 2))
            mn = bl.get("minuteur")
            if mn:
                l4, kok, okt = mn; tM = round(max(S[l4] + .3, tv + .6), 2); tOK = at(l4, kok)
                J.append(f'tl.to("#{pid}",{{x:-235,duration:.6,ease:"expo.inOut"}},{tM});')
                tm = C.id("tm")
                H.append(f'<svg class="a" id="{tm}r" style="left:560px;top:1000px" width="340" height="340" viewBox="0 0 340 340"><circle cx="170" cy="170" r="150" fill="none" stroke="#2a2a2a" stroke-width="14"/><circle id="{tm}p" cx="170" cy="170" r="150" fill="none" stroke="{OR}" stroke-width="14" stroke-linecap="round" pathLength="1" stroke-dasharray="1" transform="rotate(-90 170 170)"/></svg>')
                H.append(f'<div class="a" id="{tm}t" style="left:560px;top:1120px;width:340px;text-align:center;font:400 84px AB;color:#fff">00:00</div>')
                J.append(f'fin("#{tm}r,#{tm}t",{tM},.5,{{scale:.5,opacity:0}},{{scale:1,opacity:1,ease:"back.out(1.8)"}});kb("#{tm}p",{tM},{max(.5, tOK - tM)},{{strokeDashoffset:1}},{{strokeDashoffset:.15}});')
                for s_ in range(int(tM), int(tOK) + 1):
                    J.append(f'tl.set("#{tm}t",{{textContent:"00:{s_:02d}"}},{max(tM, s_)});cue({max(tM, s_)},"fit_tick_domino.wav",.15);')
                J.append(f'tl.set("#{tm}t",{{textContent:"00:{int(tM):02d}"}},0);tl.to("#{tm}r,#{tm}t",{{scale:.3,opacity:0,duration:.2}},{tOK - .15});')
                ok = C.id("ok")
                H.append(f'<div class="a" id="{ok}" style="left:610px;top:1050px;width:240px;height:240px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center">{CHECK.format(s=140, c="#fff")}</div>')
                H.append(f'<div class="a" id="{ok}t" style="left:470px;top:1330px;width:520px;text-align:center;font:400 54px AB;color:#fff">{okt}</div>')
                J.append(f'fin("#{ok}",{tOK},.5,{{scale:0,rotation:-40}},{{scale:1,rotation:0,ease:"back.out(2.4)"}});fin("#{ok}t",{tOK + .15},.4,{{opacity:0,y:20}},{{opacity:1,y:0}});cue({tOK},"notif-positive.wav",.35);')

        # ------------------------------------------------------------------ mosaïque + mot géant
        elif t == "mosaique":
            G = bl.get("photos", DEF_G); gi = C.id("gr"); H.append(f'<div class="a" id="{gi}" style="inset:0">')
            for j, g in enumerate(G[:12]):
                x = 66 + (j % 3) * 324; y = 200 + (j // 3) * 350; q = C.id("g")
                H.append(f'<div class="card" id="{q}" style="left:{x}px;top:{y}px;width:300px;height:330px;border-radius:22px"><img src="{PH(g)}"></div>')
                J.append(f'fin("#{q}",{a + .03 * j},.5,{{scale:.4,opacity:0,rotation:{(-1) ** j * 6}}},{{scale:1,opacity:1,rotation:0,ease:"expo.out"}});')
            H.append("</div>"); J.append(f'cue({a},"swoosh-wind.wav",.3);')
            mot, li, k = bl["mot"]; tK = at(li, k)
            J.append(f'tl.to("#{gi}",{{filter:"blur(7px) brightness(.4)",scale:1.06,duration:.4}},{tK - .1});')
            q = C.id("kd"); H.append(f'<div class="a" id="{q}" style="left:0;right:0;top:{960 - fsz(mot, 300) // 2 - 40}px;text-align:center;font:400 {fsz(mot, 300)}px AB;color:{OR};letter-spacing:-.03em">{mot}</div>')
            J.append(f'fin("#{q}",{tK},.4,{{scale:1.5,opacity:0}},{{scale:1,opacity:1,ease:"expo.out"}});cue({tK},"cut_hit_sub.wav",.4);')

        # ------------------------------------------------------------------ section blanche, 3 cartes + mot
        elif t == "blanc":
            ci = C.id("cw"); H.append(f'<div class="a" id="{ci}" style="left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:{OR}"></div>')
            J.append(f'fin("#{ci}",{a},.4,{{scale:4.2}},{{scale:0,ease:"expo.out"}});')
            for j, (lab, img, li, k) in enumerate(bl["items"]):
                tk = at(li, k); x = 52 + j * 333; y = 760
                lb = C.id("ml"); H.append(f'<div class="mono" id="{lb}" style="left:{x}px;top:{y - 50}px;color:{BK};font-size:20px">{lab}</div>')
                q = C.id("bc")
                H.append(f'<div class="card" id="{q}" style="left:{x}px;top:{y}px;width:310px;height:310px;border-radius:26px;background:{BK};box-shadow:0 30px 60px rgba(0,0,0,.18)"><img src="{PH(img)}"></div>')
                J.append(f'fin("#{q}",{tk},.5,{{y:120,opacity:0,scale:.85}},{{y:0,opacity:1,scale:1,ease:"expo.out"}});fin("#{lb}",{tk + .1},.3,{{opacity:0,x:-14}},{{opacity:1,x:0}});cue({tk},"pop-hard.wav",.25);')
            if bl.get("mot"):
                mot, li, k, end = bl["mot"]; tT = at(li, k, end=end) + (.15 if end else 0)
                C.words(mot, 1200, [tT], size=fsz(mot, 210), col=BK); J.append(f'cue({tT},"cut_hit_sub.wav",.3);')

        # ------------------------------------------------------------------ bandeau orange entre deux rangées
        elif t == "bandeau":
            R1, R2 = (bl["photos"][:4] + bl["photos"][:3], bl["photos"][3:] + bl["photos"][:4]) if bl.get("photos") else DEF_R
            for row, y, dx in ((R1, 330, -700), (R2, 1150, 700)):
                q = C.id("rw"); H.append(f'<div class="a" id="{q}" style="left:{-120 if dx < 0 else -820}px;top:{y}px;width:2700px;height:420px">' + "".join(f'<div class="card" style="left:{j * 350}px;top:0;width:330px;height:420px;border-radius:24px"><img src="{PH(g)}"></div>' for j, g in enumerate(row)) + "</div>")
                J.append(f'kb("#{q}",{a},{b - a + .2},{{x:0}},{{x:{dx}}});')
            bd = C.id("bd"); H.append(f'<div class="a" id="{bd}" style="left:0;top:800px;width:1080px;height:300px;background:{OR}"></div>')
            J.append(f'fin("#{bd}",{a},.35,{{scaleY:0}},{{scaleY:1,ease:"expo.out"}});cue({a},"whoosh-fast.wav",.3);')
            mot, li = bl["mot"]; C.words(mot, 950 - fsz(mot, 118) // 2, C.seq(li, mot), size=fsz(mot, 118))

        # ------------------------------------------------------------------ contact : téléphone + numéro
        elif t == "contact":
            li = L[0]
            scr = (f'<div class="a" style="left:0;right:0;top:0;height:150px;background:#1f1f1f"></div>'
                   f'<div class="a" style="left:30px;top:66px;font:700 26px Outfit;color:#fff">Kadio Coiffure</div>'
                   f'<div class="a" id="bu{bi}a" style="right:24px;top:210px;max-width:260px;padding:16px 20px;border-radius:22px 22px 4px 22px;background:{OR};font:600 24px Outfit;color:#fff">Bonjour ! Je voudrais réserver</div>'
                   f'<div class="a" id="bu{bi}b" style="left:24px;top:330px;max-width:260px;padding:16px 20px;border-radius:22px 22px 22px 4px;background:#2b2b2b;font:600 24px Outfit;color:#fff">Avec plaisir ! Quel jour te convient ?</div>'
                   f'<div class="a" style="left:24px;right:24px;bottom:30px;height:64px;border-radius:32px;background:#232323"></div>')
            C.phone(110, 560, 380, scr, a + .1)
            J.append(f'fin("#bu{bi}a",{a + .6},.35,{{opacity:0,y:20,scale:.9}},{{opacity:1,y:0,scale:1,ease:"back.out(2)"}});cue({a + .6},"pop-bubble.wav",.22);')
            J.append(f'fin("#bu{bi}b",{a + 1.3},.35,{{opacity:0,y:20,scale:.9}},{{opacity:1,y:0,scale:1,ease:"back.out(2)"}});cue({a + 1.3},"pop-bubble.wav",.22);')
            C.words("KADIOCOIFFURE.COM", 300, [a + .2], size=78)
            tN = at(*bl["num_key"]) if bl.get("num_key") else (at(li, "numero") if any(_n(w).startswith("numero") for w, *_ in C.W[li]) else round(a + 1.0, 2))
            nm = C.id("nm")
            H.append(f'<div class="a" id="{nm}" style="left:540px;top:930px;font:400 78px/1.1 AB;color:#fff">514<br>919-5970</div>')
            H.append(f'<div class="a" id="{nm}u" style="left:540px;top:1130px;width:440px;height:12px;background:{OR};border-radius:6px;transform-origin:0 50%"></div>')
            J.append(f'fin("#{nm}",{tN},.45,{{opacity:0,x:60,filter:"blur(12px)"}},{{opacity:1,x:0,filter:"blur(0px)",ease:"expo.out"}});cue({tN},"cut_hit_sub.wav",.3);fin("#{nm}u",{tN + .3},.4,{{scaleX:0}},{{scaleX:1,ease:"power3.inOut"}});')
            H.append(f'<div class="mono" id="{nm}a" style="left:540px;top:1180px;color:#bdb6b0;font-size:22px;line-height:1.6">615 ANTOINETTE-ROBIDOUX<br>LONGUEUIL</div>')
            J.append(f'fin("#{nm}a",{tN + .5},.4,{{opacity:0}},{{opacity:1}});')

        # ------------------------------------------------------------------ fin orange
        elif t == "fin":
            J.append(f'cue({a},"whoosh-cine.wav",.3);')
            k = C.id("fn"); tk = at(L[0], "kad")
            H.append(f'<div class="a" id="{k}" style="left:0;right:0;top:640px;text-align:center;font:400 240px AB;color:{BK};letter-spacing:-.03em">KADIO</div>')
            H.append(f'<div class="a" id="{k}b" style="left:0;right:0;top:900px;text-align:center;font:400 84px AB;color:{BK};letter-spacing:.2em">COIFFURE</div>')
            H.append(f'<div class="a" id="{k}p" style="left:0;right:0;top:1080px;text-align:center"><span style="display:inline-block;padding:24px 56px;border-radius:999px;background:{BK};color:#fff;font:400 52px AB">514 919-5970</span></div>')
            H.append(f'<div class="a" id="{k}s" style="left:0;right:0;top:1250px;text-align:center;font:700 34px Outfit;color:{BK};letter-spacing:.06em">kadiocoiffure.com · Longueuil</div>')
            J.append(f'fin("#{k}",{tk},.5,{{opacity:0,y:60,scale:1.1}},{{opacity:1,y:0,scale:1,ease:"expo.out"}});cue({tk},"cut_hit_sub.wav",.4);')
            J.append(f'fin("#{k}b",{tk + .3},.45,{{opacity:0,letterSpacing:"0.6em"}},{{opacity:1,letterSpacing:"0.2em",ease:"power3.out"}});')
            J.append(f'fin("#{k}p",{tk + .8},.5,{{opacity:0,scale:.7}},{{opacity:1,scale:1,ease:"back.out(2)"}});cue({tk + .8},"pop-bubble.wav",.3);fin("#{k}s",{tk + 1.1},.4,{{opacity:0,y:16}},{{opacity:1,y:0}});')

        # cercle orange qui envahit l'écran avant une section blanche
        if nxt == "blanc":
            c = C.id("ci"); H.append(f'<div class="a" id="{c}" style="left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:{OR};z-index:30"></div>')
            J.append(f'fin("#{c}",{round(b - .45, 2)},.42,{{scale:0}},{{scale:4.2,ease:"expo.in"}});cue({round(b - .45, 2)},"whoosh-cine.wav",.32);')
        C.close()

    # chrono permanent (vidéo « en 30 secondes »)
    if t0chrono is not None:
        end_c = next(B[i] for i, x in enumerate(BL) if x.get("chrono_fin"))
        i = C.id("ch")
        H.append(f'<div class="a" id="{i}" style="right:60px;top:150px;padding:12px 26px;border-radius:999px;background:{OR};font:400 40px AB;color:#fff;z-index:51">00:00</div>')
        J.append(f'show("#{i}",{t0chrono + .3},{end_c});')
        for s_ in range(0, int(end_c - t0chrono) + 1):
            J.append(f'tl.set("#{i}",{{textContent:"00:{s_:02d}"}},{round(t0chrono + .3 + s_, 2)});')

    fin_a = A[[x["t"] for x in BL].index("fin")]
    H.append(f'<div class="top" id="tp1" style="left:60px">KADIO COIFFURE</div><div class="top" id="tp2" style="right:60px">@kadiocoiffure</div>')
    J.append(f'show("#tp1,#tp2",0,{fin_a});')
    C.subs([round(S[i + 1] - .12, 2) if i + 1 < NL else C.TE for i in range(NL)], zones=zones)
    VO = [dict(file=f"l{i}.wav", t=S[i]) for i in range(NL)]
    return CSS, "\n".join(H), "\n".join(J), VO, T
