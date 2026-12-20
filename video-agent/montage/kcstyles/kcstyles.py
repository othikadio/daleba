"""Trois styles « musique seule » pour KadioCard (déc. 2026), d'après trois vidéos de référence envoyées par Kadio :
  showreel()  — pop de notification, pastille, icônes qui volent, bulles de discussion, flèche néon, boîte de
                saisie qui tape, nuage de photos en 3D, liste qui défile avec mise au point, nom sur trame.
  lecteur()   — cartes roses lumineuses inclinées, lecteur de musique maison, paroles dans des cartes de verre,
                gros texte blanc sur photo noir et blanc, bulle rose, pochette 3D.
  assistant() — dégradé bleu nuit flou, phrase aux mots en dégradé et éclats qui volent, boîte de question
                qui tape, réponse avec grille d'images, étoile Kadio qui devient le nom.
Création originale : aucun logo, nom, interface ni personne des vidéos de référence n'est repris.
Chaque fonction reçoit une spec (kc_spec.py) et rend (css, body, js, T) pour page() de premium/build.py."""
import html

e = html.escape
FONTS = """
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: Arch; src: url(fonts/archivo-black-latin-400-normal.woff2); }
@font-face { font-family: Inst; src: url(fonts/instrument-sans-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: Inst; src: url(fonts/instrument-sans-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: Inst; src: url(fonts/instrument-sans-latin-700-normal.woff2); font-weight: 700; }
.sc { position: absolute; inset: 0; overflow: hidden; visibility: hidden; }
.a { position: absolute; }
.pic { position: absolute; overflow: hidden; }
.pic img, .im { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.tc { display: none; }
#grain { opacity: .05 !important; }
"""

LOGO = """<svg viewBox="0 0 100 100"><defs><linearGradient id="lg{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9b1c3a"/><stop offset="1" stop-color="#4b0918"/></linearGradient></defs>
<rect width="100" height="100" rx="24" fill="url(#lg{i})"/><rect x="20" y="30" width="60" height="40" rx="7" fill="none" stroke="#fff" stroke-width="5"/>
<circle cx="36" cy="50" r="5" fill="#fff"/><circle cx="50" cy="50" r="5" fill="#fff" opacity=".6"/><circle cx="64" cy="50" r="5" fill="#fff" opacity=".3"/></svg>"""

_W = 'fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
IC = {
    "qr": f'<svg viewBox="0 0 24 24" {_W}><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM18 18h3v3M14 20h2"/></svg>',
    "etoile": f'<svg viewBox="0 0 24 24" {_W}><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z"/></svg>',
    "cloche": f'<svg viewBox="0 0 24 24" {_W}><path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 20.5a2 2 0 0 0 4 0"/></svg>',
    "tel": f'<svg viewBox="0 0 24 24" {_W}><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/></svg>',
    "cadeau": f'<svg viewBox="0 0 24 24" {_W}><rect x="3.5" y="9" width="17" height="11.5" rx="1.5"/><path d="M2.5 9h19M12 9v11.5M12 9C9 9 7 4.5 9.5 4.5S12 9 12 9zm0 0c3 0 5-4.5 2.5-4.5S12 9 12 9z"/></svg>',
    "check": f'<svg viewBox="0 0 24 24" {_W}><path d="M5 12.5l4.5 4.5L19 7"/></svg>',
    "pin": f'<svg viewBox="0 0 24 24" {_W}><path d="M12 21.5s-7-6.3-7-11.5a7 7 0 0 1 14 0c0 5.2-7 11.5-7 11.5z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "stats": f'<svg viewBox="0 0 24 24" {_W}><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    "carte": f'<svg viewBox="0 0 24 24" {_W}><rect x="2.5" y="5.5" width="19" height="13" rx="2"/><circle cx="8" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="16" cy="12" r="1.6"/></svg>',
}
COLS = ["#9b1c3a", "#ff6a2b", "#2f6df6", "#18a36b", "#f2b705", "#8b5cf6", "#e8457c", "#0fb5c9"]


class Kit:
    def __init__(s): s.J = []
    def js(s, x): s.J.append(x)
    def fin(s, sel, t, d, a, b): s.J.append(f'fin("{sel}",{t:.3f},{d},{{{a}}},{{{b}}});')
    def to(s, sel, t, d, p, ease="power3.out"): s.J.append(f'tl.to("{sel}",{{{p},duration:{d},ease:"{ease}"}},{t:.3f});')
    def set(s, sel, t, p): s.J.append(f'tl.set("{sel}",{{{p}}},{t:.3f});')
    def show(s, sel, t0, t1=None): s.J.append(f'show("{sel}",{t0:.3f},{"null" if t1 is None else f"{t1:.3f}"});')
    def cue(s, t, f, g=.5): s.J.append(f'cue({t:.3f},"{f}",{g});')
    def kb(s, sel, t, d, a, b): s.J.append(f'kb("{sel}",{t:.3f},{d},{{{a}}},{{{b}}});')

    def typer(s, pid, text, t0, step=.06, snd=True):
        """Texte tapé lettre par lettre : renvoie le HTML (lettres cachées puis affichées)."""
        out = []
        for i, c in enumerate(text):
            out.append(f'<span class="tc" id="{pid}{i}">{" " if c == " " else e(c)}</span>')
            s.set(f"#{pid}{i}", t0 + i * step, 'display:"inline"')
            if snd and c != " " and i % 2 == 0: s.cue(t0 + i * step, "type-click.wav", .16)
        return "".join(out)


def rng(seed):
    x = [seed]
    def r():
        x[0] = (x[0] * 9301 + 49297) % 233280
        return x[0] / 233280
    return r


