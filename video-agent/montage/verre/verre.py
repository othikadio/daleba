"""Style « interface lumineuse » (verre sombre, pastilles à anneau, barres qui s'allument, logo révélé)
d'après le modèle mc-visuals envoyé par Kadio (déc. 2026). Musique + bruitages, sans voix off.
Tout est calé sur une grille de temps de 0,5 s (musique m989 démarrée à 0,29 s)."""
import json

B = 0.5                       # un temps
OR, CY, LV, WH, GR = "#ff5a14", "#3ee8ff", "#b9b3ff", "#f4f2ff", "#8a8798"

CSS = """
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: InterD; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
body { background: #060609; }
#root { background: #060609; overflow: hidden; font-family: InterD, Outfit, sans-serif; color: #f4f2ff; }
#bg { position: absolute; inset: 0; background: radial-gradient(ellipse 900px 700px at 50% -8%, rgba(185,179,255,.28), rgba(185,179,255,0) 70%), radial-gradient(ellipse 700px 500px at 50% 112%, rgba(62,232,255,.07), rgba(0,0,0,0) 70%), #060609; }
#grain { position: absolute; inset: 0; opacity: .07; mix-blend-mode: overlay; pointer-events: none; z-index: 90;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='256' height='256'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='256' height='256' filter='url(%23n)'/></svg>"); }
.sc { position: absolute; inset: 0; perspective: 1700px; visibility: hidden; }
.a { position: absolute; }
.glass { background: linear-gradient(160deg, rgba(255,255,255,.09), rgba(255,255,255,.02)); border: 2px solid rgba(255,255,255,.14);
  box-shadow: 0 40px 120px rgba(0,0,0,.7), inset 0 1px 0 rgba(255,255,255,.18); }
.lab { font: 700 34px InterD; color: #8a8798; letter-spacing: .02em; text-align: center; }
.big { font: 900 150px InterD; letter-spacing: -.03em; line-height: 1; text-align: center; }
.pillv { position: absolute; height: 150px; border-radius: 75px; background: #121218; display: flex; align-items: center; justify-content: center; gap: 22px;
  font: 700 66px InterD; color: #f4f2ff; box-shadow: 0 30px 80px rgba(0,0,0,.6), inset 0 0 30px rgba(185,179,255,.07); }
.pillv svg.ring { position: absolute; inset: -10px; overflow: visible; }
.pillv .ic { width: 54px; height: 54px; display: flex; }
.chip { position: absolute; padding: 18px 34px; border-radius: 40px; background: rgba(10,10,14,.72); border: 2px solid rgba(255,255,255,.2);
  font: 700 34px InterD; letter-spacing: .08em; color: #fff; backdrop-filter: blur(10px); white-space: nowrap; }
.card { position: absolute; overflow: hidden; border-radius: 60px; border: 2px solid rgba(255,255,255,.22); box-shadow: 0 60px 160px rgba(0,0,0,.8); background: #111; }
.card video, .card img { width: 100%; height: 100%; object-fit: cover; display: block; }
.row { position: absolute; left: 60px; right: 60px; height: 150px; display: flex; align-items: center; gap: 30px; padding: 0 40px; }
.row .t { flex: 1; font: 700 50px InterD; color: #f4f2ff; }
.tog { width: 118px; height: 66px; border-radius: 33px; background: #2a2a33; position: relative; }
.tog i { position: absolute; left: 6px; top: 6px; width: 54px; height: 54px; border-radius: 50%; background: #8a8798; }
.btn { position: absolute; left: 130px; width: 820px; height: 170px; border-radius: 85px; overflow: hidden; display: flex; align-items: center; justify-content: center; gap: 26px;
  background: linear-gradient(90deg, #1b1b24 0%, #2b2840 55%, #8f86d8 100%); border: 2px solid rgba(255,255,255,.22); font: 700 64px InterD; color: #fff; box-shadow: 0 30px 90px rgba(143,134,216,.25); }
.btn .sw { position: absolute; top: 0; bottom: 0; width: 260px; background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.35), rgba(255,255,255,0)); transform: skewX(-20deg); }
.dot { position: absolute; width: 70px; height: 70px; border-radius: 50%; background: rgba(255,255,255,.9); box-shadow: 0 0 40px rgba(255,255,255,.6); }
.wm { position: absolute; right: 44px; bottom: 56px; font: 700 26px InterD; color: rgba(255,255,255,.55); text-align: right; z-index: 80; line-height: 1.25; }
.wm b { display: block; font: 900 30px InterD; color: rgba(255,255,255,.8); }
"""

