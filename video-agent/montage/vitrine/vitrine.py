"""Style « vitrine » (fond clair, un seul objet qui se transforme : logo → nuage de coiffures → carte service
→ tuile couleur qui change de coiffure → fiche détaillée avec « Réserver » → logo), d'après le modèle envoyé
par Kadio (déc. 2026). Création originale Kadio : aucun logo, nom ni produit d'une autre marque.
Musique m1068 démarrée à 0,07 s : un temps = 0,511 s, les temps tombent sur des multiples de B."""
B = 0.511
INK, GR, OR = "#1d1d1f", "#86868b", "#ff6a2b"
TINTS = ["#93a38e", "#3b3a3e", "#ef6a2f", "#cfd0d4", "#8da1b3"]

CSS = """
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
body { background: #eef1f0; }
#root { background: #eef1f0; overflow: hidden; font-family: InterD, Outfit, sans-serif; color: #1d1d1f; }
#bg { position: absolute; inset: 0; background: linear-gradient(180deg, #f7f7f5 0%, #eef2f1 45%, #d9e6e5 100%); }
#grain { position: absolute; inset: 0; opacity: .035; mix-blend-mode: multiply; pointer-events: none; z-index: 90;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='256' height='256'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='256' height='256' filter='url(%23n)'/></svg>"); }
.a { position: absolute; }
.stage { position: absolute; inset: 0; perspective: 1800px; }
.cut { position: absolute; object-fit: contain; filter: drop-shadow(0 30px 34px rgba(30,40,40,.28)); }
#box { position: absolute; overflow: hidden; background: #fff; box-shadow: 0 50px 110px rgba(40,60,60,.22), 0 6px 18px rgba(40,60,60,.1); }
#box .ly { position: absolute; }
#tint { inset: 0; }
#shine { inset: 0; background: radial-gradient(ellipse 80% 60% at 30% 10%, rgba(255,255,255,.45), rgba(255,255,255,0) 60%), linear-gradient(180deg, rgba(0,0,0,0) 55%, rgba(0,0,0,.22)); }
#pan { background: #eef0ef; border-radius: 34px; }
#pic img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; filter: drop-shadow(0 26px 30px rgba(0,0,0,.25)); }
.sw { position: absolute; width: 46px; height: 46px; border-radius: 50%; border: 3px solid rgba(255,255,255,.85); }
.row { position: absolute; left: 50px; width: 520px; height: 96px; display: flex; align-items: center; gap: 26px; font: 700 34px InterD; color: #1d1d1f; line-height: 1.15; }
.row .ic { width: 54px; height: 54px; flex: none; border-radius: 14px; background: #f1f2f2; display: flex; align-items: center; justify-content: center; }
.row .ic svg { width: 34px; height: 34px; }
.cta { position: absolute; height: 86px; border-radius: 43px; background: #ff6a2b; color: #fff; font: 700 38px InterD; display: flex; align-items: center; justify-content: center; box-shadow: 0 16px 40px rgba(255,106,43,.4); }
.head { position: absolute; left: 60px; right: 60px; text-align: center; }
.head .h1 { font: 900 112px InterD; letter-spacing: -.035em; line-height: 1; color: #1d1d1f; }
.head .h2 { font: 700 46px InterD; color: #6e6e73; margin-top: 22px; }
.dot { position: absolute; width: 66px; height: 66px; border-radius: 50%; background: rgba(29,29,31,.55); border: 4px solid rgba(255,255,255,.9); box-shadow: 0 10px 30px rgba(0,0,0,.25); }
.wm { position: absolute; right: 44px; bottom: 56px; font: 700 26px InterD; color: rgba(29,29,31,.45); text-align: right; z-index: 80; line-height: 1.25; }
.wm b { display: block; font: 900 30px InterD; color: rgba(29,29,31,.7); }
"""