# =====================================================================================================
# 1. SHOWREEL
SR_CSS = FONTS + """
#root { background: #000; font-family: InterD, sans-serif; }
.appic { position: absolute; left: 390px; top: 610px; width: 300px; height: 300px; filter: drop-shadow(0 30px 60px rgba(155,28,58,.55)); }
.notif { position: absolute; left: 70px; width: 940px; top: 1000px; padding: 30px 34px; border-radius: 44px; background: rgba(40,40,44,.92); display: flex; gap: 26px; align-items: center; color: #fff; }
.notif .ni { width: 96px; height: 96px; flex: none; }
.notif b { font: 700 36px InterD; } .notif span { font: 700 28px InterD; color: #8e8e93; margin-left: 16px; }
.notif p { font: 700 38px InterD; color: #e5e5ea; margin-top: 6px; }
.pill { position: absolute; left: 50%; top: 860px; height: 200px; border-radius: 100px; background: #c8f169; color: #111; font: 900 86px InterD; letter-spacing: -.03em;
  display: flex; align-items: center; justify-content: center; white-space: nowrap; overflow: hidden; transform: translateX(-50%); }
.fly { position: absolute; width: 170px; height: 170px; border-radius: 42px; display: flex; align-items: center; justify-content: center; box-shadow: 0 30px 60px rgba(0,0,0,.45); }
.fly svg { width: 96px; height: 96px; }
.ttl { position: absolute; left: 70px; right: 70px; color: #fff; font: 900 128px InterD; letter-spacing: -.04em; line-height: .95; text-shadow: 0 10px 50px rgba(0,0,0,.6); }
.bub { position: absolute; padding: 28px 40px; border-radius: 48px; font: 700 46px InterD; max-width: 820px; line-height: 1.15; box-shadow: 0 18px 40px rgba(0,0,0,.4); }
.bub.g { background: #3a3a3c; color: #fff; border-bottom-left-radius: 12px; }
.bub.b { background: #9b1c3a; color: #fff; border-bottom-right-radius: 12px; }
#arrow { position: absolute; left: 240px; top: 330px; width: 600px; height: 1260px; overflow: visible; }
#arrow path { fill: none; stroke: #ff4f9a; stroke-width: 30; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 0 18px #ff4f9a) drop-shadow(0 0 50px #ff2d7a); }
.alab { position: absolute; left: 0; right: 0; top: 230px; text-align: center; color: #fff; font: 900 92px InterD; letter-spacing: -.03em; }
#s5 { background: radial-gradient(120% 70% at 50% 30%, #ffffff 0%, #eef0f6 55%, #d9def0 100%); }
.prompt { position: absolute; left: 60px; right: 60px; top: 760px; height: 400px; border-radius: 56px; background: #fff; box-shadow: 0 40px 100px rgba(40,50,90,.2), 0 0 0 2px #e6e8ef; }
.prompt .q { position: absolute; left: 56px; right: 56px; top: 56px; font: 700 62px InterD; color: #1d1d1f; line-height: 1.15; }
.prompt .ph0 { color: #a1a1a6; }
.prompt .cur { display: inline-block; width: 5px; height: 64px; background: #9b1c3a; vertical-align: -10px; margin-left: 4px; }
.prompt .plus { position: absolute; left: 50px; bottom: 44px; width: 84px; height: 84px; border-radius: 50%; border: 3px solid #d1d1d6; color: #8e8e93; font: 700 60px InterD; display: flex; align-items: center; justify-content: center; }
.prompt .send { position: absolute; right: 44px; bottom: 40px; width: 96px; height: 96px; border-radius: 50%; background: #1d1d1f; display: flex; align-items: center; justify-content: center; }
.hint { position: absolute; left: 0; right: 0; top: 560px; text-align: center; font: 900 78px InterD; color: #1d1d1f; letter-spacing: -.03em; }
#s6 { background: linear-gradient(180deg, #f6f3ef, #ece6df); perspective: 1700px; }
#ring { position: absolute; left: 540px; top: 900px; width: 0; height: 0; transform-style: preserve-3d; }
.rc { position: absolute; left: -170px; top: -260px; width: 340px; height: 520px; border-radius: 30px; overflow: hidden; box-shadow: 0 30px 60px rgba(60,40,30,.3); backface-visibility: visible; }
.rc img { width: 100%; height: 100%; object-fit: cover; }
.cap6 { position: absolute; left: 0; right: 0; top: 1500px; text-align: center; font: 900 84px InterD; color: #1d1d1f; letter-spacing: -.03em; }
#s7 { background: linear-gradient(160deg, #ffd9e8 0%, #e4dcff 45%, #cdeffd 100%); }
#list { position: absolute; left: 80px; right: 40px; top: 0; }
.li { position: absolute; left: 0; height: 180px; display: flex; align-items: center; gap: 34px; font: 900 76px InterD; color: #1d1d1f; letter-spacing: -.03em; white-space: nowrap; transform-origin: 0 50%; }
.li .bx { width: 110px; height: 110px; border-radius: 30px; background: #9b1c3a; display: flex; align-items: center; justify-content: center; flex: none; }
.li .bx svg { width: 62px; height: 62px; }
.lhead { position: absolute; left: 80px; top: 170px; font: 700 40px InterD; color: rgba(29,29,31,.55); letter-spacing: .02em; text-transform: uppercase; }
#s8 { background: #0c0c0e; }
.half { position: absolute; inset: -40px; background-image: radial-gradient(circle, #3b3b42 2.4px, transparent 3px); background-size: 16px 16px;
  -webkit-mask-image: radial-gradient(70% 55% at 50% 45%, #000 0%, transparent 100%); }
.nm { position: absolute; left: 0; right: 0; top: 760px; text-align: center; color: #fff; font: 900 170px InterD; letter-spacing: -.05em; }
.nm i { font-style: normal; color: #ff4f9a; }
.url { position: absolute; left: 0; right: 0; top: 980px; text-align: center; color: #c8f169; font: 700 60px InterD; }
.prix { position: absolute; left: 90px; right: 90px; top: 1110px; text-align: center; color: #b8b8c0; font: 700 40px InterD; line-height: 1.35; }
.wmk { position: absolute; right: 44px; bottom: 56px; font: 700 26px InterD; color: rgba(255,255,255,.45); text-align: right; z-index: 80; }
"""


