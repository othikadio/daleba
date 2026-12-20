"""Films haut de gamme Kadio Coiffure (photos réelles du salon, sans voix).
usage: python3 build.py maison|signature|bienvenue → <film>/index.html (+ vo.json vide, music.json)"""
import json, os, sys, shutil, html
import numpy as np
from PIL import Image

R = os.path.dirname(os.path.abspath(__file__)); F = sys.argv[1]; D = os.path.join(R, F)
e = html.escape
sp = lambda s: " ".join('<span class="w">' + "".join(f'<span class="ch">{e(c)}</span>' for c in w) + '</span>' for w in s.split(" "))

os.makedirs(D, exist_ok=True)
for sub in ("photos", "fonts", "sfx"): shutil.copytree(os.path.join(R, sub), os.path.join(D, sub), dirs_exist_ok=True)
for f in ("gsap.min.js", "hyperframes.json", "package.json"): shutil.copy(os.path.join(R, "..", "prospects-noel", f), D)
g = os.path.join(D, "grain.png")
if not os.path.exists(g):
    rng = np.random.default_rng(7); n = rng.normal(128, 40, (512, 512)).clip(0, 255).astype(np.uint8)
    Image.fromarray(n, "L").save(g)
json.dump([], open(os.path.join(D, "vo.json"), "w"))

CSS = """
@font-face { font-family: Corm; src: url(fonts/cormorant-garamond-latin-300-normal.woff2); font-weight: 300; }
@font-face { font-family: Corm; src: url(fonts/cormorant-garamond-latin-500-normal.woff2); font-weight: 500; }
@font-face { font-family: Corm; src: url(fonts/cormorant-garamond-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: Corm; src: url(fonts/cormorant-garamond-latin-300-italic.woff2); font-weight: 300; font-style: italic; }
@font-face { font-family: Corm; src: url(fonts/cormorant-garamond-latin-500-italic.woff2); font-weight: 500; font-style: italic; }
@font-face { font-family: Outfit; src: url(fonts/outfit-latin-300-normal.woff2); font-weight: 300 500; }
@font-face { font-family: Outfit; src: url(fonts/outfit-latin-700-normal.woff2); font-weight: 600 800; }
@font-face { font-family: Outfit; src: url(fonts/outfit-latin-900-normal.woff2); font-weight: 900; }
@font-face { font-family: Vibes; src: url(fonts/great-vibes-latin-400-normal.woff2); }
@font-face { font-family: Bodoni; src: url(fonts/bodoni-moda-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: Bodoni; src: url(fonts/bodoni-moda-latin-700-normal.woff2); font-weight: 700; }
@font-face { font-family: Bodoni; src: url(fonts/bodoni-moda-latin-400-italic.woff2); font-weight: 400; font-style: italic; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--bg); color: var(--fg); }
.layer { position: absolute; inset: 0; }
.ch { display: inline-block; white-space: pre; } .w { display: inline-block; white-space: nowrap; }
.ph { position: absolute; inset: 0; overflow: hidden; visibility: hidden; }
.ph img { position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; }
#grain { background: url(grain.png); opacity: .07; mix-blend-mode: overlay; pointer-events: none; }
.vig { background: radial-gradient(120% 90% at 50% 50%, transparent 45%, rgba(0,0,0,.75) 100%); pointer-events: none; }
.leak { position: absolute; width: 1600px; height: 1600px; left: -260px; top: 160px; border-radius: 50%; background: radial-gradient(circle, rgba(255,160,70,.75), rgba(255,90,40,.25) 40%, transparent 68%); mix-blend-mode: screen; opacity: 0; pointer-events: none; }
.txt { position: absolute; visibility: hidden; z-index: 30; }
.vig { z-index: 25; } .leak { z-index: 26; } #grain { z-index: 200; }
"""

JS_HEAD = """
const tl = gsap.timeline({ paused: true }); const CUES = [];
const cue = (t, f, g) => CUES.push({ t: +Math.max(0, t).toFixed(3), file: f, gain: g == null ? .5 : g });
function show(sel, t0, t1) { tl.set(sel, { autoAlpha: 0 }, 0); tl.set(sel, { autoAlpha: 1 }, t0); if (t1 != null) tl.set(sel, { autoAlpha: 0 }, t1); }
function fin(sel, t, d, a, b) { tl.fromTo(sel, a, Object.assign({ duration: d, immediateRender: false }, b), t); tl.set(sel, a, 0); }
function kb(sel, t, d, a, b) { tl.fromTo(sel, a, Object.assign({ duration: d, ease: "none", immediateRender: false }, b), t); tl.set(sel, a, 0); }
function grain(T) { let s = 7; for (let k = 0; k * .083 < T; k++) { s = (s * 9301 + 49297) % 233280; const x = s % 512; s = (s * 9301 + 49297) % 233280; tl.set("#grain", { backgroundPosition: x + "px " + (s % 512) + "px" }, k * .083); } }
function leak(t, d) { tl.fromTo(".leak", { opacity: 0, x: -500, scale: .8 }, { opacity: 1, x: 200, scale: 1.1, duration: d * .5, ease: "sine.in", immediateRender: false }, t); tl.to(".leak", { opacity: 0, x: 700, duration: d * .5, ease: "sine.out" }, t + d * .5); }
"""

def page(title, css, body, js, total, music):
    json.dump({"music": music}, open(os.path.join(D, "music.json"), "w"))
    return f"""<!doctype html>
<html lang="fr" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<title>{title}</title><script src="gsap.min.js"></script><style>{CSS}{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{body}
<div id="grain" class="layer"></div>
</div>
<script>{JS_HEAD}
const T = {total};
{js}
grain(T);
window.__cues = CUES; window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>"""

# =====================================================================
# ---------- Personnage « Kadi » (original) ----------
CHAR_CSS = """
#kadi { position: absolute; right: 10px; bottom: -10px; width: 420px; height: 546px; z-index: 40; transform-origin: 50% 100%; }
#kadi svg { width: 100%; height: 100%; overflow: visible; }
.sub { right: 420px !important; left: 40px !important; text-align: left !important; top: 1560px !important; }
"""
CHAR_SVG = """
<div id="kadi"><svg viewBox="0 0 400 520">
 <g id="kbody">
  <path d="M60 520 C60 430 110 395 200 395 C290 395 340 430 340 520 Z" fill="#d9b26f"/>
  <path d="M150 400 Q200 440 250 400" fill="none" stroke="#b8893f" stroke-width="10" stroke-linecap="round"/>
  <text x="200" y="490" text-anchor="middle" font-family="Outfit" font-weight="900" font-size="46" fill="#15120f">K</text>
 </g>
 <g id="karm"><path d="M318 470 C350 430 360 380 352 330" fill="none" stroke="#d9b26f" stroke-width="40" stroke-linecap="round"/>
  <circle cx="352" cy="318" r="26" fill="#7a4a2e"/><rect x="345" y="262" width="15" height="44" rx="7" fill="#7a4a2e"/></g>
 <g id="khead">
  <rect x="178" y="330" width="44" height="70" rx="18" fill="#6e4229"/>
  <g fill="#1d1511">
   <circle cx="200" cy="150" r="128"/><circle cx="96" cy="190" r="70"/><circle cx="304" cy="190" r="70"/>
   <circle cx="120" cy="100" r="66"/><circle cx="280" cy="100" r="66"/><circle cx="200" cy="58" r="66"/>
   <circle cx="88" cy="258" r="46"/><circle cx="312" cy="258" r="46"/>
  </g>
  <g fill="#3a2a20" opacity=".55"><circle cx="150" cy="70" r="10"/><circle cx="260" cy="80" r="8"/><circle cx="96" cy="160" r="9"/><circle cx="310" cy="150" r="10"/><circle cx="210" cy="40" r="7"/><circle cx="70" cy="230" r="7"/><circle cx="330" cy="230" r="8"/></g>
  <circle cx="112" cy="240" r="24" fill="#7a4a2e"/><circle cx="288" cy="240" r="24" fill="#7a4a2e"/>
  <ellipse cx="200" cy="245" rx="92" ry="104" fill="#8a5636"/>
  <path d="M112 190 Q200 150 288 190 L288 175 Q200 132 112 175 Z" fill="#1d1511"/>
  <g id="kbrows" fill="none" stroke="#1d1511" stroke-width="9" stroke-linecap="round"><path d="M140 202 Q160 190 180 200"/><path d="M220 200 Q240 190 260 202"/></g>
  <g id="keyes"><ellipse cx="162" cy="232" rx="17" ry="20" fill="#fff"/><ellipse cx="238" cy="232" rx="17" ry="20" fill="#fff"/>
   <circle cx="165" cy="235" r="10" fill="#1d1511"/><circle cx="241" cy="235" r="10" fill="#1d1511"/><circle cx="169" cy="230" r="3.5" fill="#fff"/><circle cx="245" cy="230" r="3.5" fill="#fff"/></g>
  <g id="klids" fill="#8a5636"><rect x="140" y="208" width="44" height="0" /><rect x="216" y="208" width="44" height="0"/></g>
  <path d="M196 248 Q186 280 200 284 Q212 286 208 270" fill="none" stroke="#5e3520" stroke-width="6" stroke-linecap="round"/>
  <circle cx="140" cy="285" r="15" fill="#c7704f" opacity=".35"/><circle cx="260" cy="285" r="15" fill="#c7704f" opacity=".35"/>
  <path id="ksmile" d="M170 305 Q200 325 230 305" fill="none" stroke="#4a1f14" stroke-width="7" stroke-linecap="round"/>
  <g id="kmouth" transform="translate(200 312)"><ellipse rx="26" ry="20" fill="#3d1410"/><ellipse cy="10" rx="15" ry="8" fill="#d9605a"/><rect x="-18" y="-20" width="36" height="8" rx="3" fill="#fff"/></g>
 </g>
</svg></div>"""
CHAR_JS = """
// Kadi : entrée, bouche, clignements, mouvements
fin("#kadi", .3, .7, { y: 560 }, { y: 0, ease: "back.out(1.4)" }); cue(.3, "pop-long.wav", .2);
tl.set("#kmouth", { scaleY: 0.05, scaleX: .8, transformOrigin: "50% 0%" }, 0); tl.set("#ksmile", { opacity: 1 }, 0);
MOUTH.forEach(function (m) { const v = m[1]; tl.set("#kmouth", { scaleY: v < .12 ? .05 : .25 + v * .9, scaleX: .75 + v * .3 }, m[0]); tl.set("#ksmile", { opacity: v < .12 ? 1 : 0 }, m[0]); });
for (let t = 1.7; t < T; t += 3.1 + ((t * 7) % 1.3)) { tl.to("#klids rect", { attr: { height: 48 }, duration: .07 }, t); tl.to("#klids rect", { attr: { height: 0 }, duration: .09 }, t + .1); }
for (let t = .9; t < T; t += 1.6) tl.to("#khead", { rotate: ((t * 13) % 2 ? 2.5 : -2.5), y: -4, duration: .8, ease: "sine.inOut", transformOrigin: "50% 80%" }, t);
tl.set("#karm", { rotate: 50, transformOrigin: "318px 470px" }, 0);
S.forEach(function (s, i) { if (i === 2 || i === 3 || i === 6) { tl.to("#karm", { rotate: 0, duration: .4, ease: "back.out(2)" }, s[0] + .2); tl.to("#karm", { rotate: 8, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut" }, s[0] + .7); tl.to("#karm", { rotate: 50, duration: .4, ease: "power2.in" }, s[0] + s[1] - .6); } });
S.forEach(function (s, i) { if (i === 0 || i === 1) { tl.to("#kbrows", { y: -10, duration: .2 }, s[0] + .4); tl.to("#kbrows", { y: 0, duration: .3 }, s[0] + 1.6); } });
"""

F2_CSS = """
:root { --bg: #0b0908; --fg: #f4ece0; --gold: #d9b26f; --red: #e5483b; --green: #2fbf71; }
#root { background: radial-gradient(90% 60% at 50% 35%, #1d1612, #0b0908 70%); color: var(--fg); }
.sc { position: absolute; inset: 0; visibility: hidden; }
.ttl { position: absolute; left: 0; right: 0; top: 440px; text-align: center; }
.ttl .pill { display: inline-block; padding: 26px 64px; border-radius: 999px; font: 900 120px/1 Outfit; letter-spacing: -.02em; color: #fff; }
.ttl .m { background: var(--red); } .ttl .v { background: var(--green); }
.ttl .ou { display: block; margin: 30px 0; font: italic 400 90px Bodoni; color: var(--gold); }
.ttl small { display: block; margin-top: 60px; font: 800 38px Outfit; letter-spacing: .3em; color: var(--gold); text-transform: uppercase; }
.dots { position: absolute; left: 0; right: 0; top: 230px; display: flex; justify-content: center; gap: 22px; }
.dots i { width: 26px; height: 26px; border-radius: 50%; border: 4px solid var(--gold); }
.card { position: absolute; left: 110px; right: 110px; top: 380px; height: 760px; perspective: 2000px; }
.card .in { position: absolute; inset: 0; border-radius: 48px; background: #f4ece0; color: #15120f; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; padding: 60px; box-shadow: 0 40px 80px rgba(0,0,0,.5); }
.card .in small { font: 900 40px Outfit; letter-spacing: .3em; color: #b8532a; text-transform: uppercase; }
.card .in b { margin-top: 40px; font: italic 400 94px/1.1 Bodoni; }
.card .in .qm { position: absolute; right: 40px; bottom: 10px; font: 900 260px/1 Outfit; color: rgba(21,18,15,.08); }
.vph { position: absolute; left: 60px; right: 60px; top: 180px; height: 760px; border-radius: 40px; overflow: hidden; }
.vph img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; }
.stamp { position: absolute; left: 0; right: 0; top: 830px; text-align: center; z-index: 5; }
.stamp span { display: inline-block; padding: 18px 70px; border: 12px solid; border-radius: 24px; font: 900 150px/1 Outfit; letter-spacing: .05em; transform: rotate(-8deg); background: rgba(11,9,8,.85); }
.stamp.f span { color: var(--red); border-color: var(--red); } .stamp.t span { color: var(--green); border-color: var(--green); }
.chips { position: absolute; left: 60px; right: 60px; top: 1100px; display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; }
.chip { padding: 18px 34px; border-radius: 999px; border: 3px solid var(--gold); font: 800 42px Outfit; background: rgba(11,9,8,.7); }
.chip.x { border-color: var(--red); color: var(--red); text-decoration: line-through; text-decoration-thickness: 5px; }
.bars { position: absolute; left: 120px; right: 120px; top: 1100px; }
.bar { margin-bottom: 30px; } .bar small { display: block; font: 800 34px Outfit; letter-spacing: .15em; text-transform: uppercase; margin-bottom: 12px; }
.bar i { display: block; height: 34px; border-radius: 17px; background: var(--gold); transform-origin: 0 50%; }
.bar.lo i { background: rgba(244,236,224,.3); }
.spi { position: absolute; left: 140px; top: 300px; width: 800px; height: 900px; overflow: visible; }
.spi path { fill: none; stroke: var(--gold); stroke-width: 22; stroke-linecap: round; }
.spi circle { fill: var(--red); }
.end { position: absolute; left: 70px; right: 70px; top: 380px; text-align: center; }
.end h1 { font: 400 110px/1.05 Bodoni; } .end h1 em { font-style: italic; color: var(--gold); }
.end .tag { margin-top: 70px; font: 900 46px Outfit; letter-spacing: .12em; color: var(--gold); }
.end .br { margin-top: 24px; font: 500 34px Corm; letter-spacing: .5em; text-transform: uppercase; opacity: .8; }
.sub { position: absolute; visibility: hidden; z-index: 30; left: 40px; right: 420px; top: 1560px; text-align: left; }
.sub span { display: inline; padding: 8px 16px; line-height: 1.5; background: rgba(0,0,0,.7); color: #fff; font: 700 38px Outfit; border-radius: 12px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
"""
F2_JS = """
const A = (i) => S[i][0], E = (i) => S[i][0] + S[i][1];
S.forEach(function (s, i) { show("#s" + i, s[0], i === S.length - 1 ? null : s[0] + s[1] + .05); show("#u" + i, s[0] + L, s[0] + s[1] - .05); fin("#u" + i, s[0] + L, .25, { opacity: 0 }, { opacity: 1 }); });
fin("#s0 .m", .2, .5, { scale: 0, rotate: -12 }, { scale: 1, rotate: -3, ease: "back.out(2.5)" }); cue(.2, "pop-hard.wav", .35);
fin("#s0 .ou", .7, .4, { opacity: 0 }, { opacity: 1 });
fin("#s0 .v", 1.0, .5, { scale: 0, rotate: 12 }, { scale: 1, rotate: 3, ease: "back.out(2.5)" }); cue(1.0, "pop-hard.wav", .35);
fin("#s0 small", 1.7, .5, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".3em", ease: "expo.out" });
[1, 3, 5, 7].forEach(function (i, k) {
  fin("#s" + i, A(i), .4, { opacity: 0 }, { opacity: 1 }); cue(A(i), "whoosh-cine.wav", .3);
  fin("#s" + i + " .card .in", A(i) + .1, .7, { rotationY: -90, scale: .8 }, { rotationY: 0, scale: 1, ease: "back.out(1.4)" });
  fin("#s" + i + " .card b .w", A(i) + .6, .4, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .06 });
  document.querySelectorAll("#s" + i + " .dots i").forEach(function (d, j) { tl.set(d, { backgroundColor: j <= k ? "#d9b26f" : "rgba(0,0,0,0)" }, 0); });
  fin("#s" + i + " .dots i:nth-child(" + (k + 1) + ")", A(i) + .3, .4, { scale: 0 }, { scale: 1, ease: "back.out(3)" }); cue(A(i) + .3, "click.wav", .25);
  tl.to("#s" + i + " .card .in", { rotationY: 90, duration: .35, ease: "power2.in" }, E(i) - .35);
});
function stamp(i, t) { fin("#s" + i + " .stamp span", t, .35, { scale: 2.6, opacity: 0 }, { scale: 1, opacity: 1, ease: "power4.in" }); cue(t + .3, "cut_hit_sub.wav", .5);
  tl.fromTo("#root", { x: -12 }, { x: 0, duration: .4, ease: "elastic.out(1,.3)", immediateRender: false }, t + .35); }
[2, 4, 8].forEach(function (i) { fin("#s" + i, A(i), .4, { opacity: 0 }, { opacity: 1 });
  fin("#s" + i + " .vph", A(i), .6, { y: 200, opacity: 0 }, { y: 0, opacity: 1, ease: "power3.out" }); kb("#s" + i + " .vph img", A(i), S[i][1] + .5, { scale: 1.2 }, { scale: 1.03 });
  stamp(i, A(i) + .3);
  document.querySelectorAll("#s" + i + " .chip").forEach(function (c, k) { const t = A(i) + 1.6 + k * Math.max(.5, (S[i][1] - 2.5) / 3); fin(c, t, .4, { scale: 0 }, { scale: 1, ease: "back.out(2.5)" }); cue(t, "pop-bubble.wav", .2); }); });
document.querySelectorAll("#s2 .bar i").forEach(function (b, k) { fin(b, A(2) + 2 + k * 1.2, .9, { scaleX: 0 }, { scaleX: 1, ease: "power3.out" }); cue(A(2) + 2 + k * 1.2, "sweep-small.wav", .25); });
document.querySelectorAll("#s2 .bar small").forEach(function (b, k) { fin(b, A(2) + 1.9 + k * 1.2, .4, { opacity: 0 }, { opacity: 1 }); });
fin("#s6", A(6), .4, { opacity: 0 }, { opacity: 1 }); stamp(6, A(6) + .2);
fin("#s6 .spi path", A(6) + .4, 2, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power1.inOut" }); cue(A(6) + .4, "swoosh-wind.wav", .25);
fin("#s6 .spi circle", A(6) + 2.2, .35, { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, stagger: .15, ease: "back.out(3)" });
tl.to("#s6 .spi circle", { scale: 1.3, duration: .35, yoyo: true, repeat: 5, stagger: .05, transformOrigin: "50% 50%" }, A(6) + 3.4);
document.querySelectorAll("#s6 .chip").forEach(function (c, k) { fin(c, A(6) + S[6][1] * .6 + k * .5, .4, { scale: 0 }, { scale: 1, ease: "back.out(2.5)" }); });
fin("#s9", A(9), .5, { opacity: 0 }, { opacity: 1 });
fin("#s9 h1 .w", A(9) + .3, .6, { opacity: 0, y: 40, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .15, ease: "power3.out" }); cue(A(9) + .3, "bass.wav", .4);
fin("#s9 .tag", E(9) - 3, .5, { opacity: 0, letterSpacing: ".5em" }, { opacity: 1, letterSpacing: ".12em", ease: "expo.out" }); cue(E(9) - 3, "chime.wav", .3);
fin("#s9 .br", E(9) - 2.6, .6, { opacity: 0 }, { opacity: .8 });
"""

if F == "maison":
    T = 21.0
    css = """
:root { --bg: #070605; --fg: #f3e6cf; --gold: #d9b26f; }
.bar { position: absolute; left: 0; right: 0; height: 250px; background: #000; z-index: 20; }
.bar.t { top: 0; } .bar.b { bottom: 0; }
.ph img { filter: contrast(1.1) saturate(1.08) brightness(.92) sepia(.12); }
.tint { background: linear-gradient(180deg, rgba(20,10,0,.25), rgba(0,0,0,0) 40%, rgba(0,0,0,.55)); }
.title { left: 80px; right: 80px; top: 1180px; text-align: center; font: italic 300 118px/1.02 Corm; color: var(--fg); text-shadow: 0 6px 40px rgba(0,0,0,.6); }
.title b { font-weight: 500; color: var(--gold); }
.cap { left: 0; right: 0; bottom: 330px; text-align: center; font: 600 40px Corm; letter-spacing: .55em; color: var(--fg); text-transform: uppercase; text-indent: .55em; }
.cap i { display: block; margin: 0 auto 22px; width: 70px; height: 2px; background: var(--gold); }
.top { left: 0; right: 0; top: 300px; text-align: center; font: 500 26px Corm; letter-spacing: .6em; text-indent: .6em; color: var(--gold); }
.quote { left: 90px; right: 90px; top: 1200px; text-align: center; font: italic 300 92px/1.05 Corm; color: var(--fg); text-shadow: 0 6px 40px rgba(0,0,0,.6); }
#end { background: radial-gradient(70% 45% at 50% 42%, #2a1608 0%, #070605 70%); visibility: hidden; }
.logo { position: absolute; left: 0; right: 0; top: 640px; text-align: center; font: 190px/1 Vibes; color: #ffd9a0;
  text-shadow: 0 0 8px #ffb35c, 0 0 24px #ff9a2e, 0 0 60px #ff7a00, 0 0 110px rgba(255,120,0,.6); }
.logo2 { top: 830px; }
.ring { position: absolute; left: 190px; top: 540px; width: 700px; height: 700px; border-radius: 50%; border: 6px solid #ffd9a0;
  box-shadow: 0 0 14px #ffb35c, 0 0 40px #ff8a1e, inset 0 0 14px #ffb35c, inset 0 0 40px rgba(255,138,30,.6); }
.info { position: absolute; left: 0; right: 0; top: 1340px; text-align: center; color: var(--fg); }
.info .r { width: 120px; height: 2px; background: var(--gold); margin: 0 auto 40px; }
.info p { font: 500 40px/1.5 Corm; letter-spacing: .12em; }
.info .s { margin-top: 26px; font: 600 30px Corm; letter-spacing: .5em; text-indent: .5em; color: var(--gold); text-transform: uppercase; }
"""
    shots = [("neon_a", 0.0, 5.6), ("h_croises", 5.6, 8.3), ("h_zigzag", 8.3, 11.0), ("h_locks", 11.0, 13.7), ("lounge", 13.7, 16.9)]
    body = "".join(f'<div id="p{i}" class="ph"><img src="photos/{n}.jpg"><div class="layer tint"></div></div>' for i, (n, a, b) in enumerate(shots))
    body += f"""
<div class="layer vig"></div><div class="leak"></div>
<div id="t0" class="txt top">KADIO COIFFURE · LONGUEUIL</div>
<div id="t1" class="txt title">{sp("L'art")}<br><b>{sp("de la tresse.")}</b></div>
<div id="c1" class="txt cap"><i></i>Designs en croisé</div>
<div id="c2" class="txt cap"><i></i>Zigzag</div>
<div id="c3" class="txt cap"><i></i>Locks</div>
<div id="t4" class="txt quote">{sp("Un lieu pensé")}<br>{sp("pour vous.")}</div>
<div id="end" class="layer"><div class="ring"></div><div class="logo">{sp("Kadio")}</div><div class="logo logo2">{sp("Coiffure")}</div>
  <div class="info"><div class="r"></div><p>615, Antoinette-Robidoux · Longueuil</p><p>514 919-5970</p><div class="s">kadiocoiffure.com</div></div></div>
<div class="bar t"></div><div class="bar b"></div>"""
    js = """
const S = %s;
S.forEach(function (s, i) { show("#p" + i, s[1], s[2] + .6); });
// fondus enchaînés
S.forEach(function (s, i) { if (i) fin("#p" + i, s[1], .6, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" }); });
// 0 : le néon s'allume dans le noir
const img0 = "#p0 img";
tl.set(img0, { filter: "brightness(0) contrast(1.1) saturate(1.1)" }, 0);
[[.7, .55], [.78, .05], [.9, .8], [.98, .15], [1.12, 1]].forEach(function (k) { tl.set(img0, { filter: "brightness(" + k[1] + ") contrast(1.1) saturate(1.1) sepia(.12)" }, k[0]); });
cue(.68, "neon_flick.wav", .6); cue(1.0, "neon_hum.wav", .25);
kb(img0, 0, 5.6, { scale: 1.18, y: 40 }, { scale: 1.02, y: 0 });
show("#t0", 1.6, 5.2); fin("#t0", 1.6, 1.2, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" });
show("#t1", 2.6, 5.5);
fin("#t1 .ch", 2.6, .9, { opacity: 0, y: 30, filter: "blur(12px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .045, ease: "power3.out" }); cue(2.6, "sparkle.wav", .25);
tl.to("#t1, #t0", { opacity: 0, duration: .5 }, 5.0);
// réalisations : lente montée + légende
[["#p1 img", "#c1"], ["#p2 img", "#c2"], ["#p3 img", "#c3"]].forEach(function (p, i) {
  const s = S[i + 1]; kb(p[0], s[1], s[2] - s[1] + .6, { scale: 1.16, y: 60 }, { scale: 1.04, y: -40 });
  show(p[1], s[1] + .4, s[2] - .1); fin(p[1], s[1] + .4, .9, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power2.out" });
  fin(p[1] + " i", s[1] + .5, .8, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
  leak(s[1] - .35, 1.0); cue(s[1] - .3, "sweep-small.wav", .35);
});
// salon
kb("#p4 img", S[4][1], 3.8, { scale: 1.06, x: 40 }, { scale: 1.16, x: -40 }); leak(S[4][1] - .35, 1.0); cue(S[4][1] - .3, "woosh-air.wav", .3);
show("#t4", S[4][1] + .5, S[4][2]); fin("#t4 .ch", S[4][1] + .5, .8, { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", stagger: .03 });
// fin : enseigne néon
const te = 16.9; show("#end", te, null); fin("#end", te, .6, { opacity: 0 }, { opacity: 1 });
show(".ring, .logo", te + .4, null);
[[.4, .2], [.48, 0], [.6, .9], [.68, .3], [.8, 1]].forEach(function (k) { tl.set(".ring, .logo", { opacity: k[1] }, te + k[0]); });
cue(te + .38, "neon_flick.wav", .6); cue(te + .8, "bass.wav", .35);
fin(".info", te + 1.4, 1, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
fin(".info .r", te + 1.4, 1, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
""" % json.dumps(shots)
    open(os.path.join(D, "index.html"), "w").write(page("Maison Kadio", css, body, js, T, ("m288", 0)))

# =====================================================================
elif F in ("signature", "galerie_barbier"):
    GB = F == "galerie_barbier"
    looks = [("h_nattes", "Nattes", "dès 40 $", "50% 40%"), ("h_zigzag", "Zigzag", "design · dès 60 $", "50% 45%"),
             ("h_twists", "Twists", "dès 55 $", "50% 45%"), ("h_croises", "Croisés", "design · dès 60 $", "50% 40%"),
             ("h_locks", "Locks", "retwist · 150 $", "50% 45%"), ("h_chignon", "Chignon tressé", "nattes · dès 40 $", "50% 40%")]
    if GB: looks = [("b2", "Taper fade", "coupe · 50 $", "55% 40%"), ("b6", "Drop fade", "coupe · 50 $", "50% 40%"),
                    ("b4", "Fade & barbe", "coupe + barbe · 60 $", "55% 45%"), ("b9", "Burst taper", "coupe · 50 $", "50% 45%"),
                    ("b13", "Contour", "contours · 30 $", "45% 40%"), ("b3", "Taper bouclé", "coupe · 50 $", "55% 40%"),
                    ("b12", "Coupe enfant", "club enfant · 11,99 $/mois", "45% 40%")]
    C0, LD = 3.2, 3.3; TE = C0 + LD * len(looks); T = round(TE + 4.2, 2)
    css = """
:root { --bg: #f2ebe0; --fg: #17130f; --ac: #b8532a; }
.pg { position: absolute; inset: 0; background: var(--bg); visibility: hidden; box-shadow: -30px 0 60px rgba(0,0,0,.25); }
.frame { position: absolute; left: 90px; right: 90px; top: 330px; height: 1150px; overflow: hidden; background: #ddd; }
.frame img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: contrast(1.06) saturate(.95); transform-origin: 50% 50%; }
.no { position: absolute; left: 90px; top: 150px; font: 400 44px Bodoni; letter-spacing: .1em; }
.no b { font-weight: 700; }
.brand { position: absolute; right: 90px; top: 162px; font: 500 26px Corm; letter-spacing: .45em; text-transform: uppercase; }
.rule { position: absolute; left: 90px; right: 90px; top: 240px; height: 2px; background: var(--fg); transform-origin: 0 50%; }
.name { position: absolute; left: 90px; right: 90px; top: 1520px; font: italic 400 120px/1 Bodoni; white-space: nowrap; }
.price { position: absolute; left: 90px; top: 1690px; font: 600 40px Corm; letter-spacing: .2em; text-transform: uppercase; color: var(--ac); }
.big { position: absolute; right: 60px; top: 1600px; font: 700 220px/1 Bodoni; color: transparent; -webkit-text-stroke: 2px rgba(23,19,15,.18); }
.pg.alt .frame { left: 170px; right: 50px; } .pg.alt .name { text-align: right; } .pg.alt .price { left: auto; right: 90px; } .pg.alt .big { right: auto; left: 40px; }
#cover { position: absolute; inset: 0; background: var(--fg); color: var(--bg); }
.ct { position: absolute; left: 0; right: 0; top: 620px; text-align: center; }
.ct small { display: block; font: 500 30px Corm; letter-spacing: .6em; text-indent: .6em; text-transform: uppercase; }
.ct h1 { margin-top: 40px; font: 400 168px/.95 Bodoni; letter-spacing: -.01em; }
.ct h1 em { font-style: italic; }
.ct .r { width: 160px; height: 3px; background: var(--ac); margin: 60px auto 40px; }
.ct p { font: italic 300 52px Corm; }
#endp { background: var(--fg); color: var(--bg); }
.et { position: absolute; left: 80px; right: 80px; top: 600px; text-align: center; }
.et h2 { font: italic 400 112px/1.05 Bodoni; }
.et .r { width: 160px; height: 3px; background: var(--ac); margin: 60px auto; }
.et p { font: 500 44px/1.6 Corm; letter-spacing: .08em; }
.et .site { margin-top: 30px; font: 600 34px Corm; letter-spacing: .45em; text-indent: .45em; text-transform: uppercase; color: #e6a07c; }
"""
    pages = ""
    for i, (img, nm, pr, pos) in enumerate(looks):
        pages += f"""<div id="g{i}" class="pg{' alt' if i % 2 else ''}"><div class="no">N° <b>0{i + 1}</b></div><div class="brand">{"Barbier · Kadio" if GB else "Kadio · Hiver 26"}</div><div class="rule"></div>
<div class="frame"><img src="photos/{img}.jpg" style="object-position:{pos}"></div><div class="big">0{i + 1}</div><div class="name">{e(nm)}</div><div class="price">{e(pr)}</div></div>"""
    body = f"""<div id="cover"><div class="ct"><small>Kadio Coiffure présente</small><h1>{sp("La" if not GB else "La")}<br><em>{sp("Galerie" if GB else "Signature")}</em></h1><div class="r"></div><p>{"Barbier · coupes, dégradés, barbes" if GB else "Collection hiver 2026"}</p></div></div>
{pages}
<div id="endp" class="pg"><div class="et"><h2>{sp("Réservez")}<br>{sp("votre coupe." if GB else "votre signature.")}</h2><div class="r"></div>{'<p style="margin-bottom:30px">Club Kadio : coupe + barbe <b style="color:#e6a07c">19,99 $/mois</b></p>' if GB else ''}<p>615, Antoinette-Robidoux · Longueuil</p><p>514 919-5970</p><div class="site">kadiocoiffure.com</div></div></div>"""
    js = """
const C0 = %s, LD = %s, N = %d, TE = %s;
fin(".ct small", .2, .8, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" }); cue(.2, "type-click.wav", .25);
fin(".ct h1 .ch", .6, .7, { opacity: 0, y: 80 }, { opacity: 1, y: 0, stagger: .05, ease: "power4.out" }); cue(.6, "bass.wav", .35);
fin(".ct .r", 1.4, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin(".ct p", 1.6, .7, { opacity: 0 }, { opacity: 1 });
for (let i = 0; i < N; i++) {
  const t = C0 + i * LD, g = "#g" + i, dir = i %% 2 ? -1 : 1;
  show(g, t, null); tl.set(g, { zIndex: 10 + i }, 0);
  fin(g, t, .55, { x: 1080 * dir }, { x: 0, ease: "power3.inOut" }); cue(t, "sweep-small.wav", .4);
  fin(g + " .rule", t + .4, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
  fin(g + " .frame", t + .35, .8, { clipPath: "inset(100%% 0 0 0)" }, { clipPath: "inset(0%% 0 0 0)", ease: "expo.out" }); cue(t + .4, "shutter-vintage.wav", .3);
  kb(g + " img", t + .35, LD + .6, { scale: 1.18 }, { scale: 1.04 });
  fin(g + " .name", t + .65, .7, { opacity: 0, y: 50 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(g + " .price", t + .95, .6, { opacity: 0, x: -30 * dir }, { opacity: 1, x: 0, ease: "power3.out" });
  fin(g + " .big", t + .5, LD, { y: 60 }, { y: -40, ease: "none" });
}
show("#endp", TE, null); tl.set("#endp", { zIndex: 99 }, 0); fin("#endp", TE, .55, { x: 1080 }, { x: 0, ease: "power3.inOut" }); cue(TE, "sweep-small.wav", .4);
fin(".et h2 .ch", TE + .5, .7, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .025, ease: "power4.out" }); cue(TE + .5, "bass.wav", .35);
fin(".et .r", TE + 1.3, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
fin(".et p, .et .site", TE + 1.5, .7, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .2 }); cue(TE + 1.9, "sparkle.wav", .25);
""" % (C0, LD, len(looks), TE)
    open(os.path.join(D, "index.html"), "w").write(page("La Galerie Barbier" if GB else "La Signature", css, body, js, T, ("m1183", 40) if GB else ("m623", 12)))

# =====================================================================
elif F == "bienvenue":
    T = 21.5
    svc = ["Dreads / Locks", "Coupes hommes", "Barbes", "Tresses", "Tissages", "Perruques", "Manucure", "Pédicure"]
    css = """
:root { --bg: #0d0a08; --fg: #fbf1e2; --gold: #e2b46a; }
.ph img { filter: contrast(1.06) saturate(1.1) brightness(.95); }
.shade { background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,0) 30%, rgba(0,0,0,0) 55%, rgba(0,0,0,.75)); }
.side { background: linear-gradient(90deg, rgba(8,5,3,.88) 0%, rgba(8,5,3,.55) 55%, rgba(8,5,3,0) 85%); }
.wel { left: 0; right: 0; top: 1180px; text-align: center; }
.wel .v { font: 200px/1 Vibes; color: var(--gold); text-shadow: 0 4px 30px rgba(0,0,0,.6); }
.wel .s { margin-top: 10px; font: 500 40px Corm; letter-spacing: .5em; text-indent: .5em; text-transform: uppercase; color: var(--fg); }
.svc { left: 90px; top: 520px; }
.svc h3 { font: 600 30px Corm; letter-spacing: .5em; text-transform: uppercase; color: var(--gold); margin-bottom: 40px; }
.svc li { list-style: none; display: flex; align-items: center; gap: 26px; font: italic 500 78px/1.18 Corm; color: var(--fg); }
.svc li i { width: 14px; height: 14px; border-radius: 50%; background: var(--gold); flex: none; }
.big { left: 70px; right: 70px; top: 1300px; text-align: center; font: italic 300 104px/1.05 Corm; color: var(--fg); text-shadow: 0 6px 40px rgba(0,0,0,.7); }
.big b { font-weight: 500; color: var(--gold); }
#end { background: #0d0a08; visibility: hidden; }
#end img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: blur(26px) brightness(.4) saturate(1.2); transform: scale(1.15); }
.ec { position: absolute; left: 70px; right: 70px; top: 620px; text-align: center; color: var(--fg); }
.ec .v { font: 150px/1 Vibes; color: var(--gold); }
.ec .r { width: 140px; height: 2px; background: var(--gold); margin: 50px auto; }
.ec p { font: 500 46px/1.55 Corm; letter-spacing: .06em; }
.ec .site { margin-top: 30px; font: 600 32px Corm; letter-spacing: .45em; text-indent: .45em; color: var(--gold); text-transform: uppercase; }
"""
    shots = [("porte", 0.0, 4.0), ("neon_wide", 4.0, 10.0), ("neon_b", 10.0, 13.0), ("lounge", 13.0, 15.8), ("h_nattes", 15.8, 17.0), ("h_twists", 17.0, 18.2)]
    body = "".join(f'<div id="p{i}" class="ph"><img src="photos/{n}.jpg"><div class="layer shade"></div>{"<div class=\"layer side\"></div>" if n == "neon_wide" else ""}</div>' for i, (n, a, b) in enumerate(shots))
    body += f"""
<div class="layer vig"></div><div class="leak"></div>
<div id="t0" class="txt wel"><div class="v">{sp("Bienvenue")}</div><div class="s">chez Kadio Coiffure</div></div>
<div id="t1" class="txt svc"><h3>Nos services</h3><ul>{"".join(f"<li><i></i>{e(s)}</li>" for s in svc)}</ul></div>
<div id="t2" class="txt big">{sp("Une ambiance")}<br><b>{sp("unique.")}</b></div>
<div id="t3" class="txt big">{sp("Installez-vous.")}</div>
<div id="t4" class="txt big"><b>{sp("Repartez sublimé.")}</b></div>
<div id="end" class="layer"><img src="photos/neon_a.jpg"><div class="ec"><div class="v">{sp("Kadio Coiffure")}</div><div class="r"></div>
<p>615, Antoinette-Robidoux<br>Longueuil</p><p>514 919-5970</p><div class="site">kadiocoiffure.com</div></div></div>"""
    js = """
const S = %s;
S.forEach(function (s, i) { show("#p" + i, s[1], s[2] + .5); if (i) { tl.set("#p" + i, { zIndex: i }, 0); fin("#p" + i, s[1], .5, { xPercent: 100 }, { xPercent: 0, ease: "power3.inOut" }); cue(s[1] - .1, i %% 2 ? "woosh-air.wav" : "sweep-small.wav", .3); } });
cue(.25, "doorbell.wav", .45);
kb("#p0 img", 0, 4.5, { scale: 1.02 }, { scale: 1.2 });
show("#t0", .6, 3.9); fin("#t0 .v .ch", .6, .9, { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", stagger: .05, ease: "power2.out" });
fin("#t0 .s", 1.5, .8, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".5em", ease: "expo.out" });
kb("#p1 img", 4.0, 6.5, { scale: 1.12, xPercent: 4 }, { scale: 1.12, xPercent: -4 });
show("#t1", 4.4, 9.9); fin("#t1 h3", 4.4, .6, { opacity: 0, x: -30 }, { opacity: 1, x: 0 });
document.querySelectorAll("#t1 li").forEach(function (li, k) { const t = 4.8 + k * .5; fin(li, t, .5, { opacity: 0, x: -40 }, { opacity: 1, x: 0, ease: "power3.out" }); cue(t, "type-click.wav", .18); });
kb("#p2 img", 10.0, 3.5, { scale: 1.25 }, { scale: 1.1 });
[[10.25, .3], [10.32, 1], [10.42, .5], [10.5, 1]].forEach(function (k) { tl.set("#p2 img", { opacity: k[1] }, k[0]); }); cue(10.2, "neon_buzz.wav", .25);
show("#t2", 10.6, 12.9); fin("#t2 .ch", 10.6, .8, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .03, ease: "power3.out" });
kb("#p3 img", 13.0, 3.3, { scale: 1.05, y: -30 }, { scale: 1.15, y: 30 });
show("#t3", 13.4, 15.7); fin("#t3 .ch", 13.4, .8, { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", stagger: .035 });
kb("#p4 img", 15.8, 1.7, { scale: 1.2 }, { scale: 1.08 }); kb("#p5 img", 17.0, 1.7, { scale: 1.2 }, { scale: 1.08 });
show("#t4", 16.0, 18.2); fin("#t4 .ch", 16.0, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .025 }); cue(16.0, "sparkle.wav", .25);
const te = 18.2; show("#end", te, null); tl.set("#end", { zIndex: 50 }, 0); fin("#end", te, .7, { opacity: 0 }, { opacity: 1 }); leak(te - .4, 1.2);
fin(".ec .v .ch", te + .4, .9, { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", stagger: .04 }); cue(te + .4, "chime.wav", .35);
fin(".ec .r", te + 1.2, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin(".ec p, .ec .site", te + 1.4, .7, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .2 });
""" % json.dumps(shots)
    open(os.path.join(D, "index.html"), "w").write(page("Bienvenue chez Kadio", css, body, js, T, ("m169", 0)))
# =====================================================================
# Barrel twist : photos bt1..bt5 ; centre de la tête (fraction de l'image) pour la mise au point
BT = {"bt1": (.40, .50), "bt2": (.48, .52), "bt3": (.60, .50), "bt4": (.55, .55), "bt5": (.42, .42),
      "b1": (.55, .45), "b2": (.55, .42), "b3": (.55, .45), "b4": (.55, .45), "b5": (.58, .48), "b6": (.5, .42),
      "b7": (.5, .42), "b8": (.5, .42), "b9": (.5, .45), "b13": (.5, .45), "b14": (.55, .45), "b10": (.45, .42), "b11": (.6, .45), "b12": (.5, .45)}
def dims(name):
    w, h = Image.open(os.path.join(R, "photos", name + ".jpg")).size; sc = max(1080 / w, 1920 / h); return w * sc, h * sc
FOCUS_CSS = """
.fx { position: absolute; inset: 0; transform-origin: 50% 50%; }
.fx img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.fx .bg { filter: blur(18px) brightness(.32) saturate(.55); transform: scale(1.08); }
.fx .fg { filter: contrast(1.1) saturate(1.05) brightness(1.02); }
"""
def focus(i, name, rx=46, ry=30, extra=""):
    cx, cy = BT[name]
    # coordonnées dans le cadre 1080x1920 (photo 3:4 en cover → décalage horizontal de 180 px ; bt5 9:16 → pas de décalage)
    dw, dh = dims(name); fx = cx * dw - (dw - 1080) / 2; fy = cy * dh - (dh - 1920) / 2
    m = f"radial-gradient(ellipse {rx}% {ry}% at {fx / 10.8:.1f}% {fy / 19.2:.1f}%, #000 55%, transparent 100%)"
    return (f'<div id="p{i}" class="ph"><div class="fx"><img class="bg" src="photos/{name}.jpg">'
            f'<img class="fg" src="photos/{name}.jpg" style="-webkit-mask-image:{m};mask-image:{m}"></div>{extra}</div>')

if F in ("barrel", "film_barbier"):
    T = 21.0
    FB = F == "film_barbier"
    css = FOCUS_CSS + """
:root { --bg: #070605; --fg: #f3e6cf; --gold: #d9b26f; }
.bar { position: absolute; left: 0; right: 0; height: 230px; background: #000; z-index: 20; }
.bar.t { top: 0; } .bar.b { bottom: 0; }
.open { left: 0; right: 0; top: 760px; text-align: center; }
.open small { display: block; font: 500 30px Corm; letter-spacing: .6em; text-indent: .6em; color: var(--gold); text-transform: uppercase; }
.open h1 { margin-top: 30px; font: 400 150px/.95 Bodoni; color: var(--fg); letter-spacing: .02em; }
.open h1 em { display: block; font-style: italic; color: var(--gold); }
.word { left: 0; right: 0; top: 1420px; text-align: center; font: italic 300 124px/1 Corm; color: var(--fg); text-shadow: 0 6px 40px rgba(0,0,0,.8); }
.word.sm { font-size: 84px; line-height: 1.05; }
.word b { font-weight: 500; color: var(--gold); }
#end { background: radial-gradient(70% 45% at 50% 42%, #2a1608 0%, #070605 70%); visibility: hidden; }
.logo { position: absolute; left: 0; right: 0; top: 600px; text-align: center; font: 190px/1 Vibes; color: #ffd9a0;
  text-shadow: 0 0 8px #ffb35c, 0 0 24px #ff9a2e, 0 0 60px #ff7a00, 0 0 110px rgba(255,120,0,.6); }
.logo2 { top: 790px; }
.ring { position: absolute; left: 190px; top: 500px; width: 700px; height: 700px; border-radius: 50%; border: 6px solid #ffd9a0;
  box-shadow: 0 0 14px #ffb35c, 0 0 40px #ff8a1e, inset 0 0 14px #ffb35c, inset 0 0 40px rgba(255,138,30,.6); }
.info { position: absolute; left: 0; right: 0; top: 1290px; text-align: center; color: var(--fg); }
.info h4 { font: italic 400 62px Bodoni; color: var(--gold); margin-bottom: 34px; }
.info p { font: 500 40px/1.5 Corm; letter-spacing: .12em; }
.info .s { margin-top: 22px; font: 600 30px Corm; letter-spacing: .5em; text-indent: .5em; color: var(--gold); text-transform: uppercase; }
"""
    shots = [("bt2", 2.2, 6.4, ""), ("bt1", 6.4, 9.2, "Volume."), ("bt4", 9.2, 12.0, "Relief."), ("bt3", 12.0, 14.8, "Caractère."), ("bt5", 14.8, 17.4, "Chaque tête,|une signature.")]
    if FB: shots = [("b7", 2.2, 6.4, ""), ("b4", 6.4, 9.2, "Précision."), ("b2", 9.2, 12.0, "Dégradé."), ("b14", 12.0, 14.8, "Contour."), ("b5", 14.8, 17.4, "Votre style,|notre signature.")]
    T1, T2, CTA = ("Le", "Barbier", "Réservez votre coupe.") if FB else ("Barrel", "Twist", "Réservez votre barrel twist.")
    body = "".join(focus(i, n) for i, (n, a, b, w) in enumerate(shots))
    words = "".join(f'<div id="w{i}" class="txt word{" sm" if "|" in w else ""}">' + "<br>".join(sp(x) for x in w.split("|")) + "</div>" for i, (n, a, b, w) in enumerate(shots) if w)
    body += f"""
<div class="layer vig"></div><div class="leak"></div>
<div id="t0" class="txt open"><small>Kadio Coiffure présente</small><h1>{sp(T1)}<em>{sp(T2)}</em></h1></div>
{words}
<div id="end" class="layer"><div class="ring"></div><div class="logo">{sp("Kadio")}</div><div class="logo logo2">{sp("Coiffure")}</div>
  <div class="info"><h4>{CTA}</h4><p>615, Antoinette-Robidoux · Longueuil</p><p>514 919-5970</p><div class="s">kadiocoiffure.com</div></div></div>
<div class="bar t"></div><div class="bar b"></div>"""
    js = """
const S = %s;
// ouverture : titre sur noir
show("#t0", .3, 2.9); fin("#t0 small", .3, 1, { opacity: 0, letterSpacing: "1.3em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" });
fin("#t0 h1 .ch", .8, .9, { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .06, ease: "power3.out" }); cue(.8, "bass.wav", .4);
tl.to("#t0", { opacity: 0, y: -30, duration: .6 }, 2.2);
S.forEach(function (s, i) {
  show("#p" + i, s[1], s[2] + .6); if (i) fin("#p" + i, s[1], .6, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" });
  const d = s[2] - s[1] + .6;
  kb("#p" + i + " .fx", s[1], d, { scale: i %% 2 ? 1.18 : 1.05, x: i %% 2 ? 30 : -30 }, { scale: i %% 2 ? 1.05 : 1.18, x: i %% 2 ? -30 : 30 });
  fin("#p" + i + " .fg", s[1], 1.2, { filter: "blur(14px) contrast(1.1) brightness(.6)" }, { filter: "blur(0px) contrast(1.1) saturate(1.05) brightness(1.02)", ease: "power2.out" });
  leak(s[1] - .35, 1.0); cue(s[1] - .3, i ? "sweep-small.wav" : "woosh-air.wav", .35);
  if (s[3]) { show("#w" + i, s[1] + .5, s[2] - .05); fin("#w" + i + " .ch", s[1] + .5, .8, { opacity: 0, y: 24, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .035, ease: "power3.out" }); }
});
const te = 17.4; show("#end", te, null); fin("#end", te, .6, { opacity: 0 }, { opacity: 1 });
show(".ring, .logo", te + .4, null);
[[.4, .2], [.48, 0], [.6, .9], [.68, .3], [.8, 1]].forEach(function (k) { tl.set(".ring, .logo", { opacity: k[1] }, te + k[0]); });
cue(te + .38, "neon_flick.wav", .6); cue(te + .8, "bass.wav", .35);
fin(".info", te + 1.3, 1, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
""" % json.dumps(shots)
    open(os.path.join(D, "index.html"), "w").write(page("Le Barbier" if FB else "Barrel Twist", css, body, js, T, ("m288", 30) if FB else ("m1000", 4)))

elif F in ("anatomie", "anat_barbier"):
    AB = F == "anat_barbier"
    # (photo, point x, point y, titre, sous-titre)
    det = [("bt1", .42, .44, "Raies nettes", "des séparations tracées à la règle"),
           ("bt2", .47, .52, "Torsades en relief", "un volume qui tient"),
           ("bt1", .22, .25, "Chignon twisté", "la touche finale"),
           ("bt4", .66, .655, "Contour au rasoir", "une ligne parfaite"),
           ("bt3", .56, .62, "Dégradé net", "une transition douce")]
    if AB: det = [("b2", .75, .33, "Taper net", "une transition invisible"),
                  ("b13", .45, .34, "Ligne au rasoir", "un contour au millimètre"),
                  ("b8", .52, .47, "Burst fade", "le dégradé autour de l'oreille"),
                  ("b4", .66, .66, "Barbe sculptée", "des lignes franches"),
                  ("b6", .60, .24, "Texture", "le dessus travaillé")]
    SUJ, BRAND = ("dégradé", "Barbier · Kadio") if AB else ("barrel twist", "Barrel twist · Kadio")
    C0, LD = 3.2, 3.2; TE = C0 + LD * len(det); T = round(TE + 4.0, 2)
    css = FOCUS_CSS + """
:root { --bg: #f2ebe0; --fg: #17130f; --ac: #b8532a; --gold: #c99a52; }
.pg { position: absolute; inset: 0; background: var(--bg); visibility: hidden; }
.frame { position: absolute; left: 70px; right: 70px; top: 300px; height: 1180px; overflow: hidden; border-radius: 4px; }
.frame .ph { visibility: visible; }
.loupe { position: absolute; width: 440px; height: 440px; border-radius: 50%; overflow: hidden; border: 5px solid var(--bg); box-shadow: 0 0 0 3px var(--gold), 0 30px 60px rgba(0,0,0,.45); z-index: 5; }
.loupe img { position: absolute; transform-origin: 0 0; filter: contrast(1.12) saturate(1.05); }
.dot { position: absolute; width: 30px; height: 30px; margin: -15px 0 0 -15px; border-radius: 50%; border: 4px solid #fff; box-shadow: 0 0 0 3px var(--gold), 0 0 30px rgba(255,255,255,.8); z-index: 6; }
.lead { position: absolute; height: 3px; background: #fff; transform-origin: 0 50%; z-index: 4; box-shadow: 0 0 0 1px rgba(0,0,0,.15); }
.no { position: absolute; left: 70px; top: 140px; font: 400 40px Bodoni; letter-spacing: .1em; } .no b { font-weight: 700; }
.brand { position: absolute; right: 70px; top: 152px; font: 500 26px Corm; letter-spacing: .45em; text-transform: uppercase; }
.rule { position: absolute; left: 70px; right: 70px; top: 228px; height: 2px; background: var(--fg); transform-origin: 0 50%; }
.dt { position: absolute; left: 70px; right: 70px; top: 1530px; }
.dt h2 { font: italic 400 104px/1 Bodoni; white-space: nowrap; }
.dt p { margin-top: 22px; font: 600 36px Corm; letter-spacing: .22em; text-transform: uppercase; color: var(--ac); }
#cover, #endp { background: var(--fg); color: var(--bg); }
.ct { position: absolute; left: 0; right: 0; top: 600px; text-align: center; }
.ct small { display: block; font: 500 30px Corm; letter-spacing: .6em; text-indent: .6em; text-transform: uppercase; }
.ct h1 { margin-top: 40px; font: 400 128px/1 Bodoni; }
.ct h1 em { font-style: italic; color: #e6b07c; }
.ct .r { width: 160px; height: 3px; background: var(--ac); margin: 60px auto 40px; }
.ct p { font: italic 300 50px Corm; }
"""
    pages = ""
    for i, (img, px, py, h, s) in enumerate(det):
        W, H = Image.open(os.path.join(R, "photos", img + ".jpg")).size
        # cadre 940x1180 placé à (70,300) ; la photo y est en cover → on calcule la position du point dans la page
        fw, fh = 940, 1180; sc = max(fw / W, fh / H); dw, dh = W * sc, H * sc; ox, oy = 70 + (fw - dw) / 2, 300 + (fh - dh) / 2
        X, Y = ox + px * dw, oy + py * dh
        lx = 560 if X < 540 else 80; ly = 1020 if Y < 900 else 330
        m = 2.4; RR = 220
        lpx, lpy = lx + RR, ly + RR
        ang = __import__("math").degrees(__import__("math").atan2(lpy - Y, lpx - X)); ln = ((lpx - X) ** 2 + (lpy - Y) ** 2) ** .5 - RR
        inner = f'<img src="photos/{img}.jpg" style="width:{dw * m:.0f}px;height:{dh * m:.0f}px;left:{RR - (X - ox) * m:.0f}px;top:{RR - (Y - oy) * m:.0f}px">'
        pages += f"""<div id="g{i}" class="pg"><div class="no">Détail <b>0{i + 1}</b></div><div class="brand">{BRAND}</div><div class="rule"></div>
<div class="frame">{focus(f"f{i}", img, 60, 44)}</div>
<div class="lead" style="left:{X:.0f}px;top:{Y:.0f}px;width:{ln:.0f}px;transform:rotate({ang:.1f}deg)"></div>
<div class="dot" style="left:{X:.0f}px;top:{Y:.0f}px"></div>
<div class="loupe" style="left:{lx}px;top:{ly}px">{inner}</div>
<div class="dt"><h2>{e(h)}</h2><p>{e(s)}</p></div></div>"""
    body = f"""<div id="cover" class="layer"><div class="ct"><small>Kadio Coiffure</small><h1>{sp("Anatomie")}<br>{sp("d'un" if not AB else "d'un")} <em>{sp(SUJ)}</em></h1><div class="r"></div><p>Le détail fait la différence.</p></div></div>
{pages}
<div id="endp" class="pg"><div class="ct" style="top:640px"><small>Votre tour</small><h1 style="font-size:112px">{sp("Réservez votre")}<br><em>{sp("coupe." if AB else "barrel twist.")}</em></h1><div class="r"></div>
{'<p style="font-style:normal;font-weight:600;font-size:40px;line-height:1.6;letter-spacing:.06em">Coupe 50 $ · Coupe + barbe 60 $ · Contours 30 $</p><p style="margin:18px 0 30px;font-size:42px">Club Kadio : coupe + barbe <b style="color:#e6b07c">19,99 $/mois</b></p>' if AB else ''}
<p style="font-style:normal;font-weight:500;font-size:44px;line-height:1.6">615, Antoinette-Robidoux · Longueuil<br>514 919-5970</p><p style="margin-top:24px;font:600 32px Corm;letter-spacing:.45em;color:#e6b07c">KADIOCOIFFURE.COM</p></div></div>"""
    js = """
const C0 = %s, LD = %s, N = %d, TE = %s;
fin(".ct small", .2, .8, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" });
fin("#cover h1 .ch", .5, .7, { opacity: 0, y: 70 }, { opacity: 1, y: 0, stagger: .035, ease: "power4.out" }); cue(.5, "bass.wav", .35);
fin("#cover .r", 1.4, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#cover p", 1.6, .7, { opacity: 0 }, { opacity: 1 });
for (let i = 0; i < N; i++) {
  const t = C0 + i * LD, g = "#g" + i;
  show(g, t, null); tl.set(g, { zIndex: 10 + i }, 0);
  fin(g, t, .55, { yPercent: 100 }, { yPercent: 0, ease: "power3.inOut" }); cue(t, "sweep-small.wav", .4);
  fin(g + " .rule", t + .4, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
  kb(g + " .fx", t + .3, LD + .6, { scale: 1.12 }, { scale: 1.0 });
  fin(g + " .dot", t + .8, .4, { scale: 0 }, { scale: 1, ease: "back.out(3)" }); cue(t + .8, "click.wav", .3);
  fin(g + " .lead", t + 1.0, .4, { scaleX: 0 }, { scaleX: 1, ease: "power2.out" });
  fin(g + " .loupe", t + 1.2, .55, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(1.8)" }); cue(t + 1.2, "shutter-vintage.wav", .3);
  kb(g + " .loupe img", t + 1.2, LD, { scale: 1.0 }, { scale: 1.08 });
  fin(g + " .dt h2", t + .6, .7, { opacity: 0, y: 40 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(g + " .dt p", t + .9, .6, { opacity: 0, x: -30 }, { opacity: 1, x: 0, ease: "power3.out" });
}
show("#endp", TE, null); tl.set("#endp", { zIndex: 99 }, 0); fin("#endp", TE, .55, { yPercent: 100 }, { yPercent: 0, ease: "power3.inOut" }); cue(TE, "sweep-small.wav", .4);
fin("#endp h1 .ch", TE + .5, .7, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .025, ease: "power4.out" }); cue(TE + .5, "bass.wav", .35);
fin("#endp .r", TE + 1.2, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#endp p", TE + 1.4, .7, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .2 }); cue(TE + 1.6, "sparkle.wav", .25);
""" % (C0, LD, len(det), TE)
    body = body.replace('class="click.wav"', '')
    open(os.path.join(D, "index.html"), "w").write(page("Anatomie d'un dégradé" if AB else "Anatomie Barrel Twist", css, body, js, T, ("m657", 20) if AB else ("m1183", 8)))

elif F == "rythme":
    BEAT = 60 / 124
    seq = ["bt2", "bt4", "bt1", "bt3", "bt5", "bt2", "bt4", "bt3", "bt1", "bt5"]
    labels = {"bt2": "Face", "bt4": "Profil droit", "bt1": "Dessus", "bt3": "Profil gauche", "bt5": "Version courte"}
    C0 = 2.6; cut = BEAT * 2; TE = round(C0 + cut * len(seq), 2); T = round(TE + 4.2, 2)
    css = FOCUS_CSS + """
:root { --bg: #050505; --fg: #ffffff; --gold: #e2b46a; }
.huge { position: absolute; left: -40px; right: -40px; text-align: center; font: 700 236px/.85 Bodoni; color: transparent; -webkit-text-stroke: 3px rgba(226,180,106,.85); letter-spacing: -.02em; z-index: 22; pointer-events: none; }
.huge.a { top: 260px; } .huge.b { top: 1360px; font-style: italic; font-weight: 400; }
.lab { position: absolute; left: 0; right: 0; bottom: 200px; text-align: center; font: 600 34px Corm; letter-spacing: .6em; text-indent: .6em; text-transform: uppercase; color: #fff; z-index: 23; visibility: hidden; }
.cnt { position: absolute; right: 60px; top: 90px; font: 700 34px Bodoni; color: var(--gold); z-index: 23; }
.cnt i { font-style: normal; color: #fff; }
#flash { background: #fff; opacity: 0; z-index: 40; pointer-events: none; }
#end { background: #050505; visibility: hidden; z-index: 50; }
.et { position: absolute; left: 60px; right: 60px; top: 560px; text-align: center; }
.et h1 { font: 700 190px/.9 Bodoni; color: #fff; } .et h1 em { display: block; font-weight: 400; color: var(--gold); }
.et .r { width: 160px; height: 3px; background: var(--gold); margin: 60px auto; }
.et p { font: 500 46px/1.55 Corm; color: #fff; letter-spacing: .06em; }
.et .s { margin-top: 24px; font: 600 32px Corm; letter-spacing: .45em; text-indent: .45em; color: var(--gold); }
"""
    body = "".join(focus(i, n, 50, 34) for i, n in enumerate(seq))
    body += "".join(f'<div id="l{i}" class="lab">{e(labels[n])}</div>' for i, n in enumerate(seq))
    body += f"""<div class="layer vig"></div>
<div id="hug" class="txt" style="inset:0"><div class="huge a">{sp("BARREL")}</div><div class="huge b">{sp("twist")}</div></div>
<div class="cnt txt" id="cnt"><i>0</i><span>1</span> / 10</div>
<div id="flash" class="layer"></div>
<div id="end" class="layer"><div class="et"><h1>{sp("BARREL")}<em>{sp("twist")}</em></h1><div class="r"></div><p>Kadio Coiffure<br>615, Antoinette-Robidoux · Longueuil<br>514 919-5970</p><div class="s">KADIOCOIFFURE.COM</div></div></div>"""
    js = """
const C0 = %s, CUT = %s, N = %d, TE = %s, B = %s;
// intro : lettres géantes sur noir puis photo
show("#hug", .2, TE); fin("#hug .huge.a .ch", .2, .5, { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, stagger: .06, ease: "power4.out" }); cue(.2, "bass.wav", .5);
fin("#hug .huge.b .ch", .9, .5, { opacity: 0, y: 80 }, { opacity: 1, y: 0, stagger: .06, ease: "power4.out" }); cue(.9, "whoosh-cine.wav", .4);
show("#cnt", C0, TE);
for (let i = 0; i < N; i++) {
  const t = C0 + i * CUT;
  show("#p" + i, t, t + CUT); show("#l" + i, t + .05, t + CUT);
  kb("#p" + i + " .fx", t, CUT, { scale: 1.22, rotate: i %% 2 ? -2 : 2 }, { scale: 1.06, rotate: 0 });
  fin("#l" + i, t + .05, .35, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" });
  tl.fromTo("#flash", { opacity: .85 }, { opacity: 0, duration: .22, ease: "power2.out", immediateRender: false }, t);
  tl.set("#cnt span", { textContent: String(i + 1) }, t);
  cue(t, i %% 2 ? "shutter.wav" : "shutter-vintage.wav", .35);
}
tl.set("#flash", { opacity: 0 }, 0);
tl.to("#hug .huge.a", { x: -80, duration: TE, ease: "none" }, 0); tl.to("#hug .huge.b", { x: 80, duration: TE, ease: "none" }, 0);
show("#end", TE, null); fin("#end", TE, .4, { opacity: 0 }, { opacity: 1 }); cue(TE, "bass.wav", .5);
fin("#end h1 .ch", TE + .1, .6, { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, stagger: .05, ease: "power4.out" });
fin("#end .r", TE + .9, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#end p, #end .s", TE + 1.1, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .2 });
""" % (C0, cut, len(seq), TE, BEAT)
    open(os.path.join(D, "index.html"), "w").write(page("Barrel Twist 360", css, body, js, T, ("m623", 15.5)))
elif F in ("comparateur", "quiz"):
    import math
    END_INFO = ('<p class="px">Coupe 50 $ · Coupe + barbe 60 $ · Contours 30 $</p>'
                '<p class="club">Club Kadio : coupe + barbe <b>19,99 $/mois</b></p>'
                '<p class="ad">615, Antoinette-Robidoux · Longueuil<br>514 919-5970</p><p class="site">KADIOCOIFFURE.COM</p>')
    BASE = FOCUS_CSS + """
:root { --bg: #f2ebe0; --fg: #17130f; --ac: #b8532a; --gold: #c99a52; }
.pg { position: absolute; inset: 0; background: var(--bg); visibility: hidden; }
.frame { position: absolute; left: 70px; right: 70px; top: 300px; height: 1180px; overflow: hidden; border-radius: 4px; }
.frame .ph { visibility: visible; }
.no { position: absolute; left: 70px; top: 140px; font: 400 40px Bodoni; letter-spacing: .1em; } .no b { font-weight: 700; }
.brand { position: absolute; right: 70px; top: 152px; font: 500 26px Corm; letter-spacing: .45em; text-transform: uppercase; }
.rule { position: absolute; left: 70px; right: 70px; top: 228px; height: 2px; background: var(--fg); transform-origin: 0 50%; }
#cover, #endp { background: var(--fg); color: var(--bg); }
.ct { position: absolute; left: 60px; right: 60px; top: 560px; text-align: center; }
.ct small { display: block; font: 500 30px Corm; letter-spacing: .6em; text-indent: .6em; text-transform: uppercase; }
.ct h1 { margin-top: 40px; font: 400 112px/1.05 Bodoni; }
.ct h1 em { font-style: italic; color: #e6b07c; }
.ct .r { width: 160px; height: 3px; background: var(--ac); margin: 56px auto 40px; }
.ct p { font: italic 300 48px Corm; }
.ct .px { font: 600 40px/1.6 Corm; font-style: normal; letter-spacing: .05em; }
.ct .club { margin: 14px 0 34px; font: 500 42px Corm; font-style: normal; } .ct .club b { color: #e6b07c; }
.ct .ad { font: 500 44px/1.55 Corm; font-style: normal; }
.ct .site { margin-top: 22px; font: 600 32px Corm; font-style: normal; letter-spacing: .45em; color: #e6b07c; }
"""
    def frame_pt(img, px, py):
        W, H = Image.open(os.path.join(R, "photos", img + ".jpg")).size
        fw, fh = 940, 1180; sc = max(fw / W, fh / H); dw, dh = W * sc, H * sc; ox, oy = 70 + (fw - dw) / 2, 300 + (fh - dh) / 2
        return ox + px * dw, oy + py * dh

    if F == "comparateur":
        cmp = [("b2", "Taper fade", "Court seulement aux tempes et à la nuque.", "Discret, propre, passe partout.",
                [(.18, .32), (.35, .30), (.55, .30), (.75, .36), (.92, .50)]),
               ("b6", "Drop fade", "La ligne plonge derrière l'oreille.", "Un arc moderne, plein de style.",
                [(.25, .37), (.45, .38), (.62, .42), (.72, .55), (.78, .70)]),
               ("b8", "Burst fade", "En demi-cercle autour de l'oreille.", "Parfait avec des boucles.",
                [(.08, .55), (.15, .38), (.32, .30), (.48, .30), (.62, .40)]),
               ("b4", "High fade", "Le dégradé monte haut sur les côtés.", "Contraste maximal, look affirmé.",
                [(.05, .33), (.25, .28), (.45, .26), (.62, .27), (.72, .32)])]
        C0, LD = 3.4, 3.8; TE = C0 + LD * len(cmp); T = round(TE + 5.0, 2)
        css = BASE + """
.ln { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 5; overflow: visible; }
.ln path { fill: none; stroke: #f3c77a; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 0 10px rgba(255,190,90,.9)); }
.tag { position: absolute; z-index: 6; padding: 12px 26px; border-radius: 999px; background: #f3c77a; color: #17130f; font: 700 30px Corm; letter-spacing: .12em; text-transform: uppercase; white-space: nowrap; }
.dt { position: absolute; left: 70px; right: 70px; top: 1520px; }
.dt h2 { font: italic 400 108px/1 Bodoni; white-space: nowrap; }
.dt p { margin-top: 20px; font: 500 40px/1.3 Corm; }
.dt p i { display: block; margin-top: 8px; font: 600 32px Corm; font-style: normal; letter-spacing: .2em; text-transform: uppercase; color: var(--ac); }
"""
        pages = ""
        for i, (img, nm, d1, d2, pts) in enumerate(cmp):
            P = [frame_pt(img, x, y) for x, y in pts]
            dpath = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in P)
            tx, ty = P[0]; tx = min(max(tx - 40, 90), 640); ty = max(ty - 110, 320)
            pages += f"""<div id="g{i}" class="pg"><div class="no">Le comparateur <b>0{i + 1}</b>/04</div><div class="brand">Barbier · Kadio</div><div class="rule"></div>
<div class="frame">{focus(f"f{i}", img, 62, 46)}</div>
<svg class="ln" viewBox="0 0 1080 1920"><path d="{dpath}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>
<div class="tag" style="left:{tx:.0f}px;top:{ty:.0f}px">Le dégradé commence ici</div>
<div class="dt"><h2>{e(nm)}</h2><p>{e(d1)}<i>{e(d2)}</i></p></div></div>"""
        body = f"""<div id="cover" class="layer"><div class="ct" style="top:620px"><small>Le comparateur Kadio</small><h1 style="font-size:100px">{sp("Taper, drop,")}<br>{sp("burst ou")} <em>{sp("high fade ?")}</em></h1><div class="r"></div><p>Trouvez votre dégradé.</p></div></div>
{pages}
<div id="endp" class="pg"><div class="ct" style="top:500px"><small>Pas sûr ?</small><h1 style="font-size:96px">{sp("On vous conseille")}<br><em>{sp("au fauteuil.")}</em></h1><div class="r"></div>{END_INFO}</div></div>"""
        js = """
const C0 = %s, LD = %s, N = %d, TE = %s;
fin("#cover small", .2, .8, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" });
fin("#cover h1 .ch", .5, .7, { opacity: 0, y: 70 }, { opacity: 1, y: 0, stagger: .03, ease: "power4.out" }); cue(.5, "bass.wav", .35);
fin("#cover .r", 1.5, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#cover p", 1.7, .7, { opacity: 0 }, { opacity: 1 });
for (let i = 0; i < N; i++) {
  const t = C0 + i * LD, g = "#g" + i;
  show(g, t, null); tl.set(g, { zIndex: 10 + i }, 0);
  fin(g, t, .55, { xPercent: 100 }, { xPercent: 0, ease: "power3.inOut" }); cue(t, "sweep-small.wav", .4);
  fin(g + " .rule", t + .4, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
  kb(g + " .fx", t + .3, LD + .6, { scale: 1.1 }, { scale: 1.0 });
  fin(g + " .ln path", t + .9, 1.1, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power2.inOut" }); cue(t + .9, "swoosh-wind.wav", .25);
  fin(g + " .tag", t + 1.7, .45, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2.5)" }); cue(t + 1.7, "click.wav", .3);
  fin(g + " .dt h2", t + .6, .7, { opacity: 0, y: 40 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(g + " .dt p", t + 1.0, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power3.out" });
}
show("#endp", TE, null); tl.set("#endp", { zIndex: 99 }, 0); fin("#endp", TE, .55, { xPercent: 100 }, { xPercent: 0, ease: "power3.inOut" }); cue(TE, "sweep-small.wav", .4);
fin("#endp h1 .ch", TE + .5, .7, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .025, ease: "power4.out" }); cue(TE + .5, "bass.wav", .35);
fin("#endp .r", TE + 1.2, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#endp p", TE + 1.4, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .18 }); cue(TE + 1.6, "sparkle.wav", .25);
""" % (C0, LD, len(cmp), TE)
        open(os.path.join(D, "index.html"), "w").write(page("Le Comparateur", css, body, js, T, ("m1000", 40)))
    else:
        qs = [("Tu veux un look discret et propre ?", "b2", "Le taper fade", "coupe · 50 $"),
              ("Tu as des boucles à mettre en valeur ?", "b8", "Le burst fade", "coupe · 50 $"),
              ("Tu portes la barbe ?", "b4", "Le fade & barbe", "coupe + barbe · 60 $"),
              ("Tu veux du caractère, du contraste ?", "b6", "Le drop fade", "coupe · 50 $")]
        C0, QD, RD = 2.8, 2.0, 2.6; TE = round(C0 + (QD + RD) * len(qs), 2); T = round(TE + 5.0, 2)
        css = BASE + """
.qp { position: absolute; inset: 0; background: radial-gradient(80% 50% at 50% 40%, #2a2018, #17130f 70%); color: #f2ebe0; visibility: hidden; }
.qn { position: absolute; left: 0; right: 0; top: 380px; text-align: center; font: 600 30px Corm; letter-spacing: .5em; text-indent: .5em; color: #e6b07c; text-transform: uppercase; }
.qt { position: absolute; left: 80px; right: 80px; top: 560px; text-align: center; font: italic 400 104px/1.08 Bodoni; }
.btns { position: absolute; left: 0; right: 0; top: 1180px; display: flex; justify-content: center; gap: 50px; }
.btn { width: 340px; padding: 34px 0; border-radius: 999px; border: 3px solid #e6b07c; text-align: center; font: 700 52px Corm; letter-spacing: .25em; text-indent: .25em; color: #f2ebe0; }
.btn.yes { position: relative; }
.ripple { position: absolute; left: 50%; top: 50%; width: 120px; height: 120px; margin: -60px 0 0 -60px; border-radius: 50%; border: 6px solid #fff; opacity: 0; }
.ans { position: absolute; left: 70px; right: 70px; top: 1520px; }
.ans small { display: block; font: 600 30px Corm; letter-spacing: .4em; text-transform: uppercase; color: var(--ac); }
.ans h2 { margin-top: 14px; font: italic 400 112px/1 Bodoni; white-space: nowrap; }
.ans p { margin-top: 18px; font: 600 40px Corm; letter-spacing: .15em; text-transform: uppercase; }
"""
        pages = ""
        for i, (q, img, nm, pr) in enumerate(qs):
            pages += f"""<div id="q{i}" class="qp"><div class="qn">Question {i + 1} / {len(qs)}</div><div class="qt">{sp(q)}</div>
<div class="btns"><div class="btn yes">OUI<div class="ripple"></div></div><div class="btn non">NON</div></div></div>
<div id="r{i}" class="pg"><div class="no">Réponse <b>0{i + 1}</b></div><div class="brand">Barbier · Kadio</div><div class="rule"></div>
<div class="frame">{focus(f"f{i}", img, 62, 46)}</div><div class="ans"><small>Ton dégradé</small><h2>{e(nm)}</h2><p>{e(pr)}</p></div></div>"""
        body = f"""<div id="cover" class="layer"><div class="ct" style="top:600px"><small>Le quiz Kadio</small><h1>{sp("Quel dégradé")}<br>{sp("est fait")} <em>{sp("pour toi ?")}</em></h1><div class="r"></div><p>Réponds dans ta tête…</p></div></div>
{pages}
<div id="endp" class="pg"><div class="ct" style="top:460px"><small>Et toi ?</small><h1 style="font-size:100px">{sp("C'est lequel ?")}<br><em>{sp("Dis-le en commentaire.")}</em></h1><div class="r"></div>{END_INFO}</div></div>"""
        js = """
const C0 = %s, QD = %s, RD = %s, N = %d, TE = %s;
fin("#cover small", .2, .8, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" });
fin("#cover h1 .ch", .5, .7, { opacity: 0, y: 70 }, { opacity: 1, y: 0, stagger: .03, ease: "power4.out" }); cue(.5, "bass.wav", .35);
fin("#cover .r", 1.4, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#cover p", 1.6, .6, { opacity: 0 }, { opacity: 1 });
for (let i = 0; i < N; i++) {
  const t = C0 + i * (QD + RD), q = "#q" + i, r = "#r" + i;
  show(q, t, t + QD + .6); tl.set(q, { zIndex: 10 + 2 * i }, 0);
  fin(q, t, .45, { opacity: 0, scale: 1.08 }, { opacity: 1, scale: 1, ease: "power3.out" }); cue(t, "whoosh-cine.wav", .35);
  fin(q + " .qn", t + .2, .5, { opacity: 0, y: -20 }, { opacity: 1, y: 0 });
  fin(q + " .qt .ch", t + .25, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .012, ease: "power3.out" });
  fin(q + " .btn", t + .7, .45, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .1, ease: "back.out(2)" }); cue(t + .7, "pop-bubble.wav", .25);
  const tap = t + QD - .55;
  tl.fromTo(q + " .ripple", { opacity: .9, scale: .3 }, { opacity: 0, scale: 3, duration: .5, ease: "power2.out", immediateRender: false }, tap); tl.set(q + " .ripple", { opacity: 0 }, 0);
  tl.set(q + " .btn.yes", { backgroundColor: "rgba(0,0,0,0)", color: "#f2ebe0" }, 0); tl.set(q + " .btn.yes", { backgroundColor: "#e6b07c", color: "#17130f" }, tap);
  tl.fromTo(q + " .btn.yes", { scale: .9 }, { scale: 1, duration: .3, ease: "back.out(3)", immediateRender: false }, tap); cue(tap, "click.wav", .45);
  show(r, t + QD, t + QD + RD + .6); tl.set(r, { zIndex: 11 + 2 * i }, 0);
  fin(r, t + QD, .5, { yPercent: 100 }, { yPercent: 0, ease: "power3.inOut" }); cue(t + QD, "sweep-small.wav", .4);
  fin(r + " .rule", t + QD + .35, .5, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
  kb(r + " .fx", t + QD + .3, RD + .5, { scale: 1.12 }, { scale: 1.0 });
  fin(r + " .ans small", t + QD + .45, .5, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".4em", ease: "expo.out" });
  fin(r + " .ans h2", t + QD + .6, .6, { opacity: 0, y: 40 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(t + QD + .6, "sparkle.wav", .25);
  fin(r + " .ans p", t + QD + .9, .5, { opacity: 0, x: -30 }, { opacity: 1, x: 0, ease: "power3.out" });
}
show("#endp", TE, null); tl.set("#endp", { zIndex: 99 }, 0); fin("#endp", TE, .55, { yPercent: 100 }, { yPercent: 0, ease: "power3.inOut" }); cue(TE, "sweep-small.wav", .4);
fin("#endp h1 .ch", TE + .5, .7, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .02, ease: "power4.out" }); cue(TE + .5, "bass.wav", .35);
fin("#endp .r", TE + 1.2, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#endp p", TE + 1.4, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .18 }); cue(TE + 1.6, "notif-positive.wav", .3);
""" % (C0, QD, RD, len(qs), TE)
        open(os.path.join(D, "index.html"), "w").write(page("Le Quiz Barbier", css, body, js, T, ("m623", 40)))
elif F == "avis":
    # avis Google réels (texte exact, extraits), prénom + initiale
    AV = [("On se sent à la maison, accueil toujours chaleureux.", "Mélanie", "Dreadlocks", "h_locks", "50% 45%"),
          ("Salon de coiffure professionnel et chic.", "Paoline W.", "", "neon_a", "50% 30%"),
          ("Service au top, accueil chaleureux… Très professionnel, Kadio il sait bien ce qu'il fait.", "Kattiana C.", "", "b5", "60% 40%"),
          ("Excellent travail avec les cheveux de mon fils, merci beaucoup.", "Dino et Laurie T.", "", "b12", "45% 40%"),
          ("Le service est vraiment impeccable et les prix sont super abordables.", "Marianne C.", "Tresses", "h_nattes", "50% 40%"),
          ("Kadio coiffure c'est l'excellence et le professionnalisme.", "Aliyou H.", "", "h_croises", "50% 40%")]
    C0, LD = 3.2, 4.0; TE = C0 + LD * len(AV); T = round(TE + 4.8, 2)
    css = """
:root { --bg: #f2ebe0; --fg: #17130f; --ac: #b8532a; --gold: #c99a52; }
.pg { position: absolute; inset: 0; background: var(--bg); visibility: hidden; }
.frame { position: absolute; left: 70px; right: 70px; top: 250px; height: 860px; overflow: hidden; border-radius: 4px; }
.frame img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; filter: contrast(1.06) saturate(1.04); }
.frame:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, transparent 60%, rgba(23,19,15,.35)); }
.no { position: absolute; left: 70px; top: 130px; font: 400 38px Bodoni; letter-spacing: .1em; } .no b { font-weight: 700; }
.brand { position: absolute; right: 70px; top: 142px; font: 500 26px Corm; letter-spacing: .45em; text-transform: uppercase; }
.rule { position: absolute; left: 70px; right: 70px; top: 210px; height: 2px; background: var(--fg); transform-origin: 0 50%; }
.qm { position: absolute; left: 50px; top: 1020px; font: 700 300px/1 Bodoni; color: var(--gold); z-index: 3; }
.qt { position: absolute; left: 90px; right: 90px; top: 1200px; font-family: Bodoni; font-style: italic; font-weight: 400; line-height: 1.12; }
.stars { position: absolute; left: 90px; top: 1690px; display: flex; gap: 14px; }
.stars i { width: 54px; height: 54px; background: var(--gold); clip-path: polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%); }
.who { position: absolute; left: 90px; top: 1770px; font: 600 36px Corm; letter-spacing: .18em; text-transform: uppercase; }
.who span { color: var(--ac); }
#cover, #endp { background: var(--fg); color: var(--bg); }
.ct { position: absolute; left: 60px; right: 60px; top: 600px; text-align: center; }
.ct small { display: block; font: 500 30px Corm; letter-spacing: .6em; text-indent: .6em; text-transform: uppercase; }
.ct h1 { margin-top: 40px; font: 400 120px/1.02 Bodoni; }
.ct h1 em { font-style: italic; color: #e6b07c; }
.ct .r { width: 160px; height: 3px; background: var(--ac); margin: 56px auto 40px; }
.ct p { font: italic 300 48px Corm; }
.ct .ad { font: 500 44px/1.55 Corm; font-style: normal; }
.ct .site { margin-top: 22px; font: 600 32px Corm; font-style: normal; letter-spacing: .45em; color: #e6b07c; }
.bigstars { display: flex; justify-content: center; gap: 18px; margin: 10px 0 30px; }
.bigstars i { width: 70px; height: 70px; background: #e6b07c; clip-path: polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%); }
"""
    pages = ""
    for i, (q, who, svc, img, pos) in enumerate(AV):
        fs = 96 if len(q) < 45 else 80 if len(q) < 75 else 66
        pages += f"""<div id="g{i}" class="pg"><div class="no">Avis <b>0{i + 1}</b></div><div class="brand">Avis Google · Kadio</div><div class="rule"></div>
<div class="frame"><img src="photos/{img}.jpg" style="object-position:{pos}"></div><div class="qm">“</div>
<div class="qt" style="font-size:{fs}px">{sp(q)}</div>
<div class="stars">{"<i></i>" * 5}</div><div class="who">{e(who)}{f" · <span>{e(svc)}</span>" if svc else ""}</div></div>"""
    body = f"""<div id="cover" class="layer"><div class="ct"><small>Avis Google</small><h1>{sp("Ce que disent")}<br><em>{sp("nos clients.")}</em></h1><div class="r"></div><div class="bigstars">{"<i></i>" * 5}</div></div></div>
{pages}
<div id="endp" class="pg"><div class="ct" style="top:560px"><small>Kadio Coiffure</small><h1 style="font-size:104px">{sp("À votre tour")}<br><em>{sp("de vous sentir chez vous.")}</em></h1><div class="r"></div>
<p class="ad">615, Antoinette-Robidoux · Longueuil<br>514 919-5970</p><p class="site">KADIOCOIFFURE.COM</p></div></div>"""
    js = """
const C0 = %s, LD = %s, N = %d, TE = %s;
fin("#cover small", .2, .8, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".6em", ease: "expo.out" });
fin("#cover h1 .ch", .5, .7, { opacity: 0, y: 70 }, { opacity: 1, y: 0, stagger: .03, ease: "power4.out" }); cue(.5, "bass.wav", .35);
fin("#cover .r", 1.4, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
fin("#cover .bigstars i", 1.7, .4, { scale: 0, rotate: -90 }, { scale: 1, rotate: 0, stagger: .12, ease: "back.out(2.5)" }); cue(1.7, "sparkle.wav", .3);
for (let i = 0; i < N; i++) {
  const t = C0 + i * LD, g = "#g" + i;
  show(g, t, null); tl.set(g, { zIndex: 10 + i }, 0);
  fin(g, t, .55, { yPercent: 100 }, { yPercent: 0, ease: "power3.inOut" }); cue(t, "sweep-small.wav", .4);
  fin(g + " .rule", t + .4, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
  kb(g + " .frame img", t + .3, LD + .6, { scale: 1.14 }, { scale: 1.02 });
  fin(g + " .qm", t + .5, .5, { opacity: 0, y: 40 }, { opacity: 1, y: 0, ease: "back.out(2)" });
  fin(g + " .qt .w", t + .6, .5, { opacity: 0, y: 24, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .06, ease: "power3.out" });
  fin(g + " .stars i", t + 1.5, .35, { scale: 0, rotate: -90 }, { scale: 1, rotate: 0, stagger: .09, ease: "back.out(2.5)" }); cue(t + 1.5, "sparkle.wav", .25);
  fin(g + " .who", t + 1.9, .5, { opacity: 0, x: -30 }, { opacity: 1, x: 0, ease: "power3.out" });
}
show("#endp", TE, null); tl.set("#endp", { zIndex: 99 }, 0); fin("#endp", TE, .55, { yPercent: 100 }, { yPercent: 0, ease: "power3.inOut" }); cue(TE, "sweep-small.wav", .4);
fin("#endp h1 .ch", TE + .5, .7, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .02, ease: "power4.out" }); cue(TE + .5, "bass.wav", .35);
fin("#endp .r", TE + 1.3, .7, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" }); fin("#endp p", TE + 1.5, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .2 }); cue(TE + 1.7, "chime.wav", .3);
""" % (C0, LD, len(AV), TE)
    open(os.path.join(D, "index.html"), "w").write(page("Avis clients Kadio", css, body, js, T, ("m657", 60)))
elif F in ("ligne", "mosaique", "mosaique2"):
    PAL = ["#ff6b57", "#19b3a6", "#f4b43c", "#7a5cff", "#8fcb3e"]
    FOC = {"l1": (.80, .35), "l2": (.30, .26), "l3": (.34, .38), "l4": (.73, .50), "l5": (.45, .41),
           "b2": (.55, .40), "b4": (.55, .45), "b6": (.55, .42), "b8": (.45, .45), "b3": (.5, .4), "b9": (.5, .45)}
    M2 = F == "mosaique2"
    BASE = """
:root { --bg: #f6f1ea; --ink: #15120f; }
#root { background: var(--bg); color: var(--ink); }
.ink { font-family: Outfit; }
#endp { position: absolute; inset: 0; background: var(--ink); color: #f6f1ea; visibility: hidden; z-index: 90; }
.et { position: absolute; left: 70px; right: 70px; top: 420px; text-align: center; }
.et small { display: block; font: 900 30px Outfit; letter-spacing: .5em; text-indent: .5em; text-transform: uppercase; color: #f4b43c; }
.et h1 { margin-top: 30px; font: 900 128px/.95 Outfit; letter-spacing: -.02em; }
.et h1 em { font-style: normal; color: #ff6b57; }
.chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 18px; margin: 60px 0 50px; }
.chip { padding: 18px 34px; border-radius: 999px; font: 800 40px Outfit; color: #15120f; }
.et p { font: 500 42px/1.5 Outfit; }
.et .site { margin-top: 20px; font: 900 34px Outfit; letter-spacing: .3em; color: #19b3a6; }
"""
    CHIPS = [("Coupe 50 $", PAL[2]), ("Coupe + barbe 60 $", PAL[0]), ("Contours 30 $", PAL[1]), ("Club Kadio 19,99 $/mois", PAL[3])]
    END = f"""<div id="endp"><div class="et"><small>Kadio Coiffure · Barbier</small><h1>{sp("Ta ligne,")}<br><em>{sp("notre signature.")}</em></h1>
<div class="chips">{"".join(f'<span class="chip" style="background:{c}">{e(t)}</span>' for t, c in CHIPS)}</div>
<p>615, Antoinette-Robidoux · Longueuil<br>514 919-5970</p><p class="site">KADIOCOIFFURE.COM</p></div></div>"""
    END_JS = """
show("#endp", TE, null); fin("#endp", TE, .6, { clipPath: "circle(0% at 50% 50%)" }, { clipPath: "circle(150% at 50% 50%)", ease: "power3.inOut" }); cue(TE, "whoosh-cine.wav", .4);
fin("#endp small", TE + .4, .6, { opacity: 0, letterSpacing: "1.2em" }, { opacity: 1, letterSpacing: ".5em", ease: "expo.out" });
fin("#endp h1 .ch", TE + .5, .5, { opacity: 0, y: 80, rotate: 8 }, { opacity: 1, y: 0, rotate: 0, stagger: .025, ease: "back.out(2)" }); cue(TE + .5, "bass.wav", .4);
fin("#endp .chip", TE + 1.3, .45, { scale: 0, rotate: -10 }, { scale: 1, rotate: 0, stagger: .14, ease: "back.out(2.5)" });
for (let k = 0; k < 4; k++) cue(TE + 1.3 + k * .14, "pop-bubble.wav", .25);
fin("#endp p", TE + 2.0, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .15 }); cue(TE + 2.2, "notif-positive.wav", .3);
"""
    def fpos(img, fw, fh, fx0, fy0):
        W, H = Image.open(os.path.join(R, "photos", img + ".jpg")).size
        sc = max(fw / W, fh / H); dw, dh = W * sc, H * sc; ox, oy = fx0 + (fw - dw) / 2, fy0 + (fh - dh) / 2
        cx, cy = FOC[img]; return ox + cx * dw, oy + cy * dh

    if F == "ligne":
        SL = [("l1", "Net."), ("l2", "Précis."), ("l3", "Tracé."), ("l4", "Sculpté."), ("l5", "Signé.")]
        C0, LD = 2.8, 2.6; TE = round(C0 + LD * len(SL), 2); T = round(TE + 4.6, 2)
        css = BASE + """
.cbg { position: absolute; inset: 0; visibility: hidden; }
.card { position: absolute; left: 70px; top: 260px; width: 940px; height: 1150px; border-radius: 48px; overflow: hidden; box-shadow: 0 40px 80px rgba(0,0,0,.25); }
.card img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; }
.card .bw { filter: grayscale(1) contrast(1.1) brightness(1.05); }
.card .col { filter: saturate(1.15) contrast(1.05); }
.ring { position: absolute; width: 300px; height: 300px; margin: -150px 0 0 -150px; z-index: 5; overflow: visible; }
.ring circle { fill: none; stroke: #fff; stroke-width: 10; stroke-linecap: round; filter: drop-shadow(0 0 14px rgba(255,255,255,.9)); }
.word { position: absolute; left: 70px; right: 70px; top: 1460px; font: 900 210px/1 Outfit; letter-spacing: -.04em; color: #fff; white-space: nowrap; }
.num { position: absolute; right: 80px; top: 150px; font: 900 60px Outfit; color: rgba(255,255,255,.9); }
.lab { position: absolute; left: 80px; top: 160px; font: 800 34px Outfit; letter-spacing: .35em; color: rgba(255,255,255,.95); text-transform: uppercase; }
.dot { position: absolute; border-radius: 50%; background: rgba(255,255,255,.25); }
#intro { position: absolute; inset: 0; }
#intro h1 { position: absolute; left: 70px; right: 70px; top: 640px; font: 900 190px/.92 Outfit; letter-spacing: -.04em; }
#intro h1 em { font-style: normal; color: #ff6b57; }
#intro small { position: absolute; left: 76px; top: 560px; font: 800 32px Outfit; letter-spacing: .45em; text-transform: uppercase; color: #19b3a6; }
#intro svg { position: absolute; left: 70px; top: 1140px; width: 940px; height: 260px; overflow: visible; }
#intro path { fill: none; stroke: #15120f; stroke-width: 14; stroke-linecap: round; stroke-linejoin: round; }
"""
        slides = ""
        for i, (img, w) in enumerate(SL):
            X, Y = fpos(img, 940, 1150, 0, 0)
            slides += f"""<div id="s{i}" class="cbg" style="background:{PAL[i]}"><i class="dot" style="width:520px;height:520px;left:{-180 + i * 90}px;top:{1300 - i * 120}px"></i><i class="dot" style="width:260px;height:260px;left:{760 - i * 40}px;top:{90 + i * 30}px"></i>
<div class="lab">La ligne Kadio</div><div class="num">0{i + 1}</div>
<div class="card"><img class="bw" src="photos/{img}.jpg" style="object-position:{FOC[img][0] * 100:.0f}% {FOC[img][1] * 100:.0f}%"><img class="col" src="photos/{img}.jpg" style="object-position:{FOC[img][0] * 100:.0f}% {FOC[img][1] * 100:.0f}%">
<svg class="ring" viewBox="0 0 300 300" style="left:{X:.0f}px;top:{Y:.0f}px"><circle cx="150" cy="150" r="120" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>
<div class="word">{sp(w)}</div></div>"""
        body = f"""<div id="intro"><small>Barbier · Kadio</small><h1>{sp("La ligne")}<br><em>{sp("Kadio.")}</em></h1>
<svg viewBox="0 0 940 260"><path d="M10 40 L330 40 L330 150 L620 150 L620 230 L930 230" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>
{slides}{END}"""
        js = """
const C0 = %s, LD = %s, N = %d, TE = %s;
fin("#intro small", .2, .6, { opacity: 0, x: -40 }, { opacity: 1, x: 0, ease: "expo.out" });
fin("#intro h1 .ch", .35, .5, { opacity: 0, y: 120, rotate: 10 }, { opacity: 1, y: 0, rotate: 0, stagger: .04, ease: "back.out(2)" }); cue(.35, "bass.wav", .4);
fin("#intro path", 1.2, 1.1, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power2.inOut" }); cue(1.2, "swoosh-wind.wav", .3);
for (let i = 0; i < N; i++) {
  const t = C0 + i * LD, s = "#s" + i;
  show(s, t, null); tl.set(s, { zIndex: 10 + i }, 0);
  fin(s, t, .5, { clipPath: "inset(0%% 0%% 100%% 0%%)" }, { clipPath: "inset(0%% 0%% 0%% 0%%)", ease: "power4.inOut" }); cue(t, i %% 2 ? "whoosh-fast.wav" : "woosh-air.wav", .4);
  fin(s + " .card", t + .15, .7, { y: 400, rotate: i %% 2 ? 6 : -6, scale: .85 }, { y: 0, rotate: 0, scale: 1, ease: "back.out(1.4)" });
  kb(s + " .card img", t + .2, LD + .6, { scale: 1.25 }, { scale: 1.05 });
  fin(s + " .col", t + .8, .6, { clipPath: "inset(0%% 100%% 0%% 0%%)" }, { clipPath: "inset(0%% 0%% 0%% 0%%)", ease: "power2.inOut" }); cue(t + .8, "sweep-small.wav", .3);
  fin(s + " .ring circle", t + 1.2, .6, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power2.out" });
  fin(s + " .ring", t + 1.2, .6, { scale: .6, rotate: -90 }, { scale: 1, rotate: 0, ease: "back.out(2)" }); cue(t + 1.2, "click.wav", .35);
  tl.to(s + " .ring", { scale: 1.08, duration: .3, yoyo: true, repeat: 1, ease: "sine.inOut" }, t + 1.9);
  fin(s + " .word .ch", t + .55, .45, { opacity: 0, y: 160, rotate: 12 }, { opacity: 1, y: 0, rotate: 0, stagger: .035, ease: "back.out(2.2)" }); cue(t + .55, "pop-hard.wav", .25);
  fin(s + " .num", t + .4, .5, { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, ease: "power4.out" });
  tl.to(s + " .dot", { y: -80, x: 40, duration: LD + .5, ease: "none" }, t);
}
""" % (C0, LD, len(SL), TE) + END_JS
        open(os.path.join(D, "index.html"), "w").write(page("La Ligne Kadio", css, body, js, T, ("m1000", 20)))
    else:
        TILES = [("l1", "Barbe sculptée", None), ("c1", "Dégradé", ("Coupe", "50 $")), ("l2", "Ligne au rasoir", None),
                 ("l3", "Locks + dégradé", None), ("c2", "Contour", ("Coupe + barbe", "60 $")), ("l4", "Contour net", None)]
        TC = {"c1": PAL[0], "c2": PAL[1]}
        INTRO = [("PROPRE.", PAL[0], "#fff"), ("PRÉCIS.", PAL[1], "#fff"), ("KADIO.", PAL[2], "#15120f")]
        if M2:
            TILES = [("b6", "Drop fade", None), ("c1", "Fade", ("Contours", "30 $")), ("b4", "Fade & barbe", None),
                     ("b8", "Burst fade", None), ("c2", "Club", ("Club Kadio", "19,99 $")), ("b3", "Taper bouclé", None)]
            TC = {"c1": PAL[3], "c2": PAL[4]}
            INTRO = [("FRAIS.", PAL[3], "#fff"), ("STYLÉ.", PAL[4], "#15120f"), ("KADIO.", PAL[0], "#fff")]
        G = [(50, 230), (550, 230), (50, 790), (550, 790), (50, 1350), (550, 1350)]
        L0 = [(x, y, 480, 540) for x, y in G]
        photos = [i for i, t in enumerate(TILES) if not t[0].startswith("c")]
        def focus_layout(fi):
            out = [None] * len(TILES); out[fi] = (50, 230, 980, 1220); k = 0; w = (980 - 4 * 20) / 5
            for i in range(len(TILES)):
                if i == fi: continue
                out[i] = (50 + k * (w + 20), 1470, w, 400); k += 1
            return out
        C0 = 2.6; FD = 2.2; FS = [C0 + 1.6 + j * FD for j in range(len(photos))]; TB = FS[-1] + FD; TE = round(TB + 2.6, 2); T = round(TE + 4.6, 2)
        LAY = {"L0": L0, "F": {str(fi): focus_layout(fi) for fi in photos}}
        css = BASE + """
.tile { position: absolute; overflow: hidden; border-radius: 36px; visibility: hidden; }
.tile img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.tag { position: absolute; left: 24px; bottom: 24px; padding: 14px 26px; border-radius: 999px; background: #fff; font: 800 38px Outfit; color: #15120f; white-space: nowrap; }
.ctile { display: flex; flex-direction: column; justify-content: center; align-items: center; color: #fff; text-align: center; }
.ctile b { font: 900 76px/1 Outfit; letter-spacing: -.02em; }
.ctile .pa, .ctile .pb { position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: center; align-items: center; }
.ctile .pb small { font: 800 40px Outfit; } .ctile .pb b { font-size: 120px; }
.head { position: absolute; left: 50px; right: 50px; top: 80px; display: flex; justify-content: space-between; align-items: center; font: 900 40px Outfit; letter-spacing: .3em; visibility: hidden; }
.head span { color: #19b3a6; }
#intro { position: absolute; inset: 0; z-index: 50; }
.blk { position: absolute; left: 50px; right: 50px; height: 300px; border-radius: 40px; display: flex; align-items: center; justify-content: center; font: 900 170px/1 Outfit; letter-spacing: -.03em; color: #fff; }
"""
        tiles = ""
        for i, (k, lab, pr) in enumerate(TILES):
            if k.startswith("c"):
                tiles += f'<div id="t{i}" class="tile ctile" style="background:{TC[k]}"><div class="pa"><b>{e(lab)}</b></div><div class="pb"><small>{e(pr[0])}</small><b>{e(pr[1])}</b></div></div>'
            else:
                fx, fy = FOC[k]
                tiles += f'<div id="t{i}" class="tile"><img src="photos/{k}.jpg" style="object-position:{fx * 100:.0f}% {fy * 100:.0f}%"><div class="tag">{e(lab)}</div></div>'
        body = f"""<div class="head" id="head"><span>KADIO</span>BARBIER</div>{tiles}
<div id="intro">{"".join(f'<div class="blk" style="top:{420 + k * 390}px;background:{bg};color:{fg}">{sp(w)}</div>' for k, (w, bg, fg) in enumerate(INTRO))}</div>
{END}"""
        js = """
const C0 = %s, FS = %s, TB = %s, TE = %s, LAY = %s, PH = %s, N = %d, FS_D = FS[1] - FS[0];
// intro : 3 blocs de couleur
document.querySelectorAll("#intro .blk").forEach(function (b, k) { fin(b, .15 + k * .35, .5, { xPercent: k %% 2 ? 110 : -110 }, { xPercent: 0, ease: "power4.out" }); cue(.15 + k * .35, "whoosh-fast.wav", .3);
  fin(b.querySelectorAll(".ch"), .35 + k * .35, .4, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .03, ease: "back.out(2)" }); });
cue(1.4, "bass.wav", .4);
document.querySelectorAll("#intro .blk").forEach(function (b, k) { tl.to(b, { xPercent: k %% 2 ? -110 : 110, duration: .45, ease: "power4.in" }, C0 - .5 + k * .06); });
show("#head", C0, null); fin("#head", C0, .5, { opacity: 0, y: -30 }, { opacity: 1, y: 0 });
function place(i, r) { return { left: r[0], top: r[1], width: r[2], height: r[3] }; }
for (let i = 0; i < N; i++) { const r = LAY.L0[i]; tl.set("#t" + i, place(i, r), 0); show("#t" + i, C0, null);
  fin("#t" + i, C0 + i * .1, .55, { scale: 0, rotate: i %% 2 ? 8 : -8 }, { scale: 1, rotate: 0, ease: "back.out(1.8)" }); cue(C0 + i * .1, "pop-bubble.wav", .2); }
PH.forEach(function (fi, j) {
  const t = FS[j], L = LAY.F[String(fi)];
  for (let i = 0; i < N; i++) tl.to("#t" + i, Object.assign(place(i, L[i]), { duration: .6, ease: "power3.inOut" }), t);
  cue(t, "sweep-small.wav", .35);
  fin("#t" + fi + " .tag", t + .5, .45, { opacity: 0, y: 30, scale: .8 }, { opacity: 1, y: 0, scale: 1, ease: "back.out(2.5)" }); cue(t + .5, "click.wav", .3);
  tl.fromTo("#t" + fi + " img", { scale: 1.15 }, { scale: 1.02, duration: 1.9, ease: "none", immediateRender: false }, t);
  tl.to("#t" + fi + " .tag", { opacity: 0, duration: .2 }, t + FS_D - .1);
});
tl.to(".ctile .pa", { opacity: 0, duration: .25 }, FS[0]); tl.to(".ctile .pa", { opacity: 1, duration: .3 }, TB + .3);
for (let i = 0; i < N; i++) tl.to("#t" + i, Object.assign(place(i, LAY.L0[i]), { duration: .6, ease: "power3.inOut" }), TB);
cue(TB, "whoosh-cine.wav", .35);
document.querySelectorAll(".ctile").forEach(function (c, k) { const t = TB + .7 + k * .3;
  tl.to(c.querySelector(".pa"), { yPercent: -100, opacity: 0, duration: .4, ease: "power3.in" }, t);
  fin(c.querySelector(".pb"), t + .3, .45, { yPercent: 100, opacity: 0 }, { yPercent: 0, opacity: 1, ease: "back.out(2)" }); cue(t + .3, "notif-positive.wav", .25); });
""" % (C0, json.dumps(FS), TB, TE, json.dumps(LAY), json.dumps(photos), len(TILES)) + END_JS
        open(os.path.join(D, "index.html"), "w").write(page("Mosaïque Barbier 2" if M2 else "Mosaïque Barbier", css, body, js, T, ("m1000", 55) if M2 else ("m623", 60)))
elif F == "fiers1":
    T = 31.0
    css = """
:root { --bg: #0b0908; --fg: #f4ece0; --gold: #d9b26f; --red: #e0473a; }
#root { background: var(--bg); color: var(--fg); }
.sc { position: absolute; inset: 0; visibility: hidden; }
.bgph { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: blur(26px) brightness(.28) saturate(.7); transform: scale(1.15); }
.big { position: absolute; left: 70px; right: 70px; text-align: center; font: 400 200px/1 Bodoni; letter-spacing: -.01em; }
.q { position: absolute; left: 80px; right: 80px; text-align: center; font: italic 300 64px/1.2 Corm; }
.rows { position: absolute; left: 80px; right: 80px; top: 520px; display: flex; flex-direction: column; gap: 90px; }
.row { position: relative; }
.row small { display: block; font: 800 38px Outfit; letter-spacing: .3em; text-transform: uppercase; color: var(--gold); }
.row b { position: relative; display: inline-block; margin-top: 12px; font: italic 400 140px/1 Bodoni; }
.row b i { position: absolute; left: -12px; right: -12px; top: 52%; height: 14px; background: var(--red); transform-origin: 0 50%; border-radius: 7px; }
.pic { position: absolute; overflow: hidden; border-radius: 30px; }
.pic img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; }
.cap { position: absolute; left: 80px; right: 80px; text-align: center; font: 400 92px/1.08 Bodoni; text-shadow: 0 8px 40px rgba(0,0,0,.8); }
.cap em { font-style: italic; color: var(--gold); }
.lab { position: absolute; left: 22px; bottom: 22px; padding: 10px 24px; border-radius: 999px; background: rgba(11,9,8,.75); font: 800 30px Outfit; letter-spacing: .15em; text-transform: uppercase; color: var(--gold); }
.gold { color: var(--gold); }
.tag { position: absolute; left: 0; right: 0; top: 1500px; text-align: center; font: 900 46px Outfit; letter-spacing: .12em; color: var(--gold); }
.brand { position: absolute; left: 0; right: 0; top: 1640px; text-align: center; font: 500 34px Corm; letter-spacing: .5em; text-indent: .5em; text-transform: uppercase; opacity: .8; }
.gline { position: absolute; left: 440px; width: 200px; height: 3px; background: var(--gold); transform-origin: 50% 50%; }
"""
    TX = [("h_locks", "Locks"), ("h_twists", "Twists"), ("bt2", "Barrel twist"), ("l2", "Afro"), ("h_nattes", "Tresses"), ("l3", "Locks")]
    grid = "".join(f'<div class="pic g" style="left:{50 + (k % 2) * 500}px;top:{170 + (k // 2) * 560}px;width:480px;height:540px"><img src="photos/{n}.jpg"><span class="lab">{e(l)}</span></div>' for k, (n, l) in enumerate(TX))
    body = f"""
<div id="s0" class="sc"><div class="big" style="top:720px;font-size:170px;white-space:nowrap">{sp("PROPRE ?")}</div><div class="q" style="top:1000px">{sp("Les cheveux courts, c'est plus propre ?")}</div></div>
<div id="s1" class="sc"><img class="bgph" src="photos/l2.jpg">
 <div class="rows"><div class="row"><small>Ton afro ?</small><b>« Négligé. »<i></i></b></div><div class="row"><small>Tes locks ?</small><b>« Voyou. »<i></i></b></div><div class="row"><small>Tes tresses ?</small><b>« Pas pro. »<i></i></b></div></div></div>
<div id="s2" class="sc"><div class="pic" style="inset:0;border-radius:0"><img src="photos/b10.jpg" style="object-position:45% 40%"></div><div class="layer" style="background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.1) 45%,rgba(0,0,0,.8))"></div>
 <div class="cap" id="c2a" style="top:1240px">{sp("Un cheveu crépu")}<br>{sp("n'est pas un cheveu sale.")}</div>
 <div class="cap" id="c2b" style="top:1290px"><em>{sp("Il pousse vers le ciel.")}</em></div></div>
<div id="s3" class="sc">{grid}<div class="layer" style="background:linear-gradient(180deg,transparent 55%,rgba(11,9,8,.95) 85%)"></div>
 <div class="cap" style="top:1480px;font-size:70px">{sp("De l'eau, de l'huile, du temps…")}<br><em>{sp("et du savoir-faire.")}</em></div></div>
<div id="s4" class="sc"><div class="big" style="top:560px;font-size:120px;line-height:1.08">{sp("Propre,")}<br>{sp("c'est un cheveu")}<br><span class="gold">{sp("entretenu.")}</span></div>
 <div class="gline" style="top:1040px"></div><div class="q" style="top:1100px;font-size:84px">{sp("Pas un cheveu caché.")}</div></div>
<div id="s5" class="sc"><div class="q" style="top:560px;font-size:76px;font-style:normal;font-family:Bodoni">{sp("Nos cheveux ne sont pas")}<br>{sp("un problème à régler.")}</div>
 <div class="big" style="top:900px;font-size:150px;font-style:italic"><span class="gold">{sp("Ce sont")}<br>{sp("nos racines.")}</span></div>
 <div class="tag">#FiersDeNosCheveux</div><div class="brand">Kadio Coiffure · Longueuil</div></div>
<div class="layer vig"></div>"""
    js = """
const S = [[0, 3.4], [3.4, 9.0], [9.0, 14.6], [14.6, 21.0], [21.0, 26.0], [26.0, 31.5]];
S.forEach(function (s, i) { show("#s" + i, s[0], s[1]); if (i) fin("#s" + i, s[0], .5, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" }); });
// 0
fin("#s0 .big .ch", .3, .6, { opacity: 0, y: 60, filter: "blur(12px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .07, ease: "power3.out" }); cue(.3, "bass.wav", .45);
fin("#s0 .q .w", 1.5, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .08 }); cue(1.5, "type-click.wav", .2);
// 1 : préjugés barrés
kb("#s1 .bgph", 3.4, 6, { scale: 1.25 }, { scale: 1.1 });
document.querySelectorAll("#s1 .row").forEach(function (r, k) { const t = 3.8 + k * 1.55;
  fin(r, t, .5, { opacity: 0, x: -60 }, { opacity: 1, x: 0, ease: "power3.out" }); cue(t, "whoosh-fast.wav", .25);
  fin(r.querySelector("i"), t + .8, .35, { scaleX: 0 }, { scaleX: 1, ease: "power3.in" }); cue(t + .95, "cut_hit_sub.wav", .4); });
tl.to("#s1 .row b", { opacity: .35, duration: .5 }, 8.4);
// 2 : afro
kb("#s2 img", 9.0, 6, { scale: 1.2, y: 40 }, { scale: 1.04, y: 0 });
show("#c2a", 9.4, 11.9); fin("#c2a .w", 9.4, .6, { opacity: 0, y: 30, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .09 }); cue(9.4, "sparkle.wav", .2);
tl.to("#c2a", { opacity: 0, duration: .4 }, 11.5);
show("#c2b", 12.0, null); fin("#c2b .ch", 12.0, .6, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .035, ease: "back.out(2)" }); cue(12.0, "woosh-air.wav", .3);
// 3 : textures
document.querySelectorAll("#s3 .g").forEach(function (g, k) { const t = 14.7 + k * .22;
  fin(g, t, .5, { scale: 0, rotate: k %% 2 ? 6 : -6 }, { scale: 1, rotate: 0, ease: "back.out(1.6)" }); cue(t, "pop-bubble.wav", .15);
  kb(g.querySelector("img"), t, 6.5, { scale: 1.2 }, { scale: 1.02 }); });
fin("#s3 .cap .w", 16.4, .5, { opacity: 0, y: 24 }, { opacity: 1, y: 0, stagger: .1, ease: "power3.out" });
// 4
fin("#s4 .big .w", 21.3, .6, { opacity: 0, y: 50, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .14, ease: "power3.out" }); cue(21.3, "bass.wav", .4);
fin("#s4 .gline", 23.2, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
fin("#s4 .q .w", 23.5, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .12 }); cue(23.5, "sparkle.wav", .25);
// 5 : signature
fin("#s5 .q .w", 26.3, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .08 });
fin("#s5 .big .ch", 27.6, .6, { opacity: 0, y: 50, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .04, ease: "power3.out" }); cue(27.6, "bass.wav", .45);
fin("#s5 .tag", 29.0, .5, { opacity: 0, letterSpacing: ".5em" }, { opacity: 1, letterSpacing: ".12em", ease: "expo.out" }); cue(29.0, "chime.wav", .3);
fin("#s5 .brand", 29.4, .6, { opacity: 0 }, { opacity: .8 });
""" % ()
    open(os.path.join(D, "index.html"), "w").write(page("Fiers de nos cheveux 1", css, body, js, T, ("m657", 0)))
elif F in ("fiers1v", "fiers1c"):
    CH = F == "fiers1c"
    import soundfile as sf
    VO = json.load(open(os.path.join(R, "vo", "spec.json")))["fiers1"]["vo"]
    LEAD, TAIL = .25, .35; SCH, t = [], 0.0
    for i in range(len(VO)):
        src = os.path.join(R, "vo", f"fiers1_{i}.wav"); shutil.copy(src, os.path.join(D, f"fiers1_{i}.wav"))
        d = sf.info(src).duration; dur = LEAD + d + TAIL + (2.6 if i == len(VO) - 1 else 0); SCH.append((round(t, 2), round(dur, 2))); t += dur
    T = round(t, 2)
    json.dump([{"t": round(a + LEAD, 2), "file": f"fiers1_{i}.wav"} for i, (a, _) in enumerate(SCH)], open(os.path.join(D, "vo.json"), "w"))
    subt = lambda x: x.replace("Kadyo", "Kadio")
    css = """
:root { --bg: #0b0908; --fg: #f4ece0; --gold: #d9b26f; --red: #e0473a; }
#root { background: var(--bg); color: var(--fg); }
.sc { position: absolute; inset: 0; visibility: hidden; }
.bgph { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: blur(26px) brightness(.28) saturate(.7); transform: scale(1.15); }
.big { position: absolute; left: 70px; right: 70px; text-align: center; font: 400 170px/1 Bodoni; white-space: nowrap; }
.q { position: absolute; left: 80px; right: 80px; text-align: center; font: italic 300 64px/1.2 Corm; }
.rows { position: absolute; left: 80px; right: 80px; top: 380px; display: flex; flex-direction: column; gap: 80px; }
.row small { display: block; font: 800 38px Outfit; letter-spacing: .3em; text-transform: uppercase; color: var(--gold); }
.row b { position: relative; display: inline-block; margin-top: 12px; font: italic 400 130px/1 Bodoni; }
.row b i { position: absolute; left: -12px; right: -12px; top: 52%; height: 14px; background: var(--red); transform-origin: 0 50%; border-radius: 7px; }
.pic { position: absolute; overflow: hidden; border-radius: 30px; }
.pic img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; }
.lab { position: absolute; left: 22px; bottom: 22px; padding: 10px 24px; border-radius: 999px; background: rgba(11,9,8,.75); font: 800 30px Outfit; letter-spacing: .15em; text-transform: uppercase; color: var(--gold); }
.key { position: absolute; left: 80px; right: 80px; top: 230px; text-align: center; font: 400 96px/1.05 Bodoni; text-shadow: 0 8px 40px rgba(0,0,0,.8); }
.key em { font-style: italic; color: var(--gold); }
.gold { color: var(--gold); }
.chips { position: absolute; left: 60px; right: 60px; top: 1180px; display: flex; flex-wrap: wrap; justify-content: center; gap: 22px; }
.chip { padding: 20px 38px; border-radius: 999px; border: 3px solid var(--gold); font: 800 44px Outfit; color: var(--fg); background: rgba(11,9,8,.7); }
.spiral { position: absolute; left: 240px; top: 470px; width: 600px; height: 760px; overflow: visible; }
.spiral path { fill: none; stroke: var(--gold); stroke-width: 16; stroke-linecap: round; }
.drop { position: absolute; width: 46px; height: 60px; background: #f4ece0; border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%; }
.eq { position: absolute; left: 0; right: 0; top: 1300px; text-align: center; font: 900 92px Outfit; }
.eq .neq { color: var(--red); } .eq b { color: var(--gold); }
.sub { position: absolute; left: 70px; right: 70px; top: 1610px; text-align: center; visibility: hidden; z-index: 30; }
.sub span { display: inline; padding: 8px 16px; line-height: 1.5; background: rgba(0,0,0,.66); color: #fff; font: 700 40px Outfit; border-radius: 12px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.tag { position: absolute; left: 0; right: 0; top: 1380px; text-align: center; font: 900 46px Outfit; letter-spacing: .12em; color: var(--gold); }
.brand { position: absolute; left: 0; right: 0; top: 1470px; text-align: center; font: 500 34px Corm; letter-spacing: .5em; text-indent: .5em; text-transform: uppercase; opacity: .8; }
.gline { position: absolute; left: 440px; width: 200px; height: 3px; background: var(--gold); }
"""
    TX = [("h_locks", "Locks"), ("h_twists", "Twists"), ("bt2", "Barrel twist"), ("l2", "Afro"), ("h_nattes", "Tresses"), ("l3", "Locks")]
    grid = "".join(f'<div class="pic g" style="left:{50 + (k % 2) * 500}px;top:{170 + (k // 2) * 470}px;width:480px;height:450px"><img src="photos/{n}.jpg"><span class="lab">{e(l)}</span></div>' for k, (n, l) in enumerate(TX))
    spiral = "M300 740 " + " ".join(f"Q{300 + (200 if k % 2 else -200) * (1 - k / 20):.0f} {740 - k * 50 - 25} {300} {740 - (k + 1) * 50}" for k in range(14))
    body = f"""
<div id="s0" class="sc"><div class="big" style="top:640px">{sp("PROPRE ?")}</div><div class="q" style="top:900px">{sp("Les cheveux courts, c'est plus propre ?")}</div></div>
<div id="s1" class="sc"><img class="bgph" src="photos/l2.jpg">
 <div class="rows"><div class="row"><small>L'afro ?</small><b>« Négligé. »<i></i></b></div><div class="row"><small>Les locks ?</small><b>« Voyou. »<i></i></b></div><div class="row"><small>Les tresses ?</small><b>« Pas pro. »<i></i></b></div></div></div>
<div id="s2" class="sc"><div class="pic" style="inset:0;border-radius:0"><img src="photos/b10.jpg" style="object-position:45% 40%"></div><div class="layer" style="background:linear-gradient(180deg,rgba(0,0,0,.75),rgba(0,0,0,0) 35%,rgba(0,0,0,0) 70%,rgba(0,0,0,.6))"></div>
 <div class="key">{sp("Pas sale.")}<br><em>{sp("Différent.")}</em></div></div>
<div id="s3" class="sc"><div class="key" style="top:200px;font-size:80px">{sp("Il pousse en spirale")}</div>
 <svg class="spiral" viewBox="0 0 600 760"><path d="{spiral}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>
 <i class="drop d1" style="left:520px;top:450px"></i><i class="drop d2" style="left:560px;top:500px"></i>
 <div class="eq">{sp("Plus sec")} <span class="neq">≠</span> <b>{sp("plus sale")}</b></div></div>
<div id="s4" class="sc">{grid}</div>
<div id="s5" class="sc"><div class="pic" style="inset:0;border-radius:0"><img src="photos/h_locks.jpg"></div><div class="layer" style="background:rgba(0,0,0,.45)"></div>
 <div class="chips"><span class="chip">Lavées</span><span class="chip">Entretenues</span><span class="chip">Des heures de précision</span></div></div>
<div id="s6" class="sc"><div class="big" style="top:500px;font-size:118px;line-height:1.08;white-space:normal">{sp("Propre,")}<br>{sp("c'est un cheveu")}<br><span class="gold">{sp("entretenu.")}</span></div>
 <div class="gline" style="top:980px"></div><div class="q" style="top:1040px;font-size:84px">{sp("Pas un cheveu caché.")}</div></div>
<div id="s7" class="sc"><div class="q" style="top:420px;font-size:76px;font-style:normal;font-family:Bodoni">{sp("Nos cheveux ne sont pas")}<br>{sp("un problème à régler.")}</div>
 <div class="big" style="top:760px;font-size:150px;font-style:italic;line-height:1.02"><span class="gold">{sp("Ce sont")}<br>{sp("nos racines.")}</span></div>
 <div class="tag">#FiersDeNosCheveux</div><div class="brand">Kadio Coiffure · Longueuil</div></div>
{"".join(f'<div class="sub" id="u{i}"><span>{e(subt(v))}</span></div>' for i, v in enumerate(VO))}
<div class="layer vig"></div>""" + (CHAR_SVG if CH else "")
    MOUTH = []
    if CH:
        import numpy as np
        for i in range(len(VO)):
            a, sr = sf.read(os.path.join(R, "vo", f"fiers1_{i}.wav"), always_2d=True); a = a.mean(1); hop = sr // 15
            env = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)])
            env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
            for k, v in enumerate(env): MOUTH.append([round(SCH[i][0] + LEAD + k / 15, 3), round(float(v), 2)])
    js = """
const MOUTH = %s;
const S = %s, L = %s;
const A = (i) => S[i][0], E = (i) => S[i][0] + S[i][1];
S.forEach(function (s, i) { show("#s" + i, s[0], i === S.length - 1 ? null : s[0] + s[1]); if (i) fin("#s" + i, s[0], .45, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" }); show("#u" + i, s[0] + L, s[0] + s[1] - .05); fin("#u" + i, s[0] + L, .25, { opacity: 0 }, { opacity: 1 }); });
S.forEach(function (s, i) { if (i) cue(s[0] - .1, i %% 2 ? "woosh-air.wav" : "sweep-small.wav", .2); });
// 0
fin("#s0 .big .ch", .2, .6, { opacity: 0, y: 60, filter: "blur(12px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .07, ease: "power3.out" }); cue(.2, "bass.wav", .4);
fin("#s0 .q .w", 1.2, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .08 });
// 1 : préjugés barrés au rythme de la voix
kb("#s1 .bgph", A(1), S[1][1], { scale: 1.25 }, { scale: 1.1 });
document.querySelectorAll("#s1 .row").forEach(function (r, k) { const t = A(1) + L + k * (S[1][1] - .8) / 3;
  fin(r, t, .45, { opacity: 0, x: -60 }, { opacity: 1, x: 0, ease: "power3.out" });
  fin(r.querySelector("i"), t + .7, .3, { scaleX: 0 }, { scaleX: 1, ease: "power3.in" }); cue(t + .85, "cut_hit_sub.wav", .35); });
// 2
kb("#s2 img", A(2), S[2][1] + .5, { scale: 1.2, y: 40 }, { scale: 1.04, y: 0 });
fin("#s2 .key .w", A(2) + .6, .6, { opacity: 0, y: 30, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .25 }); cue(A(2) + .6, "sparkle.wav", .2);
// 3 : spirale + gouttes qui glissent mal
fin("#s3 .key .w", A(3) + .2, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .08 });
fin("#s3 .spiral path", A(3) + .4, Math.min(3, S[3][1] * .45), { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power1.inOut" }); cue(A(3) + .4, "swoosh-wind.wav", .25);
[".d1", ".d2"].forEach(function (d, k) { fin("#s3 " + d, A(3) + 1.2 + k * .5, 1.6, { y: -40, opacity: 0 }, { y: 140, opacity: 1, ease: "power2.in" }); tl.to("#s3 " + d, { opacity: 0, duration: .4 }, A(3) + 3 + k * .5); });
fin("#s3 .eq .w, #s3 .eq .neq", A(3) + S[3][1] * .55, .5, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, stagger: .15, ease: "back.out(2)" }); cue(A(3) + S[3][1] * .55, "pop-hard.wav", .3);
// 4 : textures
document.querySelectorAll("#s4 .g").forEach(function (g, k) { const t = A(4) + .1 + k * .2;
  fin(g, t, .5, { scale: 0, rotate: k %% 2 ? 6 : -6 }, { scale: 1, rotate: 0, ease: "back.out(1.6)" }); cue(t, "pop-bubble.wav", .12);
  kb(g.querySelector("img"), t, S[4][1] + .5, { scale: 1.2 }, { scale: 1.02 }); });
// 5 : locks et tresses
kb("#s5 img", A(5), S[5][1] + .5, { scale: 1.2 }, { scale: 1.05 });
document.querySelectorAll("#s5 .chip").forEach(function (c, k) { const t = A(5) + .5 + k * (S[5][1] - 1) / 3; fin(c, t, .45, { scale: 0 }, { scale: 1, ease: "back.out(2.5)" }); cue(t, "click.wav", .3); });
// 6
fin("#s6 .big .w", A(6) + .2, .6, { opacity: 0, y: 50, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .12, ease: "power3.out" }); cue(A(6) + .2, "bass.wav", .35);
fin("#s6 .gline", A(6) + S[6][1] * .5, .6, { scaleX: 0 }, { scaleX: 1, ease: "expo.out" });
fin("#s6 .q .w", A(6) + S[6][1] * .55, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .1 });
// 7
fin("#s7 .q .w", A(7) + .2, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .07 });
fin("#s7 .big .ch", A(7) + S[7][1] * .35, .6, { opacity: 0, y: 50, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .04, ease: "power3.out" }); cue(A(7) + S[7][1] * .35, "bass.wav", .4);
fin("#s7 .tag", E(7) - 2.6, .5, { opacity: 0, letterSpacing: ".5em" }, { opacity: 1, letterSpacing: ".12em", ease: "expo.out" }); cue(E(7) - 2.6, "chime.wav", .3);
fin("#s7 .brand", E(7) - 2.2, .6, { opacity: 0 }, { opacity: .8 });
""" % (json.dumps(MOUTH), json.dumps(SCH), LEAD) + (CHAR_JS if CH else "")
    if CH: css += CHAR_CSS
    open(os.path.join(D, "index.html"), "w").write(page("Fiers de nos cheveux 1", css, body, js, T, ("m657", 0)))
elif F == "fiers2":
    import soundfile as sf, numpy as np
    VO = json.load(open(os.path.join(R, "vo", "spec.json")))["fiers2"]["vo"]
    LEAD, TAIL = .25, .35; SCH, t = [], 0.0
    for i in range(len(VO)):
        src = os.path.join(R, "vo", f"fiers2_{i}.wav"); shutil.copy(src, os.path.join(D, f"fiers2_{i}.wav"))
        d = sf.info(src).duration; dur = LEAD + d + TAIL + (2.6 if i == len(VO) - 1 else 0); SCH.append((round(t, 2), round(dur, 2))); t += dur
    T = round(t, 2)
    json.dump([{"t": round(a + LEAD, 2), "file": f"fiers2_{i}.wav"} for i, (a, _) in enumerate(SCH)], open(os.path.join(D, "vo.json"), "w"))
    MOUTH = []
    for i in range(len(VO)):
        a, sr = sf.read(os.path.join(R, "vo", f"fiers2_{i}.wav"), always_2d=True); a = a.mean(1); hop = sr // 15
        env = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)]); env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
        MOUTH += [[round(SCH[i][0] + LEAD + k / 15, 3), round(float(v), 2)] for k, v in enumerate(env)]
    subt = lambda x: x.replace("Kadyo", "Kadio").replace("loks", "locks")
    css = CHAR_CSS + F2_CSS
    Q = {1: ("Mythe n°1", "« Les cheveux afro sont sales. »"), 3: ("Mythe n°2", "« Les locks, ce sont des cheveux pas lavés. »"),
         5: ("Mythe n°3", "« Le cheveu crépu est fragile. »"), 7: ("Mythe n°4", "« Couper court, c'est plus pro. »")}
    spath = "M400 880 " + " ".join(f"Q{400 + (300 if k % 2 else -300) * (1 - k / 16):.0f} {880 - k * 60 - 30} 400 {880 - (k + 1) * 60}" for k in range(13))
    weak = "".join(f'<circle cx="{400 + (300 if k % 2 else -300) * (1 - k / 16) * .5:.0f}" cy="{880 - k * 60 - 30}" r="22"/>' for k in range(1, 12, 2))
    sc = ['<div id="s0" class="sc"><div class="ttl"><span class="pill m">MYTHE</span><span class="ou">ou</span><span class="pill v">VÉRITÉ ?</span><small>Les cheveux afro</small></div></div>']
    for i in (1, 3, 5, 7):
        sc.append(f'<div id="s{i}" class="sc"><div class="dots">' + "<i></i>" * 4 + f'</div><div class="card"><div class="in"><small>{Q[i][0]}</small><b>{sp(Q[i][1])}</b><span class="qm">?</span></div></div></div>')
    sc.append('<div id="s2" class="sc"><div class="vph"><img src="photos/l2.jpg"></div><div class="stamp f"><span>FAUX</span></div>'
              '<div class="bars"><div class="bar"><small>Besoin d\'hydratation</small><i style="width:100%"></i></div><div class="bar lo"><small>Sébum qui descend</small><i style="width:35%"></i></div></div></div>')
    sc.append('<div id="s4" class="sc"><div class="vph"><img src="photos/h_locks.jpg"></div><div class="stamp f"><span>FAUX</span></div><div class="chips"><span class="chip">1 · Lavées</span><span class="chip">2 · Séchées</span><span class="chip">3 · Retwist</span></div></div>')
    sc.append(f'<div id="s6" class="sc"><div class="stamp t" style="top:120px"><span>VRAI</span></div><svg class="spi" viewBox="0 0 800 900"><path d="{spath}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>{weak}</svg><div class="chips" style="top:1200px"><span class="chip">Douceur</span><span class="chip">Bonnes mains</span></div></div>')
    sc.append('<div id="s8" class="sc"><div class="vph"><img src="photos/l3.jpg"></div><div class="stamp f"><span>FAUX</span></div><div class="chips"><span class="chip">Ton travail</span><span class="chip">Ton attitude</span><span class="chip x">La texture</span></div></div>')
    sc.append(f'<div id="s9" class="sc"><div class="end"><h1>{sp("Ton cheveu")}<br>{sp("n’a rien")}<br><em>{sp("à corriger.")}</em></h1><div class="tag">#FiersDeNosCheveux</div><div class="br">Kadio Coiffure · Longueuil</div></div></div>')
    subs = "".join(f'<div class="sub" id="u{i}"><span>{e(subt(v))}</span></div>' for i, v in enumerate(VO))
    body = "".join(sc) + subs + '<div class="layer vig"></div>' + CHAR_SVG
    js = ("const MOUTH = " + json.dumps(MOUTH) + ";\nconst S = " + json.dumps(SCH) + ", L = " + str(LEAD) + ";\n" + F2_JS
          + CHAR_JS.replace("if (i === 2 || i === 3 || i === 6)", "if (i === 2 || i === 4 || i === 6 || i === 8)"))
    open(os.path.join(D, "index.html"), "w").write(page("Fiers de nos cheveux 2", css, body, js, T, ("m1000", 30)))
elif F == "fiers2a":
    import soundfile as sf, numpy as np
    VO = json.load(open(os.path.join(R, "vo", "spec.json")))["fiers2"]["vo"]
    LEAD, TAIL = .3, .45; SCH, t = [], 0.0
    for i in range(len(VO)):
        src = os.path.join(R, "vo", f"fiers2_{i}.wav"); shutil.copy(src, os.path.join(D, f"fiers2_{i}.wav"))
        d = sf.info(src).duration; dur = LEAD + d + TAIL + (2.6 if i == len(VO) - 1 else 0); SCH.append((round(t, 2), round(dur, 2))); t += dur
    T = round(t, 2)
    json.dump([{"t": round(a + LEAD, 2), "file": f"fiers2_{i}.wav"} for i, (a, _) in enumerate(SCH)], open(os.path.join(D, "vo.json"), "w"))
    MOUTH = []
    for i in range(len(VO)):
        a, sr = sf.read(os.path.join(R, "vo", f"fiers2_{i}.wav"), always_2d=True); a = a.mean(1); hop = sr // 15
        env = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)]); env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
        MOUTH += [[round(SCH[i][0] + LEAD + k / 15, 3), round(float(v), 2)] for k, v in enumerate(env)]
    subt = lambda x: x.replace("Kadyo", "Kadio").replace("loks", "locks")
    BG = ["#cdbdff", "#ffd3a8", "#ffe38f", "#a9e8cf", "#b6d6ff", "#ffc6d9", "#ffcfae", "#b3eee0", "#d6c9ff", "#ffe6a1"]
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
#root { background: #cdbdff; color: #1d1d1f; font-family: ID; }
.sc { position: absolute; inset: 0; visibility: hidden; }
.ey { position: absolute; left: 90px; top: 210px; font: 700 40px ID; color: rgba(29,29,31,.55); letter-spacing: -.005em; }
.h { position: absolute; left: 90px; right: 90px; top: 270px; font: 700 132px/1.0 ID; letter-spacing: -.045em; }
.h .m { color: rgba(29,29,31,.45); }
.qt { position: absolute; left: 90px; right: 90px; top: 560px; font: 700 118px/1.04 ID; letter-spacing: -.04em; }
.qt .m { color: rgba(29,29,31,.45); }
.card { position: absolute; left: 90px; right: 90px; top: 560px; height: 820px; border-radius: 52px; overflow: hidden; background: #fff; box-shadow: 0 40px 90px rgba(29,29,31,.16); }
.card img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 50%; }
.kv { position: absolute; left: 90px; right: 420px; top: 1450px; display: flex; gap: 56px; }
.kv div b { display: block; font: 700 72px/1 ID; letter-spacing: -.04em; }
.kv div small { display: block; margin-top: 10px; font: 700 30px ID; color: rgba(29,29,31,.55); }
.kv .x b { text-decoration: line-through; text-decoration-thickness: 6px; color: rgba(29,29,31,.4); }
.spi { position: absolute; left: 190px; top: 560px; width: 700px; height: 820px; overflow: visible; }
.spi path { fill: none; stroke: #1d1d1f; stroke-width: 14; stroke-linecap: round; }
.spi circle { fill: #fff; stroke: #1d1d1f; stroke-width: 8; }
.prog { position: absolute; left: 90px; top: 150px; display: flex; gap: 12px; }
.prog i { width: 64px; height: 8px; border-radius: 4px; background: rgba(29,29,31,.15); }
.prog i.on { background: #1d1d1f; }
.end { position: absolute; left: 90px; right: 90px; top: 420px; }
.end h1 { font: 700 136px/1.0 ID; letter-spacing: -.045em; } .end h1 .m { color: rgba(29,29,31,.45); }
.end .tag { margin-top: 80px; font: 700 48px ID; letter-spacing: -.01em; }
.end .br { margin-top: 16px; font: 700 34px ID; color: rgba(29,29,31,.55); }
.sub { position: absolute; left: 90px; right: 400px; top: 1640px; visibility: hidden; z-index: 30; font: 700 36px/1.3 ID; color: rgba(29,29,31,.75); letter-spacing: -.01em; }
.kb { position: absolute; right: 60px; bottom: 70px; width: 290px; height: 290px; border-radius: 50%; overflow: hidden; background: #fff; box-shadow: 0 30px 70px rgba(29,29,31,.2); z-index: 40; }
.kb #kadi { position: absolute; left: -42px; top: -8px; right: auto; bottom: auto; width: 374px; height: 486px; }
"""
    def prog(k):
        return '<div class="prog">' + "".join(f'<i class="{"on" if j <= k else ""}"></i>' for j in range(4)) + "</div>"
    Q = {1: (0, "Les cheveux afro", "sont sales."), 3: (1, "Les locks, des cheveux", "pas lavés."), 5: (2, "Le cheveu crépu", "est fragile."), 7: (3, "Couper court,", "c'est plus pro.")}
    V = {2: ("Faux.", "Plus sec, pas plus sale.", "l2", [("+ sec", "pas + sale"), ("H₂O", "son vrai besoin")]),
         4: ("Faux.", "Lavées, séchées, entretenues.", "h_locks", [("Lavées", "régulièrement"), ("Retwist", "entretien")]),
         8: ("Faux.", "Le pro, c'est le travail.", "l3", [("Travail", "✓"), ("Attitude", "✓"), ("Texture", "")])}
    spath = "M350 800 " + " ".join(f"Q{350 + (260 if k % 2 else -260) * (1 - k / 16):.0f} {800 - k * 56 - 28} 350 {800 - (k + 1) * 56}" for k in range(13))
    weak = "".join(f'<circle cx="{350 + (260 if k % 2 else -260) * (1 - k / 16) * .5:.0f}" cy="{800 - k * 56 - 28}" r="18"/>' for k in range(1, 12, 2))
    sc = [f'<div id="s0" class="sc"><div class="ey" style="top:560px">Les cheveux afro</div><div class="h" style="top:630px;font-size:170px">{sp("Mythe")}<br><span class="m">{sp("ou vérité ?")}</span></div></div>']
    for i, (k, a1, a2) in Q.items():
        sc.append(f'<div id="s{i}" class="sc">{prog(k)}<div class="ey">Mythe n°{k + 1} sur 4</div><div class="qt">« {sp(a1)} <span class="m">{sp(a2)}</span> »</div></div>')
    for i, (h, sub, img, kv) in V.items():
        k = (i - 2) // 2
        kvh = "".join(f'<div class="{"x" if not s else ""}"><b>{e(b)}</b><small>{e(s)}</small></div>' for b, s in kv)
        sc.append(f'<div id="s{i}" class="sc">{prog(k)}<div class="ey">{e(sub)}</div><div class="h">{sp(h)}</div><div class="card"><img src="photos/{img}.jpg"></div><div class="kv">{kvh}</div></div>')
    sc.append(f'<div id="s6" class="sc">{prog(2)}<div class="ey">Chaque courbe est un point fragile.</div><div class="h">{sp("Vrai.")}</div><svg class="spi" viewBox="0 0 700 820"><path d="{spath}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>{weak}</svg><div class="kv"><div><b>Douceur</b><small>toujours</small></div><div><b>Expertise</b><small>les bonnes mains</small></div></div></div>')
    sc.append(f'<div id="s9" class="sc"><div class="end"><h1>{sp("Ton cheveu")}<br>{sp("n’a rien")}<br><span class="m">{sp("à corriger.")}</span></h1><div class="tag">#FiersDeNosCheveux</div><div class="br">Kadio Coiffure · Longueuil</div></div></div>')
    subs = "".join(f'<div class="sub" id="u{i}">{e(subt(v))}</div>' for i, v in enumerate(VO))
    body = "".join(sc) + subs + '<div class="kb">' + CHAR_SVG + "</div>"
    js = ("const MOUTH = " + json.dumps(MOUTH) + ";\nconst S = " + json.dumps(SCH) + ", L = " + str(LEAD) + ", BG = " + json.dumps(BG) + ";\n" + """
const _ex = (q) => typeof q !== "string" || document.querySelector(q);
const _fin = fin, _kb = kb; fin = function (q, ...r) { if (_ex(q)) _fin(q, ...r); }; kb = function (q, ...r) { if (_ex(q)) _kb(q, ...r); };
const A = (i) => S[i][0], E = (i) => S[i][0] + S[i][1];
tl.set("#root", { backgroundColor: BG[0] }, 0);
S.forEach(function (s, i) {
  show("#s" + i, s[0], i === S.length - 1 ? null : s[0] + s[1]);
  if (i) tl.to("#root", { backgroundColor: BG[i], duration: .7, ease: "power2.inOut" }, s[0] - .2);
  fin("#s" + i + " .ey", s[0] + .1, .8, { opacity: 0, y: 24 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin("#s" + i + " .h .w, #s" + i + " .qt .w", s[0] + .2, .9, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
  fin("#s" + i + " .card", s[0] + .35, 1, { opacity: 0, y: 80, scale: .96 }, { opacity: 1, y: 0, scale: 1, ease: "power3.out" });
  kb("#s" + i + " .card img", s[0] + .35, s[1] + .5, { scale: 1.12 }, { scale: 1.02 });
  document.querySelectorAll("#s" + i + " .kv > div").forEach(function (d, k) { fin(d, s[0] + 1.2 + k * .35, .8, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" }); });
  fin("#s" + i + " .prog i.on:last-of-type", s[0] + .3, .6, { scaleX: 0, transformOrigin: "0 50%" }, { scaleX: 1, ease: "power3.out" });
  show("#u" + i, s[0] + L, s[0] + s[1] - .05); fin("#u" + i, s[0] + L, .4, { opacity: 0 }, { opacity: 1 });
  if (i < S.length - 1) tl.to("#s" + i + " .ey, #s" + i + " .h, #s" + i + " .qt, #s" + i + " .card, #s" + i + " .kv, #s" + i + " .spi", { opacity: 0, duration: .35, ease: "power2.in" }, s[0] + s[1] - .35);
  if (i) cue(s[0] - .15, "woosh-air.wav", .12);
});
fin("#s6 .spi path", A(6) + .4, 2.2, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power2.inOut" });
fin("#s6 .spi circle", A(6) + 2.4, .5, { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, stagger: .12, ease: "power3.out" });
fin(".end .tag", E(9) - 3, .8, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(E(9) - 3, "chime.wav", .25);
fin(".end .br", E(9) - 2.6, .8, { opacity: 0 }, { opacity: 1 });
fin(".kb", .3, 1, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, ease: "power3.out" });
""" + CHAR_JS.split("// Kadi : entrée, bouche, clignements, mouvements")[1].replace('fin("#kadi", .3, .7, { y: 560 }, { y: 0, ease: "back.out(1.4)" }); cue(.3, "pop-long.wav", .2);', "")
          .replace("if (i === 2 || i === 3 || i === 6)", "if (i === 2 || i === 4 || i === 6 || i === 8)"))
    open(os.path.join(D, "index.html"), "w").write(page("Mythe ou vérité", css, body, js, T, ("m657", 20)))
elif F in ("papier1", "papier2"):
    import soundfile as sf, numpy as np, random, re as _re
    KEY = "fiers1" if F == "papier1" else "fiers2"
    VO = json.load(open(os.path.join(R, "vo", "spec.json")))[KEY]["vo"]
    LEAD, TAIL = .3, .45; SCH, t = [], 0.0
    for i in range(len(VO)):
        src = os.path.join(R, "vo", f"{KEY}_{i}.wav"); shutil.copy(src, os.path.join(D, f"{KEY}_{i}.wav"))
        d = sf.info(src).duration; dur = LEAD + d + TAIL + (2.8 if i == len(VO) - 1 else 0); SCH.append((round(t, 2), round(dur, 2))); t += dur
    T = round(t, 2)
    json.dump([{"t": round(a + LEAD, 2), "file": f"{KEY}_{i}.wav"} for i, (a, _) in enumerate(SCH)], open(os.path.join(D, "vo.json"), "w"))
    MOUTH = []
    for i in range(len(VO)):
        a, sr = sf.read(os.path.join(R, "vo", f"{KEY}_{i}.wav"), always_2d=True); a = a.mean(1); hop = sr // 15
        env = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)]); env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
        MOUTH += [[round(SCH[i][0] + LEAD + k / 15, 3), round(float(v), 2)] for k, v in enumerate(env)]
    subt = lambda x: x.replace("Kadyo", "Kadio").replace("loks", "locks").replace("vwa-you", "voyou")
    PAPERS = ["#f7e6c8", "#f9d4bd", "#f1e7b8", "#d6ead2", "#f8d2cb", "#f5deae", "#cfe6e2", "#f7d9c6", "#e6dcf0", "#f7e6c8"]
    if KEY == "fiers2":
        SC = [dict(ey="Fiers de nos cheveux · Épisode 2", ti="Mythe *ou vérité ?*", circle=True),
              dict(ey="Mythe n°1", ti="« Les cheveux afro sont *sales.* »", ph="b10"),
              dict(ey="Verdict", ti="*Faux.*", ph="l2", note="Plus sec, pas plus sale :<br>le sébum descend mal le long des boucles."),
              dict(ey="Mythe n°2", ti="« Les locks, des cheveux *pas lavés.* »", ph="l3"),
              dict(ey="Verdict", ti="*Faux.*", ph="h_locks", note="Lavées, bien séchées,<br>entretenues par un retwist régulier."),
              dict(ey="Mythe n°3", ti="« Le cheveu crépu est *fragile.* »", ph="bt2"),
              dict(ey="Verdict", ti="*Vrai.*", spiral=True, note="Chaque courbe est un point fragile :<br>douceur et bonnes mains."),
              dict(ey="Mythe n°4", ti="« Couper court, c'est *plus pro.* »", ph="l4"),
              dict(ey="Verdict", ti="*Faux.*", ph="h_nattes", note="Le pro, c'est ton travail et ton attitude.<br>Pas la texture de tes cheveux."),
              dict(ey="Fiers de nos cheveux", ti="Ton cheveu n'a rien *à corriger.*", end=True)]
        GEST = [2, 4, 6, 8]
    else:
        SC = [dict(ey="Fiers de nos cheveux · Épisode 1", ti="*Propre ?*", note="Les cheveux courts, c'est plus propre ?", circle=True),
              dict(ey="Ce qu'on entend", strikes=["L'afro ? « Négligé. »", "Les locks ? « Voyou. »", "Les tresses ? « Pas pro. »"]),
              dict(ey="Pourtant", ti="Pas sale. *Différent.*", ph="b10", note="Il pousse en spirale, vers le ciel."),
              dict(ey="L'explication", ti="Plus sec ≠ *plus sale.*", spiral=True, note="Le sébum descend mal<br>le long de la mèche."),
              dict(ey="Ce qu'il lui faut", ti="Eau, huile, temps… *savoir-faire.*", phs=["h_twists", "bt2", "h_nattes"]),
              dict(ey="Locks et tresses", ti="Lavées. Entretenues. *Précises.*", ph="h_locks"),
              dict(ey="Alors", ti="Propre, c'est un cheveu *entretenu.*", ph="l3", note="Pas un cheveu caché."),
              dict(ey="Fiers de nos cheveux", ti="Ce sont *nos racines.*", end=True)]
        GEST = [2, 3, 6]
    random.seed(11)
    def torn(top_only=False, n=34, amp=2.2):
        top = [f"{k * 100 / n:.1f}% {random.uniform(0, amp):.2f}%" for k in range(n + 1)]
        if top_only: return "polygon(" + ",".join(top + ["100% 100%", "0% 100%"]) + ")"
        rgt = [f"{random.uniform(100 - amp, 100):.2f}% {k * 100 / n:.1f}%" for k in range(n + 1)]
        bot = [f"{k * 100 / n:.1f}% {random.uniform(100 - amp, 100):.2f}%" for k in range(n, -1, -1)]
        lft = [f"{random.uniform(0, amp):.2f}% {k * 100 / n:.1f}%" for k in range(n, -1, -1)]
        return "polygon(" + ",".join(top + rgt + bot + lft) + ")"
    def title(s):
        out = []
        for part in _re.split(r"(\*[^*]+\*)", s):
            if part.startswith("*"): out.append(f'<span class="em"><i class="mk"></i>{sp(part[1:-1])}</span>')
            elif part: out.append(sp(part.strip()))
        return " ".join(out)
    css = """
#root { background: #f1e6d3; color: #2b1d14; }
.pg { position: absolute; left: 0; right: 0; top: -40px; bottom: 0; visibility: hidden; box-shadow: 0 -18px 40px rgba(60,35,15,.18); }
.pg .tex { position: absolute; inset: 0; background: url(grain.png); opacity: .16; mix-blend-mode: multiply; }
.pg .lt { position: absolute; inset: 0; background: radial-gradient(90% 60% at 25% 20%, rgba(255,255,255,.35), transparent 65%); }
.ey { position: absolute; left: 90px; top: 190px; font: 800 34px Outfit; letter-spacing: .28em; text-transform: uppercase; color: #b5532b; }
.ti { position: absolute; left: 90px; right: 90px; top: 250px; font: italic 400 112px/1.04 Bodoni; }
.ti.big { top: 620px; font-size: 180px; }
.em { position: relative; display: inline-block; white-space: nowrap; }
.em .mk { position: absolute; left: -14px; right: -14px; top: 50%; height: 48%; background: #f2b33d; opacity: .8; border-radius: 10px 34px 12px 28px; transform: rotate(-1.5deg); transform-origin: 0 50%; z-index: -1; }
.pol { position: absolute; left: 90px; top: 640px; width: 640px; height: 760px; padding: 20px; background: #fffaf2; box-shadow: 0 24px 50px rgba(60,35,15,.28); }
.pol img { width: 100%; height: 100%; object-fit: cover; filter: sepia(.12) contrast(1.05) saturate(1.05); }
.tape { position: absolute; width: 210px; height: 58px; background: rgba(214,190,140,.78); box-shadow: 0 2px 4px rgba(0,0,0,.08); }
.col { position: absolute; width: 400px; height: 480px; padding: 16px; background: #fffaf2; box-shadow: 0 20px 40px rgba(60,35,15,.25); }
.col img { width: 100%; height: 100%; object-fit: cover; filter: sepia(.1); }
.note { position: absolute; left: 90px; width: 560px; top: 1440px; font: 500 50px/1.22 Corm; color: #3a2a1d; }
.strikes { position: absolute; left: 90px; right: 90px; top: 380px; }
.strikes div { position: relative; margin-bottom: 80px; font: italic 400 82px/1.1 Bodoni; display: table; white-space: nowrap; }
.strikes svg { position: absolute; left: -16px; top: 30%; width: calc(100% + 32px); height: 60px; overflow: visible; }
.strikes path, .ink path, .circ path { fill: none; stroke: #b5532b; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }
.ink { position: absolute; left: 160px; top: 600px; width: 560px; height: 820px; overflow: visible; }
.ink .dr { fill: #6a9fb5; }
.circ { position: absolute; overflow: visible; }
.end .tag { position: absolute; left: 90px; top: 1150px; font: 900 48px Outfit; letter-spacing: .06em; color: #b5532b; }
.end .br { position: absolute; left: 90px; top: 1230px; font: 600 38px Corm; letter-spacing: .3em; text-transform: uppercase; }
.sub { position: absolute; left: 70px; right: 440px; top: 1690px; visibility: hidden; z-index: 30; }
.sub span { display: inline; padding: 6px 14px; line-height: 1.5; background: rgba(255,250,242,.92); color: #2b1d14; font: 700 34px Outfit; border-radius: 8px; box-decoration-break: clone; -webkit-box-decoration-break: clone; box-shadow: 0 2px 8px rgba(0,0,0,.08); }
#kadi { right: -10px; bottom: -20px; width: 460px; height: 598px; }
"""
    css = CHAR_CSS.replace(".sub {", ".subx {") + css
    pages = []
    for i, c in enumerate(SC):
        bg = PAPERS[i % len(PAPERS)]; inner = f'<div class="tex"></div><div class="lt"></div><div class="ey">{e(c["ey"])}</div>'
        big = not (c.get("ph") or c.get("phs") or c.get("spiral") or c.get("strikes"))
        if c.get("ti"): inner += f'<div class="ti{" big" if big else ""}">{title(c["ti"])}</div>'
        if c.get("ph"):
            rot = -3 if i % 2 else 2.5
            inner += f'<div class="pol" style="transform:rotate({rot}deg);clip-path:{torn(n=30, amp=1.2)}"><img src="photos/{c["ph"]}.jpg"></div>'
            inner += f'<i class="tape" style="left:{80 + (i % 3) * 30}px;top:618px;transform:rotate(-7deg)"></i><i class="tape" style="left:560px;top:1370px;transform:rotate(9deg)"></i>'
        if c.get("phs"):
            for k, p in enumerate(c["phs"]):
                inner += f'<div class="col" style="left:{70 + k * 150}px;top:{620 + k * 120}px;transform:rotate({[-6, 3, -2][k]}deg);clip-path:{torn(n=24, amp=1.4)}"><img src="photos/{p}.jpg"></div>'
        if c.get("strikes"):
            inner += '<div class="strikes">' + "".join(f'<div>{e(s)}<svg viewBox="0 0 100 10" preserveAspectRatio="none"><path d="M0 6 C15 2 30 9 45 5 S75 2 100 6" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" vector-effect="non-scaling-stroke"/></svg></div>' for s in c["strikes"]) + "</div>"
        if c.get("spiral"):
            sp_ = "M280 800 " + " ".join(f"Q{280 + (220 if k % 2 else -220) * (1 - k / 18):.0f} {800 - k * 56 - 28} 280 {800 - (k + 1) * 56}" for k in range(13))
            dr = "".join(f'<ellipse class="dr d{k}" cx="{470 + k * 30}" cy="{120 + k * 40}" rx="16" ry="22"/>' for k in range(2))
            inner += f'<svg class="ink" viewBox="0 0 560 820"><path d="{sp_}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>{dr}</svg>'
        if c.get("note"): inner += f'<div class="note">{c["note"]}</div>'
        if c.get("end"): inner += '<div class="end"><div class="tag">#FiersDeNosCheveux</div><div class="br">Kadio Coiffure · Longueuil</div></div>'
        if c.get("circle"):
            inner += '<svg class="circ" style="left:60px;top:560px;width:960px;height:420px" viewBox="0 0 960 420"><path d="M120 230 C120 90 840 60 880 200 C910 330 300 380 140 300 C90 270 110 160 260 120" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
        clip = torn(top_only=True, n=40, amp=1.6)
        pages.append(f'<div id="p{i}" class="pg" style="background:{bg};clip-path:{clip};z-index:{10 + i}">{inner}</div>')
    subs = "".join(f'<div class="sub" id="u{i}"><span>{e(subt(v))}</span></div>' for i, v in enumerate(VO))
    body = "".join(pages) + subs + CHAR_SVG
    js = ("const MOUTH = " + json.dumps(MOUTH) + ";\nconst S = " + json.dumps(SCH) + ", L = " + str(LEAD) + ";\n" + """
const A = (i) => S[i][0], E = (i) => S[i][0] + S[i][1];
S.forEach(function (s, i) {
  const p = "#p" + i, t = s[0];
  show(p, t, i === S.length - 1 ? null : s[0] + s[1] + .9);
  if (i) { fin(p, t - .1, .8, { yPercent: 104, rotate: i %% 2 ? 1.2 : -1.2 }, { yPercent: 0, rotate: 0, ease: "power3.inOut" }); cue(t - .1, "sweep-small.wav", .25); }
  fin(p + " .ey", t + .4, .7, { opacity: 0, x: -30 }, { opacity: 1, x: 0, ease: "power3.out" });
  fin(p + " .ti .w", t + .5, .8, { opacity: 0, y: 36 }, { opacity: 1, y: 0, stagger: .07, ease: "power3.out" });
  const nw = document.querySelectorAll(p + " .ti .w").length;
  fin(p + " .mk", t + .9 + nw * .07, .6, { scaleX: 0 }, { scaleX: 1, ease: "power2.inOut" });
  if (document.querySelector(p + " .mk")) cue(t + .9 + nw * .07, "swoosh-wind.wav", .18);
  fin(p + " .pol", t + .55, 1.0, { y: 160, opacity: 0, rotate: "+=8" }, { y: 0, opacity: 1, rotate: "-=8", ease: "power3.out" });
  kb(p + " .pol img", t + .55, s[1] + 1, { scale: 1.12 }, { scale: 1.0 });
  fin(p + " .tape", t + 1.3, .35, { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, stagger: .15, ease: "power2.out" });
  document.querySelectorAll(p + " .col").forEach(function (c, k) { fin(c, t + .6 + k * .45, .9, { y: 200, opacity: 0, rotate: "+=10" }, { y: 0, opacity: 1, rotate: "-=10", ease: "power3.out" }); cue(t + .6 + k * .45, "shutter-vintage.wav", .15); });
  document.querySelectorAll(p + " .strikes > div").forEach(function (d, k) { const tt = t + .5 + k * (s[1] - 1) / 3;
    fin(d, tt, .6, { opacity: 0, x: -40 }, { opacity: 1, x: 0, ease: "power3.out" });
    fin(d.querySelector("path"), tt + .7, .45, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power2.in" }); cue(tt + .8, "swoosh-wind.wav", .2); });
  fin(p + " .ink path", t + .6, Math.min(3, s[1] * .5), { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power1.inOut" });
  document.querySelectorAll(p + " .ink .dr").forEach(function (d, k) { fin(d, t + 1.4 + k * .5, 1.8, { y: -40, opacity: 0 }, { y: 260, opacity: 1, ease: "power2.in" }); tl.to(d, { opacity: 0, duration: .4 }, t + 3.2 + k * .5); });
  fin(p + " .circ path", t + 1.6, 1.0, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power2.inOut" });
  fin(p + " .note", t + Math.min(2.2, s[1] * .45), .8, { opacity: 0, y: 24 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(p + " .end .tag", E(i) - 3, .7, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(p + " .end .br", E(i) - 2.6, .7, { opacity: 0 }, { opacity: 1 });
  if (i === S.length - 1) cue(E(i) - 3, "chime.wav", .25);
  show("#u" + i, t + L, s[0] + s[1] - .05); fin("#u" + i, t + L, .3, { opacity: 0 }, { opacity: 1 });
});
""".replace("%%", "%") + CHAR_JS.replace("if (i === 2 || i === 3 || i === 6)", "if (" + json.dumps(GEST) + ".indexOf(i) >= 0)"))
    open(os.path.join(D, "index.html"), "w").write(page("Fiers de nos cheveux · Papier", css, body, js, T, ("m657", 0 if KEY == "fiers1" else 20)))
elif F in ("ep3", "ep4", "ep5"):
    import soundfile as sf, numpy as np
    KEY = {"ep3": "fiers3", "ep4": "fiers4", "ep5": "fiers5"}[F]
    VO = json.load(open(os.path.join(R, "vo", "spec.json")))[KEY]["vo"]
    LEAD, TAIL = .3, .45; SCH, t = [], 0.0
    for i in range(len(VO)):
        src = os.path.join(R, "vo", f"{KEY}_{i}.wav"); shutil.copy(src, os.path.join(D, f"{KEY}_{i}.wav"))
        d = sf.info(src).duration; dur = LEAD + d + TAIL + (2.8 if i == len(VO) - 1 else 0); SCH.append((round(t, 2), round(dur, 2))); t += dur
    T = round(t, 2)
    json.dump([{"t": round(a + LEAD, 2), "file": f"{KEY}_{i}.wav"} for i, (a, _) in enumerate(SCH)], open(os.path.join(D, "vo.json"), "w"))
    MOUTH = []
    for i in range(len(VO)):
        a, sr = sf.read(os.path.join(R, "vo", f"{KEY}_{i}.wav"), always_2d=True); a = a.mean(1); hop = sr // 15
        env = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)]); env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
        MOUTH += [[round(SCH[i][0] + LEAD + k / 15, 3), round(float(v), 2)] for k, v in enumerate(env)]
    subt = lambda x: x.replace("Kadyo", "Kadio").replace("loks", "locks").replace("Kraoune Act", "CROWN Act")
    HEAD = ("const MOUTH = " + json.dumps(MOUTH) + ";\nconst S = " + json.dumps(SCH) + ", L = " + str(LEAD) + ";\n"
            "const _ex = (q) => typeof q !== 'string' || document.querySelector(q);\n"
            "const _fin = fin, _kb = kb; fin = function (q, ...r) { if (_ex(q)) _fin(q, ...r); }; kb = function (q, ...r) { if (_ex(q)) _kb(q, ...r); };\n"
            "const A = (i) => S[i][0], E = (i) => S[i][0] + S[i][1];\n"
            "S.forEach(function (s, i) { show('#u' + i, s[0] + L, s[0] + s[1] - .05); fin('#u' + i, s[0] + L, .3, { opacity: 0 }, { opacity: 1 }); });\n")
    subs = "".join(f'<div class="sub" id="u{i}"><span>{e(subt(v))}</span></div>' for i, v in enumerate(VO))
    FONTS = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
.sc { position: absolute; inset: 0; visibility: hidden; }
#kadi { right: -10px; bottom: -20px; width: 460px; height: 598px; }
.sub { position: absolute; left: 70px; right: 450px; top: 1680px; visibility: hidden; z-index: 30; }
"""
    css0 = CHAR_CSS.replace(".sub {", ".subx {") + FONTS

    if F == "ep3":
        SC = [("POURQUOI", "Pourquoi nos cheveux ne seraient pas « propres » ?", None, None),
              ("NORMES", "Des normes de beauté écrites sans nous.", None, ["l2", "h_twists", "b10"]),
              ("TIGNON", "Louisiane : la loi du tignon.", "1786", None),
              ("STYLE", "Elles en ont fait un accessoire de style.", None, ["h_chignon", "bt1", "h_nattes"]),
              ("CORRIGER", "« Corrige tes cheveux. »", None, ["l3", "l4", "b12"]),
              ("CROWN", "CROWN Act : des lois qui protègent nos coiffures.", "2019", None),
              ("HISTOIRE", "Pas une mode. Une histoire.", None, ["h_locks", "bt2", "h_croises"]),
              ("FIERTÉ", "Et on la porte fièrement.", None, None)]
        css = css0 + """
#root { background: #140f0b; color: #f4ece0; font-family: ID; }
.bw { position: absolute; left: -40px; top: 160px; font: 900 330px/0.85 ID; letter-spacing: -.06em; color: rgba(244,236,224,.06); white-space: nowrap; }
.yr { position: absolute; left: 70px; top: 420px; font: 900 300px/1 ID; letter-spacing: -.06em; color: #f2c46d; }
.stk { position: absolute; left: 120px; top: 360px; width: 600px; height: 780px; perspective: 1600px; }
.stk .c { position: absolute; inset: 0; border-radius: 34px; overflow: hidden; box-shadow: 0 40px 80px rgba(0,0,0,.65); }
.stk .c img { width: 100%; height: 100%; object-fit: cover; }
.sen { position: absolute; left: 70px; right: 70px; top: 1220px; font: 700 76px/1.1 ID; letter-spacing: -.035em; }
.sen .w { color: rgba(244,236,224,.25); }
.sc.np .sen { top: 760px; font-size: 104px; }
.sc.yrs .sen { top: 800px; }
.leak { position: absolute; width: 1400px; height: 1400px; left: -200px; top: 200px; border-radius: 50%; background: radial-gradient(circle, rgba(255,150,60,.45), rgba(255,90,40,.15) 40%, transparent 68%); mix-blend-mode: screen; opacity: 0; z-index: 20; pointer-events: none; }
.tag { position: absolute; left: 70px; top: 1100px; font: 900 48px ID; color: #f2c46d; }
.br { position: absolute; left: 70px; top: 1170px; font: 700 34px ID; color: rgba(244,236,224,.6); }
.src { position: absolute; left: 70px; top: 1560px; font: 700 24px ID; color: rgba(244,236,224,.45); }
.sub span { display: inline; padding: 6px 14px; line-height: 1.5; background: rgba(0,0,0,.55); color: #fff; font: 700 34px ID; border-radius: 8px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
"""
        body = ""
        for i, (bw, sen, yr, phs) in enumerate(SC):
            cls = "sc" + (" np" if not phs and not yr else "") + (" yrs" if yr else "")
            h = f'<div id="s{i}" class="{cls}"><div class="bw">{e(bw)}</div>'
            if yr: h += f'<div class="yr">{yr}</div>'
            if phs: h += '<div class="stk">' + "".join(f'<div class="c c{k}"><img src="photos/{p}.jpg"></div>' for k, p in enumerate(phs)) + "</div>"
            h += f'<div class="sen">{sp(sen)}</div>'
            if i == 2: h += '<div class="src">Loi du tignon, gouverneur Miró, Louisiane, 1786</div>'
            if i == 5: h += '<div class="src">CROWN Act : Californie 2019, puis d\'autres États américains</div>'
            if i == len(SC) - 1: h += '<div class="tag">#FiersDeNosCheveux</div><div class="br">Kadio Coiffure · Longueuil</div>'
            body += h + "</div>"
        body += '<div class="leak"></div>' + subs + '<div class="layer vig"></div>' + CHAR_SVG
        js = HEAD + """
S.forEach(function (s, i) {
  const p = "#s" + i, t = s[0], d = s[1];
  show(p, t, i === S.length - 1 ? null : t + d);
  if (i) { fin(p, t, .6, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" }); cue(t - .1, "woosh-air.wav", .15); }
  tl.fromTo(".leak", { opacity: 0, x: -600 }, { opacity: 1, x: 200, duration: .5, ease: "sine.in", immediateRender: false }, t - .3); tl.to(".leak", { opacity: 0, x: 900, duration: .6, ease: "sine.out" }, t + .2);
  kb(p + " .bw", t, d + .6, { x: 80 }, { x: -220 });
  fin(p + " .yr", t + .2, 1.1, { opacity: 0, scale: 1.4, filter: "blur(18px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" });
  if (document.querySelector(p + " .yr")) cue(t + .3, "bass.wav", .4);
  document.querySelectorAll(p + " .stk .c").forEach(function (c, k) {
    const z = (2 - k) * -180, x = (2 - k) * 90, yy = (2 - k) * -40;
    fin(c, t + .2 + k * .2, 1.2, { opacity: 0, x: x + 300, y: yy, z: z - 300, rotateY: -25 }, { opacity: 1, x: x, y: yy, z: z, rotateY: -10, ease: "power3.out" });
    tl.to(c, { x: x - 60, rotateY: -4, duration: d, ease: "sine.inOut" }, t + 1.4);
    tl.set(c, { filter: k < 2 ? "brightness(" + (.45 + k * .2) + ") blur(" + (2 - k) + "px)" : "none" }, 0);
  });
  const ws = document.querySelectorAll(p + " .sen .w"), n = ws.length, t0 = t + L + .1, span = Math.max(1, d - L - .8);
  fin(p + " .sen .w", t + .3, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .04, ease: "power3.out" });
  ws.forEach(function (w, k) { tl.to(w, { color: "#f4ece0", duration: .25 }, t0 + span * k / n); });
  fin(p + " .src", t + 1.2, .8, { opacity: 0 }, { opacity: 1 });
  fin(p + " .tag", E(i) - 3, .7, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(p + " .br", E(i) - 2.6, .7, { opacity: 0 }, { opacity: 1 });
});
cue(E(S.length - 1) - 3, "chime.wav", .25);
""" + CHAR_JS.replace("if (i === 2 || i === 3 || i === 6)", "if ([2, 5, 6].indexOf(i) >= 0)")
        open(os.path.join(D, "index.html"), "w").write(page("Une histoire de racines", css, body, js, T, ("m288", 10)))

    elif F == "ep4":
        AUR = [("#ff8fb3", "#ffc36b", "#7b8cff", "#2a1f4f"), ("#6ee7d8", "#7b8cff", "#c084fc", "#14213d"), ("#ffb86b", "#ff6b8a", "#8b5cf6", "#2b1435"),
               ("#7dd3fc", "#a78bfa", "#f472b6", "#1e1b4b"), ("#fde68a", "#fb923c", "#f472b6", "#3b1d2e"), ("#86efac", "#67e8f9", "#a78bfa", "#132a33")]
        css = css0 + """
#root { background: #2a1f4f; color: #fff; font-family: ID; }
.au { position: absolute; inset: -300px; filter: blur(70px) saturate(1.2); }
.au i { position: absolute; width: 900px; height: 900px; border-radius: 50%; opacity: .9; }
.gl { position: absolute; background: rgba(255,255,255,.14); backdrop-filter: blur(30px) saturate(1.6); -webkit-backdrop-filter: blur(30px) saturate(1.6); border: 1.5px solid rgba(255,255,255,.35); border-radius: 52px; box-shadow: inset 0 1px 0 rgba(255,255,255,.5), 0 30px 60px rgba(0,0,0,.18); }
.pill { left: 70px; top: 170px; padding: 18px 34px; font: 700 34px ID; border-radius: 999px; }
.h { position: absolute; left: 70px; right: 70px; top: 300px; font: 700 112px/1.02 ID; letter-spacing: -.045em; }
.cards { position: absolute; left: 70px; right: 70px; top: 760px; display: flex; flex-wrap: wrap; gap: 26px; }
.cards .gl { position: relative; padding: 40px 44px; min-width: 420px; }
.cards small { display: block; font: 700 30px ID; opacity: .75; } .cards b { display: block; margin-top: 10px; font: 700 96px/1 ID; letter-spacing: -.04em; }
.num { position: absolute; left: 70px; right: 70px; top: 560px; padding: 60px 56px; }
.num b { display: block; font: 900 260px/0.9 ID; letter-spacing: -.06em; }
.num p { margin-top: 26px; font: 700 50px/1.18 ID; letter-spacing: -.02em; }
.num small { display: block; margin-top: 20px; font: 700 28px ID; opacity: .7; }
.src { position: absolute; left: 70px; top: 1580px; font: 700 26px ID; opacity: .7; }
.tag { position: absolute; left: 70px; top: 1120px; font: 900 50px ID; }
.sub span { display: inline; padding: 6px 14px; line-height: 1.5; background: rgba(0,0,0,.35); color: #fff; font: 700 34px ID; border-radius: 10px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
"""
        au = '<div class="au">' + "".join(f'<i class="a{k}"></i>' for k in range(3)) + "</div>"
        body = au
        body += f'<div id="s0" class="sc"><div class="gl pill" style="position:absolute">Étude Dove CROWN · 2019</div><div class="h" style="top:640px;font-size:150px">{sp("Un chiffre")}<br>{sp("pour comprendre.")}</div></div>'
        body += f'<div id="s1" class="sc"><div class="h">{sp("Les cheveux naturels, traités pareil au travail ?")}</div><div class="cards"><div class="gl"><small>Année</small><b>2019</b></div><div class="gl"><small>Femmes interrogées</small><b>2 000</b></div><div class="gl"><small>Pays</small><b>États-Unis</b></div></div></div>'
        body += '<div id="s2" class="sc"><div class="gl num"><b><span class="cnt" data-to="1.5" data-dec="1">0</span> ×</b><p>plus susceptibles d\'avoir été renvoyées chez elles à cause de leurs cheveux*</p><small>* ou de connaître quelqu\'un à qui c\'est arrivé</small></div></div>'
        body += '<div id="s3" class="sc"><div class="gl num"><b><span class="cnt" data-to="80" data-dec="0">0</span> %</b><p>plus nombreuses à penser devoir changer leurs cheveux naturels pour être acceptées au bureau</p></div></div>'
        body += f'<div id="s4" class="sc"><div class="h" style="top:600px;font-size:130px">{sp("Pas le cheveu.")}<br>{sp("Le regard.")}</div></div>'
        body += f'<div id="s5" class="sc"><div class="h" style="top:420px;font-size:118px">{sp("Tes cheveux sont les bienvenus.")}<br>{sp("Tels qu’ils sont.")}</div><div class="tag">#FiersDeNosCheveux · Kadio Coiffure</div></div>'
        body += '<div class="src">Source : Dove CROWN Research Study, 2019 (2 000 femmes, États-Unis)</div>' + subs + CHAR_SVG
        js = HEAD + "const AUR = " + json.dumps(AUR) + ";\n" + """
const P = [[-100, -50], [500, 200], [100, 900]];
document.querySelectorAll(".au i").forEach(function (b, k) { tl.set(b, { left: P[k][0], top: P[k][1], backgroundColor: AUR[0][k] }, 0);
  tl.to(b, { x: k % 2 ? 260 : -220, y: k ? -260 : 240, duration: S[S.length - 1][0] + S[S.length - 1][1], ease: "sine.inOut" }, 0); });
tl.set("#root", { backgroundColor: AUR[0][3] }, 0);
S.forEach(function (s, i) {
  const p = "#s" + i, t = s[0], d = s[1];
  show(p, t, i === S.length - 1 ? null : t + d);
  if (i) { document.querySelectorAll(".au i").forEach(function (b, k) { tl.to(b, { backgroundColor: AUR[i][k], duration: 1.2, ease: "sine.inOut" }, t - .4); }); tl.to("#root", { backgroundColor: AUR[i][3], duration: 1.2 }, t - .4); cue(t - .1, "woosh-air.wav", .12); }
  fin(p + " .pill", t + .2, .8, { opacity: 0, y: -20 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(p + " .h .w", t + .25, .9, { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .05, ease: "power3.out" });
  document.querySelectorAll(p + " .cards .gl").forEach(function (c, k) { fin(c, t + 1 + k * .5, .9, { opacity: 0, y: 60, scale: .95 }, { opacity: 1, y: 0, scale: 1, ease: "power3.out" }); });
  fin(p + " .num", t + .2, 1, { opacity: 0, y: 80, scale: .96 }, { opacity: 1, y: 0, scale: 1, ease: "power3.out" });
  document.querySelectorAll(p + " .cnt").forEach(function (c) { const to = +c.dataset.to, dec = +c.dataset.dec, N = 24;
    for (let k = 0; k <= N; k++) { const v = to * (1 - Math.pow(1 - k / N, 3)); tl.set(c, { textContent: v.toFixed(dec).replace(".", ",") }, t + .6 + k * .06); } cue(t + .6, "sweep-small.wav", .2); cue(t + 2.1, "bass.wav", .35); });
  fin(p + " .num p, " + p + " .num small", t + 1.0, .8, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .3, ease: "power3.out" });
  fin(p + " .tag", E(i) - 3, .7, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power3.out" });
});
fin(".src", A(2), .8, { opacity: 0 }, { opacity: .7 }); tl.to(".src", { opacity: 0, duration: .4 }, A(4));
tl.set(".src", { opacity: .7 }, A(5) + 1); cue(E(S.length - 1) - 3, "chime.wav", .25);
""" + CHAR_JS.replace("if (i === 2 || i === 3 || i === 6)", "if ([2, 3, 4].indexOf(i) >= 0)")
        open(os.path.join(D, "index.html"), "w").write(page("Le chiffre", css, body, js, T, ("m169", 5)))

    else:
        SC = [("CHAQUE TEXTURE", "est une couronne.", None, "#1d1d1f", "#ffc21a"),
              ("AFRO", "pousse vers le ciel", "b10", "#ff6a3d", "#1d1d1f"),
              ("LOCKS", "le temps et la patience", "h_locks", "#2f9e6e", "#fff7e6"),
              ("TRESSES", "ligne par ligne", "h_nattes", "#3d5afe", "#fff7e6"),
              ("TWISTS", "légers, en mouvement", "h_twists", "#ff5fa2", "#1d1d1f"),
              ("COUPES", "tracées au millimètre", "b2", "#ffc21a", "#1d1d1f"),
              ("LA TIENNE.", "pas une seule façon d'être beau", None, "#fff7e6", "#1d1d1f"),
              ("PORTE TA", "couronne.", None, "#1d1d1f", "#ffc21a")]
        css = css0 + """
#root { background: #1d1d1f; font-family: ID; }
.blk { position: absolute; inset: 0; }
.big { position: absolute; left: 60px; right: 40px; top: 210px; font: 900 190px/.86 ID; letter-spacing: -.055em; text-transform: uppercase; white-space: nowrap; }
.small { position: absolute; left: 66px; top: 420px; font: 700 54px ID; letter-spacing: -.02em; }
.circ { position: absolute; left: 140px; top: 600px; width: 800px; height: 800px; }
.circ .ph { position: absolute; inset: 60px; border-radius: 50%; overflow: hidden; visibility: visible; }
.circ .ph img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.circ svg { position: absolute; inset: 0; overflow: visible; }
.circ circle { fill: none; stroke-width: 6; stroke-dasharray: 18 22; }
.crown { position: absolute; left: 240px; top: 700px; width: 600px; height: 420px; overflow: visible; }
.crown path { fill: none; stroke-width: 22; stroke-linecap: round; stroke-linejoin: round; }
.grid { position: absolute; left: 70px; right: 70px; top: 660px; display: flex; flex-wrap: wrap; gap: 30px; justify-content: center; }
.grid i { width: 280px; height: 280px; border-radius: 50%; background-size: cover; background-position: center; border: 10px solid; }
.tag { position: absolute; left: 66px; top: 1240px; font: 900 50px ID; }
.br { position: absolute; left: 66px; top: 1310px; font: 700 34px ID; opacity: .7; }
.sub span { display: inline; padding: 6px 14px; line-height: 1.5; background: rgba(0,0,0,.6); color: #fff; font: 700 34px ID; border-radius: 10px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
"""
        body = ""
        cols = ["#ff6a3d", "#2f9e6e", "#3d5afe", "#ff5fa2", "#ffc21a", "#1d1d1f"]
        for i, (big, small, ph, bg, fg) in enumerate(SC):
            h = f'<div id="s{i}" class="sc" style="color:{fg}"><div class="blk" style="background:{bg}"></div><div class="big" style="font-size:{min(190, int(960 / (0.6 * len(big))))}px">{sp(big)}</div><div class="small">{sp(small)}</div>'
            if ph: h += f'<div class="circ"><div class="ph"><img src="photos/{ph}.jpg"></div><svg viewBox="0 0 800 800"><circle cx="400" cy="400" r="380" stroke="{fg}"/></svg></div>'
            if i in (0, 7): h += f'<svg class="crown" viewBox="0 0 600 420"><path d="M40 380 L70 110 L190 240 L300 40 L410 240 L530 110 L560 380 Z" stroke="{fg}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
            if i == 6: h += '<div class="grid">' + "".join(f'<i style="background-image:url(photos/{p}.jpg);border-color:{c}"></i>' for p, c in zip(["b10", "h_locks", "h_nattes", "h_twists", "b2", "l3"], cols)) + "</div>"
            if i == 7: h += f'<div class="tag" style="top:1200px">#FiersDeNosCheveux</div><div class="br" style="top:1270px">Kadio Coiffure · Longueuil</div>'
            body += h + "</div>"
        body += subs + CHAR_SVG
        js = HEAD + """
S.forEach(function (s, i) {
  const p = "#s" + i, t = s[0], d = s[1];
  show(p, t, i === S.length - 1 ? null : t + d + .7); tl.set(p, { zIndex: 5 + i }, 0);
  if (i) { fin(p + " .blk", t - .05, .65, { clipPath: "polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)" }, { clipPath: "polygon(0% -20%, 100% 0%, 100% 100%, 0% 100%)", ease: "power4.inOut" }); cue(t - .05, "whoosh-fast.wav", .3); }
  fin(p + " .big .ch", t + .35, .55, { yPercent: 110, opacity: 0 }, { yPercent: 0, opacity: 1, stagger: .03, ease: "power4.out" }); cue(t + .35, "pop-hard.wav", .2);
  fin(p + " .small .w", t + .8, .6, { opacity: 0, x: -30 }, { opacity: 1, x: 0, stagger: .06, ease: "power3.out" });
  fin(p + " .circ .ph", t + .5, .9, { scale: 0 }, { scale: 1, ease: "back.out(1.4)" });
  kb(p + " .circ img", t + .5, d + .8, { scale: 1.25 }, { scale: 1.05 });
  fin(p + " .circ svg", t + .7, d + .6, { rotate: 0, opacity: 0, transformOrigin: "50% 50%" }, { rotate: 120, opacity: 1, ease: "none" });
  fin(p + " .crown path", t + .9, 1.4, { strokeDashoffset: 1 }, { strokeDashoffset: 0, ease: "power2.inOut" });
  if (document.querySelector(p + " .crown")) cue(t + .9, "sparkle.wav", .3);
  document.querySelectorAll(p + " .grid i").forEach(function (g, k) { fin(g, t + .6 + k * .18, .6, { scale: 0, rotate: -40 }, { scale: 1, rotate: 0, ease: "back.out(2)" }); cue(t + .6 + k * .18, "pop-bubble.wav", .15); });
  fin(p + " .tag", E(i) - 3, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power3.out" }); fin(p + " .br", E(i) - 2.6, .6, { opacity: 0 }, { opacity: .7 });
});
cue(E(S.length - 1) - 3, "chime.wav", .25);
""" + CHAR_JS.replace("if (i === 2 || i === 3 || i === 6)", "if ([1, 3, 5, 7].indexOf(i) >= 0)")
        open(os.path.join(D, "index.html"), "w").write(page("Toutes nos couronnes", css, body, js, T, ("m623", 25)))
elif F in ("coif1", "coif3"):
    T = 15.0
    BR = dict(ink="#1d1611", cream="#fbf4ea", ac="#e0673f", ac2="#2f6f62", soft="#f3d9c6")
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
:root { --ink: %(ink)s; --cream: %(cream)s; --ac: %(ac)s; --ac2: %(ac2)s; --soft: %(soft)s; }
#root { background: var(--cream); color: var(--ink); font-family: ID; }
.sc { position: absolute; inset: 0; visibility: hidden; }
.cap { position: absolute; left: 80px; right: 80px; top: 200px; font: 900 96px/1.0 ID; letter-spacing: -.045em; z-index: 20; }
.cap .a { color: var(--ac); }
.end { position: absolute; inset: 0; background: var(--ink); color: var(--cream); visibility: hidden; z-index: 50; }
.end h1 { position: absolute; left: 80px; right: 80px; top: 640px; font: 900 116px/1.0 ID; letter-spacing: -.05em; }
.end h1 .a { color: var(--ac); }
.logo { position: absolute; left: 80px; top: 200px; font: 900 64px ID; letter-spacing: -.04em; }
.logo i { font-style: normal; color: var(--ac); }
.btn { position: absolute; left: 80px; top: 1180px; padding: 34px 60px; border-radius: 999px; background: var(--ac); color: #fff; font: 900 52px ID; letter-spacing: -.02em; }
.url { position: absolute; left: 84px; top: 1330px; font: 700 40px ID; opacity: .75; }
.finger { position: absolute; width: 120px; height: 120px; margin: -60px 0 0 -60px; border-radius: 50%%; background: rgba(29,22,17,.22); border: 6px solid #fff; box-shadow: 0 10px 30px rgba(0,0,0,.25); z-index: 30; visibility: hidden; }
.ring { position: absolute; width: 120px; height: 120px; margin: -60px 0 0 -60px; border-radius: 50%%; border: 6px solid var(--ac); z-index: 29; opacity: 0; }
.photo { position: absolute; overflow: hidden; border-radius: 40px; }
.photo img { position: absolute; inset: 0; width: 100%%; height: 100%%; object-fit: cover; transform-origin: 50%% 50%%; }
""" % BR
    END = """<div class="end"><div class="logo">Coiff<i>Ici</i></div><h1>%s</h1><div class="btn">Réserver maintenant</div><div class="url">coiffici.codunk.site</div></div>"""
    END_JS = """
const TE = 12.8; show(".end", TE, null); fin(".end", TE, .6, { clipPath: "circle(0% at 50% 60%)" }, { clipPath: "circle(150% at 50% 60%)", ease: "power3.inOut" }); cue(TE, "whoosh-cine.wav", .35);
fin(".end .logo", TE + .4, .5, { opacity: 0, y: -20 }, { opacity: 1, y: 0, ease: "power3.out" });
fin(".end h1 .w", TE + .5, .6, { opacity: 0, y: 50 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" }); cue(TE + .5, "bass.wav", .35);
fin(".end .btn", TE + 1.1, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(TE + 1.1, "pop-bubble.wav", .3);
tl.to(".end .btn", { scale: 1.05, duration: .3, yoyo: true, repeat: 1, ease: "sine.inOut" }, TE + 1.7);
fin(".end .url", TE + 1.4, .5, { opacity: 0 }, { opacity: .75 });
"""
    def finger_js(pts):
        # pts: [(t, x, y, tap)]
        out = 'tl.set(".finger", { autoAlpha: 0 }, 0);\n'
        t0 = pts[0][0]
        out += f'tl.set(".finger", {{ autoAlpha: 1, left: {pts[0][1]}, top: {pts[0][2]} }}, {t0});\n'
        out += f'fin(".finger", {t0}, .4, {{ scale: 0 }}, {{ scale: 1, ease: "back.out(2)" }});\n'
        for t, x, y, tap in pts[1:]:
            out += f'tl.to(".finger", {{ left: {x}, top: {y}, duration: .6, ease: "power3.inOut" }}, {t - .6});\n'
            if tap:
                out += f'tl.to(".finger", {{ scale: .8, duration: .1, yoyo: true, repeat: 1 }}, {t}); cue({t}, "click.wav", .45);\n'
                out += f'tl.set(".ring", {{ left: {x}, top: {y} }}, {t}); tl.fromTo(".ring", {{ opacity: .9, scale: .6 }}, {{ opacity: 0, scale: 2.2, duration: .5, ease: "power2.out", immediateRender: false }}, {t});\n'
        return out
    if F == "coif1":
        body = f"""
<div id="s0" class="sc">
 <svg style="position:absolute;left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920">
  <rect x="0" y="1500" width="1080" height="420" fill="#ead8c3"/>
  <rect x="240" y="560" width="600" height="940" rx="14" fill="#8a4b2f"/><rect x="255" y="575" width="570" height="925" fill="#fff3e2"/>
  <g id="door" style="transform-origin:255px 1030px"><rect x="255" y="575" width="570" height="925" rx="8" fill="var(--ac)"/>
   <rect x="315" y="640" width="450" height="300" rx="10" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="10"/><rect x="315" y="1000" width="450" height="420" rx="10" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="10"/>
   <circle cx="760" cy="1060" r="24" fill="#f2c46d"/></g>
  <g id="bell"><rect x="880" y="900" width="90" height="150" rx="20" fill="#2b211b"/><circle cx="925" cy="975" r="26" fill="#f2c46d"/></g>
  <g id="waves" fill="none" stroke="var(--ac)" stroke-width="8" stroke-linecap="round"><path d="M1000 930 q30 45 0 90"/><path d="M1030 900 q50 75 0 150"/></g>
 </svg>
 <svg id="pro" style="position:absolute;left:320px;top:700px;width:440px;height:820px" viewBox="0 0 440 820">
  <circle cx="220" cy="110" r="88" fill="#1d1511"/><circle cx="220" cy="40" r="50" fill="#1d1511"/>
  <ellipse cx="220" cy="150" rx="66" ry="78" fill="#7a4a2e"/>
  <circle cx="196" cy="146" r="7" fill="#1d1511"/><circle cx="244" cy="146" r="7" fill="#1d1511"/><path d="M200 182 q20 16 40 0" stroke="#4a1f14" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M90 820 C90 400 140 260 220 260 C300 260 350 400 350 820 Z" fill="var(--ac2)"/>
  <g id="case"><rect x="300" y="560" width="140" height="110" rx="16" fill="#2b211b"/><rect x="345" y="535" width="50" height="30" rx="10" fill="none" stroke="#2b211b" stroke-width="10"/><rect x="300" y="600" width="140" height="10" fill="#f2c46d"/></g>
 </svg>
 <div class="cap" id="c0">{sp("Ta coiffeuse")}<br><span class="a">{sp("est là.")}</span></div>
</div>
<div id="s1" class="sc" style="background:var(--soft)"><div class="photo" id="p1" style="left:90px;top:520px;width:900px;height:1100px"><img src="photos/h_twists.jpg"></div><div class="cap">{sp("Chez toi.")} <span class="a">{sp("Pendant les twists.")}</span></div></div>
<div id="s2" class="sc" style="background:var(--cream)">
 <div style="position:absolute;left:150px;top:420px;width:780px;height:1180px;border-radius:390px 390px 40px 40px;background:#d9c2a6;box-shadow:inset 0 0 0 26px #b88a5a"></div>
 <div class="photo" id="p2" style="left:176px;top:446px;width:728px;height:1128px;border-radius:364px 364px 18px 18px"><img src="photos/bt2.jpg"></div>
 <div class="cap">{sp("Et le résultat,")} <span class="a">{sp("dans ton miroir.")}</span></div></div>
{END % (sp("Réserve ta coiffure") + "<br><span class='a'>" + sp("à domicile.") + "</span>")}"""
        js = """
show("#s0", 0, 6.4); show("#s1", 6.0, 9.8); show("#s2", 9.4, null);
cue(.15, "doorbell.wav", .6);
tl.fromTo("#bell", { rotate: -8, transformOrigin: "925px 975px" }, { rotate: 8, duration: .08, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, .15);
fin("#waves path", .2, .3, { opacity: 0, scale: .6, transformOrigin: "980px 975px" }, { opacity: 1, scale: 1, stagger: .15, ease: "power2.out" }); tl.to("#waves", { opacity: 0, duration: .4 }, 1.6);
fin("#c0 .w", .5, .6, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .08, ease: "power3.out" });
tl.set("#pro", { autoAlpha: 0 }, 0);
tl.to("#door", { scaleX: .12, skewY: -6, transformOrigin: "255px 1030px", duration: 1, ease: "power3.inOut" }, 3.0); cue(3.0, "woosh-air.wav", .35);
tl.set("#pro", { autoAlpha: 1 }, 3.6); fin("#pro", 3.6, 1.1, { x: 260, scale: .85, opacity: 0 }, { x: 0, scale: 1, opacity: 1, ease: "power3.out" });
tl.to("#case", { y: -12, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 3.6);
tl.to("#s0 svg, #pro", { scale: 3, transformOrigin: "60% 70%", duration: 1, ease: "power3.in" }, 5.4);
fin("#s1", 6.0, .5, { opacity: 0 }, { opacity: 1 }); cue(6.0, "whoosh-cine.wav", .3);
fin("#p1", 6.0, .8, { clipPath: "circle(0% at 50% 50%)" }, { clipPath: "circle(80% at 50% 50%)", ease: "power3.out" });
kb("#p1 img", 6.0, 4, { scale: 1.2 }, { scale: 1.02 });
fin("#s1 .cap .w", 6.3, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
fin("#s2", 9.4, .5, { opacity: 0 }, { opacity: 1 }); cue(9.4, "sparkle.wav", .3);
fin("#p2", 9.6, 1, { opacity: 0, scale: 1.08 }, { opacity: 1, scale: 1, ease: "power3.out" }); kb("#p2 img", 9.6, 3.6, { scale: 1.15 }, { scale: 1.0 });
fin("#s2 .cap .w", 9.8, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
""" + END_JS
        open(os.path.join(D, "index.html"), "w").write(page("CoiffIci 1 · Le salon sonne", css, body, js, T, ("m1000", 30)))
    else:
        css += """
.tile { position: absolute; left: 60px; right: 60px; height: 520px; border-radius: 36px; overflow: hidden; }
.tile img { width: 100%; height: 100%; object-fit: cover; }
.tile span { position: absolute; left: 26px; bottom: 26px; padding: 12px 26px; border-radius: 999px; background: rgba(255,255,255,.92); font: 700 36px ID; }
.card { position: absolute; left: 90px; right: 90px; top: 380px; height: 1180px; border-radius: 48px; background: #fff; box-shadow: 0 40px 90px rgba(29,22,17,.18); overflow: hidden; visibility: hidden; }
.card .th { position: absolute; left: 40px; right: 40px; top: 40px; height: 480px; border-radius: 30px; overflow: hidden; }
.card .th img { width: 100%; height: 100%; object-fit: cover; }
.card h3 { position: absolute; left: 50px; top: 560px; font: 900 72px ID; letter-spacing: -.04em; }
.card .d { position: absolute; left: 52px; top: 650px; font: 700 36px ID; color: rgba(29,22,17,.55); }
.slots { position: absolute; left: 50px; right: 50px; top: 740px; display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
.slot { padding: 34px 0; text-align: center; border-radius: 26px; border: 4px solid rgba(29,22,17,.15); font: 900 54px ID; }
.ok { position: absolute; left: 50px; right: 50px; top: 1040px; padding: 34px 0; text-align: center; border-radius: 999px; background: var(--ac); color: #fff; font: 900 46px ID; }
"""
        tiles = [("h_nattes", "Nattes"), ("h_twists", "Twists"), ("h_locks", "Locks")]
        body = '<div id="s0" class="sc">' + "".join(f'<div class="tile t{k}" style="top:{380 + k * 545}px"><img src="photos/{p}.jpg"><span>{e(n)}</span></div>' for k, (p, n) in enumerate(tiles))
        body += f'<div class="cap" id="c0" style="top:200px">{sp("Ceux-là.")}</div></div>'
        body += f"""<div class="card"><div class="th"><img src="photos/h_twists.jpg"></div><h3>Twists</h3><div class="d">À domicile · samedi</div>
<div class="slots"><div class="slot">10 h</div><div class="slot">12 h</div><div class="slot s14">14 h</div><div class="slot">16 h</div></div><div class="ok">Réserver 14 h</div></div>
<div id="s2" class="sc"><div class="photo" id="p2" style="inset:0;border-radius:0"><img src="photos/h_twists.jpg" style="object-position:50% 40%"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),transparent 30%)"></div><div class="cap" style="color:#fff">{sp("Samedi, 14 h.")}<br><span class="a">{sp("Chez toi.")}</span></div></div>
<div class="finger"></div><div class="ring"></div>
{END % (sp("Choisis ta coiffure") + "<br><span class='a'>" + sp("sur CoiffIci.") + "</span>")}"""
        js = """
show("#s0", 0, 4.2); show(".card", 3.4, 8.6); show("#s2", 8.2, null);
document.querySelectorAll("#s0 .tile").forEach(function (t, k) { fin(t, .1 + k * .15, .6, { y: 120, opacity: 0 }, { y: 0, opacity: 1, ease: "power3.out" }); kb(t.querySelector("img"), 0, 4, { scale: 1.15 }, { scale: 1.02 }); });
cue(.1, "woosh-air.wav", .25);
""" + finger_js([(1.2, 760, 1500), (2.1, 540, 1185, True), (6.4, 540, 1330, True), (7.4, 540, 1500, True)]) + """
tl.to("#s0 .t0, #s0 .t2", { opacity: .25, scale: .96, duration: .4 }, 2.2);
fin("#c0 .w", 2.2, .5, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "back.out(2)" }); cue(2.2, "pop-hard.wav", .25);
tl.to("#s0 .t1", { top: 420, height: 480, left: 130, right: 130, duration: .8, ease: "power3.inOut" }, 3.0); cue(3.0, "sweep-small.wav", .3);
fin(".card", 3.4, .7, { opacity: 0, y: 80 }, { opacity: 1, y: 0, ease: "power3.out" });
fin(".card .slot", 4.2, .4, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .1, ease: "power3.out" });
fin(".card .ok", 4.8, .4, { opacity: 0 }, { opacity: .35 });
tl.set(".card .s14", { backgroundColor: "#fff", color: "#1d1611", borderColor: "rgba(29,22,17,.15)" }, 0);
tl.set(".card .s14", { backgroundColor: "#1d1611", color: "#fff", borderColor: "#1d1611" }, 6.4);
tl.to(".card .ok", { opacity: 1, duration: .3 }, 6.5);
tl.to(".card", { rotationY: 90, duration: .45, ease: "power2.in" }, 7.8); cue(7.9, "whoosh-cine.wav", .3);
fin("#s2", 8.2, .5, { opacity: 0 }, { opacity: 1 }); kb("#p2 img", 8.2, 5, { scale: 1.25 }, { scale: 1.02 }); cue(8.3, "sparkle.wav", .3);
fin("#s2 .cap .w", 8.6, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
tl.set(".finger", { autoAlpha: 0 }, 7.8);
""" + END_JS
        open(os.path.join(D, "index.html"), "w").write(page("CoiffIci 3 · Ceux-là", css, body, js, T, ("m623", 40)))
elif F == "extlocks":
    T = 16.0
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
#root { background: #0f0d0c; color: #fff; font-family: ID; }
.ph { position: absolute; left: 0; right: 0; top: 140px; height: 1624px; overflow: hidden; visibility: visible; }
.ph img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 40%; }
#after { clip-path: inset(0 0 0 100%); }
.div { position: absolute; top: 140px; height: 1624px; width: 8px; margin-left: -4px; background: #fff; box-shadow: 0 0 30px rgba(255,255,255,.7); z-index: 5; }
.knob { position: absolute; top: 880px; width: 110px; height: 110px; margin: -55px 0 0 -55px; border-radius: 50%; background: #fff; z-index: 6; display: flex; align-items: center; justify-content: center; font: 900 44px ID; color: #0f0d0c; }
.lab { position: absolute; top: 210px; padding: 16px 34px; border-radius: 999px; font: 900 40px ID; letter-spacing: .12em; z-index: 7; }
.lab.av { left: 50px; background: rgba(15,13,12,.75); }
.lab.ap { right: 50px; background: #e7a64a; color: #0f0d0c; }
.top { position: absolute; left: 0; right: 0; top: 0; height: 140px; display: flex; align-items: center; justify-content: space-between; padding: 0 50px; background: #0f0d0c; z-index: 8; font: 900 40px ID; letter-spacing: -.02em; }
.top small { font: 700 30px ID; color: #e7a64a; letter-spacing: .1em; }
.bot { position: absolute; left: 0; right: 0; top: 1764px; bottom: 0; background: #0f0d0c; z-index: 8; display: flex; align-items: center; justify-content: center; font: 700 34px ID; color: rgba(255,255,255,.75); }
.rule { position: absolute; right: 60px; top: 700px; width: 130px; height: 780px; z-index: 7; }
.rule .bar { position: absolute; left: 0; top: 0; width: 34px; height: 100%; border-radius: 17px; background: rgba(255,255,255,.18); overflow: hidden; }
.rule .fill { position: absolute; left: 0; bottom: 0; width: 100%; height: 100%; background: linear-gradient(0deg, #e7a64a, #ffd892); transform-origin: 50% 100%; }
.rule .t { position: absolute; left: 44px; width: 30px; height: 4px; background: rgba(255,255,255,.8); }
.rule .n { position: absolute; left: -130px; top: -150px; width: 260px; text-align: center; font: 900 120px/1 ID; letter-spacing: -.05em; text-shadow: 0 6px 30px rgba(0,0,0,.6); }
.rule .u { position: absolute; left: -130px; top: -40px; width: 260px; text-align: center; font: 700 34px ID; color: #e7a64a; }
.end { position: absolute; inset: 0; background: #0f0d0c; z-index: 20; visibility: hidden; }
.end .k { position: absolute; left: 70px; right: 70px; top: 560px; font: 900 120px/1 ID; letter-spacing: -.05em; }
.end .k span { color: #e7a64a; }
.end .s { position: absolute; left: 74px; top: 900px; font: 700 46px/1.4 ID; color: rgba(255,255,255,.85); }
.end .c { position: absolute; left: 70px; top: 1150px; padding: 30px 54px; border-radius: 999px; background: #e7a64a; color: #0f0d0c; font: 900 48px ID; }
.end .a { position: absolute; left: 74px; top: 1310px; font: 700 38px/1.5 ID; color: rgba(255,255,255,.7); }
"""
    ticks = "".join(f'<i class="t" style="top:{780 - k * 130 - 2}px"></i>' for k in range(7))
    body = f"""
<div class="ph" id="before"><img src="photos/ext_avant.jpg"></div>
<div class="ph" id="after"><img src="photos/ext_apres.jpg"></div>
<div class="div"></div><div class="knob">⇆</div>
<div class="lab av">AVANT</div><div class="lab ap">APRÈS</div>
<div class="rule"><div class="bar"><div class="fill"></div></div>{ticks}<div class="n"><span class="num">0</span>"</div><div class="u">pouces</div></div>
<div class="top"><span>Extensions de locks</span><small>6 POUCES</small></div>
<div class="bot">Kadio Coiffure · Longueuil</div>
<div class="end"><div class="k">{sp("Des locks")}<br><span>{sp("en une séance.")}</span></div><div class="s">Extensions de locks · 6 pouces<br>Posées une à une, finition naturelle.</div>
<div class="c">Réserve ta séance</div><div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div></div>"""
    js = """
const X = (p) => p * 1080;
function wipe(t, d, a, b, ease) { tl.fromTo("#after", { clipPath: "inset(0 0 0 " + a + "%)" }, { clipPath: "inset(0 0 0 " + b + "%)", duration: d, ease: ease || "power2.inOut", immediateRender: false }, t);
  tl.fromTo(".div, .knob", { left: X(a / 100) }, { left: X(b / 100), duration: d, ease: ease || "power2.inOut", immediateRender: false }, t); }
tl.set("#after", { clipPath: "inset(0 0 0 100%)" }, 0); tl.set(".div, .knob", { left: X(1) }, 0);
kb("#before img", 0, 6, { scale: 1.12 }, { scale: 1.0 });
fin(".top span", .2, .6, { opacity: 0, y: -20 }, { opacity: 1, y: 0, ease: "power3.out" }); fin(".top small", .5, .6, { opacity: 0 }, { opacity: 1 });
fin(".lab.av", .4, .5, { opacity: 0, x: -30 }, { opacity: 1, x: 0, ease: "power3.out" }); cue(.4, "click.wav", .3);
fin(".lab.ap", 2.0, .5, { opacity: 0, x: 30 }, { opacity: 1, x: 0, ease: "power3.out" });
// balayages : aperçu, retour, puis révélation complète
wipe(2.0, 1.2, 100, 50); cue(2.0, "sweep-small.wav", .35);
wipe(3.6, .9, 50, 75); wipe(4.7, .9, 75, 30); cue(4.7, "sweep-small.wav", .3);
wipe(6.0, 1.0, 30, 0, "power3.inOut"); cue(6.0, "whoosh-cine.wav", .35);
tl.to(".div, .knob, .lab.av", { opacity: 0, duration: .3 }, 6.9);
kb("#after img", 6.0, 6.5, { scale: 1.0 }, { scale: 1.12 });
// règle : 0 -> 6 pouces
tl.set(".rule", { autoAlpha: 0 }, 0); tl.set(".rule", { autoAlpha: 1 }, 7.3);
fin(".rule", 7.3, .5, { opacity: 0, x: 40 }, { opacity: 1, x: 0, ease: "power3.out" });
tl.fromTo(".rule .fill", { scaleY: 0 }, { scaleY: 1, duration: 2.2, ease: "power2.inOut", immediateRender: false }, 7.7); tl.set(".rule .fill", { scaleY: 0 }, 0);
for (let k = 0; k <= 6; k++) { tl.set(".rule .num", { textContent: String(k) }, 7.7 + k * 2.2 / 6); if (k) cue(7.7 + k * 2.2 / 6, "fit_tick_domino.wav", .25); }
tl.set(".rule .num", { textContent: "0" }, 0); cue(9.9, "bass.wav", .4);
tl.to(".rule .n", { scale: 1.12, duration: .25, yoyo: true, repeat: 1 }, 9.9);
// fin
const TE = 12.2; show(".end", TE, null); fin(".end", TE, .6, { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", ease: "power3.inOut" }); cue(TE, "whoosh-cine.wav", .3);
fin(".end .k .w", TE + .4, .6, { opacity: 0, y: 50 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" }); cue(TE + .4, "bass.wav", .35);
fin(".end .s", TE + 1.0, .6, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
fin(".end .c", TE + 1.4, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(TE + 1.4, "pop-bubble.wav", .3);
fin(".end .a", TE + 1.8, .6, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Extensions de locks", css, body, js, T, ("m1183", 20)))
elif F == "barbproc":
    import soundfile as sf, numpy as np
    VD = os.path.join(R, "vo", "omni")
    VO = json.load(open(os.path.join(VD, "spec_barb.json")))["barbier"]["vo"]
    LEAD, TAIL = .35, .5; SCH, t = [], 0.0
    for i in range(len(VO)):
        src = os.path.join(VD, f"barb_{i}.wav"); shutil.copy(src, os.path.join(D, f"barb_{i}.wav"))
        d = sf.info(src).duration; dur = LEAD + d + TAIL + (2.6 if i == len(VO) - 1 else 0); SCH.append((round(t, 2), round(dur, 2))); t += dur
    T = round(t, 2)
    json.dump([{"t": round(a + LEAD, 2), "file": f"barb_{i}.wav"} for i, (a, _) in enumerate(SCH)], open(os.path.join(D, "vo.json"), "w"))
    subt = lambda x: x.replace("Kadyo", "Kadio").replace("cinquante dollars", "50 $").replace("soixante", "60 $")
    ICON = {
     "talk": '<path d="M20 30 h60 a10 10 0 0 1 10 10 v26 a10 10 0 0 1 -10 10 h-34 l-16 14 v-14 h-10 a10 10 0 0 1 -10 -10 v-26 a10 10 0 0 1 10 -10z"/>',
     "clip": '<rect x="34" y="12" width="32" height="70" rx="10"/><path d="M34 22 h32 M40 12 v-6 M46 12 v-6 M52 12 v-6 M58 12 v-6"/><circle cx="50" cy="60" r="6"/>',
     "guard": '<path d="M20 30 h60 l-8 50 h-44z"/><path d="M30 42 h40 M32 54 h36 M34 66 h32"/>',
     "razor": '<path d="M14 64 l52 -40 l14 14 l-52 40z"/><path d="M66 24 l14 -10"/><path d="M22 70 l44 -34"/>',
     "beard": '<path d="M18 30 q0 50 32 62 q32 -12 32 -62 q-10 18 -32 18 q-22 0 -32 -18z"/>',
     "star": '<path d="M50 10 l11 26 l28 2 l-22 18 l7 28 l-24 -15 l-24 15 l7 -28 l-22 -18 l28 -2z"/>'}
    SC = [dict(k="intro", ti="Un dégradé<br><em>en 5 étapes.</em>", ph="l2"),
          dict(k=1, ti="La consultation", sub="Ta forme de tête, tes épis, ta barbe", ph="b6", ic="talk"),
          dict(k=2, ti="La ligne de base", sub="Tondeuse à zéro, autour des oreilles", ph="b2", ic="clip"),
          dict(k=3, ti="Le dégradé", sub="Sabot après sabot, transition invisible", ph="b8", ic="guard", steps=["0", "0,5", "1", "1,5", "2"]),
          dict(k=4, ti="Le contour", sub="Au rasoir : une ligne nette", ph="l1", ic="razor"),
          dict(k=5, ti="La barbe", sub="Taillée, dessinée, hydratée", ph="b4", ic="beard"),
          dict(k="res", ti="Propre. Net.<br><em>Confiant.</em>", ph="l4"),
          dict(k="end")]
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
#root { background: #111214; color: #fff; font-family: ID; }
.sc { position: absolute; inset: 0; visibility: hidden; }
.bg { position: absolute; inset: 0; overflow: hidden; }
.bg img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 40%; }
.bg:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(17,18,20,.55) 0%, rgba(17,18,20,0) 28%, rgba(17,18,20,0) 52%, rgba(17,18,20,.92) 78%); }
.card { position: absolute; left: 60px; right: 60px; top: 1160px; padding: 44px 46px; border-radius: 40px; background: rgba(17,18,20,.72); backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); border: 1.5px solid rgba(255,255,255,.12); }
.num { display: flex; align-items: center; gap: 22px; font: 900 34px ID; letter-spacing: .2em; color: #ff8a3d; }
.ring { width: 96px; height: 96px; flex: none; }
.ring circle { fill: none; stroke-width: 7; } .ring .tr { stroke: rgba(255,255,255,.12); } .ring .pr { stroke: #ff8a3d; stroke-linecap: round; transform: rotate(-90deg); transform-origin: 50% 50%; }
.ring text { font: 900 30px ID; fill: #fff; }
.ti { margin-top: 24px; font: 900 92px/1 ID; letter-spacing: -.045em; }
.su { margin-top: 16px; font: 700 40px/1.25 ID; color: rgba(255,255,255,.72); letter-spacing: -.01em; }
.ico { position: absolute; right: 46px; top: 40px; width: 110px; height: 110px; color: #ff8a3d; }
.ico path, .ico rect, .ico circle { fill: none; stroke: currentColor; stroke-width: 6; stroke-linecap: round; stroke-linejoin: round; }
.guards { display: flex; gap: 14px; margin-top: 26px; }
.guards span { flex: 1; text-align: center; padding: 14px 0; border-radius: 16px; background: rgba(255,255,255,.08); font: 900 34px ID; }
.big { position: absolute; left: 70px; right: 70px; top: 1180px; font: 900 128px/0.98 ID; letter-spacing: -.05em; }
.big em { font-style: normal; color: #ff8a3d; }
.top { position: absolute; left: 60px; right: 60px; top: 90px; display: flex; justify-content: space-between; align-items: center; font: 900 34px ID; letter-spacing: .12em; z-index: 20; }
.top b { color: #ff8a3d; }
.rail { position: absolute; left: 60px; right: 60px; top: 150px; height: 6px; border-radius: 3px; background: rgba(255,255,255,.15); z-index: 20; overflow: hidden; }
.rail i { position: absolute; inset: 0; background: #ff8a3d; transform-origin: 0 50%; transform: scaleX(0); }
.sub2 { position: absolute; left: 60px; right: 60px; top: 1760px; text-align: center; visibility: hidden; z-index: 30; font: 700 34px/1.35 ID; color: rgba(255,255,255,.85); }
#end { background: #111214; }
.eh { position: absolute; left: 70px; right: 70px; top: 520px; font: 900 120px/1 ID; letter-spacing: -.05em; }
.eh em { font-style: normal; color: #ff8a3d; }
.pr2 { position: absolute; left: 70px; right: 70px; top: 880px; display: grid; gap: 20px; }
.pr2 div { display: flex; justify-content: space-between; padding: 30px 40px; border-radius: 28px; background: rgba(255,255,255,.07); font: 900 52px ID; letter-spacing: -.02em; }
.pr2 b { color: #ff8a3d; }
.ad { position: absolute; left: 70px; right: 70px; top: 1340px; font: 700 40px/1.5 ID; color: rgba(255,255,255,.75); }
.cta { position: absolute; left: 70px; top: 1500px; padding: 30px 56px; border-radius: 999px; background: #ff8a3d; color: #111214; font: 900 48px ID; }
"""
    def ring(k):
        c = 2 * 3.1416 * 40
        return f'<svg class="ring" viewBox="0 0 96 96"><circle class="tr" cx="48" cy="48" r="40"/><circle class="pr" cx="48" cy="48" r="40" stroke-dasharray="{c:.1f}" stroke-dashoffset="{c * (1 - k / 5):.1f}"/><text x="48" y="58" text-anchor="middle">0{k}</text></svg>'
    body = '<div class="top"><span>KADIO · <b>BARBIER</b></span><span id="cnt">00 / 05</span></div><div class="rail"><i></i></div>'
    for i, c in enumerate(SC):
        if c["k"] == "end":
            body += f'''<div id="s{i}" class="sc"><div class="layer" id="end"></div><div class="eh">{sp("Ta coupe,")}<br><em>{sp("ta signature.")}</em></div>
<div class="pr2"><div><span>Coupe</span><b>50 $</b></div><div><span>Coupe + barbe</span><b>60 $</b></div><div><span>Club Kadio</span><b>19,99 $/mois</b></div></div>
<div class="ad">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div><div class="cta">Réserve ta place</div></div>'''
            continue
        h = f'<div id="s{i}" class="sc"><div class="bg"><img src="photos/{c["ph"]}.jpg"></div>'
        if isinstance(c["k"], int):
            h += f'<div class="card">{f"<svg class=ico viewBox=\"0 0 100 100\">{ICON[c['ic']]}</svg>"}<div class="num">{ring(c["k"])}ÉTAPE 0{c["k"]}</div><div class="ti">{sp(c["ti"])}</div><div class="su">{e(c["sub"])}</div>'
            if c.get("steps"): h += '<div class="guards">' + "".join(f"<span>{s}</span>" for s in c["steps"]) + "</div>"
            h += "</div>"
        else:
            h += f'<div class="big">{c["ti"]}</div>'
        body += h + "</div>"
    body += "".join(f'<div class="sub2" id="u{i}">{e(subt(v))}</div>' for i, v in enumerate(VO)) + '<div class="layer vig"></div>'
    js = "const S = " + json.dumps(SCH) + ", L = " + str(LEAD) + ";\n" + """
const _ex = (q) => typeof q !== "string" || document.querySelector(q);
const _fin = fin, _kb = kb; fin = function (q, ...r) { if (_ex(q)) _fin(q, ...r); }; kb = function (q, ...r) { if (_ex(q)) _kb(q, ...r); };
S.forEach(function (s, i) {
  const p = "#s" + i, t = s[0], d = s[1];
  show(p, t, i === S.length - 1 ? null : t + d + .5); tl.set(p, { zIndex: 5 + i }, 0);
  if (i) { fin(p, t - .05, .55, { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", ease: "power4.inOut" }); cue(t - .05, "whoosh-fast.wav", .3); }
  kb(p + " .bg img", t, d + .6, { scale: 1.18 }, { scale: 1.04 });
  fin(p + " .card", t + .3, .7, { opacity: 0, y: 120 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin(p + " .ring .pr", t + .6, .8, { strokeDasharray: "0 999" }, { strokeDasharray: "251.3 999", ease: "power2.out" });
  fin(p + " .ico", t + .7, .6, { scale: 0, rotate: -40 }, { scale: 1, rotate: 0, ease: "back.out(2)" }); if (document.querySelector(p + " .ico")) cue(t + .7, "click.wav", .3);
  fin(p + " .ti .w", t + .5, .6, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
  fin(p + " .su", t + .9, .6, { opacity: 0 }, { opacity: 1 });
  document.querySelectorAll(p + " .guards span").forEach(function (g, k) { const tt = t + 1.4 + k * Math.max(.35, (d - 2) / 5);
    fin(g, tt, .35, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "back.out(2)" }); tl.set(g, { backgroundColor: "#ff8a3d", color: "#111214" }, tt); tl.set(g, { backgroundColor: "rgba(255,255,255,.08)", color: "#fff" }, 0); cue(tt, "fit_tick_domino.wav", .25); });
  fin(p + " .big .w, " + p + " .big em", t + .4, .7, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .08, ease: "power3.out" });
  fin(p + " .eh .w", t + .4, .6, { opacity: 0, y: 50 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
  document.querySelectorAll(p + " .pr2 div").forEach(function (r, k) { fin(r, t + 1.1 + k * .25, .5, { opacity: 0, x: -60 }, { opacity: 1, x: 0, ease: "power3.out" }); cue(t + 1.1 + k * .25, "pop-bubble.wav", .2); });
  fin(p + " .ad", t + 2, .6, { opacity: 0 }, { opacity: 1 }); fin(p + " .cta", t + 2.3, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" });
  show("#u" + i, t + L, t + d - .05); fin("#u" + i, t + L, .3, { opacity: 0 }, { opacity: 1 });
});
for (let k = 1; k <= 5; k++) { tl.set("#cnt", { textContent: "0" + k + " / 05" }, S[k][0]); tl.to(".rail i", { scaleX: k / 5, duration: .6, ease: "power2.out" }, S[k][0] + .2); }
tl.set("#cnt", { textContent: "00 / 05" }, 0); tl.to(".top, .rail", { opacity: 0, duration: .4 }, S[S.length - 1][0]);
// habillage sonore : vrais bruitages de barbier, calés sur chaque étape
cue(S[2][0] + 1.0, "tondeuse.wav", .55); cue(S[3][0] + 1.0, "tondeuse.wav", .5); cue(S[3][0] + 2.6, "tondeuse.wav", .45);
cue(S[4][0] + 1.0, "tondeuse.wav", .35); cue(S[5][0] + .9, "ciseaux.wav", .55); cue(S[5][0] + 1.9, "ciseaux.wav", .45);
cue(S[6][0] + .3, "sparkle.wav", .35);
cue(S[S.length - 1][0] + .4, "bass.wav", .35);
"""
    open(os.path.join(D, "index.html"), "w").write(page("Le dégradé en 5 étapes", css, body, js, T, ("m1183", 40)))
elif F in ("barbedit", "barbedit2"):
    # Style « montage 5 € » : texte cinétique mot à mot calé sur la voix, coupes rapides, aplats rouge / blanc, serif italique
    import soundfile as sf
    VD = os.path.join(R, "vo", "omni")
    WORDS = json.load(open(os.path.join(VD, "barb_words.json")))
    LEAD, TAIL = .35, .35; VS, t = [], 0.0
    for i in range(len(WORDS)):
        src = os.path.join(VD, f"barb_{i}.wav"); shutil.copy(src, os.path.join(D, f"barb_{i}.wav"))
        d = sf.info(src).duration; VS.append(round(t + LEAD, 2)); t += LEAD + d + TAIL
    TEND = round(t + .1, 2); T = round(TEND + 4.2, 2)
    json.dump([{"t": v, "file": f"barb_{i}.wav"} for i, v in enumerate(VS)], open(os.path.join(D, "vo.json"), "w"))
    SPEC = [
     "[p:l2:bw] Un/s dégradé/I | [red] chez/s Kadio/B Coiffure/s | [white] ça/s se/s passe/s en/s cinq=5/G étapes/i | [p:b1] regarde/B",
     "[p:b6] D'abord/s on/s discute/I | [p:b6:bw] tu/s me/s montres/s ce/s que/s tu/s veux/B | [white] et/s on/s regarde/s ta/s forme/I de/s tête/B | [red] tes/s épis/B ta/s barbe/I",
     "[p:b2] Ensuite/s la/s ligne/s de/s base/I | [red] tondeuse/s à/s zéro=0/G | [p:b3:bw] en/s bas/B autour/s des/s oreilles/B | [white] et/s sur/s la/s nuque/I",
     "[red] Puis/s le/s dégradé/B | [p:b8] on/s remonte/s petit/s à/s petit/I | [white] sabot/B après/s sabot/B | [p:b8:bw] pour/s que/s la/s transition/s soit/s invisible/I",
     "[p:l1] Après/s le/s contour/I | [p:l1:bw] Au/s rasoir/B | [white] une/s ligne/s nette/B précise/I | [red] C'est/s ça/s la/s signature/I Kadio/B",
     "[p:b4] Et/s pour/s finir/s la/s barbe/I | [red] on/s la/s taille/B | [white] on/s la/s dessine/I | [p:b5] on/s l'hydrate/B",
     "[white] Résultat/s | [red] propre=Propre./G | [p:l4:bw] net=Net./G | [p:l4] et/s tu/s repars/s avec/s confiance/I",
     "[white] Coupe/s cinquante=50_$/G dollars=/x | [red] Coupe/s et/s barbe/s soixante=60_$/G | [p:l2:bw] Réserve/s ta/s place/B chez/s Kadio/I Coiffure/s à/s Longueuil/B"]
    SPEC2 = [
     "[v:barbier] Un/s dégradé/I | [red] chez/s Kadio/B Coiffure/s | [v:4326:bw] ça/s se/s passe/s en/s cinq=5/G étapes/i | [v:regarder] regarde/B",
     "[v:21296] D'abord/s on/s discute/I | [p:b6:bw] tu/s me/s montres/s ce/s que/s tu/s veux/B | [v:50756] et/s on/s regarde/s ta/s forme/I de/s tête/B | [red] tes/s épis/B ta/s barbe/I",
     "[p:b2] Ensuite/s la/s ligne/s de/s base/I | [v:47845:bw] tondeuse/s à/s zéro=0/G | [white] en/s bas/B autour/s des/s oreilles/B | [p:b3] et/s sur/s la/s nuque/I",
     "[red] Puis/s le/s dégradé/B | [v:monter] on/s remonte/s petit/s à/s petit/I | [p:b8:bw] sabot/B après/s sabot/B | [v:45298] pour/s que/s la/s transition/s soit/s invisible/I",
     "[v:40127] Après/s le/s contour/I | [p:l1:bw] Au/s rasoir/B | [white] une/s ligne/s nette/B précise/I | [v:signature] C'est/s ça/s la/s signature/I Kadio/B",
     "[v:47603] Et/s pour/s finir/s la/s barbe/I | [v:13122:bw] on/s la/s taille/B | [white] on/s la/s dessine/I | [v:50426] on/s l'hydrate/B",
     "[white] Résultat/s | [v:46316] propre=Propre./G | [p:l4:bw] net=Net./G | [v:confiance] et/s tu/s repars/s avec/s confiance/I",
     "[v:18296] Coupe/s cinquante=50_$/G dollars=/x | [red] Coupe/s et/s barbe/s soixante=60_$/G | [v:49878:bw] Réserve/s ta/s place/B chez/s Kadio/I Coiffure/s à/s Longueuil/B"]
    PAL = dict(a1="#f0505c", a2="#c8102e", a3="#8e0016", ai="#e0132b", ap="#ff2b40", as_="#9c0b20")
    PAL["as"] = PAL.pop("as_")
    if F == "barbedit2":
        PAL = {"a1": "#ffb15c", "a2": "#ff6a1a", "a3": "#b8360a", "ai": "#ff6a1a", "ap": "#ff8a3d", "as": "#b8460f"}
        SPEC = SPEC2
    def fit(st, txt):
        n = max(len(txt), 1)
        return {"s": 50, "i": 64, "B": min(160, int(1700 / n)), "I": min(190, int(2000 / n)), "G": min(400, int(1500 / n))}[st]
    shots = []
    for i, line in enumerate(SPEC):
        W = WORDS[i]; k = 0
        for part in line.split("|"):
            part = part.strip(); bg, toks = part[1:part.index("]")], part[part.index("]") + 1:].split()
            items = []
            for tk in toks:
                w, st = tk.rsplit("/", 1); disp = (w.split("=", 1)[1] if "=" in w else w).replace("_", " ")
                tt = round(VS[i] + W[k][1], 2); k += 1
                items.append((disp, st, tt))
            shots.append(dict(bg=bg, items=items, t=items[0][2] if shots else 0.0))
        assert k == len(W), (i, k, len(W))
    for j, s in enumerate(shots): s["end"] = shots[j + 1]["t"] if j + 1 < len(shots) else TEND
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: BD; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { --a1: %(a1)s; --a2: %(a2)s; --a3: %(a3)s; --ai: %(ai)s; --ap: %(ap)s; --as: %(as_)s; background: #000; color: #fff; font-family: ID; }
.shot { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.shot.red { background: radial-gradient(120% 90% at 20% 15%, var(--a1) 0%, var(--a2) 45%, var(--a3) 100%); }
.shot.white { background: #fff; color: var(--a2); }
.shot .pic { position: absolute; inset: -2%; width: 104%; height: 104%; object-fit: cover; }
.shot.bw .pic { filter: grayscale(1) contrast(1.25) brightness(.9); }
.v { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.v.bw { filter: grayscale(1) contrast(1.25) brightness(.9); }
.shot.vid { background: transparent; }
.shot.photo:after { content: ""; position: absolute; inset: 0; background: radial-gradient(80% 60% at 50% 50%, rgba(0,0,0,.05), rgba(0,0,0,.55)); }
.stk { position: absolute; left: 50px; right: 50px; top: 50%; transform: translateY(-50%); display: flex; flex-direction: column; align-items: center; text-align: center; z-index: 3; }
.ln { display: flex; flex-wrap: wrap; justify-content: center; align-items: baseline; line-height: .95; }
.wd { display: inline-block; opacity: 0; white-space: nowrap; margin: 0 .13em; }
.photo .wd { text-shadow: 0 4px 30px rgba(0,0,0,.55); }
.s { font-weight: 700; letter-spacing: -.01em; }
.B, .G { font-weight: 900; letter-spacing: -.045em; }
.G { line-height: .85; }
.I, .i { font-family: BD; font-style: italic; font-weight: 700; letter-spacing: -.02em; }
.photo .I, .white .I, .white .G, .white .B, .photo .i, .white .i { color: var(--ai); }
.photo .I { color: var(--ap); }
.red .I, .red .i { color: #fff; }
.white .s { color: var(--as); }
#flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 50; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120% 90% at 20% 15%, var(--a1) 0%, var(--a2) 45%, var(--a3) 100%); }
#end .k { position: absolute; left: 0; right: 0; top: 560px; text-align: center; font: 900 150px/0.95 ID; letter-spacing: -.05em; }
#end .k em { display: block; font: italic 700 170px BD; letter-spacing: -.02em; }
#end .pr { position: absolute; left: 90px; right: 90px; top: 1000px; display: flex; gap: 24px; }
#end .pr div { flex: 1; padding: 30px 0; border-radius: 28px; background: #fff; color: var(--a2); text-align: center; font: 900 46px/1.2 ID; }
#end .pr small { display: block; font: 700 30px ID; color: var(--as); }
#end .a { position: absolute; left: 0; right: 0; top: 1300px; text-align: center; font: 700 40px/1.55 ID; color: rgba(255,255,255,.88); }
"""
    css = css.replace("%(a1)s", PAL["a1"]).replace("%(a2)s", PAL["a2"]).replace("%(a3)s", PAL["a3"]).replace("%(ai)s", PAL["ai"]).replace("%(ap)s", PAL["ap"]).replace("%(as_)s", PAL["as"])
    LIB = os.path.join(R, "..", "..", "bibliotheque"); LX = json.load(open(os.path.join(LIB, "index.json"))) if os.path.exists(os.path.join(LIB, "index.json")) else {"mots": {}}
    os.makedirs(os.path.join(D, "clips"), exist_ok=True); vids, used = [], set()
    def pick(m):
        if m.isdigit(): return m
        c = [v for v in LX["mots"].get(m, []) if os.path.exists(os.path.join(LIB, "clips", v + ".mp4"))]
        f = [v for v in c if v not in used] or c
        assert f, "aucun plan pour " + m
        used.add(f[0]); return f[0]
    body = ""
    for j, s in enumerate(shots):
        parts = s["bg"].split(":"); cls = "photo" if parts[0] == "p" else parts[0]
        if "bw" in parts: cls += " bw"
        if parts[0] == "v": cls = "photo vid" + (" bw" if "bw" in parts else "")
        h = f'<div class="shot {cls}" id="h{j}">' + (f'<img class="pic" src="photos/{parts[1]}.jpg">' if parts[0] == "p" else "")
        if parts[0] == "v":
            cid = pick(parts[1]); shutil.copy(os.path.join(LIB, "clips", cid + ".mp4"), os.path.join(D, "clips", cid + ".mp4"))
            vids.append((j, cid, s["t"], round(s["end"] - s["t"] + .05, 2), "bw" in parts))
        lines, cur = [], None
        for n, (disp, st, tt) in enumerate(s["items"]):
            if st == "x": continue
            if cur is None or st != cur[0] or st in "BIG": cur = [st, []]; lines.append(cur)
            cur[1].append((n, disp, st))
        h += '<div class="stk">' + "".join('<div class="ln">' + "".join(f'<span class="wd {st}" id="h{j}w{n}" style="font-size:{fit(st, disp)}px">{e(disp)}</span>' for n, disp, st in ws) + "</div>" for st, ws in lines) + "</div></div>"
        body += h
    body = "".join(f'<video id="vv{j}" class="v clip{" bw" if bw else ""}" src="clips/{cid}.mp4" muted playsinline data-start="{st}" data-duration="{du}" data-track-index="{k % 2}" style="z-index:{2 + j}"></video>' for k, (j, cid, st, du, bw) in enumerate(vids)) + body
    body += f'''<div id="end"><div class="k">Kadio Coiffure<em>Barbier.</em></div>
<div class="pr"><div>50 $<small>Coupe</small></div><div>60 $<small>Coupe + barbe</small></div></div>
<div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div></div><div id="flash"></div>'''
    SH = [dict(t=s["t"], end=s["end"], ph=s["bg"].startswith("p"), w=[(n, st, tt) for n, (d_, st, tt) in enumerate(s["items"]) if st != "x"]) for s in shots]
    js = "const SH = " + json.dumps(SH) + ", TE = " + str(TEND) + ";\n" + """
SH.forEach(function (s, j) {
  const p = "#h" + j; show(p, s.t, s.end); tl.set(p, { zIndex: 2 + j }, 0);
  if (j) { tl.fromTo(p, { scale: 1.08 }, { scale: 1, duration: .28, ease: "power3.out", immediateRender: false }, s.t); }
  if (s.ph) kb(p + " .pic", s.t, s.end - s.t + .1, { scale: 1.0 }, { scale: 1.1 });
  if (j && j % 3 === 0) cue(s.t - .03, "whoosh-fast.wav", .16); else if (j) cue(s.t, "click.wav", .1);
  s.w.forEach(function (w) { const q = p + "w" + w[0], big = w[1] !== "s" && w[1] !== "i";
    tl.fromTo(q, { opacity: 0, scale: big ? 1.35 : 1.15, filter: big ? "blur(10px)" : "blur(0px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: big ? .2 : .1, ease: "power3.out", immediateRender: false }, w[2]);
    tl.set(q, { opacity: 0 }, 0);
    if (w[1] === "G") { cue(w[2], "cut_hit_sub.wav", .35); tl.fromTo("#flash", { opacity: .55 }, { opacity: 0, duration: .25, immediateRender: false }, w[2]); }
  });
});
tl.set("#flash", { opacity: 0 }, 0);
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .k", TE + .3, .5, { opacity: 0, scale: 1.2, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .3, "bass.wav", .35);
fin("#end .pr div", TE + .9, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .15, ease: "back.out(2)" }); cue(TE + .9, "pop-bubble.wav", .22);
fin("#end .a", TE + 1.4, .5, { opacity: 0 }, { opacity: 1 });
const _V = JSON.parse('""" + json.dumps(VS) + """');
cue(_V[2] + 1.4, "tondeuse.wav", .4); cue(_V[3] + 1.6, "tondeuse.wav", .35); cue(_V[5] + 1.6, "ciseaux.wav", .45); cue(_V[6] + .5, "sparkle.wav", .3);
"""
    open(os.path.join(D, "index.html"), "w").write(page("Barbier, montage dynamique", css, body, js, T, ("m839", 0) if F == "barbedit2" else ("m1183", 40)))
elif F in ("talk1", "talk2"):
    # Style « montage dynamique » sur une vidéo face caméra (la vraie voix de la personne)
    import subprocess
    RU = os.path.join(R, "rushs"); W = json.load(open(os.path.join(RU, F + "_words.json")))
    shutil.copy(os.path.join(RU, F + ".mp4"), os.path.join(D, "base.mp4"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(RU, F + ".mp4"), "-vn", "-af", "highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", "48000", "-ac", "1", os.path.join(D, "talk.wav")], check=True)
    DUR = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(RU, F + ".mp4")]).strip())
    json.dump([{"t": 0, "file": "talk.wav"}], open(os.path.join(D, "vo.json"), "w"))
    TEND = round(DUR - .15, 2); T = round(TEND + 3.4, 2)
    if F == "talk1":
        SPEC = "[talk] Nos/s formules/s d'entretien/I de/s LOX=locks/B | [acc] commencent/s à/s 65=65_$/G $=/x | [talk:z] et/s bien/s sûr/s les/s places/s sont/s limitées/I"
        PAL = {"a1": "#2f8f6e", "a2": "#0f5c45", "a3": "#062e22", "ai": "#e8b04a", "ap": "#f3c76a", "as": "#0f5c45"}
        SERIF = "fonts/cormorant-garamond-latin-600-italic.woff2"; MUS = ("m744", 0)
        END = ('Entretien <em>locks.</em>', [("65 $", "par mois"), ("Club Kadio", "abonnement")], "Places limitées · Réserve ta place")
    else:
        SPEC = "[talk] Est-ce/s que/s je/s dois/s m'abonner/I avant/s de/s venir/s ?=/x | [talk:z] Pas/s nécessairement/B | [acc] c'est/s une/s option/I | [talk] Un/s abonnement/s reste/s une/s option/I"
        PAL = {"a1": "#5b7bff", "a2": "#1f3cff", "a3": "#0a1a8f", "ai": "#1f3cff", "ap": "#9fb3ff", "as": "#1f3cff"}
        SERIF = "fonts/bodoni-moda-latin-700-italic.woff2"; MUS = ("m324", 0)
        END = ('Sans <em>obligation.</em>', [("19,99 $", "coupe + barbe /mois"), ("65 $", "entretien locks /mois")], "Viens comme tu es · Abonne-toi si tu veux")
    def fit(st, txt):
        n = max(len(txt), 1)
        return {"s": 58, "i": 64, "B": min(96, int(1500 / n)), "I": min(108, int(1700 / n)), "G": min(300, int(1300 / n))}[st]
    shots, k = [], 0
    for part in SPEC.split("|"):
        part = part.strip(); bg, toks = part[1:part.index("]")], part[part.index("]") + 1:].split(); items = []
        for tk in toks:
            w, st = tk.rsplit("/", 1); disp = (w.split("=", 1)[1] if "=" in w else w).replace("_", " ")
            items.append((disp, st, round(W[k][1], 2))); k += 1
        shots.append(dict(bg=bg, items=items, t=items[0][2] if shots else 0.0))
    assert k == len(W), (k, len(W))
    for j, s in enumerate(shots): s["end"] = shots[j + 1]["t"] if j + 1 < len(shots) else TEND
    LIB = os.path.join(R, "..", "..", "bibliotheque"); os.makedirs(os.path.join(D, "clips"), exist_ok=True)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(%SERIF%); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; }
#bw { position: absolute; inset: 0; overflow: hidden; z-index: 1; transform-origin: 50% 28%; }
#bw .v, .v { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.v.gray { filter: grayscale(1) contrast(1.25) brightness(.9); }
.shot { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.shot.acc { background: radial-gradient(120% 90% at 20% 15%, %a1% 0%, %a2% 45%, %a3% 100%); }
.shot.white { background: #fff; color: %a2%; }
.shot.talk .stk { top: 74%; }
.shot.talk:after, .shot.vid:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0) 45%, rgba(0,0,0,.45) 85%); z-index: 1; }
.stk { position: absolute; left: 50px; right: 50px; top: 50%; transform: translateY(-50%); display: flex; flex-direction: column; align-items: center; text-align: center; z-index: 3; }
.ln { display: flex; flex-wrap: wrap; justify-content: center; align-items: baseline; line-height: 1.12; max-width: 900px; }
.wd { display: inline-block; opacity: 0; white-space: nowrap; margin: 0 .13em; }
.talk .wd, .vid .wd { text-shadow: 0 4px 30px rgba(0,0,0,.6); }
.s { font-weight: 700; letter-spacing: -.01em; }
.B, .G { font-weight: 900; letter-spacing: -.045em; }
.G { line-height: .85; }
.I, .i { font-family: SR; font-style: italic; font-weight: 700; letter-spacing: -.01em; }
.talk .I, .vid .I, .talk .i { color: %ap%; }
.white .I, .white .G, .white .B, .white .i { color: %ai%; }
.white .s { color: %as%; }
.acc .I, .acc .i { color: #fff; }
#flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 60; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 50; background: radial-gradient(120% 90% at 20% 15%, %a1% 0%, %a2% 45%, %a3% 100%); }
#end .k { position: absolute; left: 0; right: 0; top: 520px; text-align: center; font: 900 120px/1 ID; letter-spacing: -.05em; }
#end .k em { display: block; font: italic 700 170px SR; letter-spacing: -.01em; color: %ap%; }
#end .pr { position: absolute; left: 80px; right: 80px; top: 960px; display: flex; gap: 24px; }
#end .pr div { flex: 1; padding: 30px 0; border-radius: 28px; background: #fff; color: %a2%; text-align: center; font: 900 58px/1.15 ID; }
#end .pr small { display: block; font: 700 28px ID; color: %a3%; }
#end .n { position: absolute; left: 0; right: 0; top: 1240px; text-align: center; font: 700 42px ID; }
#end .a { position: absolute; left: 0; right: 0; top: 1360px; text-align: center; font: 700 38px/1.55 ID; color: rgba(255,255,255,.85); }
#end .logo { position: absolute; left: 0; right: 0; top: 380px; text-align: center; font: 900 40px ID; letter-spacing: .3em; }
"""
    for kk, v in PAL.items(): css = css.replace("%" + kk + "%", v)
    css = css.replace("%SERIF%", SERIF)
    body = f'<div id="bw"><video id="base" class="v clip" src="base.mp4" muted playsinline data-start="0" data-duration="{TEND}" data-track-index="0"></video></div>'
    vids = []
    for j, s in enumerate(shots):
        parts = s["bg"].split(":"); cls = {"talk": "talk", "acc": "acc", "white": "white", "v": "vid"}[parts[0]]
        if parts[0] == "v":
            cid = parts[1]; shutil.copy(os.path.join(LIB, "clips", cid + ".mp4"), os.path.join(D, "clips", cid + ".mp4"))
            body += f'<video id="vv{j}" class="v clip{" gray" if "bw" in parts else ""}" src="clips/{cid}.mp4" muted playsinline data-start="{s["t"]}" data-duration="{round(s["end"] - s["t"] + .05, 2)}" data-track-index="{1 + len(vids) % 2}" style="z-index:{5 + j}"></video>'
            vids.append(j)
        lines, cur = [], None
        for n, (disp, st, tt) in enumerate(s["items"]):
            if st == "x": continue
            if cur is None or (st == "G"): cur = [st, []]; lines.append(cur)  # version calme : une seule ligne qui se remplit
            cur[1].append((n, disp, st))
        body += f'<div class="shot {cls}" id="h{j}" style="z-index:{5 + j}"><div class="stk">' + "".join('<div class="ln">' + "".join(f'<span class="wd {st}" id="h{j}w{n}" style="font-size:{fit(st, disp)}px">{e(disp)}</span>' for n, disp, st in ws) + "</div>" for st, ws in lines) + "</div></div>"
    body += f'''<div id="end"><div class="logo">KADIO COIFFURE</div><div class="k">{END[0]}</div><div class="pr">{"".join(f"<div>{a}<small>{b}</small></div>" for a, b in END[1])}</div>
<div class="n">{END[2]}</div><div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div></div><div id="flash"></div>'''
    SH = [dict(t=s["t"], end=s["end"], bg=s["bg"], w=[(n, st, tt) for n, (d_, st, tt) in enumerate(s["items"]) if st != "x"]) for s in shots]
    js = "const SH = " + json.dumps(SH) + ", TE = " + str(TEND) + ";\n" + """
SH.forEach(function (s, j) {
  const p = "#h" + j, b = s.bg.split(":"); show(p, s.t, s.end);
  if (b[0] === "talk") { tl.set("#bw", { scale: b.indexOf("z") > 0 ? 1.32 : 1.0 }, s.t); tl.set("#base", { filter: b.indexOf("bw") > 0 ? "grayscale(1) contrast(1.25) brightness(.9)" : "none" }, s.t); }
  if (j && b[0] !== "talk") { fin(p, s.t, .25, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(s.t - .03, "whoosh-fast.wav", .12); }
  s.w.forEach(function (w) { const q = p + "w" + w[0], big = w[1] !== "s" && w[1] !== "i";
    tl.fromTo(q, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: .18, ease: "power2.out", immediateRender: false }, w[2]);
    tl.set(q, { opacity: 0 }, 0);
    if (w[1] === "G") cue(w[2], "bass.wav", .22);
  });
});
tl.set("#flash", { opacity: 0 }, 0); tl.set("#bw", { scale: 1 }, 0);
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .logo", TE + .3, .4, { opacity: 0 }, { opacity: 1 });
fin("#end .k", TE + .35, .5, { opacity: 0, scale: 1.2, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .35, "bass.wav", .35);
fin("#end .pr div", TE + .9, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .15, ease: "back.out(2)" }); cue(TE + .9, "pop-bubble.wav", .22);
fin("#end .n", TE + 1.3, .4, { opacity: 0 }, { opacity: 1 }); fin("#end .a", TE + 1.6, .5, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, montage face caméra", css, body, js, T, MUS))
elif F.startswith("serv_"):
    # Série services : style « montage dynamique » validé, une voix, palette + musique propres à chaque vidéo
    import soundfile as sf, subprocess, difflib, re
    K = F[5:]; VD = os.path.join(R, "vo", "serie"); CF = json.load(open(os.path.join(VD, "config.json")))[K]
    SCRIPT = json.load(open(os.path.join(VD, "scripts.json")))[K]
    norm = lambda w: re.sub(r"[^\w'-]", "", w.lower())
    NUM = {"soixante": "60", "soixante-cinq": "65", "cinquante-cinq": "55", "cinquante": "50", "dollars": "$"}
    WJ = os.path.join(VD, K + "_words.json")
    if not os.path.exists(WJ):
        allw = []
        for i in range(len(SCRIPT)):
            tmp = os.path.join(VD, f"_w{i}"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(VD, f"{K}_{i}.wav"), "-ar", "16000", "-ac", "1", tmp + ".wav"], check=True)
            subprocess.run(["whisper-cli", "-m", "/root/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin", "-l", "fr", "-ml", "1", "-sow", "-oj", "-of", tmp, "-np", "-t", "4", "-f", tmp + ".wav"], capture_output=True)
            j = json.load(open(tmp + ".json")); allw.append([[s["text"].strip(), s["offsets"]["from"] / 1000] for s in j["transcription"] if s["text"].strip()])
            os.remove(tmp + ".wav"); os.remove(tmp + ".json")
        json.dump(allw, open(WJ, "w"), ensure_ascii=False)
    WORDS = json.load(open(WJ))
    LEAD, TAIL = .35, .4; VS, t = [], 0.0
    for i in range(len(SCRIPT)):
        src = os.path.join(VD, f"{K}_{i}.wav"); shutil.copy(src, os.path.join(D, f"v_{i}.wav"))
        d = sf.info(src).duration; VS.append(round(t + LEAD, 2)); t += LEAD + d + TAIL
    TEND = round(t + .1, 2); T = round(TEND + (4.4 if CF.get("fx") else 3.6), 2)
    json.dump([{"t": v, "file": f"v_{i}.wav"} for i, v in enumerate(VS)], open(os.path.join(D, "vo.json"), "w"))
    def times(i, toks):
        W = WORDS[i]; a = [NUM.get(norm(x), norm(x)) for x in toks]; b = [norm(w) for w, _ in W]
        out = [None] * len(a)
        for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for q in range(blk.size): out[blk.a + q] = W[blk.b + q][1]
        known = [(q, v) for q, v in enumerate(out) if v is not None] or [(0, 0.0)]
        for q in range(len(out)):
            if out[q] is None:
                prv = [x for x in known if x[0] < q]; nxt = [x for x in known if x[0] > q]
                if prv and nxt: out[q] = prv[-1][1] + (nxt[0][1] - prv[-1][1]) * (q - prv[-1][0]) / (nxt[0][0] - prv[-1][0])
                elif prv: out[q] = prv[-1][1] + .25 * (q - prv[-1][0])
                else: out[q] = max(0.0, nxt[0][1] - .25 * (nxt[0][0] - q))
        for q in range(1, len(out)): out[q] = max(out[q], out[q - 1])
        return out
    def fit(st, txt):
        n = max(len(txt), 1)
        return {"s": 50, "i": 64, "B": min(160, int(1700 / n)), "I": min(190, int(2000 / n)), "G": min(400, int(1500 / n))}[st]
    shots = []
    for i, line in enumerate(CF["spec"]):
        parts = [p.strip() for p in line.split("|")]
        alltoks = [tk for p in parts for tk in p[p.index("]") + 1:].split()]
        tt = times(i, [tk.rsplit("/", 1)[0].split("=")[0] for tk in alltoks]); k = 0
        for p in parts:
            bg, toks = p[1:p.index("]")], p[p.index("]") + 1:].split(); items = []
            for tk in toks:
                w, st = tk.rsplit("/", 1); disp = (w.split("=", 1)[1] if "=" in w else w).replace("_", " ")
                items.append((disp, st, round(VS[i] + tt[k], 2))); k += 1
            shots.append(dict(bg=bg, items=items, t=items[0][2] if shots else 0.0))
    for j, s in enumerate(shots): s["end"] = shots[j + 1]["t"] if j + 1 < len(shots) else TEND
    a1, a2, a3, ai, ap, as_ = CF["pal"]
    css = f"""
@font-face {{ font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }}
@font-face {{ font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }}
@font-face {{ font-family: SR; src: url(fonts/{CF['serif']}); font-weight: 700; font-style: italic; }}
#root {{ background: #000; color: #fff; font-family: ID; }}
.shot {{ position: absolute; inset: 0; visibility: hidden; overflow: hidden; }}
.shot.acc {{ background: radial-gradient(120% 90% at 20% 15%, {a1} 0%, {a2} 45%, {a3} 100%); }}
.shot.white {{ background: #fff; color: {a2}; }}
.shot .pic {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
.shot.bw .pic {{ filter: grayscale(1) contrast(1.25) brightness(.9); }}
.shot.photo:after, .shot.vid:after {{ content: ""; position: absolute; inset: 0; background: radial-gradient(80% 60% at 50% 50%, rgba(0,0,0,.08), rgba(0,0,0,.55)); z-index: 1; }}
.shot.vid {{ background: transparent; }}
.v {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
.v.gray {{ filter: grayscale(1) contrast(1.25) brightness(.9); }}
.stk {{ position: absolute; left: 50px; right: 50px; top: 50%; transform: translateY(-50%); display: flex; flex-direction: column; align-items: center; text-align: center; z-index: 3; }}
.ln {{ display: flex; flex-wrap: wrap; justify-content: center; align-items: baseline; line-height: .95; }}
.wd {{ display: inline-block; opacity: 0; white-space: nowrap; margin: 0 .13em; }}
.photo .wd, .vid .wd {{ text-shadow: 0 4px 30px rgba(0,0,0,.6); }}
.s {{ font-weight: 700; letter-spacing: -.01em; }}
.B, .G {{ font-weight: 900; letter-spacing: -.045em; }}
.G {{ line-height: .85; }}
.I, .i {{ font-family: SR; font-style: italic; font-weight: 700; letter-spacing: -.01em; }}
.photo .I, .vid .I, .photo .i, .vid .i {{ color: {ap}; }}
.white .I, .white .G, .white .B, .white .i {{ color: {ai}; }}
.white .s {{ color: {as_}; }}
.acc .I, .acc .i {{ color: {CF.get('acci', '#fff')}; }}
#flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 60; }}
#end {{ position: absolute; inset: 0; visibility: hidden; z-index: 50; background: radial-gradient(120% 90% at 20% 15%, {a1} 0%, {a2} 45%, {a3} 100%); }}
#end .logo {{ position: absolute; left: 0; right: 0; top: 400px; text-align: center; font: 900 40px ID; letter-spacing: .3em; }}
#end .k {{ position: absolute; left: 0; right: 0; top: 530px; text-align: center; font: 900 150px/0.95 ID; letter-spacing: -.05em; }}
#end .k em {{ display: block; font: italic 700 170px SR; letter-spacing: -.01em; color: #fff; }}
#end .pr {{ position: absolute; left: 90px; right: 90px; top: 1000px; display: flex; gap: 24px; }}
#end .pr div {{ flex: 1; padding: 30px 0; border-radius: 28px; background: #fff; color: {a2}; text-align: center; font: 900 54px/1.15 ID; }}
#end .pr small {{ display: block; font: 700 28px ID; color: {a3}; }}
#end .a {{ position: absolute; left: 0; right: 0; top: 1300px; text-align: center; font: 700 40px/1.55 ID; color: rgba(255,255,255,.9); }}
"""
    FXD = os.path.join(R, "..", "effets")
    if CF.get("fx"): css += open(os.path.join(FXD, "effets.css")).read()
    LIB = os.path.join(R, "..", "..", "bibliotheque"); os.makedirs(os.path.join(D, "clips"), exist_ok=True)
    body, vids = "", []
    for j, s in enumerate(shots):
        parts = s["bg"].split(":"); kind = parts[0]
        cls = {"p": "photo", "v": "vid", "acc": "acc", "white": "white"}[kind] + (" bas" if "bas" in parts else "") + (" bw" if "bw" in parts else "")
        if "focus" in parts: cls += " focus"
        h = f'<div class="shot {cls}" id="h{j}" style="z-index:{5 + j}">'
        if kind == "p":
            fx = next((x[2:] for x in parts if x.startswith("f=")), "50,50,1").split(",")
            h += f'<img class="pic" src="photos/{parts[1]}.jpg" style="object-position:{fx[0]}% {fx[1]}%;transform-origin:{fx[0]}% {fx[1]}%" data-s="{fx[2]}">'
        if kind == "v":
            cid = parts[1]; shutil.copy(os.path.join(LIB, "clips", cid + ".mp4"), os.path.join(D, "clips", cid + ".mp4"))
            body += f'<video id="vv{j}" class="v clip{" gray" if "bw" in parts else ""}" src="clips/{cid}.mp4" muted playsinline data-start="{s["t"]}" data-duration="{round(s["end"] - s["t"] + .05, 2)}" data-track-index="{len(vids) % 2}" style="z-index:{5 + j}"></video>'
            vids.append(j)
        lines, cur = [], None
        for n, (disp, st, tt_) in enumerate(s["items"]):
            if st == "x": continue
            if cur is None or st != cur[0] or st in "BIG": cur = [st, []]; lines.append(cur)
            cur[1].append((n, disp, st))
        h += '<div class="stk"' + (' style="top:77%"' if "bas" in parts else "") + '>' + "".join('<div class="ln">' + "".join(f'<span class="wd {st}" id="h{j}w{n}" style="font-size:{fit(st, disp)}px">{e(disp)}</span>' for n, disp, st in ws) + "</div>" for st, ws in lines) + "</div></div>"
        body += h
    body += f'''<div id="end"><div class="logo">KADIO COIFFURE</div><div class="k">{e(CF["end"][0])}<em style="font-size:{min(170, int(1700 / max(len(CF["end"][1]), 1)))}px">{e(CF["end"][1])}</em></div>
<div class="pr">{"".join(f"<div>{e(a)}<small>{e(b)}</small></div>" for a, b in CF["prix"])}</div>
<div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div></div><div id="flash"></div>'''
    SH = [dict(t=s["t"], end=s["end"], w=[(n, st, tt_) for n, (d_, st, tt_) in enumerate(s["items"]) if st != "x"]) for s in shots]
    js = "const SH = " + json.dumps(SH) + ", TE = " + str(TEND) + ";\n" + """
SH.forEach(function (s, j) {
  const p = "#h" + j; show(p, s.t, s.end);
  if (j) { tl.fromTo(p, { scale: 1.08 }, { scale: 1, duration: .28, ease: "power3.out", immediateRender: false }, s.t);
    if (j % 3 === 0) cue(s.t - .03, "whoosh-fast.wav", .16); else cue(s.t, "click.wav", .1); }
  if (document.querySelector(p + ".focus")) tl.fromTo(p + " .pic", { filter: "blur(18px)" }, { filter: "blur(0px)", duration: .9, ease: "power2.out", immediateRender: false }, s.t);
  const im = document.querySelector(p + " .pic"); if (im) { const z = parseFloat(im.dataset.s); kb(p + " .pic", s.t, s.end - s.t + .1, { scale: z }, { scale: z * 1.08 }); }
  s.w.forEach(function (w) { const q = p + "w" + w[0], big = w[1] !== "s" && w[1] !== "i";
    tl.fromTo(q, { opacity: 0, scale: big ? 1.35 : 1.15, filter: big ? "blur(10px)" : "blur(0px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: big ? .2 : .1, ease: "power3.out", immediateRender: false }, w[2]);
    tl.set(q, { opacity: 0 }, 0);
    if (w[1] === "G") { cue(w[2], "cut_hit_sub.wav", .3); tl.fromTo("#flash", { opacity: .45 }, { opacity: 0, duration: .25, immediateRender: false }, w[2]); }
  });
});
tl.set("#flash", { opacity: 0 }, 0);
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .logo", TE + .3, .4, { opacity: 0 }, { opacity: 1 });
fin("#end .k", TE + .35, .5, { opacity: 0, scale: 1.2, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .35, "bass.wav", .35);
fin("#end .pr div", TE + .9, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .15, ease: "back.out(2)" }); cue(TE + .9, "pop-bubble.wav", .22);
fin("#end .a", TE + 1.4, .5, { opacity: 0 }, { opacity: 1 });
"""
    if CF.get("fx"): js += open(os.path.join(FXD, "effets.js")).read() + "\nconst V = " + json.dumps(VS) + ", TT = " + str(T) + ";\n" + "\n".join(CF["fx"]) + "\n"
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, série services", css, body, js, T, tuple(CF["mus"])))
elif F == "effets":
    # Démo de la bibliothèque d'effets (montage/effets) sur les photos du salon
    FXD = os.path.join(R, "..", "effets")
    css = open(os.path.join(FXD, "effets.css")).read() + """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/cormorant-garamond-latin-600-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #111; color: #fff; font-family: ID; }
.bgp { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.bgp img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.ttl { position: absolute; left: 50px; top: 70px; padding: 14px 26px; background: #fff; color: #111; font: 900 40px ID; z-index: 95; visibility: hidden; }
"""
    E = [("Curseur", "s_coupe"), ("Carte app", "s_stitch"), ("Sous-titre deux tons", "s_locks"), ("Cadran", "s_design"), ("Touches", "s_coupe"),
         ("Anneau", "s_stitch"), ("Mur de posts", "s_design"), ("Commentaires", "s_locks"), ("Croquis", "s_creative"), ("Lame", "s_coupe"),
         ("Mise au point", "s_design"), ("Billet", "s_coupe"), ("Note vocale", "s_stitch"), ("Image choc", "s_coupe"), ("Zoom dolly", "s_locks"),
         ("Une de journal", "s_design"), ("Déchirure", "s_creative"), ("Couches 3D", "s_stitch"), ("Corps en code", "s_stitch"), ("Envol", "s_creative"), ("Texte derrière", "s_stitch"), ("Clones", "s_coupe"), ("Pile de têtes", "s_design")]
    DU = 2.2; T = round(len(E) * DU + 1.5, 2)
    body = "".join(f'<div class="bgp" id="bg{i}"><img src="photos/{p}.jpg"></div>' for i, (_, p) in enumerate(E))
    body += '<div class="ttl">23 effets · Kadio Coiffure</div>'
    PH = ["photos/" + x for x in ("s_stitch.jpg", "s_locks.jpg", "s_creative.jpg", "s_design.jpg", "s_coupe.jpg", "b1.jpg", "b2.jpg", "b3.jpg", "b4.jpg", "b5.jpg", "b6.jpg", "b8.jpg", "l1.jpg", "l2.jpg")]
    js = open(os.path.join(FXD, "effets.js")).read() + "\nconst DU = " + str(DU) + ", PH = " + json.dumps(PH) + ";\n" + """
const NE = 23;
for (let i = 0; i < NE; i++) { show("#bg" + i, i * DU, i === NE - 1 ? null : (i + 1) * DU); kb("#bg" + i + " img", i * DU, DU, { scale: 1.12 }, { scale: 1.0 }); }
show(".ttl", 0, 2.0);
const A = (i) => i * DU + .15, D2 = DU - .2;
FX.curseur(A(0), D2, { x: 540, y: 820 });
FX.carte(A(1), D2, { titre: "Kadio Coiffure", sous: "Réservation en ligne", bouton: "Réserver", encours: "Réservation…", fini: "Confirmé ✓", icone: "K" });
FX.bande([["Une", A(2) + .1], ["coupe", A(2) + .4], ["nette,", A(2) + .7], ["chaque", A(2) + 1.0], ["fois.", A(2) + 1.35]], { par: 5 });
FX.cadran(A(3), D2, { cible: 5 });
FX.touches(A(4), D2, { mot: "KADIO" });
FX.anneau(A(5), D2, { texte: "NATTES · DESIGN · CROISÉ · " });
FX.mur(A(6), D2, { images: PH, n: 72, total: 1711, suffixe: " clients" });
FX.commentaires(A(7), D2, { liste: [["kadiocoiffure", "Commente RDV pour réserver 👇"], ["mariama", "RDV"], ["jo.b", "RDV samedi ?"]] });
FX.croquis(A(8), D2, { mot: "unique", couleur: "#fff", top: 760 });
FX.lame(A(9), D2, { image: "photos/s_coupe.jpg", etiquettes: ["Dégradé", "Contour", "Barbe"] });
FX.miseaupoint(A(10), D2, "#bg10 img", { de: 22, a: 0 });
FX.billet(A(11), D2, { image: "photos/s_coupe.jpg", num: "50", texte: "CLUB KADIO" });
FX.notevocale(A(12), D2, { top: 300 });
FX.impact(A(13), D2, { image: "photos/s_coupe.jpg", mot: "NET." });
FX.dolly(A(14), D2, "#bg14 img");
FX.journal(A(15), D2, { image: "photos/s_design.jpg", titre: "Twists parfaits", sous: "Séparations tracées à la main" });
FX.dechirure(A(16), D2);
FX.couches(A(17), D2, { image: "photos/s_stitch.jpg", libelles: ["PHOTO", "COULEUR", "TEXTE", "SON"] });
FX.code(A(18), D2, { ascii: "photos/ascii_stitch.png" });
FX.envol(A(19), D2, { image: "photos/s_creative.jpg" });
FX.derriere(A(20), D2, { image: "photos/s_stitch.jpg", detoure: "photos/cut_s_stitch.png", mot: "NATTES" });
FX.clones(A(21), D2, { image: "photos/s_coupe.jpg", detoure: "photos/cut_s_coupe.png", n: 5 });
FX.pile(A(22), D2 + .6, { image: "photos/s_design.jpg", detoure: "photos/cut_s_design.png", n: 4 });
FX.liste(.2, T - .3, ["Curseur", "Carte app", "Sous-titre", "Cadran", "Touches", "Anneau", "Mur", "Commentaires", "Croquis", "Lame", "Mise au point", "Billet", "Note vocale", "Image choc", "Zoom dolly", "Journal", "Déchirure", "Couches 3D", "Code", "Envol", "Derrière", "Clones", "Pile"], Array.from({ length: NE }, (_, i) => i * DU));
"""
    open(os.path.join(D, "index.html"), "w").write(page("Bibliothèque d'effets Kadio", css, body, js, T, ("m1183", 20)))
elif F.startswith("doc_"):
    # Style « documentaire cinéma » : sujet détouré sur fond gris clair brumeux, titre serif rouge derrière le sujet, mise au point, une voix
    import soundfile as sf, subprocess, difflib, re
    K = F[4:]; VD = os.path.join(R, "vo", "doc"); CF = json.load(open(os.path.join(VD, K + ".json"))); SCRIPT = json.load(open(os.path.join(VD, "script.json")))
    norm = lambda w: re.sub(r"[^\w'-]", "", w.lower()).replace("ka-dio", "kadio").replace("cadio", "kadio")
    WJ = os.path.join(VD, K + "_words.json")
    if not os.path.exists(WJ):
        allw = []
        for i in range(len(SCRIPT)):
            tmp = os.path.join(VD, f"_w{i}"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(VD, f"{K}_{i}.wav"), "-ar", "16000", "-ac", "1", tmp + ".wav"], check=True)
            subprocess.run(["whisper-cli", "-m", "/root/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin", "-l", "fr", "-ml", "1", "-sow", "-oj", "-of", tmp, "-np", "-t", "4", "-f", tmp + ".wav"], capture_output=True)
            j = json.load(open(tmp + ".json")); allw.append([[s["text"].strip(), s["offsets"]["from"] / 1000] for s in j["transcription"] if s["text"].strip()])
            os.remove(tmp + ".wav"); os.remove(tmp + ".json")
        json.dump(allw, open(WJ, "w"), ensure_ascii=False)
    WORDS = json.load(open(WJ))
    LEAD, TAIL = .5, .55; VS, t = [], 0.0
    for i in range(len(SCRIPT)):
        src = os.path.join(VD, f"{K}_{i}.wav"); shutil.copy(src, os.path.join(D, f"v_{i}.wav"))
        d = sf.info(src).duration; VS.append(round(t + LEAD, 2)); t += LEAD + d + TAIL
    TEND = round(t, 2); T = round(TEND + 3.6, 2)
    json.dump([{"t": v, "file": f"v_{i}.wav"} for i, v in enumerate(VS)], open(os.path.join(D, "vo.json"), "w"))
    def times(i, toks):
        W = WORDS[i]; a = [norm(x) for x in toks]; b = [norm(w) for w, _ in W]; out = [None] * len(a)
        for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for q in range(blk.size): out[blk.a + q] = W[blk.b + q][1]
        known = [(q, v) for q, v in enumerate(out) if v is not None] or [(0, 0.0)]
        for q in range(len(out)):
            if out[q] is None:
                prv = [x for x in known if x[0] < q]; nxt = [x for x in known if x[0] > q]
                out[q] = (prv[-1][1] + (nxt[0][1] - prv[-1][1]) * (q - prv[-1][0]) / (nxt[0][0] - prv[-1][0])) if prv and nxt else (prv[-1][1] + .25 * (q - prv[-1][0]) if prv else max(0.0, nxt[0][1] - .25 * (nxt[0][0] - q)))
        for q in range(1, len(out)): out[q] = max(out[q], out[q - 1])
        return out
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: BM; src: url(fonts/bodoni-moda-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: BM; src: url(fonts/bodoni-moda-latin-700-normal.woff2); font-weight: 700; }
#root { background: #e9e6e0; color: #2b2b2b; font-family: ID; }
.bgd { position: absolute; inset: 0; background: radial-gradient(90% 70% at 50% 42%, #f6f4f0 0%, #dedad3 55%, #a9a49c 100%); }
.fog { position: absolute; left: -20%; right: -20%; height: 700px; border-radius: 50%; background: radial-gradient(closest-side, rgba(255,255,255,.75), rgba(255,255,255,0)); filter: blur(30px); }
.sc { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.ttl { position: absolute; left: 40px; right: 40px; top: 250px; text-align: center; z-index: 2; }
.ttl .bf, .ttl .af { font: 700 40px/1.3 ID; color: #3a3632; text-shadow: 0 0 18px rgba(246,244,240,.9), 0 0 6px rgba(246,244,240,.9); }
.ttl .bf { margin-bottom: 4px; } .ttl .af { margin-top: 10px; max-width: 760px; margin-left: auto; margin-right: auto; }
.ttl .tt { font: 400 200px/0.95 BM; color: #b3122a; letter-spacing: -.02em; white-space: nowrap; }
.w { opacity: 0; display: inline-block; margin: 0 .12em; }
.cut { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 3; transform-origin: 50% 60%; filter: saturate(.85) contrast(1.05); }
.gh { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 6; filter: blur(22px) saturate(.7); opacity: .0; transform-origin: 50% 50%; }
.btm { position: absolute; left: 0; right: 0; bottom: 0; height: 640px; z-index: 4; background: linear-gradient(180deg, rgba(233,230,224,0) 0%, rgba(233,230,224,.85) 45%, #e9e6e0 75%); }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 30; }
#end .k { position: absolute; left: 0; right: 0; top: 640px; text-align: center; font: 400 150px/1 BM; color: #b3122a; letter-spacing: -.02em; }
#end .s { position: absolute; left: 0; right: 0; top: 860px; text-align: center; font: 700 42px ID; color: #3a3632; }
#end .a { position: absolute; left: 0; right: 0; top: 1000px; text-align: center; font: 700 38px/1.6 ID; color: #5a554f; }
#end .c { position: absolute; left: 50%; top: 1220px; transform: translateX(-50%); padding: 28px 56px; border-radius: 999px; background: #b3122a; color: #fff; font: 900 46px ID; white-space: nowrap; }
"""
    body = '<div class="bgd"></div><div class="fog" style="top:1050px"></div><div class="fog" style="top:200px;opacity:.6"></div>'
    SC = []
    for i, line in enumerate(CF["spec"]):
        toks = line.split(); tt = times(i, [tk.rsplit("/", 1)[0].split("=")[0] for tk in toks])
        items = [((tk.rsplit("/", 1)[0].split("=", 1)[1] if "=" in tk.rsplit("/", 1)[0] else tk.rsplit("/", 1)[0]), tk.rsplit("/", 1)[1], round(VS[i] + tt[k], 2)) for k, tk in enumerate(toks)]
        ti = [k for k, x in enumerate(items) if x[1] == "T"]; a0, a1 = ti[0], ti[-1]
        title = " ".join(x[0] for x in items[a0:a1 + 1]); fs = min(200, int(1900 / max(len(title), 1)))
        bf = "".join(f'<span class="w" id="s{i}w{k}">{e(items[k][0])}</span>' for k in range(a0))
        af = "".join(f'<span class="w" id="s{i}w{k}">{e(items[k][0])}</span>' for k in range(a1 + 1, len(items)))
        ph = CF["photos"][i]
        hid = lambda h: h.replace('id="s', 'data-x="s')
        body += f'<div class="sc" id="s{i}"><div class="ttl"><div class="bf" style="visibility:hidden">{hid(bf)}</div><div class="tt w" id="s{i}t" style="font-size:{fs}px">{e(title)}</div><div class="af" style="visibility:hidden">{hid(af)}</div></div><img class="cut" src="photos/cut_{ph}.png"><div class="btm"></div><div class="ttl" style="z-index:5"><div class="bf">{bf}</div><div class="tt" style="font-size:{fs}px;visibility:hidden">{e(title)}</div><div class="af">{af}</div></div>' + (f'<img class="gh" src="photos/cut_{ph}.png">' if CF["fantome"][i] else "") + "</div>"
        SC.append(dict(t=round(VS[i] - LEAD + (.1 if i else .02), 2), w=[(k, x[2]) for k, x in enumerate(items) if x[1] != "T"], tt=items[a0][2], gh=CF["fantome"][i]))
    for i, s in enumerate(SC): s["end"] = SC[i + 1]["t"] + .5 if i + 1 < len(SC) else TEND + .4
    body += f'<div id="end"><div class="k">{e(CF["fin"][0])}</div><div class="s">{e(CF["fin"][1])}</div><div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div><div class="c">Réserve ta place</div></div>'
    js = "const SC = " + json.dumps(SC) + ", TE = " + str(TEND) + ";\n" + """
tl.to(".fog", { x: 160, duration: T, ease: "none" }, 0);
SC.forEach(function (s, i) { const p = "#s" + i; show(p, s.t, s.end); tl.set(p, { zIndex: 2 + i }, 0);
  fin(p, s.t, .55, { opacity: 0 }, { opacity: 1, ease: "power1.inOut" });
  fin(p + " .cut", s.t, .9, { filter: "blur(16px) saturate(.85)", opacity: 0 }, { filter: "blur(0px) saturate(.85)", opacity: 1, ease: "power2.out" });
  tl.fromTo(p + " .cut", { scale: 1.0 }, { scale: 1.07, duration: s.end - s.t, ease: "none", immediateRender: false }, s.t);
  if (s.gh) { tl.fromTo(p + " .gh", { opacity: 0, x: 500, scale: 1.7 }, { opacity: .45, x: -500, scale: 1.7, duration: 2.2, ease: "power1.inOut", immediateRender: false }, s.t + .2); tl.to(p + " .gh", { opacity: 0, duration: .4 }, s.t + 2.2); }
  fin(p + "t", s.tt, .7, { opacity: 0, filter: "blur(14px)", scale: 1.06 }, { opacity: 1, filter: "blur(0px)", scale: 1, ease: "power2.out" });
  s.w.forEach(function (w) { fin(p + "w" + w[0], w[1], .25, { opacity: 0, y: 8 }, { opacity: 1, y: 0, ease: "power2.out" }); });
  if (i) cue(s.t, "swoosh-wind.wav", .12); cue(s.tt, "bass.wav", .16);
});
show("#end", TE, null); fin("#end", TE, .7, { opacity: 0 }, { opacity: 1 }); cue(TE, "whoosh-cine.wav", .18);
fin("#end .k", TE + .2, .8, { opacity: 0, filter: "blur(14px)" }, { opacity: 1, filter: "blur(0px)" });
fin("#end .s", TE + .7, .5, { opacity: 0 }, { opacity: 1 }); fin("#end .a", TE + 1.0, .5, { opacity: 0 }, { opacity: 1 });
fin("#end .c", TE + 1.4, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0, ease: "power3.out" });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, documentaire", css, body, js, T, tuple(CF["mus"])))
elif F == "brut":
    # Modèle « BRUT / MONTÉ » : petite carte photo brute à gauche, grande carte montée (titre serif rouge), glissement latéral entre les scènes
    import soundfile as sf, subprocess, difflib, re
    VD = os.path.join(R, "vo", "brut"); CF = json.load(open(os.path.join(VD, "brut.json"))); SCRIPT = json.load(open(os.path.join(VD, "script.json")))
    norm = lambda w: re.sub(r"[^\w'-]", "", w.lower()).replace("cadio", "kadio")
    WJ = os.path.join(VD, "words.json")
    if not os.path.exists(WJ):
        allw = []
        for i in range(len(SCRIPT)):
            tmp = os.path.join(VD, f"_w{i}"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(VD, f"v_{i}.wav"), "-ar", "16000", "-ac", "1", tmp + ".wav"], check=True)
            subprocess.run(["whisper-cli", "-m", "/root/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin", "-l", "fr", "-ml", "1", "-sow", "-oj", "-of", tmp, "-np", "-t", "4", "-f", tmp + ".wav"], capture_output=True)
            j = json.load(open(tmp + ".json")); allw.append([[s["text"].strip(), s["offsets"]["from"] / 1000] for s in j["transcription"] if s["text"].strip()])
            os.remove(tmp + ".wav"); os.remove(tmp + ".json")
        json.dump(allw, open(WJ, "w"), ensure_ascii=False)
    WORDS = json.load(open(WJ))
    LEAD, TAIL = .45, .5; VS, t = [], 0.0
    for i in range(len(SCRIPT)):
        src = os.path.join(VD, f"v_{i}.wav"); shutil.copy(src, os.path.join(D, f"v_{i}.wav"))
        d = sf.info(src).duration; VS.append(round(t + LEAD, 2)); t += LEAD + d + TAIL
    T = round(t + 2.2, 2)
    json.dump([{"t": v, "file": f"v_{i}.wav"} for i, v in enumerate(VS)], open(os.path.join(D, "vo.json"), "w"))
    def times(i, toks):
        W = WORDS[i]; a = [norm(x) for x in toks]; b = [norm(w) for w, _ in W]; out = [None] * len(a)
        for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for q in range(blk.size): out[blk.a + q] = W[blk.b + q][1]
        known = [(q, v) for q, v in enumerate(out) if v is not None] or [(0, 0.0)]
        for q in range(len(out)):
            if out[q] is None:
                prv = [x for x in known if x[0] < q]; nxt = [x for x in known if x[0] > q]
                out[q] = (prv[-1][1] + (nxt[0][1] - prv[-1][1]) * (q - prv[-1][0]) / (nxt[0][0] - prv[-1][0])) if prv and nxt else (prv[-1][1] + .25 * (q - prv[-1][0]) if prv else max(0.0, nxt[0][1] - .25 * (nxt[0][0] - q)))
        for q in range(1, len(out)): out[q] = max(out[q], out[q - 1])
        return out
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: BM; src: url(fonts/bodoni-moda-latin-400-normal.woff2); font-weight: 400; }
#root { background: radial-gradient(120% 80% at 50% 30%, #1c2333 0%, #0d1220 60%, #070a12 100%); color: #fff; font-family: ID; }
.card { position: absolute; border: 5px solid #fff; border-radius: 26px; overflow: hidden; background: #e7e4de; box-shadow: 0 30px 80px rgba(0,0,0,.5); }
#raw { left: 50px; top: 700px; width: 330px; height: 600px; z-index: 2; }
#ed { left: 395px; top: 440px; width: 635px; height: 1080px; z-index: 3; }
.chip { position: absolute; padding: 6px 18px 8px; background: #fff; color: #0b0b0b; font: 900 40px ID; letter-spacing: .02em; border-radius: 8px; z-index: 5; transform: translateX(-50%); }
.hd { position: absolute; left: 400px; top: 1545px; font: 700 34px ID; font-style: italic; color: #fff; z-index: 5; }
.rs, .es { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.rs img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.es { background: linear-gradient(180deg, #f2f0ec 0%, #e4e0d9 55%, #c9c3ba 100%); }
.es img { position: absolute; left: 0; right: 0; bottom: 0; width: 100%; height: 82%; object-fit: cover; -webkit-mask-image: linear-gradient(180deg, transparent 0%, #000 28%, #000 82%, transparent 100%); mask-image: linear-gradient(180deg, transparent 0%, #000 28%, #000 82%, transparent 100%); filter: saturate(.9) contrast(1.05); transform-origin: 50% 60%; }
.tx { position: absolute; left: 24px; right: 24px; top: 60px; text-align: center; z-index: 2; }
.tx .bf, .tx .af { font: 700 30px/1.3 ID; color: #2f2c29; }
.tx .af { margin-top: 8px; }
.tx .tt { font: 400 130px/0.95 BM; color: #d3121e; letter-spacing: -.02em; }
.w { opacity: 0; display: inline-block; margin: 0 .12em; }
"""
    body = '<div class="chip" style="left:215px;top:665px">BRUT</div><div class="chip" style="left:712px;top:405px">MONTÉ</div><div class="hd">@kadiocoiffure</div>'
    raw, ed, SC = "", "", []
    for i, line in enumerate(CF["spec"]):
        toks = line.split(); tt = times(i, [tk.rsplit("/", 1)[0] for tk in toks])
        items = [(tk.rsplit("/", 1)[0], tk.rsplit("/", 1)[1], round(VS[i] + tt[k], 2)) for k, tk in enumerate(toks)]
        ti = [k for k, x in enumerate(items) if x[1] == "T"]; a0, a1 = ti[0], ti[-1]
        title = " ".join(x[0] for x in items[a0:a1 + 1]); fs = min(130, int(1150 / max(len(title), 1)))
        bf = "".join(f'<span class="w" id="e{i}w{k}">{e(items[k][0])}</span>' for k in range(a0))
        af = "".join(f'<span class="w" id="e{i}w{k}">{e(items[k][0])}</span>' for k in range(a1 + 1, len(items)))
        ph = CF["photos"][i]
        raw += f'<div class="rs" id="r{i}"><img src="photos/{ph}.jpg"></div>'
        ed += f'<div class="es" id="e{i}"><img src="photos/{ph}.jpg"><div class="tx"><div class="bf">{bf}</div><div class="tt w" id="e{i}t" style="font-size:{fs}px">{e(title)}</div><div class="af">{af}</div></div></div>'
        SC.append(dict(t=round(VS[i] - LEAD + (.15 if i else .02), 2), w=[(k, x[2]) for k, x in enumerate(items) if x[1] != "T"], tt=items[a0][2]))
    for i, s in enumerate(SC): s["end"] = SC[i + 1]["t"] + .6 if i + 1 < len(SC) else T
    body += f'<div class="card" id="raw">{raw}</div><div class="card" id="ed">{ed}</div>'
    js = "const SC = " + json.dumps(SC) + ";\n" + """
fin(".card, .chip, .hd", .02, .6, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
SC.forEach(function (s, i) { const E = "#e" + i, Rr = "#r" + i; show(E, s.t, s.end); show(Rr, s.t, s.end); tl.set(E, { zIndex: 1 + i }, 0); tl.set(Rr, { zIndex: 1 + i }, 0);
  if (i) { fin(E, s.t, .6, { x: 640 }, { x: 0, ease: "power3.inOut" }); tl.to("#e" + (i - 1), { x: -640, duration: .6, ease: "power3.inOut" }, s.t);
           fin(Rr, s.t + .08, .6, { x: 340 }, { x: 0, ease: "power3.inOut" }); tl.to("#r" + (i - 1), { x: -340, duration: .6, ease: "power3.inOut" }, s.t + .08);
           tl.set("#e" + (i - 1) + ", #r" + (i - 1), { x: 0 }, 0); cue(s.t, "whoosh-fast.wav", .2); }
  tl.fromTo(E + " img", { scale: 1.0 }, { scale: 1.08, duration: s.end - s.t, ease: "none", immediateRender: false }, s.t);
  fin(E + "t", s.tt, .55, { opacity: 0, filter: "blur(12px)", y: 10 }, { opacity: 1, filter: "blur(0px)", y: 0, ease: "power2.out" }); cue(s.tt, "bass.wav", .14);
  s.w.forEach(function (w) { fin(E + "w" + w[0], w[1], .22, { opacity: 0, y: 6 }, { opacity: 1, y: 0, ease: "power2.out" }); });
});
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, brut et monté", css, body, js, T, tuple(CF["mus"])))
elif F == "barbvid":
    # Vidéo barbier filmée : zooms, textes animés, illustrations dessinées, sound design, carte de fin
    shutil.copy(os.path.join(R, "rushs", "barbvid.mp4"), os.path.join(D, "rush.mp4"))
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    VD = 12.45; TE = VD; T = round(TE + 3.6, 2)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; --o: #ff7a1a; }
#vw { position: absolute; inset: 0; overflow: hidden; transform-origin: 55% 30%; }
#vw .v { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
#ill { position: absolute; inset: 0; width: 1080px; height: 1920px; }
#ill path, #ill circle { fill: none; stroke-linecap: round; stroke-linejoin: round; }
.grad:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.35), rgba(0,0,0,0) 25%, rgba(0,0,0,0) 60%, rgba(0,0,0,.55)); }
.tx { position: absolute; left: 60px; right: 60px; text-align: center; visibility: hidden; z-index: 20; }
.tx .w { display: inline-block; margin: 0 .12em; }
.B { font: 900 150px/0.92 ID; letter-spacing: -.05em; text-shadow: 0 8px 40px rgba(0,0,0,.6); }
.S { font: 700 46px ID; text-shadow: 0 4px 24px rgba(0,0,0,.7); }
.I { font: italic 700 120px/1 SR; color: var(--o); text-shadow: 0 6px 30px rgba(0,0,0,.6); }
#card { position: absolute; inset: 0; visibility: hidden; z-index: 15; background: radial-gradient(120% 90% at 30% 20%, #2a1608 0%, #0b0705 60%, #000 100%); }
.chip { position: absolute; padding: 14px 30px; border-radius: 999px; background: var(--o); color: #000; font: 900 44px ID; visibility: hidden; z-index: 21; }
#flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 30; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120% 90% at 30% 20%, #2a1608 0%, #0b0705 60%, #000 100%); }
#end .k { position: absolute; left: 0; right: 0; top: 520px; text-align: center; font: 900 140px/0.95 ID; letter-spacing: -.05em; }
#end .k em { display: block; font: italic 700 150px SR; color: var(--o); }
#end .pr { position: absolute; left: 90px; right: 90px; top: 930px; display: flex; gap: 24px; }
#end .pr div { flex: 1; padding: 30px 0; border-radius: 28px; background: #fff; color: #000; text-align: center; font: 900 60px/1.1 ID; }
#end .pr small { display: block; font: 700 28px ID; color: #6b3a10; }
#end .a { position: absolute; left: 0; right: 0; top: 1220px; text-align: center; font: 700 38px/1.55 ID; color: rgba(255,255,255,.85); }
#end .c { position: absolute; left: 50%; top: 1400px; transform: translateX(-50%); padding: 28px 56px; border-radius: 999px; background: var(--o); color: #000; font: 900 48px ID; white-space: nowrap; }
"""
    W = lambda s, cls: "".join(f'<span class="w {cls}">{e(x)}</span>' for x in s.split())
    body = f"""<div id="vw" class="grad"><video id="rush" class="v clip" src="rush.mp4" muted playsinline data-start="0" data-duration="{VD}" data-track-index="0"></video>
</div>
<div id="card"></div>
<div class="tx" id="t0" style="top:140px"><div class="S">{W("chez Kadio Coiffure", "")}</div></div>
<div class="tx" id="t1" style="top:700px"><div class="B">{W("Le", "")}</div><div class="I" style="font-size:190px">{W("dégradé", "")}</div><div class="S">{W("en 10 secondes", "")}</div></div>
<div class="tx" id="t2" style="top:1280px"><div class="S">{W("d'abord,", "")}</div><div class="B">{W("la tondeuse", "")}</div></div>
<div class="tx" id="t4" style="top:1380px"><div class="B" style="font-size:230px">{W("PROPRE.", "")}</div></div>
<div id="flash"></div>
<div id="end"><div class="k">Kadio Coiffure<em>Barbier.</em></div><div class="pr"><div>50 $<small>coupe</small></div><div>60 $<small>coupe + barbe</small></div></div>
<div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div><div class="c">Réserve ta place</div></div>"""
    js = "const TE = " + str(TE) + ";\n" + """
const draw = (sel, t, d) => { const el = document.querySelector(sel); if (!el) return; const L = el.getTotalLength ? el.getTotalLength() : 1500;
  tl.set(sel, { strokeDashoffset: L, strokeDasharray: el.getAttribute("stroke-dasharray") ? null : L, opacity: 0 }, 0);
  if (!el.getAttribute("stroke-dasharray")) { tl.fromTo(sel, { strokeDashoffset: L, opacity: 1 }, { strokeDashoffset: 0, duration: d, ease: "power2.inOut", immediateRender: false }, t); }
  else { tl.fromTo(sel, { opacity: 0, strokeDashoffset: 240 }, { opacity: 1, strokeDashoffset: 0, duration: d, ease: "power2.out", immediateRender: false }, t); tl.to(sel, { strokeDashoffset: -160, duration: 2, ease: "none" }, t + d); } };
const pop = (sel, t, big) => { show(sel, t, null); fin(sel + " .w", t, big ? .3 : .2, { opacity: 0, scale: big ? 1.5 : 1.15, filter: big ? "blur(12px)" : "blur(0px)", y: big ? 0 : 20 }, { opacity: 1, scale: 1, filter: "blur(0px)", y: 0, stagger: .07, ease: "power3.out" }); };
const out = (sel, t) => { tl.to(sel, { opacity: 0, y: -30, duration: .25, ease: "power2.in" }, t); tl.set(sel, { opacity: 1, y: 0 }, 0); tl.set(sel, { autoAlpha: 0 }, t + .26); };
// 0–1 s : arrivée, zoom d'entrée
tl.fromTo("#vw", { scale: 1.25 }, { scale: 1.0, duration: 1.0, ease: "power3.out", immediateRender: false }, 0);
pop("#t0", .15, false); out("#t0", .95); cue(0, "whoosh-cine.wav", .3);
// 1–3,3 s : la caméra est masquée -> carte titre animée
show("#card", .98, 3.3); fin("#card", .98, .35, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(.98, "whoosh-fast.wav", .3);
pop("#t1", 1.2, true); cue(1.2, "cut_hit_sub.wav", .35); out("#t1", 3.05);
tl.to("#card", { clipPath: "inset(100% 0 0 0)", duration: .35, ease: "power4.inOut" }, 3.0); cue(3.0, "whoosh-fast.wav", .28);
// 3,3–7,2 s : la tondeuse sur la nuque, zoom + ligne de dégradé dessinée + sabots
tl.fromTo("#vw", { scale: 1.0 }, { scale: 1.38, duration: .5, ease: "power3.inOut", immediateRender: false }, 3.3);
tl.to("#vw", { scale: 1.5, duration: 3.2, ease: "none" }, 3.8);
pop("#t2", 3.5, false); out("#t2", 6.6); cue(3.4, "tondeuse.wav", .55); cue(5.2, "tondeuse.wav", .45);
// 7,2–9,2 s : le dégradé fini, cercle dessiné, recadrage
tl.to("#vw", { scale: 1.12, duration: .45, ease: "power3.inOut" }, 7.2); cue(7.2, "whoosh-fast.wav", .25);
tl.set("#vw", { transformOrigin: "52% 26%" }, 7.2);
// 9,2–12,5 s : le profil, flash + PROPRE. + étincelles + lente poussée
tl.fromTo("#flash", { opacity: .7 }, { opacity: 0, duration: .35, immediateRender: false }, 9.6); tl.set("#flash", { opacity: 0 }, 0);
tl.set("#vw", { transformOrigin: "65% 35%" }, 9.3); tl.to("#vw", { scale: 1.3, duration: 3.1, ease: "power1.inOut" }, 9.3);
pop("#t4", 9.6, true); cue(9.6, "cut_hit_sub.wav", .45); cue(9.6, "bass.wav", .3); out("#t4", 12.2);
// fin
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .k", TE + .3, .5, { opacity: 0, scale: 1.2, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .3, "bass.wav", .35);
fin("#end .pr div", TE + .9, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .15, ease: "back.out(2)" }); cue(TE + .9, "pop-bubble.wav", .22);
fin("#end .a", TE + 1.4, .5, { opacity: 0 }, { opacity: 1 }); fin("#end .c", TE + 1.7, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio barbier, vidéo du salon", css, body, js, T, ("m288", 0)))
elif F.startswith("sv_"):
    # Vidéo du salon, montage simple : zooms, 3–4 textes animés, sons, carte de fin (même manière que barbvid)
    import subprocess
    SV = {
     "locs": dict(col="#d2763a", mus=("m134", 0), o="50% 35%",
       tx=[(.2, 4.2, "S", "Départ de microlocs", "I", "sur cheveux naturels"), (9, 14, "D", "Sections fines et régulières"), (22, 27, "D", "Sur tes propres cheveux"), (32, 37.5, "D", "Coiffées et prêtes")],
       end=("Départ de", "microlocs."), prix=[("Sur", "rendez-vous"), ("Club", "Kadio")]),
     "tresses": dict(col="#8e5cff", mus=("m744", 0), o="55% 50%",
       tx=[(.2, 4.2, "S", "Préparation", "I", "pose de perruque"), (8, 13, "D", "Nattes à plat, bien serrées"), (18, 23, "D", "Une base plate et propre"), (25, 29.5, "D", "Prête pour la perruque")],
       end=("Pose de", "perruque."), prix=[("Sur", "rendez-vous"), ("Kadio", "Coiffure")]),
     "micro": dict(col="#e8b04a", mus=("m657", 0), o="55% 45%",
       tx=[(.2, 4.2, "S", "Réparation", "I", "de microlocs"), (8, 13, "D", "Racine par racine"), (19, 24, "D", "Outil fin, geste précis"), (30, 35, "D", "On reprend chaque microloc"), (39, 44.5, "D", "Solides jusqu'à la racine")],
       end=("Réparation", "microlocs."), prix=[("Sur", "rendez-vous"), ("Club", "Kadio")]),
     "nattes": dict(col="#13b5a6", mus=("m31", 0), o="50% 50%",
       tx=[(.2, 4.2, "S", "Nattes", "I", "collées"), (5.5, 9.5, "D", "Séparations nettes"), (10.5, 15.2, "D", "Tressées serrées à la main")],
       end=("Nattes", "collées."), prix=[("40 $", "dès"), ("Sur", "rendez-vous")]),
     "design": dict(col="#ff3d6e", mus=("m989", 0), o="50% 40%",
       tx=[(.2, 4.0, "S", "Nattes collées", "I", "design zigzag"), (4.8, 9.1, "D", "Motif tracé à la main")],
       end=("Nattes", "design."), prix=[("dès 60 $", "design croisé"), ("Sur", "rendez-vous")]),
     "entretien": dict(col="#3fae6a", mus=("m839", 0), o="50% 45%",
       tx=[(.2, 4.2, "S", "Entretien", "I", "de microlocs"), (10, 15, "D", "Racine par racine"), (24, 29, "D", "Des sections qui restent nettes"), (40, 45, "D", "Outil fin, geste précis"), (56, 61, "D", "Des microlocs solides")],
       end=("Entretien", "microlocs."), prix=[("Sur", "rendez-vous"), ("Club", "Kadio")]),
     "perruque": dict(col="#c86bd6", mus=("m130", 0), o="50% 40%",
       tx=[(.2, 4.2, "S", "Pose de perruque", "I", "la finition"), (6, 10.5, "D", "Coupe sur mesure autour du visage"), (14.2, 18.8, "D", "Baby hair coiffés")],
       end=("Finition", "perruque."), prix=[("Sur", "rendez-vous"), ("Kadio", "Coiffure")]),
     "barbier": dict(col="#e0a43c", mus=("m288", 0), o="55% 35%",
       tx=[(.2, 4.2, "S", "Coupe barbier", "I", "les finitions"), (5.5, 10, "D", "Contour net à la tondeuse")],
       end=("Coupe", "barbier."), prix=[("50 $", "coupe"), ("60 $", "coupe + barbe")]),
     "anc1": dict(col="#d8b26a", mus=("m623", 0), o="50% 45%", tx=[(.2, 4.2, "S", "French", "I", "curls"), (5.8, 9.2, "D", "Boucles posées à la main"), (9.4, 12.3, "D", "Du mouvement, de la légèreté")], end=("French", "curls."), prix=[("Sur", "rendez-vous"), ("Kadio", "Coiffure")]),
     "anc2": dict(col="#c2185b", mus=("m184", 0), o="50% 40%", tx=[(.2, 4.2, "S", "Knotless", "I", "bouts bouclés"), (5.2, 10.2, "D", "Sans nœud, des boucles au bout")], end=("Knotless", "bouclées."), prix=[("Sur", "rendez-vous"), ("Kadio", "Coiffure")]),
     "anc3": dict(col="#2b8bff", mus=("m126", 0), o="50% 40%", tx=[(.2, 4.2, "S", "Barrel twists", "I", "sur locks"), (8, 13, "D", "Locks séparées une par une"), (17, 22, "D", "Enroulées bien serrées"), (25, 29.8, "D", "Un style qui tient")], end=("Barrel", "twists."), prix=[("Sur", "rendez-vous"), ("Kadio", "Coiffure")]),
     "anc4": dict(col="#13a89e", mus=("m32", 0), o="50% 45%", tx=[(.2, 4.2, "S", "Flat", "I", "twists"), (5.2, 9.6, "D", "Torsadés à plat, bien nets")], end=("Flat", "twists."), prix=[("Sur", "rendez-vous"), ("Kadio", "Coiffure")]),
     "anc5": dict(col="#8e5cff", mus=("m1068", 0), o="50% 40%", tx=[(.2, 4.2, "S", "Fulani", "I", "+ contour"), (5, 9.6, "D", "Tresses fulani"), (10.4, 15.8, "D", "Contours faits par le barbier")], end=("Fulani", "+ contour."), prix=[("Sur", "rendez-vous"), ("Kadio", "Coiffure")]),
     "anc6": dict(col="#e0601f", mus=("m51", 0), o="50% 45%", tx=[(.2, 4.2, "S", "Nattes", "I", "design"), (5, 9.5, "D", "Motif tracé à la main"), (10, 14.2, "D", "Finitions au millimètre")], end=("Nattes", "design."), prix=[("dès 60 $", "design croisé"), ("Sur", "rendez-vous")]),
     "dos": dict(col="#4a8fe0", mus=("m501", 0), o="50% 40%",
       tx=[(.2, 4.2, "S", "Locks", "I", "vue de dos"), (5.2, 10.4, "D", "Des séparations bien carrées")],
       end=("Tes", "locks."), prix=[("65 $/mois", "Club locks"), ("Sur", "rendez-vous")]),
    }
    K = F[3:]; C = SV[K]
    shutil.copy(os.path.join(R, "rushs", F + ".mp4"), os.path.join(D, "rush.mp4"))
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    VD = round(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(D, "rush.mp4")]).strip()) - .05, 2)
    TE = VD; T = round(TE + 3.6, 2)
    if "z" not in C:
        zz, t0, k = [(0, 1.18, 1.0, 1.2, C["o"])], 1.2, 0
        while t0 < VD - .5:
            d = min(7.0, VD - t0); a0, a1 = (1.0, 1.12) if k % 2 == 0 else (1.12, 1.0); zz.append((round(t0, 2), a0, a1, round(d, 2), C["o"])); t0 += d; k += 1
        C["z"] = zz
    C.setdefault("snd", [])
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; --o: %s; }
#vw { position: absolute; inset: 0; overflow: hidden; }
#vw .v { position: absolute; inset: 0; width: 100%%; height: 100%%; object-fit: cover; }
#vw:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.3), rgba(0,0,0,0) 25%%, rgba(0,0,0,0) 55%%, rgba(0,0,0,.6)); }
.tx { position: absolute; left: 60px; right: 60px; top: 1300px; text-align: center; visibility: hidden; z-index: 20; }
.tx .w { display: inline-block; margin: 0 .12em; }
.B { font: 900 150px/0.92 ID; letter-spacing: -.05em; text-shadow: 0 8px 40px rgba(0,0,0,.6); }
.S { font: 700 50px ID; text-shadow: 0 4px 24px rgba(0,0,0,.7); }
.I { font: italic 700 130px/1 SR; color: var(--o); text-shadow: 0 6px 30px rgba(0,0,0,.6); }
.D { display: inline-block; padding: 18px 34px; border-radius: 999px; background: rgba(0,0,0,.55); border: 2px solid var(--o); font: 700 46px ID; }
.D .w { margin: 0 .1em; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120%% 90%% at 30%% 20%%, #1d1d1d 0%%, #0b0b0b 60%%, #000 100%%); }
#end .k { position: absolute; left: 0; right: 0; top: 520px; text-align: center; font: 900 140px/0.95 ID; letter-spacing: -.05em; }
#end .k em { display: block; font: italic 700 140px SR; color: var(--o); }
#end .pr { position: absolute; left: 90px; right: 90px; top: 930px; display: flex; gap: 24px; }
#end .pr div { flex: 1; padding: 30px 0; border-radius: 28px; background: #fff; color: #000; text-align: center; font: 900 56px/1.1 ID; }
#end .pr small { display: block; font: 700 28px ID; color: #555; }
#end .a { position: absolute; left: 0; right: 0; top: 1220px; text-align: center; font: 700 38px/1.55 ID; color: rgba(255,255,255,.85); }
#end .c { position: absolute; left: 50%%; top: 1400px; transform: translateX(-50%%); padding: 28px 56px; border-radius: 999px; background: var(--o); color: #000; font: 900 48px ID; white-space: nowrap; }
""" % C["col"]
    Wd = lambda s: "".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    body = f'<div id="vw"><video id="rush" class="v clip" src="rush.mp4" muted playsinline data-start="0" data-duration="{VD}" data-track-index="0"></video></div>'
    C["tx"] = [x if len(x) == 6 else (x[0], x[1], x[2], x[3], "", "") for x in C["tx"]]
    for i, (a, b, c1, s1, c2, s2) in enumerate(C["tx"]):
        body += f'<div class="tx" id="t{i}"' + (' style="top:1480px"' if c1 == "D" else "") + '>' + (f'<div class="{c1}">{Wd(s1)}</div>' if s1 else "") + (f'<div class="{c2}">{Wd(s2)}</div>' if s2 else "") + "</div>"
    body += f'''<div id="end"><div class="k">{e(C["end"][0])}<em>{e(C["end"][1])}</em></div><div class="pr">{"".join(f"<div>{e(p)}<small>{e(q)}</small></div>" for p, q in C["prix"])}</div>
<div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div><div class="c">Réserve ta place</div></div>'''
    js = "const TE = " + str(TE) + ", Z = " + json.dumps(C["z"]) + ", TX = " + json.dumps(C["tx"]) + ", SND = " + json.dumps(C["snd"]) + ";\n" + """
Z.forEach(function (z, i) { tl.set("#vw", { transformOrigin: z[4] }, z[0]); tl.fromTo("#vw", { scale: z[1] }, { scale: z[2], duration: z[3], ease: i === 0 ? "power3.out" : "sine.inOut", immediateRender: false }, z[0]); });
tl.set("#vw", { scale: Z[0][1] }, 0); cue(0, "whoosh-cine.wav", .28);
TX.forEach(function (x, i) { const p = "#t" + i, big = x[2] === "B" && !x[4]; show(p, x[0], x[1]);
  fin(p + " .w", x[0], big ? .3 : .22, { opacity: 0, scale: big ? 1.5 : 1.15, filter: big ? "blur(12px)" : "blur(0px)", y: big ? 0 : 20 }, { opacity: 1, scale: 1, filter: "blur(0px)", y: 0, stagger: .07, ease: "power3.out" });
  tl.to(p, { opacity: 0, y: -30, duration: .25, ease: "power2.in" }, x[1] - .25); tl.set(p, { opacity: 1, y: 0 }, 0);
  cue(x[0], x[2] === "D" ? "pop-bubble.wav" : "whoosh-fast.wav", x[2] === "D" ? .16 : .2); });
SND.forEach(function (s) { cue(s[0], s[1], s[2]); });
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .k", TE + .3, .5, { opacity: 0, scale: 1.2, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .3, "bass.wav", .35);
fin("#end .pr div", TE + .9, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .15, ease: "back.out(2)" }); cue(TE + .9, "pop-bubble.wav", .22);
fin("#end .a", TE + 1.4, .5, { opacity: 0 }, { opacity: 1 }); fin("#end .c", TE + 1.7, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, vidéo du salon", css, body, js, T, C["mus"]))
elif F == "avent":
    # Fêtes 1 : « Le calendrier de l'Avent Kadio » — 6 portes, 5 coiffures + la porte 24 (réserve ta place)
    HS = [("h1", "French curls", 3), ("h2", "Knotless", 8), ("h3", "Barrel twists", 12), ("h5", "Fulani", 17), ("h6", "Nattes design", 21)]
    CW, CH, GX, GY, X0, Y0 = 430, 380, 40, 40, 80, 620
    cell = lambda k: (X0 + (k % 2) * (CW + GX), Y0 + (k // 2) * (CH + GY))
    T = 19.5; D0 = 2.7; STEP = 2.25
    css = """
#root { --bg: #8E0F22; --fg: #fff; background: radial-gradient(130% 90% at 50% 25%, #D21F3C 0%, #A3132A 45%, #6E0A1B 100%); font-family: Outfit; }
.sn { position: absolute; border-radius: 50%; background: #fff; z-index: 5; }
#ttl { position: absolute; left: 0; right: 0; top: 150px; text-align: center; z-index: 10; }
#ttl .k { font: 800 34px Outfit; letter-spacing: .42em; color: #F6D58E; }
#ttl .a { font: 900 128px/0.95 Outfit; letter-spacing: -.03em; margin-top: 18px; text-shadow: 0 10px 40px rgba(0,0,0,.25); }
#ttl .b { font: 400 150px/1 Vibes; color: #F6D58E; margin-top: -10px; }
.cell { position: absolute; width: 430px; height: 380px; perspective: 1400px; z-index: 12; visibility: hidden; }
.cell .in { position: absolute; inset: 0; border-radius: 28px; overflow: hidden; background: #3b0710; box-shadow: inset 0 0 0 6px rgba(246,213,142,.7); }
.cell .in img { width: 100%; height: 100%; object-fit: cover; }
.cell .in .q { position: absolute; inset: 0; display: grid; place-items: center; font: 900 120px Outfit; color: #F6D58E; background: radial-gradient(circle, #1E6B4A, #0f3d29); }
.door { position: absolute; inset: 0; border-radius: 28px; transform-origin: 0% 50%; backface-visibility: hidden; box-shadow: 0 18px 40px rgba(0,0,0,.35); overflow: hidden; }
.door.r { background: #F7EDE0; color: #B3122E; } .door.g { background: #1E6B4A; color: #F6D58E; }
.door:before { content: ""; position: absolute; left: 50%; top: 0; bottom: 0; width: 34px; margin-left: -17px; background: #E8B64C; }
.door:after { content: ""; position: absolute; top: 50%; left: 0; right: 0; height: 34px; margin-top: -17px; background: #E8B64C; }
.door b { position: absolute; z-index: 2; left: 50%; top: 50%; width: 170px; height: 170px; margin: -85px 0 0 -85px; border-radius: 50%; display: grid; place-items: center; font: 900 96px Outfit; background: inherit; box-shadow: 0 0 0 10px #E8B64C; }
.big { position: absolute; inset: 0; z-index: 50; visibility: hidden; }
.big img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.big .lb { position: absolute; left: 0; right: 0; top: 1330px; text-align: center; }
.big .lb span { display: inline-block; padding: 26px 56px; border-radius: 999px; background: #F7EDE0; color: #B3122E; font: 900 78px Outfit; letter-spacing: -.02em; box-shadow: 0 20px 60px rgba(0,0,0,.4); }
.big .lb i { display: block; margin-bottom: 14px; font: 400 92px Vibes; color: #F6D58E; text-shadow: 0 4px 24px rgba(0,0,0,.6); font-style: normal; }
.big:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0) 50%, rgba(0,0,0,.55)); }
.big .lb { z-index: 3; }
#end { position: absolute; inset: 0; z-index: 60; visibility: hidden; background: radial-gradient(130% 90% at 50% 30%, #23805A 0%, #16583D 55%, #0d3825 100%); }
#end .n { position: absolute; left: 0; right: 0; top: 300px; text-align: center; font: 900 250px/1 Outfit; color: #F6D58E; }
#end .n small { display: block; font: 800 38px Outfit; letter-spacing: .4em; color: #fff; margin-top: 10px; }
#end .h { position: absolute; left: 60px; right: 60px; top: 760px; text-align: center; font: 900 96px/1 Outfit; letter-spacing: -.03em; }
#end .h em { display: block; font: 400 118px/1.1 Vibes; color: #F6D58E; font-style: normal; }
#end .c { position: absolute; left: 50%; top: 1180px; transform: translateX(-50%); padding: 34px 70px; border-radius: 999px; background: #D21F3C; color: #fff; font: 900 60px Outfit; white-space: nowrap; box-shadow: 0 20px 50px rgba(0,0,0,.35); }
#end .a { position: absolute; left: 0; right: 0; top: 1390px; text-align: center; font: 700 40px/1.6 Outfit; color: rgba(255,255,255,.9); }
#end .w { display: inline-block; }
"""
    import random; rnd = random.Random(24)
    SN = [(rnd.randint(0, 1080), rnd.randint(-1900, 1900), rnd.choice([8, 10, 12, 16, 20]), rnd.uniform(.35, .9)) for _ in range(46)]
    body = "".join(f'<div class="sn" id="sn{i}" style="left:{x}px;top:-40px;width:{s}px;height:{s}px;opacity:{o:.2f}"></div>' for i, (x, y, s, o) in enumerate(SN))
    body += '<div id="ttl"><div class="k">KADIO COIFFURE</div><div class="a">LE CALENDRIER</div><div class="b">de l\'Avent</div></div>'
    for k in range(6):
        x, y = cell(k)
        inner = f'<img src="photos/noel/{HS[k][0]}.jpg">' if k < 5 else '<div class="q">?</div>'
        num = HS[k][2] if k < 5 else 24
        body += f'<div class="cell" id="c{k}" style="left:{x}px;top:{y}px"><div class="in">{inner}</div><div class="door {"rg"[k % 2 ^ (k // 2) % 2]}" id="d{k}"><b>{num}</b></div></div>'
    for k in range(5):
        body += f'<div class="big" id="g{k}"><img src="photos/noel/{HS[k][0]}.jpg"><div class="lb"><i>Jour {HS[k][2]}</i><span>{e(HS[k][1])}</span></div></div>'
    body += '<div id="end"><div class="n">24<small>DÉCEMBRE</small></div><div class="h"><span class="w">Ta coiffure</span> <span class="w">des fêtes</span><em>t\'attend</em></div><div class="c">Réserve ta place</div><div class="a">Les places partent vite avant Noël<br>514 919-5970 · kadiocoiffure.com<br>615, Antoinette-Robidoux · Longueuil</div></div>'
    rects = [cell(k) for k in range(6)]
    js = "const SN = " + json.dumps(SN) + ", R = " + json.dumps(rects) + ", D0 = " + str(D0) + ", ST = " + str(STEP) + ";\n" + """
SN.forEach(function (s, i) { const sp = 150 + (i % 5) * 45, d = 2000 / sp, ph = ((s[1] + 1900) / 3800) * d, el = "#sn" + i;
  tl.set(el, { y: 2000 * ph / d }, 0); tl.to(el, { y: 2000, duration: d - ph, ease: "none" }, 0);
  for (let t = d - ph; t < T; t += d) tl.fromTo(el, { y: 0 }, { y: 2000, duration: d, ease: "none", immediateRender: false }, t);
  tl.fromTo(el, { x: 0 }, { x: (i % 2 ? 1 : -1) * 60, duration: T, ease: "sine.inOut", immediateRender: false }, 0); });
fin("#ttl .k", .05, .5, { opacity: 0, y: -30 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(0, "whoosh-cine.wav", .3);
fin("#ttl .a", .25, .55, { opacity: 0, scale: 1.4, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(.25, "bass.wav", .35);
fin("#ttl .b", .65, .6, { opacity: 0, y: 40, rotation: -6 }, { opacity: 1, y: 0, rotation: 0, ease: "back.out(2)" }); cue(.65, "sparkle.wav", .35);
for (let k = 0; k < 6; k++) { show("#c" + k, 1.05 + k * .12, null); fin("#c" + k, 1.05 + k * .12, .5, { scale: 0, rotation: k % 2 ? 8 : -8 }, { scale: 1, rotation: 0, ease: "back.out(2.2)" }); cue(1.05 + k * .12, "pop-bubble.wav", .14); }
for (let k = 0; k < 5; k++) {
  const t = D0 + k * ST, x = R[k][0], y = R[k][1], cl = "inset(" + y + "px " + (1080 - x - 430) + "px " + (1920 - y - 380) + "px " + x + "px round 28px)";
  tl.to("#c" + k, { scale: 1.06, duration: .15, yoyo: true, repeat: 1, ease: "sine.inOut" }, t - .3); cue(t - .3, "click.wav", .25);
  fin("#d" + k, t, .55, { rotationY: 0 }, { rotationY: -118, ease: "power3.inOut" }); cue(t, "doorbell.wav", .18); cue(t + .1, "sparkle.wav", .3);
  show("#g" + k, t + .4, t + ST - .05);
  fin("#g" + k, t + .4, .55, { clipPath: cl }, { clipPath: "inset(0px 0px 0px 0px round 0px)", ease: "power4.inOut" }); cue(t + .4, "whoosh-fast.wav", .25);
  fin("#g" + k + " img", t + .4, ST - .4, { scale: 1.15 }, { scale: 1.0, ease: "sine.out" });
  fin("#g" + k + " .lb i", t + .8, .45, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin("#g" + k + " .lb span", t + .9, .45, { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, ease: "back.out(2.4)" }); cue(t + .9, "pop-hard.wav", .2);
  tl.to("#g" + k, { clipPath: cl, duration: .4, ease: "power3.in" }, t + ST - .45); tl.set("#g" + k, { clipPath: "inset(0px 0px 0px 0px round 0px)" }, 0); cue(t + ST - .45, "woosh-air.wav", .18);
}
const T5 = D0 + 5 * ST;
tl.to("#c5", { rotation: 4, duration: .08, yoyo: true, repeat: 5, ease: "sine.inOut" }, T5 - .2); cue(T5 - .2, "vibre.wav", .3);
fin("#d5", T5 + .3, .55, { rotationY: 0 }, { rotationY: -118, ease: "power3.inOut" }); cue(T5 + .3, "doorbell.wav", .2); cue(T5 + .45, "sparkle.wav", .35);
const TE = T5 + 1.2;
show("#end", TE, null); fin("#end", TE, .6, { clipPath: "circle(0% at 72% 85%)" }, { clipPath: "circle(150% at 72% 85%)", ease: "power3.inOut" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .n", TE + .4, .55, { opacity: 0, scale: 1.6, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .4, "bass.wav", .35);
fin("#end .h .w", TE + .9, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .12, ease: "power3.out" }); cue(TE + .9, "whoosh-fast.wav", .2);
fin("#end .h em", TE + 1.3, .55, { opacity: 0, scale: .6, rotation: -6 }, { opacity: 1, scale: 1, rotation: 0, ease: "back.out(2)" }); cue(TE + 1.3, "sparkle.wav", .35);
fin("#end .c", TE + 1.8, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.4)" }); cue(TE + 1.8, "pop-long.wav", .25);
tl.to("#end .c", { scale: 1.06, duration: .5, yoyo: true, repeat: 3, ease: "sine.inOut" }, TE + 2.4);
fin("#end .a", TE + 2.2, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, calendrier de l'Avent", css, body, js, T, ("m916", 0)))
elif F == "kcnoel":
    # KadioCard, édition des fêtes : cadeau qui s'ouvre -> la carte sort -> 3 fonctions (retournements) -> tarifs -> kadiocard.org
    import random; rnd = random.Random(12)
    T = 20.0
    css = """
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-normal.woff2); font-weight: 500; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-italic.woff2); font-weight: 500; font-style: italic; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-700-normal.woff2); font-weight: 700; }
#root { --bg: #6B0F1A; --fg: #fff; background: radial-gradient(130% 90% at 50% 20%, #B02436 0%, #7a1424 50%, #4a0a12 100%); font-family: IS; }
.sn { position: absolute; border-radius: 50%; z-index: 5; }
.k { font: 700 30px IS; letter-spacing: .34em; color: #D6C7B2; }
.lg { font: 600 30px PF; letter-spacing: .08em; } .lg b { color: #9E1B2C; }
#s1 { position: absolute; left: 0; right: 0; top: 230px; text-align: center; z-index: 10; }
#s1 h1 { margin-top: 30px; font: 500 128px/1.02 PF; letter-spacing: -.02em; }
#s1 h1 em { display: block; font: italic 500 128px/1.05 PF; color: #D6C7B2; }
#s1 h1 .w { display: inline-block; }
#gift { position: absolute; left: 340px; top: 1180px; width: 400px; height: 360px; z-index: 14; }
#gift .bx { position: absolute; left: 0; right: 0; bottom: 0; height: 270px; border-radius: 20px; background: linear-gradient(160deg, #F4F1EC, #D6C7B2); box-shadow: 0 40px 90px rgba(0,0,0,.45); }
#gift .bx:before { content: ""; position: absolute; left: 50%; top: 0; bottom: 0; width: 60px; margin-left: -30px; background: #9E1B2C; }
#gift .lid { position: absolute; left: -24px; right: -24px; top: 30px; height: 90px; border-radius: 18px; background: linear-gradient(160deg, #fff, #E5DDD2); box-shadow: 0 14px 30px rgba(0,0,0,.25); z-index: 2; }
#gift .lid:before { content: ""; position: absolute; left: 50%; top: 0; bottom: 0; width: 60px; margin-left: -30px; background: #9E1B2C; }
#gift .lid i { position: absolute; left: 50%; top: -86px; width: 180px; height: 100px; margin-left: -90px; }
#gift .lid i:before, #gift .lid i:after { content: ""; position: absolute; bottom: 0; width: 90px; height: 80px; border: 22px solid #9E1B2C; border-radius: 50% 50% 0 50%; }
#gift .lid i:before { left: 0; transform: rotate(10deg); } #gift .lid i:after { right: 0; border-radius: 50% 50% 50% 0; transform: rotate(-10deg); }
#glow { position: absolute; left: 140px; top: 900px; width: 800px; height: 800px; border-radius: 50%; background: radial-gradient(circle, rgba(255,224,160,.75), rgba(255,200,120,.2) 40%, transparent 70%); z-index: 13; visibility: hidden; }
#cream { position: absolute; inset: 0; background: #F4F1EC; z-index: 8; visibility: hidden; }
#cap { position: absolute; left: 60px; right: 60px; top: 300px; text-align: center; z-index: 20; color: #1A1514; }
.cp { position: absolute; left: 0; right: 0; top: 0; visibility: hidden; }
.cp .k { color: #9E1B2C; } .cp h2 { margin-top: 26px; font: 500 104px/1.05 PF; letter-spacing: -.02em; } .cp h2 em { font-style: italic; color: #9E1B2C; }
#stage { position: absolute; left: 0; right: 0; top: 780px; height: 520px; perspective: 1800px; z-index: 18; }
.fc { position: absolute; left: 160px; top: 0; width: 760px; height: 470px; border-radius: 44px; padding: 44px 48px; overflow: hidden; visibility: hidden; box-shadow: 0 50px 120px rgba(26,21,20,.45); transform-origin: 50% 50%; }
.dk { background: radial-gradient(120% 120% at 100% 0%, #a3202f 0%, #7a1424 40%, #4a0a12 100%); color: #fff; } .dk .lg b { color: #D6C7B2; }
.lt { background: #fff; color: #1A1514; }
.fc .chip { position: absolute; right: 48px; top: 44px; width: 96px; height: 70px; border-radius: 18px; background: linear-gradient(135deg, #f3d07a, #c99a2e); }
.fc .nm { margin-top: 70px; font: 500 70px PF; letter-spacing: -.02em; } .fc .ty { font: 400 32px IS; opacity: .85; } .fc .qt { margin-top: 18px; font: italic 500 32px PF; color: #D6C7B2; }
.fc .shine { position: absolute; inset: -50%; background: linear-gradient(105deg, transparent 40%, rgba(255,255,255,.35) 50%, transparent 60%); }
.qr { position: absolute; right: 48px; bottom: 44px; width: 250px; height: 250px; display: grid; grid-template-columns: repeat(11, 1fr); gap: 3px; padding: 12px; background: #fff; border-radius: 16px; border: 4px solid #1A1514; }
.qr i { background: #1A1514; border-radius: 2px; } .qr i.o { background: transparent; }
.fc .btns { margin-top: 34px; display: flex; flex-direction: column; gap: 16px; width: 380px; }
.fc .btns span { padding: 16px 24px; border-radius: 18px; background: #F4F1EC; font: 700 30px IS; }
.stp { display: grid; grid-template-columns: repeat(4, 104px); gap: 22px 30px; margin-top: 34px; }
.stp i { aspect-ratio: 1; border-radius: 50%; border: 6px dashed rgba(255,255,255,.5); position: relative; }
.stp i b { position: absolute; inset: -6px; border-radius: 50%; background: #D6C7B2; color: #4a0a12; display: grid; place-items: center; font: 700 52px PF; }
.pts { position: absolute; right: 48px; bottom: 50px; text-align: right; font: 600 92px/1 PF; color: #D6C7B2; } .pts small { display: block; font: 700 24px IS; letter-spacing: .2em; color: #fff; opacity: .8; }
.nb { margin-top: 34px; padding: 26px 28px; border-radius: 28px; background: #F4F1EC; font: 700 38px/1.25 IS; }
.nb small { display: block; font: 700 24px IS; color: #645955; margin-bottom: 6px; letter-spacing: .06em; }
.nb2 { opacity: .55; transform: scale(.94); margin-top: 18px; }
.cf { position: absolute; width: 18px; height: 30px; border-radius: 4px; z-index: 30; visibility: hidden; }
#pr { position: absolute; inset: 0; z-index: 40; visibility: hidden; background: radial-gradient(130% 90% at 50% 20%, #B02436 0%, #7a1424 50%, #4a0a12 100%); text-align: center; }
#pr .k { position: absolute; left: 0; right: 0; top: 330px; }
#pr h2 { position: absolute; left: 0; right: 0; top: 400px; font: 500 110px/1.05 PF; } #pr h2 em { font-style: italic; color: #D6C7B2; }
#pr .tl { position: absolute; left: 70px; right: 70px; top: 720px; display: flex; gap: 22px; }
#pr .tl div { flex: 1; padding: 40px 0 34px; border-radius: 32px; background: #F4F1EC; color: #1A1514; }
#pr .tl div.hi { background: #fff; box-shadow: 0 0 0 6px #D6C7B2; }
#pr .tl small { display: block; font: 700 26px IS; letter-spacing: .12em; color: #9E1B2C; }
#pr .tl b { display: block; margin-top: 14px; font: 600 92px/1 PF; } #pr .tl b span { font: 700 26px IS; color: #645955; }
#pr .tl p { margin-top: 18px; font: 700 26px IS; color: #645955; }
#pr .nt { position: absolute; left: 80px; right: 80px; top: 1130px; font: 400 32px/1.5 IS; color: rgba(255,255,255,.85); }
#end { position: absolute; inset: 0; z-index: 50; visibility: hidden; background: #F4F1EC; color: #1A1514; text-align: center; }
#end .lg2 { position: absolute; left: 0; right: 0; top: 420px; font: 600 56px PF; letter-spacing: .1em; } #end .lg2 b { color: #9E1B2C; }
#end h2 { position: absolute; left: 60px; right: 60px; top: 600px; font: 500 116px/1.05 PF; letter-spacing: -.02em; } #end h2 em { display: block; font-style: italic; color: #9E1B2C; }
#end .c { position: absolute; left: 50%; top: 1060px; transform: translateX(-50%); padding: 36px 76px; border-radius: 999px; background: #9E1B2C; color: #fff; font: 700 62px IS; white-space: nowrap; box-shadow: 0 24px 60px rgba(158,27,44,.35); }
#end .f { position: absolute; left: 0; right: 0; top: 1300px; font: italic 500 58px PF; color: #6B0F1A; }
#end .f small { display: block; margin-top: 16px; font: 700 28px IS; letter-spacing: .3em; color: #645955; font-style: normal; }
"""
    SN = [(rnd.randint(0, 1080), rnd.randint(-1900, 1900), rnd.choice([6, 8, 10, 14]), rnd.uniform(.3, .8), rnd.choice(["#fff", "#D6C7B2", "#f3d07a"])) for _ in range(40)]
    body = "".join(f'<div class="sn" id="sn{i}" style="left:{x}px;top:-40px;width:{s}px;height:{s}px;opacity:{o:.2f};background:{c}"></div>' for i, (x, y, s, o, c) in enumerate(SN))
    W = lambda s: " ".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    body += f'<div id="s1"><div class="k">KADIO CARD · ÉDITION DES FÊTES</div><h1>{W("Le cadeau")}<em>qui travaille</em>{W("toute l’année.")}</h1></div>'
    body += '<div id="glow"></div><div id="gift"><div class="bx"></div><div class="lid"><i></i></div></div><div id="cream"></div>'
    caps = [("CARTE D'AFFAIRES", "Un scan,<br><em>et tu es dans leur téléphone.</em>"), ("FIDÉLITÉ &amp; POINTS", "Tes clients<br><em>reviennent.</em>"), ("RAPPELS AUTOMATIQUES", "Sans que<br><em>tu relances.</em>")]
    body += '<div id="cap">' + "".join(f'<div class="cp" id="cp{i}"><div class="k">{a}</div><h2>{b}</h2></div>' for i, (a, b) in enumerate(caps)) + '</div>'
    qr = "".join('<i class="o"></i>' if rnd.random() < .45 and not ((r < 3 or r > 7) and (c < 3 or c > 7)) else "<i></i>" for r in range(11) for c in range(11))
    body += '<div id="stage">'
    body += '<div class="fc dk" id="f0"><div class="lg">KADIO <b>CARD</b></div><div class="chip"></div><div class="nm">Ton entreprise</div><div class="ty">Ta carte, ton lien, ton QR</div><div class="qt">« La carte qui ne se perd jamais. »</div><div class="shine"></div></div>'
    body += f'<div class="fc lt" id="f1"><div class="lg">KADIO <b>CARD</b></div><div class="btns"><span>📞 Appeler</span><span>👤 Ajouter aux contacts</span><span>📍 Itinéraire</span></div><div class="qr">{qr}</div></div>'
    body += '<div class="fc dk" id="f2"><div class="lg">CARTE DE <b>FIDÉLITÉ</b></div><div class="stp">' + "".join(f'<i>{"<b>✓</b>" if j < 7 else ""}</i>' for j in range(8)) + '</div><div class="pts">1 250<small>POINTS</small></div></div>'
    body += '<div class="fc lt" id="f3"><div class="lg">KADIO <b>CARD</b> · RAPPELS</div><div class="nb"><small>TON SALON · maintenant</small>Les fêtes approchent ✨ Ta place t’attend !</div><div class="nb nb2"><small>TON SALON · il y a 3 sem.</small>Ça fait 3 semaines, on te garde une place ?</div></div>'
    body += '</div>'
    CF = [(rnd.randint(140, 940), rnd.choice(["#9E1B2C", "#D6C7B2", "#f3d07a", "#fff"]), rnd.uniform(-700, 700), rnd.uniform(-1100, -500), rnd.uniform(-540, 540)) for _ in range(34)]
    body += "".join(f'<div class="cf" id="cf{i}" style="left:{x}px;top:1100px;background:{c}"></div>' for i, (x, c, dx, dy, r) in enumerate(CF))
    body += ('<div id="pr"><div class="k">TARIFS · EN DOLLARS CANADIENS</div><h2>Offre-toi <em>la tienne.</em></h2><div class="tl">'
             '<div><small>ESSENTIELLE</small><b>15 $<span>/mois</span></b><p>1<sup>er</sup> mois 94 $</p></div>'
             '<div class="hi"><small>PRO</small><b>39 $<span>/mois</span></b><p>1<sup>er</sup> mois 268 $</p></div>'
             '<div><small>PREMIUM</small><b>79 $<span>/mois</span></b><p>1<sup>er</sup> mois 458 $</p></div></div>'
             '<div class="nt">1<sup>er</sup> mois clé en main : conception, cartes, QR, mise en service, formation<br>Taxes en sus · sans engagement</div></div>')
    body += '<div id="end"><div class="lg2">KADIO <b>CARD</b></div><h2>Commence 2027<em>avec ta carte.</em></h2><div class="c">kadiocard.org</div><div class="f">Joyeuses fêtes, entrepreneurs ✨<small>CARTE D’AFFAIRES · FIDÉLITÉ · RAPPELS</small></div></div>'
    js = "const SN = " + json.dumps(SN) + ", CF = " + json.dumps(CF) + ";\n" + """
SN.forEach(function (s, i) { const sp = 140 + (i % 5) * 40, d = 2000 / sp, ph = ((s[1] + 1900) / 3800) * d, el = "#sn" + i;
  tl.set(el, { y: 2000 * ph / d }, 0); tl.to(el, { y: 2000, duration: d - ph, ease: "none" }, 0);
  for (let t = d - ph; t < T; t += d) tl.fromTo(el, { y: 0 }, { y: 2000, duration: d, ease: "none", immediateRender: false }, t); });
// 1. titre + cadeau
show("#s1", 0, 4.0); fin("#s1 .k", .05, .5, { opacity: 0, y: -24 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(0, "whoosh-cine.wav", .3);
fin("#s1 h1 .w", .3, .5, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .1, ease: "power3.out" }); cue(.3, "whoosh-fast.wav", .2);
fin("#s1 h1 em", .8, .6, { opacity: 0, scale: .7, filter: "blur(10px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "back.out(1.8)" }); cue(.8, "sparkle.wav", .35);
tl.to("#s1", { opacity: 0, y: -60, duration: .4, ease: "power2.in" }, 3.6); tl.set("#s1", { opacity: 1, y: 0 }, 0);
show("#gift", .5, 4.2); fin("#gift", .5, .6, { y: 500, rotation: -8 }, { y: 0, rotation: 0, ease: "back.out(1.6)" }); cue(.5, "woosh-air.wav", .25);
[1.6, 2.2, 2.7].forEach(function (t, j) { tl.to("#gift", { rotation: j % 2 ? 5 : -5, y: -18, duration: .09, yoyo: true, repeat: 3, ease: "sine.inOut" }, t); cue(t, "pop-bubble.wav", .18); });
tl.to("#gift .lid", { y: -900, x: 260, rotation: 50, duration: .7, ease: "power2.in" }, 3.2); tl.set("#gift .lid", { y: 0, x: 0, rotation: 0 }, 0); cue(3.2, "pop-long.wav", .3);
show("#glow", 3.2, 4.4); fin("#glow", 3.2, .5, { opacity: 0, scale: .4 }, { opacity: 1, scale: 1.2, ease: "power2.out" }); cue(3.25, "sparkle.wav", .4);
tl.to("#gift .bx", { y: 600, opacity: 0, duration: .6, ease: "power2.in" }, 3.6); tl.set("#gift .bx", { y: 0, opacity: 1 }, 0);
// 2. la carte sort du cadeau
show("#f0", 3.3, 6.0); fin("#f0", 3.3, .9, { y: 480, scale: .35, rotation: -14 }, { y: 0, scale: 1, rotation: 0, ease: "back.out(1.4)" }); cue(3.3, "whoosh-cine.wav", .3);
CF.forEach(function (c, i) { show("#cf" + i, 3.35, 5.6); fin("#cf" + i, 3.35, 2.1, { x: 0, y: 0, rotation: 0, opacity: 1 }, { x: c[2], y: c[3] + 900, rotation: c[4], opacity: 0, ease: "power1.out" }); });
fin("#f0 .shine", 4.3, .9, { x: -700 }, { x: 700, ease: "power2.inOut" });
show("#cream", 5.2, 13.0); fin("#cream", 5.2, .6, { clipPath: "circle(0% at 50% 50%)" }, { clipPath: "circle(120% at 50% 50%)", ease: "power3.inOut" }); cue(5.2, "whoosh-fast.wav", .25);
// 3. retournements : f0 -> f1 -> f2 -> f3
const FL = [[5.8, 0, 1, 0], [8.2, 1, 2, 1], [10.6, 2, 3, 2]];
FL.forEach(function (f) { const t = f[0];
  tl.to("#f" + f[1], { rotationY: 90, duration: .28, ease: "power2.in" }, t); tl.set("#f" + f[1], { rotationY: 0 }, 0); tl.set("#f" + f[1], { autoAlpha: 0 }, t + .28);
  show("#f" + f[2], t + .28, f[2] === 3 ? 13.0 : t + 2.4 + .28); fin("#f" + f[2], t + .28, .4, { rotationY: -90 }, { rotationY: 0, ease: "back.out(1.6)" }); cue(t, "swoosh-wind.wav", .25); cue(t + .45, "click.wav", .25);
  show("#cp" + f[3], t + .2, f[3] === 2 ? 13.0 : t + 2.4); fin("#cp" + f[3] + " .k", t + .2, .4, { opacity: 0, y: -20 }, { opacity: 1, y: 0 });
  fin("#cp" + f[3] + " h2", t + .3, .55, { opacity: 0, y: 50 }, { opacity: 1, y: 0, ease: "power3.out" }); });
fin("#f1 .qr i", 6.2, .6, { scale: 0 }, { scale: 1, stagger: { each: .003, from: "random" }, ease: "back.out(2)" });
fin("#f2 .stp i b", 8.6, .3, { scale: 0 }, { scale: 1, stagger: .11, ease: "back.out(3)" }); [0, 1, 2, 3, 4, 5, 6].forEach(function (j) { cue(8.6 + j * .11, "pop-bubble.wav", .12); });
fin("#f2 .pts", 9.5, .5, { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(9.5, "notif-positive.wav", .3);
fin("#f3 .nb2", 11.0, .4, { opacity: 0, y: 30 }, { opacity: .55, y: 0 }); fin("#f3 .nb:not(.nb2)", 11.4, .5, { opacity: 0, y: -60, scale: .9 }, { opacity: 1, y: 0, scale: 1, ease: "back.out(2)" }); cue(11.4, "notif-positive.wav", .35); cue(11.4, "vibre.wav", .25);
// 4. tarifs
show("#pr", 13.0, null); fin("#pr", 13.0, .55, { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", ease: "power4.inOut" }); cue(13.0, "whoosh-cine.wav", .3);
fin("#pr .k", 13.4, .4, { opacity: 0 }, { opacity: 1 }); fin("#pr h2", 13.45, .55, { opacity: 0, y: 50 }, { opacity: 1, y: 0, ease: "power3.out" });
fin("#pr .tl div", 13.9, .45, { opacity: 0, y: 80, scale: .9 }, { opacity: 1, y: 0, scale: 1, stagger: .15, ease: "back.out(2)" }); [0, 1, 2].forEach(function (j) { cue(13.9 + j * .15, "pop-hard.wav", .18); });
tl.to("#pr .tl .hi", { scale: 1.05, duration: .4, yoyo: true, repeat: 1, ease: "sine.inOut" }, 14.8);
fin("#pr .nt", 14.5, .5, { opacity: 0 }, { opacity: 1 });
// 5. fin
show("#end", 16.4, null); fin("#end", 16.4, .55, { clipPath: "circle(0% at 50% 60%)" }, { clipPath: "circle(130% at 50% 60%)", ease: "power3.inOut" }); cue(16.4, "whoosh-fast.wav", .25);
fin("#end .lg2", 16.8, .45, { opacity: 0, letterSpacing: ".4em" }, { opacity: 1, letterSpacing: ".1em", ease: "power3.out" });
fin("#end h2", 17.0, .55, { opacity: 0, y: 50 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(17.0, "bass.wav", .3);
fin("#end .c", 17.6, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.4)" }); cue(17.6, "pop-long.wav", .25);
tl.to("#end .c", { scale: 1.05, duration: .45, yoyo: true, repeat: 2, ease: "sine.inOut" }, 18.2);
fin("#end .f", 18.0, .5, { opacity: 0, y: 30 }, { opacity: 1, y: 0 }); cue(18.0, "sparkle.wav", .3);
"""
    open(os.path.join(D, "index.html"), "w").write(page("KadioCard, édition des fêtes", css, body, js, T, ("m866", 0)))
elif F == "argile":
    # Soin à l'argile jaune : rush du salon + présentateur KADIO 20H en incrustation (lèvres synchronisées sur notre voix off) + sous-titres
    import subprocess, re
    AD = os.path.join(R, "..", "argile")
    shutil.copy(os.path.join(R, "rushs", "argile2.mp4"), os.path.join(D, "rush.mp4"))
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    VD = round(probe(os.path.join(D, "rush.mp4")) - .05, 2)
    TXT = [t.replace("Kadyo", "Kadio") for t in json.load(open(os.path.join(AD, "lignes2.json")))]; K = [f"c{i}" for i in range(len(TXT))]
    # rush : plaques 0–10,2 · préparation 10,2–15,5 · application 15,5–31,9 · résultat 31,9–53,6 · profil 53,6–57,9
    ST = [.5, 8.8, 15.8, 0, 0, 32.2, 45.5]
    vo, t, LINES = [], 0, []
    for i, k in enumerate(K):
        w = os.path.join(AD, "vo2", "final", k + ".wav"); shutil.copy(w, os.path.join(D, k + ".wav")); d = probe(w)
        t0 = round(max(ST[i], t + .35), 2); vo.append(dict(file=k + ".wav", t=t0)); LINES.append((t0, d)); t = t0 + d
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    AE = round(t + .6, 2); TE = VD; T = round(max(TE + 3.8, AE + 1.0), 2)
    # clips du présentateur : chacun tient sa dernière image jusqu'au clip suivant (pas de trou à l'écran)
    CL = []
    for i, k in enumerate(K):
        src = os.path.join(AD, "vid2", k + ".mp4"); cd = probe(src) - .05
        nxt = LINES[i + 1][0] if i + 1 < len(K) else AE; dur = round(nxt - LINES[i][0], 2); pad = max(0, dur - cd + .1)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", f"tpad=stop_mode=clone:stop_duration={pad:.2f},chromakey=0x00FF00:0.16:0.06,despill=type=green,format=yuva420p", "-t", f"{dur:.2f}", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "3M", "-auto-alt-ref", "0", os.path.join(D, k + ".webm")], check=True)
        CL.append((LINES[i][0], dur))
    # sous-titres : morceaux de ≤ 6 mots, coupés à la ponctuation, temps au prorata des lettres (la parole commence ~0,4 s après le début du clip)
    SUB = []
    for (t0, d), s in zip(LINES, TXT):
        parts = [p.strip() for p in re.split(r"(?<=[,.?:!])\s+", s) if p.strip()]
        ch = []
        for p in parts:
            w = p.split()
            while len(w) > 6: n = (len(w) + 1) // 2 if len(w) <= 12 else 6; ch.append(" ".join(w[:n])); w = w[n:]
            ch.append(" ".join(w))
        tot = sum(len(c) for c in ch); a0 = t0 + .05; dd0 = d - .1
        for c in ch: dd = dd0 * len(c) / tot; SUB.append((round(a0, 2), round(a0 + dd, 2), c)); a0 += dd
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { --bg: #000; --fg: #fff; --o: #f2c230; background: #000; color: #fff; font-family: ID; }
#vw { position: absolute; inset: 0; overflow: hidden; }
#vw .v { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
#vw:after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.35), rgba(0,0,0,0) 22%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55)); }
#ttl { position: absolute; left: 50px; right: 50px; top: 200px; text-align: center; z-index: 20; visibility: hidden; }
#ttl .S { font: 700 50px ID; text-shadow: 0 4px 24px rgba(0,0,0,.7); }
#ttl .I { font: italic 700 132px/1 SR; color: var(--o); text-shadow: 0 6px 30px rgba(0,0,0,.6); }
#ttl .w { display: inline-block; margin: 0 .12em; }
.sb { position: absolute; left: 36px; width: 520px; bottom: 300px; text-align: center; z-index: 30; visibility: hidden; }
.sb span { display: inline-block; padding: 16px 26px; border-radius: 24px; background: rgba(0,0,0,.62); border: 3px solid var(--o); font: 900 48px/1.15 ID; letter-spacing: -.01em; }
#clean { position: absolute; left: 50px; top: 190px; z-index: 25; visibility: hidden; padding: 26px 34px; border-radius: 28px; background: rgba(0,0,0,.62); border: 3px solid var(--o); font: 900 50px/1.5 ID; }
#clean b { color: var(--o); }
#tag { position: absolute; right: 60px; bottom: 790px; z-index: 41; padding: 10px 22px; border-radius: 12px; background: #e5483b; color: #fff; font: 900 30px ID; letter-spacing: .12em; visibility: hidden; }
#tag i { display: inline-block; width: 14px; height: 14px; border-radius: 50%; background: #fff; margin-right: 10px; vertical-align: 2px; }
#anc { position: absolute; right: 0; bottom: 0; width: 520px; height: 790px; overflow: hidden; z-index: 40; }
#anc video { position: absolute; left: 0; top: -40px; width: 520px; }
#anc:before { content: ""; position: absolute; left: 30px; right: 30px; bottom: 40px; height: 520px; border-radius: 50%; background: radial-gradient(closest-side, rgba(242,194,48,.35), rgba(242,194,48,0)); }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 35; background: radial-gradient(120% 90% at 30% 20%, #3a2a08 0%, #1a1305 60%, #0b0803 100%); }
#end .k { position: absolute; left: 0; right: 0; top: 260px; text-align: center; font: 900 140px/0.95 ID; letter-spacing: -.05em; }
#end .k em { display: block; font: italic 700 140px SR; color: var(--o); }
#end .pr { position: absolute; left: 90px; right: 90px; top: 660px; display: flex; gap: 24px; }
#end .pr div { flex: 1; padding: 30px 0; border-radius: 28px; background: #fff; color: #000; text-align: center; font: 900 56px/1.1 ID; }
#end .pr small { display: block; font: 700 28px ID; color: #555; }
#end .a { position: absolute; left: 0; right: 0; top: 900px; text-align: center; font: 700 38px/1.55 ID; color: rgba(255,255,255,.85); }
#end .c { position: absolute; left: 50%; transform: translateX(-50%); top: 1050px; padding: 28px 56px; border-radius: 999px; background: var(--o); color: #000; font: 900 48px ID; white-space: nowrap; }
"""
    Wd = lambda s: "".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    body = f'<div id="vw"><video id="rush" class="v clip" src="rush.mp4" muted playsinline data-start="0" data-duration="{VD}" data-track-index="0"></video></div>'
    body += '<div id="clean"><b>✓</b> Racine propre<br><b>✓</b> Plaques décollées<br><b>✓</b> Cuir chevelu apaisé</div>'
    body += f'<div id="ttl"><div class="S">{Wd("Plaques, pellicules ?")}</div><div class="I">{Wd("l’argile jaune")}</div></div>'
    body += "".join(f'<div class="sb" id="u{i}"><span>{e(c)}</span></div>' for i, (a, b, c) in enumerate(SUB))
    body += '<div id="end"><div class="k">Soin<em>argile jaune.</em></div><div class="pr"><div>Sur<small>rendez-vous</small></div><div>Kadio<small>Coiffure</small></div></div><div class="a">615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div><div class="c">Réserve ton soin</div></div>'
    body += '<div id="tag"><i></i>KADIO 20H · EN DIRECT</div><div id="anc">' + "".join(f'<video id="v{k}" src="{k}.webm" muted playsinline data-start="{CL[i][0]}" data-duration="{CL[i][1]}" data-track-index="{2 + i % 2}"></video>' for i, k in enumerate(K)) + '</div>'
    S_ = [[l[0], l[1]] for l in LINES]
    js = "const SUB = " + json.dumps(SUB) + ", S = " + json.dumps(S_) + ", TE = " + str(TE) + ", VD = " + str(VD) + ", AE = " + str(AE) + ";\n" + """
const Z = [[0, 1.12, 1.0, 10.2], [10.2, 1.0, 1.08, 5.3], [15.5, 1.06, 1.0, 16.4], [31.9, 1.0, 1.1, 21.7], [53.6, 1.06, 1.0, 4.3]];
Z.forEach(function (z) { tl.fromTo("#vw", { scale: z[1] }, { scale: z[2], duration: z[3], ease: "sine.inOut", immediateRender: false }, z[0]); }); tl.set("#vw", { scale: Z[0][1] }, 0);
fin("#anc", .3, .5, { x: 520 }, { x: 0, ease: "power3.out" }); tl.to("#anc", { opacity: 0, duration: .3 }, AE - .3); tl.set("#anc", { opacity: 1 }, 0); cue(.3, "whoosh-fast.wav", .2);
[10.2, 15.5, 31.9, 53.6].forEach(function (t) { cue(t, "whoosh-fast.wav", .14); });
show("#ttl", .2, 4.6); fin("#ttl .S .w", .25, .3, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .08, ease: "power3.out" }); cue(.2, "whoosh-cine.wav", .25);
fin("#ttl .I .w", .7, .45, { opacity: 0, scale: 1.4, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", stagger: .1, ease: "power3.out" }); cue(.7, "bass.wav", .3);
tl.to("#ttl", { opacity: 0, y: -30, duration: .3 }, 4.3);
show("#clean", 46.5, 53.4); fin("#clean", 46.5, .5, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, ease: "back.out(2.4)" }); cue(46.5, "pop-bubble.wav", .2); tl.to("#clean", { opacity: 0, duration: .3 }, 53.1); tl.set("#ttl", { opacity: 1, y: 0 }, 0);
SUB.forEach(function (s, i) { show("#u" + i, s[0], s[1]); fin("#u" + i + " span", s[0], .18, { scale: .85, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2.5)" }); });
show("#tag", .9, AE); fin("#tag", .9, .35, { scale: 0 }, { scale: 1, ease: "back.out(2.5)" }); tl.to("#tag i", { opacity: .2, duration: .5, yoyo: true, repeat: Math.floor(T / 1) }, 1.3);
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .28);
fin("#end .k", TE + .3, .5, { opacity: 0, scale: 1.2, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .3, "bass.wav", .3);
fin("#end .pr div", TE + .8, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .15, ease: "back.out(2)" }); cue(TE + .8, "pop-bubble.wav", .2);
fin("#end .a", TE + 1.3, .5, { opacity: 0 }, { opacity: 1 }); fin("#end .c", TE + 1.6, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, soin argile jaune", css, body, js, T, ("m324", 0)))
elif F.startswith("kcv_"):
    # KadioCard — 5 formats « vidéo virale produit » (rush, unboxing, géant, satisfying, POV) : clips IA + texte d'accroche + carte de fin
    import subprocess
    KV = os.path.join(R, "..", "kcviral", "vid"); FM = F[4:]
    CFG = {
     "rush": dict(c=[("rush", 0, 5)], mus=("m1000", 0), tx=[(.3, 2.5, "Tout le monde", "la veut."), (2.6, 5, "Ta carte d'affaires,", "version numérique.")]),
     "unboxing": dict(c=[("unboxing", 0, 5), ("unboxing2", 0, 4.6)], mus=("m134", 0), tx=[(.3, 4.8, "Ce soir, on dévoile…", "la carte."), (5.0, 9.6, "La carte d'affaires", "qui ne se perd jamais.")]),
     "geant": dict(c=[("geant", 0, 6)], mus=("m169", 0), tx=[(.3, 3.0, "Ta carte d'affaires", "en géant."), (3.1, 6, "Impossible", "de la rater.")]),
     "satisfying": dict(c=[("satisfying", 0, 4.3)], mus=("m130", 0), tx=[(.3, 2.2, "Un geste.", "Zéro papier."), (2.3, 4.3, "Ta carte,", "dans leur téléphone.")]),
     "pov": dict(c=[("pov1", 0, 5), ("pov2", 0, 5)], mus=("m1001", 0), tx=[(.3, 4.9, "POV :", "ta carte travaille 24h/24."), (5.0, 10, "Même quand", "tu te reposes.")],
                 chips=[(1.4, 4.9, "9 h", "Une cliente ajoute ta carte à son téléphone"), (6.2, 10, "21 h", "Rappel envoyé automatiquement")]),
    }[FM]
    vo, t, CL = [], 0.0, []
    for i, (k, a, d) in enumerate(CFG["c"]):
        src = os.path.join(KV, k + ".mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(d), "-i", src, "-an", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,cas=0.35,fps=30" + (",tpad=stop_mode=clone:stop_duration=0.7" if i == len(CFG["c"]) - 1 else ""), "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", os.path.join(D, f"c{i}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(d), "-i", src, "-vn", "-ac", "1", "-ar", "48000", "-af", f"volume=-9dB,afade=t=in:d=0.1,afade=t=out:st={d - .3:.2f}:d=0.3", os.path.join(D, f"c{i}.wav")], check=True)
        vo.append(dict(file=f"c{i}.wav", t=round(t, 2))); CL.append((round(t, 2), d)); t += d
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    TE = round(t, 2); T = round(TE + 3.4, 2)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; }
.v { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
#shade { position: absolute; inset: 0; z-index: 5; background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,0) 30%, rgba(0,0,0,0) 70%, rgba(0,0,0,.35)); }
.tx { position: absolute; left: 60px; right: 60px; top: 230px; text-align: center; z-index: 20; visibility: hidden; }
.tx .a { font: 900 62px/1.05 ID; letter-spacing: -.02em; text-shadow: 0 4px 28px rgba(0,0,0,.7); }
.tx .b { font: italic 700 86px/1.02 SR; color: #f3d9a4; text-shadow: 0 6px 34px rgba(0,0,0,.7); }
.tx .w { display: inline-block; margin: 0 .12em; }
.chip { position: absolute; left: 70px; right: 70px; top: 1340px; z-index: 22; visibility: hidden; display: flex; gap: 22px; align-items: center; padding: 26px 30px; border-radius: 34px; background: rgba(255,255,255,.93); color: #2a0a10; box-shadow: 0 20px 60px rgba(0,0,0,.35); }
.chip b { flex: none; padding: 14px 20px; border-radius: 20px; background: #7a0f1f; color: #fff; font: 900 40px ID; }
.chip span { font: 700 40px/1.2 ID; }
#tag { position: absolute; left: 50%; top: 110px; transform: translateX(-50%); z-index: 21; font: 700 30px ID; letter-spacing: .32em; color: rgba(255,255,255,.9); text-shadow: 0 2px 14px rgba(0,0,0,.6); white-space: nowrap; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120% 90% at 25% 15%, #8e1a2a 0%, #5a0d18 50%, #24050a 100%); }
#end .lg { position: absolute; left: 0; right: 0; top: 520px; text-align: center; font: 900 46px ID; letter-spacing: .34em; }
#end .k { position: absolute; left: 70px; right: 70px; top: 610px; text-align: center; font: italic 700 120px/1.02 SR; color: #f3d9a4; }
#end .pl { position: absolute; left: 0; right: 0; top: 1060px; text-align: center; font: 700 42px ID; color: rgba(255,255,255,.9); }
#end .c { position: absolute; left: 50%; top: 1180px; transform: translateX(-50%); padding: 32px 70px; border-radius: 999px; background: #fff; color: #5a0d18; font: 900 64px ID; letter-spacing: -.02em; white-space: nowrap; }
"""
    Wd = lambda s_: "".join(f'<span class="w">{e(x)}</span>' for x in s_.split())
    body = "".join(f'<video id="vc{i}" class="v clip" src="c{i}.mp4" muted playsinline data-start="{a}" data-duration="{round(d + (.6 if i == len(CL) - 1 else 0), 2)}" data-track-index="{i % 2}"></video>' for i, (a, d) in enumerate(CL))
    body += '<div id="shade"></div><div id="tag">KADIO CARD</div>'
    body += "".join(f'<div class="tx" id="t{i}"><div class="a">{Wd(a_)}</div><div class="b">{Wd(b_)}</div></div>' for i, (_, _, a_, b_) in enumerate(CFG["tx"]))
    body += "".join(f'<div class="chip" id="p{i}"><b>{e(h)}</b><span>{e(x)}</span></div>' for i, (_, _, h, x) in enumerate(CFG.get("chips", [])))
    body += '<div id="end"><div class="lg">KADIO CARD</div><div class="k">La carte d’affaires qui ne se perd jamais.</div><div class="pl">Rappels · Fidélité · Stats</div><div class="c">kadiocard.org</div></div>'
    js = "const TX = " + json.dumps([[a, b] for a, b, _, _ in CFG["tx"]]) + ", CH = " + json.dumps([[a, b] for a, b, _, _ in CFG.get("chips", [])]) + ", CL = " + json.dumps(CL) + ", TE = " + str(TE) + ";\n" + """
CL.forEach(function (c, i) { if (i) cue(c[0] - .05, "whoosh-fast.wav", .16); });
TX.forEach(function (x, i) { const p = "#t" + i; show(p, x[0], x[1]);
  fin(p + " .a .w", x[0], .3, { opacity: 0, y: 24 }, { opacity: 1, y: 0, stagger: .06, ease: "power3.out" });
  fin(p + " .b .w", x[0] + .35, .45, { opacity: 0, scale: 1.35, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", stagger: .08, ease: "power3.out" });
  cue(x[0] + .35, i ? "pop-bubble.wav" : "bass.wav", .22); });
CH.forEach(function (x, i) { const p = "#p" + i; show(p, x[0], x[1]); fin(p, x[0], .45, { opacity: 0, y: 60, scale: .9 }, { opacity: 1, y: 0, scale: 1, ease: "back.out(2)" }); cue(x[0], "notif-positive.wav", .3); });
fin("#tag", .1, .5, { opacity: 0 }, { opacity: 1 });
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .28);
fin("#end .lg", TE + .3, .4, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#end .k", TE + .45, .55, { opacity: 0, scale: 1.15, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .45, "bass.wav", .3);
fin("#end .pl", TE + 1.0, .4, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
fin("#end .c", TE + 1.3, .5, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, ease: "back.out(2.2)" }); cue(TE + 1.3, "pop-bubble.wav", .25);
"""
    open(os.path.join(D, "index.html"), "w").write(page("KadioCard, " + FM, css, body, js, T, CFG["mus"]))
elif F == "repousse":
    # Kadio Coiffure — repousses de petites locs, version épurée : les coiffures en grand, un seul titre, une carte de fin ; musique + bruitages, sans voix
    import subprocess
    LR = os.path.join(R, "..", "locs_repousse")
    PL = [("img", "s_nuque.jpg", 3.0), ("vid", "rush_dessus.mp4", 0.0, 3.2), ("img", "s_peigne.jpg", 2.8), ("vid", "rush_dessus.mp4", 5.5, 3.5), ("img", "s_miroir.jpg", 2.6), ("vid", "rush_profil.mp4", 0.0, 4.1)]
    # vue du dessus : image entière (moins d'agrandissement = plus net), haut flouté pour masquer les personnes au fond ; profil : recadré sans le visage, tiré de la 4K
    VF = {"rush_dessus.mp4": "split[a][b];[b]boxblur=26:3,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*clip((340-Y)/110,0,1)'[t];[a][t]overlay=0:0,format=yuv420p,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8:5:5:0",
          "rush_profil.mp4": "crop=1603:2850:557:709,scale=1080:1920:flags=lanczos,unsharp=3:3:0.4"}
    SC_, t = [], 0.0
    for i, it in enumerate(PL):
        if it[0] == "img":
            shutil.copy(os.path.join(LR, it[1]), os.path.join(D, f"p{i}.jpg")); d = it[2]
        else:
            d = it[3]; last = i == len(PL) - 1
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(it[2]), "-t", str(d), "-i", os.path.join(LR, it[1]), "-an", "-filter_complex", VF[it[1]] + ",eq=contrast=1.06:saturation=1.1,fps=30" + (",tpad=stop_mode=clone:stop_duration=0.8" if last else ""), "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", os.path.join(D, f"c{i}.mp4")], check=True)
        SC_.append((it[0], round(t, 2), d)); t += d
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    TE = round(t, 2); T = round(TE + 3.4, 2)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; --or: #f2c46b; }
.v, .ph { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.ph { visibility: hidden; transform-origin: 50% 45%; }
#shade { position: absolute; left: 0; right: 0; top: 0; height: 760px; z-index: 5; visibility: hidden; background: linear-gradient(180deg, rgba(0,0,0,.6), rgba(0,0,0,0)); }
#ti { position: absolute; left: 50px; right: 50px; top: 230px; text-align: center; z-index: 20; visibility: hidden; }
#ti .a { font: 900 34px ID; letter-spacing: .34em; color: rgba(255,255,255,.92); }
#ti .b { margin-top: 18px; font: italic 700 116px/1.02 SR; color: var(--or); text-shadow: 0 6px 34px rgba(0,0,0,.6); }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120% 90% at 25% 15%, #3a2a14 0%, #1a1208 55%, #0a0704 100%); }
#end .lg { position: absolute; left: 0; right: 0; top: 620px; text-align: center; font: 900 50px ID; letter-spacing: .34em; }
#end .k { position: absolute; left: 60px; right: 60px; top: 720px; text-align: center; font: italic 700 112px/1.02 SR; color: var(--or); }
#end .c { position: absolute; left: 50%; top: 1060px; transform: translateX(-50%); padding: 30px 64px; border-radius: 999px; background: var(--or); color: #1d1208; font: 900 60px ID; white-space: nowrap; }
"""
    body = ""
    for i, (k, a, d) in enumerate(SC_):
        if k == "img": body += f'<img id="m{i}" class="ph" src="p{i}.jpg">'
        else: body += f'<video id="m{i}" class="v clip" src="c{i}.mp4" muted playsinline data-start="{a}" data-duration="{round(d + (.8 if i == len(SC_) - 1 else 0), 2)}" data-track-index="{i % 2}"></video>'
    body += '<div id="shade"></div><div id="ti"><div class="a">KADIO COIFFURE</div><div class="b">Repousses de petites locs</div></div>'
    body += '<div id="end"><div class="lg">KADIO COIFFURE</div><div class="k">Sur rendez-vous</div><div class="c">514 919-5970</div></div>'
    js = "const SC = " + json.dumps(SC_) + ", TE = " + str(TE) + ";\n" + """
SC.forEach(function (s, i) { const a = s[1], b = s[1] + s[2];
  if (s[0] === "img") { show("#m" + i, a, b + .05); fin("#m" + i, a, s[2] + .05, { scale: 1.07 }, { scale: 1.0, ease: "none" }); }
  if (i) cue(a - .05, "whoosh-fast.wav", .14);
});
show("#shade", 0, 2.9); show("#ti", .2, 2.9);
fin("#ti .a", .2, .5, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#ti .b", .45, .6, { opacity: 0, scale: 1.12, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(.45, "bass.wav", .26);
show("#end", TE, null); fin("#end", TE, .5, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(TE, "whoosh-cine.wav", .24);
fin("#end .lg", TE + .3, .45, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#end .k", TE + .5, .55, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(TE + .5, "bass.wav", .26);
fin("#end .c", TE + 1.0, .5, { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(TE + 1.0, "pop-bubble.wav", .22);
"""
    open(os.path.join(D, "index.html"), "w").write(page("Repousses de petites locs", css, body, js, T, ("m169", 0)))
elif F == "braids":
    # Kadio Coiffure — boho braids : le travail en grand (fond flouté à la main sur les personnes), un seul titre, une carte de fin ; musique + bruitages, sans voix
    import subprocess
    LR = os.path.join(R, "..", "braids")
    PL = [("vid", "net_b.mp4", 0.0, 9.5), ("vid", "net_a.mp4", 0.0, 11.2)]
    VF = {k: "scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0" for k in ("net_a.mp4", "net_b.mp4")}
    SC_, t = [], 0.0
    for i, it in enumerate(PL):
        if it[0] == "img":
            shutil.copy(os.path.join(LR, it[1]), os.path.join(D, f"p{i}.jpg")); d = it[2]
        else:
            d = it[3]; last = i == len(PL) - 1
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(it[2]), "-t", str(d), "-i", os.path.join(LR, it[1]), "-an", "-filter_complex", VF[it[1]] + ",eq=contrast=1.06:saturation=1.1,fps=30" + (",tpad=stop_mode=clone:stop_duration=0.8" if last else ""), "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", os.path.join(D, f"c{i}.mp4")], check=True)
        SC_.append((it[0], round(t, 2), d)); t += d
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    TE = round(t, 2); T = round(TE + 3.4, 2)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; --or: #f2c46b; }
.v, .ph { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.ph { visibility: hidden; transform-origin: 50% 45%; }
#shade { position: absolute; left: 0; right: 0; top: 0; height: 760px; z-index: 5; visibility: hidden; background: linear-gradient(180deg, rgba(0,0,0,.6), rgba(0,0,0,0)); }
#ti { position: absolute; left: 50px; right: 50px; top: 230px; text-align: center; z-index: 20; visibility: hidden; }
#ti .a { font: 900 34px ID; letter-spacing: .34em; color: rgba(255,255,255,.92); }
#ti .b { margin-top: 18px; font: italic 700 116px/1.02 SR; color: var(--or); text-shadow: 0 6px 34px rgba(0,0,0,.6); }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120% 90% at 25% 15%, #3a2a14 0%, #1a1208 55%, #0a0704 100%); }
#end .lg { position: absolute; left: 0; right: 0; top: 620px; text-align: center; font: 900 50px ID; letter-spacing: .34em; }
#end .k { position: absolute; left: 60px; right: 60px; top: 720px; text-align: center; font: italic 700 112px/1.02 SR; color: var(--or); }
#end .c { position: absolute; left: 50%; top: 1060px; transform: translateX(-50%); padding: 30px 64px; border-radius: 999px; background: var(--or); color: #1d1208; font: 900 60px ID; white-space: nowrap; }
"""
    body = ""
    for i, (k, a, d) in enumerate(SC_):
        if k == "img": body += f'<img id="m{i}" class="ph" src="p{i}.jpg">'
        else: body += f'<video id="m{i}" class="v clip" src="c{i}.mp4" muted playsinline data-start="{a}" data-duration="{round(d + (.8 if i == len(SC_) - 1 else 0), 2)}" data-track-index="{i % 2}"></video>'
    body += '<div id="shade"></div><div id="ti"><div class="a">KADIO COIFFURE</div><div class="b">Boho braids</div></div>'
    body += '<div id="end"><div class="lg">KADIO COIFFURE</div><div class="k">Sur rendez-vous</div><div class="c">514 919-5970</div></div>'
    js = "const SC = " + json.dumps(SC_) + ", TE = " + str(TE) + ";\n" + """
SC.forEach(function (s, i) { const a = s[1], b = s[1] + s[2];
  if (s[0] === "img") { show("#m" + i, a, b + .05); fin("#m" + i, a, s[2] + .05, { scale: 1.07 }, { scale: 1.0, ease: "none" }); }
  if (i) cue(a - .05, "whoosh-fast.wav", .14);
});
show("#shade", 0, 2.9); show("#ti", .2, 2.9);
fin("#ti .a", .2, .5, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#ti .b", .45, .6, { opacity: 0, scale: 1.12, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(.45, "bass.wav", .26);
show("#end", TE, null); fin("#end", TE, .5, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(TE, "whoosh-cine.wav", .24);
fin("#end .lg", TE + .3, .45, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#end .k", TE + .5, .55, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(TE + .5, "bass.wav", .26);
fin("#end .c", TE + 1.0, .5, { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(TE + 1.0, "pop-bubble.wav", .22);
"""
    open(os.path.join(D, "index.html"), "w").write(page("Boho braids", css, body, js, T, ("m431", 13.6)))
elif F in ("noel1", "merci"):
    # Kadio Coiffure — fêtes : 1) « Ton look des fêtes » coupé sur le beat ; 2) « Merci pour 2026 », doux et chaleureux. Neige + paillettes dorées, sans voix
    import subprocess, random
    PH = os.path.join(R, "photos"); rnd = random.Random(7)
    if F == "noel1":
        BEAT = 0.65; PL = [("h_croises", 2.6)] + [(p, 2 * BEAT) for p in ["s_stitch", "h_locks", "d_boucles", "b14", "h_zigzag", "s_design", "noel/h1", "ext_apres", "d_brillance"]] + [("clip", 3.6)]
        MUS = ("m431", 13.95); FIN = 3.8
    else:
        BEAT = 0.667; PL = [("lounge", 3.4)] + [(p, 4 * BEAT) for p in ["h_nattes", "d_dessus", "bt1", "noel/h2", "h_twists", "s_locks", "h_locks"]]
        MUS = ("m699", 0.6); FIN = 5.6
    SC_, t = [], 0.0
    for i, (p, d) in enumerate(PL):
        if p == "clip":
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.0", "-t", str(d + .3), "-i", os.path.join(R, "..", "braids", "net_b.mp4"), "-an", "-vf", "scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.06:saturation=1.1,fps=30", "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", os.path.join(D, f"c{i}.mp4")], check=True)
            SC_.append(("vid", round(t, 2), d))
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(PH, p + ".jpg"), "-vf", "scale=1188:2112:force_original_aspect_ratio=increase:flags=lanczos,crop=1188:2112,unsharp=3:3:0.5,eq=contrast=1.05:saturation=1.08", "-q:v", "2", os.path.join(D, f"p{i}.jpg")], check=True)
            SC_.append(("img", round(t, 2), d))
        t += d
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    TE = round(t, 2); T = round(TE + FIN, 2)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; --or: #f2c46b; }
.v, .ph { position: absolute; left: -54px; top: -96px; width: 1188px; height: 2112px; object-fit: cover; }
.v { left: 0; top: 0; width: 100%; height: 100%; }
.ph { visibility: hidden; transform-origin: 50% 45%; }
#vig { position: absolute; inset: 0; z-index: 6; pointer-events: none; background: radial-gradient(120% 80% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.5) 100%); }
#shade { position: absolute; left: 0; right: 0; top: 0; height: 820px; z-index: 7; visibility: hidden; background: linear-gradient(180deg, rgba(0,0,0,.66), rgba(0,0,0,0)); }
#shb { position: absolute; left: 0; right: 0; bottom: 0; height: 620px; z-index: 7; visibility: hidden; background: linear-gradient(0deg, rgba(0,0,0,.66), rgba(0,0,0,0)); }
.snow { position: absolute; border-radius: 50%; background: #fff; z-index: 45; pointer-events: none; }
.spk { position: absolute; z-index: 46; width: 46px; height: 46px; pointer-events: none; }
#ti { position: absolute; left: 50px; right: 50px; top: 240px; text-align: center; z-index: 20; visibility: hidden; }
#ti .a { font: 900 34px ID; letter-spacing: .34em; color: rgba(255,255,255,.92); }
#ti .b { margin-top: 18px; font: italic 700 118px/1.02 SR; color: var(--or); text-shadow: 0 6px 34px rgba(0,0,0,.6); }
.ln { position: absolute; left: 60px; right: 60px; bottom: 300px; text-align: center; z-index: 20; visibility: hidden; font: italic 700 84px/1.08 SR; color: #fff; text-shadow: 0 4px 26px rgba(0,0,0,.7); }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120% 90% at 25% 15%, #3a2a14 0%, #1a1208 55%, #0a0704 100%); }
#end .lg { position: absolute; left: 0; right: 0; top: 520px; text-align: center; font: 900 46px ID; letter-spacing: .34em; }
#end .k { position: absolute; left: 50px; right: 50px; top: 620px; text-align: center; font: italic 700 120px/1.02 SR; color: var(--or); }
#end .s { position: absolute; left: 60px; right: 60px; top: 920px; text-align: center; font: 700 44px/1.3 ID; color: rgba(255,255,255,.9); }
#end .c { position: absolute; left: 50%; top: 1110px; transform: translateX(-50%); padding: 30px 64px; border-radius: 999px; background: var(--or); color: #1d1208; font: 900 60px ID; white-space: nowrap; }
#end .w { position: absolute; left: 0; right: 0; top: 1290px; text-align: center; font: 700 40px ID; letter-spacing: .06em; color: rgba(255,255,255,.85); }
"""
    body = ""
    for i, (k, a, d) in enumerate(SC_):
        if k == "img": body += f'<img id="m{i}" class="ph" src="p{i}.jpg">'
        else: body += f'<video id="m{i}" class="v clip" src="c{i}.mp4" muted playsinline data-start="{a}" data-duration="{round(d + .3, 2)}" data-track-index="{i % 2}"></video>'
    body += '<div id="vig"></div><div id="shade"></div><div id="shb"></div>'
    NS = 46
    for k in range(NS):
        s = rnd.uniform(5, 14); body += f'<div class="snow" id="sn{k}" style="left:{rnd.uniform(0, 1080):.0f}px;top:0;width:{s:.1f}px;height:{s:.1f}px;opacity:{rnd.uniform(.35, .85):.2f};filter:blur({0 if s < 9 else 1.5}px)"></div>'
    STAR = '<svg viewBox="0 0 40 40"><path d="M20 0 C22 14 26 18 40 20 C26 22 22 26 20 40 C18 26 14 22 0 20 C14 18 18 14 20 0Z" fill="#f7d98b"/></svg>'
    NK = 14
    SPK = [(rnd.uniform(80, 1000), rnd.uniform(140, 1700), rnd.uniform(0, T - 1)) for _ in range(NK)]
    for k, (x, y, _) in enumerate(SPK): body += f'<div class="spk" id="sk{k}" style="left:{x:.0f}px;top:{y:.0f}px">{STAR}</div>'
    if F == "noel1":
        body += '<div id="ti"><div class="a">KADIO COIFFURE</div><div class="b">Ton look des fêtes</div></div>'
        body += '<div class="ln" id="l1">Brille pour les fêtes</div>'
        body += '<div id="end"><div class="lg">KADIO COIFFURE</div><div class="k">Réserve ton look des fêtes</div><div class="c">514 919-5970</div><div class="w">kadiocoiffure.com</div></div>'
    else:
        body += '<div id="ti"><div class="a">KADIO COIFFURE</div><div class="b">Merci pour 2026</div></div>'
        body += '<div class="ln" id="l1">Merci pour chaque rendez-vous</div><div class="ln" id="l2">et pour votre confiance</div>'
        body += '<div id="end"><div class="lg">KADIO COIFFURE</div><div class="k">Joyeuses fêtes</div><div class="s">On se retrouve en 2027 ✨</div><div class="c">514 919-5970</div><div class="w">kadiocoiffure.com</div></div>'
    SNOW = [(k, rnd.uniform(-300, 1900), rnd.uniform(140, 260), rnd.uniform(-60, 60)) for k in range(NS)]
    js = "const SC = " + json.dumps(SC_) + ", TE = " + str(TE) + ", NOEL = " + ("true" if F == "noel1" else "false") + ", SNOW = " + json.dumps(SNOW) + ", SPK = " + json.dumps(SPK) + ";\n" + """
SC.forEach(function (s, i) { const a = s[1], b = s[1] + s[2];
  if (s[0] === "img") { show("#m" + i, a, b + .05);
    if (NOEL && i) { fin("#m" + i, a, .35, { scale: 1.14 }, { scale: 1.04, ease: "power3.out" }); fin("#m" + i, a + .35, s[2] - .3, { scale: 1.04 }, { scale: 1.0, ease: "none" }); }
    else fin("#m" + i, a, s[2] + .05, { scale: 1.08 }, { scale: 1.0, ease: "none" });
    if (!NOEL && i) fin("#m" + i, a, .5, { opacity: 0 }, { opacity: 1, ease: "power1.inOut" }); }
  if (i) cue(a - .05, NOEL ? "whoosh-fast.wav" : "woosh-air.wav", NOEL ? .13 : .08);
});
SNOW.forEach(function (s) { const per = 1960 / s[2]; let t0 = 0, y0 = s[1];
  while (t0 < T) { const rest = (1960 - y0) / s[2], d = Math.min(rest, T - t0);
    tl.fromTo("#sn" + s[0], { y: y0, x: 0 }, { y: y0 + d * s[2], x: s[3] * d / per, duration: d, ease: "none", immediateRender: t0 === 0 }, t0);
    t0 += rest; y0 = -40; } });
SPK.forEach(function (p, k) { const a = p[2]; tl.set("#sk" + k, { scale: 0, opacity: 0 }, 0);
  tl.fromTo("#sk" + k, { scale: 0, opacity: 0, rotation: 0 }, { scale: 1, opacity: 1, rotation: 45, duration: .35, ease: "power2.out", immediateRender: false }, a);
  tl.to("#sk" + k, { scale: 0, opacity: 0, rotation: 90, duration: .45, ease: "power2.in" }, a + .4); });
const TI = NOEL ? 2.5 : 3.3;
show("#shade", 0, TI); show("#ti", .2, TI);
fin("#ti .a", .2, .5, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#ti .b", .45, .6, { opacity: 0, scale: 1.12, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(.45, "sparkle.wav", .3); cue(.45, "bass.wav", .2);
if (NOEL) { const a = SC[4][1], b = SC[8][1]; show("#shb", a, b); show("#l1", a + .1, b); fin("#l1", a + .1, .5, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" }); }
else { const a1 = SC[1][1] + .4, b1 = SC[3][1], a2 = SC[4][1] + .4, b2 = SC[6][1];
  show("#shb", a1, b2); show("#l1", a1, b1); show("#l2", a2, b2);
  fin("#l1", a1, .7, { opacity: 0, y: 24 }, { opacity: 1, y: 0, ease: "power2.out" }); fin("#l2", a2, .7, { opacity: 0, y: 24 }, { opacity: 1, y: 0, ease: "power2.out" }); }
show("#end", TE, null); fin("#end", TE, .5, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(TE, "whoosh-cine.wav", .22);
fin("#end .lg", TE + .3, .45, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#end .k", TE + .5, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(TE + .5, "chime.wav", .22);
let tc = TE + 1.0; if (!NOEL) { fin("#end .s", TE + 1.0, .5, { opacity: 0 }, { opacity: 1 }); tc = TE + 1.6; }
fin("#end .c", tc, .5, { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(tc, "pop-bubble.wav", .22);
fin("#end .w", tc + .4, .5, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Ton look des fêtes" if F == "noel1" else "Merci pour 2026", css, body, js, T, MUS))
elif F == "services":
    # Kadio Coiffure — tous nos services en motion design : cartes photo en parallaxe, titres animés, volets dorés sur le beat ; musique + bruitages, sans voix
    import subprocess
    PH = os.path.join(R, "photos"); BEAT = 60 / 129.0; SL = round(6 * BEAT, 3)
    SV = [("Barbier", "coupe · barbe · contours", "b4", "b8", "#7fb8ff"),
          ("Nattes & design", "tracés à la main", "h_croises", "s_stitch", "#ff9474"),
          ("Twists", "barrel twists · twists courts", "h_twists", "bt1", "#9ee6c9"),
          ("Knotless & tresses", "longues · bohème · signature", "noel/h1", "noel/h2", "#ffaacb"),
          ("Locs", "entretien · retwist · sisterlocks", "h_locks", "s_locks", "#c7b8ff"),
          ("Mise en plis", "brushing · boucles · défrisage", "d_boucles", "d_brillance", "#ffc58a"),
          ("Enfants", "coupes & coiffures dès le plus jeune âge", "b12", "b10", "#8fe3f0")]
    for i, s in enumerate(SV):
        for j, p in enumerate(s[2:4]):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(PH, p + ".jpg"), "-vf", "scale=900:1200:force_original_aspect_ratio=increase:flags=lanczos,crop=900:1200,unsharp=3:3:0.5,eq=contrast=1.05:saturation=1.08", "-q:v", "2", os.path.join(D, f"s{i}_{j}.jpg")], check=True)
    T0 = round(4 * BEAT * 1.5, 3)            # intro
    TS = [round(T0 + i * SL, 3) for i in range(len(SV))]
    TC = round(T0 + len(SV) * SL, 3)         # Club Kadio
    TE = round(TC + 6 * BEAT, 3); T = round(TE + 4.2, 2)
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #fff4e6; color: #1b1b3a; font-family: ID; --ink: #1b1b3a; --co: #ff5a5f; overflow: hidden; }
.ln { position: absolute; height: 3px; background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.7), rgba(255,255,255,0)); width: 900px; z-index: 2; }
.sc { position: absolute; inset: 0; visibility: hidden; background: var(--c); }
.idx { position: absolute; left: 80px; top: 150px; font: 900 30px ID; letter-spacing: .3em; color: rgba(27,27,58,.6); }
.idx b { color: var(--ink); font-size: 64px; letter-spacing: 0; margin-right: 14px; }
.bar { position: absolute; left: 80px; top: 240px; width: 140px; height: 8px; border-radius: 4px; background: var(--ink); transform-origin: 0 50%; }
.c1, .c2 { position: absolute; border-radius: 34px; overflow: hidden; box-shadow: 0 30px 70px rgba(27,27,58,.28); }
.c1 { left: 150px; top: 330px; width: 720px; height: 960px; }
.c2 { left: 620px; top: 820px; width: 380px; height: 506px; border: 8px solid #fff; }
.c1 img, .c2 img { width: 100%; height: 100%; object-fit: cover; }
.tt { position: absolute; left: 70px; right: 70px; top: 1400px; font: italic 700 124px/1.0 SR; color: var(--ink); }
.tt span { display: inline-block; }
.st { position: absolute; left: 76px; right: 76px; top: 1560px; font: 700 42px ID; color: rgba(27,27,58,.78); letter-spacing: .02em; }
.wp { position: absolute; top: -300px; width: 900px; height: 2600px; z-index: 60; visibility: hidden; transform: rotate(14deg); }
#intro, #club, #end { position: absolute; inset: 0; visibility: hidden; text-align: center; }
#intro { background: #ff5a5f; color: #fff; } #club { background: #2f5bff; color: #fff; } #end { background: #fff4e6; color: var(--ink); }
#intro .a, #end .lg { position: absolute; left: 0; right: 0; font: 900 46px ID; letter-spacing: .34em; }
#intro .a { top: 700px; }
#intro .b { position: absolute; left: 40px; right: 40px; top: 790px; font: italic 700 150px/1.0 SR; color: #fff; }
#intro .c { position: absolute; left: 0; right: 0; top: 1130px; font: 700 40px ID; letter-spacing: .18em; color: rgba(255,255,255,.9); }
#club .k { position: absolute; left: 0; right: 0; top: 600px; font: 900 44px ID; letter-spacing: .34em; color: rgba(255,255,255,.9); }
#club .t { position: absolute; left: 40px; right: 40px; top: 690px; font: italic 700 120px/1.02 SR; color: #fff; }
#club .p { position: absolute; left: 50%; top: 1000px; transform: translateX(-50%); white-space: nowrap; font: 900 150px ID; letter-spacing: -.03em; }
#club .p small { font-size: 54px; letter-spacing: 0; color: rgba(255,255,255,.85); }
#club .n { position: absolute; left: 0; right: 0; top: 1200px; font: 700 34px ID; color: rgba(255,255,255,.7); }
#end { z-index: 50; }
#end .lg { top: 560px; }
#end .k { position: absolute; left: 50px; right: 50px; top: 650px; font: italic 700 116px/1.02 SR; color: var(--co); }
#end .ad { position: absolute; left: 0; right: 0; top: 930px; font: 700 40px/1.4 ID; color: rgba(27,27,58,.8); }
#end .c { position: absolute; left: 50%; top: 1110px; transform: translateX(-50%); padding: 30px 64px; border-radius: 999px; background: var(--co); color: #fff; font: 900 60px ID; white-space: nowrap; }
#end .w { position: absolute; left: 0; right: 0; top: 1290px; font: 700 40px ID; letter-spacing: .06em; color: var(--ink); }
"""
    body = "".join(f'<div class="ln" id="g{k}" style="top:{220 + k * 380}px;left:-900px"></div>' for k in range(5))
    body += '<div id="intro"><div class="a">KADIO COIFFURE</div><div class="b">Tous nos services</div><div class="c">LONGUEUIL</div></div>'
    for i, (n, sub, _, _, col) in enumerate(SV):
        letters = "".join(f"<span>{ch if ch != ' ' else '&nbsp;'}</span>" for ch in n)
        body += f'<div class="sc" id="s{i}" style="--c:{col}"><div class="idx"><b>{i + 1:02d}</b>/ {len(SV):02d}</div><div class="bar"></div><div class="c1"><img src="s{i}_0.jpg"></div><div class="c2"><img src="s{i}_1.jpg"></div><div class="tt" style="font-size:{min(124, int(1750 / len(n)))}px">{letters}</div><div class="st">{sub}</div></div>'
        body += f'<div class="wp" id="w{i}" style="background:{col}"></div>'
    body += '<div class="wp" id="w7" style="background:#2f5bff"></div><div class="wp" id="w8" style="background:#ff5a5f"></div>'
    body += '<div id="club"><div class="k">CLUB KADIO</div><div class="t">Abonnements mensuels</div><div class="p"><small>dès </small>11,99 $<small>/mois</small></div><div class="n">Prix de départ · taxes incluses · détails sur le site</div></div>'
    body += '<div id="end"><div class="lg">KADIO COIFFURE</div><div class="k">Réserve ta place</div><div class="ad">615, Antoinette-Robidoux · Longueuil</div><div class="c">514 919-5970</div><div class="w">kadiocoiffure.com</div></div>'
    js = "const TS = " + json.dumps(TS) + ", SL = " + str(SL) + ", T0 = " + str(T0) + ", TC = " + str(TC) + ", TE = " + str(TE) + ", B = " + str(round(BEAT, 4)) + ";\n" + """
for (let k = 0; k < 5; k++) tl.fromTo("#g" + k, { x: 0 }, { x: 2900, duration: 7 + k, ease: "none", repeat: Math.ceil(T / (7 + k)), immediateRender: true }, k * .9);
show("#intro", 0, T0);
fin("#intro .a", .15, .5, { opacity: 0, letterSpacing: ".7em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#intro .b", .4, .7, { opacity: 0, scale: 1.2, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(.4, "bass.wav", .26); cue(.4, "sparkle.wav", .22);
fin("#intro .c", 1.0, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
function wipe(id, tc) { show(id, tc - .28, tc + .3); fin(id, tc - .28, .58, { x: -1700 }, { x: 1900, ease: "power2.inOut" }); cue(tc - .2, "whoosh-fast.wav", .16); }
TS.forEach(function (a, i) { const s = "#s" + i, b = a + SL;
  wipe("#w" + i, a); show(s, a, b);
  fin(s + " .idx", a + .05, .4, { opacity: 0, x: -40 }, { opacity: 1, x: 0, ease: "power3.out" });
  fin(s + " .bar", a + .1, .45, { scaleX: 0 }, { scaleX: 1, ease: "power3.out" });
  fin(s + " .c1", a, .6, { y: 260, rotation: -6, opacity: 0 }, { y: 0, rotation: -2, opacity: 1, ease: "power3.out" });
  fin(s + " .c1 img", a, SL, { scale: 1.14 }, { scale: 1.0, ease: "none" });
  fin(s + " .c2", a + 2 * B, .55, { x: 300, rotation: 12, opacity: 0 }, { x: 0, rotation: 4, opacity: 1, ease: "back.out(1.6)" }); cue(a + 2 * B, "pop-bubble.wav", .16);
  fin(s + " .tt span", a + .15, .5, { opacity: 0, y: 70, rotationX: -80 }, { opacity: 1, y: 0, rotationX: 0, ease: "power3.out", stagger: .03 });
  fin(s + " .st", a + .55, .45, { opacity: 0, y: 24 }, { opacity: 1, y: 0, ease: "power2.out" });
  fin(s + " .c1", b - .4, .4, { x: 0 }, { x: -60, ease: "power1.in" });
});
wipe("#w7", TC); show("#club", TC, TE);
fin("#club .k", TC + .1, .45, { opacity: 0, letterSpacing: ".7em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#club .t", TC + .25, .55, { opacity: 0, y: 40 }, { opacity: 1, y: 0, ease: "power3.out" });
fin("#club .p", TC + 2 * B, .5, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(TC + 2 * B, "bass.wav", .28);
fin("#club .n", TC + 3 * B, .45, { opacity: 0 }, { opacity: 1 });
wipe("#w8", TE); show("#end", TE, null);
fin("#end .lg", TE + .2, .45, { opacity: 0, letterSpacing: ".6em" }, { opacity: 1, letterSpacing: ".34em" });
fin("#end .k", TE + .4, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(TE + .4, "chime.wav", .22);
fin("#end .ad", TE + .8, .45, { opacity: 0 }, { opacity: 1 });
fin("#end .c", TE + 1.1, .5, { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(TE + 1.1, "pop-bubble.wav", .22);
fin("#end .w", TE + 1.5, .5, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Tous nos services", css, body, js, T, ("m403", 14.65)))
elif F.startswith("fmt_"):
    # Kadio Coiffure — maquettes de formats pour la programmation : dispos du jour, avant/après, conseil, sondage A/B ; palette vive
    import subprocess
    PH = os.path.join(R, "photos")
    def prep(src, dst, w, h):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(PH, src + ".jpg"), "-vf", f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},unsharp=3:3:0.5,eq=contrast=1.05:saturation=1.08", "-q:v", "2", os.path.join(D, dst)], check=True)
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    base = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { color: #1b1b3a; font-family: ID; overflow: hidden; --ink: #1b1b3a; --co: #ff5a5f; }
.br { position: absolute; left: 0; right: 0; top: 120px; text-align: center; font: 900 34px ID; letter-spacing: .32em; }
.ft { position: absolute; left: 50%; bottom: 150px; transform: translateX(-50%); padding: 26px 56px; border-radius: 999px; background: var(--ink); color: #fff; font: 900 52px ID; white-space: nowrap; }
.ex { position: absolute; right: 50px; top: 50px; padding: 10px 22px; border-radius: 999px; background: #fff; color: var(--co); font: 900 26px ID; letter-spacing: .14em; border: 3px solid var(--co); }
"""
    if F == "fmt_dispo":
        T = 10.0; MUS = ("m431", 13.95)
        SL = [("10 h 00", "Barbier", False), ("11 h 30", "Twists", True), ("13 h 30", "Knotless", False), ("16 h 00", "Locs", False)]
        css = base + """
#root { background: #9ee6c9; }
.h1 { position: absolute; left: 70px; right: 70px; top: 260px; font: 900 132px/0.95 ID; letter-spacing: -.04em; }
.h2 { position: absolute; left: 74px; top: 540px; font: italic 700 70px SR; color: #fff; background: var(--ink); padding: 6px 30px 14px; border-radius: 18px; }
.sl { position: absolute; left: 70px; right: 70px; height: 170px; border-radius: 34px; background: #fff; box-shadow: 0 20px 50px rgba(27,27,58,.15); display: flex; align-items: center; padding: 0 44px; box-sizing: border-box; }
.sl .t { font: 900 76px ID; letter-spacing: -.03em; width: 360px; }
.sl .s { font: 700 46px ID; color: rgba(27,27,58,.7); flex: 1; }
.sl .d { width: 34px; height: 34px; border-radius: 50%; background: #2bbf7a; }
.sl.off { background: rgba(255,255,255,.55); }
.sl.off .t, .sl.off .s { text-decoration: line-through; color: rgba(27,27,58,.4); }
.sl.off .d { background: var(--co); }
.sl .k { position: absolute; right: 100px; font: 900 30px ID; color: var(--co); letter-spacing: .12em; }
"""
        body = '<div class="ex">EXEMPLE</div><div class="br">KADIO COIFFURE</div><div class="h1">Dispos<br>aujourd\'hui</div><div class="h2">Jeudi 18 décembre</div>'
        for i, (t, s, off) in enumerate(SL):
            body += f'<div class="sl{" off" if off else ""}" id="q{i}" style="top:{720 + i * 200}px"><div class="t">{t}</div><div class="s">{s}</div>' + ('<div class="k">COMPLET</div>' if off else '') + '<div class="d"></div></div>'
        body += '<div class="ft">514 919-5970</div>'
        js = """
fin(".br", .1, .4, { opacity: 0 }, { opacity: 1 });
fin(".h1", .2, .6, { opacity: 0, x: -120 }, { opacity: 1, x: 0, ease: "power3.out" }); cue(.2, "whoosh-fast.wav", .16);
fin(".h2", .7, .5, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(.7, "pop-bubble.wav", .2);
for (let i = 0; i < 4; i++) { const a = 1.5 + i * .6; fin("#q" + i, a, .5, { opacity: 0, x: 600 }, { opacity: 1, x: 0, ease: "power3.out" }); cue(a, "type-click.wav", .3); }
fin("#q1", 4.4, .35, { scale: 1 }, { scale: .96, ease: "power2.out" }); cue(4.4, "notif-positive.wav", .12);
fin(".ft", 5.0, .5, { opacity: 0, y: 60 }, { opacity: 1, y: 0, ease: "back.out(1.8)" }); cue(5.0, "pop-bubble.wav", .22);
fin(".ft", 6.2, 1.6, { scale: 1 }, { scale: 1.06, ease: "sine.inOut", yoyo: true, repeat: 1 });
"""
    elif F == "fmt_avap":
        T = 9.5; MUS = ("m403", 14.65)
        prep("ext_avant", "av.jpg", 1080, 1400); prep("ext_apres", "ap.jpg", 1080, 1400)
        css = base + """
#root { background: #ff5a5f; color: #fff; }
.pv { position: absolute; left: 0; top: 300px; width: 1080px; height: 1400px; }
.pv img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
#apw { position: absolute; inset: 0; overflow: hidden; clip-path: inset(0 0 0 100%); }
#ln { position: absolute; top: 300px; width: 10px; height: 1400px; background: #fff; left: 1080px; box-shadow: 0 0 30px rgba(0,0,0,.3); }
.lb { position: absolute; top: 340px; padding: 12px 30px; border-radius: 999px; font: 900 40px ID; letter-spacing: .14em; }
#la { left: 40px; background: #fff; color: var(--co); } #lp { right: 40px; background: var(--ink); color: #fff; }
.tt { position: absolute; left: 0; right: 0; top: 170px; text-align: center; font: italic 700 96px SR; }
.ft { background: #fff; color: var(--co); bottom: 70px; }
"""
        body = '<div class="br" style="top:80px">KADIO COIFFURE</div><div class="tt">Extensions de locs</div><div class="pv"><img src="av.jpg"><div id="apw"><img src="ap.jpg"></div></div><div id="ln"></div><div class="lb" id="la">AVANT</div><div class="lb" id="lp">APRÈS</div><div class="ft">Sur rendez-vous</div>'
        js = """
fin(".tt", .1, .6, { opacity: 0, y: -40 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(.1, "whoosh-fast.wav", .16);
fin(".pv", .1, 3.0, { scale: 1.04 }, { scale: 1.0, ease: "none" });
fin("#la", .6, .4, { opacity: 0, x: -60 }, { opacity: 1, x: 0 });
fin("#apw", 2.2, 1.4, { clipPath: "inset(0 0 0 100%)" }, { clipPath: "inset(0 0 0 0%)", ease: "power2.inOut" });
fin("#ln", 2.2, 1.4, { left: 1080 }, { left: -10, ease: "power2.inOut" }); cue(2.2, "whoosh-cine.wav", .22);
fin("#lp", 3.4, .4, { opacity: 0, x: 60 }, { opacity: 1, x: 0 }); cue(3.4, "bass.wav", .26);
fin("#la", 3.4, .3, { opacity: 1 }, { opacity: 0 });
fin("#apw", 5.4, .9, { clipPath: "inset(0 0 0 0%)" }, { clipPath: "inset(0 0 0 50%)", ease: "power2.inOut" });
fin("#ln", 5.4, .9, { left: -10 }, { left: 535, ease: "power2.inOut" }); cue(5.4, "woosh-air.wav", .14);
fin("#la", 6.0, .3, { opacity: 0 }, { opacity: 1 });
fin(".ft", 6.6, .5, { opacity: 0, y: 60 }, { opacity: 1, y: 0, ease: "back.out(1.8)" }); cue(6.6, "pop-bubble.wav", .22);
"""
    elif F == "fmt_conseil":
        T = 11.0; MUS = ("m699", 0.6)
        prep("h_locks", "c.jpg", 760, 760)
        css = base + """
#root { background: #c7b8ff; }
.tag { position: absolute; left: 70px; top: 230px; padding: 12px 30px; border-radius: 999px; background: var(--ink); color: #fff; font: 900 38px ID; letter-spacing: .16em; }
.ci { position: absolute; left: 220px; top: 340px; width: 640px; height: 640px; border-radius: 50%; overflow: hidden; border: 14px solid #fff; box-shadow: 0 30px 70px rgba(27,27,58,.25); }
.ci img { width: 100%; height: 100%; object-fit: cover; }
.k { position: absolute; left: 70px; right: 70px; text-align: center; font: 900 84px/1.02 ID; letter-spacing: -.03em; }
.k em { font: italic 700 92px SR; color: #fff; -webkit-text-stroke: 0; background: var(--ink); padding: 0 22px 10px; border-radius: 16px; }
.k span { display: inline-block; }
"""
        L = [("Ton retwist,", 1090), ("toutes les", 1200), ("<em>4 à 6 semaines</em>", 1310), ("pour des racines nettes.", 1460)]
        body = '<div class="ex">EXEMPLE</div><div class="br">KADIO COIFFURE</div><div class="tag">CONSEIL LOCS</div><div class="ci"><img src="c.jpg"></div>'
        for i, (t, y) in enumerate(L): body += f'<div class="k" id="k{i}" style="top:{y}px">{t}</div>'
        body += '<div class="ft" style="bottom:120px">514 919-5970</div>'
        js = """
fin(".tag", .1, .45, { opacity: 0, x: -80 }, { opacity: 1, x: 0, ease: "power3.out" }); cue(.1, "pop-bubble.wav", .2);
fin(".ci", .3, .8, { opacity: 0, scale: .5, rotation: -20 }, { opacity: 1, scale: 1, rotation: 0, ease: "back.out(1.4)" }); cue(.3, "whoosh-fast.wav", .14);
fin(".ci img", .3, 10.5, { scale: 1.15 }, { scale: 1.0, ease: "none" });
[1.4, 2.6, 3.4, 5.0].forEach(function (a, i) { fin("#k" + i, a, .6, { opacity: 0, y: 50 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(a, "sweep-small.wav", .16); });
fin(".ft", 7.2, .5, { opacity: 0, y: 60 }, { opacity: 1, y: 0, ease: "back.out(1.8)" }); cue(7.2, "chime.wav", .2);
"""
    else:  # fmt_ab
        T = 10.0; MUS = ("m476", 9.95)
        prep("h_croises", "a.jpg", 500, 760); prep("h_zigzag", "b.jpg", 500, 760)
        css = base + """
#root { background: #ffaacb; }
.q { position: absolute; left: 60px; right: 60px; top: 230px; text-align: center; font: 900 96px/1.0 ID; letter-spacing: -.03em; }
.q em { font: italic 700 104px SR; }
.cd { position: absolute; top: 560px; width: 470px; height: 720px; border-radius: 34px; overflow: hidden; border: 10px solid #fff; box-shadow: 0 30px 70px rgba(27,27,58,.25); }
.cd img { width: 100%; height: 100%; object-fit: cover; }
#ca { left: 50px; } #cb { right: 50px; }
.lt { position: absolute; top: 1210px; width: 140px; height: 140px; border-radius: 50%; background: var(--ink); color: #fff; font: 900 80px/140px ID; text-align: center; }
#la { left: 215px; } #lb { right: 215px; background: var(--co); }
.vs { position: absolute; left: 0; right: 0; top: 880px; text-align: center; font: 900 60px ID; color: #fff; text-shadow: 0 4px 20px rgba(27,27,58,.4); }
.cm { position: absolute; left: 60px; right: 60px; top: 1440px; text-align: center; font: 700 52px ID; }
.cm b { background: #fff; padding: 4px 18px; border-radius: 12px; }
"""
        body = '<div class="br">KADIO COIFFURE</div><div class="q">Pour les fêtes,<br>tu choisis <em>laquelle ?</em></div><div class="cd" id="ca"><img src="a.jpg"></div><div class="cd" id="cb"><img src="b.jpg"></div><div class="vs">VS</div><div class="lt" id="la">A</div><div class="lt" id="lb">B</div><div class="cm">Réponds <b>A</b> ou <b>B</b> en commentaire</div><div class="ft">514 919-5970</div>'
        js = """
fin(".q", .1, .6, { opacity: 0, y: -50 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(.1, "whoosh-fast.wav", .16);
fin("#ca", .8, .6, { opacity: 0, x: -400, rotation: -10 }, { opacity: 1, x: 0, rotation: -3, ease: "power3.out" }); cue(.8, "whoosh-fast.wav", .14);
fin("#cb", 1.3, .6, { opacity: 0, x: 400, rotation: 10 }, { opacity: 1, x: 0, rotation: 3, ease: "power3.out" }); cue(1.3, "whoosh-fast.wav", .14);
fin(".vs", 1.9, .4, { opacity: 0, scale: 2.5 }, { opacity: 1, scale: 1, ease: "power3.out" }); cue(1.9, "bass.wav", .28);
fin("#la", 2.4, .4, { scale: 0 }, { scale: 1, ease: "back.out(2.4)" }); cue(2.4, "pop-bubble.wav", .2);
fin("#lb", 2.7, .4, { scale: 0 }, { scale: 1, ease: "back.out(2.4)" }); cue(2.7, "pop-bubble.wav", .2);
fin("#ca", 3.6, .5, { scale: 1 }, { scale: 1.05, ease: "power2.out", yoyo: true, repeat: 1 });
fin("#cb", 4.6, .5, { scale: 1 }, { scale: 1.05, ease: "power2.out", yoyo: true, repeat: 1 });
fin(".cm", 5.6, .5, { opacity: 0, y: 40 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(5.6, "notif-positive.wav", .14);
fin(".ft", 6.4, .5, { opacity: 0, y: 60 }, { opacity: 1, y: 0, ease: "back.out(1.8)" }); cue(6.4, "pop-bubble.wav", .2);
"""
    open(os.path.join(D, "index.html"), "w").write(page("Format " + F[4:], css, body, js, T, MUS))
elif F == "lancement":
    # KADIO Network — « La coiffure change au Québec » : plans réalistes générés (Soul + Wan/Kling), dialogues d'origine, voix off, écran de réservation animé
    import subprocess
    L = os.path.join(R, "..", "lancement")
    VS = "scale=1080:1920:flags=lanczos,unsharp=3:3:0.4,fps=30"
    # (fichier, début dans le clip, durée)
    PL = [("a", 0.0, 8.0), ("b", 0.0, 8.0), ("ui", 0, 10.0), ("d1", 0.2, 3.2), ("d2", 0.5, 3.2), ("d3", 0.0, 3.2), ("e1", 0.3, 4.0), ("e2", 1.0, 2.2), ("e3", 0, 3.4), ("f", 0.0, 5.0)]
    SC_, t = [], 0.0
    for i, (k, s0, d) in enumerate(PL):
        if k == "e3": shutil.copy(os.path.join(L, "img", "e3.png"), os.path.join(D, "e3.png"))
        elif k != "ui":
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s0), "-t", str(d + .7), "-i", os.path.join(L, "vid", k + ".mp4"), "-an", "-vf", VS, "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", os.path.join(D, f"c{i}.mp4")], check=True)
        SC_.append((k, round(t, 2), d)); t += d
    TE = round(t, 2); T = round(TE + 6.3, 2)
    st = {k: a for k, a, _ in SC_}
    for k in ("a", "b", "f"): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(L, "vid", k + ".mp4"), "-vn", "-ac", "1", "-ar", "48000", "-af", "highpass=f=85,afftdn=nr=8:nf=-45,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=2,equalizer=f=7500:t=q:w=1:g=-2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,aecho=0.85:0.5:23|41:0.12|0.07", os.path.join(D, f"dlg_{k}.wav")], check=True)
    for k in range(4): shutil.copy(os.path.join(L, "vo", f"m{k}.wav"), os.path.join(D, f"n{k}.wav"))
    VO = [dict(file="dlg_a.wav", t=st["a"]), dict(file="dlg_b.wav", t=st["b"]), dict(file="n0.wav", t=st["ui"] + .6), dict(file="n1.wav", t=st["d1"] + .4),
          dict(file="n2.wav", t=st["e1"] - .3), dict(file="dlg_f.wav", t=st["f"]), dict(file="n3.wav", t=TE + .9)]
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    SUB = [(st["a"] + .3, st["a"] + 7.4, "Sérieusement… il faut encore que je sorte pour aller me faire coiffer ?"), (st["b"] + .1, st["b"] + 5.8, "Mais pourquoi tu sors ? Fais venir ta coiffeuse."),
           (st["b"] + 5.8, st["b"] + 8.0, "Comment ça ?"), (st["f"] + .1, st["f"] + 5.0, "Regarde ! Et je ne suis même pas sortie de chez moi !")]
    TAG = [("d1", "Chez ta coiffeuse"), ("d2", "À domicile"), ("d3", "Au salon KADIO · Longueuil")]
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #fff4e6; color: #1b1b3a; font-family: ID; --ink: #1b1b3a; --co: #ff5a5f; --bx: #7a1f3d; }
.v, .ph { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.ph { visibility: hidden; transform-origin: 50% 40%; }
.sub { position: absolute; left: 70px; right: 70px; bottom: 260px; text-align: center; z-index: 30; visibility: hidden; font: 700 46px/1.25 ID; color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,.7), 0 0 24px rgba(0,0,0,.55); }
.tag { position: absolute; left: 50%; bottom: 220px; transform: translateX(-50%); z-index: 30; visibility: hidden; padding: 22px 46px; border-radius: 999px; background: #fff; color: var(--ink); font: 900 46px ID; white-space: nowrap; box-shadow: 0 16px 40px rgba(0,0,0,.3); }
#ui { position: absolute; inset: 0; visibility: hidden; z-index: 10; background: radial-gradient(110% 80% at 50% 30%, #ffe3d6 0%, #fff4e6 60%); }
#ph { position: absolute; left: 230px; top: 300px; width: 620px; height: 1270px; border-radius: 86px; background: var(--ink); padding: 22px; box-shadow: 0 50px 110px rgba(27,27,58,.35); }
#scr { position: relative; width: 100%; height: 100%; border-radius: 66px; overflow: hidden; background: #fff; }
.sx { position: absolute; inset: 0; padding: 120px 44px 40px; visibility: hidden; background: #fff; }
.sx .h { font: 900 30px ID; letter-spacing: .2em; color: var(--co); }
.sx .t { margin-top: 18px; font: 900 58px/1.05 ID; letter-spacing: -.02em; }
.chips { margin-top: 40px; display: flex; flex-wrap: wrap; gap: 18px; }
.chips b { padding: 20px 30px; border-radius: 999px; background: #f2eef8; font: 700 34px ID; }
.chips b.on, .rw.on, .sl b.on { background: var(--co); color: #fff; }
.rw { margin-top: 22px; padding: 34px 30px; border-radius: 28px; background: #f2eef8; font: 700 38px ID; }
.sl { margin-top: 36px; display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.sl b { padding: 30px 0; text-align: center; border-radius: 24px; background: #f2eef8; font: 900 40px ID; }
.map { margin-top: 34px; height: 640px; border-radius: 34px; background: #e9f4ef; position: relative; overflow: hidden; }
.map i { position: absolute; background: #fff; }
.pin { position: absolute; width: 64px; height: 64px; border-radius: 50% 50% 50% 0; transform: rotate(-45deg); background: var(--co); box-shadow: 0 8px 16px rgba(0,0,0,.2); }
.ok { margin-top: 90px; text-align: center; }
.ok i { display: inline-block; width: 170px; height: 170px; border-radius: 50%; background: #2bbf7a; color: #fff; font: 900 110px/170px ID; font-style: normal; }
.ok p { margin-top: 40px; font: 700 44px/1.4 ID; }
.tap { position: absolute; width: 110px; height: 110px; border-radius: 50%; background: rgba(255,90,95,.35); border: 4px solid var(--co); z-index: 5; visibility: hidden; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 50; background: radial-gradient(120% 90% at 50% 20%, #9b2c50 0%, var(--bx) 55%, #4d1026 100%); color: #fff4e6; text-align: center; }
#end .lg { position: absolute; left: 0; right: 0; top: 330px; font: 900 170px ID; letter-spacing: .12em; }
#end .k { position: absolute; left: 60px; right: 60px; top: 560px; font: italic 700 92px/1.05 SR; color: #ffc9d4; }
#end .url { position: absolute; left: 50%; top: 1640px; transform: translateX(-50%); padding: 26px 60px; border-radius: 999px; background: #fff4e6; color: var(--bx); font: 900 60px ID; letter-spacing: .06em; white-space: nowrap; }
#ep { position: absolute; left: 330px; top: 820px; width: 420px; height: 760px; border-radius: 64px; background: #1b1b3a; padding: 16px; box-shadow: 0 40px 90px rgba(0,0,0,.45); }
#ep div { width: 100%; height: 100%; border-radius: 50px; background: linear-gradient(160deg, #ff5a5f, #ffaacb); display: flex; align-items: center; justify-content: center; font: 900 76px ID; letter-spacing: .1em; color: #fff; }
.fl { position: absolute; inset: 0; background: #fff; z-index: 45; visibility: hidden; }
"""
    body = ""
    for i, (k, a, d) in enumerate(SC_):
        if k == "ui": continue
        if k == "e3": body += f'<img id="m{i}" class="ph" src="e3.png" style="z-index:{20 + i}">'
        else: body += f'<video id="m{i}" class="v clip" src="c{i}.mp4" muted playsinline data-start="{a}" data-duration="{round(d + .7, 2)}" data-track-index="{i % 2}" style="z-index:{i + 1 if i < 2 else 20 + i}"></video>'
    MAP = "".join(f'<i style="left:{x}px;top:0;width:{w}px;height:100%"></i>' for x, w in ((90, 26), (300, 34), (470, 22))) + "".join(f'<i style="top:{y}px;left:0;height:{h}px;width:100%"></i>' for y, h in ((150, 30), (380, 24), (560, 30)))
    MAP += "".join(f'<div class="pin" id="pn{j}" style="left:{x}px;top:{y}px"></div>' for j, (x, y) in enumerate(((140, 210), (360, 90), (250, 430))))
    SX = [f'<div class="h">KADIO NETWORK</div><div class="t">La coiffure vient à toi</div><div class="map">{MAP}</div>',
          '<div class="h">KADIO NETWORK</div><div class="t">Quelle coiffure ?</div><div class="chips"><b class="on">Knotless</b><b>Twists</b><b>Locs</b><b>Nattes</b><b>Barbier</b><b>Mise en plis</b></div>',
          '<div class="h">KADIO NETWORK</div><div class="t">Où ?</div><div class="rw">Chez ma coiffeuse</div><div class="rw on">À domicile</div><div class="rw">Au salon KADIO</div>',
          '<div class="h">KADIO NETWORK</div><div class="t">Disponibilités</div><div class="sl"><b>9 h</b><b class="on">10 h</b><b>13 h</b><b>15 h</b><b>16 h 30</b><b>18 h</b></div>',
          '<div class="h">KADIO NETWORK</div><div class="ok"><i>✓</i><p>Knotless<br>Samedi · 10 h<br>À domicile</p></div>']
    body += '<div id="ui"><div id="ph"><div id="scr">' + "".join(f'<div class="sx" id="x{j}">{h}</div>' for j, h in enumerate(SX)) + '<div class="tap" id="tp"></div></div></div></div>'
    for j, (a, b, s) in enumerate(SUB): body += f'<div class="sub" id="u{j}">{e(s)}</div>'
    for j, (k, s) in enumerate(TAG): body += f'<div class="tag" id="g{j}">{e(s)}</div>'
    body += '<div class="fl" id="fl0"></div><div id="end"><div class="lg">KADIO</div><div class="k">Votre coiffure,<br>à votre façon.</div><div id="ep"><div>KADIO</div></div><div class="url">KADIO.CA</div></div>'
    js = "const SC = " + json.dumps(SC_) + ", ST = " + json.dumps(st) + ", SUB = " + json.dumps(SUB) + ", TAG = " + json.dumps(TAG) + ", TE = " + str(TE) + ";\n" + """
SC.forEach(function (s, i) { if (s[0] === "e3") { show("#m" + i, s[1], s[1] + s[2] + .5); kb("#m" + i, s[1], s[2] + .05, { scale: 1.12, y: 30 }, { scale: 1.0, y: 0 }); } });
SUB.forEach(function (s, j) { show("#u" + j, s[0], s[1]); fin("#u" + j, s[0], .25, { opacity: 0, y: 14 }, { opacity: 1, y: 0 }); });
TAG.forEach(function (g, j) { const a = ST[g[0]]; show("#g" + j, a + .25, a + 3.15); fin("#g" + j, a + .25, .45, { opacity: 0, y: 40, scale: .8 }, { opacity: 1, y: 0, scale: 1, ease: "back.out(2)" }); cue(a + .25, "pop-bubble.wav", .16); if (j) cue(a - .05, "whoosh-fast.wav", .12); });
const U = ST.ui; show("#ui", U - .45, U + 10.5); fin("#ui", U - .45, .45, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" });
SC.forEach(function (s, i) { if (i && s[0] !== "ui" && SC[i - 1][0] !== "ui" || s[0] === "d1") fin("#m" + i, s[1], .45, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" }); });
fin("#ph", U, .8, { y: 1700, rotation: 8 }, { y: 0, rotation: 0, ease: "power3.out" }); cue(U, "whoosh-cine.wav", .2);
fin("#ph", U + .8, 9.2, { scale: 1 }, { scale: 1.06, ease: "sine.inOut" });
const XS = [U, U + 2.2, U + 4.2, U + 6.2, U + 8.0], TP = [[240, 330], [110, 470], [300, 600], [440, 610]];
XS.forEach(function (a, j) { show("#x" + j, a, j < 4 ? XS[j + 1] : U + 10); if (j) { fin("#x" + j, a, .35, { x: 520 }, { x: 0, ease: "power3.out" }); cue(a, "click.wav", .25); } });
for (let j = 0; j < 3; j++) fin("#pn" + j, U + .9 + j * .25, .4, { scale: 0, y: -40 }, { scale: 1, y: 0, ease: "back.out(2.6)" });
TP.forEach(function (p, j) { const a = XS[j + 1] - .45; tl.set("#tp", { left: p[0], top: p[1] }, a); show("#tp", a, a + .4); fin("#tp", a, .4, { scale: .4, opacity: 1 }, { scale: 1.3, opacity: 0, ease: "power2.out" }); });
cue(XS[4], "notif-positive.wav", .22);
cue(ST.e1 - .3, "doorbell.wav", .3); cue(ST.e2 + .5, "notif-positive.wav", .16);
show("#fl0", TE - .12, TE + .25); fin("#fl0", TE - .12, .37, { opacity: 0 }, { opacity: 0, keyframes: [{ opacity: .9, duration: .12 }, { opacity: 0, duration: .25 }] });
show("#end", TE, null); fin("#end", TE, .4, { opacity: 0 }, { opacity: 1 }); cue(TE, "whoosh-cine.wav", .22);
fin("#end .lg", TE + .2, .7, { opacity: 0, letterSpacing: ".5em" }, { opacity: 1, letterSpacing: ".12em", ease: "power3.out" }); cue(TE + .2, "bass.wav", .28);
fin("#end .k", TE + .8, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" });
fin("#ep", TE + 1.2, .9, { y: 700, rotation: -8, opacity: 0 }, { y: 0, rotation: -3, opacity: 1, ease: "power3.out" }); cue(TE + 1.2, "woosh-air.wav", .16);
fin("#end .url", TE + 2.2, .5, { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(TE + 2.2, "pop-bubble.wav", .22);
"""
    open(os.path.join(D, "index.html"), "w").write(page("La coiffure change au Québec", css, body, js, T, ("mlanc", 0)))
elif F == "lancement_ed":
    # KADIO Network — lancement, style éditorial (référence affiche suisse) : découpes N&B, accent rouge, typo cinétique mot à mot ; même voix off que lancement_md
    import sys as _s, soundfile as sf
    L = os.path.join(R, "..", "lancement"); RS = os.path.join(L, "ref_style"); _s.path.insert(0, RS); import editorial
    DU = {}
    for k, f in editorial.VOF.items():
        shutil.copy(os.path.join(L, "vo", f + ".wav"), os.path.join(D, k + ".wav")); DU[k] = sf.info(os.path.join(D, k + ".wav")).duration
    for f in os.listdir(os.path.join(RS, "img")): shutil.copy(os.path.join(RS, "img", f), os.path.join(D, f))
    css, body, js, VO, T = editorial.build(DU, json.load(open(os.path.join(RS, "mots.json"))))
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("KADIO Network — La coiffure change au Québec (éditorial)", css, body, js, T, ("m699", 0.6)))
elif F == "lancement_md":
    # KADIO Network — « La coiffure change au Québec », version 100 % motion design : conversation texto, écran de réservation, 3 lieux, promesses, finale ; même voix off que la version réaliste
    import random
    L = os.path.join(R, "..", "lancement")
    import soundfile as sf
    VOF = {"i0": "md_i0.wav", "i1": "md_i1.wav", "n0": "m0.wav", "n1": "m1.wav", "n2": "m2.wav", "f0": "md_f0.wav", "n3": "m3.wav"}
    DU = {}
    for k, f in VOF.items(): shutil.copy(os.path.join(L, "vo", f), os.path.join(D, k + ".wav")); DU[k] = sf.info(os.path.join(D, k + ".wav")).duration
    shutil.copy(os.path.join(L, "img", "f1.png"), os.path.join(D, "f1.png"))
    I1 = round(.5 + DU["i0"] + .5, 2); U = round(I1 + DU["i1"] + .9, 2); O = round(U + .4 + DU["n0"] + 2.6, 2); P = round(O + .2 + DU["n1"] + 1.0, 2)
    Fz = round(P + .2 + DU["n2"] + .8, 2); TE = round(Fz + .3 + DU["f0"] + .7, 2); T = round(TE + 6.3, 2)
    json.dump([dict(file="i0.wav", t=.5), dict(file="i1.wav", t=I1), dict(file="n0.wav", t=U + .4), dict(file="n1.wav", t=O + .2), dict(file="n2.wav", t=P + .2), dict(file="f0.wav", t=Fz + .3), dict(file="n3.wav", t=TE + .9)], open(os.path.join(D, "vo.json"), "w"))
    XS = [U, round(U + .4 + 3.9, 2), round(U + .4 + 7.0, 2), round(U + .4 + DU["n0"] + .5, 2), round(U + .4 + DU["n0"] + 1.6, 2)]
    IC = {"sc": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.2 8.2 20 20M8.2 15.8 20 4"/></svg>',
          "ho": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"><path d="M3 11 12 3l9 8M5 9.5V21h5v-6h4v6h5V9.5"/></svg>',
          "st": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"><path d="M3.5 9 5.5 4h13l2 5c0 1.7-1.3 3-3 3s-3-1.3-3-3c0 1.7-1.3 3-3 3s-3-1.3-3-3c0 1.7-1.3 3-3 3s-3-1.6-3-3zM5 12v9h14v-9M10 21v-5h4v5"/></svg>',
          "ok": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5 10 17.5 19 7"/></svg>'}
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #fff4e6; color: #1b1b3a; font-family: ID; --ink: #1b1b3a; --co: #ff5a5f; --bl: #2f5bff; --vi: #7c5cff; --bx: #7a1f3d; }
.sc { position: absolute; inset: 0; visibility: hidden; overflow: hidden; }
.night { background: linear-gradient(170deg, #3d63ff 0%, #2440c9 50%, #1a2a8a 100%); }
.snow { position: absolute; border-radius: 50%; background: #fff; top: 0; }
.chip { position: absolute; left: 50%; top: 110px; transform: translateX(-50%); padding: 18px 36px; border-radius: 999px; background: rgba(255,255,255,.16); color: #fff; font: 700 38px ID; white-space: nowrap; }
.hd { position: absolute; left: 60px; right: 60px; top: 220px; display: flex; align-items: center; gap: 26px; padding-bottom: 34px; border-bottom: 2px solid rgba(255,255,255,.22); color: #fff; }
.av { width: 96px; height: 96px; border-radius: 50%; background: #ffaacb; color: var(--bx); font: 900 46px/96px ID; text-align: center; }
.hd b { font: 900 46px ID; } .hd small { display: block; font: 700 28px ID; opacity: .75; margin-top: 4px; }
.bb { position: absolute; max-width: 780px; padding: 30px 40px; border-radius: 46px; font: 700 50px/1.22 ID; visibility: hidden; box-shadow: 0 14px 34px rgba(10,20,80,.25); }
.bb.me { right: 60px; background: var(--co); color: #fff; border-bottom-right-radius: 12px; transform-origin: 100% 100%; }
.bb.it { left: 60px; background: #fff; color: var(--ink); border-bottom-left-radius: 12px; transform-origin: 0 100%; }
.ty { position: absolute; left: 60px; padding: 30px 38px; border-radius: 46px; border-bottom-left-radius: 12px; background: #fff; visibility: hidden; display: flex; gap: 14px; }
.ty i { width: 22px; height: 22px; border-radius: 50%; background: #9aa3c7; }
.lk { padding: 0; overflow: hidden; width: 700px; }
.lk .top { background: linear-gradient(135deg, var(--co), #ffaacb); padding: 40px 40px 34px; color: #fff; }
.lk .top em { font: 900 28px ID; font-style: normal; letter-spacing: .22em; } .lk .top div { font: 900 62px/1.05 ID; margin-top: 12px; }
.lk .bt { padding: 26px 40px; font: 700 34px ID; color: #6a6f8f; }
.tap { position: absolute; width: 130px; height: 130px; border-radius: 50%; background: rgba(255,255,255,.35); border: 5px solid #fff; z-index: 5; visibility: hidden; }
#ui { background: radial-gradient(110% 80% at 50% 30%, #ffe3d6 0%, #fff4e6 60%); }
#ph { position: absolute; left: 230px; top: 300px; width: 620px; height: 1270px; border-radius: 86px; background: var(--ink); padding: 22px; box-shadow: 0 50px 110px rgba(27,27,58,.35); }
#scr { position: relative; width: 100%; height: 100%; border-radius: 66px; overflow: hidden; background: #fff; }
.sx { position: absolute; inset: 0; padding: 120px 44px 40px; visibility: hidden; background: #fff; }
.sx .h { font: 900 30px ID; letter-spacing: .2em; color: var(--co); }
.sx .t { margin-top: 18px; font: 900 58px/1.05 ID; letter-spacing: -.02em; }
.chips { margin-top: 40px; display: flex; flex-wrap: wrap; gap: 18px; }
.chips b { padding: 20px 30px; border-radius: 999px; background: #f2eef8; font: 700 34px ID; }
.chips b.on, .rw.on, .sl b.on { background: var(--co); color: #fff; }
.rw { margin-top: 22px; padding: 34px 30px; border-radius: 28px; background: #f2eef8; font: 700 38px ID; }
.sl { margin-top: 36px; display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.sl b { padding: 30px 0; text-align: center; border-radius: 24px; background: #f2eef8; font: 900 40px ID; }
.map { margin-top: 34px; height: 640px; border-radius: 34px; background: #e9f4ef; position: relative; overflow: hidden; }
.map i { position: absolute; background: #fff; }
.pin { position: absolute; width: 64px; height: 64px; border-radius: 50% 50% 50% 0; transform: rotate(-45deg); background: var(--co); box-shadow: 0 8px 16px rgba(0,0,0,.2); }
.ok { margin-top: 90px; text-align: center; }
.ok i { display: inline-block; width: 170px; height: 170px; border-radius: 50%; background: #2bbf7a; padding: 30px; }
.ok p { margin-top: 40px; font: 700 44px/1.4 ID; }
.utap { position: absolute; width: 110px; height: 110px; border-radius: 50%; background: rgba(255,90,95,.35); border: 4px solid var(--co); z-index: 5; visibility: hidden; }
.lbl { position: absolute; left: 0; right: 0; top: 130px; text-align: center; font: 900 40px ID; letter-spacing: .24em; color: var(--co); }
#op .tt { position: absolute; left: 70px; right: 70px; top: 210px; text-align: center; font: 900 104px/1 ID; letter-spacing: -.03em; }
#op .tt em { font: italic 700 112px SR; color: var(--co); }
.card { position: absolute; left: 70px; right: 70px; height: 300px; border-radius: 56px; display: flex; align-items: center; gap: 40px; padding: 0 50px; color: #fff; visibility: hidden; box-shadow: 0 30px 60px rgba(27,27,58,.18); }
.card .ic { flex: none; width: 170px; height: 170px; border-radius: 50%; background: rgba(255,255,255,.22); padding: 36px; }
.card b { display: block; font: 900 62px/1.05 ID; } .card small { display: block; margin-top: 12px; font: 700 36px ID; opacity: .9; }
#pr { background: var(--bl); color: #fff; }
#pr .ring { position: absolute; border-radius: 50%; border: 3px solid rgba(255,255,255,.14); }
.pm { position: absolute; left: 80px; right: 80px; display: flex; gap: 40px; align-items: flex-start; visibility: hidden; }
.pm .ck { flex: none; width: 140px; height: 140px; border-radius: 50%; background: #2bbf7a; padding: 26px; box-shadow: 0 16px 40px rgba(0,0,0,.2); }
.pm div { font: 900 78px/1.05 ID; letter-spacing: -.02em; } .pm div em { display: block; font: italic 700 70px/1.1 SR; color: #ffc9d4; margin-top: 8px; }
.pic { position: absolute; right: 60px; top: 420px; width: 600px; height: 780px; border-radius: 46px; border-bottom-right-radius: 12px; overflow: hidden; visibility: hidden; border: 10px solid var(--co); transform-origin: 100% 100%; box-shadow: 0 20px 50px rgba(10,20,80,.35); }
.pic img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }
.hrt { position: absolute; width: 120px; height: 120px; visibility: hidden; }
#end { background: radial-gradient(120% 90% at 50% 20%, #9b2c50 0%, var(--bx) 55%, #4d1026 100%); color: #fff4e6; text-align: center; z-index: 50; }
#end .lg { position: absolute; left: 0; right: 0; top: 330px; font: 900 170px ID; letter-spacing: .12em; }
#end .k { position: absolute; left: 60px; right: 60px; top: 560px; font: italic 700 92px/1.05 SR; color: #ffc9d4; }
#end .url { position: absolute; left: 50%; top: 1640px; transform: translateX(-50%); padding: 26px 60px; border-radius: 999px; background: #fff4e6; color: var(--bx); font: 900 60px ID; letter-spacing: .06em; white-space: nowrap; }
#ep { position: absolute; left: 330px; top: 820px; width: 420px; height: 760px; border-radius: 64px; background: #1b1b3a; padding: 16px; box-shadow: 0 40px 90px rgba(0,0,0,.45); }
#ep div { width: 100%; height: 100%; border-radius: 50px; background: linear-gradient(160deg, #ff5a5f, #ffaacb); display: flex; align-items: center; justify-content: center; font: 900 76px ID; letter-spacing: .1em; color: #fff; }
.thermo { position: absolute; left: 50%; top: 430px; margin-left: -70px; width: 140px; height: 760px; }
.thermo .tube { position: absolute; left: 35px; top: 0; width: 70px; height: 620px; border-radius: 35px; background: rgba(255,255,255,.18); border: 6px solid #fff; overflow: hidden; }
.thermo .mer { position: absolute; left: 0; right: 0; bottom: 0; height: 80%; background: #ff5a5f; }
.thermo .bulb { position: absolute; left: 0; top: 590px; width: 140px; height: 140px; border-radius: 50%; background: #ff5a5f; border: 6px solid #fff; }
.deg { position: absolute; left: 0; right: 0; top: 1270px; text-align: center; font: 900 190px ID; color: #fff; letter-spacing: -.04em; }
#scn { position: absolute; inset: 0; visibility: hidden; }
#scn svg.road { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.house { position: absolute; left: 90px; top: 1180px; width: 380px; height: 380px; }
.salon { position: absolute; left: 640px; top: 360px; width: 340px; height: 340px; }
.walker { position: absolute; left: 300px; top: 1120px; width: 70px; height: 70px; border-radius: 50%; background: #fff; box-shadow: 0 0 0 10px rgba(255,255,255,.2); }
.car { position: absolute; left: 0; top: 0; width: 150px; height: 150px; margin: -75px 0 0 -75px; border-radius: 50%; background: #ff5a5f; padding: 32px; box-shadow: 0 0 0 16px rgba(255,90,95,.3), 0 16px 40px rgba(0,0,0,.3); }
.glow { position: absolute; left: 30px; top: 1100px; width: 500px; height: 500px; border-radius: 50%; background: radial-gradient(circle, rgba(255,201,120,.7), rgba(255,170,90,0) 65%); opacity: 0; }
.ht { position: absolute; width: 110px; height: 110px; visibility: hidden; }
.big3 { position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; gap: 22px; visibility: hidden; }
.big3 .ic { width: 300px; height: 300px; border-radius: 50%; padding: 70px; box-shadow: 0 30px 60px rgba(27,27,58,.2); }
.big3 b { font: 900 56px ID; color: var(--ink); }
.prm { position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; gap: 30px; visibility: hidden; }
.prm .ico { width: 380px; height: 380px; }
.prm b { font: 900 70px ID; color: #fff; }
.prm .ck { position: absolute; left: 640px; top: 250px; width: 130px; height: 130px; border-radius: 50%; background: #2bbf7a; padding: 24px; box-shadow: 0 12px 30px rgba(0,0,0,.25); }
#s5 .ph5 { position: absolute; inset: 0; overflow: hidden; } #s5 .ph5 img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }
#s5 .vg { position: absolute; inset: 0; background: radial-gradient(120% 80% at 50% 45%, rgba(0,0,0,0) 55%, rgba(20,20,60,.45) 100%); }
.spk { position: absolute; width: 90px; height: 90px; visibility: hidden; }
.fl { position: absolute; inset: 0; background: #fff; z-index: 45; visibility: hidden; }
"""
    SVH = '<svg class="house" viewBox="0 0 100 100"><path d="M10 48 50 14l40 34v44H10z" fill="#ffc9d4"/><path d="M4 50 50 10l46 40" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><rect x="22" y="56" width="22" height="20" rx="3" fill="#ffd27a" id="win"/><rect x="58" y="60" width="20" height="32" rx="3" fill="#7a1f3d"/><path d="M8 92h84" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M10 47 50 13l40 34" fill="none" stroke="#fff" stroke-width="9" stroke-dasharray="2 9" stroke-linecap="round" opacity=".9"/></svg>'
    SVS = '<svg class="salon" viewBox="0 0 100 100"><rect x="12" y="34" width="76" height="58" rx="4" fill="#c7b8ff"/><path d="M8 34 16 14h68l8 20z" fill="#ff5a5f"/><path d="M8 34c0 6 6 9 10.5 9s10.5-3 10.5-9c0 6 6 9 10.5 9S50 40 50 34c0 6 6 9 10.5 9S71 40 71 34c0 6 6 9 10.5 9S92 40 92 34" fill="#fff"/><rect x="24" y="54" width="24" height="38" rx="3" fill="#2f5bff"/><rect x="56" y="54" width="22" height="18" rx="3" fill="#fff4e6"/></svg>'
    SVB = '<svg class="ico" viewBox="0 0 100 100"><path d="M34 60 24 96l14-8 8 12 8-30zM66 60l10 36-14-8-8 12-8-30z" fill="#ffaacb"/><circle cx="50" cy="42" r="34" fill="#fff"/><circle cx="50" cy="42" r="26" fill="#ff5a5f"/><path d="M50 26l5 10.5 11.5 1.5-8.5 8 2 11.5L50 52l-10 5.5 2-11.5-8.5-8L45 36.5z" fill="#fff"/></svg>'
    SVT = '<svg class="ico" viewBox="0 0 100 100"><path d="M48 8h36a8 8 0 0 1 8 8v36L52 92a6 6 0 0 1-8.5 0L8 56.5a6 6 0 0 1 0-8.5z" fill="#fff"/><circle cx="76" cy="24" r="7" fill="#2f5bff"/><text x="47" y="66" text-anchor="middle" font-family="ID" font-weight="900" font-size="34" fill="#ff5a5f" transform="rotate(-45 47 56)">$</text></svg>'
    HEART = '<path fill="#ff5a5f" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.2 0 3.6 1.3 5.3 3.2 1.7-1.9 3.1-3.2 5.3-3.2 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/>'
    STAR = '<path fill="#fff" d="M12 0c.9 6.5 5.5 11.1 12 12-6.5.9-11.1 5.5-12 12-.9-6.5-5.5-11.1-12-12C6.5 11.1 11.1 6.5 12 0z"/>'
    rnd = random.Random(4)
    snow = lambda p: "".join(f'<div class="snow" id="{p}{k}" style="left:{rnd.uniform(0, 1080):.0f}px;width:{s:.1f}px;height:{s:.1f}px;opacity:{rnd.uniform(.3, .8):.2f};filter:blur({0 if s < 9 else 1.5}px)"></div>' for k in range(36) for s in [rnd.uniform(5, 15)])
    ROAD = "M 280 1290 C 420 1000, 300 800, 560 700 S 760 600, 810 560"
    body = '<div class="sc night" id="s1"><div id="cv">' + snow("a")
    body += '<div id="th"><div class="thermo"><div class="tube"><div class="mer"></div></div><div class="bulb"></div></div><div class="deg" id="dg">−22°</div></div>'
    body += '<div id="scn"><div class="glow"></div><svg class="road" viewBox="0 0 1080 1920"><path id="rd" d="' + ROAD + '" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="12" stroke-dasharray="4 26" stroke-linecap="round"/></svg>'
    body += '%s%s<div class="walker" id="wk"></div><div class="car" id="car">%s</div>' % (SVH, SVS, IC["sc"])
    body += "".join(f'<svg class="ht" id="ht{k}" style="left:{x}px;top:{y}px" viewBox="0 0 24 24">' + HEART + '</svg>' for k, (x, y) in enumerate(((230, 1080), (330, 1030), (150, 1040)))) + '</div></div></div>'
    # scène 2 : réservation
    MAP = "".join(f'<i style="left:{x}px;top:0;width:{w}px;height:100%"></i>' for x, w in ((90, 26), (300, 34), (470, 22))) + "".join(f'<i style="top:{y}px;left:0;height:{h}px;width:100%"></i>' for y, h in ((150, 30), (380, 24), (560, 30)))
    MAP += "".join(f'<div class="pin" id="pn{j}" style="left:{x}px;top:{y}px"></div>' for j, (x, y) in enumerate(((140, 210), (360, 90), (250, 430))))
    SX = [f'<div class="h">KADIO NETWORK</div><div class="t">La coiffure vient à toi</div><div class="map">{MAP}</div>',
          '<div class="h">KADIO NETWORK</div><div class="t">Quelle coiffure ?</div><div class="chips"><b class="on">Knotless</b><b>Twists</b><b>Locs</b><b>Nattes</b><b>Barbier</b><b>Mise en plis</b></div>',
          '<div class="h">KADIO NETWORK</div><div class="t">Où ?</div><div class="rw">Chez ma coiffeuse</div><div class="rw on">À domicile</div><div class="rw">Au salon KADIO</div>',
          '<div class="h">KADIO NETWORK</div><div class="t">Disponibilités</div><div class="sl"><b>9 h</b><b class="on">10 h</b><b>13 h</b><b>15 h</b><b>16 h 30</b><b>18 h</b></div>',
          f'<div class="h">KADIO NETWORK</div><div class="ok"><i>{IC["ok"]}</i><p>Knotless<br>Samedi · 10 h<br>À domicile</p></div>']
    body += '<div class="sc" id="ui"><div id="ph"><div id="scr">' + "".join(f'<div class="sx" id="x{j}">{h}</div>' for j, h in enumerate(SX)) + '<div class="utap" id="utp"></div></div></div></div>'
    CA = [("sc", "Chez ta coiffeuse", "var(--bl)"), ("ho", "À domicile", "var(--co)"), ("st", "Au salon", "var(--vi)")]
    body += '<div class="sc" id="op">' + "".join(f'<div class="big3" id="cd{j}" style="top:{120 + j * 590}px"><div class="ic" style="background:{c}">{IC[i]}</div><b>{e(a)}</b></div>' for j, (i, a, c) in enumerate(CA)) + '</div>'
    body += '<div class="sc" id="pr">' + "".join(f'<div class="ring" style="left:{540 - r}px;top:{960 - r}px;width:{2 * r}px;height:{2 * r}px"></div>' for r in (300, 520, 760, 1000))
    body += f'<div class="prm" id="pm0" style="top:200px">{SVB}<b>Pros formées</b><div class="ck">{IC["ok"]}</div></div>'
    body += f'<div class="prm" id="pm1" style="top:1010px">{SVT}<b>Prix affiché</b><div class="ck">{IC["ok"]}</div></div></div>'
    body += '<div class="sc" id="s5"><div class="ph5"><img src="f1.png"></div><div class="vg"></div>' + "".join(f'<svg class="spk" id="sp{k}" style="left:{x}px;top:{y}px" viewBox="0 0 24 24">{STAR}</svg>' for k, (x, y) in enumerate(((330, 560), (700, 480), (250, 1000), (760, 900), (420, 380)))) + "".join(f'<svg class="ht" id="hx{k}" style="left:{x}px;top:{y}px" viewBox="0 0 24 24">{HEART}</svg>' for k, (x, y) in enumerate(((180, 1500), (820, 1400), (600, 1620)))) + '</div>'
    body += '<div class="fl" id="fl0"></div><div class="sc" id="end"><div class="lg">KADIO</div><div class="k">Votre coiffure,<br>à votre façon.</div><div id="ep"><div>KADIO</div></div><div class="url">KADIO.CA</div></div>'
    js = f"const U = {U}, I1 = {I1}, O = {O}, P = {P}, Fz = {Fz}, TE = {TE}, D0 = {round(DU['i0'], 2)}, XS = {XS}, ROAD = '" + ROAD + "';\n" + """
function snowfall(p, t0, t1, sp) { for (let k = 0; k < 36; k++) { const el = "#" + p + k, v = (90 + (k * 37 % 120)) * (sp || 1), y0 = (k * 211) % 1900, d0 = (1960 - y0) / v, sw = (k % 2 ? 1 : -1) * (20 + k % 30);
  tl.fromTo(el, { y: y0, x: 0 }, { y: 1960, x: sw, duration: d0, ease: "none", immediateRender: t0 === 0 }, t0);
  tl.fromTo(el, { y: -40, x: 0 }, { y: 1960, x: -sw, duration: 2000 / v, ease: "none", repeat: Math.ceil((t1 - t0) / (2000 / v)), immediateRender: false }, t0 + d0); } }
// scène 1 : froid, trajet, la coiffeuse vient à vous
show("#s1", 0, U + .1); snowfall("a", 0, U);
const A = .5 + D0 * .42;
show("#th", 0, A + .3); fin("#th", 0, .6, { opacity: 0, scale: .8 }, { opacity: 1, scale: 1, ease: "back.out(1.8)" });
fin(".thermo .mer", .4, A - .6, { height: "80%", backgroundColor: "#ff5a5f" }, { height: "12%", backgroundColor: "#7fb8ff", ease: "power2.inOut" });
fin(".thermo .bulb", .4, A - .6, { backgroundColor: "#ff5a5f" }, { backgroundColor: "#7fb8ff", ease: "power2.inOut" });
show("#dg", A - 1.0, null); fin("#dg", A - 1.0, .5, { scale: .3, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2.5)" });
cue(.4, "swoosh-wind.wav", .2); cue(A - .3, "fit_tick_domino.wav", .2);
fin("#th", A, .35, { opacity: 1, y: 0 }, { opacity: 0, y: -80, ease: "power2.in" });
show("#scn", A, null); fin("#scn", A, .4, { opacity: 0 }, { opacity: 1 });
fin(".house", A, .6, { scale: 0, transformOrigin: "50% 100%" }, { scale: 1, transformOrigin: "50% 100%", ease: "back.out(1.8)" }); cue(A, "pop-bubble.wav", .18);
fin(".salon", A + .3, .6, { scale: 0, transformOrigin: "50% 100%" }, { scale: 1, transformOrigin: "50% 100%", ease: "back.out(1.8)" }); cue(A + .3, "pop-bubble.wav", .16);
fin("#rd", A + .6, 1.2, { strokeDashoffset: 1600, strokeDasharray: "1600 1600" }, { strokeDashoffset: 0, strokeDasharray: "1600 1600", ease: "power2.inOut" });
tl.set("#rd", { strokeDasharray: "4 26", strokeDashoffset: 0 }, A + 1.85);
show("#wk", A + 1.6, I1 - .1); fin("#wk", A + 1.6, 1.4, { x: 0, y: 0 }, { x: 60, y: -170, ease: "sine.inOut" });
fin("#wk", A + 3.0, .6, { x: 60, y: -170 }, { x: 0, y: 0, ease: "power2.in" }); tl.fromTo("#wk", { rotation: 0 }, { rotation: 6, duration: .06, yoyo: true, repeat: 9, immediateRender: false }, A + 2.9); cue(A + 2.8, "swoosh-wind.wav", .25);
// la coiffeuse arrive
show("#car", I1, null); tl.set("#car", { x: 810, y: 560 }, 0);
fin("#car", I1, .4, { scale: 0 }, { scale: 1, ease: "back.out(3)" }); cue(I1, "pop-bubble.wav", .2);
const C = [[810, 560], [700, 610], [560, 700], [420, 800], [360, 1000], [330, 1150], [290, 1250]];
C.slice(1).forEach(function (c, k) { tl.to("#car", { x: c[0], y: c[1], duration: (U - I1 - 2.0) / 6, ease: "none" }, I1 + .4 + k * (U - I1 - 2.0) / 6); });
cue(I1 + .4, "woosh-air.wav", .16); cue(U - 1.55, "doorbell.wav", .3);
fin(".glow", U - 1.5, .5, { opacity: 0 }, { opacity: 1 }); fin("#win", U - 1.5, .4, { fill: "#ffd27a" }, { fill: "#fff3b0" });
[0, 1, 2].forEach(function (k) { const a = U - 1.3 + k * .15; show("#ht" + k, a, null); fin("#ht" + k, a, .9, { scale: 0, y: 0, opacity: 1 }, { scale: 1, y: -120, opacity: 0, ease: "power2.out" }); });
cue(U - 1.3, "sparkle.wav", .2);
fin("#cv", U - .7, .9, { scale: 1, transformOrigin: "26% 68%" }, { scale: 4, transformOrigin: "26% 68%", ease: "power3.in" }); cue(U - .5, "whoosh-cine.wav", .2);
// scène 2 : réservation
show("#ui", U - .3, O + .5); fin("#ui", U - .3, .4, { opacity: 0 }, { opacity: 1, ease: "sine.inOut" });
fin("#ph", U, .8, { y: 1700, rotation: 8 }, { y: 0, rotation: 0, ease: "power3.out" });
fin("#ph", U + .8, O - U - .8, { scale: 1 }, { scale: 1.06, ease: "sine.inOut" });
const TP = [[240, 330], [110, 470], [300, 600], [440, 610]];
XS.forEach(function (a, j) { show("#x" + j, a, j < 4 ? XS[j + 1] : O + .5); if (j) { fin("#x" + j, a, .35, { x: 520 }, { x: 0, ease: "power3.out" }); cue(a, "click.wav", .25); } });
for (let j = 0; j < 3; j++) { fin("#pn" + j, U + .9 + j * .25, .4, { scale: 0, y: -40 }, { scale: 1, y: 0, ease: "back.out(2.6)" }); cue(U + .9 + j * .25, "pop-bubble.wav", .1); }
TP.forEach(function (p, j) { const a = XS[j + 1] - .45; tl.set("#utp", { left: p[0], top: p[1] }, a); show("#utp", a, a + .4); fin("#utp", a, .4, { scale: .4, opacity: 1 }, { scale: 1.3, opacity: 0, ease: "power2.out" }); });
cue(XS[4], "notif-positive.wav", .22); fin(".ok i", XS[4], .5, { scale: 0, rotation: -40 }, { scale: 1, rotation: 0, ease: "back.out(2.4)" });
// scène 3 : trois lieux
show("#op", O, P + .5); fin("#op", O, .5, { clipPath: "circle(0% at 50% 50%)" }, { clipPath: "circle(80% at 50% 50%)", ease: "power3.inOut" }); cue(O, "whoosh-fast.wav", .18);
[O + .2, O + 1.75, O + 3.4].forEach(function (a, j) { show("#cd" + j, a, null); fin("#cd" + j + " .ic", a, .6, { scale: 0, rotation: -120 }, { scale: 1, rotation: 0, ease: "back.out(2)" }); fin("#cd" + j + " b", a + .25, .4, { opacity: 0, y: 30 }, { opacity: 1, y: 0 }); cue(a, "pop-bubble.wav", .2); });
fin("#op .ic", O + 4.6, .35, { scale: 1 }, { scale: 1.08, yoyo: true, repeat: 1, stagger: .15, ease: "sine.inOut" });
// scène 4 : promesses
show("#pr", P, Fz + .5); fin("#pr", P, .45, { y: 1920 }, { y: 0, ease: "power3.out" }); cue(P, "whoosh-cine.wav", .18);
tl.fromTo("#pr .ring", { scale: .6, opacity: 0 }, { scale: 1.1, opacity: 1, duration: Fz - P, stagger: .4, ease: "sine.out", immediateRender: false }, P);
[P + .3, P + 3.9].forEach(function (a, j) { show("#pm" + j, a, null); fin("#pm" + j + " .ico", a, .7, { scale: 0, rotation: j ? 40 : -40 }, { scale: 1, rotation: 0, ease: "back.out(2)" });
  fin("#pm" + j + " b", a + .3, .4, { opacity: 0, y: 30 }, { opacity: 1, y: 0 });
  fin("#pm" + j + " .ck", a + .8, .5, { scale: 0 }, { scale: 1, ease: "back.out(3)" }); cue(a, "woosh-air.wav", .14); cue(a + .8, "notif-positive.wav", .18); });
tl.fromTo("#pm1 .ico", { rotation: 0 }, { rotation: 8, duration: .5, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, P + 4.6);
// scène 5 : résultat
show("#s5", Fz, TE + .4); fin("#s5", Fz, .6, { clipPath: "circle(0% at 50% 45%)" }, { clipPath: "circle(85% at 50% 45%)", ease: "power3.inOut" }); cue(Fz, "whoosh-cine.wav", .2);
kb("#s5 img", Fz, TE - Fz + .4, { scale: 1.2 }, { scale: 1.02 });
[0, 1, 2, 3, 4].forEach(function (k) { const a = Fz + .9 + k * .45; show("#sp" + k, a, a + 1.2); fin("#sp" + k, a, 1.2, { scale: 0, rotation: 0, opacity: 1 }, { keyframes: [{ scale: 1, rotation: 90, duration: .5 }, { scale: 0, rotation: 180, opacity: 0, duration: .7 }] }); });
cue(Fz + .9, "sparkle.wav", .2);
[0, 1, 2].forEach(function (k) { const a = TE - 2.2 + k * .2; show("#hx" + k, a, null); fin("#hx" + k, a, 1.4, { scale: 0, y: 0, opacity: 1 }, { scale: 1.2, y: -260, opacity: 0, ease: "power2.out" }); });
cue(TE - 2.2, "pop-bubble.wav", .18);
// fin
show("#fl0", TE - .12, TE + .25); fin("#fl0", TE - .12, .37, { opacity: 0 }, { opacity: 0, keyframes: [{ opacity: .9, duration: .12 }, { opacity: 0, duration: .25 }] });
show("#end", TE, null); fin("#end", TE, .4, { opacity: 0 }, { opacity: 1 }); cue(TE, "whoosh-cine.wav", .22);
fin("#end .lg", TE + .2, .7, { opacity: 0, letterSpacing: ".5em" }, { opacity: 1, letterSpacing: ".12em", ease: "power3.out" }); cue(TE + .2, "bass.wav", .28);
fin("#end .k", TE + .8, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" });
fin("#ep", TE + 1.2, .9, { y: 700, rotation: -8, opacity: 0 }, { y: 0, rotation: -3, opacity: 1, ease: "power3.out" }); cue(TE + 1.2, "woosh-air.wav", .16);
fin("#end .url", TE + 2.2, .5, { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(TE + 2.2, "pop-bubble.wav", .22);
"""
    open(os.path.join(D, "index.html"), "w").write(page("La coiffure change au Québec — motion design", css, body, js, T, ("m699", 0.6)))
elif F.startswith("ed_"):
    # Série KADIO Network en style éditorial (même voix off que sn_*) : découpes N&B, accent rouge, typo cinétique mot à mot
    import sys as _s, soundfile as sf
    SN = os.path.join(R, "..", "serie_network"); _s.path.insert(0, SN); import edito
    sid = F[3:]; spec = json.load(open(os.path.join(SN, "scripts.json")))[sid]; durs = []
    for i in range(len(spec["lignes"])):
        w = os.path.join(SN, "vo", f"{sid}_{i}_v.wav"); shutil.copy(w, os.path.join(D, f"l{i}.wav")); durs.append(sf.info(w).duration)
    for f in os.listdir(os.path.join(SN, "edimg")): shutil.copy(os.path.join(SN, "edimg", f), os.path.join(D, f))
    css, body, js, VO, T = edito.build(sid, spec, durs, json.load(open(os.path.join(SN, "mots.json"))))
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    json.dump([[round(T - 4.3, 2), round(T - 3.4, 2)]], open(os.path.join(D, "drop.json"), "w"))  # coupure de musique avant le logo
    open(os.path.join(D, "index.html"), "w").write(page("KADIO Network — " + spec["titre"], css, body, js, T, ("m699", 0.6)))
elif F.startswith("ve_"):
    # Style « interface lumineuse » (modèle mc-visuals) : musique + bruitages, pas de voix off
    import sys as _s
    VE = os.path.join(R, "..", "verre"); _s.path.insert(0, VE); import verre, verre_spec
    sid = F[3:]; spec = verre_spec.SPEC[sid]
    shutil.copytree(os.path.join(VE, "clips"), os.path.join(D, "clips"), dirs_exist_ok=True)
    for f in os.listdir(os.path.join(R, "..", "noir_orange", "photos")): shutil.copy(os.path.join(R, "..", "noir_orange", "photos", f), os.path.join(D, "photos", f))
    css, body, js, T = verre.build(spec)
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Coiffure — " + spec["titre"], css, body, js, T, ("m989", 0.29)))
elif F.startswith("vi_"):
    # Style « vitrine » (fond clair, objet qui se transforme) : musique + bruitages, pas de voix off
    import sys as _s
    VI = os.path.join(R, "..", "vitrine"); _s.path.insert(0, VI); import vitrine, vitrine_spec
    sid = F[3:]; spec = vitrine_spec.SPEC[sid]
    shutil.copytree(os.path.join(VI, "cut"), os.path.join(D, "cut"), dirs_exist_ok=True)
    css, body, js, T = vitrine.build(spec)
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Coiffure — " + spec["titre"], css, body, js, T, ("m1068", 0.07)))
elif F.startswith("kx_"):
    # KadioCard « musique seule » : styles showreel / lecteur / assistant (montage/kcstyles)
    import sys as _s
    KX = os.path.join(R, "..", "kcstyles"); _s.path.insert(0, KX); import kcstyles, kc_spec
    sid = F[3:]; spec = kc_spec.SPEC[sid]; fn, mus = kcstyles.BUILD[spec["style"]]
    os.makedirs(os.path.join(D, "img"), exist_ok=True)
    for pre, dd in (("kcv_", "kcviral/img"), ("kcs_", "kcserie/img")):
        for f in os.listdir(os.path.join(R, "..", dd)):
            if f.endswith(".png"): shutil.copy(os.path.join(R, "..", dd, f), os.path.join(D, "img", pre + f))
    css, body, js, T = fn(spec)
    json.dump([], open(os.path.join(D, "vo.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("KadioCard — " + spec["titre"], css, body, js, round(T, 2), mus))
elif F.startswith("ke_"):
    # KadioCard en style « éditorial / affiche » (moteur serie_network/edito.py, sid k3, k4)
    import sys as _s, soundfile as sf
    SN = os.path.join(R, "..", "serie_network"); KC = os.path.join(R, "..", "kadiocard5"); _s.path.insert(0, SN); _s.path.insert(0, KC)
    import edito, scripts as kcs
    sid = F[3:]; spec = kcs.E[sid]; durs = []
    for i in range(len(spec["lignes"])):
        w = os.path.join(KC, "vo", f"{sid}_{i}_v.wav"); shutil.copy(w, os.path.join(D, f"l{i}.wav")); durs.append(sf.info(w).duration)
    for dd in (os.path.join(SN, "edimg"), os.path.join(R, "..", "vitrine", "cut")):
        for f in os.listdir(dd):
            if f.endswith((".png", ".jpg")) and (dd.endswith("edimg") or f.startswith("kc_")): shutil.copy(os.path.join(dd, f), os.path.join(D, f))
    css, body, js, VO, T = edito.build(sid, spec, durs, json.load(open(os.path.join(KC, "mots.json"))))
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    json.dump([[round(T - 4.3, 2), round(T - 3.4, 2)]], open(os.path.join(D, "drop.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("KadioCard — " + spec["titre"], css, body, js, T, ("m699", 0.6)))
elif F.startswith("kv_"):
    # KadioCard en style « violet » (voix off + typo cinétique)
    import sys as _s, soundfile as sf
    PV = os.path.join(R, "..", "violet"); KC = os.path.join(R, "..", "kadiocard5"); _s.path.insert(0, PV); _s.path.insert(0, KC)
    import violet, scripts as kcs
    sid = F[3:]; spec = kcs.V[sid]; mo = json.load(open(os.path.join(KC, "mots.json"))); durs = []
    for i in range(len(spec["l"])):
        w = os.path.join(KC, "vo", f"{sid}_{i}_v.wav"); shutil.copy(w, os.path.join(D, f"l{i}.wav")); durs.append(sf.info(w).duration)
    shutil.copytree(os.path.join(R, "..", "vitrine", "cut"), os.path.join(D, "cut"), dirs_exist_ok=True)
    spec = dict(spec, wm1="KadioCard", wm2="kadiocard.org")
    css, body, js, VO, T = violet.build(spec, durs, [mo[f"{sid}_{i}"] for i in range(len(durs))])
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("KadioCard — " + spec["titre"], css, body, js, T, ("m699", 0.6)))
elif F.startswith("pv_"):
    # Style « violet » (voix off + typographie cinétique, cartes violettes) : Kadio Coiffure
    import sys as _s, soundfile as sf
    PV = os.path.join(R, "..", "violet"); _s.path.insert(0, PV); import violet, scripts as pvs
    sid = F[3:]; spec = pvs.S[sid]; mo = json.load(open(os.path.join(PV, "mots.json"))); durs = []
    for i in range(len(spec["l"])):
        w = os.path.join(PV, "vo", f"{sid}_{i}_v.wav"); shutil.copy(w, os.path.join(D, f"l{i}.wav")); durs.append(sf.info(w).duration)
    shutil.copytree(os.path.join(R, "..", "vitrine", "cut"), os.path.join(D, "cut"), dirs_exist_ok=True)
    css, body, js, VO, T = violet.build(spec, durs, [mo[f"{sid}_{i}"] for i in range(len(durs))])
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Coiffure — " + spec["titre"], css, body, js, T, ("m699", 0.6)))
elif F.startswith("no_"):
    # Style « noir & orange » (référence TikTok « long discours ») : Kadio Coiffure
    import sys as _s, soundfile as sf, subprocess
    NO = os.path.join(R, "..", "noir_orange"); _s.path.insert(0, NO); import noir
    sid = F[3:]; spec = json.load(open(os.path.join(NO, "scripts.json")))[sid]; durs = []
    mo = json.load(open(os.path.join(NO, "mots.json")))
    for i in range(len(spec["lignes"])):
        w = os.path.join(NO, "vo", f"{sid}_{i}_v.wav"); o = os.path.join(D, f"l{i}.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", "atempo=1.15", o], check=True); durs.append(sf.info(o).duration)
    mo = {k: [[x[0], x[1] / 1.15, x[2] / 1.15] for x in v] for k, v in mo.items()}  # voix accélérée de 15 %
    _s.path.insert(0, os.path.join(R, "..", "serie_network")); import edito
    toks = [edito.tokens(spec["lignes"][i][0], mo[f"{sid}_{i}"]) for i in range(len(durs))]
    for f in os.listdir(os.path.join(NO, "photos")): shutil.copy(os.path.join(NO, "photos", f), os.path.join(D, "photos", f))
    import serie_spec, serie
    if sid in serie_spec.SPEC: css, body, js, VO, T = serie.build(durs, toks, serie_spec.SPEC[sid])
    else: css, body, js, VO, T = noir.build(durs, toks)
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    json.dump([[round(T - 3.9, 2), round(T - 3.5, 2)]], open(os.path.join(D, "drop.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Coiffure — " + spec["titre"], css, body, js, T, ("m623", 0.0)))
elif F.startswith("sa_"):
    # Série salon Kadio Coiffure (10 vidéos) en style éditorial : services, prix et Club Kadio
    import sys as _s, soundfile as sf
    SN = os.path.join(R, "..", "serie_network"); SA = os.path.join(R, "..", "serie_salon"); _s.path.insert(0, SN); import edito
    sid = F[3:]; spec = json.load(open(os.path.join(SA, "scripts.json")))[sid]; durs = []
    for i in range(len(spec["lignes"])):
        w = os.path.join(SA, "vo", f"{sid}_{i}_v.wav"); shutil.copy(w, os.path.join(D, f"l{i}.wav")); durs.append(sf.info(w).duration)
    for dd in (os.path.join(SN, "edimg"), os.path.join(SA, "img")):
        for f in os.listdir(dd):
            if f.endswith((".png", ".jpg")): shutil.copy(os.path.join(dd, f), os.path.join(D, f))
    css, body, js, VO, T = edito.build(sid, spec, durs, json.load(open(os.path.join(SA, "mots.json"))))
    json.dump(VO, open(os.path.join(D, "vo.json"), "w"))
    json.dump([[round(T - 4.3, 2), round(T - 3.4, 2)]], open(os.path.join(D, "drop.json"), "w"))
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Coiffure — " + spec["titre"], css, body, js, T, ("m699", 0.6)))
elif F.startswith("sn_"):
    # Série KADIO Network (5 vidéos clients, 5 partenaires) en motion design : voix off + animations, texte minimal
    import sys as _s, soundfile as sf
    SN = os.path.join(R, "..", "serie_network"); _s.path.insert(0, SN); import visuels
    sid = F[3:]; spec = json.load(open(os.path.join(SN, "scripts.json")))[sid]; durs = []
    for i in range(len(spec["lignes"])):
        w = os.path.join(SN, "vo", f"{sid}_{i}_v.wav"); shutil.copy(w, os.path.join(D, f"l{i}.wav")); durs.append(sf.info(w).duration)
    css, body, js, TE, VO = visuels.build(sid, spec, durs)
    json.dump(VO, open(os.path.join(D, "vo.json"), "w")); T = round(TE + 4.6, 2)
    open(os.path.join(D, "index.html"), "w").write(page("KADIO Network — " + spec["titre"], css, body, js, T, ("m699", 0.6)))
elif F == "kcdemo":
    # KadioCard — mise en situation : la propriétaire d'Atelier Lumière, de la carte papier perdue au client qui revient ; écrans réels en surimpression, voix off, sous-titres en bas
    import subprocess, re, soundfile as sf
    KV = os.path.join(R, "..", "kcviral"); TXT = json.load(open(os.path.join(KV, "vo", "lignes.json")))
    TXT = [t.replace("kadiocard point org", "kadiocard.org") for t in TXT]
    SC_, t, vo, LINES = [], 0.0, [], []
    for i in range(7):
        w = os.path.join(KV, "vo", f"v{i}.wav"); shutil.copy(w, os.path.join(D, f"v{i}.wav")); d = sf.info(w).duration
        dur = round(max(4.4, d + .8), 2); f = min(1.45, max(1.0, dur / 5.0))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(KV, "vid", f"d{i + 1}.mp4"), "-an", "-vf", f"setpts={f:.3f}*PTS,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,cas=0.35,fps=30,tpad=stop_mode=clone:stop_duration=2", "-t", f"{dur + (.6 if i == 6 else .05):.2f}", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", os.path.join(D, f"d{i}.mp4")], check=True)
        vo.append(dict(file=f"v{i}.wav", t=round(t + .3, 2))); LINES.append((round(t + .3, 2), d)); SC_.append((round(t, 2), dur)); t += dur
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    TE = round(t, 2); T = round(TE + 4.6, 2)
    SUB = []
    for (t0, d), s_ in zip(LINES, TXT):
        parts = [q.strip() for q in re.split(r"(?<=[,.?:!…])\s+", s_) if q.strip()]; ch = []
        for q in parts:
            w_ = q.split()
            while len(w_) > 6: n = (len(w_) + 1) // 2 if len(w_) <= 12 else 6; ch.append(" ".join(w_[:n])); w_ = w_[n:]
            ch.append(" ".join(w_))
        tot = sum(len(c) for c in ch); a0 = t0
        for c in ch: dd = d * len(c) / tot; SUB.append((round(a0, 2), round(a0 + dd, 2), c)); a0 += dd
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: SR; src: url(fonts/bodoni-moda-latin-700-italic.woff2); font-weight: 700; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; --bx: #5a0d18; --cr: #f3d9a4; }
.v { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
#shade { position: absolute; inset: 0; z-index: 5; background: linear-gradient(180deg, rgba(0,0,0,.45), rgba(0,0,0,0) 22%, rgba(0,0,0,0) 62%, rgba(0,0,0,.55)); }
#tag { position: absolute; left: 50%; top: 90px; transform: translateX(-50%); z-index: 21; font: 700 28px ID; letter-spacing: .32em; color: rgba(255,255,255,.9); white-space: nowrap; }
.step { position: absolute; left: 50%; top: 150px; transform: translateX(-50%); z-index: 22; visibility: hidden; padding: 14px 30px; border-radius: 999px; background: rgba(90,13,24,.92); color: #fff; font: 900 40px ID; white-space: nowrap; box-shadow: 0 10px 40px rgba(0,0,0,.35); }
.step i { font-style: normal; color: var(--cr); margin-right: 14px; }
.ov { position: absolute; left: 50%; top: 250px; width: 600px; margin-left: -300px; z-index: 20; visibility: hidden; }
.cardk { border-radius: 34px; padding: 34px 36px; background: radial-gradient(130% 120% at 85% 0%, #a3364a 0%, #6b1020 45%, #3a0710 100%); box-shadow: 0 30px 80px rgba(0,0,0,.45); position: relative; overflow: hidden; }
.cardk:after { content: ""; position: absolute; right: -70px; top: -90px; width: 260px; height: 260px; border-radius: 50%; background: rgba(255,255,255,.14); }
.cardk .b { font: 700 22px SR; font-style: normal; letter-spacing: .28em; color: #fff; } .cardk .b em { color: var(--cr); font-style: normal; }
.cardk .n { font: italic 700 58px/1.1 SR; margin: 26px 0 18px; }
.cardk .vi { font: 700 26px ID; letter-spacing: .14em; }
.dots { display: flex; gap: 12px; margin: 14px 0 8px; } .dots span { width: 40px; height: 40px; border-radius: 50%; border: 3px solid rgba(255,255,255,.6); }
.dots span.on { background: var(--cr); border-color: var(--cr); }
.cardk small { font: 700 24px ID; color: rgba(255,255,255,.85); }
.form { margin-top: 18px; border-radius: 30px; padding: 30px 34px; background: #fbf6ee; color: #2a0a10; box-shadow: 0 30px 80px rgba(0,0,0,.35); }
.form h4 { margin: 0 0 18px; font: 700 38px/1.15 SR; font-style: normal; }
.form .f { margin: 12px 0; padding: 18px 22px; border-radius: 16px; background: #fff; border: 2px solid #eadfcf; font: 700 28px ID; color: #8a7a70; }
.form .f.ok { color: #2a0a10; }
.form .go { margin-top: 18px; padding: 22px; border-radius: 999px; background: #6b1020; color: #fff; text-align: center; font: 900 28px ID; }
.added { margin-top: 18px; padding: 20px 26px; border-radius: 22px; background: #fff; color: #1f7a3a; font: 900 32px ID; text-align: center; box-shadow: 0 20px 60px rgba(0,0,0,.3); }
.notif { padding: 26px 28px; border-radius: 34px; background: rgba(250,250,250,.95); color: #111; display: flex; gap: 22px; align-items: flex-start; box-shadow: 0 30px 80px rgba(0,0,0,.4); }
.notif .ic { flex: none; width: 76px; height: 76px; border-radius: 18px; background: #6b1020; color: var(--cr); font: 900 30px ID; display: flex; align-items: center; justify-content: center; }
.notif .h { font: 900 28px ID; color: #444; } .notif .m { font: 700 32px/1.25 ID; margin-top: 6px; }
.note { margin-top: 14px; text-align: center; font: 700 22px ID; color: rgba(255,255,255,.85); text-shadow: 0 2px 10px rgba(0,0,0,.7); }
.dash { border-radius: 34px; padding: 30px 32px; background: #fbf6ee; color: #2a0a10; box-shadow: 0 30px 80px rgba(0,0,0,.4); }
.dash h4 { margin: 0 0 20px; font: 900 32px ID; } .dash h4 em { font: italic 700 32px SR; color: #6b1020; }
.dash .r { display: flex; align-items: center; gap: 18px; margin: 16px 0; font: 700 28px ID; }
.dash .r span { width: 210px; } .dash .r div { height: 34px; border-radius: 12px; background: linear-gradient(90deg, #6b1020, #a3364a); transform-origin: 0 50%; }
.paper { font: 900 110px/1.05 ID; text-align: center; text-shadow: 0 8px 40px rgba(0,0,0,.6); } .paper em { display: block; font: italic 700 96px SR; color: var(--cr); }
.sb { position: absolute; left: 40px; right: 40px; bottom: 300px; text-align: center; z-index: 30; visibility: hidden; }
.sb span { display: inline-block; padding: 16px 28px; border-radius: 24px; background: rgba(0,0,0,.62); border: 3px solid var(--cr); font: 900 48px/1.15 ID; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 40; background: radial-gradient(120% 90% at 25% 15%, #8e1a2a 0%, #5a0d18 50%, #24050a 100%); }
#end .lg { position: absolute; left: 0; right: 0; top: 380px; text-align: center; font: 900 44px ID; letter-spacing: .34em; }
#end .k { position: absolute; left: 70px; right: 70px; top: 470px; text-align: center; font: italic 700 112px/1.02 SR; color: var(--cr); }
#end .pr { position: absolute; left: 60px; right: 60px; top: 800px; display: flex; gap: 18px; }
#end .pr div { flex: 1; padding: 26px 0; border-radius: 26px; background: #fff; color: #5a0d18; text-align: center; font: 900 44px/1.15 ID; }
#end .pr small { display: block; font: 700 24px ID; color: #8a3040; }
#end .p1 { position: absolute; left: 0; right: 0; top: 1010px; text-align: center; font: 700 28px ID; color: rgba(255,255,255,.8); }
#end .c { position: absolute; left: 50%; top: 1110px; transform: translateX(-50%); padding: 30px 70px; border-radius: 999px; background: #fff; color: #5a0d18; font: 900 62px ID; white-space: nowrap; }
#end .m { position: absolute; left: 0; right: 0; top: 1300px; text-align: center; font: 700 24px ID; color: rgba(255,255,255,.65); }
"""
    CARD = lambda n_on: '<div class="cardk"><div class="b">KADIO <em>CARD</em></div><div class="n">Atelier Lumière</div><div class="vi">' + f"{n_on} / 8 VISITES" + '</div><div class="dots">' + "".join(f'<span class="{"on" if j < n_on else ""}" id="dt{j}"></span>' for j in range(8)) + '</div><small>Soin offert</small></div>'
    OV = [
     '<div class="paper">Carte papier<em>= carte perdue.</em></div>',
     '',
     '<div class="form" id="frm"><h4>Recevez votre carte et vos rappels</h4><div class="f ok">Nadia</div><div class="f">Courriel ou cellulaire</div><div class="go">Continuer vers mon portefeuille</div></div><div class="added" id="add">✓ Carte ajoutée au portefeuille</div>',
     CARD(4),
     '<div class="notif"><div class="ic">KC</div><div><div class="h">Atelier Lumière · maintenant</div><div class="m">C’est le moment de reprendre rendez-vous ✂️</div></div></div><div class="note">Rappels avec l’offre Pro, selon les autorisations de la cliente</div>',
     '<div class="dash"><h4>Ton espace <em>· cette semaine</em></h4><div class="r"><span>Scans</span><div style="width:300px"></div></div><div class="r"><span>Cartes ajoutées</span><div style="width:220px"></div></div><div class="r"><span>Visites</span><div style="width:170px"></div></div></div><div class="note">Données de démonstration</div>',
     '',
    ]
    STEP = ["", "<i>1</i>Elle scanne", "<i>2</i>Ta carte dans son téléphone", "<i>3</i>Fidélité", "<i>4</i>Rappels", "<i>5</i>Ton tableau de bord", ""]
    body = "".join(f'<video id="vd{i}" class="v clip" src="d{i}.mp4" muted playsinline data-start="{a}" data-duration="{round(d + (.6 if i == 6 else 0), 2)}" data-track-index="{i % 2}"></video>' for i, (a, d) in enumerate(SC_))
    body += '<div id="shade"></div><div id="tag">KADIO CARD</div>'
    body += "".join(f'<div class="step" id="st{i}">{h}</div>' for i, h in enumerate(STEP) if h)
    body += "".join(f'<div class="ov" id="ov{i}"' + (' style="top:600px;left:40px;width:1000px;margin-left:0"' if i == 0 else "") + f'>{h}</div>' for i, h in enumerate(OV) if h)
    body += "".join(f'<div class="sb" id="u{i}"><span>{e(c)}</span></div>' for i, (a, b, c) in enumerate(SUB))
    body += '<div id="end"><div class="lg">KADIO CARD</div><div class="k">Crée ta carte.</div><div class="pr"><div>15 $<small>Essentielle /mois</small></div><div>39 $<small>Pro /mois</small></div><div>79 $<small>Premium /mois</small></div></div><div class="p1">1er mois : 94 $ · 268 $ · 458 $</div><div class="c">kadiocard.org</div><div class="m">Fonctions selon l’offre · Données de démonstration</div></div>'
    js = "const SC = " + json.dumps(SC_) + ", SUB = " + json.dumps(SUB) + ", TE = " + str(TE) + ", HAS = " + json.dumps([bool(h) for h in OV]) + ", HST = " + json.dumps([bool(h) for h in STEP]) + ";\n" + """
SC.forEach(function (s, i) { const a = s[0], b = s[0] + s[1];
  if (i) cue(a - .05, "whoosh-fast.wav", .14);
  if (HST[i]) { show("#st" + i, a + .2, b); fin("#st" + i, a + .2, .35, { opacity: 0, y: -20 }, { opacity: 1, y: 0, ease: "back.out(2)" }); }
  if (HAS[i]) { show("#ov" + i, a + .5, b); fin("#ov" + i, a + .5, .5, { opacity: 0, y: 60, scale: .92 }, { opacity: 1, y: 0, scale: 1, ease: "back.out(1.8)" }); cue(a + .5, i === 4 ? "notif-positive.wav" : "pop-bubble.wav", .25); }
});
// formulaire puis carte ajoutée
show("#add", SC[2][0] + 2.4, SC[2][0] + SC[2][1]); fin("#add", SC[2][0] + 2.4, .4, { opacity: 0, scale: .8 }, { opacity: 1, scale: 1, ease: "back.out(2.5)" }); cue(SC[2][0] + 2.4, "notif-positive.wav", .25);
// tampon de la visite du jour
fin("#ov3 #dt3", SC[3][0] + 1.6, .35, { scale: 2.2, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(3)" }); cue(SC[3][0] + 1.6, "pop-bubble.wav", .3);
// barres du tableau de bord
fin("#ov5 .r div", SC[5][0] + .9, .7, { scaleX: 0 }, { scaleX: 1, stagger: .18, ease: "power3.out" });
SUB.forEach(function (s, i) { show("#u" + i, s[0], s[1]); fin("#u" + i + " span", s[0], .16, { scale: .88, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2.5)" }); });
fin("#tag", .1, .5, { opacity: 0 }, { opacity: 1 });
show("#end", TE, null); fin("#end", TE, .45, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", ease: "power4.inOut" }); cue(TE, "whoosh-cine.wav", .28);
fin("#end .lg", TE + .3, .4, { opacity: 0 }, { opacity: 1 });
fin("#end .k", TE + .4, .5, { opacity: 0, scale: 1.15, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .4, "bass.wav", .3);
fin("#end .pr div", TE + .9, .4, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .14, ease: "back.out(2)" }); cue(TE + .9, "pop-bubble.wav", .22);
fin("#end .p1", TE + 1.4, .4, { opacity: 0 }, { opacity: 1 });
fin("#end .c", TE + 1.6, .5, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, ease: "back.out(2.2)" });
fin("#end .m", TE + 2.0, .4, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("KadioCard, mise en situation", css, body, js, T, ("m587", 0)))
elif F == "mur":
    # Mise en scène animée « Le mur » (Kadio Network, recrutement partenaires) : scènes générées + dialogues + cartes
    import subprocess
    MD = os.path.join(R, "..", "mur")
    shutil.copytree(os.path.join(MD, "img"), os.path.join(D, "img"), dirs_exist_ok=True)
    VO = json.load(open(os.path.join(MD, "vo", "choix.json")))  # {"l1": "l1_7.wav", ...}
    for f in VO.values(): shutil.copy(os.path.join(MD, "vo", f), D)
    dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(D, f)]).strip())
    # scènes : (id, image, début, fin, zoom de, à, origine)
    SC = [("a", "s1", 0, 3.7, 1.0, 1.1, "50% 45%"), ("b", "s2", 3.7, 7.1, 1.08, 1.0, "65% 35%"), ("c", "s3", 7.1, 10.2, 1.0, 1.14, "45% 30%"),
          ("d", "s4", 10.2, 14.6, 1.0, 1.0, "50% 55%"), ("e", "s5", 14.6, 17.8, 1.15, 1.0, "45% 40%"),
          ("f", "s6", 17.8, 22.0, 1.0, 1.12, "60% 55%"), ("g", "s7", 22.0, 25.2, 1.0, 1.16, "45% 30%"), ("h", "s8", 25.2, 30.4, 1.08, 1.0, "60% 50%"),
          ("i", "s9", 30.4, 36.2, 1.0, 1.1, "55% 55%"), ("j", "s9", 36.2, 38.6, 1.75, 1.9, "24% 30%")]
    T = 43.6
    L1 = .45; L2 = 3.9; L3 = 31.5; L4 = L3 + dur(VO["l3"]) + .35
    vo = [dict(file=VO["l1"], t=L1), dict(file=VO["l2"], t=L2), dict(file=VO["l3"], t=L3), dict(file=VO["l4"], t=L4)]
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    # sous-titres façon référence : courts, au centre, en majuscules
    SUB = [(L1, L1 + dur(VO["l1"]) + .2, "Regarde… juste deux minutes."), (L2, L2 + 1.25, "Encore tes cheveux ?"), (L2 + 1.25, L2 + dur(VO["l2"]) + .25, "Ça paye pas, ça."),
           (L3, L3 + dur(VO["l3"]) + .2, "C'est quoi, ça ?"), (L4, L4 + dur(VO["l4"]) + .4, "Ma première cliente.")]
    NAR = [(18.3, 21.8, "23 h. Elle coiffe tout le quartier…"), (20.0, 21.8, "…gratuitement."), (22.3, 25.0, "Et si ton talent avait une adresse ?"),
           (36.5, 38.5, "Prends ta vie en main.")]
    # musique : émotion (614) puis espoir (32) à partir du téléphone
    mus = os.path.join(R, "music", "mur_mus.mp3")
    LIB = os.path.join(R, "..", "..", "bibliotheque", "musiques")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(LIB, "m614.mp3"), "-i", os.path.join(LIB, "m32.mp3"), "-filter_complex",
                    "[0]atrim=0:23,asetpts=N/SR/TB[a];[1]atrim=0:30,asetpts=N/SR/TB[b];[a][b]acrossfade=d=2.2:c1=tri:c2=tri", "-b:a", "192k", mus], check=True)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: CI; src: url(fonts/cormorant-garamond-latin-600-italic.woff2); font-weight: 600; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; }
.sc { position: absolute; inset: 0; overflow: hidden; visibility: hidden; }
.sc img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
#sd { z-index: 3; } #sd0 { z-index: 2; }
.cool { position: absolute; inset: 0; background: rgba(20,40,90,.0); mix-blend-mode: multiply; z-index: 20; pointer-events: none; }
.sub { position: absolute; left: 70px; right: 70px; top: 1150px; text-align: center; font: 900 66px/1.12 ID; text-transform: uppercase; letter-spacing: -.01em;
  text-shadow: 0 0 22px rgba(0,0,0,.75), 0 4px 14px rgba(0,0,0,.9); visibility: hidden; z-index: 30; }
.nar { position: absolute; left: 70px; right: 70px; top: 1290px; text-align: center; font: italic 600 74px/1.1 CI; color: #f3d48a;
  text-shadow: 0 0 26px rgba(0,0,0,.8), 0 3px 10px rgba(0,0,0,.9); visibility: hidden; z-index: 30; }
#n2 { top: 1700px; }
.nar .w, .sub .w { display: inline-block; margin: 0 .12em; }
#ui { position: absolute; left: 160px; top: 260px; width: 760px; height: 1400px; border-radius: 70px; background: #0e0c09; border: 10px solid #1f1c17; box-shadow: 0 40px 120px rgba(0,0,0,.7), 0 0 0 2px #3a3326; overflow: hidden; visibility: hidden; z-index: 15; }
#ui .top { padding: 70px 54px 28px; font: 900 30px ID; letter-spacing: .34em; color: #B8922A; }
#ui .ttl { padding: 0 54px; font: 900 76px/1 ID; letter-spacing: -.03em; color: #f3ebdd; }
#ui .ttl em { display: block; font: italic 600 80px/1.1 CI; color: #d9b45a; }
#ui .row { margin: 22px 54px 0; padding: 26px 30px; border-radius: 26px; background: #1b1812; border: 2px solid #2f2a20; display: flex; align-items: center; gap: 22px; font: 700 36px ID; color: #f3ebdd; }
#ui .row b { width: 56px; height: 56px; border-radius: 50%; background: #B8922A; color: #0e0c09; display: grid; place-items: center; font: 900 30px ID; flex: none; }
#ui .btn { margin: 46px 54px 0; padding: 32px; border-radius: 999px; background: #B8922A; color: #0e0c09; text-align: center; font: 900 42px ID; }
#notif { position: absolute; left: 60px; right: 60px; top: 120px; padding: 30px 34px; border-radius: 40px; background: rgba(28,26,22,.88); backdrop-filter: blur(20px);
  display: flex; gap: 26px; align-items: center; visibility: hidden; z-index: 35; box-shadow: 0 20px 60px rgba(0,0,0,.5); border: 2px solid rgba(184,146,42,.6); }
#notif .ic { width: 96px; height: 96px; border-radius: 24px; background: #B8922A; color: #0e0c09; display: grid; place-items: center; font: 900 54px ID; flex: none; }
#notif .t1 { font: 700 28px ID; color: #c9bfae; letter-spacing: .02em; } #notif .t2 { font: 900 42px ID; color: #fff; margin-top: 4px; } #notif .t3 { font: 700 32px ID; color: #e6d7b3; margin-top: 2px; }
.pill { position: absolute; left: 50%; transform: translateX(-50%); padding: 20px 44px; border-radius: 999px; background: rgba(10,9,7,.72); border: 3px solid #B8922A; font: 900 54px ID; white-space: nowrap; visibility: hidden; z-index: 30; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 50; background: radial-gradient(90% 60% at 50% 42%, #2a2111 0%, #0e0c09 62%, #070605 100%); }
#end .k { position: absolute; left: 0; right: 0; top: 470px; text-align: center; font: 900 40px ID; letter-spacing: .5em; color: #B8922A; }
#end .h { position: absolute; left: 60px; right: 60px; top: 560px; text-align: center; font: 900 128px/0.95 ID; letter-spacing: -.045em; color: #f3ebdd; }
#end .h em { display: block; font: italic 600 140px/1.05 CI; color: #d9b45a; letter-spacing: 0; }
#end .tags { position: absolute; left: 0; right: 0; top: 1000px; text-align: center; font: 700 36px ID; letter-spacing: .14em; color: #c9bfae; }
#end .c { position: absolute; left: 50%; top: 1160px; transform: translateX(-50%); padding: 32px 62px; border-radius: 999px; background: #B8922A; color: #0e0c09; font: 900 54px ID; white-space: nowrap; }
#end .a { position: absolute; left: 0; right: 0; top: 1340px; text-align: center; font: 700 34px/1.6 ID; color: rgba(243,235,221,.75); }
"""
    Wd = lambda s: " ".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    body = "".join(f'<div class="sc" id="s{k}"><img src="img/{im}.png"></div>' for k, im, *_ in SC)
    body += '<div class="cool"></div>'
    body += """<div id="ui"><div class="top">KADIO NETWORK</div><div class="ttl">Deviens<em>partenaire</em></div>
<div class="row"><b>1</b>Formation en 4 modules</div><div class="row"><b>2</b>Certificat avec code QR</div><div class="row"><b>3</b>Tes réservations dans l'appli</div><div class="row"><b>4</b>Paiement dans l'appli</div><div class="btn">Je postule</div></div>"""
    body += '<div id="notif"><div class="ic">K</div><div><div class="t1">KADIO NETWORK · maintenant</div><div class="t2">Nouvelle réservation</div><div class="t3">Tresses · samedi 10 h</div></div></div>'
    body += "".join(f'<div class="pill" id="p{i}" style="top:{1180 + i * 130}px">{e(s)}</div>' for i, s in enumerate(["Formée.", "Certifiée.", "Payée dans l'appli."]))
    body += "".join(f'<div class="sub" id="u{i}">{Wd(s)}</div>' for i, (a, b, s) in enumerate(SUB))
    body += "".join(f'<div class="nar" id="n{i}"' + (' style="top:1390px"' if i == 1 else "") + f'>{Wd(s)}</div>' for i, (a, b, s) in enumerate(NAR))
    body += """<div id="end"><div class="k">KADIO NETWORK</div><div class="h">Deviens<em>partenaire.</em></div>
<div class="tags">COIFFEUSES · COIFFEURS · BARBIERS</div><div class="c">Commente PARTENAIRE</div><div class="a">Formation · certification · réservations<br>Longueuil · kadiocoiffure.com</div></div>"""
    TE = 38.6
    js = "const SC = " + json.dumps(SC) + ", SUB = " + json.dumps(SUB) + ", NAR = " + json.dumps(NAR) + ", TE = " + str(TE) + ";\n" + """
SC.forEach(function (s) { const p = "#s" + s[0]; show(p, s[2], s[3]); tl.set(p + " img", { transformOrigin: s[6] }, 0);
  kb(p + " img", s[2], s[3] - s[2], { scale: s[4] }, { scale: s[5] }); });
// cuts doux : petit fondu au noir sur les changements de lieu
[[17.8, .35], [25.2, .3]].forEach(function (c) { fin("#s" + (c[0] === 17.8 ? "f" : "h"), c[0], c[1], { opacity: 0 }, { opacity: 1 }); });
// le mur : monte en trois coups depuis la table, avec secousses
tl.set("#sd", { transformOrigin: "50% 60%", scale: 1.32 }, 0); tl.to("#sd", { scale: 1.12, duration: 1.4, ease: "power2.out" }, 14.6 - 4.4 + 2.6);
[[10.3, 1.32], [11.0, 1.22], [11.7, 1.12]].forEach(function (w, i) { tl.to("#sd", { scale: w[1], duration: .22, ease: "power4.out" }, w[0]);
  tl.fromTo("#sd img", { x: 0, y: 0 }, { keyframes: [{ x: -14, y: 8 }, { x: 11, y: -6 }, { x: -6, y: 4 }, { x: 0, y: 0 }], duration: .32, immediateRender: false }, w[0] + .2);
  cue(w[0] + .18, "pierre.wav", .9 - i * .1); cue(w[0] + .18, "cut_hit_sub.wav", .35); });
tl.fromTo(".cool", { backgroundColor: "rgba(20,40,90,0)" }, { backgroundColor: "rgba(30,55,120,.32)", duration: 1.2, immediateRender: false }, 11.0);
tl.to(".cool", { backgroundColor: "rgba(20,40,90,0)", duration: .4 }, 17.8);
cue(7.1, "woosh-air.wav", .2); cue(14.6, "whoosh-cine.wav", .22); cue(17.8, "woosh-air.wav", .18);
// écran Kadio Network
show("#ui", 23.0, 25.2); fin("#ui", 23.0, .6, { y: 900, rotation: 6, opacity: 0 }, { y: 0, rotation: 0, opacity: 1, ease: "power4.out" }); cue(23.0, "whoosh-fast.wav", .25);
fin("#ui .row", 23.5, .35, { opacity: 0, x: 60 }, { opacity: 1, x: 0, stagger: .22, ease: "power3.out" }); [0,1,2,3].forEach(function (i) { cue(23.5 + i * .22, "pop-bubble.wav", .14); });
fin("#ui .btn", 24.5, .4, { scale: .6, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2.4)" }); cue(24.5, "click.wav", .3);
// salon : trois mots
[0,1,2].forEach(function (i) { const t = 26.0 + i * 1.1; show("#p" + i, t, 30.2); fin("#p" + i, t, .4, { opacity: 0, y: 40, scale: .8 }, { opacity: 1, y: 0, scale: 1, ease: "back.out(2)" }); cue(t, "pop-long.wav", .2); });
cue(25.2, "sparkle.wav", .2);
// notification
show("#notif", 30.9, 36.0); fin("#notif", 30.9, .55, { y: -320 }, { y: 0, ease: "back.out(1.6)" }); tl.to("#notif", { y: -320, duration: .4, ease: "power2.in" }, 35.6);
cue(30.6, "vibre.wav", .8); cue(30.9, "notif-positive.wav", .45);
fin("#si img", 30.6, .5, { x: 0 }, { keyframes: [{ x: -5 }, { x: 5 }, { x: -3 }, { x: 0 }], ease: "none" });
// sous-titres et narration
function words(p, a, b) { show(p, a, b); fin(p + " .w", a, .22, { opacity: 0, y: 16, scale: 1.1 }, { opacity: 1, y: 0, scale: 1, stagger: .06, ease: "power3.out" }); tl.to(p, { opacity: 0, duration: .2 }, b - .2); tl.set(p, { opacity: 1 }, 0); }
SUB.forEach(function (s, i) { words("#u" + i, s[0], s[1]); });
NAR.forEach(function (s, i) { words("#n" + i, s[0], s[1]); });
// carte de fin
show("#end", TE, null); fin("#end", TE, .6, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .k", TE + .3, .5, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".5em", ease: "power3.out" });
fin("#end .h", TE + .55, .6, { opacity: 0, scale: 1.18, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .55, "bass.wav", .4);
fin("#end .tags", TE + 1.3, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0 }); fin("#end .c", TE + 1.7, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(TE + 1.7, "pop-hard.wav", .25);
fin("#end .a", TE + 2.2, .5, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Network, Le mur", css, body, js, T, ("mur_mus", 0)))
elif F == "mur2":
    # « Le mur », version animée continue : plans Kling + dialogues doublés en français + écrans formation/certificat + carte de fin
    import subprocess
    MD = os.path.join(R, "..", "mur")
    CH = json.load(open(os.path.join(MD, "vo", "choix2.json")))  # {"e1": "e1_7.wav", ...}
    for f in CH.values(): shutil.copy(os.path.join(MD, "vo", f), D)
    shutil.copy(os.path.join(MD, "img", "s8.png"), os.path.join(D, "bg_salon.png"))
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    dur = lambda k: probe(os.path.join(D, CH[k]))
    # séquence : (clé, durée, [(réplique, décalage)], sous-titres)
    SEQ = [("v01", None, [("e1", .05), ("l1", 5.65)]), ("v02", None, [("e2", .3), ("l2", 2.7)]), ("v03", None, []), ("v04", None, [("e3", 1.3)]),
           ("v05", None, [("n1", .25), ("e4", 4.4)]), ("v06", None, [("e5", .1), ("e6", None)]), ("form", 6.2, [("f1", 1.6), ("e7", None)]),
           ("cert", 4.6, [("f2", .35), ("e8", None)]), ("v09", None, [("c1", .9), ("e9", None)]), ("v10", None, [("l3", 1.1), ("e10", None), ("l4", None)]),
           ("v11", None, [])]
    TXT = {"e1": "Regarde, juste deux minutes… c'est une formation pour devenir coiffeuse partenaire.", "l1": "Encore tes cheveux ? Ça paye pas, ça.",
           "e2": "Tu dis toujours ça.", "l2": "Sois réaliste, chérie.", "e3": "Un jour… tu vas voir.", "n1": "Tatie, t'es la meilleure ! Tu devrais avoir ton salon.",
           "e4": "Avec quel argent, ma puce ?", "e5": "Kadio Network… formation, certification… et les réservations arrivent dans l'appli.", "e6": "Pourquoi pas moi ?",
           "f1": "Sections propres, tension égale… c'est parfait.", "e7": "Je l'ai !", "f2": "Félicitations. T'es certifiée Kadio.", "e8": "Merci… vraiment.",
           "c1": "Wow, c'est exactement ce que je voulais !", "e9": "Reviens me voir dans six semaines.", "l3": "C'est quoi, ça ?", "e10": "Ma première cliente.", "l4": "Montre-moi ça."}
    t, clips, vo, subs, marks = 0.0, [], [], [], {}
    for k, d, lines in SEQ:
        if k.startswith("v"):
            shutil.copy(os.path.join(MD, "vid", k + ".mp4"), os.path.join(D, k + ".mp4")); d = round(probe(os.path.join(D, k + ".mp4")) - .05, 2); clips.append((k, t, d))
        marks[k] = (t, d); cur = 0
        for ln, off in lines:
            off = cur + .3 if off is None else off; a = round(t + off, 2); L = dur(ln)
            vo.append(dict(file=CH[ln], t=a)); cur = off + L
            words = TXT[ln].split(); chunks, cc = [], []
            for w_ in words:
                cc.append(w_)
                if len(cc) >= 5 or (w_[-1] in "?!.…," and len(cc) >= 2): chunks.append(cc); cc = []
            if cc: chunks.append(cc)
            for j, c in enumerate(chunks):
                s0 = a + L * j / len(chunks); s1 = a + L * (j + 1) / len(chunks) + (.25 if j == len(chunks) - 1 else 0)
                subs.append((round(s0, 2), round(s1, 2), " ".join(c), ln[0], k in ("form", "cert")))
        t = round(t + d, 2)
    TE = t; T = round(TE + 5.2, 2)
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    mus = os.path.join(R, "music", "mur2_mus.mp3"); LIB = os.path.join(R, "..", "..", "bibliotheque", "musiques")
    sw = marks["v06"][0] + 1.0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(LIB, "m614.mp3"), "-i", os.path.join(LIB, "m32.mp3"), "-filter_complex",
                    f"[0]atrim=0:{sw + 2.5:.2f},asetpts=N/SR/TB[a];[1]atrim=0:{T - sw + 3:.2f},asetpts=N/SR/TB[b];[a][b]acrossfade=d=2.5:c1=tri:c2=tri", "-b:a", "192k", mus], check=True)
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: CI; src: url(fonts/cormorant-garamond-latin-600-italic.woff2); font-weight: 600; font-style: italic; }
#root { background: #000; color: #fff; font-family: ID; }
.clip { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.sub { position: absolute; left: 70px; right: 70px; top: 1330px; text-align: center; font: 900 60px/1.15 ID; text-transform: uppercase;
  text-shadow: 0 0 22px rgba(0,0,0,.8), 0 4px 14px rgba(0,0,0,.95); visibility: hidden; z-index: 30; }
.sub.lui { color: #cfe3ff; } .sub.form, .sub.cli, .sub.niece { color: #ffe3a3; }
.sub .w { display: inline-block; margin: 0 .12em; }
.md { position: absolute; inset: 0; visibility: hidden; z-index: 10; overflow: hidden; }
.md .bg { position: absolute; inset: -40px; background: url(bg_salon.png) center/cover; filter: blur(18px) brightness(.45); }
.card { position: absolute; left: 110px; right: 110px; border-radius: 40px; background: rgba(14,12,9,.9); border: 3px solid #B8922A; padding: 44px 48px; box-shadow: 0 30px 90px rgba(0,0,0,.6); }
.card .k { font: 900 28px ID; letter-spacing: .34em; color: #B8922A; }
.card .h { font: 900 72px/1 ID; letter-spacing: -.03em; color: #f3ebdd; margin-top: 14px; } .card .h em { font: italic 600 76px CI; color: #d9b45a; }
.mod { display: flex; align-items: center; gap: 22px; margin-top: 22px; padding: 22px 26px; border-radius: 22px; background: #1b1812; font: 700 38px ID; color: #f3ebdd; }
.mod b { width: 54px; height: 54px; border-radius: 50%; background: #B8922A; color: #0e0c09; display: grid; place-items: center; font: 900 30px ID; flex: none; }
.quiz { margin-top: 30px; font: 900 120px/1 ID; color: #d9b45a; text-align: center; } .quiz small { display: block; font: 700 32px ID; color: #c9bfae; margin-top: 6px; }
.qr { width: 260px; height: 260px; margin: 34px auto 0; display: grid; grid-template-columns: repeat(9, 1fr); gap: 4px; }
.qr i { background: #f3ebdd; border-radius: 3px; } .qr i.o { background: transparent; }
.cid { text-align: center; margin-top: 22px; font: 700 34px ID; letter-spacing: .12em; color: #c9bfae; }
#notif { position: absolute; left: 60px; right: 60px; top: 120px; padding: 30px 34px; border-radius: 40px; background: rgba(28,26,22,.9);
  display: flex; gap: 26px; align-items: center; visibility: hidden; z-index: 35; box-shadow: 0 20px 60px rgba(0,0,0,.5); border: 2px solid rgba(184,146,42,.6); }
#notif .ic { width: 96px; height: 96px; border-radius: 24px; background: #B8922A; color: #0e0c09; display: grid; place-items: center; font: 900 54px ID; flex: none; }
#notif .t1 { font: 700 28px ID; color: #c9bfae; } #notif .t2 { font: 900 42px ID; margin-top: 4px; } #notif .t3 { font: 700 32px ID; color: #e6d7b3; margin-top: 2px; }
.nar { position: absolute; left: 70px; right: 70px; top: 1500px; text-align: center; font: italic 600 92px/1.05 CI; color: #f3d48a; text-shadow: 0 0 30px rgba(0,0,0,.8); visibility: hidden; z-index: 30; }
.nar .w { display: inline-block; margin: 0 .12em; }
#end { position: absolute; inset: 0; visibility: hidden; z-index: 50; background: radial-gradient(90% 60% at 50% 42%, #2a2111 0%, #0e0c09 62%, #070605 100%); }
#end .k { position: absolute; left: 0; right: 0; top: 470px; text-align: center; font: 900 40px ID; letter-spacing: .5em; color: #B8922A; }
#end .h { position: absolute; left: 60px; right: 60px; top: 560px; text-align: center; font: 900 128px/0.95 ID; letter-spacing: -.045em; color: #f3ebdd; }
#end .h em { display: block; font: italic 600 140px/1.05 CI; color: #d9b45a; letter-spacing: 0; }
#end .tags { position: absolute; left: 0; right: 0; top: 1000px; text-align: center; font: 700 36px ID; letter-spacing: .14em; color: #c9bfae; }
#end .c { position: absolute; left: 50%; top: 1160px; transform: translateX(-50%); padding: 32px 62px; border-radius: 999px; background: #B8922A; color: #0e0c09; font: 900 54px ID; white-space: nowrap; }
#end .a { position: absolute; left: 0; right: 0; top: 1340px; text-align: center; font: 700 34px/1.6 ID; color: rgba(243,235,221,.75); }
"""
    Wd = lambda s: " ".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    who = {"e": "elle", "l": "lui", "n": "niece", "f": "form", "c": "cli"}
    body = "".join(f'<video id="{k}" class="clip" src="{k}.mp4" muted playsinline data-start="{s}" data-duration="{d}" data-track-index="{i % 2}"></video>' for i, (k, s, d) in enumerate(clips))
    import random; rnd = random.Random(3)
    qr = "".join('<i></i>' if (r in (0, 8) or c in (0, 8) or rnd.random() > .45) and not (2 < r < 6 and 2 < c < 6 and (r + c) % 2) else '<i class="o"></i>' for r in range(9) for c in range(9))
    body += """<div class="md" id="mform"><div class="bg"></div><div class="card" style="top:260px"><div class="k">FORMATION KADIO</div><div class="h">4 modules <em>en salon</em></div>
<div class="mod"><b>1</b>Hygiène et accueil</div><div class="mod"><b>2</b>Techniques et tension</div><div class="mod"><b>3</b>Service client</div><div class="mod"><b>4</b>L'appli Kadio Network</div>
<div class="quiz">80 %<small>minimum à chaque quiz</small></div></div></div>"""
    body += f"""<div class="md" id="mcert"><div class="bg"></div><div class="card" style="top:330px;text-align:center"><div class="k">CERTIFICAT KADIO</div><div class="h">Coiffeuse <em>certifiée</em></div>
<div class="qr">{qr}</div><div class="cid">KADIO-CERT-7F3A21C9</div></div></div>"""
    body += '<div id="notif"><div class="ic">K</div><div><div class="t1">KADIO NETWORK · maintenant</div><div class="t2">Nouvelle réservation</div><div class="t3">Tresses · samedi 10 h</div></div></div>'
    body += "".join(f'<div class="sub {who[c[3]]}" id="u{i}"' + (' style="top:1720px"' if c[4] else '') + f'>{Wd(c[2])}</div>' for i, c in enumerate(subs))
    body += f'<div class="nar" id="nar">{Wd("Prends ta vie en main.")}</div>'
    body += """<div id="end"><div class="k">KADIO NETWORK</div><div class="h">Deviens<em>partenaire.</em></div>
<div class="tags">COIFFEUSES · COIFFEURS · BARBIERS</div><div class="c">Commente PARTENAIRE</div><div class="a">Formation · certification · réservations<br>Longueuil · kadiocoiffure.com</div></div>"""
    M = {k: v for k, v in marks.items()}
    js = "const SUBS = " + json.dumps(subs) + ", M = " + json.dumps(M) + ", TE = " + str(TE) + ";\n" + """
function words(p, a, b) { show(p, a, b); fin(p + " .w", a, .18, { opacity: 0, y: 12 }, { opacity: 1, y: 0, stagger: .04, ease: "power3.out" }); }
SUBS.forEach(function (s, i) { words("#u" + i, s[0], s[1]); });
// fondus entre plans
["v02","v03","v04","v05","v06","v09","v10","v11"].forEach(function (k) { fin("#" + k, M[k][0], .25, { opacity: 0 }, { opacity: 1 }); });
// écrans formation / certificat
const F0 = M.form[0], C0 = M.cert[0];
show("#mform", F0, F0 + M.form[1]); fin("#mform .card", F0, .5, { y: 700, opacity: 0 }, { y: 0, opacity: 1, ease: "power4.out" }); cue(F0, "whoosh-fast.wav", .25);
fin("#mform .mod", F0 + .5, .3, { opacity: 0, x: 60 }, { opacity: 1, x: 0, stagger: .35, ease: "power3.out" }); [0,1,2,3].forEach(function (i) { cue(F0 + .5 + i * .35, "pop-bubble.wav", .14); });
fin("#mform .quiz", F0 + 2.4, .45, { opacity: 0, scale: 1.4, filter: "blur(10px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(F0 + 2.4, "cut_hit_sub.wav", .3);
show("#mcert", C0, C0 + M.cert[1]); fin("#mcert .card", C0, .5, { scale: .7, opacity: 0, rotation: -4 }, { scale: 1, opacity: 1, rotation: 0, ease: "back.out(1.6)" }); cue(C0, "sparkle.wav", .3);
fin("#mcert .qr i", C0 + .4, .02, { opacity: 0 }, { opacity: 1, stagger: { each: .008, from: "random" } }); cue(C0 + .4, "type-click.wav", .2);
// sons
const W3 = M.v03[0]; [.4, 1.6, 2.9, 4.2].forEach(function (o, i) { cue(W3 + o, "pierre.wav", .85 - i * .1); }); cue(W3 + .4, "cut_hit_sub.wav", .3);
cue(M.v04[0], "woosh-air.wav", .2); cue(M.v05[0], "woosh-air.wav", .15);
const N0 = M.v10[0]; cue(N0 + .1, "vibre.wav", .8); cue(N0 + .35, "notif-positive.wav", .45);
show("#notif", N0 + .35, N0 + 3.2); fin("#notif", N0 + .35, .55, { y: -320 }, { y: 0, ease: "back.out(1.6)" }); tl.to("#notif", { y: -320, duration: .4, ease: "power2.in" }, N0 + 2.8);
const X0 = M.v11[0]; cue(X0 + .3, "pierre.wav", .7); cue(X0 + 1.2, "sparkle.wav", .35); cue(X0 + 1.2, "swoosh-wind.wav", .25);
show("#nar", X0 + 3.0, TE); fin("#nar .w", X0 + 3.0, .35, { opacity: 0, y: 24, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .12, ease: "power3.out" });
// carte de fin
show("#end", TE, null); fin("#end", TE, .6, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .k", TE + .3, .5, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".5em", ease: "power3.out" });
fin("#end .h", TE + .55, .6, { opacity: 0, scale: 1.18, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .55, "bass.wav", .4);
fin("#end .tags", TE + 1.3, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0 }); fin("#end .c", TE + 1.7, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(TE + 1.7, "pop-hard.wav", .25);
fin("#end .a", TE + 2.2, .5, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Network, Le mur animé", css, body, js, T, ("mur2_mus", 0)))
elif F == "mur3":
    # « Le mur » v3 : 3 personnages, dialogues natifs (Wan 2.7, lèvres synchronisées), coupes rapides comme la référence
    import subprocess
    MD = os.path.join(R, "..", "mur")
    shutil.copy(os.path.join(MD, "img", "s8.png"), os.path.join(D, "bg_salon.png"))
    # (source, entrée, sortie, [(début, fin, texte, qui)]) — temps des sous-titres relatifs au plan
    SEQ = [("w01", 0, 2.45, [(0, 2.3, "Regarde, juste deux minutes…", "elle")]),
           ("w02", 0, 4.9, [(.1, 2.6, "Encore tes cheveux ?", "lui"), (2.7, 4.7, "Ça paye pas, ça.", "lui")]),
           ("w03", 0, 5.0, [(.1, 2.7, "Soixante pour cent pour moi.", "boss"), (2.8, 4.8, "Comme d'hab.", "boss")]),
           ("w04", 0, 2.7, [(0, 2.2, "Comme d'hab…", "lui")]),
           ("w05", 0, 5.0, [(0, 2.6, "« Désolée, j'annule. »", "elle"), (2.6, 4.9, "Encore ?!", "elle")]),
           ("w06", .9, 5.0, [(.6, 4.0, "La troisième cette semaine…", "elle")]),
           ("v03", .4, 4.6, []), ("v04", 0, 3.0, []),
           ("w07", 0, 5.0, [(.1, 1.8, "Mes clients ?", "lui"), (1.8, 3.4, "Mon horaire ?", "lui"), (3.4, 4.9, "Pour vrai ?", "lui")]),
           ("w08", 0, 5.0, [(0, 4.8, "Le dépôt est payé à la réservation ?", "elle")]),
           ("v06", 2.0, 7.0, []), ("form", 0, 3.4, []), ("cert", 0, 2.6, []),
           ("w09", .7, 5.0, [(.3, 2.3, "Et voilà, champion.", "lui"), (2.3, 4.2, "C'est réglé dans l'appli.", "lui")]),
           ("w10", 0, 3.5, [(0, 3.2, "Pile à l'heure, comme prévu !", "cli")]),
           ("w11", 0, 8.0, [(.2, 3.3, "C'est quoi, ça ?", "lui"), (3.7, 6.9, "Ma première cliente.", "elle"), (7.0, 8.0, "Montre-moi ça.", "lui")]),
           ("v11", 0, 6.0, [])]
    t, clips, vo, subs, M = 0.0, [], [], [], {}
    for k, a, b, ss in SEQ:
        d = round(b - a, 2); M[k] = (round(t, 2), d)
        if k[0] in "wv":
            src = os.path.join(MD, "vid", k + ".mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(d), "-i", src, "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", os.path.join(D, k + ".mp4")], check=True)
            clips.append((k, round(t, 2), d))
            if k[0] == "w":
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(d), "-i", src, "-vn", "-ac", "1", "-ar", "48000",
                                "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - .12:.2f}:d=0.12", os.path.join(D, k + ".wav")], check=True)
                vo.append(dict(file=k + ".wav", t=round(t, 2)))
        for s0, s1, tx, who in ss: subs.append((round(t + s0, 2), round(t + s1, 2), tx, who))
        t += d
    TE = round(t, 2); T = round(TE + 5.0, 2)
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    mus = os.path.join(R, "music", "mur3_mus.mp3"); LIB = os.path.join(R, "..", "..", "bibliotheque", "musiques")
    sw = M["w07"][0]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(LIB, "m614.mp3"), "-i", os.path.join(LIB, "m32.mp3"), "-filter_complex",
                    f"[0]atrim=0:{sw + 1.5:.2f},asetpts=N/SR/TB[a];[1]atrim=0:{T - sw + 3:.2f},asetpts=N/SR/TB[b];[a][b]acrossfade=d=2:c1=tri:c2=tri", "-b:a", "192k", mus], check=True)
    css = open(os.path.join(R, "mur_css.css")).read()
    Wd = lambda s: " ".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    body = "".join(f'<video id="{k}" class="clip" src="{k}.mp4" muted playsinline data-start="{s}" data-duration="{d}" data-track-index="{i % 2}"></video>' for i, (k, s, d) in enumerate(clips))
    import random; rnd = random.Random(3)
    qr = "".join('<i></i>' if (r in (0, 8) or c in (0, 8) or rnd.random() > .45) else '<i class="o"></i>' for r in range(9) for c in range(9))
    body += """<div class="md" id="mform"><div class="bg"></div><div class="card" style="top:300px"><div class="k">FORMATION KADIO</div><div class="h">4 modules <em>en salon</em></div>
<div class="mod"><b>1</b>Hygiène et accueil</div><div class="mod"><b>2</b>Techniques et tension</div><div class="mod"><b>3</b>Service client</div><div class="mod"><b>4</b>L'appli Kadio Network</div></div></div>"""
    body += f"""<div class="md" id="mcert"><div class="bg"></div><div class="card" style="top:380px;text-align:center"><div class="k">CERTIFICAT KADIO</div><div class="h">Partenaire <em>certifié·e</em></div>
<div class="qr">{qr}</div><div class="cid">KADIO-CERT-7F3A21C9</div></div></div>"""
    body += '<div id="kn">KADIO NETWORK</div>'
    body += '<div id="notif"><div class="ic">K</div><div><div class="t1">KADIO NETWORK · maintenant</div><div class="t2">Nouvelle réservation</div><div class="t3">Tresses · samedi 10 h</div></div></div>'
    body += "".join(f'<div class="sub {c[3]}" id="u{i}">{Wd(c[2])}</div>' for i, c in enumerate(subs))
    body += f'<div class="nar" id="nar">{Wd("Prends ta vie en main.")}</div>'
    body += """<div id="end"><div class="k">KADIO NETWORK</div><div class="h">Deviens<em>partenaire.</em></div>
<div class="tags">COIFFEUSES · COIFFEURS · BARBIERS</div><div class="c">Commente PARTENAIRE</div><div class="a">Formation · certification · réservations<br>Longueuil · kadiocoiffure.com</div></div>"""
    js = "const SUBS = " + json.dumps(subs) + ", M = " + json.dumps(M) + ", TE = " + str(TE) + ";\n" + """
SUBS.forEach(function (s, i) { const p = "#u" + i; show(p, s[0], s[1]); fin(p + " .w", s[0], .14, { opacity: 0, y: 10, scale: 1.08 }, { opacity: 1, y: 0, scale: 1, stagger: .035, ease: "power3.out" }); });
Object.keys(M).forEach(function (k) { if (k[0] === "w" || k[0] === "v") tl.fromTo("#" + k, { scale: 1.0 }, { scale: 1.06, duration: M[k][1], ease: "none", immediateRender: false }, M[k][0]); });
// le mur : coups sourds et secousses
const W3 = M.v03[0]; [.2, 1.3, 2.5, 3.6].forEach(function (o, i) { cue(W3 + o, "pierre.wav", .9 - i * .1);
  tl.fromTo("#v03", { x: 0, y: 0 }, { keyframes: [{ x: -12, y: 7 }, { x: 9, y: -5 }, { x: 0, y: 0 }], duration: .25, immediateRender: false }, W3 + o + .05); });
cue(W3 + .2, "cut_hit_sub.wav", .35); cue(M.v04[0], "woosh-air.wav", .2);
// Kadio Network sur le téléphone
const K0 = M.v06[0]; show("#kn", K0 + .8, K0 + 4.9); fin("#kn", K0 + .8, .5, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".42em", ease: "power3.out" }); cue(K0 + .8, "sparkle.wav", .3);
// écrans formation / certificat
const F0 = M.form[0], C0 = M.cert[0];
show("#mform", F0, F0 + M.form[1]); fin("#mform .card", F0, .4, { y: 700, opacity: 0 }, { y: 0, opacity: 1, ease: "power4.out" }); cue(F0, "whoosh-fast.wav", .25);
fin("#mform .mod", F0 + .35, .25, { opacity: 0, x: 60 }, { opacity: 1, x: 0, stagger: .3, ease: "power3.out" }); [0,1,2,3].forEach(function (i) { cue(F0 + .35 + i * .3, "pop-bubble.wav", .15); });
show("#mcert", C0, C0 + M.cert[1]); fin("#mcert .card", C0, .4, { scale: .7, opacity: 0, rotation: -4 }, { scale: 1, opacity: 1, rotation: 0, ease: "back.out(1.6)" }); cue(C0, "sparkle.wav", .3);
fin("#mcert .qr i", C0 + .3, .02, { opacity: 0 }, { opacity: 1, stagger: { each: .006, from: "random" } }); cue(C0 + .3, "type-click.wav", .2);
// notification
const N0 = M.w11[0]; cue(N0, "vibre.wav", .6); show("#notif", N0 + .05, N0 + 3.0); fin("#notif", N0 + .05, .5, { y: -320 }, { y: 0, ease: "back.out(1.6)" }); tl.to("#notif", { y: -320, duration: .35, ease: "power2.in" }, N0 + 2.65); cue(N0 + .1, "notif-positive.wav", .35);
// le mur tombe
const X0 = M.v11[0]; cue(X0 + .3, "pierre.wav", .7); cue(X0 + 1.1, "sparkle.wav", .35); cue(X0 + 1.1, "swoosh-wind.wav", .25);
show("#nar", X0 + 2.8, TE); fin("#nar .w", X0 + 2.8, .35, { opacity: 0, y: 24, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .12, ease: "power3.out" });
// coupes : petit souffle sur les changements de personnage
[M.w03[0], M.w05[0], M.w07[0], M.w09[0], M.w10[0]].forEach(function (c) { cue(c, "woosh-air.wav", .12); });
// carte de fin
show("#end", TE, null); fin("#end", TE, .6, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .k", TE + .3, .5, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".5em", ease: "power3.out" });
fin("#end .h", TE + .55, .6, { opacity: 0, scale: 1.18, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .55, "bass.wav", .4);
fin("#end .tags", TE + 1.3, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0 }); fin("#end .c", TE + 1.7, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(TE + 1.7, "pop-hard.wav", .25);
fin("#end .a", TE + 2.2, .5, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Network, Le mur", css, body, js, T, ("mur3_mus", 0)))
elif F == "mur4":
    # « Le mur » v4 : problèmes rapides → l'appli Kadio Network présentée comme LA solution → résultats. Dialogues natifs accélérés (×1,15, lèvres gardées).
    import subprocess
    MD = os.path.join(R, "..", "mur"); SP = 1.15
    SEQ = [("w01", 0, 2.45, [(0, 2.3, "Regarde, juste deux minutes…", "elle")]),
           ("w02", 0, 4.75, [(.1, 2.6, "Encore tes cheveux ?", "lui"), (2.7, 4.7, "Ça paye pas, ça.", "lui")]),
           ("w03", 0, 5.0, [(.1, 2.7, "Soixante pour cent pour moi.", "boss"), (2.8, 4.8, "Comme d'hab.", "boss")]),
           ("w05", 0, 4.9, [(0, 2.6, "« Désolée, j'annule. »", "elle"), (2.6, 4.8, "Encore ?!", "elle")]),
           ("v03", .4, 3.6, []), ("q", 0, 2.3, []),
           ("app0", 0, 1.6, []), ("b1", 0, 2.6, []),
           ("w08", 0, 5.0, [(0, 4.8, "Le dépôt est payé à la réservation ?", "elle")]), ("b2", 0, 2.6, []),
           ("w07", 0, 5.0, [(.1, 1.8, "Mes clients ?", "lui"), (1.8, 3.4, "Mon horaire ?", "lui"), (3.4, 4.9, "Pour vrai ?", "lui")]), ("b3", 0, 2.6, []), ("b4", 0, 2.4, []), ("b5", 0, 2.4, []),
           ("w09", .7, 5.0, [(.3, 2.3, "Et voilà, champion.", "lui"), (2.3, 4.2, "C'est réglé dans l'appli.", "lui")]),
           ("w10", 0, 3.5, [(0, 3.2, "Pile à l'heure, comme prévu !", "cli")]),
           ("w11", 0, 8.0, [(.2, 3.3, "C'est quoi, ça ?", "lui"), (3.7, 6.9, "Ma première cliente.", "elle"), (7.0, 8.0, "Montre-moi ça.", "lui")]),
           ("v11", .3, 4.3, [])]
    t, clips, vo, subs, M = 0.0, [], [], [], {}
    for k, a, b, ss in SEQ:
        sp = SP if k[0] == "w" else 1.0; d = round((b - a) / sp, 2); M[k] = (round(t, 2), d)
        if k[0] in "wv":
            src = os.path.join(MD, "vid", k + ".mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", src, "-an", "-vf", f"setpts=PTS/{sp},fps=30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", os.path.join(D, k + ".mp4")], check=True)
            clips.append((k, round(t, 2), d))
            if k[0] == "w":
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", src, "-vn", "-ac", "1", "-ar", "48000",
                                "-af", f"atempo={sp},afade=t=in:d=0.03,afade=t=out:st={d - .1:.2f}:d=0.1", os.path.join(D, k + ".wav")], check=True)
                vo.append(dict(file=k + ".wav", t=round(t, 2)))
        for s0, s1, tx, who in ss: subs.append((round(t + s0 / sp, 2), round(t + s1 / sp, 2), tx, who))
        t += d
    TE = round(t, 2); T = round(TE + 4.6, 2)
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    mus = os.path.join(R, "music", "mur4_mus.mp3"); LIB = os.path.join(R, "..", "..", "bibliotheque", "musiques")
    sw = M["q"][0]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(LIB, "m614.mp3"), "-i", os.path.join(LIB, "m32.mp3"), "-filter_complex",
                    f"[0]atrim=0:{sw + 1.2:.2f},asetpts=N/SR/TB[a];[1]atrim=0:{T - sw + 3:.2f},asetpts=N/SR/TB[b];[a][b]acrossfade=d=1.5:c1=tri:c2=tri", "-b:a", "192k", mus], check=True)
    css = open(os.path.join(R, "mur_css.css")).read()
    Wd = lambda s: " ".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    body = "".join(f'<video id="{k}" class="clip" src="{k}.mp4" muted playsinline data-start="{s}" data-duration="{d}" data-track-index="{i % 2}"></video>' for i, (k, s, d) in enumerate(clips))
    body += '<div id="appbg"></div>'
    body += f'<div id="q">{Wd("Et si l’appli")}<em>{Wd("faisait tomber le mur ?")}</em></div>'
    S1 = """<div class="scr" id="sc1"><div class="top">KADIO NETWORK</div><div class="tt">Réservations</div>
<div class="row2"><div class="av">A</div><div>Tresses knotless<small>Sam. 10 h · 2,1 km</small></div><div class="ok">Confirmée</div></div>
<div class="row2"><div class="av">J</div><div>Coupe + barbe<small>Dim. 14 h · 3,4 km</small></div><div class="ok">Confirmée</div></div>
<div class="row2"><div class="av">M</div><div>Retwist locks<small>Mar. 18 h · 1,2 km</small></div><div class="ok">Confirmée</div></div></div>"""
    S2 = """<div class="scr" id="sc2"><div class="top">RÉSERVATION</div><div class="tt">Tresses knotless<br>samedi 10 h</div>
<div class="big">20 %</div><div class="bigs">dépôt payé à la réservation</div>
<div class="row2" style="margin-top:34px"><div class="av">✓</div><div>Dépôt reçu<small>Annulation : au moins 24 h avant</small></div></div></div>"""
    S3 = """<div class="scr" id="sc3"><div class="top">PORTEFEUILLE</div><div class="tt">Paiement reçu</div>
<div class="row2"><div class="av">$</div><div>Service payé dans l'appli<small>Aucun argent comptant</small></div></div>
<div class="row2"><div class="av">♥</div><div>Pourboire<small>100 % pour toi</small></div></div>
<div class="row2"><div class="av">↗</div><div>Virement vers ton compte<small>Depuis ton portefeuille</small></div></div></div>"""
    S4 = """<div class="scr" id="sc4"><div class="top">DISPONIBILITÉS</div><div class="tt">Ton horaire,<br>tes règles</div>
<div class="days"><b>L</b><b class="on">M</b><b>M</b><b class="on">J</b><b class="on">V</b><b class="on">S</b><b>D</b></div>
<div class="slot"><span>Mardi</span><span>17 h – 21 h</span></div><div class="slot"><span>Samedi</span><span>9 h – 16 h</span></div></div>"""
    S5 = """<div class="scr" id="sc5"><div class="top">MON PROFIL</div><div class="tt">Partenaire certifié·e</div>
<div class="badge">K</div><div class="stars">★★★★★</div><div class="bigs" style="margin-top:14px">Formation Kadio · 4 modules<br>Certificat avec code QR</div></div>"""
    body += f'<div id="phone"><div class="notch"></div><div class="scr" id="sc0" style="display:grid;place-items:center"><div style="text-align:center"><div class="badge" style="margin:0 auto">K</div><div class="top" style="margin-top:30px;font-size:30px">KADIO NETWORK</div></div></div>{S1}{S2}{S3}{S4}{S5}</div>'
    BEN = {"b1": ("Des clients près de chez toi", "réservent en ligne"), "b2": ("Le dépôt est payé", "à la réservation"),
           "b3": ("Payé·e dans l'appli", "100 % de tes pourboires"), "b4": ("Ton horaire,", "tes disponibilités"), "b5": ("Formé·e et certifié·e", "par Kadio")}
    body += "".join(f'<div class="ben" id="h{k}"><div class="h1">{e(a)}</div><div class="h2">{e(b)}</div></div>' for k, (a, b) in BEN.items())
    body += '<div id="notif"><div class="ic">K</div><div><div class="t1">KADIO NETWORK · maintenant</div><div class="t2">Nouvelle réservation</div><div class="t3">Tresses · samedi 10 h · dépôt payé</div></div></div>'
    body += "".join(f'<div class="sub {c[3]}" id="u{i}">{Wd(c[2])}</div>' for i, c in enumerate(subs))
    body += f'<div class="nar" id="nar">{Wd("Prends ta vie en main.")}</div>'
    body += """<div id="end"><div class="k">KADIO NETWORK</div><div class="h">Deviens<em>partenaire.</em></div>
<div class="tags">COIFFEUSES · COIFFEURS · BARBIERS</div><div class="c">Commente PARTENAIRE</div><div class="a">Réservations · dépôt · paiement dans l'appli<br>Formation et certification Kadio</div></div>"""
    js = "const SUBS = " + json.dumps(subs) + ", M = " + json.dumps(M) + ", TE = " + str(TE) + ";\n" + """
SUBS.forEach(function (s, i) { const p = "#u" + i; show(p, s[0], s[1]); fin(p + " .w", s[0], .12, { opacity: 0, y: 10, scale: 1.08 }, { opacity: 1, y: 0, scale: 1, stagger: .03, ease: "power3.out" }); });
Object.keys(M).forEach(function (k) { if (k[0] === "w" || k[0] === "v") tl.fromTo("#" + k, { scale: 1.0 }, { scale: 1.06, duration: M[k][1], ease: "none", immediateRender: false }, M[k][0]); });
const W3 = M.v03[0]; [.1, 1.0, 2.0].forEach(function (o, i) { cue(W3 + o, "pierre.wav", .9 - i * .1);
  tl.fromTo("#v03", { x: 0, y: 0 }, { keyframes: [{ x: -12, y: 7 }, { x: 9, y: -5 }, { x: 0, y: 0 }], duration: .25, immediateRender: false }, W3 + o + .05); });
cue(W3 + .1, "cut_hit_sub.wav", .35);
[M.w03[0], M.w05[0]].forEach(function (c) { cue(c, "woosh-air.wav", .12); });
// question
const Q0 = M.q[0]; show("#appbg", Q0, M.w08[0]); show("#q", Q0, Q0 + M.q[1]);
fin("#q .w", Q0 + .1, .3, { opacity: 0, y: 30, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .07, ease: "power3.out" }); cue(Q0, "whoosh-cine.wav", .3); cue(Q0 + .4, "bass.wav", .3);
// téléphone et écrans
function phoneOn(t0, t1) { show("#phone", t0, t1); }
const A0 = M.app0[0]; phoneOn(A0, M.w08[0]); fin("#phone", A0, .55, { y: 1200, rotation: 8 }, { y: 0, rotation: 0, ease: "power4.out" }); cue(A0, "whoosh-fast.wav", .3);
show("#sc0", A0, A0 + M.app0[1]); fin("#sc0 .badge", A0 + .4, .5, { scale: 0 }, { scale: 1, ease: "back.out(2)" }); cue(A0 + .4, "sparkle.wav", .3);
function scr(k, sc, bg) { const t0 = M[k][0], t1 = t0 + M[k][1]; if (bg) { show("#appbg", t0, t1); phoneOn(t0, t1); fin("#phone", t0, .35, { scale: .9, opacity: 0 }, { scale: 1, opacity: 1, ease: "power3.out" }); }
  show(sc, t0, t1); fin(sc, t0, .3, { x: 200, opacity: 0 }, { x: 0, opacity: 1, ease: "power3.out" });
  fin(sc + " .row2, " + sc + " .big, " + sc + " .days b, " + sc + " .slot, " + sc + " .badge, " + sc + " .stars", t0 + .25, .25, { opacity: 0, y: 20 }, { opacity: 1, y: 0, stagger: .1, ease: "back.out(1.8)" });
  show("#h" + k, t0 + .15, t1); fin("#h" + k + " > div", t0 + .15, .35, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .12, ease: "power3.out" });
  cue(t0, "swoosh-wind.wav", .14); cue(t0 + .3, "pop-bubble.wav", .18); cue(t0 + .5, "pop-bubble.wav", .14); }
const PAL = { q: ["#3b5bff", "#1a2cff", "#05081c", "#1a2cff"], b1: ["#3b5bff", "#1a2cff", "#071040", "#1a2cff"], b2: ["#3fe0d0", "#13a89e", "#063c3a", "#0f8f86"],
  b3: ["#ffb070", "#ff7a3d", "#7a2a10", "#e0601f"], b4: ["#c79bff", "#8e5cff", "#2a0f5a", "#7a3fff"], b5: ["#f5b942", "#d18512", "#4a2c00", "#a8650a"] };
function pal(k, t) { const c = PAL[k]; tl.set("#appbg", { background: "radial-gradient(120% 80% at 50% 30%, " + c[0] + " 0%, " + c[1] + " 45%, " + c[2] + " 100%)" }, t);
  tl.set("#phone", { "--acc": c[3] }, t); }
pal("q", 0); pal("q", M.q[0]); pal("b1", M.app0[0]); pal("b2", M.b2[0]); pal("b3", M.b3[0]); pal("b4", M.b4[0]); pal("b5", M.b5[0]);
show("#appbg", A0, M.w08[0]); scr("b1", "#sc1", false); tl.set("#phone", { scale: 1, opacity: 1 }, A0 + .01); scr("b2", "#sc2", true); scr("b3", "#sc3", true); scr("b4", "#sc4", true); scr("b5", "#sc5", true);
// enchaîner b3 → b4 → b5 sans couper le téléphone
cue(M.b3[0] + .6, "notif-positive.wav", .25);
// notification au retour dans la cuisine
const N0 = M.w11[0]; cue(N0, "vibre.wav", .6); show("#notif", N0 + .05, N0 + 2.6); fin("#notif", N0 + .05, .45, { y: -320 }, { y: 0, ease: "back.out(1.6)" }); tl.to("#notif", { y: -320, duration: .3, ease: "power2.in" }, N0 + 2.3); cue(N0 + .1, "notif-positive.wav", .35);
[M.w09[0], M.w10[0]].forEach(function (c) { cue(c, "woosh-air.wav", .12); });
const X0 = M.v11[0]; cue(X0 + .1, "pierre.wav", .7); cue(X0 + .8, "sparkle.wav", .35); cue(X0 + .8, "swoosh-wind.wav", .25);
show("#nar", X0 + 1.8, TE); fin("#nar .w", X0 + 1.8, .3, { opacity: 0, y: 24, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", stagger: .1, ease: "power3.out" });
show("#end", TE, null); fin("#end", TE, .5, { opacity: 0 }, { opacity: 1, ease: "power2.out" }); cue(TE, "whoosh-cine.wav", .3);
fin("#end .k", TE + .25, .45, { opacity: 0, letterSpacing: "1em" }, { opacity: 1, letterSpacing: ".5em", ease: "power3.out" });
fin("#end .h", TE + .45, .55, { opacity: 0, scale: 1.18, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(TE + .45, "bass.wav", .4);
fin("#end .tags", TE + 1.1, .4, { opacity: 0, y: 20 }, { opacity: 1, y: 0 }); fin("#end .c", TE + 1.4, .45, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(TE + 1.4, "pop-hard.wav", .25);
fin("#end .a", TE + 1.8, .45, { opacity: 0 }, { opacity: 1 });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Network, Le mur", css, body, js, T, ("mur4_mus", 0)))
elif F == "netdemo":
    # Aperçu : section « l'appli Kadio Network » — narrateur + texte + démonstration dans l'appli, style Verre premium coloré
    import subprocess, random
    MD = os.path.join(R, "..", "mur", "vo_net"); TX = json.load(open(os.path.join(MD, "textes.json")))
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    K = ["s0", "b1", "b2", "b3", "b4", "b5"]; M, vo, t = {}, [], .3
    for i, k in enumerate(K):
        shutil.copy(os.path.join(MD, f"n{i}.wav"), D); d = probe(os.path.join(D, f"n{i}.wav"))
        vo.append(dict(file=f"n{i}.wav", t=round(t + .25, 2))); M[k] = (round(t, 2), round(d + .7, 2), round(t + .25, 2), round(d, 2)); t += d + .7
    T = round(t + .5, 2); json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    css = open(os.path.join(R, "mur_css.css")).read()
    rnd = random.Random(5); qr = "".join('<i></i>' if (r in (0, 10) or c in (0, 10) or rnd.random() > .5) else '<i class="o"></i>' for r in range(11) for c in range(11))
    Wd = lambda s: " ".join(f'<span class="w">{e(x)}</span>' for x in s.split())
    S0 = '<div class="scr" id="sc0" style="display:grid;place-items:center"><div style="text-align:center"><div class="badge" style="margin:0 auto">K</div><div class="top" style="margin-top:30px;font-size:34px">KADIO NETWORK</div><div class="bigs" style="margin-top:16px">Coiffeuses · coiffeurs · barbiers</div></div></div>'
    S1 = """<div class="scr" id="sc1"><div class="ibn"><i>K</i><div>Nouvelle réservation<small>Tresses knotless · sam. 10 h</small></div></div><div class="top">KADIO NETWORK</div><div class="tt">Mon agenda</div>
<div class="row2"><div class="av">A</div><div>Tresses knotless<small>Sam. 10 h · 2,1 km</small></div><div class="ok">Confirmée</div></div>
<div class="row2"><div class="av">J</div><div>Coupe + barbe<small>Dim. 14 h · 3,4 km</small></div><div class="ok">Confirmée</div></div>
<div class="row2"><div class="av">M</div><div>Retwist locks<small>Mar. 18 h · 1,2 km</small></div><div class="ok">Confirmée</div></div></div>"""
    S2 = """<div class="scr" id="sc2"><div class="top">CÔTÉ CLIENT</div><div class="tt">Tresses knotless<br>samedi 10 h</div>
<div class="big">20 %</div><div class="bigs">dépôt à la réservation</div><div class="paybtn" id="pay">Payer le dépôt<div class="paid">✓ Dépôt payé</div></div></div>"""
    S3 = f"""<div class="scr" id="sc3"><div class="top">CHECK-IN</div><div class="tt">Scanne le code</div><div class="qrbox"><div class="g">{qr}</div><div class="scan"></div></div>
<div class="row2"><div class="av">$</div><div>Service payé dans l'appli<small>Aucun argent comptant</small></div></div>
<div class="row2"><div class="av">♥</div><div>Pourboire<small>100 % pour toi</small></div></div></div>"""
    S4 = """<div class="scr" id="sc4"><div class="top">DISPONIBILITÉS</div><div class="tt">Ton horaire,<br>tes règles</div>
<div class="days"><b>L</b><b id="d1">M</b><b>M</b><b id="d3">J</b><b id="d4">V</b><b id="d5">S</b><b>D</b></div>
<div class="slot"><span>Mardi</span><span>17 h – 21 h</span></div><div class="slot"><span>Samedi</span><span>9 h – 16 h</span></div></div>"""
    S5 = """<div class="scr" id="sc5"><div class="top">MON PROFIL</div><div class="tt">Partenaire certifié·e</div>
<div class="badge">K</div><div class="stars">★★★★★</div><div class="bigs" style="margin-top:14px">Formation Kadio · 4 modules<br>Certificat avec code QR</div></div>"""
    BEN = {"s0": ("Kadio Network", "c'est quoi ?"), "b1": ("Des clients près de chez toi", "réservent en ligne"), "b2": ("Le dépôt est payé", "à la réservation"),
           "b3": ("Payé·e dans l'appli", "100 % de tes pourboires"), "b4": ("Ton horaire,", "tes disponibilités"), "b5": ("Formé·e et certifié·e", "par Kadio")}
    body = '<div class="dm" style="position:absolute;inset:0"><div id="appbg" style="visibility:visible"></div>'
    body += f'<div id="phone" style="visibility:visible"><div class="notch"></div>{S0}{S1}{S2}{S3}{S4}{S5}</div>'
    body += "".join(f'<div class="ben" id="h{k}"><div class="h1">{e(a)}</div><div class="h2">{e(b)}</div></div>' for k, (a, b) in BEN.items())
    body += "".join(f'<div id="cap{i}" class="capx" style="position:absolute;left:70px;right:70px;top:1540px;text-align:center;font:700 46px/1.25 ID;color:#fff;z-index:31;visibility:hidden">' + " ".join(f'<span class="cw" style="display:inline-block;margin:0 .1em;opacity:.35">{e(w)}</span>' for w in tx.split()) + "</div>" for i, tx in enumerate(TX))
    body += '<div id="ripple"></div><div id="finger"></div></div>'
    js = "const M = " + json.dumps(M) + ", KS = " + json.dumps(K) + ";\n" + """
const PAL = { s0: ["#3b5bff", "#1a2cff", "#05081c", "#1a2cff"], b1: ["#3b5bff", "#1a2cff", "#071040", "#1a2cff"], b2: ["#3fe0d0", "#13a89e", "#063c3a", "#0f8f86"],
  b3: ["#ffb070", "#ff7a3d", "#7a2a10", "#e0601f"], b4: ["#c79bff", "#8e5cff", "#2a0f5a", "#7a3fff"], b5: ["#f5b942", "#d18512", "#4a2c00", "#a8650a"] };
KS.forEach(function (k, i) { const m = M[k], t0 = m[0], t1 = m[0] + m[1], c = PAL[k], sc = k === "s0" ? "#sc0" : "#sc" + k[1];
  tl.set("#appbg", { background: "radial-gradient(120% 80% at 50% 30%, " + c[0] + " 0%, " + c[1] + " 45%, " + c[2] + " 100%)" }, t0); tl.set("#phone", { "--acc": c[3] }, t0);
  show(sc, t0, t1); fin(sc, t0, .35, { x: 220, opacity: 0 }, { x: 0, opacity: 1, ease: "power3.out" }); cue(t0, i ? "swoosh-wind.wav" : "whoosh-cine.wav", .18);
  show("#h" + k, t0 + .1, t1); fin("#h" + k + " > div", t0 + .1, .4, { opacity: 0, y: -24 }, { opacity: 1, y: 0, stagger: .12, ease: "power3.out" });
  // sous-titres karaoké
  const cp = "#cap" + i; show(cp, m[2], t1); const n = document.querySelectorAll(cp + " .cw").length;
  document.querySelectorAll(cp + " .cw").forEach(function (w, j) { tl.set(w, { opacity: .35 }, 0); tl.to(w, { opacity: 1, duration: .08 }, m[2] + m[3] * j / n); });
  fin(sc + " .row2, " + sc + " .big, " + sc + " .slot, " + sc + " .stars, " + sc + " .qrbox, " + sc + " .paybtn", t0 + .3, .3, { opacity: 0, y: 24 }, { opacity: 1, y: 0, stagger: .14, ease: "back.out(1.8)" });
});
fin("#phone", .05, .7, { y: 1300, rotation: 8 }, { y: 0, rotation: 0, ease: "power4.out" });
fin("#sc0 .badge", .6, .55, { scale: 0 }, { scale: 1, ease: "back.out(2)" }); cue(.6, "sparkle.wav", .3);
// doigt : position relative à l'écran (phone left = 150, top = 330)
function tap(x, y, t, s) { tl.set("#finger", { x: x - 55, y: y - 55 }, t - .45); show("#finger", t - .45, t + .45);
  fin("#finger", t - .45, .35, { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, ease: "power2.out" }); tl.to("#finger", { scale: .82, duration: .08 }, t); tl.to("#finger", { scale: 1, duration: .12 }, t + .08);
  tl.set("#ripple", { x: x - 55, y: y - 55 }, t); show("#ripple", t, t + .5); fin("#ripple", t, .45, { scale: .5, opacity: 1 }, { scale: 2.2, opacity: 0, ease: "power2.out" }); cue(t, s || "click.wav", .35); }
// b1 : notification puis touche la première réservation
const B1 = M.b1[0]; fin("#sc1 .ibn", B1 + .9, .45, { y: -200, opacity: 0 }, { y: 0, opacity: 1, ease: "back.out(1.6)" }); cue(B1 + .9, "notif-positive.wav", .35);
tl.to("#sc1 .ibn", { y: -200, opacity: 0, duration: .3 }, B1 + 2.6); tap(540, 330 + 340, B1 + 3.0); tl.to("#sc1 .row2:nth-of-type(1)", { scale: 1.04, duration: .15, yoyo: true, repeat: 1 }, B1 + 3.0);
// b2 : touche « Payer le dépôt » → payé
const B2 = M.b2[0]; tap(540, 330 + 675, B2 + 2.2); fin("#pay .paid", B2 + 2.25, .3, { opacity: 0, scale: .9 }, { opacity: 1, scale: 1, ease: "back.out(2)" }); cue(B2 + 2.3, "chime.wav", .3);
// b3 : scan du code puis paiement
const B3 = M.b3[0]; tl.fromTo("#sc3 .scan", { y: 0 }, { y: 330, duration: .7, ease: "sine.inOut", yoyo: true, repeat: 2, immediateRender: false }, B3 + .6); cue(B3 + .7, "shutter.wav", .25);
cue(B3 + 2.8, "notif-positive.wav", .3); tl.to("#sc3 .row2:nth-of-type(2)", { scale: 1.05, duration: .2, yoyo: true, repeat: 1 }, M.b3[2] + M.b3[3] * .7);
// b4 : on active les jours un par un
const B4 = M.b4[0]; [["#d1", 1], ["#d3", 3], ["#d4", 4], ["#d5", 5]].forEach(function (d, j) { const tt = B4 + 1.0 + j * .55, x = 150 + 46 + 10 + (d[1] + .5) * ((780 - 92) / 7);
  tap(x, 330 + 380, tt, "pop-bubble.wav"); tl.set(d[0], { background: "#fff", color: "var(--acc)", borderColor: "#fff" }, tt); });
// b5 : badge tamponné, étoiles
const B5 = M.b5[0]; fin("#sc5 .badge", B5 + .5, .55, { scale: 2.2, opacity: 0, rotation: -25 }, { scale: 1, opacity: 1, rotation: 0, ease: "back.out(1.8)" }); cue(B5 + .9, "cut_hit_sub.wav", .35); cue(B5 + 1.0, "sparkle.wav", .3);
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio Network, démo", css, body, js, T, ("m32", 0)))
elif F == "kadiotv":
    # « Kadio TV » : un animateur présente les œuvres du salon, présent sur chaque scène. Fonds colorés différents, écran TV, bandeau, cercles de démonstration.
    import subprocess
    KD = os.path.join(R, "..", "kadiotv"); L = json.load(open(os.path.join(KD, "lignes.json")))
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    os.makedirs(os.path.join(D, "w"), exist_ok=True)
    for f in ("knotless.png", "stitch.png", "swirl.png", "barrel.png", "cut1.jpg", "cut2.jpg", "cut4.jpg", "locks.mp4"):
        src = os.path.join(KD, "src", f)
        if f.endswith(".mp4"): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", "scale=-2:1080,fps=30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(D, "w", f)], check=True)
        else: shutil.copy(src, os.path.join(D, "w", f))
    host_vid = os.path.exists(os.path.join(KD, "vid", "h1.mp4"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(KD, "img", "host.png"), "-vf", "chromakey=0x00FF00:0.16:0.06,despill=type=green", os.path.join(D, "host.png")], check=True)
    # scènes : (clé, fond[3], média, position, titre, sous-titre, puce, cercle(x,y,r) en % du cadre)
    SC = [("h0", ("#ffb070", "#ff7a3d", "#8a2a0c"), None, "", "Kadio TV", "Les œuvres du salon", "Longueuil", None),
          ("h1", ("#5b7bff", "#1a2cff", "#071040"), "knotless.png", "50% 40%", "Knotless + boucles", "Tresses sans nœud", "Sur rendez-vous", (33, 80, 26)),
          ("h2", ("#3fe0d0", "#13a89e", "#063c3a"), "stitch.png", "55% 50%", "Nattes collées", "Lignes nettes", "dès 40 $", (55, 45, 22)),
          ("h3", ("#c79bff", "#8e5cff", "#2a0f5a"), "swirl.png", "50% 50%", "Motif tracé main", "Nattes design", "dès 60 $", (52, 55, 24)),
          ("h4", ("#ffb070", "#e0601f", "#5a1e08"), "barrel.png", "50% 40%", "Barrel twists", "+ dégradé + raie", "dès 55 $", (48, 38, 26)),
          ("h5", ("#7be08a", "#1f9e4a", "#0a3a1a"), "cut1.jpg", "50% 35%", "Coupe + contour", "Ligne au rasoir", "50 $ · 60 $ barbe", (52, 33, 16)),
          ("h6", ("#ff8fc0", "#d6336c", "#4a0a24"), "locks.mp4", "30% 45%", "Mèches bordeaux", "Couleur sur mesure", "Sur rendez-vous", (66, 42, 24)),
          ("h7", ("#f5d36a", "#e0a020", "#5a3a00"), None, "", "Réserve ta place", "Kadio Coiffure", "514 919-5970", None)]
    M, vo, t = {}, [], .4
    for k, *_ in SC:
        shutil.copy(os.path.join(KD, "vo", k + ".wav"), D); d = probe(os.path.join(D, k + ".wav"))
        vo.append(dict(file=k + ".wav", t=round(t + .3, 2))); M[k] = (round(t, 2), round(d + .9, 2), round(t + .3, 2), round(d, 2)); t += d + .9
    T = round(t + .6, 2); json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: CI; src: url(fonts/cormorant-garamond-latin-600-italic.woff2); font-weight: 600; font-style: italic; }
#root { background: #1a2cff; color: #fff; font-family: ID; }
#bg { position: absolute; inset: 0; }
#bg:after { content: ""; position: absolute; left: -20%; right: -20%; bottom: -12%; height: 45%; background: radial-gradient(60% 50% at 50% 100%, rgba(255,255,255,.3), transparent 70%); filter: blur(30px); }
.tv { position: absolute; left: 60px; top: 140px; width: 960px; height: 1040px; border-radius: 48px; overflow: hidden; border: 8px solid #fff; box-shadow: 0 40px 100px rgba(0,0,0,.35); visibility: hidden; background: #111; z-index: 5; }
.tv img, .tv video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.tv .live { position: absolute; left: 26px; top: 24px; padding: 10px 20px; border-radius: 999px; background: #ff2d55; font: 900 26px ID; letter-spacing: .12em; display: flex; gap: 10px; align-items: center; z-index: 3; }
.tv .live i { width: 14px; height: 14px; border-radius: 50%; background: #fff; display: inline-block; }
.ring { position: absolute; border-radius: 50%; border: 9px solid #fff; box-shadow: 0 0 30px rgba(255,255,255,.8), inset 0 0 30px rgba(255,255,255,.5); z-index: 4; visibility: hidden; }
#host { position: absolute; right: -70px; top: 1040px; width: 640px; z-index: 20; transform-origin: 50% 100%; }
#host img, #host video { width: 100%; display: block; }
.lt { position: absolute; left: 40px; top: 1250px; width: 500px; z-index: 25; visibility: hidden; }
.lt .tag { display: inline-block; padding: 10px 18px; border-radius: 12px; background: #fff; color: var(--c); font: 900 24px ID; letter-spacing: .2em; }
.lt .t1 { margin-top: 14px; font: 900 72px/0.98 ID; letter-spacing: -.03em; text-shadow: 0 6px 24px rgba(0,0,0,.25); }
.lt .t2 { font: italic 600 54px/1.1 CI; opacity: .95; }
.lt .pr { display: inline-block; margin-top: 18px; padding: 16px 28px; border-radius: 999px; background: #fff; color: var(--c); font: 900 40px ID; box-shadow: 0 14px 40px rgba(0,0,0,.2); }
.cap { position: absolute; left: 40px; width: 470px; top: 1660px; font: 800 42px/1.2 ID; z-index: 26; visibility: hidden; text-shadow: 0 4px 18px rgba(0,0,0,.35); }
.cap .cw { display: inline-block; margin-right: .22em; opacity: .4; }
#title { position: absolute; left: 60px; right: 60px; top: 300px; text-align: center; z-index: 6; visibility: hidden; }
#title .k { font: 900 150px/0.9 ID; letter-spacing: -.05em; } #title .k em { font: italic 600 160px CI; letter-spacing: 0; color: #fff3c4; }
#title .s { margin-top: 24px; display: inline-block; padding: 16px 32px; border-radius: 999px; background: rgba(255,255,255,.22); border: 2px solid rgba(255,255,255,.5); font: 900 40px ID; letter-spacing: .14em; }
#outro { position: absolute; left: 60px; right: 60px; top: 260px; z-index: 6; visibility: hidden; }
#outro .card { padding: 50px 46px; border-radius: 44px; background: rgba(255,255,255,.2); border: 3px solid rgba(255,255,255,.5); backdrop-filter: blur(24px); }
#outro .h { font: 900 96px/0.95 ID; letter-spacing: -.04em; } #outro .h em { display: block; font: italic 600 100px CI; color: #fff3c4; letter-spacing: 0; }
#outro .l { margin-top: 26px; font: 800 44px/1.5 ID; }
#outro .btn { display: inline-block; margin-top: 30px; padding: 26px 48px; border-radius: 999px; background: #fff; color: #b06a00; font: 900 50px ID; }
"""
    def media(k, f, pos):
        if not f: return ""
        if f.endswith(".mp4"): return f'<video id="m{k}" src="w/{f}" muted playsinline data-start="{M[k][0]}" data-duration="{M[k][1]}" data-track-index="1" style="object-position:{pos}"></video>'
        if k == "h5": return "".join(f'<img id="m{k}{j}" src="w/{x}" style="object-position:{pos}">' for j, x in enumerate(("cut1.jpg", "cut2.jpg", "cut4.jpg")))
        return f'<img id="m{k}" src="w/{f}" style="object-position:{pos}">'
    body = '<div id="bg"></div>'
    for k, col, f, pos, t1, t2, pr, ring in SC:
        if f:
            body += f'<div class="tv" id="tv{k}"><div class="live"><i></i>EN DIRECT</div>{media(k, f, pos)}'
            if ring: body += f'<div class="ring" id="r{k}" style="left:{ring[0] - ring[2] / 2 * 1.0}%;top:{ring[1] - ring[2] * 960 / 1080 / 2}%;width:{ring[2]}%;height:{ring[2] * 960 / 1080}%"></div>'
            body += "</div>"
        if k not in ("h0", "h7"):
            body += f'<div class="lt" id="lt{k}" style="--c:{col[2]}"><div class="tag">KADIO TV</div><div class="t1">{e(t1)}</div><div class="t2">{e(t2)}</div><div class="pr">{e(pr)}</div></div>'
    body += '<div id="title"><div class="k">Kadio<em>TV</em></div><div class="s">LES ŒUVRES DU SALON</div></div>'
    body += '<div id="outro"><div class="card"><div class="h">Réserve<em>ta place.</em></div><div class="l">Kadio Coiffure<br>615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div><div class="btn">Réserver</div></div></div>'
    body += ('<div id="host"><video id="hv" src="host.webm" muted playsinline></video></div>' if host_vid else '<div id="host"><img src="host.png"></div>')
    body += "".join(f'<div class="cap" id="c{k}">' + "".join(f'<span class="cw">{e(w)}</span>' for w in L[k].split()) + "</div>" for k, *_ in SC)
    js = "const SC = " + json.dumps([[k, c] for k, c, *_ in SC]) + ", M = " + json.dumps(M) + ";\n" + """
SC.forEach(function (s, i) { const k = s[0], c = s[1], m = M[k], t0 = m[0], t1 = m[0] + m[1];
  tl.set("#bg", { background: "radial-gradient(120% 80% at 40% 25%, " + c[0] + " 0%, " + c[1] + " 45%, " + c[2] + " 100%)" }, i ? t0 : 0);
  if (document.querySelector("#tv" + k)) { show("#tv" + k, t0, t1); fin("#tv" + k, t0, .5, { y: -80, opacity: 0, rotation: -2, scale: .94 }, { y: 0, opacity: 1, rotation: 0, scale: 1, ease: "power3.out" });
    document.querySelectorAll("#tv" + k + " img").forEach(function (im, j, all) { const n = all.length, a = t0 + m[1] * j / n, b = t0 + m[1] * (j + 1) / n; show(im, a, b);
      tl.fromTo(im, { scale: 1.02 }, { scale: 1.12, duration: b - a, ease: "none", immediateRender: false }, a); if (j) cue(a, "shutter.wav", .2); });
    const r = "#r" + k; if (document.querySelector(r)) { show(r, m[2] + m[3] * .45, t1 - .2); fin(r, m[2] + m[3] * .45, .45, { scale: 1.8, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(1.6)" });
      tl.to(r, { scale: 1.08, duration: .35, yoyo: true, repeat: 3, ease: "sine.inOut" }, m[2] + m[3] * .45 + .5); cue(m[2] + m[3] * .45, "pop-long.wav", .2); } }
  if (document.querySelector("#lt" + k)) { show("#lt" + k, t0 + .2, t1); fin("#lt" + k + " > div", t0 + .2, .4, { opacity: 0, x: -60 }, { opacity: 1, x: 0, stagger: .1, ease: "power3.out" }); cue(t0 + .5, "pop-bubble.wav", .18); }
  cue(t0, i ? "whoosh-fast.wav" : "whoosh-cine.wav", .22);
  // animateur : petit saut à chaque scène, hochements pendant qu'il parle
  if (i) tl.fromTo("#host", { y: 0 }, { keyframes: [{ y: -26, rotation: -1.5 }, { y: 0, rotation: 0 }], duration: .45, ease: "power2.out", immediateRender: false }, t0);
  for (let x = m[2]; x < m[2] + m[3] - .3; x += .55) tl.fromTo("#host", { scale: 1 }, { keyframes: [{ scale: 1.012, rotation: (x * 7 % 2) - 1 }, { scale: 1, rotation: 0 }], duration: .5, ease: "sine.inOut", immediateRender: false }, x);
  // sous-titres karaoké
  const cp = "#c" + k; show(cp, m[2], t1); const ws = document.querySelectorAll(cp + " .cw");
  ws.forEach(function (w, j) { tl.set(w, { opacity: .4 }, 0); tl.to(w, { opacity: 1, duration: .08 }, m[2] + m[3] * j / ws.length); });
});
fin("#host", .05, .7, { x: 700 }, { x: 0, ease: "power4.out" });
const H0 = M.h0; show("#title", H0[0], H0[0] + H0[1]); fin("#title .k", H0[0] + .2, .6, { opacity: 0, scale: 1.3, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(H0[0] + .2, "bass.wav", .35);
fin("#title .s", H0[0] + .7, .45, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "back.out(2)" });
const H7 = M.h7; show("#outro", H7[0], null); fin("#outro .card", H7[0] + .1, .55, { opacity: 0, y: 60, scale: .95 }, { opacity: 1, y: 0, scale: 1, ease: "power3.out" });
fin("#outro .btn", H7[0] + 1.0, .45, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(H7[0] + 1.0, "pop-hard.wav", .25);
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio TV", css, body, js, T, ("m31", 0)))
elif F == "k20h":
    # « KADIO 20H » : journal télévisé de la coiffure — présentateur animé (lèvres synchronisées, voix native), écran des sujets, bandeau défilant, météo capillaire
    import subprocess
    KD = os.path.join(R, "..", "kadiotv"); L = json.load(open(os.path.join(KD, "lignes20h.json")))
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    os.makedirs(os.path.join(D, "w"), exist_ok=True)
    for f in ("knotless.png", "stitch.png", "swirl.png", "barrel.png", "cut1.jpg", "cut2.jpg", "cut4.jpg"): shutil.copy(os.path.join(KD, "src", f), os.path.join(D, "w", f))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(KD, "src", "locks.mp4"), "-an", "-vf", "scale=-2:1080,fps=30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(D, "w", "locks.mp4")], check=True)
    K = ["a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"]; M, vo, t = {}, [], 2.4
    for k in K:
        src = os.path.join(KD, "vid", k + ".mp4"); d = round(probe(src) - .05, 2)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", "chromakey=0x00FF00:0.16:0.06,despill=type=green,format=yuva420p", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "3M", "-auto-alt-ref", "0", os.path.join(D, k + ".webm")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", "48000", "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - .1:.2f}:d=0.1", os.path.join(D, k + ".wav")], check=True)
        vo.append(dict(file=k + ".wav", t=round(t, 2))); M[k] = (round(t, 2), d); t += d
    TE = round(t, 2); T = round(TE + .6, 2); json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    css = """
@font-face { font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
@font-face { font-family: CI; src: url(fonts/cormorant-garamond-latin-600-italic.woff2); font-weight: 600; font-style: italic; }
#root { background: #1a2cff; color: #fff; font-family: ID; }
#studio { position: absolute; inset: 0; }
#beams { position: absolute; inset: 0; background: repeating-linear-gradient(100deg, rgba(255,255,255,.07) 0 60px, transparent 60px 170px); mix-blend-mode: screen; }
#floor { position: absolute; left: 0; right: 0; top: 1430px; bottom: 0; background: linear-gradient(180deg, rgba(255,255,255,.18), rgba(255,255,255,.02)); }
#ring { position: absolute; left: 50%; top: 1120px; width: 900px; height: 900px; margin: -450px 0 0 -450px; border-radius: 50%; border: 3px solid rgba(255,255,255,.25); box-shadow: 0 0 120px rgba(255,255,255,.18) inset; }
#bug { position: absolute; left: 40px; top: 50px; display: flex; gap: 14px; align-items: center; z-index: 40; }
#bug .lg { padding: 12px 22px; border-radius: 14px; background: #fff; color: #1a2cff; font: 900 38px ID; letter-spacing: -.02em; } #bug .lg b { color: #ff2d55; }
#bug .live { padding: 10px 18px; border-radius: 12px; background: #ff2d55; font: 900 26px ID; letter-spacing: .14em; }
#bug .clk { font: 900 34px ID; font-variant-numeric: tabular-nums; opacity: .95; }
.scr { position: absolute; left: 50px; top: 150px; width: 980px; height: 720px; border-radius: 36px; overflow: hidden; border: 6px solid rgba(255,255,255,.9); box-shadow: 0 30px 90px rgba(0,0,0,.35); background: #0d1440; visibility: hidden; z-index: 10; }
.scr > img, .scr > video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.scr .lt { position: absolute; left: 0; right: 0; bottom: 0; padding: 22px 30px; background: linear-gradient(90deg, #fff 0 60%, rgba(255,255,255,.85)); color: #111; display: flex; align-items: center; gap: 18px; z-index: 3; }
.scr .lt .tg { padding: 8px 14px; border-radius: 10px; background: var(--c); color: #fff; font: 900 24px ID; letter-spacing: .14em; flex: none; }
.scr .lt .tt { font: 900 40px/1 ID; letter-spacing: -.02em; } .scr .lt .pr { margin-left: auto; font: 900 36px ID; color: var(--c); white-space: nowrap; }
.scr .badge { position: absolute; left: 24px; top: 22px; padding: 10px 18px; border-radius: 12px; background: #ff2d55; font: 900 26px ID; letter-spacing: .12em; z-index: 3; }
.grid4 { position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 6px; }
.grid4 img { width: 100%; height: 100%; object-fit: cover; }
.wx { position: absolute; inset: 0; background: linear-gradient(160deg, #6fc3ff, #2a6bff); padding: 40px; }
.wx .h { font: 900 34px ID; letter-spacing: .2em; } .wx .big { font: 900 130px/1 ID; margin-top: 20px; } .wx .s { font: 800 40px ID; margin-top: 8px; }
.wx .ic { position: absolute; right: 50px; top: 70px; font-size: 220px; line-height: 1; }
.wx .row { position: absolute; left: 40px; right: 40px; bottom: 120px; display: flex; gap: 16px; }
.wx .row div { flex: 1; padding: 18px; border-radius: 22px; background: rgba(255,255,255,.22); text-align: center; font: 800 30px/1.3 ID; }
.wx .row b { display: block; font: 900 44px ID; }
.card8 { position: absolute; inset: 0; background: linear-gradient(160deg, #ffcf6a, #e08a10); color: #3a2200; padding: 60px 50px; }
.card8 .h { font: 900 96px/0.95 ID; letter-spacing: -.04em; color: #fff; } .card8 .h em { font: italic 600 100px CI; color: #fff7d6; }
.card8 .l { margin-top: 26px; font: 800 40px/1.5 ID; color: #fff; }
.logo20 { position: absolute; inset: 0; display: grid; place-items: center; background: radial-gradient(circle at 50% 45%, #3b5bff, #0d1a8a); }
.logo20 .t { font: 900 150px/0.9 ID; letter-spacing: -.05em; text-align: center; } .logo20 .t b { color: #ff2d55; } .logo20 .s { font: 800 34px ID; letter-spacing: .3em; text-align: center; margin-top: 20px; }
#anchor { position: absolute; left: 235px; top: 790px; width: 610px; z-index: 20; }
#anchor video { position: absolute; left: 0; top: 0; width: 610px; }
#deskx { position: absolute; left: 0; right: 0; top: 1610px; height: 170px; background: linear-gradient(180deg, rgba(255,255,255,.55), rgba(255,255,255,.12)); border-top: 4px solid rgba(255,255,255,.85); z-index: 19; }
#tick { position: absolute; left: 0; right: 0; top: 1800px; height: 120px; background: #fff; color: #111; z-index: 45; overflow: hidden; display: flex; align-items: center; }
#tick .lb { position: relative; z-index: 2; height: 100%; padding: 0 28px; display: flex; align-items: center; background: #ff2d55; color: #fff; font: 900 36px ID; letter-spacing: .1em; }
#tick .tx { position: absolute; left: 0; white-space: nowrap; font: 800 40px ID; }
#sub { position: absolute; left: 40px; right: 40px; top: 1652px; height: 136px; border-radius: 26px; background: rgba(10,12,40,.72); backdrop-filter: blur(10px); text-align: center; font: 900 40px/1.15 ID; z-index: 44; display: grid; place-items: center; }
.sb { padding: 0 24px; top: 50%; transform: translateY(-50%); }
.sb { position: absolute; left: 0; right: 0; visibility: hidden; }
.sb .cw { display: inline-block; margin: 0 .1em; opacity: .45; }
#sting { position: absolute; inset: 0; z-index: 60; background: radial-gradient(circle at 50% 45%, #3b5bff, #0d1a8a); display: grid; place-items: center; }
#sting .t { font: 900 220px/0.85 ID; letter-spacing: -.06em; text-align: center; } #sting .t b { color: #ff2d55; display: block; }
#sting .s { font: 800 40px ID; letter-spacing: .3em; text-align: center; margin-top: 30px; }
"""
    sp = lambda col, tg, tt, pr: f'<div class="lt" style="--c:{col}"><div class="tg">{e(tg)}</div><div class="tt">{e(tt)}</div><div class="pr">{e(pr)}</div></div>'
    S = {"a0": '<div class="logo20"><div><div class="t">KADIO<br><b>20H</b></div><div class="s">LE JOURNAL DE LA COIFFURE</div></div></div>',
         "a1": '<div class="grid4"><img src="w/knotless.png"><img src="w/stitch.png" style="object-position:50% 55%"><img src="w/swirl.png"><img src="w/barrel.png" style="object-position:50% 40%"></div>' + sp("#ff2d55", "À LA UNE", "Épidémie de belles coiffures", "Longueuil"),
         "a2": '<img src="w/knotless.png" style="object-position:50% 70%">' + sp("#1a2cff", "SUJET 1", "Knotless + boucles", "Sur rendez-vous"),
         "a3": '<img src="w/stitch.png" style="object-position:50% 55%">' + sp("#0f8f86", "SUJET 2", "Nattes collées", "dès 40 $"),
         "a4": '<img src="w/swirl.png" style="object-position:50% 50%">' + sp("#7a3fff", "SUJET 3", "Motif tracé main", "dès 60 $"),
         "a5": '<img id="c5a" src="w/barrel.png" style="object-position:50% 40%"><img id="c5b" src="w/cut1.jpg" style="object-position:50% 35%"><img id="c5c" src="w/cut4.jpg" style="object-position:50% 35%">' + sp("#e0601f", "BARBIER", "Twists · dégradé · contour", "50 $ · 60 $"),
         "a6": '<div class="wx"><div class="h">MÉTÉO CAPILLAIRE</div><div class="big">90 %</div><div class="s">risque de frisottis</div><div class="ic">☁</div><div class="row"><div>Ce soir<b>Bonnet</b></div><div>Demain<b>Satin</b></div><div>Samedi<b>Tresses</b></div></div></div>',
         "a7": f'<video id="lk" src="w/locks.mp4" muted playsinline data-start="{M["a7"][0]}" data-duration="{M["a7"][1]}" data-track-index="1" style="object-position:35% 45%"></video><div class="badge">EN DIRECT DU SALON</div>' + sp("#d6336c", "REPORTAGE", "Mèches bordeaux", "Sur rendez-vous"),
         "a8": '<div class="card8"><div class="h">Réserve<br><em>ta place.</em></div><div class="l">Kadio Coiffure<br>615, Antoinette-Robidoux · Longueuil<br>514 919-5970 · kadiocoiffure.com</div></div>'}
    body = '<div id="studio"></div><div id="beams"></div><div id="ring"></div><div id="floor"></div>'
    body += '<div id="bug"><div class="lg">KADIO <b>20H</b></div><div class="live">EN DIRECT</div><div class="clk">20:00</div></div>'
    body += "".join(f'<div class="scr" id="s{k}">{S[k]}</div>' for k in K)
    body += '<div id="deskx"></div><div id="anchor">' + "".join(f'<video id="v{k}" src="{k}.webm" muted playsinline data-start="{M[k][0]}" data-duration="{M[k][1]}" data-track-index="{2 + i % 2}"></video>' for i, k in enumerate(K)) + "</div>"
    body += '<div id="sub">' + "".join(f'<div class="sb" id="u{k}">' + "".join(f'<span class="cw">{e(w)}</span>' for w in L[k].split()) + "</div>" for k in K) + "</div>"
    TICK = "  ●  DERNIÈRE MINUTE : un client a souri en voyant son contour  ●  Les nattes collées de Kadio : « plus droites qu'une règle », selon un témoin  ●  Réserve au 514 919-5970  ●  kadiocoiffure.com  ●  615, Antoinette-Robidoux, Longueuil"
    body += f'<div id="tick"><div class="lb">FLASH</div><div class="tx">{e(TICK * 2)}</div></div>'
    body += '<div id="sting"><div><div class="t">KADIO<b>20H</b></div><div class="s">LE JOURNAL DE LA COIFFURE</div></div></div>'
    PAL = {"a0": ("#3b5bff", "#1a2cff", "#071040"), "a1": ("#ff6b8b", "#d6336c", "#3a0820"), "a2": ("#5b7bff", "#1a2cff", "#071040"), "a3": ("#3fe0d0", "#13a89e", "#063c3a"),
           "a4": ("#c79bff", "#8e5cff", "#2a0f5a"), "a5": ("#ffb070", "#e0601f", "#5a1e08"), "a6": ("#8fd3ff", "#2a8bff", "#0a2a60"), "a7": ("#ff8fc0", "#d6336c", "#4a0a24"), "a8": ("#f5d36a", "#e0a020", "#5a3a00")}
    js = "const M = " + json.dumps(M) + ", KS = " + json.dumps(K) + ", PAL = " + json.dumps(PAL) + ", TE = " + str(TE) + ";\n" + """
// générique d'ouverture
tl.set("#sting", { autoAlpha: 1 }, 0); fin("#sting .t", .1, .6, { scale: 1.6, opacity: 0, filter: "blur(16px)" }, { scale: 1, opacity: 1, filter: "blur(0px)", ease: "power4.out" });
fin("#sting .s", .6, .4, { opacity: 0, letterSpacing: ".8em" }, { opacity: 1, letterSpacing: ".3em", ease: "power3.out" });
tl.to("#sting", { clipPath: "circle(0% at 50% 45%)", duration: .6, ease: "power4.in" }, 1.8); tl.set("#sting", { clipPath: "circle(150% at 50% 45%)" }, 0);
cue(.1, "whoosh-cine.wav", .35); cue(.15, "bass.wav", .45); cue(.6, "chime.wav", .3); cue(1.8, "whoosh-fast.wav", .3);
KS.forEach(function (k, i) { const t0 = M[k][0], t1 = t0 + M[k][1], c = PAL[k];
  tl.set("#studio", { background: "radial-gradient(120% 70% at 50% 35%, " + c[0] + " 0%, " + c[1] + " 50%, " + c[2] + " 100%)" }, i ? t0 : 0);
  show("#s" + k, t0, t1); fin("#s" + k, t0, .45, { y: -60, opacity: 0, rotationX: 25 }, { y: 0, opacity: 1, rotationX: 0, ease: "power3.out" });
  fin("#s" + k + " .lt", t0 + .4, .35, { x: -1000 }, { x: 0, ease: "power3.out" }); cue(t0, "swoosh-wind.wav", .16); if (i) cue(t0 + .4, "pop-bubble.wav", .15);
  document.querySelectorAll("#s" + k + " > img").forEach(function (im, j, all) { const n = all.length, a = t0 + M[k][1] * j / n, b = t0 + M[k][1] * (j + 1) / n; if (n > 1) show(im, a, b);
    tl.fromTo(im, { scale: 1.02 }, { scale: 1.12, duration: b - a, ease: "none", immediateRender: false }, a); });
  const ws = document.querySelectorAll("#u" + k + " .cw"); show("#u" + k, t0 + .1, t1 - .05);
  ws.forEach(function (w, j) { tl.set(w, { opacity: .45 }, 0); tl.to(w, { opacity: 1, duration: .08 }, t0 + .2 + (M[k][1] - .7) * j / ws.length); });
});
fin("#s" + "a1" + " .grid4 img", M.a1[0] + .2, .3, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, stagger: .12, ease: "back.out(1.8)" });
fin(".wx .big", M.a6[0] + .6, .45, { scale: 1.6, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2)" }); fin(".wx .row div", M.a6[0] + 1.2, .3, { y: 40, opacity: 0 }, { y: 0, opacity: 1, stagger: .15 }); cue(M.a6[0] + .6, "sparkle.wav", .3);
fin("#anchor", 2.0, .6, { y: 200, opacity: 0 }, { y: 0, opacity: 1, ease: "power3.out" }); fin("#deskx", 2.0, .5, { opacity: 0 }, { opacity: 1 });
// bandeau défilant
tl.fromTo("#tick .tx", { x: 300 }, { x: -3800, duration: TE + .6, ease: "none", immediateRender: false }, 0);
// horloge 20:00 → 20:01
tl.set("#bug .clk", { textContent: "20:01" }, TE - 3);
"""
    open(os.path.join(D, "index.html"), "w").write(page("KADIO 20H", css, body, js, T, ("m31", 0)))
elif F in ("kcard", "kcard_en"):
    # Pub motion design KADIO CARD : carte d'affaires numérique, rappels, fidélité (tampons), points, tableau de bord — couleurs du site
    import subprocess
    KD = os.path.join(R, "..", "kadiocard"); EN = F.endswith("_en"); VD = os.path.join(KD, "vo_en" if EN else "vo"); L = json.load(open(os.path.join(KD, "lignes_en.json" if EN else "lignes.json")))
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    K = list(L); M, vo, t = {}, [], .3
    for k in K:
        src_ = os.path.join(VD, k + "_court.wav") if os.path.exists(os.path.join(VD, k + "_court.wav")) else os.path.join(VD, k + ".wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src_, "-af", "atempo=1.1", os.path.join(D, k + ".wav")], check=True); d = probe(os.path.join(D, k + ".wav"))
        vo.append(dict(file=k + ".wav", t=round(t + .25, 2))); M[k] = (round(t, 2), round(d + .55, 2), round(t + .25, 2), round(d, 2)); t += d + .55
    T = round(t + .8, 2); json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    NAVY, CREAM, CORAL = "#1A1514", "#F4F1EC", "#9E1B2C"
    css = """
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-normal.woff2); font-weight: 500; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-italic.woff2); font-weight: 500; font-style: italic; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-700-normal.woff2); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
#root { background: #F4F1EC; color: #1A1514; font-family: IS; }
#bg { position: absolute; inset: 0; }
.sc { position: absolute; inset: 0; visibility: hidden; }
.tag { position: absolute; left: 0; right: 0; top: 150px; text-align: center; }
.tag .p { display: inline-block; padding: 12px 26px; border-radius: 999px; font: 700 30px IS; letter-spacing: .16em; background: rgba(255,255,255,.22); color: #fff; border: 2px solid rgba(255,255,255,.45); }
.tag .h { margin-top: 22px; font: 500 76px/1.04 PF; letter-spacing: -.01em; text-transform: uppercase; color: #fff; padding: 0 60px; }
.dark .tag .p { background: rgba(26,21,20,.08); color: #1A1514; border-color: rgba(26,21,20,.2); } .dark .tag .h { color: #1A1514; }
.logo { font: 600 52px PF; letter-spacing: .06em; } .logo b { color: #9E1B2C; }
/* carte KADIO */
.kc { position: absolute; width: 760px; height: 470px; border-radius: 44px; padding: 44px 48px; color: #fff; overflow: hidden;
  background: radial-gradient(120% 120% at 100% 0%, #a3202f 0%, #7a1424 40%, #4a0a12 100%); box-shadow: 0 40px 100px rgba(26,21,20,.45); }
.kc .lg { font: 600 30px PF; letter-spacing: .08em; } .kc .lg b { color: #D6C7B2; }
.kc .chip { position: absolute; right: 48px; top: 44px; width: 96px; height: 70px; border-radius: 18px; background: linear-gradient(135deg, #f3d07a, #c99a2e); }
.kc .nm { margin-top: 46px; font: 500 64px PF; letter-spacing: -.02em; } .kc .ty { font: 400 30px IS; opacity: .8; }
.kc .qt { margin-top: 14px; font: italic 500 30px PF; color: #D6C7B2; }
.kc .st { position: absolute; left: 48px; bottom: 40px; display: flex; gap: 12px; }
.kc .st i { width: 34px; height: 34px; border-radius: 50%; border: 3px solid rgba(255,255,255,.6); }
.kc .shine { position: absolute; inset: -50%; background: linear-gradient(105deg, transparent 40%, rgba(255,255,255,.35) 50%, transparent 60%); }
/* téléphone */
.phn { position: absolute; left: 50%; width: 620px; height: 1240px; margin-left: -310px; border-radius: 86px; background: #120e0d; border: 14px solid #3a2c28; box-shadow: 0 50px 120px rgba(0,0,0,.35); overflow: hidden; }
.phn .nt { position: absolute; left: 50%; top: 18px; width: 170px; height: 38px; margin-left: -85px; border-radius: 20px; background: #000; z-index: 5; }
.phn .in { position: absolute; inset: 0; padding: 90px 30px 30px; }
.phn .kc { width: 560px; height: 345px; padding: 30px 34px; border-radius: 34px; position: relative; } .phn .kc .nm { font-size: 46px; margin-top: 26px; } .phn .kc .lg { font-size: 26px; }
.phn .kc .chip { width: 70px; height: 52px; right: 34px; top: 30px; } .phn .kc .ty { font-size: 24px; } .phn .kc .qt { font-size: 22px; }
.btn { margin-top: 18px; padding: 26px; border-radius: 999px; background: #fff; color: #1A1514; text-align: center; font: 700 34px IS; }
.btn.c { background: #9E1B2C; color: #fff; }
.wal { font: 700 30px IS; color: #fff; display: flex; justify-content: space-between; margin-bottom: 18px; }
.wcard { height: 120px; border-radius: 26px; margin-bottom: -60px; position: relative; box-shadow: 0 -8px 20px rgba(0,0,0,.25); }
/* notifications */
.ls { position: absolute; inset: 0; background: linear-gradient(180deg, #7a1424, #1A1514); }
.ls .tm { text-align: center; color: #fff; font: 700 150px IS; margin-top: 120px; letter-spacing: -.03em; } .ls .dt { text-align: center; color: rgba(255,255,255,.85); font: 600 32px IS; }
.nf { position: absolute; left: 24px; right: 24px; padding: 22px 24px; border-radius: 30px; background: rgba(255,255,255,.88); color: #1A1514; display: flex; gap: 18px; align-items: center; font: 600 28px/1.25 IS; }
.nf .ic { width: 70px; height: 70px; border-radius: 18px; background: #1A1514; color: #9E1B2C; display: grid; place-items: center; font: 900 34px ID; flex: none; }
.nf small { display: block; font: 700 22px IS; color: #645955; }
/* tampons */
.stamps { position: absolute; left: 100px; right: 100px; top: 760px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 34px; }
.stamps i { aspect-ratio: 1; border-radius: 50%; border: 8px dashed rgba(255,255,255,.75); display: grid; place-items: center; font: 900 90px ID; color: #9E1B2C; font-style: normal; position: relative; }
.stamps i b { position: absolute; inset: -8px; border-radius: 50%; background: #fff; display: grid; place-items: center; font: 900 90px ID; color: #9E1B2C; }
.gift { position: absolute; left: 50%; top: 1260px; transform: translateX(-50%); padding: 30px 60px; border-radius: 999px; background: #F4F1EC; color: #1A1514 !important; color: #fff; font: 700 54px IS; white-space: nowrap; }
/* points */
.pts { position: absolute; left: 0; right: 0; top: 640px; text-align: center; font: 500 260px/1 PF; color: #fff; letter-spacing: -.05em; } .pts small { display: block; font: 700 50px IS; letter-spacing: .1em; margin-top: 10px; }
.bar { position: absolute; left: 120px; right: 120px; top: 1080px; height: 44px; border-radius: 999px; background: rgba(255,255,255,.3); overflow: hidden; } .bar i { position: absolute; left: 0; top: 0; bottom: 0; width: 0; background: #fff; border-radius: 999px; }
.plus { position: absolute; padding: 16px 30px; border-radius: 999px; background: #1A1514; color: #fff; font: 700 44px IS; }
.unl { position: absolute; left: 50%; top: 1200px; transform: translateX(-50%); padding: 28px 52px; border-radius: 30px; background: #fff; color: #1A1514; font: 700 48px IS; white-space: nowrap; box-shadow: 0 20px 60px rgba(0,0,0,.2); }
/* tableau de bord */
.db { position: absolute; left: 60px; right: 60px; top: 520px; padding: 40px; border-radius: 44px; background: #fff; box-shadow: 0 40px 100px rgba(26,21,20,.18); }
.db .hd { display: flex; justify-content: space-between; align-items: center; font: 700 34px IS; }
.kp { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 28px; }
.kp div { padding: 24px 20px; border-radius: 26px; background: #F4F1EC; font: 600 26px/1.2 IS; color: #645955; } .kp b { display: block; font: 900 74px ID; color: #1A1514; font-variant-numeric: tabular-nums; }
.kp div:nth-child(2) b { color: #9E1B2C; }
.cl { margin-top: 22px; display: flex; align-items: center; gap: 18px; padding: 20px; border-radius: 24px; border: 2px solid #E5DDD2; font: 700 30px IS; }
.cl .av { width: 64px; height: 64px; border-radius: 50%; background: #1A1514; color: #fff; display: grid; place-items: center; font: 700 28px IS; flex: none; }
.cl small { display: block; font: 600 22px IS; color: #645955; } .cl .ok { margin-left: auto; padding: 14px 22px; border-radius: 999px; background: #9E1B2C; color: #fff; font: 700 24px IS; white-space: nowrap; position: relative; }
.cl .ok em { position: absolute; inset: 0; border-radius: 999px; background: #2e9e5b; display: grid; place-items: center; font-style: normal; opacity: 0; }
/* pour qui / tarifs */
.who { position: absolute; left: 60px; right: 60px; top: 560px; display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }
.who div { padding: 30px; border-radius: 30px; background: rgba(255,255,255,.18); border: 2px solid rgba(255,255,255,.4); color: #fff; font: 700 42px IS; display: flex; gap: 18px; align-items: center; } .who span { font-size: 64px; }
.pr { position: absolute; left: 60px; right: 60px; top: 1010px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.pr div { padding: 30px 14px; border-radius: 30px; background: #fff; text-align: center; color: #1A1514; font: 600 26px IS; } .pr b { display: block; font: 500 80px PF; } .pr small { display: block; margin-top: 8px; font: 600 22px IS; opacity: .75; } .pr div:nth-child(2) { background: #9E1B2C; color: #fff; transform: scale(1.06); }
.prn { position: absolute; left: 70px; right: 70px; top: 1330px; text-align: center; color: #fff; font: 600 27px/1.45 IS; opacity: .92; }
/* fin */
.end .lgb { position: absolute; left: 0; right: 0; top: 560px; text-align: center; font: 500 150px/0.95 PF; letter-spacing: .02em; color: #F4F1EC; } .end .lgb b { color: #D6C7B2; display: block; font-style: italic; }
.end .tl { position: absolute; left: 0; right: 0; top: 920px; text-align: center; font: italic 500 50px PF; color: #fff; }
.end .cta { position: absolute; left: 50%; top: 1060px; transform: translateX(-50%); padding: 34px 70px; border-radius: 999px; background: #F4F1EC; color: #1A1514; font: 700 58px IS; white-space: nowrap; }
.end .url { position: absolute; left: 0; right: 0; top: 1220px; text-align: center; color: #fff; font: 700 44px IS; }
/* poubelle / carte papier */
.paper { position: absolute; left: 240px; top: 600px; width: 600px; height: 340px; border-radius: 16px; background: #fff; box-shadow: 0 20px 50px rgba(26,21,20,.2); padding: 40px; color: #1A1514; }
.paper .n { font: 700 50px IS; } .paper .l { margin-top: 18px; height: 16px; border-radius: 8px; background: #E5DDD2; } .paper .l.s { width: 60%; }
.bin { position: absolute; left: 390px; top: 1180px; width: 300px; height: 340px; } .bin .lid { position: absolute; left: -20px; right: -20px; top: 0; height: 40px; border-radius: 14px; background: #1A1514; transform-origin: 10% 100%; }
.bin .bd { position: absolute; left: 0; right: 0; top: 52px; bottom: 0; border-radius: 0 0 40px 40px; background: repeating-linear-gradient(90deg, #3a2c28 0 40px, #1A1514 40px 80px); }
/* QR porte */
.door { position: absolute; left: 60px; top: 520px; width: 420px; height: 600px; border-radius: 30px; background: #fff; padding: 30px; text-align: center; box-shadow: 0 30px 80px rgba(0,0,0,.25); }
.door .q { width: 340px; height: 340px; margin: 10px auto; display: grid; grid-template-columns: repeat(13, 1fr); gap: 3px; } .door .q i { background: #1A1514; } .door .q i.o { background: transparent; }
.door .t { font: 700 34px IS; } .door .s { font: 600 26px IS; color: #645955; margin-top: 8px; }
.door .lg { font: 600 34px PF; letter-spacing: .06em; margin-bottom: 10px; } .door .lg b { color: #9E1B2C; }
.phn.sm { left: auto; right: 60px; margin: 0; width: 470px; height: 940px; top: 480px; border-radius: 70px; }
.scan { position: absolute; left: 0; right: 0; height: 8px; background: #9E1B2C; box-shadow: 0 0 30px #9E1B2C; top: 60px; z-index: 4; }
/* sous-titres */
.cap { position: absolute; left: 60px; right: 60px; top: 1640px; text-align: center; font: 700 48px/1.2 IS; visibility: hidden; z-index: 50; }
.cap .w { display: inline-block; margin: 0 .1em; opacity: .38; }
#finger { position: absolute; width: 100px; height: 100px; border-radius: 50%; background: rgba(255,255,255,.95); box-shadow: 0 12px 40px rgba(0,0,0,.35); z-index: 60; visibility: hidden; left: 0; top: 0; }
#ripple { position: absolute; width: 100px; height: 100px; border-radius: 50%; border: 6px solid #fff; z-index: 59; visibility: hidden; left: 0; top: 0; }
"""
    import random; rnd = random.Random(9)
    qr = "".join('<i></i>' if (r in (0, 12) or c in (0, 12) or rnd.random() > .5) else '<i class="o"></i>' for r in range(13) for c in range(13))
    KC = lambda ex="": f'<div class="kc"><div class="shine"></div><div class="lg">KADIO <b>CARD</b></div><div class="chip"></div><div class="nm">Atelier Lumière</div><div class="ty">Salon / beauté</div><div class="qt">« La carte qui ne se perd jamais. »</div>{ex}</div>'
    TAG = lambda p, h: f'<div class="tag"><div class="p">{e(p)}</div><div class="h">{h}</div></div>'
    SC = {
     "k0": ("dark", TAG("CARTE PAPIER", "Ça se perd.<br>Ça se jette.") + '<div class="paper"><div class="n">Atelier Lumière</div><div class="l"></div><div class="l s"></div><div class="l"></div></div><div class="bin"><div class="lid"></div><div class="bd"></div></div>'),
     "k1": ("", '<div class="tag"><div class="h" style="font:500 130px/0.95 PF">KADIO<br><span style="color:#D6C7B2;font-style:italic">CARD</span></div></div><div id="k1c" style="position:absolute;left:160px;top:760px">' + KC('<div class="st">' + '<i></i>' * 8 + '</div>') + '</div><div class="tag" style="top:1320px"><div class="h" style="font:italic 500 60px PF;text-transform:none">La carte qui ne se perd jamais.</div></div>'),
     "k2": ("", TAG("CÔTÉ CLIENT", "Un scan.<br>Dans le téléphone.") + f'<div class="door"><div class="lg">KADIO <b>CARD</b></div><div class="q">{qr}</div><div class="t">Scannez-moi</div><div class="s">Aucune appli à installer</div></div>'
            + '<div class="phn sm"><div class="nt"></div><div class="in" style="padding:80px 22px"><div class="scan"></div><div class="wal"><span>Wallet</span><span>+</span></div><div class="wcard" style="background:#D6C7B2"></div><div class="wcard" style="background:#645955"></div><div id="k2c" style="transform:scale(.74);transform-origin:0 0;margin-top:70px">' + KC() + '</div><div class="btn" id="k2b" style="margin-top:-60px;font-size:26px">Apple Wallet · Google Wallet</div></div></div>'),
     "k3": ("dark", TAG("CARTE D'AFFAIRES", "Toujours<br>à portée de main.") + '<div class="phn" style="top:500px;height:1100px"><div class="nt"></div><div class="in">' + KC() + '<div class="btn c" id="k3a">📞 Appeler</div><div class="btn" id="k3b">👤 Ajouter aux contacts</div><div class="btn" id="k3c">📍 Itinéraire</div></div></div>'),
     "k4": ("", TAG("RAPPELS AUTOMATIQUES", "Il revient.<br>Sans que tu relances.") + '<div class="phn" style="top:520px;height:1080px"><div class="nt"></div><div class="ls"><div class="tm">9:41</div><div class="dt">mardi 9 décembre</div>'
            + '<div class="nf" id="n1" style="top:420px"><div class="ic">K</div><div><small>ATELIER LUMIÈRE · il y a 2 sem.</small>Ça fait 3 semaines ✂️ Ta place t\'attend !</div></div>'
            + '<div class="nf" id="n2" style="top:590px"><div class="ic">K</div><div><small>ATELIER LUMIÈRE · maintenant</small>Rappel : réserve ton prochain soin.</div></div>'
            + '<div class="btn c" id="n3" style="position:absolute;left:24px;right:24px;top:790px">✓ Je suis venu(e)</div></div></div>'),
     "k5": ("", TAG("CARTE DE FIDÉLITÉ", "Huit tampons.<br>Un soin offert.") + '<div class="stamps">' + "".join(f'<i><b id="s{j}">K</b></i>' for j in range(8)) + '</div><div class="gift">🎁 Soin offert !</div>'),
     "k6": ("", TAG("CARTE À POINTS", "Il cumule.<br>Il revient.") + '<div class="pts"><span id="pv">0</span><small>POINTS</small></div><div class="bar"><i></i></div>'
            + '<div class="plus" id="p1" style="left:110px;top:560px">+120</div><div class="plus" id="p2" style="right:110px;top:600px">+180</div><div class="plus" id="p3" style="left:200px;top:960px">+200</div><div class="unl">🏆 Récompense débloquée</div>'),
     "k7": ("dark", TAG("CÔTÉ COMMERÇANT", "Tu vois tout.") + '<div class="db"><div class="hd"><span class="logo" style="font-size:40px">KADIO <b>CARD</b></span><span>Tableau de bord</span></div>'
            + '<div class="kp"><div><b id="d1">0</b>cartes ajoutées</div><div><b id="d2">0</b>clients revenus</div><div><b id="d3">0</b>rappels prévus</div></div>'
            + '<div class="cl"><div class="av">AM</div><div>Aminata M.<small>Dernière visite : il y a 21 j</small></div><div class="ok" id="ok1">Confirmer le passage<em>✓ Venu(e)</em></div></div>'
            + '<div class="cl"><div class="av">JT</div><div>Jordan T.<small>Prochain rappel : demain</small></div><div class="ok" style="background:#1A1514">Rappel prévu</div></div>'
            + '<div class="cl"><div class="av">SK</div><div>Sophie K.<small>A ajouté la carte · aujourd\'hui</small></div><div class="ok" style="background:#645955">Nouvelle</div></div></div>'),
     "k8": ("", TAG("POUR QUI ?", "Pour tous ceux<br>qui ont des clients.") + '<div class="who"><div><span>💈</span>Salons</div><div><span>🍽️</span>Restaurants</div><div><span>🎪</span>Artistes</div><div><span>💼</span>Indépendants</div></div>'
            + '<div class="pr"><div><b>15 $</b>/mois<br>Essentielle<small>1<sup>er</sup> mois 94 $</small></div><div><b>39 $</b>/mois<br>Pro<small>1<sup>er</sup> mois 268 $</small></div><div><b>79 $</b>/mois<br>Premium<small>1<sup>er</sup> mois 458 $</small></div></div><div class="prn">1<sup>er</sup> mois clé en main : conception, cartes, QR, mise en service, formation<br>En dollars canadiens · taxes en sus · sans engagement</div>'),
     "k9": ("end", '<div class="lgb">KADIO<b>CARD</b></div><div class="tl">La carte qui ne se perd jamais.</div><div class="cta">Crée ta carte</div><div class="url">kadiocard.org</div>'),
    }
    PAL = {"k0": ("#FAF8F5", "#F4F1EC", "#E5DDD2"), "k1": ("#a3202f", "#5a0f18", "#1A1514"), "k2": ("#6a1d45", "#33102a", "#140a10"), "k3": ("#FAF8F5", "#F4F1EC", "#E5DDD2"),
           "k4": ("#b3263a", "#6B0F1A", "#1f0c0e"), "k5": ("#8a6a3a", "#3a2a18", "#15100b"), "k6": ("#c79a5a", "#6b4a22", "#1c140c"), "k7": ("#FAF8F5", "#F4F1EC", "#E5DDD2"),
           "k8": ("#7a4a3e", "#3a221c", "#120e0d"), "k9": ("#a3202f", "#5a0f18", "#1A1514")}
    body = '<div id="bg"></div>' + "".join(f'<div class="sc {SC[k][0]}" id="{k}">{SC[k][1]}</div>' for k in K)
    import re as _re
    def chunks(t):
        out, cur = [], []
        for w in t.split():
            cur.append(w)
            if len(cur) >= 9 or (len(cur) >= 5 and _re.search(r"[.:!?,]$", w)): out.append(cur); cur = []
        if cur: out.append(cur)
        return out
    CH = {k: chunks(L[k]) for k in K}
    body += "".join(f'<div class="cap" id="c{k}_{n}" style="color:{NAVY if SC[k][0] == "dark" else "#fff"}">' + "".join(f'<span class="w">{e(w)}</span>' for w in ws) + "</div>" for k in K for n, ws in enumerate(CH[k]))
    body += '<div id="ripple"></div><div id="finger"></div>'
    js = "const M = " + json.dumps(M) + ", KS = " + json.dumps(K) + ", PAL = " + json.dumps(PAL) + ";\n" + """
function tap(x, y, t, s) { tl.set("#finger", { x: x - 50, y: y - 50 }, t - .4); show("#finger", t - .4, t + .4);
  fin("#finger", t - .4, .3, { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, ease: "power2.out" }); tl.to("#finger", { scale: .82, duration: .08 }, t); tl.to("#finger", { scale: 1, duration: .12 }, t + .08);
  tl.set("#ripple", { x: x - 50, y: y - 50 }, t); show("#ripple", t, t + .5); fin("#ripple", t, .45, { scale: .5, opacity: 1 }, { scale: 2.3, opacity: 0, ease: "power2.out" }); cue(t, s || "click.wav", .35); }
KS.forEach(function (k, i) { const m = M[k], t0 = m[0], t1 = t0 + m[1], c = PAL[k];
  tl.set("#bg", { background: "radial-gradient(120% 80% at 50% 30%, " + c[0] + " 0%, " + c[1] + " 50%, " + c[2] + " 100%)" }, i ? t0 : 0);
  show("#" + k, t0, i === KS.length - 1 ? null : t1); if (i) fin("#" + k, t0, .35, { clipPath: "circle(0% at 50% 50%)" }, { clipPath: "circle(150% at 50% 50%)", ease: "power3.inOut" });
  fin("#" + k + " .tag .p", t0 + .15, .35, { opacity: 0, y: -20 }, { opacity: 1, y: 0, ease: "power3.out" });
  fin("#" + k + " .tag .h", t0 + .25, .5, { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", ease: "power3.out" });
  cue(t0, i ? "whoosh-fast.wav" : "woosh-air.wav", .22);
  const parts = [...document.querySelectorAll('[id^="c' + k + '_"]')], tot = parts.reduce(function (a, q) { return a + q.querySelectorAll(".w").length; }, 0); let acc = 0;
  parts.forEach(function (q, n) { const ws = q.querySelectorAll(".w"), a = m[2] + m[3] * acc / tot, b = n === parts.length - 1 ? t1 - .05 : m[2] + m[3] * (acc + ws.length) / tot;
    show(q, a, b); ws.forEach(function (w, j) { tl.set(w, { opacity: .38 }, 0); tl.to(w, { opacity: 1, duration: .08 }, a + (b - a) * j / ws.length * (n === parts.length - 1 ? (m[2] + m[3] - a) / (b - a) : 1)); }); acc += ws.length; });
});
// k0 : la carte papier tombe dans la poubelle
const A = M.k0[0]; fin(".paper", A + .3, .5, { y: -300, rotation: -8, opacity: 0 }, { y: 0, rotation: -3, opacity: 1, ease: "back.out(1.6)" });
tl.to(".bin .lid", { rotation: -40, duration: .25 }, A + 1.6); tl.to(".paper", { y: 640, x: 0, rotation: 30, scale: .3, duration: .6, ease: "power2.in" }, A + 1.8);
tl.to(".bin .lid", { rotation: 0, duration: .15 }, A + 2.4); tl.fromTo(".bin", { x: 0 }, { keyframes: [{ x: -10 }, { x: 8 }, { x: 0 }], duration: .25, immediateRender: false }, A + 2.45);
cue(A + 1.8, "swoosh-wind.wav", .3); cue(A + 2.45, "cut_hit_sub.wav", .45);
// k1 : la carte arrive en 3D, reflet
const B = M.k1[0]; fin("#k1c", B + .4, .8, { rotationY: -70, rotationX: 20, scale: .5, opacity: 0 }, { rotationY: 0, rotationX: 0, scale: 1, opacity: 1, ease: "power4.out" }); cue(B + .4, "bass.wav", .4);
tl.fromTo("#k1c .shine", { x: -700 }, { x: 700, duration: .9, ease: "power2.inOut", immediateRender: false }, B + 1.4); cue(B + 1.4, "sparkle.wav", .3);
fin("#k1 .tag:last-child .h", B + 1.6, .5, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
// k2 : scan du QR → la carte entre dans le Wallet
const C = M.k2[0]; fin(".door", C + .3, .5, { x: -500 }, { x: 0, ease: "power3.out" }); fin(".phn.sm", C + .5, .5, { x: 600 }, { x: 0, ease: "power3.out" });
tl.fromTo("#k2 .scan", { y: 0 }, { y: 760, duration: .7, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }, C + 1.2); cue(C + 1.3, "shutter.wav", .3);
fin("#k2c", C + 2.8, .6, { y: -700, opacity: 0 }, { y: 0, opacity: 1, ease: "back.out(1.4)" }); cue(C + 2.9, "notif-positive.wav", .35); fin("#k2b", C + 3.4, .4, { opacity: 0, y: 20 }, { opacity: 1, y: 0 });
// k3 : boutons de la carte d'affaires
const D3 = M.k3[0]; fin("#k3 .phn", D3 + .3, .6, { y: 900 }, { y: 0, ease: "power4.out" }); fin("#k3 .btn", D3 + .8, .3, { opacity: 0, y: 30 }, { opacity: 1, y: 0, stagger: .15 });
tap(540, 500 + 90 + 345 + 18 + 45, D3 + 2.0); tap(540, 500 + 90 + 345 + 2 * 18 + 3 * 45 + 25, D3 + 3.0, "pop-bubble.wav"); tap(540, 500 + 90 + 345 + 3 * 18 + 5 * 45 + 50, D3 + 4.0, "pop-bubble.wav");
// k4 : notifications qui arrivent, « Je suis venu(e) »
const E4 = M.k4[0]; fin("#k4 .phn", E4 + .3, .6, { y: 900 }, { y: 0, ease: "power4.out" });
fin("#n1", E4 + 1.1, .45, { y: -200, opacity: 0 }, { y: 0, opacity: 1, ease: "back.out(1.6)" }); cue(E4 + 1.1, "notif-positive.wav", .35);
fin("#n2", E4 + 2.2, .45, { y: -200, opacity: 0 }, { y: 0, opacity: 1, ease: "back.out(1.6)" }); cue(E4 + 2.2, "notif-positive.wav", .35);
fin("#n3", E4 + 3.0, .4, { scale: .7, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2)" }); tap(540, 520 + 790 + 45, E4 + 3.8, "chime.wav");
// k5 : tampons un par un
const F5 = M.k5[0]; fin(".stamps i", F5 + .3, .3, { scale: 0 }, { scale: 1, stagger: .06, ease: "back.out(2)" });
for (let j = 0; j < 8; j++) { const tt = F5 + 1.0 + j * (Math.max(2.6, M.k5[1] - 2.2) / 8); fin("#s" + j, tt, .25, { scale: 2.2, opacity: 0, rotation: -25 }, { scale: 1, opacity: 1, rotation: 0, ease: "back.out(2)" }); cue(tt, j === 7 ? "cut_hit_sub.wav" : "pop-hard.wav", j === 7 ? .4 : .2); }
fin(".gift", F5 + M.k5[1] - 1.1, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(F5 + M.k5[1] - 1.1, "sparkle.wav", .35);
// k6 : compteur de points
const G6 = M.k6[0], pv = { v: 0 }; [[M.k6[1] * .2, 120, "#p1"], [M.k6[1] * .4, 300, "#p2"], [M.k6[1] * .6, 500, "#p3"]].forEach(function (s) { fin(s[2], G6 + s[0], .4, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2)" }); cue(G6 + s[0], "pop-bubble.wav", .2);
  tl.to(pv, { v: s[1], duration: .6, ease: "power2.out", onUpdate: function () { document.getElementById("pv").textContent = Math.round(pv.v); } }, G6 + s[0]); });
tl.set(pv, { v: 0 }, 0); tl.call(function () { document.getElementById("pv").textContent = Math.round(pv.v); }, null, 0);
tl.fromTo(".bar i", { width: "0%" }, { width: "100%", duration: M.k6[1] * .5, ease: "power1.inOut", immediateRender: false }, G6 + M.k6[1] * .2);
fin(".unl", G6 + M.k6[1] * .72, .4, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2)" }); cue(G6 + M.k6[1] * .72, "sparkle.wav", .35);
// k7 : tableau de bord, chiffres qui montent, confirmation d'un passage
const H7 = M.k7[0]; fin(".db", H7 + .3, .6, { y: 600, opacity: 0 }, { y: 0, opacity: 1, ease: "power4.out" }); fin(".cl", H7 + 1.0, .35, { opacity: 0, x: 60 }, { opacity: 1, x: 0, stagger: .15 });
[["d1", 128], ["d2", 74], ["d3", 31]].forEach(function (s, j) { const o = { v: 0 }; tl.to(o, { v: s[1], duration: 1.2, ease: "power2.out", onUpdate: function () { document.getElementById(s[0]).textContent = Math.round(o.v); } }, H7 + .7 + j * .15);
  tl.call(function () { document.getElementById(s[0]).textContent = "0"; }, null, 0); });
tap(860, 520 + 40 + 50 + 28 + 170 + 22 + 50, H7 + 3.4, "chime.wav"); fin("#ok1 em", H7 + 3.45, .3, { opacity: 0, scale: .8 }, { opacity: 1, scale: 1, ease: "back.out(2)" });
// k8 : pour qui + tarifs
const I8 = M.k8[0]; fin(".who div", I8 + .5, .35, { opacity: 0, y: 40 }, { opacity: 1, y: 0, stagger: .15, ease: "back.out(1.8)" }); [0,1,2,3].forEach(function (j) { cue(I8 + .5 + j * .15, "pop-bubble.wav", .14); });
const PR1 = M.k8[2] + M.k8[3] * .40, PR2 = M.k8[2] + M.k8[3] * .72;
fin(".pr div", PR1 - .5, .4, { opacity: 0, y: 60 }, { opacity: 1, y: 0, stagger: .18, ease: "back.out(1.8)" }); cue(PR1 - .5, "type-click.wav", .2);
fin(".prn", M.k8[2] + .3, .5, { opacity: 0 }, { opacity: .92 });
document.querySelectorAll(".pr small").forEach(function (q, j) { tl.fromTo(q, { scale: 1 }, { scale: 1.35, opacity: 1, duration: .25, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, PR1 + j * 1.3); cue(PR1 + j * 1.3, "pop-bubble.wav", .16); });
document.querySelectorAll(".pr b").forEach(function (q, j) { tl.fromTo(q, { scale: 1 }, { scale: 1.18, duration: .22, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, PR2 + j * .7); cue(PR2 + j * .7, "pop-bubble.wav", .16); });
// k9 : fin
const J9 = M.k9[0]; fin(".end .lgb", J9 + .2, .6, { scale: 1.4, opacity: 0, filter: "blur(14px)" }, { scale: 1, opacity: 1, filter: "blur(0px)", ease: "power4.out" }); cue(J9 + .2, "bass.wav", .45);
fin(".end .tl", J9 + .8, .4, { opacity: 0, y: 20 }, { opacity: 1, y: 0 }); fin(".end .cta", J9 + 1.2, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(J9 + 1.2, "pop-hard.wav", .3); fin(".end .url", J9 + 1.6, .4, { opacity: 0 }, { opacity: 1 });
"""
    TR = {'« La carte qui ne se perd jamais. »': '“The card that never gets lost.”', 'La carte qui ne se perd jamais.': 'The card that never gets lost.', 'Salon / beauté': 'Salon / beauty', 'CARTE PAPIER': 'PAPER CARD', 'Ça se perd.<br>Ça se jette.': 'Gets lost.<br>Gets tossed.', 'CÔTÉ CLIENT': 'FOR CLIENTS', 'Un scan.<br>Dans le téléphone.': 'One scan.<br>In their phone.', 'Scannez-moi': 'Scan me', 'Aucune appli à installer': 'No app to install', "CARTE D'AFFAIRES": 'BUSINESS CARD', 'Toujours<br>à portée de main.': 'Always<br>within reach.', '📞 Appeler': '📞 Call', '👤 Ajouter aux contacts': '👤 Add to contacts', '📍 Itinéraire': '📍 Directions', 'RAPPELS AUTOMATIQUES': 'AUTOMATIC REMINDERS', 'Il revient.<br>Sans que tu relances.': 'They come back.<br>No chasing.', 'mardi 9 décembre': 'Tuesday, December 9', 'ATELIER LUMIÈRE · il y a 2 sem.': 'ATELIER LUMIÈRE · 2 wks ago', "Ça fait 3 semaines ✂️ Ta place t'attend !": "It's been 3 weeks ✂️ Your spot is waiting!", 'ATELIER LUMIÈRE · maintenant': 'ATELIER LUMIÈRE · now', 'Rappel : réserve ton prochain soin.': 'Reminder: book your next treatment.', '✓ Je suis venu(e)': '✓ I came in', 'CARTE DE FIDÉLITÉ': 'LOYALTY CARD', 'Huit tampons.<br>Un soin offert.': 'Eight stamps.<br>One free treat.', '🎁 Soin offert !': '🎁 Free treat!', 'CARTE À POINTS': 'POINTS CARD', 'Il cumule.<br>Il revient.': 'They collect.<br>They return.', '🏆 Récompense débloquée': '🏆 Reward unlocked', 'CÔTÉ COMMERÇANT': 'FOR BUSINESSES', 'Tu vois tout.': 'You see everything.', 'Tableau de bord': 'Dashboard', 'cartes ajoutées': 'cards added', 'clients revenus': 'returning clients', 'rappels prévus': 'reminders set', 'Confirmer le passage': 'Confirm visit', '✓ Venu(e)': '✓ Visited', 'Dernière visite : il y a 21 j': 'Last visit: 21 days ago', 'Prochain rappel : demain': 'Next reminder: tomorrow', 'Rappel prévu': 'Reminder set', "A ajouté la carte · aujourd'hui": 'Added the card · today', '>Nouvelle<': '>New<', 'POUR QUI ?': 'WHO IS IT FOR?', 'Pour tous ceux<br>qui ont des clients.': 'For anyone<br>with clients.', 'Artistes': 'Artists', 'Indépendants': 'Freelancers', '/mois': '/month', 'Essentielle': 'Essential', '1<sup>er</sup> mois 94 $': '1st month $94', '1<sup>er</sup> mois 268 $': '1st month $268', '1<sup>er</sup> mois 458 $': '1st month $458', '<b>15 $</b>': '<b>$15</b>', '<b>39 $</b>': '<b>$39</b>', '<b>79 $</b>': '<b>$79</b>', '1<sup>er</sup> mois clé en main : conception, cartes, QR, mise en service, formation<br>En dollars canadiens · taxes en sus · sans engagement': 'Done-for-you 1st month: design, cards, QR, setup, training<br>In Canadian dollars · plus taxes · no commitment', 'En dollars canadiens, taxes en sus · annulable en tout temps<br>Mise en place unique au premier paiement': 'In Canadian dollars, plus taxes · cancel anytime<br>One-time setup fee on first payment', 'Crée ta carte': 'Create your card'}
    if EN:
        for a_ in sorted(TR, key=len, reverse=True): body = body.replace(a_, TR[a_])
    open(os.path.join(D, "index.html"), "w").write(page("KADIO CARD", css, body, js, T, ("m839", 0)))
elif F in ("kcard2", "kcard2_en"):
    # Pub 2 KADIO CARD : une seule carte héroïne qui se retourne en 3D à chaque scène (une face = une fonction), mots géants qui défilent, confettis
    import subprocess, random
    EN = F.endswith("_en"); KD = os.path.join(R, "..", "kadiocard"); VD = os.path.join(KD, "vo2_en" if EN else "vo2")
    L = json.load(open(os.path.join(KD, "lignes2_en.json" if EN else "lignes2.json")))
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    K = list(L); M, vo, t = {}, [], .2
    for k in K:
        src_ = os.path.join(VD, k + "_court.wav") if os.path.exists(os.path.join(VD, k + "_court.wav")) else os.path.join(VD, k + ".wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src_, "-af", "atempo=1.1", os.path.join(D, k + ".wav")], check=True); d = probe(os.path.join(D, k + ".wav"))
        vo.append(dict(file=k + ".wav", t=round(t + .25, 2))); M[k] = (round(t, 2), round(d + .5, 2), round(t + .25, 2), round(d, 2)); t += d + .5
    T = round(t + .9, 2); json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    X = (lambda fr, en: en if EN else fr)
    css = """
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-normal.woff2); font-weight: 500; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-italic.woff2); font-weight: 500; font-style: italic; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-700-normal.woff2); font-weight: 700; }
@font-face { font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }
#root { background: #F4F1EC; color: #fff; font-family: IS; }
#bg { position: absolute; inset: 0; }
.mq { position: absolute; left: 0; white-space: nowrap; font: 500 250px/1 PF; letter-spacing: .02em; color: transparent; -webkit-text-stroke: 2px rgba(214,199,178,.45); visibility: hidden; }
#stage { position: absolute; left: 0; right: 0; top: 620px; height: 560px; perspective: 1800px; z-index: 10; }
#card { position: absolute; left: 160px; top: 40px; width: 760px; height: 470px; transform-style: preserve-3d; }
.fc { position: absolute; inset: 0; border-radius: 44px; padding: 44px 48px; overflow: hidden; visibility: hidden; backface-visibility: hidden; box-shadow: 0 50px 120px rgba(26,21,20,.45); }
.dk { background: radial-gradient(120% 120% at 100% 0%, #a3202f 0%, #7a1424 40%, #4a0a12 100%); color: #fff; }
.lt { background: #fff; color: #1A1514; }
.fc .lg { font: 600 30px PF; letter-spacing: .08em; } .fc .lg b { color: #9E1B2C; } .dk .lg b { color: #D6C7B2; }
.fc .chip { position: absolute; right: 48px; top: 44px; width: 96px; height: 70px; border-radius: 18px; background: linear-gradient(135deg, #f3d07a, #c99a2e); }
.fc .nm { margin-top: 40px; font: 500 64px PF; letter-spacing: -.02em; } .fc .ty { font: 400 30px IS; opacity: .8; } .fc .qt { margin-top: 12px; font: italic 500 30px PF; color: #D6C7B2; }
.fc .shine { position: absolute; inset: -50%; background: linear-gradient(105deg, transparent 40%, rgba(255,255,255,.35) 50%, transparent 60%); }
.pp .n { font: 700 54px IS; color: #1A1514; } .pp .l { margin-top: 18px; height: 16px; border-radius: 8px; background: #E5DDD2; } .pp .s { width: 55%; }
.bell { position: absolute; right: 48px; top: 40px; font-size: 90px; transform-origin: 50% 10%; }
.nb { margin-top: 60px; padding: 26px 28px; border-radius: 28px; background: #F4F1EC; color: #1A1514; font: 700 38px/1.25 IS; }
.nb small { display: block; font: 700 24px IS; color: #645955; margin-bottom: 6px; letter-spacing: .06em; }
.stp { display: grid; grid-template-columns: repeat(4, 96px); gap: 22px 30px; margin-top: 28px; }
.stp i { aspect-ratio: 1; border-radius: 50%; border: 6px dashed rgba(255,255,255,.55); position: relative; }
.stp i b { position: absolute; inset: -6px; border-radius: 50%; background: #9E1B2C; display: grid; place-items: center; font: 900 56px ID; color: #fff; }
.bars { position: absolute; left: 48px; right: 48px; bottom: 44px; height: 220px; display: flex; gap: 18px; align-items: flex-end; }
.bars i { flex: 1; border-radius: 14px 14px 6px 6px; background: #9E1B2C; transform-origin: 50% 100%; }
.bars i:nth-child(odd) { background: #1A1514; }
.kpi { display: flex; gap: 30px; margin-top: 18px; font: 600 24px IS; color: #645955; } .kpi b { display: block; font: 900 58px ID; color: #1A1514; font-variant-numeric: tabular-nums; }
#big { position: absolute; left: 60px; right: 60px; top: 230px; text-align: center; z-index: 12; }
#big .h { position: absolute; left: 0; right: 0; font: 500 88px/1.02 PF; text-transform: uppercase; visibility: hidden; }
#big .h em { font-style: italic; color: #D6C7B2; } #big #hb0 em, #big #hb4 em, #big #hb5p em { color: #9E1B2C; }
.prx { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 30px; } .prx div { padding: 22px; border-radius: 26px; background: #F4F1EC; } .prx small { display: block; font: 600 24px IS; color: #645955; } .prx b { display: block; font: 500 58px PF; color: #9E1B2C; margin-top: 6px; white-space: nowrap; }
.prt { margin-top: 22px; font: 600 24px IS; color: #645955; }
#conf { position: absolute; inset: 0; z-index: 20; pointer-events: none; }
#conf i { position: absolute; width: 18px; height: 30px; border-radius: 4px; visibility: hidden; }
#endc { position: absolute; left: 0; right: 0; top: 1260px; text-align: center; z-index: 14; visibility: hidden; }
#endc .cta { display: inline-block; padding: 32px 70px; border-radius: 999px; background: #F4F1EC; color: #1A1514; font: 700 58px IS; }
#endc .url { margin-top: 26px; font: 700 52px IS; color: #fff; letter-spacing: .02em; }
.cap { position: absolute; left: 60px; right: 60px; top: 1650px; text-align: center; font: 700 50px/1.2 IS; visibility: hidden; z-index: 50; }
.cap .w { display: inline-block; margin: 0 .1em; opacity: .38; }
#moon { position: absolute; right: 120px; top: 470px; font-size: 120px; z-index: 13; visibility: hidden; }
"""
    FACES = {
     "b0": ("lt pp", '<div class="n">' + X("Ta carte", "Your card") + '</div><div class="l"></div><div class="l s"></div><div class="l"></div><div class="l s"></div>'),
     "b1": ("dk", '<div class="shine"></div><div class="lg">KADIO <b>CARD</b></div><div class="chip"></div><div class="nm">Atelier Lumière</div><div class="ty">' + X("Salon / beauté", "Salon / beauty") + '</div><div class="qt">' + X("« La carte qui ne se perd jamais. »", "“The card that never gets lost.”") + '</div>'),
     "b2": ("lt", '<div class="lg" style="color:#1A1514">KADIO <b>CARD</b></div><div class="bell">🔔</div><div class="nb"><small>ATELIER LUMIÈRE · ' + X("MAINTENANT", "NOW") + '</small>' + X("Ça fait 3 semaines ✂️<br>Ta place t'attend !", "It's been 3 weeks ✂️<br>Your spot is waiting!") + '</div>'),
     "b3": ("dk", '<div class="lg">KADIO <b>CARD</b> · <span style="font:600 28px IS;opacity:.85">' + X("8 TAMPONS = SOIN OFFERT", "8 STAMPS = FREE TREAT") + '</span></div><div class="stp">' + "".join(f'<i><b id="t{j}">K</b></i>' for j in range(8)) + '</div>'),
     "b4": ("lt", '<div class="lg" style="color:#1A1514">KADIO <b>CARD</b> · <span style="font:600 28px IS;color:#645955">' + X("TABLEAU DE BORD", "DASHBOARD") + '</span></div><div class="kpi"><div><b id="q1">0</b>' + X("cartes", "cards") + '</div><div><b id="q2" style="color:#9E1B2C">0</b>' + X("revenus", "returned") + '</div><div><b id="q3">0</b>' + X("rappels", "reminders") + '</div></div><div class="bars">' + "".join(f'<i style="height:{h}%"></i>' for h in (35, 48, 42, 60, 58, 74, 70, 88, 100)) + '</div>'),
     "b5": ("dk", '<div class="shine"></div><div class="lg">KADIO <b>CARD</b></div><div class="chip"></div><div class="nm">Atelier Lumière</div><div class="ty">' + X("Salon / beauté", "Salon / beauty") + '</div><div class="qt">' + X("« La carte qui ne se perd jamais. »", "“The card that never gets lost.”") + '</div>'),
     "b5p": ("lt", '<div class="lg" style="color:#1A1514">KADIO <b>CARD</b> · <span style="font:600 26px IS;color:#645955">' + X("TARIFS", "PRICING") + '</span></div><div class="prx"><div><small>' + X("1<sup>er</sup> mois clé en main", "1st month, done for you") + '</small><b>' + X("dès 94 $", "from $94") + '</b></div><div><small>' + X("Ensuite", "Then") + '</small><b>' + X("15 $/mois", "$15/month") + '</b></div></div><div class="prt">' + X("Essentielle 15 $ · Pro 39 $ · Premium 79 $ par mois<br>Taxes en sus · sans engagement", "Essential $15 · Pro $39 · Premium $79 a month<br>Plus taxes · no commitment") + '</div>'),
     "b6": ("dk", '<div class="shine"></div><div style="position:absolute;inset:0;display:grid;place-items:center;text-align:center"><div><div style="font:500 120px/0.95 PF;letter-spacing:.02em">KADIO<br><span style="color:#D6C7B2;font-style:italic">CARD</span></div></div></div>'),
    }
    BIG = {"b0": X("Et ce client…<br><em>il revient ?</em>", "And that client…<br><em>do they come back?</em>"), "b1": X("Elle vit dans<br><em>son téléphone.</em>", "It lives in<br><em>their phone.</em>"),
           "b2": X("Elle rappelle.<br><em>Au bon moment.</em>", "It reminds.<br><em>At the right time.</em>"), "b3": X("Elle compte.<br><em>Elle récompense.</em>", "It counts.<br><em>It rewards.</em>"),
           "b4": X("Toi, tu vois<br><em>tout.</em>", "You see<br><em>everything.</em>"), "b5": X("Elle travaille<br><em>pendant que tu dors.</em>", "It works<br><em>while you sleep.</em>"), "b5p": X("Un prix<br><em>clair.</em>", "One clear<br><em>price.</em>"), "b6": X("Crée<br><em>la tienne.</em>", "Create<br><em>yours.</em>")}
    MQ = {"b0": X("PERDUE · JETÉE · OUBLIÉE · ", "LOST · TOSSED · FORGOTTEN · "), "b1": "WALLET · APPLE · GOOGLE · ", "b2": X("RAPPELS · RAPPELS · ", "REMINDERS · REMINDERS · "),
          "b3": X("FIDÉLITÉ · POINTS · ", "LOYALTY · POINTS · "), "b4": "STATS · STATS · STATS · ", "b5": "24/7 · 24/7 · 24/7 · ", "b5p": X("CAD · TAXES EN SUS · ", "CAD · PLUS TAXES · "), "b6": ""}
    PAL = {"b0": ("#FAF8F5", "#F4F1EC", "#E5DDD2"), "b1": ("#a3202f", "#5a0f18", "#1A1514"), "b2": ("#6a1d45", "#33102a", "#140a10"), "b3": ("#b3263a", "#6B0F1A", "#1f0c0e"),
           "b4": ("#FAF8F5", "#F4F1EC", "#E5DDD2"), "b5": ("#3a2a26", "#1f1716", "#0d0a09"), "b5p": ("#FAF8F5", "#F4F1EC", "#E5DDD2"), "b6": ("#a3202f", "#5a0f18", "#1A1514")}
    body = '<div id="bg"></div>' + "".join(f'<div class="mq" id="m{k}" style="top:{1230 + i % 2 * 40}px">{e(MQ[k] * 4)}</div>' for i, k in enumerate(K))
    body += '<div id="big">' + "".join(f'<div class="h" id="h{k}" style="color:{"#1A1514" if k in ("b0", "b4", "b5p") else "#F4F1EC"}">{BIG[k]}</div>' for k in K) + '</div>'
    body += '<div id="stage"><div id="card">' + "".join(f'<div class="fc {FACES[k][0]}" id="f{k}">{FACES[k][1]}</div>' for k in K) + '</div></div>'
    body += '<div id="moon">🌙</div>'
    rnd = random.Random(4); cols = ["#9E1B2C", "#F4F1EC", "#f3d07a", "#1A1514", "#D6C7B2"]
    body += '<div id="conf">' + "".join(f'<i style="left:{rnd.randint(80, 1000)}px;top:{rnd.randint(560, 760)}px;background:{cols[j % 5]}" data-x="{rnd.randint(-380, 380)}" data-y="{rnd.randint(-620, 260)}" data-r="{rnd.randint(-540, 540)}"></i>' for j in range(46)) + '</div>'
    body += '<div id="endc"><div class="cta">' + X("Crée ta carte", "Create your card") + '</div><div class="url">kadiocard.org</div></div>'
    body += "".join(f'<div class="cap" id="c{k}" style="color:{"#1A1514" if k in ("b0", "b4", "b5p") else "#F4F1EC"}">' + "".join(f'<span class="w">{e(w)}</span>' for w in L[k].split()) + "</div>" for k in K)
    js = "const M = " + json.dumps(M) + ", KS = " + json.dumps(K) + ", PAL = " + json.dumps(PAL) + ";\n" + """
KS.forEach(function (k, i) { const m = M[k], t0 = m[0], t1 = t0 + m[1], c = PAL[k], last = i === KS.length - 1;
  tl.set("#bg", { background: "radial-gradient(120% 80% at 50% 40%, " + c[0] + " 0%, " + c[1] + " 50%, " + c[2] + " 100%)" }, i ? t0 : 0);
  // la carte se retourne : la face précédente part à 90°, la nouvelle arrive de -90°
  show("#f" + k, t0, last ? null : t1);
  if (i) { tl.fromTo("#card", { rotationY: -90 }, { rotationY: 0, duration: .32, ease: "power3.out", immediateRender: false }, t0);
           tl.to("#card", { rotationY: 90, duration: .28, ease: "power3.in" }, t0 - .28); cue(t0 - .2, "swoosh-wind.wav", .22); }
  // mots géants qui défilent derrière
  show("#m" + k, t0, last ? null : t1); tl.fromTo("#m" + k, { x: i % 2 ? -2200 : 0 }, { x: i % 2 ? 0 : -2200, duration: m[1] + .5, ease: "none", immediateRender: false }, t0);
  // grand titre
  show("#h" + k, t0 + .15, last ? null : t1); fin("#h" + k, t0 + .15, .5, { opacity: 0, y: 50, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", ease: "power3.out" });
  if (!last) tl.to("#h" + k, { opacity: 0, y: -40, duration: .2 }, t1 - .22);
  const ws = document.querySelectorAll("#c" + k + " .w"); show("#c" + k, m[2], last ? null : t1 - .05);
  ws.forEach(function (w, j) { tl.set(w, { opacity: .38 }, 0); tl.to(w, { opacity: 1, duration: .08 }, m[2] + m[3] * j / ws.length); });
  // zoom de passage
  if (i) tl.fromTo("#stage", { scale: .86 }, { scale: 1, duration: .6, ease: "power3.out", immediateRender: false }, t0);
});
tl.set("#card", { rotationY: 0 }, 0);
// b0 : la carte papier entre puis tombe en tournoyant
const A = M.b0[0]; fin("#stage", A + .1, .6, { y: -900, rotation: -12 }, { y: 0, rotation: -3, ease: "back.out(1.4)" }); cue(A + .1, "woosh-air.wav", .25);
tl.to("#stage", { y: 1400, rotation: 40, duration: .7, ease: "power2.in" }, M.b1[0] - .75); tl.set("#stage", { y: 0, rotation: 0 }, M.b1[0] - .02); cue(M.b1[0] - .6, "whoosh-fast.wav", .25);
// b1 : la vraie carte arrive avec un reflet
const B = M.b1[0]; fin("#card", B, .6, { scale: .3, rotationY: -160 }, { scale: 1, rotationY: 0, ease: "back.out(1.3)" }); tl.set("#card", { scale: 1, rotationY: 0 }, .05); cue(B + .1, "bass.wav", .45);
tl.fromTo("#fb1 .shine", { x: -700 }, { x: 700, duration: .9, ease: "power2.inOut", immediateRender: false }, B + 1.0); cue(B + 1.0, "sparkle.wav", .3);
// b2 : la cloche sonne
const C = M.b2[0]; tl.fromTo("#fb2 .bell", { rotation: 0 }, { keyframes: [{ rotation: -22 }, { rotation: 18 }, { rotation: -12 }, { rotation: 8 }, { rotation: 0 }], duration: .8, immediateRender: false }, C + .6);
cue(C + .6, "notif-positive.wav", .4); fin("#fb2 .nb", C + .4, .45, { y: 80, opacity: 0 }, { y: 0, opacity: 1, ease: "back.out(1.8)" });
// b3 : tampons rapides puis confettis
const D3 = M.b3[0]; for (let j = 0; j < 8; j++) { const tt = D3 + .5 + j * .22; fin("#t" + j, tt, .18, { scale: 2, opacity: 0 }, { scale: 1, opacity: 1, ease: "back.out(2)" }); cue(tt, "pop-hard.wav", .16); }
const CF = D3 + .5 + 8 * .22 + .1; cue(CF, "sparkle.wav", .4); cue(CF, "cut_hit_sub.wav", .3);
document.querySelectorAll("#conf i").forEach(function (q) { show(q, CF, CF + 1.6); tl.fromTo(q, { x: 0, y: 0, rotation: 0, opacity: 1 }, { x: +q.dataset.x, y: +q.dataset.y + 700, rotation: +q.dataset.r, opacity: 0, duration: 1.6, ease: "power2.out", immediateRender: false }, CF); });
// b4 : barres et chiffres
const E4 = M.b4[0]; fin("#fb4 .bars i", E4 + .4, .5, { scaleY: 0 }, { scaleY: 1, stagger: .07, ease: "back.out(1.6)" });
[["q1", 128], ["q2", 74], ["q3", 31]].forEach(function (s, j) { const o = { v: 0 }; tl.to(o, { v: s[1], duration: 1.1, ease: "power2.out", onUpdate: function () { document.getElementById(s[0]).textContent = Math.round(o.v); } }, E4 + .4 + j * .12);
  tl.call(function () { document.getElementById(s[0]).textContent = "0"; }, null, 0); }); cue(E4 + .4, "type-click.wav", .2);
// b5 : lune, reflet
const F5 = M.b5[0]; show("#moon", F5 + .3, F5 + M.b5[1]); fin("#moon", F5 + .3, .6, { y: 60, opacity: 0, rotation: -30 }, { y: 0, opacity: 1, rotation: 0, ease: "back.out(1.6)" });
tl.fromTo("#fb5 .shine", { x: -700 }, { x: 700, duration: .9, ease: "power2.inOut", immediateRender: false }, F5 + .8);
const P5 = M.b5p[0]; fin("#fb5p .prx div", P5 + .4, .4, { opacity: 0, y: 30, scale: .9 }, { opacity: 1, y: 0, scale: 1, stagger: .5, ease: "back.out(2)" }); cue(P5 + .4, "pop-bubble.wav", .2); cue(P5 + .9, "pop-bubble.wav", .2);
// b6 : fin
const G6 = M.b6[0]; show("#endc", G6 + .4, null); fin("#endc .cta", G6 + .4, .5, { scale: 0 }, { scale: 1, ease: "back.out(2.2)" }); cue(G6 + .4, "pop-hard.wav", .3);
fin("#endc .url", G6 + .8, .45, { opacity: 0, y: 20 }, { opacity: 1, y: 0 }); cue(G6, "bass.wav", .4);
"""
    open(os.path.join(D, "index.html"), "w").write(page("KADIO CARD 2", css, body, js, T, ("m31", 0)))
elif F == "kcep1":
    # Série KadioCard — Partie 1 « L'enveloppe interdite » : plans Wan dialogués + inserts téléphone (vraie carte) + pause pub 15 s + carton de fin
    import subprocess, importlib.util
    SD = os.path.join(R, "..", "kcserie"); spec = importlib.util.spec_from_file_location("pl", os.path.join(SD, "plans_ep1.py")); pl = importlib.util.module_from_spec(spec); spec.loader.exec_module(pl)
    PL = {p[0]: p for p in pl.PLANS}
    probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())
    TR = json.load(open(os.path.join(SD, "vid", "timings.json")))  # {clé: {"in":a,"out":b,"subs":[[t0,t1,texte],...]}}
    ORDER = ["A", "B", "C", "D", "E", "F", "G", "H", "INS", "I", "J", "K", "L", "PUB", "M", "N", "O", "P", "Q", "R", "S", "END"]
    t, M, clips, vo, subs = 0.0, {}, [], [], []
    for k in ORDER:
        if k == "INS": d = 6.2
        elif k == "PUB": d = round(probe(os.path.join(SD, "vo", "pub1.wav")) / 1.0 + 1.6, 2); d = max(d, 15.0)
        elif k == "END": d = 3.6
        else:
            tm = TR[k]; a, b = tm["in"], tm["out"]; d = round(b - a, 2); src = os.path.join(SD, "vid", k + ".mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(d), "-i", src, "-an", "-vf", "fps=30", "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", os.path.join(D, k + ".mp4")], check=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(d), "-i", src, "-vn", "-ac", "1", "-ar", "48000", "-af", f"afade=t=in:d=0.04,afade=t=out:st={d - .1:.2f}:d=0.1", os.path.join(D, k + ".wav")], check=True)
            clips.append((k, round(t, 2), d)); vo.append(dict(file=k + ".wav", t=round(t, 2)))
            for s0, s1, tx in tm["subs"]: subs.append((round(t + s0, 2), round(t + s1, 2), tx))
        M[k] = (round(t, 2), d); t += d
    shutil.copy(os.path.join(SD, "vo", "pub1.wav"), D); vo.append(dict(file="pub1.wav", t=round(M["PUB"][0] + .9, 2)))
    shutil.copy(os.path.join(SD, "ref", "p4_qr.jpg"), os.path.join(D, "qr.jpg"))
    T = round(t, 2); json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    css = """
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-400-normal.woff2); font-weight: 400; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: IS; src: url(fonts/instrument-sans-latin-700-normal.woff2); font-weight: 700; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-normal.woff2); font-weight: 500; }
@font-face { font-family: PF; src: url(fonts/playfair-display-latin-500-italic.woff2); font-weight: 500; font-style: italic; }
#root { background: #1A1514; color: #F4F1EC; font-family: IS; }
.clip { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.sub { position: absolute; left: 60px; right: 60px; top: 1500px; text-align: center; font: 700 52px/1.22 IS; color: #fff; visibility: hidden; z-index: 40;
  text-shadow: 0 0 18px rgba(0,0,0,.75), 0 3px 10px rgba(0,0,0,.9); }
.sub b { display: block; font: 600 30px IS; letter-spacing: .14em; color: #D6C7B2; margin-bottom: 6px; text-transform: uppercase; }
#ep { position: absolute; left: 60px; top: 120px; z-index: 45; visibility: hidden; }
#ep .k { font: 600 26px IS; letter-spacing: .3em; color: #D6C7B2; } #ep .t { font: italic 500 64px/1.05 PF; color: #fff; text-shadow: 0 4px 20px rgba(0,0,0,.6); }
/* inserts téléphone */
.ins { position: absolute; inset: 0; visibility: hidden; z-index: 20; background: radial-gradient(90% 60% at 50% 40%, #5a0f18, #1A1514); }
.ins img.bgq { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.ph { }
.phn { position: absolute; left: 50%; top: 200px; width: 640px; height: 1300px; margin-left: -320px; border-radius: 88px; background: #1A1514; border: 14px solid #2a2220; box-shadow: 0 50px 120px rgba(0,0,0,.6); overflow: hidden; }
.phn .nt { position: absolute; left: 50%; top: 16px; width: 170px; height: 36px; margin-left: -85px; border-radius: 20px; background: #000; z-index: 5; }
.pg { position: absolute; inset: 0; padding: 80px 26px 26px; background: linear-gradient(180deg, #3a1015, #1A1514 40%); }
.kc { color: #F4F1EC; border-radius: 30px; padding: 30px 32px; background: radial-gradient(120% 120% at 100% 0%, #8a1a28 0%, #6B0F1A 45%, #3a0a10 100%); position: relative; overflow: hidden; }
.kc .l { font: 500 22px PF; letter-spacing: .2em; color: #F4F1EC; } .kc .m { position: absolute; right: 26px; top: 24px; width: 64px; height: 64px; border-radius: 50%; border: 2px solid #D6C7B2; display: grid; place-items: center; font: 600 20px IS; }
.kc .n { margin-top: 30px; font: 500 52px PF; } .kc .v { margin-top: 18px; font: 600 22px IS; letter-spacing: .2em; } .kc .d { display: flex; gap: 10px; margin-top: 10px; } .kc .d i { width: 28px; height: 28px; border-radius: 50%; border: 2px solid rgba(244,241,236,.7); }
.kc .s { margin-top: 8px; font: 400 22px IS; } .kc .p { margin-top: 16px; font: 400 24px IS; }
.fm { margin-top: 22px; border-radius: 30px; padding: 26px; background: #F6F3EE; color: #1A1514; }
.fm .h { font: 500 38px/1.1 PF; } .fm .x { margin-top: 10px; font: 400 21px/1.35 IS; color: #645955; }
.fm .lb { margin-top: 14px; font: 600 20px IS; color: #645955; } .fm .in { margin-top: 6px; height: 64px; border-radius: 16px; border: 2px solid #D6C7B2; background: #F1ECE5; padding: 0 18px; display: flex; align-items: center; font: 400 26px IS; color: #1A1514; }
.fm .in .ph2 { color: #9a908a; } .fm .bt { margin-top: 18px; height: 76px; border-radius: 999px; background: #6B0F1A; color: #fff; display: grid; place-items: center; font: 700 26px IS; }
.wl { position: absolute; inset: 0; background: #F2F2F7; padding: 90px 26px; color: #111; }
.wl .t { font: 700 40px IS; } .wl .s2 { font: 400 24px IS; color: #666; margin-top: 6px; }
.wl .kc { margin-top: 30px; } .wl .ad { margin-top: 30px; height: 80px; border-radius: 18px; background: #111; color: #fff; display: grid; place-items: center; font: 700 28px IS; position: relative; }
.wl .ok { position: absolute; inset: 0; border-radius: 18px; background: #1f8a4c; display: grid; place-items: center; opacity: 0; }
.tag2 { position: absolute; left: 0; right: 0; top: 1560px; text-align: center; font: 600 26px IS; letter-spacing: .08em; color: #D6C7B2; z-index: 30; }
#finger { position: absolute; width: 96px; height: 96px; border-radius: 50%; background: rgba(255,255,255,.92); box-shadow: 0 10px 30px rgba(0,0,0,.4); z-index: 60; visibility: hidden; left: 0; top: 0; }
/* pause pub */
#pub { position: absolute; inset: 0; visibility: hidden; z-index: 50; background: radial-gradient(90% 60% at 50% 40%, #6B0F1A, #2a0d10 60%, #120c0b); overflow: hidden; }
#pub .lab { position: absolute; left: 50px; top: 90px; padding: 10px 20px; border-radius: 10px; border: 2px solid #D6C7B2; font: 600 24px IS; letter-spacing: .2em; color: #D6C7B2; }
#seat { position: absolute; left: 0; right: 0; top: 700px; height: 700px; }
#seat .a, #seat .b { position: absolute; top: 0; width: 560px; height: 700px; border-radius: 60px; background: linear-gradient(180deg, #2a2220, #120c0b); box-shadow: inset 0 0 60px rgba(0,0,0,.6); }
#seat .a { left: -60px; } #seat .b { right: -60px; }
#paper { position: absolute; left: 380px; top: 520px; width: 320px; height: 190px; border-radius: 10px; background: #fff; color: #1A1514; padding: 22px; font: 600 26px IS; box-shadow: 0 10px 30px rgba(0,0,0,.4); }
#paper i { display: block; height: 10px; border-radius: 5px; background: #e5ddd2; margin-top: 12px; }
#pubph { position: absolute; left: 50%; top: 300px; width: 600px; height: 1180px; margin-left: -300px; border-radius: 84px; background: #1A1514; border: 14px solid #3a2c28; overflow: hidden; visibility: hidden; }
#pubph .pg { padding-top: 80px; }
.act { display: flex; gap: 16px; margin-top: 26px; } .act div { flex: 1; height: 90px; border-radius: 24px; background: #F4F1EC; color: #1A1514; display: grid; place-items: center; font: 700 24px IS; white-space: nowrap; }
.act div.c { background: #9E1B2C; color: #fff; }
#pubend { position: absolute; inset: 0; display: grid; place-items: center; text-align: center; visibility: hidden; }
#pubend .w { font: 500 120px/0.95 PF; } #pubend .w em { color: #D6C7B2; } #pubend .u { margin-top: 24px; font: 700 46px IS; } #pubend .c { margin-top: 24px; display: inline-block; padding: 24px 52px; border-radius: 999px; background: #F4F1EC; color: #1A1514; font: 700 40px IS; }
#pub .conf { position: absolute; left: 0; right: 0; bottom: 120px; text-align: center; font: 600 24px IS; color: rgba(244,241,236,.75); }
/* fin */
#end { position: absolute; inset: 0; visibility: hidden; z-index: 60; background: #1A1514; display: grid; place-items: center; text-align: center; }
#end .k { font: 600 28px IS; letter-spacing: .3em; color: #D6C7B2; } #end .t { margin-top: 18px; font: italic 500 90px/1.05 PF; } #end .s { margin-top: 50px; font: 500 34px PF; letter-spacing: .2em; color: #D6C7B2; } #end .u { margin-top: 10px; font: 600 30px IS; color: rgba(244,241,236,.8); }
"""
    body = "".join(f'<video id="v{k}" class="clip" src="{k}.mp4" muted playsinline data-start="{s}" data-duration="{d}" data-track-index="{i % 2}"></video>' for i, (k, s, d) in enumerate(clips))
    body += '<div id="ep"><div class="k">KADIOCARD · PARTIE 1</div><div class="t">L\'enveloppe<br>interdite</div></div>'
    KC = '<div class="kc"><div class="l">KADIO CARD</div><div class="m">KC</div><div class="n">Atelier Lumière</div><div class="v">0 / 8 VISITES</div><div class="d">' + "<i></i>" * 8 + '</div><div class="s">Soin offert</div><div class="p">+1 514 919-5970</div></div>'
    body += '<div class="ins" id="i1"><img class="bgq" src="qr.jpg"></div>'
    body += ('<div class="ins" id="i2"><div class="phn"><div class="nt"></div><div class="pg">' + KC + '<div class="fm"><div class="h">Recevez votre carte et vos rappels</div><div class="x">Votre nom, puis un courriel ou un cellulaire. Le commerce s\'en sert pour vos rappels.</div>'
             '<div class="lb">Nom</div><div class="in"><span id="ty1"></span><span class="ph2" id="ph1">Votre nom</span></div><div class="lb">Cellulaire</div><div class="in"><span id="ty2"></span><span class="ph2" id="ph2">514 555-1234</span></div>'
             '<div class="bt" id="bt">Continuer vers mon portefeuille</div></div></div></div></div>')
    body += '<div class="ins" id="i3"><div class="phn"><div class="nt"></div><div class="wl"><div class="t">Portefeuille</div><div class="s2">Ajouter cette carte ?</div>' + KC + '<div class="ad" id="ad">Ajouter<div class="ok">✓ Carte ajoutée</div></div></div></div><div class="tag2">Ajout confirmé par la cliente</div></div>'
    body += ('<div id="pub"><div class="lab">PUBLICITÉ KADIOCARD</div><div id="seat"><div class="a"></div><div class="b"></div></div><div id="paper">Atelier Lumière<i></i><i style="width:60%"></i></div>'
             '<div id="pubph"><div class="pg">' + KC + '<div class="act"><div class="c" id="pc">Appeler</div><div id="pr">Prendre rendez-vous</div></div></div></div>'
             '<div id="pubend"><div><div class="w">KADIO<br><em>CARD</em></div><div class="u">kadiocard.org</div><div class="c">Crée ta carte</div></div></div><div class="conf">Ajout à la carte confirmé par le client</div></div>')
    body += '<div id="finger"></div>'
    body += "".join(f'<div class="sub" id="u{i}">{e(s[2])}</div>' for i, s in enumerate(subs))
    body += '<div id="end"><div><div class="k">À SUIVRE</div><div class="t">Partie 2<br>Le rendez-vous oublié</div><div class="s">KADIO CARD</div><div class="u">kadiocard.org</div></div></div>'
    js = "const M = " + json.dumps(M) + ", SUBS = " + json.dumps(subs) + ";\n" + """
SUBS.forEach(function (s, i) { show("#u" + i, s[0], s[1]); fin("#u" + i, s[0], .15, { opacity: 0, y: 10 }, { opacity: 1, y: 0, ease: "power2.out" }); });
show("#ep", M.B[0] + .3, M.B[0] + 3.6); fin("#ep > div", M.B[0] + .3, .5, { opacity: 0, x: -30 }, { opacity: 1, x: 0, stagger: .15, ease: "power3.out" }); tl.to("#ep", { opacity: 0, duration: .3 }, M.B[0] + 3.3); tl.set("#ep", { opacity: 1 }, 0);
cue(.05, "cut_hit_sub.wav", .25); cue(M.B[0] + .3, "chime.wav", .18);
// inserts téléphone : scan, formulaire, ajout confirmé
const I0 = M.INS[0]; show("#i1", I0, I0 + 1.8); tl.fromTo("#i1 img", { scale: 1.05 }, { scale: 1.2, duration: 1.8, ease: "none", immediateRender: false }, I0); cue(I0 + .5, "shutter.wav", .3);
show("#i2", I0 + 1.8, I0 + 4.1); fin("#i2 .phn", I0 + 1.8, .35, { y: 300, opacity: 0 }, { y: 0, opacity: 1, ease: "power3.out" });
function typ(id, ph, txt, t0, dt) { for (let j = 1; j <= txt.length; j++) tl.call(function () { document.getElementById(id).textContent = txt.slice(0, j); document.getElementById(ph).style.display = "none"; }, null, t0 + j * dt);
  tl.call(function () { document.getElementById(id).textContent = ""; document.getElementById(ph).style.display = ""; }, null, 0); }
typ("ty1", "ph1", "Inès", I0 + 2.3, .08); typ("ty2", "ph2", "514 555-0198", I0 + 2.75, .05); cue(I0 + 2.3, "type-click.wav", .2);
function tap(x, y, t) { tl.set("#finger", { x: x - 48, y: y - 48 }, t - .3); show("#finger", t - .3, t + .3); fin("#finger", t - .3, .25, { opacity: 0, scale: 1.3 }, { opacity: 1, scale: 1 }); tl.to("#finger", { scale: .8, duration: .08 }, t); tl.to("#finger", { scale: 1, duration: .1 }, t + .08); cue(t, "click.wav", .3); }
tap(540, 1390, I0 + 3.75);
show("#i3", I0 + 4.1, I0 + 6.2); fin("#i3 .phn", I0 + 4.1, .3, { x: 400, opacity: 0 }, { x: 0, opacity: 1, ease: "power3.out" }); tap(540, 200 + 90 + 40 + 60 + 30 + 400 + 30 + 40, I0 + 5.0);
fin("#ad .ok", I0 + 5.05, .3, { opacity: 0 }, { opacity: 1 }); cue(I0 + 5.1, "notif-positive.wav", .3); fin("#i3 .tag2", I0 + 5.1, .3, { opacity: 0 }, { opacity: 1 });
// pause pub 15 s
const P0 = M.PUB[0], PD = M.PUB[1]; show("#pub", P0, P0 + PD); fin("#pub", P0, .35, { opacity: 0 }, { opacity: 1 }); cue(P0, "whoosh-cine.wav", .3);
show("#seat", P0, P0 + 3.2); show("#paper", P0, P0 + 3.2); fin("#paper", P0 + .3, 2.4, { y: -300, rotation: -10 }, { y: 520, rotation: 25, ease: "power2.in" }); cue(P0 + 2.4, "swoosh-wind.wav", .25);
show("#pubph", P0 + 3.2, P0 + PD - 3.4); fin("#pubph", P0 + 3.2, .5, { y: 900 }, { y: 0, ease: "power4.out" }); cue(P0 + 3.3, "pop-bubble.wav", .2);
tap(540 - 130, 300 + 80 + 470 + 26 + 45, P0 + 6.6); tap(540 + 130, 300 + 80 + 470 + 26 + 45, P0 + 8.4);
show("#pubend", P0 + PD - 3.4, P0 + PD); fin("#pubend .w", P0 + PD - 3.4, .5, { opacity: 0, scale: 1.2 }, { opacity: 1, scale: 1, ease: "power3.out" }); cue(P0 + PD - 3.4, "bass.wav", .35);
fin("#pubend .c", P0 + PD - 2.6, .4, { scale: 0 }, { scale: 1, ease: "back.out(2)" });
// fin
const E0 = M.END[0]; show("#end", E0, null); fin("#end", E0, .5, { opacity: 0 }, { opacity: 1 }); fin("#end .t", E0 + .2, .6, { opacity: 0, y: 30 }, { opacity: 1, y: 0, ease: "power3.out" }); cue(E0 + .2, "chime.wav", .25);
"""
    open(os.path.join(D, "index.html"), "w").write(page("KadioCard Partie 1", css, body, js, T, ("kcep1_mus", 0)))
elif F == "contrat":
    # Vidéo explicative du contrat de partenariat (pour les partenaires) : chapitres, cartes animées, voix off, sous-titres mot à mot
    import soundfile as sf, subprocess, difflib, re
    sys.path.insert(0, R); from contrat_spec import PAGES, CHAPS
    VD = os.path.join(R, "vo", "contrat")
    LINES = [l if isinstance(l, str) else l[0] for p in PAGES for l in p["lines"]]
    norm = lambda w: re.sub(r"[^\w'-]", "", w.lower().replace("’", "'"))
    WJ = os.path.join(VD, "words.json")
    allw = json.load(open(WJ)) if os.path.exists(WJ) else []
    for i in range(len(allw), len(LINES)):
        tmp = os.path.join(VD, f"_w{i}"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(VD, f"c_{i}.wav"), "-ar", "16000", "-ac", "1", tmp + ".wav"], check=True)
        subprocess.run(["whisper-cli", "-m", "/root/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin", "-l", "fr", "-ml", "1", "-sow", "-oj", "-of", tmp, "-np", "-t", "4", "-f", tmp + ".wav"], capture_output=True)
        j = json.load(open(tmp + ".json")); allw.append([[s["text"].strip(), s["offsets"]["from"] / 1000] for s in j["transcription"] if s["text"].strip()])
        os.remove(tmp + ".wav"); os.remove(tmp + ".json"); json.dump(allw, open(WJ, "w"), ensure_ascii=False)
    def times(i, toks, dur):
        W = allw[i]; a = [norm(x) for x in toks]; b = [norm(w) for w, _ in W]; out = [None] * len(a)
        for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for q in range(blk.size): out[blk.a + q] = W[blk.b + q][1]
        known = [(-1, 0.0)] + [(q, v) for q, v in enumerate(out) if v is not None] + [(len(a), dur)]
        for q in range(len(out)):
            if out[q] is None:
                p = max(x for x in known if x[0] < q); n = min(x for x in known if x[0] > q)
                out[q] = p[1] + (n[1] - p[1]) * (q - p[0]) / (n[0] - p[0])
        for q in range(1, len(out)): out[q] = max(out[q], out[q - 1])
        return out
    # --- minutage ---
    LEAD, GAP, CHAPD = .25, .32, 2.2
    t, li, vo, pg, caps = 0.6, 0, [], [], []
    for p in PAGES:
        P = dict(p); P["chap_t"] = None
        if p.get("chap"): P["chap_t"] = t; t += CHAPD
        P["t"] = t; P["lt"] = []
        for l in p["lines"]:
            src = os.path.join(VD, f"c_{li}.wav"); shutil.copy(src, os.path.join(D, f"v_{li}.wav")); d = sf.info(src).duration
            t0 = round(t + LEAD, 2); vo.append({"t": t0, "file": f"v_{li}.wav"}); P["lt"].append(t0)
            toks = LINES[li].split(); tt = times(li, toks, d); ch, cur = [], []
            for k, w in enumerate(toks):
                cur.append((w, round(t0 + tt[k], 2)))
                if len(cur) >= 6 or (w[-1] in ".,:;?!" and len(cur) >= 3) or k == len(toks) - 1: ch.append(cur); cur = []
            for k, c in enumerate(ch): caps.append(dict(w=c, a=c[0][1] - .05, b=(ch[k + 1][0][1] - .05) if k + 1 < len(ch) else round(t0 + d + .15, 2)))
            t += LEAD + d + GAP; li += 1
        t += .35; P["end"] = round(t, 2); pg.append(P)
    T = round(t + 1.2, 2)
    json.dump(vo, open(os.path.join(D, "vo.json"), "w"))
    # --- musique en boucle (fondu enchaîné) pour couvrir toute la durée ---
    ML = os.path.join(R, "music", "contrat_loop.mp3")
    if not os.path.exists(ML) or float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ML])) < T + 2:
        src = os.path.join(R, "..", "..", "bibliotheque", "musiques", "m682.mp3"); n = int(T // 80) + 2
        fc = "".join(f"[{k}:a]atrim=0:88,asetpts=PTS-STARTPTS[a{k}];" for k in range(n))
        fc += "[a0]" + "".join(f"[a{k}]acrossfade=d=6[x{k}];[x{k}]" for k in range(1, n - 1)) + f"[a{n - 1}]acrossfade=d=6[out]" if n > 1 else "[a0]anull[out]"
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + sum([["-i", src] for _ in range(n)], []) + ["-filter_complex", fc, "-map", "[out]", "-b:a", "192k", ML], check=True)
    GO, CR, RED = "#B8922A", "#F3EBDD", "#E0533D"
    css = f"""
@font-face {{ font-family: ID; src: url(fonts/InterDisplay-Bold.otf); font-weight: 700; }}
@font-face {{ font-family: ID; src: url(fonts/InterDisplay-Black.otf); font-weight: 900; }}
@font-face {{ font-family: CI; src: url(fonts/cormorant-garamond-latin-600-italic.woff2); font-weight: 600; font-style: italic; }}
#root {{ --bg: #0E0C09; --fg: {CR}; font-family: ID; }}
#glow {{ position: absolute; width: 1700px; height: 1700px; left: -300px; top: -200px; border-radius: 50%; background: radial-gradient(circle, rgba(184,146,42,.22), rgba(184,146,42,.05) 45%, transparent 70%); }}
#top {{ position: absolute; left: 70px; right: 70px; top: 80px; z-index: 30; }}
#top .brand {{ font: 900 30px ID; letter-spacing: .4em; color: {GO}; }}
#top .brand span {{ color: rgba(243,235,221,.5); font-weight: 700; letter-spacing: .25em; }}
#bar {{ display: flex; gap: 8px; margin-top: 26px; }}
#bar i {{ flex: 1; height: 6px; border-radius: 3px; background: rgba(243,235,221,.12); position: relative; overflow: hidden; }}
#bar i b {{ position: absolute; inset: 0; background: {GO}; transform: scaleX(0); transform-origin: 0 50%; }}
.cl {{ position: absolute; left: 0; top: 64px; font: 700 34px ID; color: rgba(243,235,221,.75); visibility: hidden; white-space: nowrap; }}
.cl em {{ font: italic 600 40px CI; color: {GO}; margin-right: 14px; }}
.chap {{ position: absolute; inset: 0; z-index: 40; visibility: hidden; background: radial-gradient(110% 80% at 50% 40%, #2a2112 0%, #0E0C09 70%); }}
.chap .n {{ position: absolute; left: 0; right: 0; top: 560px; text-align: center; font: italic 600 420px/1 CI; color: {GO}; }}
.chap .s {{ position: absolute; left: 60px; right: 60px; top: 1060px; text-align: center; font: 900 110px/1 ID; letter-spacing: -.04em; }}
.chap .c {{ position: absolute; left: 0; right: 0; top: 500px; text-align: center; font: 700 32px ID; letter-spacing: .35em; color: rgba(243,235,221,.55); }}
.pg {{ position: absolute; left: 70px; right: 70px; top: 290px; height: 1140px; display: flex; flex-direction: column; justify-content: center; align-items: center; gap: 26px; visibility: hidden; z-index: 10; }}
.b {{ opacity: 0; width: 100%; display: flex; justify-content: center; }}
.logo {{ font: 900 64px ID; letter-spacing: .5em; color: {GO}; margin-bottom: 30px; padding-left: .5em; }}
.h {{ font: italic 600 120px/1 CI; text-align: center; }}
.H {{ font: italic 600 150px/1 CI; color: {GO}; text-align: center; }}
.warn .H {{ font-size: 118px; }}
.k {{ font: 700 32px ID; letter-spacing: .22em; text-transform: uppercase; color: {GO}; text-align: center; }}
.big {{ text-align: center; }}
.big .v {{ font: 900 220px/1 ID; letter-spacing: -.05em; color: {GO}; }}
.big .l {{ font: 700 46px/1.2 ID; color: rgba(243,235,221,.85); margin-top: 10px; }}
.li {{ width: 100%; display: flex; align-items: center; gap: 30px; padding: 24px 34px; border-radius: 28px; background: rgba(243,235,221,.05); border: 2px solid rgba(184,146,42,.32); }}
.li .m {{ flex: none; width: 64px; height: 64px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font: 900 38px ID; }}
.li .m.ok {{ background: {GO}; color: #0E0C09; }}
.li .m.no {{ background: {RED}; color: #fff; }}
.li .m.n {{ border: 3px solid {GO}; color: {GO}; }}
.li .s {{ font: 700 46px/1.18 ID; }}
.warn .li {{ border-color: rgba(224,83,61,.45); }}
.col {{ width: 100%; padding: 30px 34px; border-radius: 32px; border: 2px solid rgba(184,146,42,.4); background: rgba(243,235,221,.04); }}
.col .a {{ display: inline-block; padding: 10px 26px; border-radius: 999px; background: {GO}; color: #0E0C09; font: 900 34px ID; letter-spacing: .2em; margin-bottom: 20px; }}
.col .it {{ font: 700 50px/1.35 ID; }}
.col .it:before {{ content: "— "; color: {GO}; }}
.duo {{ width: 100%; display: flex; gap: 26px; }}
.duo div {{ flex: 1; padding: 34px 0 30px; border-radius: 32px; text-align: center; border: 2px solid {GO}; }}
.duo div:first-child {{ background: {GO}; color: #0E0C09; }}
.duo .v {{ font: 900 140px/1 ID; letter-spacing: -.05em; }}
.duo .l {{ font: 700 38px ID; margin-top: 8px; }}
.step {{ width: 100%; display: flex; align-items: center; gap: 30px; padding: 26px 34px; border-radius: 28px; background: rgba(243,235,221,.05); border: 2px solid rgba(184,146,42,.32); }}
.step .n {{ flex: none; width: 92px; height: 92px; border-radius: 50%; background: {GO}; color: #0E0C09; display: flex; align-items: center; justify-content: center; font: 900 52px ID; }}
.step .s {{ font: 700 48px/1.15 ID; }}
.step .l {{ font: 700 32px/1.25 ID; color: rgba(243,235,221,.6); margin-top: 6px; }}
.grid {{ width: 100%; display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }}
.grid div {{ padding: 60px 0; border-radius: 30px; text-align: center; font: italic 600 76px CI; color: {GO}; border: 2px solid rgba(184,146,42,.4); background: rgba(243,235,221,.04); }}
.tab {{ width: 100%; border-radius: 30px; overflow: hidden; border: 2px solid rgba(184,146,42,.4); }}
.tab .r {{ display: grid; grid-template-columns: 1.2fr 1fr 1fr; padding: 22px 30px; font: 700 46px ID; border-top: 1px solid rgba(184,146,42,.25); }}
.tab .r span:not(:first-child) {{ text-align: center; }}
.tab .r.hd {{ font: 700 28px ID; letter-spacing: .12em; text-transform: uppercase; color: {GO}; border: 0; background: rgba(184,146,42,.12); }}
.tab .r span:nth-child(2) {{ color: {GO}; }}
.calc {{ width: 100%; border-radius: 32px; border: 2px solid rgba(184,146,42,.4); background: rgba(243,235,221,.04); padding: 20px 40px; }}
.calc .r {{ display: flex; justify-content: space-between; padding: 22px 0; font: 700 50px ID; border-bottom: 1px solid rgba(184,146,42,.2); opacity: 0; }}
.calc .r:last-child {{ border: 0; }}
.calc .r.tot {{ font-weight: 900; font-size: 60px; }}
.calc .r.me {{ color: {GO}; font-weight: 900; font-size: 64px; }}
.calc .r.dim {{ color: rgba(243,235,221,.55); }}
.cert {{ width: 760px; padding: 44px; border-radius: 36px; background: linear-gradient(140deg, #2b2214, #15110b); border: 3px solid {GO}; display: flex; gap: 40px; align-items: center; }}
.cert .q {{ flex: none; width: 210px; height: 210px; display: grid; grid-template-columns: repeat(9, 1fr); gap: 3px; padding: 12px; background: {CR}; border-radius: 16px; }}
.cert .q i {{ background: #0E0C09; border-radius: 2px; }} .cert .q i.o {{ background: transparent; }}
.cert .t1 {{ font: 900 30px ID; letter-spacing: .35em; color: {GO}; }}
.cert .t2 {{ font: italic 600 64px/1 CI; margin: 14px 0; }}
.cert .t3 {{ font: 700 26px ID; letter-spacing: .08em; color: rgba(243,235,221,.6); }}
.mode, .lvl {{ width: 100%; display: flex; align-items: center; gap: 30px; padding: 26px 34px; border-radius: 28px; background: rgba(243,235,221,.05); border: 2px solid rgba(184,146,42,.32); }}
.mode .n, .lvl .n {{ flex: none; width: 92px; height: 92px; border-radius: 24px; border: 3px solid {GO}; color: {GO}; display: flex; align-items: center; justify-content: center; font: italic 600 64px CI; }}
.lvl .n {{ border-radius: 50%; }}
.lvl:nth-child(n+3) .n {{ background: {GO}; color: #0E0C09; }}
.mode .s, .lvl .s {{ font: 900 52px/1.1 ID; }}
.mode .l, .lvl .l {{ font: 700 32px/1.3 ID; color: rgba(243,235,221,.6); margin-top: 6px; }}
.cap {{ position: absolute; left: 60px; right: 60px; top: 1520px; text-align: center; visibility: hidden; z-index: 30; font: 700 58px/1.25 ID; }}
.cap .w {{ margin: 0 .13em; opacity: .28; }}
.cap .w.g {{ color: {GO}; }}
"""
    def blk(b):
        k = b["t"]
        if k == "logo": return '<div class="logo">KADIO</div>'
        if k in ("h", "H", "k"): return f'<div class="{k}">{e(b["s"])}</div>'
        if k == "big": return f'<div class="big"><div class="v">{e(b["v"])}</div><div class="l">{e(b["l"])}</div></div>'
        if k == "li": return f'<div class="li"><div class="m {b["m"]}">{ {"ok": "✓", "no": "✕", "n": "•"}[b["m"]] }</div><div class="s">{e(b["s"])}</div></div>'
        if k == "col": return f'<div class="col"><div class="a">{e(b["a"])}</div>' + "".join(f'<div class="it">{e(x)}</div>' for x in b["items"]) + "</div>"
        if k == "duo": return '<div class="duo">' + "".join(f'<div><div class="v">{e(v)}</div><div class="l">{e(l)}</div></div>' for v, l in (b["a"], b["b"])) + "</div>"
        if k == "step": return f'<div class="step"><div class="n">{b["n"]}</div><div><div class="s">{e(b["s"])}</div>' + (f'<div class="l">{e(b["l"])}</div>' if b.get("l") else "") + "</div></div>"
        if k in ("mode", "lvl"): return f'<div class="{k}"><div class="n">{b["n"]}</div><div><div class="s">{e(b["s"])}</div><div class="l">{e(b["l"])}</div></div></div>'
        if k == "grid": return '<div class="grid">' + "".join(f"<div>{e(x)}</div>" for x in b["items"]) + "</div>"
        if k == "tab": return '<div class="tab"><div class="r hd"><span>Distance aller</span><span>Membre Club</span><span>Non-membre</span></div>' + "".join(
            f'<div class="r"><span>{a}</span><span>{m}</span><span>{n}</span></div>' for a, m, n in [("0 – 5 km", "8 $", "15 $"), ("6 – 10 km", "12 $", "20 $"), ("11 – 20 km", "18 $", "30 $"), ("21 – 30 km", "25 $", "40 $"), ("31 km +", "entente", "entente")]) + "</div>"
        if k == "calc": return '<div class="calc">' + "".join(f'<div class="r {c}" data-at="{at}"><span>{a}</span><span>{v}</span></div>' for a, v, c, at in [
            ("Prix affiché HT", "100,00 $", "", 0), ("TPS 5 %", "5,00 $", "dim", 1), ("TVQ 9,975 %", "9,98 $", "dim", 1), ("Le client paie", "114,98 $", "tot", 1),
            ("Toi · 75 %", "75,00 $", "me", 2), ("Kadio · 25 %", "25,00 $", "", 2), ("Taxes mises de côté", "14,98 $", "dim", 2)]) + "</div>"
        if k == "cert":
            rng = np.random.default_rng(3); q = "".join('<i class="o"></i>' if rng.random() < .45 and not ((r < 3 or r > 5) and (c < 3 or c > 5) and not (r > 5 and c > 5)) else "<i></i>" for r in range(9) for c in range(9))
            return f'<div class="cert"><div class="q">{q}</div><div><div class="t1">KADIO</div><div class="t2">Partenaire certifié</div><div class="t3">KADIO-CERT-XXXXXXXX</div></div></div>'
    body = '<div id="glow"></div><div id="top"><div class="brand">KADIO <span>· CONTRAT PARTENAIRE</span></div><div id="bar">' + "".join("<i><b></b></i>" for _ in CHAPS) + "</div>"
    body += "".join(f'<div class="cl" id="cl{n}"><em>{n:02d}</em>{e(c)}</div>' for n, c in enumerate(CHAPS, 1)) + "</div>"
    BT = []
    for j, P in enumerate(pg):
        if P.get("chap"):
            n = P["chap"]; body += f'<div class="chap" id="ch{j}"><div class="c">CHAPITRE</div><div class="n">{n:02d}</div><div class="s">{e(CHAPS[n - 1])}</div></div>'
        body += f'<div class="pg{" warn" if P.get("warn") else ""}" id="p{j}">' + "".join(f'<div class="b" id="p{j}b{q}">{blk(b)}</div>' for q, b in enumerate(P["blocks"])) + "</div>"
        BT.append([P["lt"][b.get("at", 0)] - (.15 if b.get("at", 0) == 0 else .05) + (.12 * sum(1 for x in P["blocks"][:q] if x.get("at", 0) == b.get("at", 0))) for q, b in enumerate(P["blocks"])])
    GOLDW = re.compile(r"(\d|%|\$|Kadio|KADIO)")
    for c, C in enumerate(caps):
        body += f'<div class="cap" id="c{c}">' + "".join(f'<span class="w{" g" if GOLDW.search(w) else ""}" id="c{c}w{k}">{e(w)}</span>' for k, (w, _) in enumerate(C["w"])) + "</div>"
    PG = [dict(t=P["t"], end=P["end"], ch=P.get("chap"), ct=P["chap_t"], lt=P["lt"], bt=BT[j]) for j, P in enumerate(pg)]
    CP = [dict(a=round(C["a"], 2), b=round(C["b"], 2), w=[x[1] for x in C["w"]]) for C in caps]
    js = "const PG = " + json.dumps(PG) + ", CP = " + json.dumps(CP) + ", NCH = " + str(len(CHAPS)) + ";\n" + """
kb("#glow", 0, T, { x: -200, y: 0 }, { x: 300, y: 500 });
fin("#top", .1, .6, { opacity: 0, y: -20 }, { opacity: 1, y: 0, ease: "power2.out" });
let curCh = 0, chStart = {};
PG.forEach(function (p, j) { if (p.ch) chStart[p.ch] = p.ct; });
for (let n = 1; n <= NCH; n++) { const a = chStart[n], b = chStart[n + 1] != null ? chStart[n + 1] : PG[PG.length - 1].t;
  if (a == null) continue; show("#cl" + n, a + 2.0, n < NCH ? b : PG[PG.length - 1].t);
  fin("#cl" + n, a + 2.0, .4, { opacity: 0, x: -20 }, { opacity: 1, x: 0, ease: "power2.out" });
  kb("#bar i:nth-child(" + n + ") b", a + 1.0, b - a - 1.0, { scaleX: 0 }, { scaleX: 1 }); }
PG.forEach(function (p, j) {
  if (p.ch) { const c = "#ch" + j; show(c, p.ct, p.t + .05);
    fin(c, p.ct, .45, { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", ease: "power4.inOut" }); cue(p.ct, "whoosh-cine.wav", .26);
    fin(c + " .c", p.ct + .3, .4, { opacity: 0, letterSpacing: "0.8em" }, { opacity: 1, letterSpacing: "0.35em", ease: "power2.out" });
    fin(c + " .n", p.ct + .35, .6, { opacity: 0, scale: 1.3, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", ease: "power3.out" }); cue(p.ct + .35, "bass.wav", .3);
    fin(c + " .s", p.ct + .65, .5, { opacity: 0, y: 40 }, { opacity: 1, y: 0, ease: "power3.out" });
    tl.to(c, { opacity: 0, scale: .96, duration: .3, ease: "power2.in" }, p.t - .3); tl.set(c, { opacity: 1, scale: 1 }, 0); }
  const s = "#p" + j; show(s, p.t, p.end);
  if (j) tl.fromTo(s, { opacity: 0 }, { opacity: 1, duration: .25, immediateRender: false }, p.t);
  tl.to(s, { opacity: 0, y: -30, duration: .25, ease: "power2.in" }, p.end - .25); tl.set(s, { opacity: 1, y: 0 }, 0);
  p.bt.forEach(function (bt, q) { const b = s + "b" + q;
    fin(b, Math.max(p.t, bt), .45, { opacity: 0, y: 46, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", ease: "power3.out" });
    cue(Math.max(p.t, bt), "pop-bubble.wav", .07);
    document.querySelectorAll(b + " .calc .r").forEach(function (r, z) { const at = p.lt[+r.dataset.at] + z * .18;
      tl.fromTo(r, { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: .35, ease: "power3.out", immediateRender: false }, at); tl.set(r, { opacity: 0 }, 0); cue(at, "type-click.wav", .1); });
    const bv = document.querySelector(b + " .big .v"); if (bv) cue(Math.max(p.t, bt), "cut_hit_sub.wav", .14);
  });
});
CP.forEach(function (c, i) { const s = "#c" + i; show(s, c.a, c.b);
  c.w.forEach(function (t, k) { tl.fromTo(s + "w" + k, { opacity: .28 }, { opacity: 1, duration: .12, immediateRender: false }, t); tl.set(s + "w" + k, { opacity: .28 }, 0); }); });
"""
    open(os.path.join(D, "index.html"), "w").write(page("Kadio, contrat partenaire", css, body, js, T, ("contrat_loop", 0)))
print(F, "ok")