_S = 'fill="none" stroke="#1d1d1f" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    "ciseaux": f'<svg viewBox="0 0 24 24" {_S}><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.6 7.6L20 18M8.6 16.4L20 6"/></svg>',
    "check": f'<svg viewBox="0 0 24 24" {_S}><path d="M5 12.5l4.5 4.5L19 7"/></svg>',
    "etoile": f'<svg viewBox="0 0 24 24" {_S}><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z"/></svg>',
    "goutte": f'<svg viewBox="0 0 24 24" {_S}><path d="M12 2.5C8 8 5.5 11.5 5.5 15a6.5 6.5 0 0 0 13 0C18.5 11.5 16 8 12 2.5z"/></svg>',
    "tresse": f'<svg viewBox="0 0 24 24" {_S}><path d="M9 2c0 3 6 3 6 6s-6 3-6 6 6 3 6 6M15 2c0 3-6 3-6 6s6 3 6 6-6 3-6 6"/></svg>',
    "cadeau": f'<svg viewBox="0 0 24 24" {_S}><rect x="3.5" y="9" width="17" height="11.5" rx="1.5"/><path d="M2.5 9h19M12 9v11.5M12 9C9 9 7 4.5 9.5 4.5S12 9 12 9zm0 0c3 0 5-4.5 2.5-4.5S12 9 12 9z"/></svg>',
    "enfant": f'<svg viewBox="0 0 24 24" {_S}><circle cx="12" cy="7" r="4"/><path d="M4.5 21a7.5 7.5 0 0 1 15 0z"/></svg>',
    "tag": f'<svg viewBox="0 0 24 24" {_S}><path d="M3 12.5V4h8.5L21 13.5 12.5 22z"/><circle cx="7.5" cy="8.5" r="1.6"/></svg>',
    "cal": f'<svg viewBox="0 0 24 24" {_S}><rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
    "pin": f'<svg viewBox="0 0 24 24" {_S}><path d="M12 21.5s-7-6.3-7-11.5a7 7 0 0 1 14 0c0 5.2-7 11.5-7 11.5z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "points": f'<svg viewBox="0 0 24 24" {_S}><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v9M9 10h4.5a2 2 0 0 1 0 4H9"/></svg>',
}
CHEV = '<svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="#86868b" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>'
KEBAB = '<svg viewBox="0 0 6 24" width="10" height="40"><circle cx="3" cy="4" r="2.4" fill="#86868b"/><circle cx="3" cy="12" r="2.4" fill="#86868b"/><circle cx="3" cy="20" r="2.4" fill="#86868b"/></svg>'