def showreel(sp):
    B = 0.4878; b = lambda n: round(n * B, 3)
    k = Kit(); H = []
    S = [0, b(3), b(6), b(10), b(17), b(22), b(28), b(36), b(42)]
    T = S[-1] + .05
    for i in range(8):
        k.show(f"#s{i+1}", S[i] if i else 0, S[i + 1])
        if i: k.fin(f"#s{i+1}", S[i], .45, "scale:1.12", 'scale:1,ease:"expo.out"'); k.cue(S[i] - .18, "whoosh-fast.wav", .32)

    # 1. icône d'app + notification
    H.append(f'<div id="s1" class="sc"><div id="app" class="appic">{LOGO.format(i=1)}</div>'
             f'<div id="notif" class="notif"><div class="ni">{LOGO.format(i=2)}</div><div><b>KadioCard</b><span>maintenant</span><p>{e(sp["notif"])}</p></div></div></div>')
    k.fin("#app", .05, .55, "scale:0,rotation:-25", 'scale:1,rotation:0,ease:"back.out(2.2)"'); k.cue(.05, "pop-bubble.wav", .45)
    k.to("#app", b(1.6), .35, "y:-160,scale:.8", "power3.inOut")
    k.fin("#notif", b(1.6), .5, "y:160,opacity:0,scale:.9", 'y:0,opacity:1,scale:1,ease:"back.out(1.6)"'); k.cue(b(1.6), "notif-positive.wav", .5)

    # 2. pastille
    H.append(f'<div id="s2" class="sc"><div id="pill" class="pill" style="width:200px"><span id="pt">{e(sp["pill"])}</span></div></div>')
    k.fin("#pill", S[1], .3, "scale:0", 'scale:1,ease:"back.out(2)"'); k.cue(S[1], "pop-hard.wav", .4)
    k.fin("#pill", S[1] + .3, .55, f'width:200', f'width:{min(980, 90 + 50 * len(sp["pill"]))},ease:"expo.out"')
    k.fin("#pt", S[1] + .4, .4, "opacity:0,y:40", 'opacity:1,y:0,ease:"power3.out"')

    # 3. photo + icônes qui volent
    r = rng(11); fl = []
    for j, (ic, c) in enumerate(zip(["qr", "etoile", "cloche", "tel", "cadeau", "check", "carte", "stats", "pin", "qr"], COLS + COLS[:2])):
        x0, y0 = 540 - 85, 1100; x1 = 60 + r() * 860; y1 = 120 + r() * 1000
        fl.append(f'<div id="f{j}" class="fly" style="left:{x0}px;top:{y0}px;background:{c}">{IC[ic]}</div>')
        t = S[2] + .25 + j * .09
        k.fin(f"#f{j}", t, 1.1, "x:0,y:0,scale:.2,rotation:0,opacity:0", f'x:{x1 - x0:.0f},y:{y1 - y0:.0f},scale:{.7 + r() * .6:.2f},rotation:{-40 + r() * 80:.0f},opacity:1,ease:"expo.out"')
        k.to(f"#f{j}", t + 1.1, S[3] - t - 1.1, f'y:"-=60",rotation:"+={-10 + r() * 20:.0f}"', "none")
        if j % 3 == 0: k.cue(t, "pop-bubble.wav", .22)
    H.append(f'<div id="s3" class="sc"><div class="pic" style="inset:0"><img id="p3" src="img/{sp["photo3"]}.png"></div>'
             f'<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.55))"></div>{"".join(fl)}'
             f'<div id="t3" class="ttl" style="top:1380px">{sp["titre3"]}</div></div>')
    k.kb("#p3", S[2], S[3] - S[2], "scale:1.18", "scale:1.02")
    k.fin("#t3", S[2] + .9, .6, "y:80,opacity:0", 'y:0,opacity:1,ease:"expo.out"')

    # 4. bulles de discussion + flèche néon
    bb = []; ys = 170
    for j, txt in enumerate(sp["bulles"]):
        side = "g" if j % 2 == 0 else "b"; pos = "left:60px" if side == "g" else "right:60px"
        bb.append(f'<div id="bu{j}" class="bub {side}" style="{pos};top:{ys}px">{e(txt)}</div>'); ys += 150 + (60 if len(txt) > 26 else 0)
        t = S[3] + .1 + j * .4
        k.fin(f"#bu{j}", t, .4, f'scale:.3,opacity:0,transformOrigin:"{"0% 100%" if side == "g" else "100% 100%"}"', 'scale:1,opacity:1,ease:"back.out(1.8)"')
        k.cue(t, "pop-bubble.wav", .3)
    ta = S[3] + .1 + len(sp["bulles"]) * .4 + .45
    k.to(".bub", ta, .35, "opacity:0,y:-60,stagger:.03", "power2.in")
    H.append(f'<div id="s4" class="sc" style="background:#0b0b0d">{"".join(bb)}'
             '<svg id="arrow" viewBox="0 0 600 1260"><path id="ap" d="M300 40 C 300 420, 120 520, 180 760 S 300 1000, 300 1180 M 170 1050 L 300 1190 L 430 1050"/></svg>'
             f'<div id="al" class="alab">{e(sp["fleche"])}</div></div>')
    k.set("#ap", 0, "strokeDasharray:2400,strokeDashoffset:2400")
    k.to("#ap", ta + .15, .8, "strokeDashoffset:0", "power2.inOut"); k.cue(ta + .1, "neon_flick.wav", .4)
    k.fin("#al", ta + .3, .5, "opacity:0,scale:.8", 'opacity:1,scale:1,ease:"back.out(2)"')
    k.show("#arrow", ta + .1); k.show("#al", ta + .3)

    # 5. boîte de saisie qui tape
    q = sp["prompt"]; st = min(.07, 2.2 / len(q)); t0 = S[4] + .6
    qh = k.typer("q", q, t0, st)
    H.append(f'<div id="s5" class="sc"><div id="h5" class="hint">{e(sp["hint"])}</div><div id="pb" class="prompt"><div class="q"><span id="ph0" class="ph0">Écris ta demande…</span>{qh}<span id="cur" class="cur"></span></div>'
             '<div class="plus">+</div><div id="send" class="send"><svg viewBox="0 0 24 24" width="50" height="50" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></div></div></div>')
    k.fin("#pb", S[4], .6, "y:140,opacity:0", 'y:0,opacity:1,ease:"expo.out"'); k.fin("#h5", S[4] + .1, .6, "y:60,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.set("#ph0", t0, 'display:"none"')
    for n in range(int((S[5] - S[4]) / .5)): k.set("#cur", S[4] + n * .5, f"opacity:{1 if n % 2 == 0 else 0}")
    ts = t0 + len(q) * st + .35
    k.to("#send", ts, .12, "scale:.82", "power2.in"); k.to("#send", ts + .12, .3, 'scale:1,backgroundColor:"#9b1c3a"', "back.out(3)"); k.cue(ts, "click.wav", .5)
    k.to("#pb", ts + .45, S[5] - ts - .45, "scale:1.06,y:-40", "power2.in")

    # 6. nuage de photos en 3D
    ph = sp["nuage"]; n = len(ph); rc = []
    for j, p in enumerate(ph):
        a = 360 / n * j
        rc.append(f'<div class="rc" style="transform:rotateY({a:.1f}deg) translateZ(560px)"><img src="img/{p}.png"></div>')
    H.append(f'<div id="s6" class="sc"><div id="ring">{"".join(rc)}</div><div id="c6" class="cap6">{e(sp["cap6"])}</div></div>')
    k.fin("#ring", S[5], S[6] - S[5], "rotationY:40,rotationX:-8,scale:.55", 'rotationY:-150,rotationX:-8,scale:1,ease:"power2.out"')
    k.fin("#c6", S[5] + .5, .6, "y:60,opacity:0", 'y:0,opacity:1,ease:"expo.out"'); k.cue(S[5] + .05, "swoosh-wind.wav", .35)

    # 7. liste qui défile avec mise au point
    L = sp["liste"]; li = []; step = (S[7] - S[6] - .4) / len(L)
    for j, (ic, txt) in enumerate(L):
        li.append(f'<div id="li{j}" class="li" style="top:{j * 200}px"><div class="bx">{IC[ic]}</div><span>{e(txt)}</span></div>')
    H.append(f'<div id="s7" class="sc"><div class="lhead">{e(sp["lhead"])}</div><div id="list">{"".join(li)}</div></div>')
    k.set(".li", 0, "opacity:.22,scale:.82")
    for j in range(len(L)):
        t = S[6] + .2 + j * step
        k.to("#list", t, .45, f"y:{860 - j * 200}", "expo.out")
        k.to(f"#li{j}", t, .4, "opacity:1,scale:1", "expo.out")
        if j: k.to(f"#li{j-1}", t, .4, "opacity:.22,scale:.82", "expo.out")
        k.cue(t, "fit_tick_domino.wav", .35)
    k.set("#list", 0, f"y:860")

    # 8. nom sur trame
    H.append('<div id="s8" class="sc"><div class="half" id="hf"></div><div id="nm" class="nm">Kadio<i>Card</i></div>'
             f'<div id="url" class="url">kadiocard.org</div><div id="px" class="prix">{sp["prix"]}</div></div>')
    k.fin("#hf", S[7], S[8] - S[7], "scale:1.25,opacity:0", 'scale:1,opacity:1,ease:"power2.out"')
    k.fin("#nm", S[7] + .1, .7, "y:60,opacity:0,letterSpacing:\"-.12em\"", 'y:0,opacity:1,letterSpacing:"-.05em",ease:"expo.out"'); k.cue(S[7], "cut_hit_sub.wav", .55)
    k.fin("#url", S[7] + .5, .5, "y:30,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.fin("#px", S[7] + .8, .5, "y:30,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    H.append('<div class="wmk">KadioCard · kadiocard.org</div>')
    return SR_CSS, "\n".join(H), "\n".join(k.J), T


# =====================================================================================================
# 2. LECTEUR / PAROLES
LY_CSS = FONTS + """
#root { background: #0b0509; font-family: Inst, InterD, sans-serif; }
.glow { position: absolute; width: 1400px; height: 1400px; left: -160px; top: 260px; border-radius: 50%; background: radial-gradient(circle, rgba(255,64,150,.45), rgba(255,64,150,.08) 45%, transparent 70%); }
.pc { position: absolute; width: 430px; height: 600px; border-radius: 40px; overflow: hidden; border: 4px solid rgba(255,150,205,.85); box-shadow: 0 0 60px rgba(255,64,150,.75), 0 0 140px rgba(255,64,150,.35); }
.pc img { width: 100%; height: 100%; object-fit: cover; }
.pc:after { content: ""; position: absolute; inset: 0; background: linear-gradient(160deg, rgba(255,90,170,.35), rgba(255,90,170,0) 55%); }
.disc { position: absolute; left: 390px; top: 760px; width: 300px; height: 300px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #ff8cc6, #e2337f 60%, #a3134f); display: flex; align-items: center; justify-content: center; box-shadow: 0 0 80px rgba(255,64,150,.8); }
.disc svg { width: 150px; height: 150px; }
.player { position: absolute; left: 80px; right: 80px; top: 470px; height: 980px; border-radius: 60px; background: linear-gradient(180deg, rgba(60,20,40,.95), rgba(25,8,18,.97)); box-shadow: 0 50px 120px rgba(0,0,0,.6), 0 0 0 2px rgba(255,120,190,.25); }
.art { position: absolute; left: 60px; right: 60px; top: 60px; height: 560px; border-radius: 34px; overflow: hidden; background: #6e1023; }
.art img { width: 100%; height: 100%; object-fit: contain; }
.song { position: absolute; left: 60px; right: 60px; top: 660px; color: #fff; font: 700 60px Inst; white-space: nowrap; overflow: hidden; }
.artist { position: absolute; left: 60px; top: 740px; color: #ff9fcf; font: 600 40px Inst; }
.bar { position: absolute; left: 60px; right: 60px; top: 820px; height: 10px; border-radius: 5px; background: rgba(255,255,255,.18); }
.bar i { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 5px; background: #ff4f9a; transform-origin: 0 50%; }
.ctl { position: absolute; left: 0; right: 0; top: 860px; display: flex; justify-content: center; gap: 110px; align-items: center; }
.ctl .pp { width: 104px; height: 104px; border-radius: 50%; background: #fff; display: flex; align-items: center; justify-content: center; }
.glass { position: absolute; left: 50%; top: 50%; padding: 36px 64px; border-radius: 46px; white-space: nowrap; color: #fff; font: 700 104px Inst; letter-spacing: -.02em;
  background: linear-gradient(160deg, rgba(255,120,190,.38), rgba(255,60,150,.14)); border: 3px solid rgba(255,170,215,.7);
  box-shadow: 0 0 60px rgba(255,64,150,.6), inset 0 0 40px rgba(255,255,255,.12); backdrop-filter: blur(14px); }
.bw { position: absolute; inset: 0; } .bw img { width: 100%; height: 100%; object-fit: cover; filter: grayscale(1) contrast(1.15) brightness(.6); }
.bigw { position: absolute; left: 50px; right: 50px; top: 520px; display: flex; flex-direction: column; gap: 18px; }
.big { position: relative; text-align: center; color: #fff; font: 400 124px Arch; line-height: .95; letter-spacing: -.02em; text-transform: uppercase; }
.big em { font: 700 italic 130px Inst; text-transform: none; color: #ff8cc6; }
.chat { position: absolute; right: 80px; top: 760px; max-width: 860px; padding: 40px 56px; border-radius: 60px 60px 14px 60px; background: #ff4f9a; color: #fff; font: 700 70px Inst; line-height: 1.1; box-shadow: 0 0 80px rgba(255,64,150,.7); }
.stamps { position: absolute; left: 0; right: 0; top: 1160px; display: flex; justify-content: center; gap: 22px; }
.stamps i { width: 92px; height: 92px; border-radius: 50%; border: 5px solid rgba(255,170,215,.8); display: block; }
.stamps i.on { background: #ff4f9a; box-shadow: 0 0 30px rgba(255,64,150,.9); }
#cover3 { position: absolute; left: 190px; top: 360px; width: 700px; height: 700px; border-radius: 40px; overflow: hidden; box-shadow: 0 0 120px rgba(255,64,150,.6); }
#cover3 { background: #5a0d1d; } #cover3 img { width: 100%; height: 100%; object-fit: contain; }
.wrap3 { position: absolute; inset: 0; perspective: 1600px; }
.nm2 { position: absolute; left: 0; right: 0; top: 1150px; text-align: center; color: #fff; font: 400 140px Arch; letter-spacing: -.03em; }
.url2 { position: absolute; left: 0; right: 0; top: 1320px; text-align: center; color: #ff8cc6; font: 700 58px Inst; }
.prix2 { position: absolute; left: 90px; right: 90px; top: 1420px; text-align: center; color: #d9b8c8; font: 600 40px Inst; line-height: 1.35; }
.wmk { position: absolute; right: 44px; bottom: 56px; font: 600 26px Inst; color: rgba(255,200,225,.5); text-align: right; z-index: 80; }
"""
PLAY = '<svg viewBox="0 0 24 24" width="46" height="46"><path d="M8 5v14l11-7z" fill="#1a0711"/></svg>'
PAUSE = '<svg viewBox="0 0 24 24" width="46" height="46"><path d="M7 5h4v14H7zM13 5h4v14h-4z" fill="#1a0711"/></svg>'
NOTE = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>'
SKIP = lambda d: f'<svg viewBox="0 0 24 24" width="56" height="56" style="transform:scaleX({d})"><path d="M5 5l9 7-9 7zM16 5h3v14h-3z" fill="#fff"/></svg>'


def lecteur(sp):
    B = 0.4178; b = lambda n: round(n * B, 3)
    k = Kit(); H = ['<div class="glow" id="glow"></div>']
    S = [0, b(6), b(14), b(28), b(36), b(42), b(50)]
    T = S[-1] + .05
    k.to("#glow", 0, T, "x:120,y:-200,scale:1.2", "sine.inOut")
    for i in range(6):
        k.show(f"#l{i+1}", S[i] if i else 0, S[i + 1])
        if i: k.cue(S[i] - .2, "woosh-air.wav", .3)

    # 1. cartes roses inclinées + disque
    cards = [(60, 330, -14), (590, 260, 11), (330, 1060, -5)]
    pc = "".join(f'<div id="pc{j}" class="pc" style="left:{x}px;top:{y}px"><img src="img/{p}.png"></div>' for j, ((x, y, r), p) in enumerate(zip(cards, sp["cartes"])))
    H.append(f'<div id="l1" class="sc">{pc}<div id="disc" class="disc">{NOTE}</div></div>')
    for j, (x, y, r) in enumerate(cards):
        k.fin(f"#pc{j}", .05 + j * b(1), .7, f"y:300,opacity:0,rotation:{r * 3}", f'y:0,opacity:1,rotation:{r},ease:"back.out(1.4)"'); k.cue(.05 + j * b(1), "pop-long.wav", .22)
        k.to(f"#pc{j}", .75 + j * b(1), S[1] - .75 - j * b(1), f'y:"-=50",rotation:{r + (4 if j % 2 else -4)}', "sine.inOut")
    k.fin("#disc", b(4), .6, "scale:0,rotation:-180", 'scale:1,rotation:0,ease:"back.out(2)"'); k.cue(b(4), "pop-bubble.wav", .4)

    # 2. lecteur de musique
    H.append(f'<div id="l2" class="sc"><div id="pl" class="player"><div class="art"><img src="img/{sp["pochette"]}.png"></div>'
             f'<div class="song">{e(sp["titre"])}</div><div class="artist">KadioCard</div><div class="bar"><i id="prog"></i></div>'
             f'<div class="ctl">{SKIP(-1)}<div id="pp" class="pp"><span id="ico1">{PLAY}</span><span id="ico2" style="display:none">{PAUSE}</span></div>{SKIP(1)}</div></div></div>')
    k.fin("#pl", S[1], .6, "y:220,opacity:0,scale:.9", 'y:0,opacity:1,scale:1,ease:"expo.out"')
    tp = S[1] + b(3)
    k.to("#pp", tp, .1, "scale:.85", "power2.in"); k.to("#pp", tp + .1, .3, "scale:1", "back.out(3)"); k.cue(tp, "click.wav", .5)
    k.set("#ico1", tp, 'display:"none"'); k.set("#ico2", tp, 'display:"inline"')
    k.set("#prog", 0, "scaleX:0"); k.to("#prog", tp, S[2] - tp, "scaleX:.34", "none")
    k.to("#pl", S[2] - .45, .45, "scale:1.15,opacity:0", "power2.in")

    # 3. paroles dans des cartes de verre (une par 2 temps)
    P = sp["paroles"]; gl = []; st = (S[3] - S[2]) / len(P)
    for j, w in enumerate(P):
        rot = [-8, 6, -4, 9, -6, 5][j % 6]; dy = [-260, 120, -60, 260, -180, 60][j % 6]
        gl.append(f'<div id="g{j}" class="glass" style="margin-top:{dy}px">{e(w)}</div>')
        t = S[2] + j * st
        k.fin(f"#g{j}", t, .45, f'xPercent:-50,yPercent:-50,scale:.4,opacity:0,rotation:{rot * 2}', f'xPercent:-50,yPercent:-50,scale:1,opacity:1,rotation:{rot},ease:"back.out(1.7)"')
        k.to(f"#g{j}", t + st - .2, .25, 'scale:1.2,opacity:0,filter:"blur(12px)"', "power2.in")
        k.cue(t, "pop-hard.wav" if j % 2 else "pop-bubble.wav", .3)
    H.append(f'<div id="l3" class="sc">{"".join(gl)}</div>')

    # 4. gros texte blanc sur photo noir et blanc
    L = sp["gros"]; lines = []
    for j, ln in enumerate(L):
        lines.append(f'<div id="bg{j}" class="big">{ln}</div>')
        k.fin(f"#bg{j}", S[3] + .05 + j * b(1), .35, "y:70,opacity:0,scaleY:1.4", 'y:0,opacity:1,scaleY:1,ease:"expo.out"'); k.cue(S[3] + .05 + j * b(1), "cut_hit_sub.wav", .3)
    H.append(f'<div id="l4" class="sc"><div class="bw"><img id="bwi" src="img/{sp["nb"]}.png"></div><div class="bigw">{"".join(lines)}</div></div>')
    k.kb("#bwi", S[3], S[4] - S[3], "scale:1.05", "scale:1.2")

    # 5. bulle rose (+ tampons)
    stp = "".join(f'<i id="sp{j}"></i>' for j in range(8))
    H.append(f'<div id="l5" class="sc"><div id="chat" class="chat">{e(sp["bulle"])}</div><div class="stamps">{stp}</div></div>')
    k.fin("#chat", S[4] + .05, .5, 'scale:.2,opacity:0,transformOrigin:"100% 100%"', 'scale:1,opacity:1,ease:"back.out(1.8)"'); k.cue(S[4] + .05, "notif-positive.wav", .45)
    for j in range(8):
        t = S[4] + .5 + j * .14
        k.fin(f"#sp{j}", t, .3, "scale:0", 'scale:1,ease:"back.out(3)"')
        if j < sp.get("plein", 8): k.set(f"#sp{j}", t + .2, 'className:"on"')
    k.cue(S[4] + .5, "sparkle.wav", .3)

    # 6. pochette 3D + nom
    H.append(f'<div id="l6" class="sc"><div class="wrap3"><div id="cover3"><img src="img/{sp["pochette"]}.png"></div></div>'
             f'<div id="n2" class="nm2">KadioCard</div><div id="u2" class="url2">kadiocard.org</div><div id="x2" class="prix2">{sp["prix"]}</div></div>')
    k.fin("#cover3", S[5], S[6] - S[5], "rotationY:-35,rotationX:12,scale:.7", 'rotationY:25,rotationX:-6,scale:1,ease:"power2.out"'); k.cue(S[5], "chime.wav", .4)
    k.fin("#n2", S[5] + .4, .6, "y:60,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.fin("#u2", S[5] + .7, .5, "y:30,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.fin("#x2", S[5] + 1.0, .5, "y:30,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    H.append('<div class="wmk">KadioCard · kadiocard.org</div>')
    return LY_CSS, "\n".join(H), "\n".join(k.J), T


# =====================================================================================================
# 3. ASSISTANT
AI_CSS = FONTS + """
#root { background: #070b1f; font-family: InterD, sans-serif; }
.blob { position: absolute; border-radius: 50%; filter: blur(120px); opacity: .75; }
.it { position: absolute; left: 70px; right: 70px; top: 700px; text-align: center; color: #fff; font: 900 120px InterD; letter-spacing: -.04em; line-height: 1.02; }
.gw { background: linear-gradient(90deg, #6aa8ff, #b38cff 50%, #ff7ab6); -webkit-background-clip: text; background-clip: text; color: transparent; }
.shard { position: absolute; left: 540px; top: 900px; width: 20px; height: 60px; border-radius: 10px; background: linear-gradient(180deg, #fff, rgba(160,190,255,.2)); }
.hello { position: absolute; left: 80px; right: 80px; top: 470px; font: 900 108px InterD; letter-spacing: -.04em; line-height: 1.05; color: #e8ecff; }
.hello .gw { display: block; }
.box { position: absolute; left: 60px; right: 60px; top: 860px; min-height: 330px; border-radius: 56px; background: rgba(22,28,58,.92); border: 2px solid rgba(140,160,255,.28); box-shadow: 0 40px 100px rgba(0,0,0,.5); }
.box .q { position: absolute; left: 56px; right: 56px; top: 54px; font: 700 64px InterD; color: #fff; line-height: 1.15; }
.box .ph0 { color: #7d86b0; }
.box .cur { display: inline-block; width: 5px; height: 66px; background: #9db6ff; vertical-align: -10px; margin-left: 4px; }
.box .mic { position: absolute; right: 44px; bottom: 36px; width: 96px; height: 96px; border-radius: 50%; background: #2d3670; display: flex; align-items: center; justify-content: center; }
.uq { position: absolute; right: 60px; top: 200px; max-width: 860px; padding: 34px 48px; border-radius: 50px 50px 14px 50px; background: #2a3160; color: #fff; font: 700 54px InterD; line-height: 1.15; }
.ans { position: absolute; left: 70px; right: 70px; top: 450px; color: #e8ecff; font: 700 60px InterD; line-height: 1.2; }
.star { position: absolute; width: 74px; height: 74px; }
.grid { position: absolute; left: 60px; right: 60px; top: 820px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
.grid .gi { height: 450px; border-radius: 34px; overflow: hidden; } .grid .gi img { width: 100%; height: 100%; object-fit: cover; }
.pt { position: absolute; left: 70px; right: 70px; height: 150px; border-radius: 40px; background: rgba(30,38,84,.9); border: 2px solid rgba(140,160,255,.25); display: flex; align-items: center; gap: 30px; padding: 0 40px; color: #fff; font: 700 52px InterD; }
.pt b { width: 74px; height: 74px; border-radius: 50%; background: linear-gradient(135deg, #6aa8ff, #b38cff); display: flex; align-items: center; justify-content: center; flex: none; }
.pt b svg { width: 42px; height: 42px; }
.pc3 { position: absolute; width: 300px; top: 900px; height: 560px; border-radius: 40px; background: rgba(30,38,84,.92); border: 2px solid rgba(140,160,255,.3); text-align: center; color: #fff; }
.pc3 .h { margin-top: 60px; font: 700 34px InterD; color: #9db6ff; }
.pc3 .p { margin-top: 34px; font: 900 88px InterD; letter-spacing: -.04em; }
.pc3 .s { margin-top: 30px; font: 700 38px InterD; color: #c9d2ff; line-height: 1.3; }
.ph3 { position: absolute; left: 70px; right: 70px; top: 760px; text-align: center; font: 700 44px InterD; color: #9db6ff; }
#bigstar { position: absolute; left: 390px; top: 660px; width: 300px; height: 300px; }
.wm3 { position: absolute; left: 0; right: 0; top: 1020px; text-align: center; color: #fff; font: 900 160px InterD; letter-spacing: -.05em; }
.url3 { position: absolute; left: 0; right: 0; top: 1220px; text-align: center; font: 700 60px InterD; }
.prix3 { position: absolute; left: 90px; right: 90px; top: 1330px; text-align: center; color: #aab4e0; font: 700 40px InterD; line-height: 1.35; }
.wmk { position: absolute; right: 44px; bottom: 56px; font: 700 26px InterD; color: rgba(200,210,255,.45); text-align: right; z-index: 80; }
"""
STAR = """<svg viewBox="0 0 100 100"><defs><linearGradient id="sg{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6aa8ff"/><stop offset=".5" stop-color="#b38cff"/><stop offset="1" stop-color="#ff7ab6"/></linearGradient></defs>
<path d="M50 0 C54 34 66 46 100 50 C66 54 54 66 50 100 C46 66 34 54 0 50 C34 46 46 34 50 0Z" fill="url(#sg{i})"/></svg>"""


def assistant(sp):
    k = Kit(); H = []
    S = [0, 3.4, 7.6, 13.2, 17.4, 21.0]
    T = S[-1] + .05
    for j, (c, x, y, s) in enumerate([("#2b48c8", -300, 100, 1100), ("#6b2bc8", 500, 900, 1000), ("#c82b7a", -200, 1300, 800)]):
        H.append(f'<div id="bl{j}" class="blob" style="background:{c};left:{x}px;top:{y}px;width:{s}px;height:{s}px"></div>')
        k.to(f"#bl{j}", 0, T, f"x:{[300, -400, 350][j]},y:{[400, -300, -500][j]},scale:{[1.2, .9, 1.3][j]}", "sine.inOut")
    for i in range(5):
        k.show(f"#a{i+1}", S[i] if i else 0, S[i + 1])
        if i: k.cue(S[i] - .2, "woosh-air.wav", .25)

    # 1. phrase aux mots en dégradé + éclats
    ws = sp["intro"].split(" "); gw = set(sp["intro_g"])
    it = " ".join(f'<span id="iw{j}" style="display:inline-block" class="{"gw" if j in gw else ""}">{e(w)}</span>' for j, w in enumerate(ws))
    r = rng(5); sh = []
    for j in range(18):
        a = r() * 6.283; d = 500 + r() * 500
        import math
        sh.append(f'<div id="sh{j}" class="shard"></div>')
        k.fin(f"#sh{j}", .5 + r() * .6, 1.4, f"x:0,y:0,rotation:{math.degrees(a) + 90:.0f},opacity:1,scale:.3", f'x:{math.cos(a) * d:.0f},y:{math.sin(a) * d:.0f},opacity:0,scale:1.2,ease:"expo.out"')
    H.append(f'<div id="a1" class="sc">{"".join(sh)}<div class="it">{it}</div></div>')
    for j in range(len(ws)):
        k.fin(f"#iw{j}", .1 + j * .18, .6, 'y:50,opacity:0,filter:"blur(14px)"', 'y:0,opacity:1,filter:"blur(0px)",ease:"expo.out"')
    k.cue(.45, "sparkle.wav", .4)

    # 2. salutation + boîte qui tape la question
    q = sp["question"]; st = min(.07, 2.0 / len(q)); t0 = S[1] + 1.0
    qh = k.typer("aq", q, t0, st)
    H.append(f'<div id="a2" class="sc"><div class="hello"><span id="hi1" class="gw">{e(sp["salut"])}</span><span id="hi2">{e(sp["pret"])}</span></div>'
             f'<div id="bx" class="box"><div class="q"><span id="aph" class="ph0">Pose ta question…</span>{qh}<span id="acur" class="cur"></span></div>'
             '<div id="mic" class="mic"><svg viewBox="0 0 24 24" width="48" height="48" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></div></div></div>')
    k.fin("#hi1", S[1] + .05, .6, "y:40,opacity:0", 'y:0,opacity:1,ease:"expo.out"'); k.fin("#hi2", S[1] + .3, .6, "y:40,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.fin("#bx", S[1] + .2, .7, "y:120,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.set("#aph", t0, 'display:"none"')
    for n in range(int((S[2] - S[1]) / .5)): k.set("#acur", S[1] + n * .5, f"opacity:{1 if n % 2 == 0 else 0}")
    ts = t0 + len(q) * st + .3
    k.to("#mic", ts, .12, "scale:.82", "power2.in"); k.to("#mic", ts + .12, .3, 'scale:1,backgroundColor:"#6b7cff"', "back.out(3)"); k.cue(ts, "click.wav", .5)

    # 3. réponse + grille d'images
    g = "".join(f'<div id="gi{j}" class="gi"><img src="img/{p}.png"></div>' for j, p in enumerate(sp["grille"]))
    aw = sp["reponse"].split(" ")
    ah = " ".join(f'<span id="aw{j}" style="display:inline-block">{e(w)}</span>' for j, w in enumerate(aw))
    H.append(f'<div id="a3" class="sc"><div id="uq" class="uq">{e(q)}</div><div class="star" id="st3" style="left:70px;top:360px">{STAR.format(i=3)}</div>'
             f'<div class="ans" style="top:470px">{ah}</div><div class="grid">{g}</div></div>')
    k.fin("#uq", S[2] + .05, .5, "y:60,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.fin("#st3", S[2] + .4, 1.2, "rotation:0,scale:.4", 'rotation:360,scale:1,ease:"power2.inOut"')
    for j in range(len(aw)): k.fin(f"#aw{j}", S[2] + .7 + j * .07, .4, "opacity:0,y:20", 'opacity:1,y:0,ease:"power2.out"')
    tg = S[2] + .9 + len(aw) * .07
    for j in range(len(sp["grille"])):
        k.fin(f"#gi{j}", tg + j * .16, .55, 'scale:.6,opacity:0,filter:"blur(10px)"', 'scale:1,opacity:1,filter:"blur(0px)",ease:"back.out(1.5)"'); k.cue(tg + j * .16, "pop-bubble.wav", .2)

    # 4. points clés ou prix
    if sp.get("prix_cartes"):
        cs = []
        for j, (p, s2) in enumerate(sp["prix_cartes"]):
            cs.append(f'<div id="pc{j}" class="pc3" style="left:{60 + j * 330}px"><div class="h">1er mois</div><div class="p">{e(p)}</div><div class="s">{s2}</div></div>')
            k.fin(f"#pc{j}", S[3] + .5 + j * .3, .6, "y:120,opacity:0", 'y:0,opacity:1,ease:"back.out(1.4)"'); k.cue(S[3] + .5 + j * .3, "pop-long.wav", .25)
        H.append(f'<div id="a4" class="sc"><div id="ph3" class="ph3" style="top:560px;font:900 78px InterD;color:#fff;letter-spacing:-.03em">{e(sp["points_titre"])}</div>'
                 f'<div class="ph3" style="top:700px">{e(sp["points_sous"])}</div>{"".join(cs)}</div>')
        k.fin("#ph3", S[3] + .05, .5, "y:40,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    else:
        ps = []
        for j, (ic, txt) in enumerate(sp["points"]):
            ps.append(f'<div id="pt{j}" class="pt" style="top:{620 + j * 190}px"><b>{IC[ic]}</b>{e(txt)}</div>')
            k.fin(f"#pt{j}", S[3] + .4 + j * .45, .5, "x:-120,opacity:0", 'x:0,opacity:1,ease:"expo.out"'); k.cue(S[3] + .4 + j * .45, "fit_tick_domino.wav", .3)
        H.append(f'<div id="a4" class="sc"><div id="ph3" class="ph3" style="top:440px;font:900 78px InterD;color:#fff;letter-spacing:-.03em">{e(sp["points_titre"])}</div>{"".join(ps)}</div>')
        k.fin("#ph3", S[3] + .05, .5, "y:40,opacity:0", 'y:0,opacity:1,ease:"expo.out"')

    # 5. étoile → nom
    H.append(f'<div id="a5" class="sc"><div id="bigstar">{STAR.format(i=5)}</div><div id="wm3" class="wm3">KadioCard</div>'
             f'<div id="u3" class="url3 gw">kadiocard.org</div><div id="x3" class="prix3">{sp["prix"]}</div></div>')
    k.fin("#bigstar", S[4], 1.0, "scale:0,rotation:-90", 'scale:1,rotation:0,ease:"back.out(1.6)"'); k.cue(S[4], "chime.wav", .45)
    k.to("#bigstar", S[4] + 1.0, .5, "scale:.45,y:-80", "power3.inOut")
    k.fin("#wm3", S[4] + 1.05, .6, 'opacity:0,filter:"blur(16px)",scale:.9', 'opacity:1,filter:"blur(0px)",scale:1,ease:"expo.out"')
    k.fin("#u3", S[4] + 1.4, .5, "y:30,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    k.fin("#x3", S[4] + 1.7, .5, "y:30,opacity:0", 'y:0,opacity:1,ease:"expo.out"')
    H.append('<div class="wmk">KadioCard · kadiocard.org</div>')
    return AI_CSS, "\n".join(H), "\n".join(k.J), T


BUILD = {"sr": (showreel, ("m130", 15.68)), "ly": (lecteur, ("m324", 0.07)), "ai": (assistant, ("m184", 0.0))}