ICONS = {
    "ciseaux": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="#f4f2ff" stroke-width="2.2" stroke-linecap="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.6 7.6L20 18M8.6 16.4L20 6"/></svg>',
    "check": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="#f4f2ff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg>',
    "lune": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="#f4f2ff"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>',
    "etoile": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="#f4f2ff"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z"/></svg>',
    "sablier": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="#f4f2ff" stroke-width="2.2" stroke-linecap="round"><path d="M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9"/></svg>',
    "goutte": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="#f4f2ff"><path d="M12 2.5C8 8 5.5 11.5 5.5 15a6.5 6.5 0 0 0 13 0C18.5 11.5 16 8 12 2.5z"/></svg>',
    "tresse": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="#f4f2ff" stroke-width="2.2" stroke-linecap="round"><path d="M9 2c0 3 6 3 6 6s-6 3-6 6 6 3 6 6M15 2c0 3-6 3-6 6s6 3 6 6-6 3-6 6"/></svg>',
    "cadeau": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="#f4f2ff" stroke-width="2.2" stroke-linejoin="round"><rect x="3.5" y="9" width="17" height="11.5" rx="1.5"/><path d="M2.5 9h19M12 9v11.5M12 9C9 9 7 4.5 9.5 4.5S12 9 12 9zm0 0c3 0 5-4.5 2.5-4.5S12 9 12 9z"/></svg>',
    "cadenas": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="#fff"><rect x="4.5" y="10.5" width="15" height="11" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3" fill="none" stroke="#fff" stroke-width="2.6"/></svg>',
    "ouvert": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="#fff"><rect x="4.5" y="10.5" width="15" height="11" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 7.6-1.8" fill="none" stroke="#fff" stroke-width="2.6"/></svg>',
    "enfant": '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="#f4f2ff"><circle cx="12" cy="7" r="4"/><path d="M4.5 21a7.5 7.5 0 0 1 15 0z"/></svg>',
}


