"""Série KADIO Network en motion design : une scène animée par phrase de voix off, très peu de texte à l'écran.
build(sid, spec, durs) -> (css, body, js, TE)
"""
import json

W = 'fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
P = {
    "sc": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.2 8.2 20 20M8.2 15.8 20 4"/>',
    "ho": '<path d="M3 11 12 3l9 8M5 9.5V21h5v-6h4v6h5V9.5"/>',
    "st": '<path d="M3.5 9 5.5 4h13l2 5c0 1.7-1.3 3-3 3s-3-1.3-3-3c0 1.7-1.3 3-3 3s-3-1.3-3-3c0 1.7-1.3 3-3 3s-3-1.6-3-3zM5 12v9h14v-9M10 21v-5h4v5"/>',
    "ck": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "ca": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "su": '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V5h6v3M3 13h18"/>',
    "ph": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
    "pin": '<path d="M12 21s-7-6.1-7-11.5a7 7 0 0 1 14 0C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "sh": '<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "he": '<path d="M12 20s-7-4.4-8.8-8.6C1.9 8.2 3.8 5 7 5c2 0 3.3 1.2 5 3 1.7-1.8 3-3 5-3 3.2 0 5.1 3.2 3.8 6.4C19 15.6 12 20 12 20z"/>',
    "ca$": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 9v.01M18 15v.01"/>',
    "wa": '<path d="M4 7h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h11"/><path d="M16 13h4"/>',
    "us": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
    "cr": '<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z"/>',
    "ch": '<path d="M7 3v9h10V3M5 12h14l-1 4H6zM7 16l-1 5M17 16l1 5"/>',
    "doc": '<path d="M6 2h9l4 4v16H6z"/><path d="M14 2v5h5M9 12h6M9 16h4"/>',
    "cf": '<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM16 10h2a2.5 2.5 0 0 1 0 5h-2M8 3v3M12 3v3"/>',
    "car": '<path d="M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM7 19v2M17 19v2"/><circle cx="7.5" cy="13" r=".8"/><circle cx="16.5" cy="13" r=".8"/>',
    "sn": '<path d="M12 2v20M4 6l16 12M20 6 4 18M9 3l3 3 3-3M9 21l3-3 3 3"/>',
    "qr": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
    "msg": '<path d="M4 5h16v11H9l-5 4z"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 20a2 2 0 0 0 4 0"/>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "cash": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/>',
    "x": '<path d="M5 5l14 14M19 5 5 19"/>',
    "ok": '<path d="M5 12.5 10 17.5 19 7"/>',
    "br": '<path d="M9 3c-2 3 2 4 0 7s2 4 0 7 2 3 0 4M15 3c-2 3 2 4 0 7s2 4 0 7 2 3 0 4"/>',
    "map": '<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>',
    "gift": '<rect x="3" y="9" width="18" height="12" rx="1"/><path d="M3 13h18M12 9v12M12 9c-2-4-6-4-6-1.5S9 9 12 9c3 0 6-.5 6-1.5S14 5 12 9"/>',
    "pen": '<path d="M4 20l4-1 11-11-3-3L5 16zM14 6l3 3"/>',
    "tr": '<path d="M4 18h16M6 18V9h3v9M10.5 18V5h3v13M15 18v-6h3v6"/>',
}


def ic(k, cls="", style=""):
    return f'<svg class="i {cls}" style="{style}" viewBox="0 0 24 24" {W}>{P[k]}</svg>'


PAL = {"cr": ("#fff4e6", "#1b1b3a"), "bl": ("#2f5bff", "#fff"), "co": ("#ff5a5f", "#fff"), "vi": ("#7c5cff", "#fff"), "mi": ("#12b886", "#fff"), "ni": ("linear-gradient(170deg,#3d63ff,#1a2a8a)", "#fff"), "ro": ("#ffaacb", "#1b1b3a")}
ACC = {"cr": "#ff5a5f", "bl": "#ffc9d4", "co": "#fff4e6", "vi": "#ffd27a", "mi": "#fff4e6", "ni": "#ffaacb", "ro": "#7a1f3d"}
ORDER = ["cr", "bl", "co", "vi", "ni", "mi", "ro"]

