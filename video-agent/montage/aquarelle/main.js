// « Anatomie d'une natte » — Watercolor Brush (Lemo-Opuscar), vertical 1080×1920
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
const T = TIMING.starts, DV = TIMING.durs, SUB = TIMING.texts;
window.DUR = TIMING.dur;
const CX = 540, CY = 880, RX = 330, RY = 420;
const SKIN = '#9a6446', SKIN2 = '#c88e68', HAIR = '#2a1d16', HAIR2 = '#3b2a20', PART = '#d6a47c', VERM = '#c8442a', INKB = '#5a4636';
let PAPER_IMG, skinC, hairC, firstLine, parts = [], braids = [], contour = [], leaders = {}, neck;

function inEll(x, y, k) { return ((x - CX) / RX) ** 2 + ((y - CY) / RY) ** 2 < k * k; }
function chord(dx, dy, off, k) {  // segment d'une droite (direction dx,dy, décalage perpendiculaire off) dans l'ellipse k
  const nx = -dy, ny = dx, px = CX + nx * off, py = CY + ny * off;
  const a = (dx / RX) ** 2 + (dy / RY) ** 2, b = 2 * ((px - CX) * dx / RX ** 2 + (py - CY) * dy / RY ** 2), c = ((px - CX) / RX) ** 2 + ((py - CY) / RY) ** 2 - k * k;
  const D = b * b - 4 * a * c; if (D <= 0) return null;
  const u0 = (-b - Math.sqrt(D)) / (2 * a), u1 = (-b + Math.sqrt(D)) / (2 * a);
  return [px + dx * u0, py + dy * u0, px + dx * u1, py + dy * u1];
}
function washCanvas(seed, poly, fill, alpha, passes = 3, jit = 10) {
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  withSeed(seed, () => { for (let p = 0; p < passes; p++) { g.beginPath(); poly.forEach(([x, y], i) => { const X = x + rnd(-jit, jit), Y = y + rnd(-jit, jit); i ? g.lineTo(X, Y) : g.moveTo(X, Y); }); g.closePath(); g.fillStyle = rgba(fill, alpha / passes * 1.25); g.fill(); } });
  return c;
}
function ellPoly(k, n = 90, sx = 1, sy = 1, dy = 0) { const P = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; P.push([CX + Math.cos(a) * RX * k * sx, CY + dy + Math.sin(a) * RY * k * sy]); } return P; }
function wipeDraw(img, p, y0, y1) {  // révélation au bord de pinceau ondulé, de haut en bas
  if (p <= 0) return; if (p >= 1) { ctx.drawImage(img, 0, 0); return; }
  const yy = lerp(y0, y1, p); ctx.save(); ctx.beginPath(); ctx.moveTo(0, -10);
  for (let x = 0; x <= W; x += 30) ctx.lineTo(x, yy + Math.sin(x * .021 + p * 7) * 26 + Math.sin(x * .057) * 10);
  ctx.lineTo(W, -10); ctx.closePath(); ctx.clip(); ctx.drawImage(img, 0, 0); ctx.restore();
}
function hand(txt, x, y, p, o = {}) {
  if (p <= 0) return; const size = o.size || 46; ctx.save();
  ctx.font = `500 ${size}px Caveat`; const w = ctx.measureText(txt).width, x0 = o.align === 'right' ? x - w : x;
  ctx.beginPath(); ctx.rect(x0 - 10, y - size * 1.1, (w + 20) * clamp(p), size * 1.6); ctx.clip();
  ctx.fillStyle = rgba(PAPER, .75); ctx.lineWidth = 8; ctx.strokeStyle = rgba(PAPER, .8); ctx.strokeText(txt, x0, y);
  ctx.fillStyle = rgba(o.col || INK, .9); ctx.fillText(txt, x0, y); ctx.restore();
}
function mono(txt, x, y, a, size = 24, align = 'left') { ctx.save(); ctx.font = `500 ${size}px "IBM Plex Mono"`; ctx.letterSpacing = '6px'; ctx.textAlign = align; ctx.fillStyle = rgba(INKB, a); ctx.fillText(txt, x, y); ctx.restore(); }
function chain(x0, y0, x1, y1) {  // une natte : mailles alternées le long du segment
  const L = Math.hypot(x1 - x0, y1 - y0), dx = (x1 - x0) / L, dy = (y1 - y0) / L, nx = -dy, ny = dx, S = [], step = 24;
  for (let s = 10, k = 0; s < L - 10; s += step, k++) {
    const cx = x0 + dx * s, cy = y0 + dy * s, side = k % 2 ? 1 : -1;
    const a = [cx - dx * 13 + nx * side * 10, cy - dy * 13 + ny * side * 10], b = [cx + dx * 13 - nx * side * 6, cy + dy * 13 - ny * side * 6];
    S.push(mk(qcurve(a[0], a[1], b[0], b[1], side * 4, 6), rnd(15, 19), pick([HAIR, '#1d1510', HAIR2]), { prof: 'leaf', nb: 3, a: rnd(.8, .95), rough: .28 }));
    if (k % 2) S.push(mk(qcurve(a[0] + dx * 4, a[1] + dy * 4, b[0] - dx * 4, b[1] - dy * 4, side * 3, 4), 3.5, '#7a5640', { prof: 'leaf', nb: 0, a: .55 }));
  }
  return S;
}
function build() {
  skinC = washCanvas(11, ellPoly(1.02, 90, 1, 1), SKIN2, .55, 3, 12);
  neck = washCanvas(12, [[CX - 150, CY + RY * .8], [CX + 150, CY + RY * .8], [CX + 165, CY + RY + 150], [CX + 330, CY + RY + 250], [CX + 420, CY + RY + 330], [CX - 420, CY + RY + 330], [CX - 330, CY + RY + 250], [CX - 165, CY + RY + 150]], SKIN2, .5, 3, 14);
  { const g = neck.getContext('2d'); g.globalCompositeOperation = 'destination-out'; const gr = g.createLinearGradient(0, CY + RY + 150, 0, CY + RY + 340); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = gr; g.fillRect(0, CY + RY + 150, W, 200); }
  hairC = washCanvas(13, ellPoly(.97, 90, 1, .985, -8), HAIR2, .62, 4, 9);
  const hairDeep = washCanvas(14, ellPoly(.9, 70, 1, .97, -14), HAIR, .45, 3, 12); hairC.getContext('2d').drawImage(hairDeep, 0, 0);
  const SP = 150, D = Math.SQRT1_2;
  withSeed(21, () => {
    const fl = chord(D, D, 0, .92); firstLine = mk(qcurve(fl[0], fl[1], fl[2], fl[3], 6, 28), 7, PART, { prof: 'even', nb: 3, a: .95, rough: .25 });
    for (const off of [-300, -150, 150, 300]) { const c = chord(D, D, off, .92); if (c) parts.push(mk(qcurve(c[0], c[1], c[2], c[3], rnd(-6, 6), 22), 6.5, PART, { prof: 'even', nb: 3, a: .93, rough: .25 })); }
    for (const off of [-300, -150, 0, 150, 300]) { const c = chord(D, -D, off, .92); if (c) parts.push(mk(qcurve(c[0], c[1], c[2], c[3], rnd(-6, 6), 22), 6.5, PART, { prof: 'even', nb: 3, a: .93, rough: .25 })); }
  });
  withSeed(31, () => {
    const L = [];
    for (const off of [-225, -75, 75, 225]) { const c = chord(D, D, off, .86); if (c) L.push(chain(c[0], c[1], c[2], c[3])); }
    for (const off of [-225, -75, 75, 225]) { const c = chord(D, -D, off, .86); if (c) L.push(chain(c[0], c[1], c[2], c[3])); }
    // entrelacer : une natte de chaque famille à tour de rôle
    for (let i = 0; i < 4; i++) { braids.push(L[i]); braids.push(L[i + 4]); }
  });
  withSeed(41, () => {  // contour net à la nuque + petit dégradé
    const P = []; for (let i = 0; i <= 30; i++) { const a = Math.PI * (.2 + .6 * i / 30); P.push([CX + Math.cos(a) * RX * .965, CY + Math.sin(a) * RY * .965]); }
    contour.push(mk(P, 6, INK, { prof: 'even', nb: 2, a: .9, rough: .2 }));
    for (let i = 0; i < 46; i++) { const a = Math.PI * (.24 + .52 * rnd()), r = rnd(.97, 1.07), x = CX + Math.cos(a) * RX * r, y = CY + Math.sin(a) * RY * r;
      contour.push(mk(qcurve(x, y, x + rnd(-2, 2), y + rnd(6, 14), 0, 3), rnd(2.5, 4), HAIR, { prof: 'tip', nb: 0, a: rnd(.35, .7) * (1.08 - r) * 4 })); }
    leaders.sep = mk(qcurve(760, 300, 660, 520, -30, 14), 2.6, INK, { prof: 'even', nb: 0, a: .85, rough: .3 });
    leaders.cro = mk(qcurve(250, 1430, 400, 1060, 40, 14), 2.6, INK, { prof: 'even', nb: 0, a: .85, rough: .3 });
    leaders.con = mk(qcurve(800, 1440, 690, 1255, 30, 14), 2.6, INK, { prof: 'even', nb: 0, a: .85, rough: .3 });
  });
}
function subtitle(t) {
  for (let i = 0; i < SUB.length; i++) {
    const a = T[i] - .1, b = Math.max(T[i] + 1.8, T[i] + DV[i] + .6); if (t < a || t > b) continue;
    const al = ss(seg(t, a, a + .3)) * (1 - ss(seg(t, b - .3, b)));
    ctx.save(); ctx.font = 'italic 600 46px "Cormorant Garamond"'; ctx.textAlign = 'center';
    const words = SUB[i].split(' '), lines = ['']; for (const w of words) { const tst = (lines[lines.length - 1] + ' ' + w).trim(); if (ctx.measureText(tst).width > 880) lines.push(w); else lines[lines.length - 1] = tst; }
    lines.forEach((l, k) => { const y = 1790 + k * 54 - (lines.length - 1) * 27; ctx.lineWidth = 10; ctx.strokeStyle = rgba(PAPER, .85 * al); ctx.strokeText(l, 540, y); ctx.fillStyle = rgba(INK, .78 * al); ctx.fillText(l, 540, y); });
    ctx.restore();
  }
}
function render(t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.drawImage(PAPER_IMG, 0, 0);
  mono('CARNET N° 1 · KADIO COIFFURE', 70, 110, ss(seg(t, .3, 1.2)));
  const z = 1 + .07 * eio(seg(t, T[2], T[3] + 1.5)) - .07 * eio(seg(t, T[4] - .6, T[4] + 1.2)), oy = -40 * eio(seg(t, T[4] - .6, T[4] + 1.2));
  ctx.setTransform(z, 0, 0, z, CX * (1 - z), CY * (1 - z) + oy);
  // tête : peau, nuque, cheveux (révélés au pinceau)
  wipeDraw(neck, eio(seg(t, T[1] - 1.0, T[1] + .2)), CY + RY * .6, H);
  wipeDraw(skinC, eio(seg(t, T[1] - 1.1, T[1] + .2)), CY - RY - 40, CY + RY + 60);
  wipeDraw(hairC, eio(seg(t, T[1] - .7, T[1] + .8)), CY - RY - 40, CY + RY + 40);
  // première ligne puis séparations
  drawS(ctx, firstLine, eo(seg(t, T[0] + .5, T[0] + 2.1)));
  drawList(ctx, parts, seg(t, T[1] + .5, T[1] + DV[1] + .2));
  // nattes croisées, maille par maille
  braids.forEach((S, i) => { const a = T[2] + i * (DV[2] + .6) / braids.length * .8; drawList(ctx, S, seg(t, a, a + 1.1)); });
  // contour
  drawList(ctx, contour, seg(t, T[3] + .3, T[3] + 1.9));
  // notes manuscrites
  drawS(ctx, leaders.sep, eo(seg(t, T[1] + 1.2, T[1] + 1.9))); hand('séparation, tracée à la main', 560, 280, seg(t, T[1] + 1.5, T[1] + 2.6), { size: 50 });
  drawS(ctx, leaders.cro, eo(seg(t, T[2] + 1.4, T[2] + 2.1))); hand('croisées · motif unique', 90, 1490, seg(t, T[2] + 1.7, T[2] + 2.9), { size: 50 });
  drawS(ctx, leaders.con, eo(seg(t, T[3] + 1.0, T[3] + 1.6))); hand('contour net', 700, 1500, seg(t, T[3] + 1.2, T[3] + 2.0), { size: 50 });
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  // fin : titre, sceau vermillon, coordonnées
  const tt = T[4] - .4;
  if (t > tt) {
    const p = seg(t, tt, tt + 1.2);
    ctx.save(); ctx.beginPath(); ctx.rect(0, 140, W * eo(p), 260); ctx.clip();
    ctx.font = '600 104px "Cormorant Garamond"'; ctx.fillStyle = rgba(INK, .92); ctx.fillText('Nattes', 70, 250);
    ctx.font = 'italic 600 92px "Cormorant Garamond"'; ctx.fillStyle = rgba(INKB, .9); ctx.fillText('design croisé', 70, 340); ctx.restore();
    const sp = seg(t, T[4] + .8, T[4] + 1.05), sa = ss(seg(t, T[4] + .8, T[4] + .9));
    if (sa > 0) { ctx.save(); ctx.translate(870, 1580); ctx.rotate(-.08); const k = 1.35 - .35 * eo(sp); ctx.scale(k, k);
      ctx.fillStyle = rgba(VERM, .86 * sa); ctx.fillRect(-82, -82, 164, 164); ctx.globalCompositeOperation = 'destination-out';
      ctx.font = '600 58px "Cormorant Garamond"'; ctx.textAlign = 'center'; ctx.fillStyle = rgba('#000000', .9 * sa); ctx.fillText('KA', 0, -10); ctx.fillText('DIO', 0, 52); ctx.restore(); }
    hand('Kadio Coiffure · Longueuil', 70, 1560, seg(t, T[4] + .2, T[4] + 1.4), { size: 60 });
    mono('514 919-5970 · KADIOCOIFFURE.COM', 72, 1630, ss(seg(t, T[4] + 1.2, T[4] + 1.8)), 22);
  }
  subtitle(t);
}
window.render = render;
window.TEXTS = () => [];
(async () => {
  PAPER_IMG = new Image(); PAPER_IMG.src = 'paper.jpg'; await PAPER_IMG.decode();
  await Promise.all(['500 50px Caveat', '500 24px "IBM Plex Mono"', '600 104px "Cormorant Garamond"', 'italic 600 46px "Cormorant Garamond"'].map(f => document.fonts.load(f)));
  build(); window.READY = true;
})();