class V:
    def __init__(self):
        self.H, self.J, self.n = [], [], 0

    def id(self, p="e"):
        self.n += 1
        return f"{p}{self.n}"

    # ------------------------------------------------------------- scènes
    def scene(self, a, b, kind="blur"):
        """une scène visible de a à b ; entrée et sortie en mise au point (flou → net → flou)"""
        i = self.id("s"); self.H.append(f'<div class="sc" id="{i}">'); self.J.append(f'show("#{i}",{a},{b});')
        if kind == "tilt":
            self.J.append(f'fin("#{i}",{a},.75,{{filter:"blur(26px)",rotationX:58,rotationZ:-9,y:420,scale:.82,opacity:.2}},{{filter:"blur(0px)",rotationX:0,rotationZ:0,y:0,scale:1,opacity:1,ease:"expo.out"}});')
        else:
            self.J.append(f'fin("#{i}",{a},.45,{{filter:"blur(30px)",scale:.9,opacity:0}},{{filter:"blur(0px)",scale:1,opacity:1,ease:"expo.out"}});')
        self.J.append(f'tl.to("#{i}",{{filter:"blur(28px)",scale:1.1,opacity:0,duration:.3,ease:"power2.in"}},{b - .3});')
        self.J.append(f'cue({a - .05},"whoosh-fast.wav",.32);')
        return i

    def close(self):
        self.H.append("</div>")

    # ------------------------------------------------------------- tableau incliné + barres
    def dash(self, a, titre, valeur, bars, hi, hi_lab, unit=""):
        """panneau de verre qui arrive incliné, barres grises, une barre s'allume (cyan → orange)"""
        p = self.id("d"); n = len(bars); mx = max(v for _, v in bars); W, Hh = 900, 1060; bw = int((W - 120) / n * .62); gap = (W - 120 - bw * n) / max(1, n - 1)
        h = [f'<div class="a glass" id="{p}" style="left:90px;top:430px;width:{W}px;height:{Hh}px;border-radius:56px">',
             f'<div class="lab" style="position:absolute;left:60px;top:56px;text-align:left">{titre}</div>',
             f'<div style="position:absolute;left:60px;top:104px;font:900 96px InterD;letter-spacing:-.02em">{valeur}</div>',
             f'<div style="position:absolute;left:60px;right:60px;top:560px;border-top:3px dashed rgba(255,255,255,.28)"></div>']
        for j, (lb, v) in enumerate(bars):
            x = 60 + j * (bw + gap); hh = int(560 * v / mx); bi = f"{p}b{j}"
            col = "#2b2a35" if j != hi else "#2b2a35"
            h.append(f'<div id="{bi}" style="position:absolute;left:{x:.0f}px;bottom:150px;width:{bw}px;height:{hh}px;border-radius:18px;background:{col};transform-origin:50% 100%"></div>')
            h.append(f'<div style="position:absolute;left:{x - 20:.0f}px;width:{bw + 40}px;bottom:70px;text-align:center;font:700 38px InterD;color:{"#f4f2ff" if j == hi else GR}">{lb}</div>')
            if unit:
                h.append(f'<div style="position:absolute;left:{x - 40:.0f}px;width:{bw + 80}px;bottom:{150 + hh + 14}px;text-align:center;font:700 36px InterD;color:{"#fff" if j == hi else GR}">{v:g}{unit}</div>')
            self.J.append(f'fin("#{bi}",{a + .25 + j * .06},.5,{{scaleY:0}},{{scaleY:1,ease:"expo.out"}});')
        x = 60 + hi * (bw + gap); hh = int(560 * bars[hi][1] / mx); g = f"{p}g"
        h.append(f'<div id="{g}" style="position:absolute;left:{x:.0f}px;bottom:150px;width:{bw}px;height:{hh}px;border-radius:18px;background:linear-gradient(0deg,{CY} 0%,#e8fbff 55%,{OR} 100%);box-shadow:0 0 60px rgba(62,232,255,.7),0 -20px 80px rgba(255,90,20,.6);transform-origin:50% 100%"></div>')
        h.append(f'<div class="chip" id="{g}c" style="left:{x + bw / 2:.0f}px;bottom:{150 + hh + (70 if unit else 30)}px;transform:translateX(-50%)">{hi_lab}</div></div>')
        self.H += h
        t = a + 2 * B
        self.J.append(f'fin("#{g}",{t},.55,{{scaleY:0,opacity:.4}},{{scaleY:1,opacity:1,ease:"expo.out"}});cue({t},"sparkle.wav",.35);')
        self.J.append(f'fin("#{g}c",{t + .35},.4,{{opacity:0,y:30,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"back.out(2)"}});cue({t + .35},"pop-bubble.wav",.3);')
        ox = 90 + x + bw / 2
        self.J.append(f'tl.to("#{p}",{{scale:1.28,x:{(540 - ox) * 1.28:.0f},y:120,duration:{3 * B},ease:"power2.inOut"}},{t + .2});')

    # ------------------------------------------------------------- pastille à anneau + compteur
    def _ring(self, w):
        r = 75; L = 2 * (w - 2 * r) + 2 * 3.14159 * r
        path = f"M{r + 10},5 H{w - r + 10} A{r},{r} 0 0 1 {w - r + 10},155 H{r + 10} A{r},{r} 0 0 1 {r + 10},5"
        return path, L

    def pill(self, cx, cy, w, ic, a, val=None, dec=0, pre="", suf="", lab="", t_fill=None, size=66, txt=""):
        """pastille de verre ; l'anneau se dessine pendant que le nombre monte"""
        i = self.id("p"); path, L = self._ring(w); txt = f'{pre}0{suf}' if val is not None else txt
        self.H.append(f'<div class="pillv" id="{i}" style="left:{cx - w / 2}px;top:{cy - 75}px;width:{w}px;font-size:{size}px">'
                      f'<svg class="ring" width="{w + 20}" height="170"><path d="{path}" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="6"/>'
                      f'<path id="{i}r" d="{path}" fill="none" stroke="#f4f2ff" stroke-width="7" stroke-linecap="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}" style="filter:drop-shadow(0 0 10px rgba(255,255,255,.8))"/></svg>'
                      f'<span class="ic">{ICONS[ic]}</span><span id="{i}n">{txt}</span></div>')
        if lab:
            self.H.append(f'<div class="lab a" id="{i}l" style="left:{cx - 250}px;width:500px;top:{cy + 96}px;color:#cfcbe0">{lab}</div>')
            self.J.append(f'fin("#{i}l",{a + .2},.4,{{opacity:0,y:-20,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)"}});')
        self.J.append(f'fin("#{i}",{a},.45,{{opacity:0,scale:.5,filter:"blur(18px)"}},{{opacity:1,scale:1,filter:"blur(0px)",ease:"back.out(1.8)"}});cue({a},"pop-bubble.wav",.32);')
        tf = t_fill or 1.2
        self.J.append(f'tl.to("#{i}r",{{strokeDashoffset:0,duration:{tf},ease:"power2.out"}},{a + .1});')
        if val is not None:
            steps = 18
            def f(x): return f"{pre}{x:.{dec}f}{suf}".replace(".", ",")
            self.J.append(f'tl.set("#{i}n",{{textContent:"{f(0)}"}},0);')
            for k in range(1, steps + 1):
                e = 1 - (1 - k / steps) ** 2.2
                self.J.append(f'tl.set("#{i}n",{{textContent:"{f(val * e if k < steps else val)}"}},{a + .1 + tf * k / steps:.3f});')
            for k in range(4):
                self.J.append(f'cue({a + .12 + k * tf / 5:.2f},"type-click.wav",.16);')
        return i

    def move(self, sel, t, d=.5, **kw):
        props = ",".join(f"{k}:{v}" for k, v in kw.items())
        self.J.append(f'tl.to("{sel}",{{{props},duration:{d},ease:"expo.inOut"}},{t});')

    def bracket(self, t, x0, x1, y, label, sub="", big=True):
        """accolade qui se dessine au-dessus des pastilles et fait monter un total"""
        i = self.id("k"); m = (x0 + x1) / 2
        d = f"M{x0},{y} q0,-50 50,-50 H{m - 40} q40,0 40,-50 q0,50 40,50 H{x1 - 50} q50,0 50,50"
        self.H.append(f'<svg class="a" style="left:0;top:0;overflow:visible" width="1080" height="1920"><path id="{i}" d="{d}" fill="none" stroke="#f4f2ff" stroke-width="6" stroke-linecap="round" stroke-dasharray="1600" stroke-dashoffset="1600" style="filter:drop-shadow(0 0 8px rgba(255,255,255,.6))"/></svg>')
        self.J.append(f'tl.to("#{i}",{{strokeDashoffset:0,duration:.55,ease:"power2.inOut"}},{t});cue({t},"sweep-small.wav",.3);')
        self.H.append(f'<div class="a" id="{i}t" style="left:40px;right:40px;top:{y - 420}px;text-align:center">'
                      + (f'<div class="lab" style="color:#cfcbe0;font-size:40px;margin-bottom:14px">{sub}</div>' if sub else "")
                      + f'<div class="big" style="font-size:{150 if big else 110}px">{label}</div></div>')
        self.J.append(f'fin("#{i}t",{t + .45},.5,{{opacity:0,y:60,filter:"blur(20px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"}});cue({t + .45},"cut_hit_sub.wav",.42);')

    # ------------------------------------------------------------- clip vidéo / photo en carte de verre
    def clip(self, a, b, src, chip="", x=150, y=300, w=780, h=1300, start=0.0, photo=False, pos="50% 50%", zoom=1.0):
        i = self.id("c")
        if photo:
            inner = f'<img src="photos/{src}.jpg" style="object-position:{pos}">'
        else:
            inner = (f'<video id="{i}v" src="clips/{src}.mp4" muted playsinline data-start="{a}" data-duration="{round(b - a, 2)}" '
                     f'data-media-start="{start}" data-track-index="{self.n % 3}" style="object-position:{pos};transform:scale({zoom})"></video>')
        self.H.append(f'<div class="card" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}'
                      f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,0) 30%,rgba(0,0,0,0) 70%,rgba(0,0,0,.45))"></div></div>')
        self.J.append(f'fin("#{i}",{a},.7,{{rotationY:-24,rotationX:10,scale:.86,filter:"blur(22px)"}},{{rotationY:0,rotationX:0,scale:1,filter:"blur(0px)",ease:"expo.out"}});')
        self.J.append(f'kb("#{i} img, #{i} video",{a},{round(b - a, 2)},{{scale:{zoom}}},{{scale:{zoom * 1.08:.3f}}});')
        if chip:
            c = self.id("ch")
            self.H.append(f'<div class="chip" id="{c}" style="left:540px;top:{y + h - 140}px;transform:translateX(-50%)">{chip}</div>')
            self.J.append(f'fin("#{c}",{a + 2 * B},.45,{{opacity:0,y:30,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"back.out(2)"}});cue({a + 2 * B},"pop-bubble.wav",.28);')
        return i

    # ------------------------------------------------------------- tuile icône : dissolution en pixels → icône lumineuse
    def tile(self, a, ic_after, lab, glow=OR):
        t = self.id("t"); s = 320; x0, y0 = 540 - s / 2, 760
        px = []
        import random
        rnd = random.Random(7)
        for gx in range(10):
            for gy in range(10):
                px.append((gx, gy, rnd.random()))
        self.H.append(f'<div class="a" id="{t}g" style="left:{540 - 330}px;top:{y0 + s / 2 - 330}px;width:660px;height:660px;border-radius:50%;background:radial-gradient(circle,{glow}88,{glow}00 68%)"></div>')
        self.H.append(f'<div class="a" id="{t}" style="left:{x0}px;top:{y0}px;width:{s}px;height:{s}px;border-radius:76px;background:linear-gradient(150deg,#26242f,#0d0d12);border:2px solid rgba(255,255,255,.18);box-shadow:0 40px 100px rgba(0,0,0,.7);display:flex;align-items:center;justify-content:center;font:900 190px InterD;color:{OR}">K</div>')
        pix = "".join(f'<i id="{t}p{gx}_{gy}" style="position:absolute;left:{gx * 32}px;top:{gy * 32}px;width:32px;height:32px;background:{rnd.choice([OR, CY, "#fff", "#2a2a33"])};opacity:0"></i>' for gx, gy, _ in px)
        self.H.append(f'<div class="a" style="left:{x0}px;top:{y0}px;width:{s}px;height:{s}px">{pix}</div>')
        self.H.append(f'<div class="a" id="{t}i" style="left:{x0}px;top:{y0}px;width:{s}px;height:{s}px;border-radius:76px;background:linear-gradient(150deg,#2b1712,#120a08);border:2px solid rgba(255,140,90,.5);display:flex;align-items:center;justify-content:center"><div style="width:150px;height:150px">{ICONS[ic_after]}</div></div>')
        self.H.append(f'<div class="a big" id="{t}l" style="left:40px;right:40px;top:{y0 + s + 90}px;font-size:92px">{lab}</div>')
        self.J.append(f'fin("#{t}",{a},.5,{{scale:.6,opacity:0,filter:"blur(16px)"}},{{scale:1,opacity:1,filter:"blur(0px)",ease:"back.out(1.6)"}});')
        tg = a + 2 * B
        for gx, gy, r in px:
            self.J.append(f'tl.set("#{t}p{gx}_{gy}",{{opacity:1}},{tg + r * .25:.3f});tl.set("#{t}p{gx}_{gy}",{{opacity:0}},{tg + .25 + r * .3:.3f});')
        self.J.append(f'tl.set("#{t}",{{opacity:0}},{tg + .2});cue({tg},"shutter.wav",.35);')
        self.J.append(f'fin("#{t}i",{tg + .2},.4,{{scale:.8,opacity:0}},{{scale:1,opacity:1,ease:"back.out(2)"}});')
        self.J.append(f'fin("#{t}g",{tg + .25},.5,{{opacity:0,scale:.5}},{{opacity:1,scale:1,ease:"expo.out"}});cue({tg + .25},"notif-positive.wav",.4);')
        self.J.append(f'tl.to("#{t}g",{{opacity:.55,scale:.92,duration:.5,yoyo:true,repeat:3,ease:"sine.inOut"}},{tg + .8});')
        self.J.append(f'fin("#{t}l",{tg + .45},.45,{{opacity:0,y:40,filter:"blur(16px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"}});')

    # ------------------------------------------------------------- panneau de réglages (lignes + interrupteurs)
    def panel(self, a, titre, rows):
        p = self.id("pa"); top = 560; hh = 160 + len(rows) * 175
        self.H.append(f'<div class="a" id="{p}h" style="left:60px;right:60px;top:{top - 150}px;font:900 84px InterD;letter-spacing:-.02em">{titre}</div>')
        self.J.append(f'fin("#{p}h",{a},.45,{{opacity:0,x:-40,filter:"blur(14px)"}},{{opacity:1,x:0,filter:"blur(0px)",ease:"expo.out"}});')
        self.H.append(f'<div class="a glass" id="{p}" style="left:40px;right:40px;top:{top}px;height:{hh - 60}px;border-radius:56px"></div>')
        self.J.append(f'fin("#{p}",{a},.6,{{opacity:0,y:80,rotationX:30,filter:"blur(20px)"}},{{opacity:1,y:0,rotationX:0,filter:"blur(0px)",ease:"expo.out"}});')
        for j, (ic, txt) in enumerate(rows):
            r = self.id("r"); t = a + B + j * B
            self.H.append(f'<div class="row" id="{r}" style="top:{top + 40 + j * 175}px"><span style="width:62px;height:62px;display:flex">{ICONS[ic]}</span><span class="t">{txt}</span>'
                          f'<span class="tog" id="{r}g"><i id="{r}k"></i></span></div>')
            self.J.append(f'fin("#{r}",{t - .25},.4,{{opacity:0,x:60,filter:"blur(12px)"}},{{opacity:1,x:0,filter:"blur(0px)",ease:"expo.out"}});')
            self.J.append(f'tl.to("#{r}g",{{backgroundColor:"{OR}",boxShadow:"0 0 30px rgba(255,90,20,.7)",duration:.2}},{t});tl.to("#{r}k",{{x:52,backgroundColor:"#ffffff",duration:.25,ease:"back.out(2)"}},{t});cue({t},"click.wav",.35);')

    # ------------------------------------------------------------- bouton + doigt
    def button(self, a, txt, sub=""):
        b = self.id("b"); y = 860
        self.H.append(f'<div class="btn" id="{b}" style="top:{y}px"><div class="sw" id="{b}s"></div>'
                      f'<svg width="44" height="50" viewBox="0 0 22 25"><path d="M2 1.5L20 12.5 2 23.5z" fill="#fff"/></svg><span>{txt}</span></div>')
        if sub:
            self.H.append(f'<div class="lab a" id="{b}u" style="left:60px;right:60px;top:{y + 220}px;color:#cfcbe0;font-size:40px">{sub}</div>')
            self.J.append(f'fin("#{b}u",{a + .3},.45,{{opacity:0,y:20,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)"}});')
        self.H.append(f'<div class="dot" id="{b}d" style="left:700px;top:{y + 300}px"></div>')
        self.J.append(f'fin("#{b}",{a},.55,{{opacity:0,scaleX:.4,filter:"blur(20px)"}},{{opacity:1,scaleX:1,filter:"blur(0px)",ease:"expo.out"}});')
        self.J.append(f'fin("#{b}s",{a + .3},.9,{{x:-300}},{{x:1100,ease:"power2.inOut"}});')
        tp = a + 3 * B
        self.J.append(f'fin("#{b}d",{tp - .45},.45,{{opacity:0,x:120,y:160,scale:1.4}},{{opacity:1,x:-180,y:-210,scale:1,ease:"power3.out"}});')
        self.J.append(f'tl.to("#{b}d",{{scale:.7,duration:.1,yoyo:true,repeat:1}},{tp});tl.to("#{b}",{{scale:.95,duration:.1,yoyo:true,repeat:1}},{tp});cue({tp},"click.wav",.45);')
        self.J.append(f'tl.to("#{b}",{{boxShadow:"0 0 120px rgba(255,90,20,.65)",borderColor:"{OR}",duration:.3}},{tp + .05});')
        self.J.append(f'tl.to("#{b}d",{{opacity:0,duration:.2}},{tp + .3});')

    # ------------------------------------------------------------- logo
    def logo(self, a):
        l = self.id("lg")
        self.H.append(f'<div class="a" id="{l}x" style="left:-200px;right:-200px;top:-300px;height:1200px;background:radial-gradient(ellipse 50% 45% at 50% 0%,rgba(230,225,255,.55),rgba(230,225,255,0) 70%)"></div>')
        self.H.append(f'<div class="a" id="{l}" style="left:0;right:0;top:760px;text-align:center"><div style="font:900 200px InterD;letter-spacing:-.04em;line-height:1">Kadio</div>'
                      f'<div id="{l}c" style="font:700 46px InterD;letter-spacing:.42em;margin-top:18px;color:#d9d5ee">COIFFURE</div>'
                      f'<div id="{l}u" style="font:700 36px InterD;margin-top:70px;color:{GR}">kadiocoiffure.com · Longueuil</div>'
                      f'<div id="{l}p" style="display:inline-block;margin-top:34px;padding:18px 40px;border-radius:40px;border:2px solid rgba(255,255,255,.25);font:700 40px InterD;color:#fff">514 919-5970</div></div>')
        self.J.append(f'fin("#{l}x",{a - .1},1.2,{{opacity:0,scaleY:.4}},{{opacity:1,scaleY:1,ease:"power2.out"}});')
        self.J.append(f'fin("#{l}",{a},.7,{{opacity:0,scale:1.25,filter:"blur(30px)"}},{{opacity:1,scale:1,filter:"blur(0px)",ease:"expo.out"}});cue({a},"cut_hit_sub.wav",.5);cue({a + .05},"sparkle.wav",.3);')
        self.J.append(f'fin("#{l}c",{a + .35},.5,{{opacity:0,letterSpacing:"1em"}},{{opacity:1,letterSpacing:".42em",ease:"expo.out"}});')
        self.J.append(f'fin("#{l}u",{a + 2 * B},.45,{{opacity:0,y:20}},{{opacity:1,y:0}});fin("#{l}p",{a + 2.6 * B},.45,{{opacity:0,y:20}},{{opacity:1,y:0}});cue({a + 2.6 * B},"pop-bubble.wav",.25);')