CSS = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #fff4e6; font-family: ID; --ink: #1b1b3a; --co: #ff5a5f; --bl: #2f5bff; --vi: #7c5cff; --mi: #12b886; --bx: #7a1f3d; }
.s { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.s .brand { position: absolute; left: 0; right: 0; top: 96px; text-align: center; font: 900 30px ID; letter-spacing: .3em; opacity: .75; }
.i { width: 100%; height: 100%; display: block; }
.ab { position: absolute; }
.cc { position: absolute; border-radius: 50%; box-shadow: 0 26px 60px rgba(20,20,60,.22); }
.lab { position: absolute; left: 0; right: 0; text-align: center; font: 900 64px ID; letter-spacing: -.01em; }
.big { position: absolute; left: 0; right: 0; text-align: center; font: 900 260px/1 ID; letter-spacing: -.05em; }
.big small { font-size: .42em; letter-spacing: 0; }
.ring { position: absolute; left: 190px; top: 420px; width: 700px; height: 700px; }
.ring circle { fill: none; stroke-width: 34; }
.bar { position: absolute; left: 90px; right: 90px; height: 150px; border-radius: 75px; overflow: hidden; display: flex; box-shadow: 0 20px 50px rgba(20,20,60,.2); }
.bar div { height: 100%; display: flex; align-items: center; justify-content: center; font: 900 64px ID; color: #fff; white-space: nowrap; overflow: hidden; }
.pho { position: absolute; left: 250px; top: 330px; width: 580px; height: 1180px; border-radius: 80px; background: #1b1b3a; padding: 20px; box-shadow: 0 50px 110px rgba(10,10,40,.35); }
.scr { position: relative; width: 100%; height: 100%; border-radius: 62px; overflow: hidden; background: #fff; color: #1b1b3a; padding: 110px 40px 40px; }
.scr .h { font: 900 28px ID; letter-spacing: .2em; color: var(--co); }
.chips { margin-top: 40px; display: flex; flex-wrap: wrap; gap: 18px; }
.chips b { padding: 22px 30px; border-radius: 999px; background: #f2eef8; font: 700 36px ID; }
.chips b.on, .rw.on, .sl b.on { background: var(--co); color: #fff; }
.rw { margin-top: 22px; padding: 30px; border-radius: 28px; background: #f2eef8; font: 700 38px ID; display: flex; align-items: center; gap: 22px; }
.rw .i { width: 52px; height: 52px; } .rw .i path, .rw .i circle, .rw .i rect { stroke: #1b1b3a; } .rw.on .i path, .rw.on .i circle, .rw.on .i rect { stroke: #fff; }
.sl { margin-top: 36px; display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.sl b { padding: 30px 0; text-align: center; border-radius: 24px; background: #f2eef8; font: 900 40px ID; }
.mapx { position: relative; margin-top: 30px; height: 760px; border-radius: 34px; background: #e9f4ef; overflow: hidden; }
.mapx i { position: absolute; background: #fff; }
.pinx { position: absolute; width: 66px; height: 66px; border-radius: 50% 50% 50% 0; transform: rotate(-45deg); background: var(--co); box-shadow: 0 8px 16px rgba(0,0,0,.2); }
.pinx.on { background: var(--bl); width: 90px; height: 90px; }
.tot { margin-top: 60px; text-align: center; font: 900 150px ID; color: var(--co); letter-spacing: -.04em; }
.btn { margin-top: 40px; padding: 34px; border-radius: 999px; background: var(--co); color: #fff; text-align: center; font: 900 42px ID; }
.tap { position: absolute; width: 110px; height: 110px; border-radius: 50%; background: rgba(255,90,95,.35); border: 4px solid var(--co); visibility: hidden; z-index: 5; }
.tag { position: absolute; left: 300px; top: 520px; width: 480px; height: 640px; }
.tag .bd { position: absolute; inset: 0; background: #fff; border-radius: 40px 40px 60px 60px; clip-path: polygon(50% 0, 100% 18%, 100% 100%, 0 100%, 0 18%); box-shadow: 0 30px 70px rgba(0,0,0,.2); }
.tag .hole { position: absolute; left: 205px; top: 90px; width: 70px; height: 70px; border-radius: 50%; }
.tag b { position: absolute; left: 0; right: 0; top: 260px; text-align: center; font: 900 150px ID; color: var(--co); letter-spacing: -.04em; }
.road { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.cell { position: absolute; width: 130px; height: 120px; border-radius: 22px; background: rgba(255,255,255,.22); }
.cell.on { background: #fff; }
.mod { position: absolute; left: 140px; right: 140px; height: 210px; border-radius: 40px; display: flex; align-items: center; gap: 40px; padding: 0 46px; font: 900 56px ID; color: #fff; box-shadow: 0 20px 50px rgba(20,20,60,.18); }
.mod .n { width: 120px; height: 120px; border-radius: 50%; background: rgba(255,255,255,.25); text-align: center; font: 900 64px/120px ID; flex: none; }
.mod .k { margin-left: auto; width: 90px; height: 90px; border-radius: 50%; background: #fff; padding: 16px; }
.mod .k .i path { stroke: var(--mi); stroke-width: 3.4; }
.stars { position: absolute; left: 90px; right: 90px; top: 760px; display: flex; justify-content: space-between; }
.stars div { width: 165px; height: 165px; }
.stars svg path { fill: rgba(255,255,255,.25); stroke: none; }
.stars .f svg path { fill: #ffd27a; }
.lvl { position: absolute; bottom: 520px; width: 260px; border-radius: 30px 30px 0 0; text-align: center; color: #fff; font: 900 44px ID; padding-top: 30px; }
.dot { position: absolute; width: 170px; height: 170px; border-radius: 50%; background: #fff; text-align: center; font: 900 90px/170px ID; box-shadow: 0 20px 50px rgba(0,0,0,.2); }
.sig { position: absolute; left: 330px; top: 1100px; width: 420px; height: 160px; }
.notif { position: absolute; left: 160px; width: 760px; height: 150px; border-radius: 40px; background: #fff; display: flex; align-items: center; gap: 30px; padding: 0 36px; box-shadow: 0 16px 40px rgba(0,0,0,.25); }
.notif .ii { width: 90px; height: 90px; border-radius: 26px; padding: 16px; flex: none; }
.notif span { height: 26px; border-radius: 13px; background: #e4e1ee; flex: 1; }
.coin { position: absolute; width: 120px; height: 120px; border-radius: 50%; background: #ffd27a; border: 8px solid #f0b545; text-align: center; font: 900 60px/104px ID; color: #a8650b; }
#end { z-index: 60; background: radial-gradient(120% 90% at 50% 20%, #9b2c50 0%, var(--bx) 55%, #4d1026 100%); color: #fff4e6; text-align: center; }
#end .lg { position: absolute; left: 0; right: 0; top: 380px; font: 900 170px ID; letter-spacing: .12em; }
#end .nw { position: absolute; left: 0; right: 0; top: 570px; font: 900 44px ID; letter-spacing: .5em; color: #ffc9d4; }
#end .k { position: absolute; left: 60px; right: 60px; top: 760px; font: italic 700 96px/1.08 SR; color: #fff4e6; }
#end .url { position: absolute; left: 50%; top: 1420px; transform: translateX(-50%); padding: 30px 64px; border-radius: 999px; background: #fff4e6; color: var(--bx); font: 900 60px ID; letter-spacing: .04em; white-space: nowrap; }
#end .sub { position: absolute; left: 0; right: 0; top: 1580px; font: 700 38px ID; color: #ffc9d4; }
"""


class V:
    """Accumule le HTML et le JS d'une scène."""
    def __init__(self, i, a, d, bg):
        self.i, self.a, self.d, self.bg = i, a, d, bg
        self.fg = PAL[bg][1]; self.acc = ACC[bg]; self.soft = 'rgba(27,27,58,.14)' if bg in ('cr', 'ro') else 'rgba(255,255,255,.25)'; self.h = []; self.j = []; self.n = 0

    def id(self):
        self.n += 1; return f"s{self.i}e{self.n}"

    def add(self, html): self.h.append(html)

    def js(self, s): self.j.append(s)

    def pop(self, sel, t, ease="back.out(2.2)", fr="{ scale: 0, opacity: 0 }", to="{ scale: 1, opacity: 1 }", d=.55, snd="pop-bubble.wav", g=.16):
        self.js(f'fin("{sel}", {t:.2f}, {d}, {fr}, Object.assign({to}, {{ ease: "{ease}" }}));')
        if snd: self.js(f'cue({t:.2f}, "{snd}", {g});')

    def t(self, f):  # instant relatif à la durée de la phrase
        return self.a + .15 + f * self.d

    def circ(self, k, x, y, r, col, t, lab=None, ly=None, snd=True):
        BGH = {"cr": "#fff4e6", "bl": "#2f5bff", "co": "#ff5a5f", "vi": "#7c5cff", "mi": "#12b886", "ro": "#ffaacb", "ni": "#2f5bff"}
        if col.lower() == BGH[self.bg]: col = {"#ff5a5f": "#7a1f3d", "#2f5bff": "#1b1b3a", "#7c5cff": "#2f5bff", "#12b886": "#2f5bff"}.get(col.lower(), "#1b1b3a")
        e = self.id(); self.add(f'<div class="cc" id="{e}" style="left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;padding:{int(r * .46)}px;background:{col}">{ic(k)}</div>')
        self.pop("#" + e, t, snd="pop-bubble.wav" if snd else None)
        if lab:
            l = self.id(); self.add(f'<div class="lab" id="{l}" style="top:{ly or y + r + 30}px;color:{self.fg};left:{x - 330}px;right:auto;width:660px">{lab}</div>')
            self.pop("#" + l, t + .25, ease="power3.out", fr="{ opacity: 0, y: 30 }", to="{ opacity: 1, y: 0 }", d=.45, snd=None)
        return e

    def label(self, txt, y, t, size=64, col=None):
        l = self.id(); self.add(f'<div class="lab" id="{l}" style="top:{y}px;font-size:{size}px;color:{col or self.fg}">{txt}</div>')
        self.pop("#" + l, t, ease="power3.out", fr="{ opacity: 0, y: 30 }", to="{ opacity: 1, y: 0 }", d=.45, snd=None)

    def big(self, txt, y, t, col=None, size=260):
        e = self.id(); self.add(f'<div class="big" id="{e}" style="top:{y}px;color:{col or self.fg};font-size:{size}px">{txt}</div>')
        self.pop("#" + e, t, ease="back.out(2)", fr="{ scale: .4, opacity: 0 }", d=.6, snd="bass.wav", g=.2)
        return e

    def pulse(self, sel, t, s=1.1):
        self.js(f'tl.fromTo("{sel}", {{ scale: 1 }}, {{ scale: {s}, duration: .28, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }}, {t:.2f});')

    def ring(self, pct, col, t, dur=1.2):
        e = self.id(); C = 2 * 3.14159 * 300
        self.add(f'<svg class="ring" viewBox="0 0 700 700"><circle cx="350" cy="350" r="300" stroke="rgba(255,255,255,.22)"/><circle id="{e}" cx="350" cy="350" r="300" stroke="{col}" stroke-linecap="round" transform="rotate(-90 350 350)" stroke-dasharray="{C:.0f}" stroke-dashoffset="{C:.0f}"/></svg>')
        self.js(f'fin("#{e}", {t:.2f}, {dur}, {{ strokeDashoffset: {C:.0f} }}, {{ strokeDashoffset: {C * (1 - pct):.0f}, ease: "power2.inOut" }});')

    def phone(self, inner, t, extra=""):
        e = self.id(); self.add(f'<div class="pho" id="{e}"><div class="scr"><div class="h">KADIO NETWORK</div>{inner}</div>{extra}</div>')
        self.pop("#" + e, t, ease="power3.out", fr="{ y: 1500, rotation: 8 }", to="{ y: 0, rotation: 0 }", d=.8, snd="whoosh-fast.wav", g=.14)
        return e

    def tap(self, x, y, t):
        e = self.id(); self.add(f'<div class="tap" id="{e}" style="left:{x}px;top:{y}px"></div>')
        self.js(f'show("#{e}", {t:.2f}, {t + .45:.2f}); fin("#{e}", {t:.2f}, .45, {{ scale: .4, opacity: 1 }}, {{ scale: 1.4, opacity: 0, ease: "power2.out" }}); cue({t:.2f}, "click.wav", .25);')

    def bar(self, parts, y, t):
        e = self.id(); self.add(f'<div class="bar" id="{e}" style="top:{y}px">' + "".join(f'<div style="width:{p}%;background:{c}">{txt}</div>' for p, c, txt in parts) + '</div>')
        self.pop("#" + e, t, ease="power3.out", fr="{ scaleX: 0, opacity: 1 }", to="{ scaleX: 1 }", d=.8, snd="woosh-air.wav", g=.14)
        self.js(f'tl.set("#{e}", {{ transformOrigin: "0% 50%" }}, 0);')


def house_trip(v, t0, t1, night=True):
    ROAD = "M 280 1290 C 420 1000, 300 800, 560 700 S 760 600, 810 560"
    e = v.id()
    v.add(f'<svg class="road" viewBox="0 0 1080 1920"><path id="{e}" d="{ROAD}" fill="none" stroke="rgba(255,255,255,.6)" stroke-width="12" stroke-dasharray="4 26" stroke-linecap="round"/></svg>')
    h = v.id(); v.add(f'<svg class="ab" id="{h}" style="left:90px;top:1180px;width:380px;height:380px" viewBox="0 0 100 100"><path d="M10 48 50 14l40 34v44H10z" fill="#ffc9d4"/><path d="M4 50 50 10l46 40" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><rect x="22" y="56" width="22" height="20" rx="3" fill="#ffd27a"/><rect x="58" y="60" width="20" height="32" rx="3" fill="#7a1f3d"/><path d="M8 92h84" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>')
    s = v.id(); v.add(f'<svg class="ab" id="{s}" style="left:640px;top:360px;width:340px;height:340px" viewBox="0 0 100 100"><rect x="12" y="34" width="76" height="58" rx="4" fill="#c7b8ff"/><path d="M8 34 16 14h68l8 20z" fill="#ff5a5f"/><path d="M8 34c0 6 6 9 10.5 9s10.5-3 10.5-9c0 6 6 9 10.5 9S50 40 50 34c0 6 6 9 10.5 9S71 40 71 34c0 6 6 9 10.5 9S92 40 92 34" fill="#fff"/><rect x="24" y="54" width="24" height="38" rx="3" fill="#2f5bff"/><rect x="56" y="54" width="22" height="18" rx="3" fill="#fff4e6"/></svg>')
    v.pop("#" + h, t0, fr='{ scale: 0, transformOrigin: "50% 100%" }', to='{ scale: 1, transformOrigin: "50% 100%" }')
    v.pop("#" + s, t0 + .3, fr='{ scale: 0, transformOrigin: "50% 100%" }', to='{ scale: 1, transformOrigin: "50% 100%" }')
    c = v.id(); v.add(f'<div class="cc" id="{c}" style="left:0;top:0;width:150px;height:150px;margin:-75px 0 0 -75px;background:{"#7a1f3d" if v.bg == "co" else "#ff5a5f"};padding:32px;box-shadow:0 0 0 16px rgba(255,90,95,.3)">{ic("sc")}</div>')
    C = [[810, 560], [700, 610], [560, 700], [420, 800], [360, 1000], [330, 1150], [290, 1250]]
    v.js(f'tl.set("#{c}", {{ x: 810, y: 560 }}, 0);'); v.pop("#" + c, t0 + .6)
    st = (t1 - t0 - 1.2) / 6
    for k, (x, y) in enumerate(C[1:]): v.js(f'tl.to("#{c}", {{ x: {x}, y: {y}, duration: {st:.2f}, ease: "none" }}, {t0 + 1.0 + k * st:.2f});')
    v.js(f'cue({t0 + 1.0:.2f}, "woosh-air.wav", .14); cue({t1 - .2:.2f}, "doorbell.wav", .26);')
    v.pulse("#" + h, t1 - .2, 1.08)


def phone_inner(kind):
    MAP = "".join(f'<i style="left:{x}px;top:0;width:{w}px;height:100%"></i>' for x, w in ((80, 24), (280, 32), (430, 20))) + "".join(f'<i style="top:{y}px;left:0;height:{h}px;width:100%"></i>' for y, h in ((150, 28), (400, 24), (600, 28)))
    if kind == "carte":
        return '<div class="mapx">' + MAP + "".join(f'<div class="pinx{" on" if j == 1 else ""}" style="left:{x}px;top:{y}px"></div>' for j, (x, y) in enumerate(((120, 220), (300, 420), (360, 90), (90, 560)))) + '</div>'
    if kind == "coiffure":
        return '<div class="chips"><b>Knotless</b><b class="on">Twists</b><b>Locs</b><b>Nattes</b><b>Barbier</b><b>Mise en plis</b><b>Enfants</b></div>'
    if kind == "heure":
        return '<div class="rw">' + ic("sc") + 'Chez elle</div><div class="rw on">' + ic("ho") + 'Chez moi</div><div class="rw">' + ic("st") + 'Au salon</div><div class="sl"><b>9 h</b><b class="on">10 h</b><b>14 h</b><b>16 h</b></div>'
    if kind == "depot":
        return '<div class="tot">20 %</div><div class="rw" style="justify-content:center">Dépôt en ligne</div><div class="btn">Confirmer</div>'
    if kind == "prix":
        return '<div class="chips"><b class="on">Twists</b></div><div class="tot">$</div><div class="rw" style="justify-content:center">Prix affiché</div>'
    if kind == "ok":
        return '<div style="margin:150px auto 0;width:220px;height:220px;border-radius:50%;background:#12b886;padding:40px">' + ic("ok") + '</div><div class="rw" style="justify-content:center;margin-top:70px">Payé · merci !</div>'
    return '<div class="mapx" style="height:900px">' + MAP + '</div>'


def scene(v, key):
    a, d, cx = v.a, v.d, 540
    T = v.t
    if key in ("hiver",):
        v.circ("sn", 540, 640, 230, v.soft, T(0))
        v.big("−20°", 980, T(.12))
        c = v.circ("car", 540, 1500, 120, "#ff5a5f", T(.45))
        v.js(f'tl.fromTo("#{c}", {{ x: -500 }}, {{ x: 0, duration: 1.2, ease: "power2.out", immediateRender: false }}, {T(.45):.2f}); tl.fromTo("#{c}", {{ rotation: -6 }}, {{ rotation: 6, duration: .12, yoyo: true, repeat: 7, immediateRender: false }}, {T(.6):.2f}); cue({T(.55):.2f}, "swoosh-wind.wav", .2);')
    elif key in ("trajet",):
        house_trip(v, T(0), a + d - .2)
    elif key in ("mallette",):
        v.circ("su", 540, 700, 260, "#ff5a5f", T(0), "Tout son matériel", 1010)
        v.circ("ck", 540, 1420, 170, "#2f5bff", T(.5), "À votre heure", 1620)
    elif key in ("cocon",):
        v.circ("ho", 540, 620, 250, "#ff5a5f", T(0))
        v.circ("cf", 300, 1180, 150, "#2f5bff", T(.3))
        v.circ("he", 780, 1180, 150, "#7c5cff", T(.55))
        v.label("Au chaud", 1420, T(.2), 80)
    elif key in ("deplacement", "deplacement100"):
        e = v.id(); v.add(f'<svg class="road" viewBox="0 0 1080 1920"><path id="{e}" d="M 160 1300 C 400 1100, 300 800, 920 640" fill="none" stroke="{v.acc}" stroke-width="14" stroke-dasharray="6 28" stroke-linecap="round"/></svg>')
        v.js(f'fin("#{e}", {T(0):.2f}, 1.2, {{ strokeDasharray: "0 2000" }}, {{ strokeDasharray: "6 28", ease: "power2.out" }});')
        v.circ("ho", 160, 1300, 110, "#ff5a5f", T(0), snd=False)
        v.circ("car", 920, 640, 110, "#2f5bff", T(.15))
        if key == "deplacement": v.big("15–40 $", 300, T(.45), size=170); v.label("selon la distance", 500, T(.55), 56)
        else: v.big("100 %", 300, T(.45), size=200); v.label("à toi", 530, T(.55), 70)
    elif key == "club":
        v.circ("gift", 540, 640, 250, "#7c5cff", T(0))
        v.big("Club", 1000, T(.2), size=170)
        if "onze" in getattr(v, "txt", ""): v.big("11,99 $", 1210, T(.45), col=v.acc, size=150); v.label("par mois", 1400, T(.5), 56)
        else: v.big("8–25 $", 1210, T(.45), col=v.acc, size=150); v.label("de déplacement", 1400, T(.5), 56)
    elif key == "coeur":
        v.circ("he", 540, 820, 300, "#ff5a5f", T(0))
        for k, (x, y) in enumerate(((250, 500), (830, 560), (200, 1250), (880, 1200))):
            v.circ("spark", x, y, 60, v.soft, T(.15 + .1 * k), snd=False)
        v.pulse(".s .cc", T(.6), 1.06)
    elif key == "trois":
        v.big("3", 260, T(0), size=420)
        for k, (ik, col) in enumerate((("sc", "#2f5bff"), ("ho", "#ff5a5f"), ("st", "#7c5cff"))): v.circ(ik, 220 + k * 320, 1240, 130, col, T(.4 + .12 * k))
    elif key == "carte":
        v.phone(phone_inner("carte"), T(0))
        v.tap(560, 780, T(.55))
    elif key == "salon":
        v.circ("st", 540, 720, 280, "#7c5cff", T(0))
        v.circ("pin", 540, 1250, 120, "#ff5a5f", T(.3), "Longueuil", 1410)
    elif key == "calendrier":
        g = []
        for r in range(4):
            for c in range(5):
                e = v.id(); on = (r * 5 + c) in (2, 6, 9, 13, 17)
                v.add(f'<div class="cell{" on" if on else ""}" id="{e}" style="left:{150 + c * 160}px;top:{560 + r * 150}px"></div>'); g.append(e)
        v.js(f'fin("{",".join("#" + x for x in g)}", {T(0):.2f}, .5, {{ scale: 0 }}, {{ scale: 1, stagger: .03, ease: "back.out(2)" }}); cue({T(0):.2f}, "pop-bubble.wav", .14);')
        for k, (ik, col, x, y) in enumerate((("sc", "#2f5bff", 215 + 2 * 160, 620), ("ho", "#ff5a5f", 215 + 160, 770), ("st", "#7c5cff", 215 + 4 * 160, 770), ("ho", "#ff5a5f", 215 + 3 * 160, 920))):
            v.circ(ik, x, y, 56, col, T(.3 + .1 * k), snd=k == 0)
        v.label("À chaque rendez-vous", 1260, T(.5), 60)
    elif key == "orbite":
        p = v.phone('<div style="margin-top:300px;text-align:center;font:900 90px ID;letter-spacing:.08em">KADIO</div>', T(0))
        v.js(f'tl.set("#{p}", {{ scale: .62 }}, 0);')
        for k, (ik, col, x, y) in enumerate((("sc", "#2f5bff", 200, 520), ("ho", "#ff5a5f", 880, 820), ("st", "#7c5cff", 220, 1340))):
            v.circ(ik, x, y, 120, col, T(.25 + .15 * k))
    elif key.startswith("tel_"):
        kind = {"tel_intro": "vide", "tel_coiffure": "coiffure", "tel_carte": "carte", "tel_heure": "heure", "tel_depot": "depot", "tel_prix": "prix"}[key]
        v.phone(phone_inner(kind), T(0))
        tp = {"coiffure": (330, 620), "carte": (560, 780), "heure": (470, 760), "depot": (500, 1160)}.get(kind)
        if tp: v.tap(*tp, T(.5))
    elif key == "qr":
        p = v.phone('<div style="margin:120px auto 0;width:400px;height:400px;padding:20px;border:8px solid #1b1b3a;border-radius:30px">' + ic("qr").replace('stroke="#fff"', 'stroke="#1b1b3a"') + '</div>', T(0))
        e = v.id(); v.add(f'<div class="ab" id="{e}" style="left:300px;top:640px;width:480px;height:10px;border-radius:5px;background:#12b886;box-shadow:0 0 30px #12b886;visibility:hidden"></div>')
        v.js(f'show("#{e}", {T(.35):.2f}, {T(.75):.2f}); fin("#{e}", {T(.35):.2f}, .9, {{ y: 0 }}, {{ y: 420, yoyo: true, repeat: 1, ease: "sine.inOut" }}); cue({T(.4):.2f}, "shutter.wav", .18);')
        v.circ("ok", 820, 1360, 100, "#12b886", T(.75))
    elif key == "paiement":
        v.phone(phone_inner("ok"), T(0))
        c = v.circ("cash", 200, 560, 110, "#ff5a5f", T(.4), snd=False)
        x = v.id(); v.add(f'<svg class="ab" id="{x}" style="left:110px;top:470px;width:180px;height:180px" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M4 4l16 16"/></svg>')
        v.pop("#" + x, T(.5), snd="cut_hit_sub.wav", g=.2)
        v.circ("he", 880, 1400, 110, "#7c5cff", T(.7))
    elif key in ("etiquette", "etiquette100"):
        e = v.id(); v.add(f'<div class="tag" id="{e}"><div class="bd"></div><div class="hole" style="background:{PAL[v.bg][0] if "gradient" not in PAL[v.bg][0] else "#2f5bff"}"></div><b>{"100 $" if key == "etiquette100" else "$"}</b></div>')
        v.pop("#" + e, T(0), fr='{ scale: 0, rotation: -30, transformOrigin: "50% 0%" }', to='{ scale: 1, rotation: 0, transformOrigin: "50% 0%" }', d=.8)
        v.js(f'tl.fromTo("#{e}", {{ rotation: 0 }}, {{ rotation: 6, duration: .6, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, {T(.3):.2f});')
        v.label("avant taxes" if key == "etiquette100" else "Connu d’avance", 1260, T(.35), 70)
    elif key == "depot":
        v.ring(.2, v.acc, T(0)); v.big("20 %", 650, T(.1), size=200)
        v.label("à la réservation", 1220, T(.4), 62)
    elif key == "horloge":
        v.ring(1, v.acc, T(0), 1.6); v.big("24 h", 650, T(.1), size=200)
        v.label("avant", 1220, T(.4), 70)
    elif key == "bouclier":
        v.circ("sh", 540, 860, 330, "#12b886" if v.bg != "mi" else "#2f5bff", T(0))
        v.pulse(".s .cc", T(.55), 1.06)
    elif key == "modules":
        for k, (txt, col) in enumerate((("Standard", "#2f5bff"), ("Clients", "#ff5a5f"), ("Outils", "#7c5cff"), ("Hygiène", "#12b886"))):
            e = v.id(); v.add(f'<div class="mod" id="{e}" style="top:{420 + k * 260}px;background:{col}"><div class="n">{k + 1}</div>{txt}<div class="k">{ic("ok")}</div></div>')
            v.pop("#" + e, T(.12 + .17 * k), ease="back.out(1.6)", fr="{ x: 1100 }", to="{ x: 0 }", snd="woosh-air.wav", g=.12)
            v.pop(f"#{e} .k", T(.12 + .17 * k) + .4, snd=None)
    elif key == "quatrevingt":
        v.ring(.8, v.acc, T(0), 1.4); v.big("80 %", 650, T(.15), size=200)
        if "sept" in getattr(v, "txt", ""): v.label("sinon : 7 jours", 1220, T(.6), 60)
        else: v.label("minimum", 1220, T(.45), 66)
    elif key == "badge":
        e = v.id(); v.add(f'<svg class="ab" id="{e}" style="left:290px;top:380px;width:500px;height:500px" viewBox="0 0 100 100"><path d="M34 60 24 96l14-8 8 12 8-30zM66 60l10 36-14-8-8 12-8-30z" fill="#ffaacb"/><circle cx="50" cy="42" r="34" fill="#fff"/><circle cx="50" cy="42" r="26" fill="#ff5a5f"/><path d="M50 26l5 10.5 11.5 1.5-8.5 8 2 11.5L50 52l-10 5.5 2-11.5-8.5-8L45 36.5z" fill="#fff"/></svg>')
        v.pop("#" + e, T(0), fr="{ scale: 0, rotation: -60 }", to="{ scale: 1, rotation: 0 }", d=.8, snd="sparkle.wav", g=.2)
        v.label("Certifiée KADIO", 1020, T(.25), 76)
        if "QR" in getattr(v, "txt", ""): v.circ("qr", 540, 1420, 130, "#1b1b3a", T(.55))
    elif key == "outils":
        v.circ("sc", 300, 700, 170, "#2f5bff", T(0)); v.circ("spark", 780, 700, 170, "#12b886", T(.2))
        v.circ("ck", 300, 1250, 170, "#ff5a5f", T(.5)); v.circ("he", 780, 1250, 170, "#7c5cff", T(.65))
    elif key == "etoiles":
        e = v.id(); v.add(f'<div class="stars" id="{e}">' + "".join(f'<div id="{e}_{k}" style="position:relative">{ic("star")}<div class="f" id="{e}_{k}f" style="position:absolute;inset:0">{ic("star")}</div></div>' for k in range(5)) + '</div>')
        for k in range(5):
            v.pop(f"#{e}_{k}", T(.05 + .08 * k), snd="pop-bubble.wav" if k == 0 else None)
            v.pop(f"#{e}_{k}f", T(.35 + .06 * k), snd=None, d=.35)
        v.js(f'cue({T(.35):.2f}, "sparkle.wav", .18);')
        v.circ("bell", 540, 1320, 120, "#ff5a5f", T(.7))
    elif key == "retouche":
        v.circ("sh", 540, 700, 260, "#12b886", T(0))
        v.big("48 h", 1060, T(.35), size=200); v.label("retouche offerte", 1290, T(.45), 62)
    elif key == "talent":
        v.circ("br", 540, 760, 300, "#ff5a5f", T(0))
        for k, (x, y) in enumerate(((210, 1300), (540, 1380), (870, 1300))): v.circ("he", x, y, 90, "#7c5cff", T(.4 + .12 * k), snd=k == 0)
    elif key == "chaos":
        for k in range(4):
            e = v.id(); col = ("#ff5a5f", "#2f5bff", "#7c5cff", "#12b886")[k]
            v.add(f'<div class="notif" id="{e}" style="top:{420 + k * 190}px"><div class="ii" style="background:{col}">{ic(("msg", "bell", "msg", "cash")[k])}</div><span></span></div>')
            v.pop("#" + e, T(.05 + .1 * k), fr="{ y: -60, opacity: 0 }", to="{ y: 0, opacity: 1 }", snd="notif-positive.wav" if k % 2 == 0 else "click.wav", g=.12)
            v.js(f'tl.fromTo("#{e}", {{ x: 0 }}, {{ x: 10, duration: .05, yoyo: true, repeat: 7, immediateRender: false }}, {T(.5) + .1 * k:.2f});')
        c = v.circ("ck", 540, 1440, 150, "#1b1b3a", T(.55))
        v.js(f'tl.fromTo("#{c} .i", {{ rotation: 0 }}, {{ rotation: 720, duration: 1.4, ease: "power2.in", immediateRender: false }}, {T(.6):.2f});')
    elif key == "hub":
        e = v.id(); v.add(f'<div class="ab" id="{e}" style="left:190px;top:610px;width:700px;height:700px;border-radius:50%;background:#7a1f3d;color:#fff4e6;text-align:center;font:900 120px/700px ID;letter-spacing:.08em;box-shadow:0 40px 90px rgba(0,0,0,.3)">KADIO</div>')
        v.pop("#" + e, T(0), d=.8, snd="bass.wav", g=.25); v.pulse("#" + e, T(.6), 1.05)
    elif key == "hub4":
        e = v.id(); v.add(f'<div class="ab" id="{e}" style="left:390px;top:810px;width:300px;height:300px;border-radius:50%;background:#7a1f3d;color:#fff4e6;text-align:center;font:900 60px/300px ID;letter-spacing:.06em">KADIO</div>')
        v.pop("#" + e, T(0))
        for k, (ik, col, x, y, lab) in enumerate((("ph", "#2f5bff", 250, 540, "Appli"), ("map", "#ff5a5f", 830, 540, "Visibilité"), ("ca", "#7c5cff", 250, 1420, "Réservations"), ("wa", "#12b886", 830, 1420, "Paiements"))):
            v.circ(ik, x, y, 130, col, T(.12 + .16 * k), lab, y + 150)
    elif key in ("apport", "apport2"):
        items = (("br", "Talent", "#ff5a5f"), ("ck", "Temps", "#2f5bff"), ("su", "Matériel", "#7c5cff")) if key == "apport" else (("su", "Matériel", "#7c5cff"), ("sh", "Assurance", "#12b886"))
        for k, (ik, lab, col) in enumerate(items):
            y = 520 + k * (480 if len(items) == 3 else 640)
            v.circ(ik, 300, y, 150, col, T(.1 + .22 * k), snd=True)
            v.label(lab, y - 45, T(.15 + .22 * k), 80); v.js(f'tl.set("#{v.h[-1].split(chr(34))[3]}", {{ textAlign: "left", left: 500 }}, 0);')
    elif key == "clientele":
        a1 = v.id(); a2 = v.id()
        v.add(f'<div class="ab" id="{a1}" style="left:120px;top:620px;width:560px;height:560px;border-radius:50%;background:rgba(255,90,95,.85)"></div><div class="ab" id="{a2}" style="left:400px;top:620px;width:560px;height:560px;border-radius:50%;background:rgba(47,91,255,.8);mix-blend-mode:multiply"></div>')
        v.pop("#" + a1, T(0), fr="{ x: -400, opacity: 0 }", to="{ x: 0, opacity: 1 }")
        v.pop("#" + a2, T(.2), fr="{ x: 400, opacity: 0 }", to="{ x: 0, opacity: 1 }")
        v.label("Tes clients", 1260, T(.45), 70); v.label("+ KADIO", 1360, T(.6), 70, v.acc)
    elif key in ("split75", "split50"):
        v.big("100 $", 380, T(0), size=180)
        if key == "split75": v.bar([(75, "#12b886", "75 $ toi"), (25, "#7a1f3d", "25 $")], 900, T(.25))
        else: v.bar([(50, "#12b886", "50 $ toi"), (50, "#7a1f3d", "50 $")], 900, T(.25))
        v.circ("ho" if key == "split75" else "st", 540, 1400, 130, "#ff5a5f" if key == "split75" else "#7c5cff", T(.5))
    elif key == "chaise":
        v.circ("ch", 540, 640, 250, "#ff5a5f", T(0))
        v.big("15 $<small> / h</small>", 1000, T(.3), size=170); v.big("80 $<small> / jour</small>", 1210, T(.5), size=140, col=v.acc)
        v.label("0 commission", 1460, T(.75), 66)
    elif key == "pourboire":
        v.circ("he", 540, 640, 230, "#ff5a5f", T(0))
        for k, x in enumerate((260, 540, 820)):
            e = v.id(); v.add(f'<div class="coin" id="{e}" style="left:{x - 60}px;top:1500px">$</div>')
            v.pop("#" + e, T(.15 + .1 * k), fr="{ y: -900, opacity: 0 }", to="{ y: 0, opacity: 1 }", ease="bounce.out", d=.8, snd="pop-bubble.wav" if k == 0 else None)
        v.big("100 %", 1000, T(.3), size=200)
    elif key == "portefeuille":
        v.circ("wa", 540, 700, 260, "#12b886", T(0))
        for k, x in enumerate((300, 540, 780)):
            e = v.id(); v.add(f'<div class="coin" id="{e}" style="left:{x - 60}px;top:300px">$</div>')
            v.pop("#" + e, T(.15 + .12 * k), fr="{ y: -400, opacity: 0 }", to="{ y: 0, opacity: 1 }", ease="bounce.out", d=.7, snd="pop-bubble.wav" if k == 0 else None)
            v.js(f'tl.to("#{e}", {{ y: 400, scale: .3, opacity: 0, duration: .5, ease: "power2.in" }}, {T(.45 + .1 * k):.2f});')
        v.circ("ok", 540, 1340, 120, "#2f5bff", T(.7)); v.label("Virement quand tu veux", 1510, T(.75), 56)
    elif key == "toi":
        v.circ("us", 540, 820, 300, "#ff5a5f", T(0))
        for k, (x, y) in enumerate(((180, 500), (900, 500), (180, 1150), (900, 1150))): v.circ(("ca", "ho", "st", "ck")[k], x, y, 90, v.soft, T(.35 + .1 * k), snd=k == 0)
    elif key == "trois_p":
        for k, (ik, col, lab) in enumerate((("st", "#7c5cff", "Salon KADIO"), ("us", "#ff5a5f", "Chez toi"), ("car", "#2f5bff", "Chez le client"))):
            y = 470 + k * 450; v.circ(ik, 300, y, 150, col, T(.05 + .3 * k)); v.label(lab, y - 40, T(.1 + .3 * k), 66)
            v.js(f'tl.set("#{v.h[-1].split(chr(34))[3]}", {{ textAlign: "left", left: 490 }}, 0);')
    elif key == "combiner":
        for k, (ik, col, x) in enumerate((("st", "#7c5cff", 230), ("ho", "#ff5a5f", 540), ("car", "#2f5bff", 850))):
            c = v.circ(ik, x, 760, 130, col, T(.05 + .12 * k), snd=k == 0)
            v.js(f'tl.to("#{c}", {{ x: {540 - x}, y: 380, scale: .7, duration: .7, ease: "power3.inOut" }}, {T(.55):.2f});')
        v.circ("ca", 540, 1140, 170, "#12b886", T(.7)); v.js(f'cue({T(.55):.2f}, "woosh-air.wav", .14);')
    elif key == "patronne":
        v.circ("us", 540, 960, 290, "#ff5a5f", T(0))
        c = v.circ("cr", 540, 560, 130, "#ffd27a", T(.45))
        v.js(f'tl.set("#{c} .i", {{ stroke: "#7a1f3d" }}, 0);')
    elif key == "niveaux":
        cols = [c for c in ("#2f5bff", "#ff5a5f", "#7c5cff", "#1b1b3a") if c != {"bl": "#2f5bff", "co": "#ff5a5f", "vi": "#7c5cff"}.get(v.bg)]
        for k, (lab, col, h) in enumerate((("Certifiée", cols[0], 260), ("Élite", cols[1], 420), ("Ambassadeur", cols[2], 600))):
            e = v.id(); v.add(f'<div class="lvl" id="{e}" style="left:{90 + k * 310}px;height:{h}px;background:{col};font-size:{44 if k < 2 else 36}px">{lab}</div>')
            v.pop("#" + e, T(.05 + .22 * k), fr='{ scaleY: 0, transformOrigin: "50% 100%" }', to='{ scaleY: 1, transformOrigin: "50% 100%" }', ease="back.out(1.6)")
        c = v.circ("star", 865, 620, 110, "#ffd27a", T(.75)); v.js(f'tl.set("#{c} .i", {{ stroke: "#7a1f3d" }}, 0);')
    elif key == "etapes":
        e = v.id(); v.add(f'<svg class="road" viewBox="0 0 1080 1920"><path id="{e}" d="M 230 560 L 850 820 L 230 1080 L 850 1340" fill="none" stroke="{v.acc}" stroke-width="10" stroke-dasharray="8 22" stroke-linecap="round"/></svg>')
        for k, (x, y) in enumerate(((230, 560), (850, 820), (230, 1080), (850, 1340))):
            d_ = v.id(); v.add(f'<div class="dot" id="{d_}" style="left:{x - 85}px;top:{y - 85}px;color:{("#2f5bff", "#ff5a5f", "#7c5cff", "#12b886")[k]}">{k + 1}</div>')
            v.pop("#" + d_, T(.05 + .14 * k), snd="pop-bubble.wav")
    elif key == "contrat":
        v.circ("doc", 540, 760, 280, "#2f5bff", T(0))
        e = v.id(); v.add(f'<svg class="sig" id="{e}" viewBox="0 0 210 80"><path d="M5 60c20-40 30-50 35-30s-5 40 10 30 20-50 30-30 0 35 15 25 25-35 40-20 20 10 70 5" fill="none" stroke="{v.fg}" stroke-width="5" stroke-linecap="round" stroke-dasharray="500" stroke-dashoffset="500"/></svg>')
        v.js(f'fin("#{e} path", {T(.45):.2f}, 1.1, {{ strokeDashoffset: 500 }}, {{ strokeDashoffset: 0, ease: "power1.inOut" }}); cue({T(.45):.2f}, "type-click.wav", .12);')
        v.circ("pen", 820, 1150, 90, "#ff5a5f", T(.4))
    elif key == "nocash":
        c = v.circ("cash", 540, 760, 300, "#12b886", T(0))
        x = v.id(); v.add(f'<svg class="ab" id="{x}" style="left:240px;top:460px;width:600px;height:600px" viewBox="0 0 24 24" fill="none" stroke="#ff5a5f" stroke-width="2.6" stroke-linecap="round"><path d="M3 3l18 18"/></svg>')
        v.pop("#" + x, T(.3), fr="{ scale: 0, opacity: 0 }", to="{ scale: 1, opacity: 1 }", snd="cut_hit_sub.wav", g=.22)
        v.circ("us", 540, 1400, 130, "#7c5cff", T(.6)); v.label("absent ?", 1570, T(.62), 56)
    else:
        raise ValueError("visuel inconnu : " + key)


def build(sid, spec, durs, gap=.55):
    pub = spec["public"]; lines = spec["lignes"]
    body, js, vo, t = "", [], [], .35
    for i, ((txt, key), d) in enumerate(zip(lines, durs)):
        bg = ORDER[(i + (0 if pub == "clients" else 3)) % len(ORDER)]
        a = round(t, 2); dd = round(d + gap, 2)
        v = V(i, a, d, bg); v.txt = txt
        scene(v, key)
        back = PAL[bg][0]
        body += f'<div class="s" id="s{i}" style="background:{back};color:{PAL[bg][1]}"><div class="brand">KADIO NETWORK</div>{"".join(v.h)}</div>'
        tr = ("circle", "up", "left")[i % 3]
        a0 = max(0, a - .35)
        if i == 0: js.append(f'show("#s0", 0, {a + dd + .4:.2f});')
        else:
            js.append(f'show("#s{i}", {a0:.2f}, {a + dd + .4:.2f});')
            if tr == "circle": js.append(f'fin("#s{i}", {a0:.2f}, .5, {{ clipPath: "circle(0% at 50% 50%)" }}, {{ clipPath: "circle(80% at 50% 50%)", ease: "power3.inOut" }});')
            elif tr == "up": js.append(f'fin("#s{i}", {a0:.2f}, .45, {{ y: 1920 }}, {{ y: 0, ease: "power3.out" }});')
            else: js.append(f'fin("#s{i}", {a0:.2f}, .45, {{ x: 1080 }}, {{ x: 0, ease: "power3.out" }});')
            js.append(f'cue({a0:.2f}, "whoosh-fast.wav", .13);')
        js += v.j
        vo.append(dict(file=f"l{i}.wav", t=round(a + .15, 2)))
        t = a + dd
    TE = round(t + .1, 2)
    if pub == "clients": k, url, sub = "Votre coiffure,<br>à votre façon.", "KADIO.CA", ""
    else: k, url, sub = "Ton talent mérite<br>d’être découvert.", "KADIO.CA", "Devenir partenaire"
    body += f'<div class="s" id="end"><div class="lg">KADIO</div><div class="nw">NETWORK</div><div class="k">{k}</div><div class="url">{url}</div><div class="sub">{sub}</div></div>'
    js.append(f'''show("#end", {TE:.2f}, null); fin("#end", {TE:.2f}, .5, {{ clipPath: "circle(0% at 50% 50%)" }}, {{ clipPath: "circle(80% at 50% 50%)", ease: "power3.inOut" }}); cue({TE:.2f}, "whoosh-cine.wav", .22);
fin("#end .lg", {TE + .25:.2f}, .7, {{ opacity: 0, letterSpacing: ".5em" }}, {{ opacity: 1, letterSpacing: ".12em", ease: "power3.out" }}); cue({TE + .25:.2f}, "bass.wav", .28);
fin("#end .nw", {TE + .6:.2f}, .5, {{ opacity: 0 }}, {{ opacity: 1 }});
fin("#end .k", {TE + .9:.2f}, .6, {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, ease: "power3.out" }});
fin("#end .url", {TE + 1.5:.2f}, .5, {{ opacity: 0, scale: .7 }}, {{ opacity: 1, scale: 1, ease: "back.out(2)" }}); cue({TE + 1.5:.2f}, "pop-bubble.wav", .22);
fin("#end .sub", {TE + 1.8:.2f}, .4, {{ opacity: 0 }}, {{ opacity: 1 }});''')
    return CSS, body, "\n".join(js), TE, vo