def build(spec):
    H, J = [], []
    def fin(sel, t, d, f, to): J.append(f'fin("{sel}",{t:.3f},{d},{{{f}}},{{{to}}});')
    def to(sel, t, d, props, ease="expo.inOut"): J.append(f'tl.to("{sel}",{{{props},duration:{d},ease:"{ease}"}},{t:.3f});')
    def st(sel, t, props): J.append(f'tl.set("{sel}",{{{props}}},{t:.3f});')
    def cue(t, f, g): J.append(f'cue({t:.3f},"{f}",{g});')
    V = spec["variantes"]          # [(photo, libellé)] x5
    b = lambda k: round(k * B, 3)

    H.append('<div id="bg" class="a"></div>')
    H.append('<div class="wm" id="wm"><b>Kadio Coiffure</b>@kadiocoiffure</div>')

    # ---------------------------------------------------------------- 1. marque K + éclats → mot « kadio »
    H.append('<div class="a" id="lgK" style="left:0;right:0;top:770px;text-align:center;font:900 300px InterD;letter-spacing:-.05em;line-height:1;color:#1d1d1f">K</div>')
    parts = [(-230, -170), (240, -150), (-280, 60), (290, 90), (-150, 230), (170, 240), (0, -260), (-40, 280)]
    for j, (dx, dy) in enumerate(parts):
        H.append(f'<div class="a" id="pk{j}" style="left:{540 - 13}px;top:{915 - 13}px;width:26px;height:26px;border-radius:7px;background:#1d1d1f;opacity:0"></div>')
        fin(f"#pk{j}", .12, .55, "x:0,y:0,opacity:1,scale:1.2,rotation:0", f'x:{dx},y:{dy},opacity:1,scale:.7,rotation:{60 + j * 25},ease:"expo.out"')
        to(f"#pk{j}", .7 + j * .02, .3, "opacity:0,scale:.2", "power2.in")
    fin("#lgK", .1, .5, 'scale:.2,opacity:0,filter:"blur(12px)"', 'scale:1,opacity:1,filter:"blur(0px)",ease:"back.out(2.2)"')
    cue(.1, "pop-hard.wav", .42); cue(.14, "sparkle.wav", .3)
    t = b(2)
    to("#lgK", t - .12, .3, 'scale:.55,opacity:0,filter:"blur(14px)"', "power2.in")
    H.append('<div class="a" id="lgW" style="left:0;right:0;top:820px;text-align:center;font:900 190px InterD;letter-spacing:-.05em;line-height:1">kadio</div>')
    fin("#lgW", t + .05, .5, 'scale:1.35,opacity:0,filter:"blur(18px)",letterSpacing:".1em"', 'scale:1,opacity:1,filter:"blur(0px)",letterSpacing:"-.05em",ease:"expo.out"')
    cue(t, "whoosh-fast.wav", .3)
    to("#lgW", b(4) - .3, .3, 'scale:.8,opacity:0,filter:"blur(16px)"', "power2.in")

    # ---------------------------------------------------------------- 2. nuage de coiffures en 3D
    t = b(4)
    H.append('<div class="stage" id="clu">')
    pos = [(150, 560, 420, 520, -38), (520, 470, 400, 520, 28), (300, 930, 440, 520, -14), (640, 900, 360, 480, 34)]
    for j, (x, y, w, h, ry) in enumerate(pos):
        H.append(f'<img class="cut" id="cl{j}" src="cut/{V[j][0]}.png" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">')
        tj = t + j * .09
        fin(f"#cl{j}", tj, .8, f'x:{(540 - x - w / 2) * .9:.0f},y:{(960 - y - h / 2) * .9 + 500:.0f},z:-900,rotationY:{ry * 3},rotationX:40,opacity:0',
            f'x:0,y:0,z:0,rotationY:{ry},rotationX:6,opacity:1,ease:"expo.out"')
        to(f"#cl{j}", tj + .8, 1.4, f'y:-26,rotationY:{ry * .6:.0f}', "sine.inOut")
        to(f"#cl{j}", b(7) - .25, .35, f'x:{540 - x - w / 2:.0f},y:{960 - y - h / 2:.0f},scale:.15,opacity:0,rotationY:0', "power3.in")
    H.append('</div>')
    cue(t - .05, "swoosh-wind.wav", .35)
    H.append(f'<div class="head" id="hd1" style="top:230px"><div class="h1">{spec["titre"]}</div></div>')
    fin("#hd1", t + .35, .5, 'opacity:0,y:30,filter:"blur(14px)"', 'opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"')
    cue(t + .35, "pop-bubble.wav", .22)

    # ---------------------------------------------------------------- 3-6. la boîte qui se transforme
    tc, tt, ts, tx = b(7), b(11), b(18.5), b(27)
    card = dict(left=140, top=560, width=800, height=760, r=50)
    tile = dict(left=130, top=520, width=820, height=820, r=70)
    spc = dict(left=40, top=560, width=1000, height=880, r=50)
    small = dict(left=440, top=860, width=200, height=200, r=46)
    geo = lambda g: f'left:{g["left"]},top:{g["top"]},width:{g["width"]},height:{g["height"]},borderRadius:{g["r"]}'
    H.append('<div id="box" style="left:500px;top:930px;width:80px;height:60px;border-radius:16px;opacity:0">')
    H.append('<div class="ly" id="tint" style="opacity:0"></div><div class="ly" id="shine" style="opacity:0"></div>')
    H.append('<div class="ly" id="hdl" style="left:330px;top:14px;width:140px;height:9px;border-radius:5px;background:#d2d2d7"></div>')
    H.append('<div class="ly" id="pan" style="left:30px;top:40px;width:740px;height:480px"></div>')
    H.append('<div class="ly" id="pic" style="left:110px;top:60px;width:580px;height:440px">' + "".join(
        f'<img id="v{j}" src="cut/{p}.png" style="opacity:{1 if j == 0 else 0}">' for j, (p, _) in enumerate(V)) + '</div>')
    H.append(f'<div class="ly" id="ctx" style="left:50px;top:560px;width:700px"><div style="font:900 60px InterD;letter-spacing:-.02em">{spec["nom"]}</div>'
             f'<div style="font:700 36px InterD;color:{GR};margin-top:10px">Kadio Coiffure · Longueuil</div></div>')
    H.append(f'<div class="ly" id="chev" style="right:44px;top:600px">{CHEV}</div><div class="ly" id="keb" style="right:52px;top:62px">{KEBAB}</div>')
    H.append('<div class="ly" id="vlab" style="left:60px;top:56px;font:700 40px InterD;color:#fff;opacity:0">' + V[0][1] + '</div>')
    H.append('<div class="ly" id="sws" style="left:0;right:0;bottom:56px;height:60px;opacity:0">' + "".join(
        f'<div class="sw" style="left:{410 - 2 * 80 + j * 80 - 23}px;top:7px;background:{c}"></div>' for j, c in enumerate(TINTS))
        + '<div class="ly" id="ring" style="left:216px;top:-1px;width:62px;height:62px;border-radius:50%;border:4px solid #fff;box-shadow:0 0 0 2px rgba(0,0,0,.15)"></div></div>')
    rows = spec["lignes"]
    for j, (ic, txt) in enumerate(rows):
        H.append(f'<div class="row" id="rw{j}" style="top:{70 + j * 118}px;opacity:0"><span class="ic">{ICONS[ic]}</span><span>{txt}</span></div>')
    H.append('<div class="cta" id="cta" style="left:640px;width:290px;top:740px;opacity:0">Réserver</div>')
    H.append('</div>')
    H.append('<div class="dot" id="tap" style="left:860px;top:1500px;opacity:0"></div>')
    H.append(f'<div class="head" id="hd2" style="top:1440px;opacity:0"><div class="h2" style="color:#1d1d1f;font-size:54px">{spec["sous"]}</div></div>')
    H.append(f'<div class="head" id="hd3" style="top:1520px;opacity:0"><div class="h2">{spec.get("sous2", "Réserve sur kadiocoiffure.com")}</div></div>')

    # 3. petite carte → carte service
    st("#box", tc - .02, "opacity:1")
    fin("#box", tc, .55, 'left:500,top:930,width:80,height:60,borderRadius:16,scale:.6', f'{geo(card)},scale:1,ease:"back.out(1.3)"')
    for s in ("#pan", "#pic", "#ctx", "#chev", "#keb", "#hdl"):
        fin(s, tc + .15, .35, "opacity:0", "opacity:1")
    fin("#pic", tc + .15, .5, 'scale:.6,filter:"blur(10px)"', 'scale:1,filter:"blur(0px)",ease:"expo.out"')
    cue(tc, "pop-long.wav", .3)
    to("#hd1", tc + .1, .45, "y:-60", "expo.out")

    # 4. carte → tuile couleur, la coiffure change à chaque temps
    to("#box", tt, .6, geo(tile))
    to("#tint", tt, .45, f'opacity:1,backgroundColor:"{TINTS[0]}"', "power2.out"); to("#shine", tt, .45, "opacity:1", "power2.out")
    for s in ("#pan", "#ctx", "#chev", "#keb", "#hdl"):
        to(s, tt, .25, "opacity:0", "power2.out")
    to("#pic", tt, .6, "left:110,top:120,width:600,height:560")
    fin("#vlab", tt + .4, .35, "opacity:0,y:-10", "opacity:1,y:0")
    fin("#sws", tt + .35, .4, "opacity:0,y:20", 'opacity:1,y:0,ease:"expo.out"')
    fin("#hd2", tt + .3, .45, 'opacity:0,y:30,filter:"blur(12px)"', 'opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"')
    cue(tt - .03, "whoosh-fast.wav", .28); cue(tt + .3, "pop-bubble.wav", .2)
    st("#tint", 0, 'backgroundColor:"#ffffff"')
    for j in range(1, 5):
        tj = tt + B * (1 + 1.25 * j)
        to(f"#v{j - 1}", tj - .1, .25, 'opacity:0,filter:"blur(14px)",scale:.94', "power2.in")
        fin(f"#v{j}", tj, .35, 'opacity:0,filter:"blur(14px)",scale:1.06', 'opacity:1,filter:"blur(0px)",scale:1,ease:"expo.out"')
        to("#tint", tj - .1, .35, f'backgroundColor:"{TINTS[j]}"', "power2.inOut")
        to("#ring", tj - .05, .3, f"x:{j * 80}", "back.out(2)")
        st("#vlab", tj, f'textContent:"{V[j][1]}",color:"{"#1d1d1f" if j == 3 else "#ffffff"}"')
        cue(tj - .05, "click.wav", .22)
    st("#vlab", tt, 'color:"#ffffff"')

    # 5. tuile → fiche détaillée + « Réserver »
    to("#box", ts, .65, geo(spc))
    to("#tint", ts, .35, "opacity:0", "power2.out"); to("#shine", ts, .3, "opacity:0", "power2.out")
    to("#vlab", ts, .2, "opacity:0", "power2.out"); to("#sws", ts, .2, "opacity:0", "power2.out")
    to("#pic", ts, .65, "left:600,top:90,width:370,height:560")
    to("#hd2", ts, .3, "opacity:0,y:-20", "power2.in")
    cue(ts - .03, "whoosh-fast.wav", .26)
    for j in range(len(rows)):
        tj = ts + .35 + j * B * .62
        fin(f"#rw{j}", tj, .4, 'opacity:0,x:-40,filter:"blur(8px)"', 'opacity:1,x:0,filter:"blur(0px)",ease:"expo.out"')
        cue(tj, "type-click.wav", .2)
    tb = ts + .35 + len(rows) * B * .62 + .1
    fin("#cta", tb, .45, "opacity:0,scale:.5", 'opacity:1,scale:1,ease:"back.out(2.4)"'); cue(tb, "notif-positive.wav", .3)
    tp = round(tb + 2 * B, 3)
    fin("#tap", tp - .45, .45, "opacity:0,x:160,y:180,scale:1.3", 'opacity:1,x:0,y:-220,scale:1,ease:"power3.out"')
    J.append(f'tl.to("#tap",{{scale:.7,duration:.1,yoyo:true,repeat:1}},{tp:.3f});tl.to("#cta",{{scale:.92,duration:.1,yoyo:true,repeat:1}},{tp:.3f});')
    to("#cta", tp + .05, .3, 'boxShadow:"0 0 0 14px rgba(255,106,43,.25),0 16px 40px rgba(255,106,43,.5)"', "power2.out")
    to("#tap", tp + .35, .2, "opacity:0", "power2.out"); cue(tp, "click.wav", .42)
    fin("#hd3", ts + .5, .45, 'opacity:0,y:30,filter:"blur(12px)"', 'opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"')
    tx = max(tx, round(tp + 3 * B, 3))

    # 6. fiche → petite tuile → logo final
    for s in ["#rw%d" % j for j in range(len(rows))] + ["#cta", "#pic", "#hd3", "#hd1"]:
        to(s, tx, .25, "opacity:0", "power2.in")
    to("#box", tx + .05, .5, geo(small))
    to("#box", tx + .05 + B * 1.5, .3, 'left:520,top:950,width:40,height:20,borderRadius:10,opacity:0', "power3.in")
    cue(tx, "sweep-small.wav", .3)
    tl_ = round(tx + .05 + B * 2, 3)
    H.append('<div class="a" id="fin" style="left:0;right:0;top:700px;text-align:center"><div style="font:900 210px InterD;letter-spacing:-.05em;line-height:1">kadio</div>'
             '<div id="fc" style="font:700 46px InterD;letter-spacing:.42em;margin-top:14px;color:#6e6e73">COIFFURE</div>'
             '<div id="fu" style="font:700 40px InterD;margin-top:90px;color:#1d1d1f">kadiocoiffure.com</div>'
             '<div id="fp" style="display:inline-block;margin-top:30px;padding:20px 46px;border-radius:44px;background:#ff6a2b;color:#fff;font:700 42px InterD">514 919-5970</div>'
             '<div id="fa" style="font:700 34px InterD;margin-top:34px;color:#86868b">615 Antoinette-Robidoux · Longueuil</div></div>')
    fin("#fin", tl_, .6, 'opacity:0,scale:.4,filter:"blur(20px)"', 'opacity:1,scale:1,filter:"blur(0px)",ease:"back.out(1.6)"')
    fin("#fc", tl_ + .3, .5, 'opacity:0,letterSpacing:"1em"', 'opacity:1,letterSpacing:".42em",ease:"expo.out"')
    for j, s in enumerate(("#fu", "#fp", "#fa")):
        fin(s, tl_ + B + j * .2, .4, "opacity:0,y:20", 'opacity:1,y:0,ease:"expo.out"')
    cue(tl_, "cut_hit_sub.wav", .45); cue(tl_ + .05, "sparkle.wav", .25); cue(tl_ + B + .2, "pop-bubble.wav", .22)
    to("#wm", tl_, .3, "opacity:0", "power2.out")
    T = round(tl_ + 6 * B, 2)
    return CSS, "".join(H), "".join(J), T