# ============================================================================ construction d'une vidéo
def build(spec):
    """spec = {"titre", "scenes": [{"k": type, "beats": n, ...}]} → css, body, js, total"""
    v = V(); t = 0.05
    v.H.append('<div id="bg" class="a"></div>')
    v.H.append('<div class="wm" id="wm"><b>Kadio Coiffure</b>@kadiocoiffure</div>')
    for s in spec["scenes"]:
        k = s["k"]; d = s["beats"] * B; a, b = round(t, 2), round(t + d, 2)
        if k == "dash":
            v.scene(a, b, "tilt"); v.dash(a, s["titre"], s["valeur"], s["bars"], s["hi"], s["hi_lab"], s.get("unit", "")); v.close()
        elif k == "clip":
            v.scene(a, b); v.clip(a, b, s["src"], s.get("chip", ""), start=s.get("start", 0), photo=s.get("photo", False), pos=s.get("pos", "50% 50%"), zoom=s.get("zoom", 1.0))
            if s.get("titre"):
                i = v.id("ct"); v.H.append(f'<div class="a big" id="{i}" style="left:40px;right:40px;top:110px;font-size:{s.get("size", 96)}px">{s["titre"]}</div>')
                v.J.append(f'fin("#{i}",{a + .25},.5,{{opacity:0,y:-30,filter:"blur(18px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"}});')
            v.close()
        elif k == "duo":   # deux cartes côte à côte (photos ou clips)
            v.scene(a, b)
            for j, it in enumerate(s["items"]):
                v.clip(a + j * .2, b, it["src"], it.get("chip", ""), x=60 + j * 500, y=520, w=460, h=820, start=it.get("start", 0), photo=it.get("photo", True), pos=it.get("pos", "50% 40%"))
            if s.get("titre"):
                i = v.id("ct"); v.H.append(f'<div class="a big" id="{i}" style="left:40px;right:40px;top:200px;font-size:{s.get("size", 104)}px">{s["titre"]}</div>')
                v.J.append(f'fin("#{i}",{a + .1},.5,{{opacity:0,y:-30,filter:"blur(18px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"}});')
            v.close()
        elif k == "pills":
            # une pastille centrale qui compte, puis elle file à gauche et deux autres arrivent ; accolade → total
            v.scene(a, b); P = s["items"]; ids = []
            cy = 1120
            p0 = P[0]; i0 = v.pill(540, cy - 200, p0.get("w", 420), p0["ic"], a, p0.get("val"), p0.get("dec", 0), p0.get("pre", ""), p0.get("suf", ""), p0.get("lab", ""), size=p0.get("size", 66), txt=p0.get("txt", ""))
            ids.append(i0)
            if len(P) > 1:
                t2 = a + 3 * B; xs = [190, 540, 890] if len(P) == 3 else [300, 780]
                w2 = 300 if len(P) == 3 else 400
                v.move(f"#{i0}", t2, .5, x=xs[0] - 540, y=200, scale=w2 / p0.get("w", 420))
                v.move(f"#{i0}l", t2, .5, x=xs[0] - 540, y=200, scale=.85)
                for j, p in enumerate(P[1:], 1):
                    ids.append(v.pill(xs[j], cy, w2, p["ic"], t2 + .15 * j, p.get("val"), p.get("dec", 0), p.get("pre", ""), p.get("suf", ""), p.get("lab", ""), t_fill=.9, size=p.get("size", 54), txt=p.get("txt", "")))
                if s.get("total"):
                    v.bracket(t2 + 4 * B, xs[0] - 120, xs[-1] + 120, cy - 110, s["total"], s.get("total_sub", ""), s.get("big", True))
            v.close()
        elif k == "tile":
            v.scene(a, b); v.tile(a, s["ic"], s["lab"]); v.close()
        elif k == "panel":
            v.scene(a, b); v.panel(a, s["titre"], s["rows"]); v.close()
        elif k == "button":
            v.scene(a, b); v.button(a, s["txt"], s.get("sub", "")); v.close()
        elif k == "logo":
            v.scene(a, b + 1); v.logo(a); v.close()
            v.J.append(f'tl.to("#wm",{{opacity:0,duration:.3}},{a});')
        elif k == "titre":   # gros titre net qui sort du flou, mot par mot sur les temps
            v.scene(a, b); ws = s["txt"].split(" "); i = v.id("tt")
            v.H.append(f'<div class="a big" style="left:50px;right:50px;top:{s.get("y", 760)}px;font-size:{s.get("size", 140)}px">' + " ".join(
                f'<span id="{i}w{j}" style="display:inline-block;{"color:" + OR if j in s.get("or", []) else ""}">{w}</span>' for j, w in enumerate(ws)) + "</div>")
            for j in range(len(ws)):
                tj = a + .1 + j * s.get("pas", B / 2)
                v.J.append(f'fin("#{i}w{j}",{tj:.2f},.4,{{opacity:0,y:50,filter:"blur(20px)"}},{{opacity:1,y:0,filter:"blur(0px)",ease:"expo.out"}});cue({tj:.2f},"type-click.wav",.22);')
            if s.get("lab"):
                l = v.id("tl"); v.H.append(f'<div class="lab a" id="{l}" style="left:60px;right:60px;top:{s.get("y", 760) - 90}px;color:#cfcbe0;font-size:42px">{s["lab"]}</div>')
                v.J.append(f'fin("#{l}",{a},.4,{{opacity:0,filter:"blur(10px)"}},{{opacity:1,filter:"blur(0px)"}});')
            v.close()
        t += d
    T = round(t + 1, 2)
    return CSS, "".join(v.H), "".join(v.J), T
