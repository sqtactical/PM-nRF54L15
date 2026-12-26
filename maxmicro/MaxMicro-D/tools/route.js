// Autorouter A* en rejilla de 0.05 mm: F.Cu (0), B.Cu (1) y, con sobrecoste, In2 (2, compartida con el plano 3V3). In1 = GND intacto. Con rip-up.
const fs = require('fs'), path = require('path');
const D = JSON.parse(fs.readFileSync(path.join(__dirname, 'route_in.json')));
const G = 0.05, NX = Math.round(D.W / G) + 1, NY = Math.round(D.H / G) + 1, N = NX * NY;
const CLR = 0.135, VR = 0.25, HOLE = 0.15, EDGE = 0.22, H2H = 0.26;
const PLANES = new Set(['GND', '+3V3']);
const width = n => PLANES.has(n) ? 0.25 : /VBUS$|VSYS|VBAT/.test(n) ? 0.3 : /VUSB/.test(n) ? 0.2 : /^(DCC|DECD|DECA|DECRF|DECD_R|RF_ANT|DECUSB)$/.test(n) ? 0.2 : /^RF_/.test(n) ? 0.35 : 0.15;
const DEADLINE = Date.now() + (+process.env.SEG || 50000), SEED = +(process.argv[2] || 0);
let rs = SEED * 7919 + 1; const rnd = () => (rs = (rs * 48271) % 2147483647) / 2147483647;

function segDist(px, py, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1], L = dx * dx + dy * dy;
  let t = L ? ((px - a[0]) * dx + (py - a[1]) * dy) / L : 0; t = t < 0 ? 0 : t > 1 ? 1 : t;
  return Math.hypot(px - a[0] - t * dx, py - a[1] - t * dy);
}
function polyDist(px, py, P) {
  let ins = false, d = 1e9;
  for (let i = 0, j = P.length - 1; i < P.length; j = i++) {
    if ((P[i][1] > py) !== (P[j][1] > py) && px < (P[j][0] - P[i][0]) * (py - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) ins = !ins;
    d = Math.min(d, segDist(px, py, P[j], P[i]));
  }
  return ins ? 0 : d;
}
const DONE = new Set(['J1.A4', 'J1.A9', 'J1.B4', 'J1.B9', 'D1.2', 'J1.A12', 'J1.B1', 'C1.1', 'C1.2', 'R25.1', 'C23.1', 'C23.2', 'C24.1', 'R24.1', 'R24.2', 'R23.1', 'R23.2', 'R22.1', 'R22.2', 'R21.1', 'R21.2', 'U4.11', 'U4.12', 'U4.13', 'J1.B6', 'J1.B7', 'R1.2', 'U3.1', 'U4.1', 'U4.2', 'U4.3', 'U4.4', 'U4.5', 'U4.6', 'U4.7', 'U4.8', 'U4.10', 'U4.14', 'U4.15', 'U4.16', 'U4.17', 'L6.1', 'L6.2', 'C4.1', 'C4.2', 'C20.1', 'C21.1', 'C22.1', 'C22.2', 'J3.1', 'U2.19', 'U2.20', 'R2.1', 'R2.2', 'J1.B5', 'U5.4', 'U5.6', 'J1.A7', 'J1.A6', 'U5.3', 'U5.1', 'U5.2', 'U5.5']);   // ya unidos por el par USB fijo (queda un pad de cada red en U5)
for (const [net, x1, y1, x2, y2, w] of D.fixed) {
  const L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L * w / 2, uy = (y2 - y1) / L * w / 2;
  D.pads.push({ ref: 'fix', num: '', net, layers: [0], th: false, npth: false, x: 0, y: 0, obs: true,
    poly: [[x1 - ux + uy, y1 - uy - ux], [x2 + ux + uy, y2 + uy - ux], [x2 + ux - uy, y2 + uy + ux], [x1 - ux - uy, y1 - uy + ux]] });
}
for (const [net, x, y] of D.fixv) D.pads.push({ ref: 'fixv', num: '', net, layers: [0, 1, 2], th: true, npth: false, x, y, obs: net === 'GND' || net === '+3V3',   /* las demas se unen a su red */
  poly: [...Array(16).keys()].map(i => [x + 0.25 * Math.cos(i * Math.PI / 8), y + 0.25 * Math.sin(i * Math.PI / 8)]) });
// alimentacion de la cara inferior: planos, vias y pistas ya puestos
for (const [net, l, poly] of D.pours) D.pads.push({ ref: 'pour', num: '', net, layers: [l], th: false, npth: false, x: 0, y: 0, obs: true, poly });
for (const [net, x, y] of D.chgv) D.pads.push({ ref: 'chgv', num: '', net, layers: [0, 1, 2], th: true, npth: false, x, y, obs: !(net === 'VBUS' && y === 7.85 || /^CHG_[12]A$/.test(net)), poly: [...Array(16).keys()].map(i => [x + 0.25 * Math.cos(i * Math.PI / 8), y + 0.25 * Math.sin(i * Math.PI / 8)]) });
for (const [net, x1, y1, x2, y2, w] of D.fixb) { const L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L * w / 2, uy = (y2 - y1) / L * w / 2; D.pads.push({ ref: 'fixb', num: '', net, layers: [1], th: false, npth: false, x: 0, y: 0, obs: true, poly: [[x1 - ux + uy, y1 - uy - ux], [x2 + ux + uy, y2 + uy - ux], [x2 + ux - uy, y2 + uy + ux], [x1 - ux - uy, y1 - uy + ux]] }); }
for (const p of D.pads) {
  const xs = p.poly.map(q => q[0]), ys = p.poly.map(q => q[1]);
  p.bb = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
  if (p.th) p.layers = [0, 1, 2]; if (p.npth) p.net = '#npth' + p.x;
  p.cx = Math.round((p.th ? p.x : (p.bb[0] + p.bb[2]) / 2) / G); p.cy = Math.round((p.th ? p.y : (p.bb[1] + p.bb[3]) / 2) / G);
}
function mark(bb, r, f) {
  const x0 = Math.max(0, Math.ceil((bb[0] - r) / G)), x1 = Math.min(NX - 1, Math.floor((bb[2] + r) / G));
  const y0 = Math.max(0, Math.ceil((bb[1] - r) / G)), y1 = Math.min(NY - 1, Math.floor((bb[3] + r) / G));
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) f(y * NX + x, x * G, y * G);
}
// mapas fijos por (red, ancho)
const fixedCache = new Map(), notchD = new Float32Array(N).fill(9);
for (let y = 0; y < 8 / G; y++) for (let x = 0; x < NX; x++) notchD[y * NX + x] = polyDist(x * G, y * G, D.notch);
function fixedMaps(net, hw) {
  const key = net + hw; if (fixedCache.has(key)) return fixedCache.get(key);
  const hard = [new Uint8Array(N), new Uint8Array(N), new Uint8Array(N)], via = new Uint8Array(N);
  const [kx0, ky0, kx1, ky1] = D.keepout;
  for (let y = 0; y < NY; y++) for (let x = 0; x < NX; x++) {
    const i = y * NX + x, X = x * G, Y = y * G, e = Math.min(X, Y, D.W - X, D.H - Y);
    const k = Math.hypot(Math.max(kx0 - X, 0, X - kx1), Math.max(ky0 - Y, 0, Y - ky1));
    if (e < EDGE + hw - 1e-6 || k < hw + 0.02) hard[0][i] = hard[1][i] = hard[2][i] = 1;
    const j = 9; // Math.hypot(Math.max(12.25 - X, 0, X - 14.15), Math.max(30.11 - Y, 0, Y - 32.2));   // bajo el conector IPEX: ni vias ni pistas en F.Cu
    if (j < hw + 0.02) hard[0][i] = 1; if (j < VR + 0.02) via[i] = 1;
    const u = notchD[i];   // muesca del USB
    if (u < EDGE + hw) hard[0][i] = hard[1][i] = hard[2][i] = 1; if (u < EDGE + VR) via[i] = 1;
    if (e < EDGE + VR - 1e-6 || k < VR + 0.02) via[i] = 1;
  }
  for (const p of D.pads) {
    const same = p.net === net && net !== '', c = p.npth ? 0.21 : CLR;
    if (!same) for (const l of p.layers) mark(p.bb, hw + c, (i, x, y) => { if (!hard[l][i] && polyDist(x, y, p.poly) < hw + c - 1e-6) hard[l][i] = 1; });
    const r = p.th ? Math.max(VR + c, 0.3) : same ? VR + 0.03 : VR + c;   // nunca via en pad
    mark(p.bb, r, (i, x, y) => { if (!via[i] && polyDist(x, y, p.poly) < r - 1e-6) via[i] = 1; });
  }
  const m = { hard, via }; fixedCache.set(key, m); return m;
}
// trabajos
const jobs = [], byNet = {};
for (const p of D.pads) if (!p.obs && !DONE.has(p.ref + '.' + p.num) && p.net && !p.npth && !/^unconnected/.test(p.net)) (byNet[p.net] ||= []).push(p);
for (const [net, ps] of Object.entries(byNet)) {
  if (PLANES.has(net)) { for (const p of ps) if (!p.th) {
      const ep = { 'U2.16': 'U2.29' }[p.ref + '.' + p.num];   // pata GND contra el pad central, que ya tiene vias termicas
      if (ep) jobs.push({ net, pads: [ps.find(q => q.ref + '.' + q.num === ep), p], len: 1, ep: true });
      else if (!/^U2\.29$/.test(p.ref + '.' + p.num)) jobs.push({ net, pads: [p], plane: true, len: 0 }); } }
  else {
    const uniq = []; for (const p of ps) if (!uniq.some(q => q.cx === p.cx && q.cy === p.cy)) uniq.push(p);
    if (uniq.length > 1) {
      const xs = uniq.map(p => p.cx), ys = uniq.map(p => p.cy);
      jobs.push({ net, pads: uniq, len: Math.max(...xs) - Math.min(...xs) + Math.max(...ys) - Math.min(...ys) });
    }
  }
}
/* VCC no depende solo del plano */ jobs.push({ net: '+3V3', pads: [byNet['+3V3'].find(p => p.ref === 'J2'), byNet['+3V3'].find(p => p.ref === 'C3')], len: 500 }); jobs.forEach((j, i) => { j.id = i; j.segs = []; j.vias = []; j.hw = ((j.plane || j.ep) && /^U[26]$/.test(j.pads[0].ref) ? 0.2 : width(j.net)) / 2; j.rips = 0; });
const hist = [new Float32Array(N), new Float32Array(N), new Float32Array(N)], LC = [1, 1, 3];
// cola binaria
const HK = new Float64Array(1 << 23), HV = new Int32Array(1 << 23);
class Heap {
  constructor() { this.k = HK; this.v = HV; this.n = 0; }
  push(k, v) { let i = this.n++; while (i) { const p = (i - 1) >> 1; if (this.k[p] <= k) break; this.k[i] = this.k[p]; this.v[i] = this.v[p]; i = p; } this.k[i] = k; this.v[i] = v; }
  pop() {
    const r = this.v[0], n = --this.n, k = this.k[n], v = this.v[n];
    if (n) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= n) break; if (c + 1 < n && this.k[c + 1] < this.k[c]) c++; if (this.k[c] >= k) break; this.k[i] = this.k[c]; this.v[i] = this.v[c]; i = c; } this.k[i] = k; this.v[i] = v; }
    return r;
  }
  get size() { return this.n; }
}
const HW = [1, 1.25, 1.1, 1.25][SEED % 4], HB = SEED < 4 ? 0.4 : 0.8;
const DX = [1, 1, 0, -1, -1, -1, 0, 1], DY = [0, 1, 1, 1, 0, -1, -1, -1];
const dist = new Float32Array(3 * N), from = new Int32Array(3 * N), dirv = new Int8Array(3 * N), done = new Uint8Array(3 * N);
const bbS = s => [Math.min(s.a[0], s.b[0]), Math.min(s.a[1], s.b[1]), Math.max(s.a[0], s.b[0]), Math.max(s.a[1], s.b[1])];

const FRZ = process.env.FREEZE === '1';
function route(job, penalty) {
  const { hard, via } = fixedMaps(job.net, job.hw);
  const soft = [new Uint8Array(N), new Uint8Array(N), new Uint8Array(N)], vsoft = new Uint8Array(N), vhard = new Uint8Array(N);
  for (const o of jobs) {
    if (o === job) continue; const same = o.net === job.net;
    if (!same) for (const s of o.segs) {
      const bb = bbS(s), r = job.hw + s.hw + CLR, rv = VR + s.hw + CLR;
      mark(bb, rv, (i, x, y) => { const d = segDist(x, y, s.a, s.b); if (d < r - 1e-6) soft[s.l][i] = 1; if (d < rv - 1e-6) vsoft[i] = 1; });
    }
    for (const v of o.vias) {
      const bb = [v[0], v[1], v[0], v[1]];
      if (same) mark(bb, 2 * HOLE + H2H, (i, x, y) => { if (Math.hypot(x - v[0], y - v[1]) < 2 * HOLE + H2H) vhard[i] = 1; });
      else mark(bb, 2 * VR + CLR, (i, x, y) => { const d = Math.hypot(x - v[0], y - v[1]); if (d < job.hw + VR + CLR - 1e-6) soft[0][i] = soft[1][i] = soft[2][i] = 1; if (d < 2 * VR + CLR - 1e-6) vsoft[i] = 1; });
    }
  }
  job.segs = []; job.vias = [];
  const src = new Set(); let todo = job.pads.slice(1);
  const addPad = p => { for (const l of p.layers) src.add(l * N + p.cy * NX + p.cx); };
  addPad(job.pads[0]);
  if (job.from) {
    src.clear(); todo = [job.pads[0]]; const f = job.from, add = (x, y, l) => src.add(l * N + Math.round(y / G) * NX + Math.round(x / G));
    for (const s of f.segs) { const L = Math.hypot(s.b[0] - s.a[0], s.b[1] - s.a[1]), n = Math.round(L / G) || 1; for (let i = 0; i <= n; i++) add(s.a[0] + (s.b[0] - s.a[0]) * i / n, s.a[1] + (s.b[1] - s.a[1]) * i / n, s.l); }
    for (const p of f.pads) addPad(p);
  }
  const run = () => {
    dist.fill(1e9); done.fill(0); from.fill(-1); dirv.fill(-1);
    const tgt = new Map(); let hx0 = 1e9, hy0 = 1e9, hx1 = -1e9, hy1 = -1e9;
    for (const p of todo) { for (const l of p.layers) tgt.set(l * N + p.cy * NX + p.cx, p); hx0 = Math.min(hx0, p.cx); hx1 = Math.max(hx1, p.cx); hy0 = Math.min(hy0, p.cy); hy1 = Math.max(hy1, p.cy); }
    const hfn = job.plane ? () => 0 : (x, y) => { const a = Math.max(hx0 - x, 0, x - hx1), b = Math.max(hy0 - y, 0, y - hy1); return HW * (Math.max(a, b) + 0.414 * Math.min(a, b)); };
    const H = new Heap();
    for (const s of src) { dist[s] = 0; const c = s % N; H.push(hfn(c % NX, (c / NX) | 0), s); }
    while (H.size) {
      const u = H.pop(); if (done[u]) continue; done[u] = 1;
      const l = (u / N) | 0, c = u - l * N, x = c % NX, y = (c / NX) | 0;
      if (tgt.has(u)) return { end: u, pad: tgt.get(u) };
      const canVia = !via[c] && !vhard[c] && !(FRZ && vsoft[c]);
      if (job.plane && canVia && (!vsoft[c] || dist[u] > 0 && penalty < 1e4 && done[u] && false)) return { end: u, planeVia: c };
      for (let d = 0; d < 8; d++) {
        const nx = x + DX[d], ny = y + DY[d]; if (nx < 0 || ny < 0 || nx >= NX || ny >= NY) continue;
        const nc = ny * NX + nx, v = l * N + nc; if (done[v] || hard[l][nc] || (FRZ && soft[l][nc])) continue;
        const pd = dirv[u]; let turn = 0; if (pd >= 0 && pd !== d) { const k = Math.abs(pd - d), kk = Math.min(k, 8 - k); turn = kk === 1 ? 0.6 : kk === 2 ? 3 : 20; }
        const w = (d & 1 ? 1.4142 : 1) * (LC[l] + hist[l][nc]) + turn + (soft[l][nc] ? penalty : 0), g = dist[u] + w;
        if (g < dist[v]) { dist[v] = g; from[v] = u; dirv[v] = d; H.push(g + hfn(nx, ny), v); }
      }
      let near = false; if (canVia) for (let w = u, k = 0; k < 12 && from[w] >= 0; w = from[w], k++) if (((w / N) | 0) !== ((from[w] / N) | 0)) { near = true; break; } /* dos taladros de la misma pista, separados */ if (canVia && !near) for (let m = 0; m < 3; m++) { if (m === l) continue; const v = m * N + c; if (!done[v] && !hard[m][c] && !(FRZ && soft[m][c])) { const g = dist[u] + 22 + (vsoft[c] ? penalty * 6 : 0); if (g < dist[v]) { dist[v] = g; from[v] = u; dirv[v] = -1; H.push(g + hfn(x, y), v); } } }
    }
    return null;
  };
  const commit = end => {
    const pts = []; for (let u = end; u >= 0; u = from[u]) { pts.push(u); src.add(u); }
    const at = u => { const c = u % N; return [(c % NX) * G, ((c / NX) | 0) * G]; }, ly = u => (u / N) | 0;
    let i = 0; while (i < pts.length - 1) {
      if (ly(pts[i]) !== ly(pts[i + 1])) { const v = at(pts[i]); job.vias.push(v); mark([v[0], v[1], v[0], v[1]], 2 * HOLE + H2H, (i, x, y) => { if (Math.hypot(x - v[0], y - v[1]) < 2 * HOLE + H2H) vhard[i] = 1; }); i++; continue; }
      const a = at(pts[i]), b0 = at(pts[i + 1]), dx = b0[0] - a[0], dy = b0[1] - a[1]; let j = i + 1;
      while (j + 1 < pts.length && ly(pts[j + 1]) === ly(pts[i])) { const p = at(pts[j]), q = at(pts[j + 1]); if (Math.abs(q[0] - p[0] - dx) > 1e-6 || Math.abs(q[1] - p[1] - dy) > 1e-6) break; j++; }
      job.segs.push({ a, b: at(pts[j]), l: ly(pts[i]), hw: job.hw }); i = j;
    }
    return pts;
  };
  if (job.plane) {
    const r = run(); if (!r) return false; commit(r.end);
    job.vias.push([(r.planeVia % NX) * G, ((r.planeVia / NX) | 0) * G]);
  } else while (todo.length) { const r = run(); if (!r) return false; commit(r.end); addPad(r.pad); todo = todo.filter(p => p !== r.pad); }
  return true;
}
function segSeg(s, t) { return Math.min(segDist(s.a[0], s.a[1], t.a, t.b), segDist(s.b[0], s.b[1], t.a, t.b), segDist(t.a[0], t.a[1], s.a, s.b), segDist(t.b[0], t.b[1], s.a, s.b), cross(s, t) ? 0 : 1e9); }
function cross(s, t) {
  const o = (a, b, c) => Math.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]));
  return o(s.a, s.b, t.a) !== o(s.a, s.b, t.b) && o(t.a, t.b, s.a) !== o(t.a, t.b, s.b);
}
function conflicts(j) {
  const out = new Set(); let where = []; const wv = [];
  for (const o of jobs) {
    if (o === j) continue; const same = o.net === j.net; let hit = false;
    if (!same) {
      for (const s of j.segs) for (const t of o.segs) if (s.l === t.l && segSeg(s, t) < s.hw + t.hw + CLR - 2e-3) { hit = true; where.push([s, t]); }
      for (const s of j.segs) for (const v of o.vias) if (segDist(v[0], v[1], s.a, s.b) < s.hw + VR + CLR - 2e-3) { hit = true; wv.push([v, s.l]); }
      for (const v of j.vias) for (const t of o.segs) if (segDist(v[0], v[1], t.a, t.b) < t.hw + VR + CLR - 2e-3) { hit = true; wv.push([v, t.l]); }
    }
    for (const v of j.vias) for (const w of o.vias) if (Math.hypot(v[0] - w[0], v[1] - w[1]) < (same ? 2 * HOLE + H2H : 2 * VR + CLR) - 2e-3) hit = true;
    if (hit) out.add(o);
  }
  for (const [s, t] of where) mark(bbS(t), t.hw + CLR, (i, x, y) => { if (segDist(x, y, t.a, t.b) < t.hw + CLR && segDist(x, y, s.a, s.b) < 0.4) hist[s.l][i] += HB; });
  for (const [v, l] of wv) mark([v[0], v[1], v[0], v[1]], VR + CLR, (i, x, y) => { if (Math.hypot(x - v[0], y - v[1]) < VR + CLR) hist[l][i] += HB; });   // sin esto, dos redes que chocan via-pista se expulsan sin fin
  return out;
}
const PRI = j => /^(CLK_8M|RF_|XC|XL|DCC|DECD|DECA|DECRF|DECUSB|TXR)/.test(j.net) ? 1 : 0;   // RF, cristales y DC/DC primero
// modo incremental: BASE = trazado anterior; conserva las redes que siguen cumpliendo y rehace masa, 3V3 y las que chocan o van en RIPNET
if (process.env.BASE) {
  const B = JSON.parse(fs.readFileSync(process.env.BASE)), rip = new Set((process.env.RIPNET || '').split(',')), seen = new Set(), out = [], nuevos = [];
  for (const j of jobs) {
    if (PLANES.has(j.net) || rip.has(j.net) || seen.has(j.net)) continue; seen.add(j.net);
    const T = B.tracks.filter(t => t.net === j.net), V = B.vias.filter(v => v.net === j.net); let bad = 0;
    for (const t of T) {
      const { hard } = fixedMaps(j.net, Math.min(t.w / 2, j.hw)), L = Math.hypot(t.x2 - t.x1, t.y2 - t.y1), n = Math.ceil(L / 0.1);
      for (let i = 0; i <= n; i++) if (hard[t.l][Math.round((t.y1 + (t.y2 - t.y1) * i / n) / G) * NX + Math.round((t.x1 + (t.x2 - t.x1) * i / n) / G)]) bad++;
    }
    const { via } = fixedMaps(j.net, j.hw); for (const v of V) if (D.pads.some(p => p.net !== j.net && polyDist(v.x, v.y, p.poly) < VR + CLR - 0.012)) bad += 9;
    if (T.length && !process.env.NOSPLIT) {
      const okT = T.filter(t => { const { hard } = fixedMaps(j.net, Math.min(t.w / 2, j.hw)), L = Math.hypot(t.x2 - t.x1, t.y2 - t.y1), n = Math.ceil(L / 0.1) || 1; for (let i = 0; i <= n; i++) if (hard[t.l][Math.round((t.y1 + (t.y2 - t.y1) * i / n) / G) * NX + Math.round((t.x1 + (t.x2 - t.x1) * i / n) / G)]) return false; return true; });
      const okV = V.filter(v => !D.pads.some(p => p.net !== j.net && polyDist(v.x, v.y, p.poly) < VR + CLR - 0.012));
      const el = [...okT.map(t => ({ t })), ...okV.map(v => ({ v })), ...j.pads.map(p => ({ p }))], par = el.map((_, i) => i), f = i => { while (par[i] !== i) i = par[i]; return i; };
      const sd = (x, y, t) => segDist(x, y, [t.x1, t.y1], [t.x2, t.y2]);
      const toca = (a, b) => {
        if (a.t && b.t) return a.t.l === b.t.l && Math.min(sd(a.t.x1, a.t.y1, b.t), sd(a.t.x2, a.t.y2, b.t), sd(b.t.x1, b.t.y1, a.t), sd(b.t.x2, b.t.y2, a.t)) < 0.02;
        if (a.p) [a, b] = [b, a];
        if (a.t && b.v) return sd(b.v.x, b.v.y, a.t) < 0.02; if (a.v && b.t) return sd(a.v.x, a.v.y, b.t) < 0.02;
        if (a.t && b.p) return b.p.layers.includes(a.t.l) && (sd(b.p.cx * G, b.p.cy * G, a.t) < 0.06 || polyDist(a.t.x1, a.t.y1, b.p.poly) < 1e-6 || polyDist(a.t.x2, a.t.y2, b.p.poly) < 1e-6);
        return false;
      };
      for (let a = 0; a < el.length; a++) for (let b = 0; b < a; b++) if (f(a) !== f(b) && toca(el[a], el[b])) par[f(a)] = f(b);
      const C = {}; el.forEach((e, i) => { const c = C[f(i)] ||= { pads: [], segs: [], vias: [] }; if (e.t) c.segs.push({ a: [e.t.x1, e.t.y1], b: [e.t.x2, e.t.y2], l: e.t.l, hw: e.t.w / 2 }); if (e.v) c.vias.push([e.v.x, e.v.y]); if (e.p) c.pads.push(e.p); });
      const cs = Object.values(C).filter(c => c.pads.length).sort((a, b) => b.pads.length - a.pads.length || b.segs.length - a.segs.length);
      if (cs[0].segs.length && (bad > 1 || cs.length > 1)) {
        j.pads = cs[0].pads; j.segs = cs[0].segs; j.vias = cs[0].vias; out.push(j.net + '(' + (cs.length - 1) + ' cortes)');
        for (const c of cs.slice(1)) {
          let own = null; if (c.segs.length) { own = { net: j.net, pads: c.pads, len: 1, segs: c.segs, vias: c.vias, hw: j.hw, rips: 0 }; nuevos.push(own); }
          nuevos.push({ net: j.net, pads: [c.pads[0]], len: 2, segs: [], vias: [], hw: j.hw, rips: 0, from: j });
        }
        continue;
      }
    }
    if (bad > 1 || !T.length) { out.push(j.net); continue; }
    j.segs = T.map(t => ({ a: [t.x1, t.y1], b: [t.x2, t.y2], l: t.l, hw: t.w / 2 })); j.vias = V.map(v => [v.x, v.y]);
  }
  for (const n of nuevos) { n.id = jobs.length; jobs.push(n); }
  for (const e of (process.env.ADD || '').split(',').filter(Boolean)) { const p = D.pads.find(p => p.ref + '.' + p.num === e), m = jobs.find(j => j.net === p.net && !j.from); m.pads = m.pads.filter(q => q !== p); jobs.push({ id: jobs.length, net: p.net, pads: [p], len: 2, segs: [], vias: [], hw: (+process.env.ADDW || 0.2) / 2, rips: 0, from: m }); }
  // masa y 3V3: cada pata conserva su tramo hasta la via
  const usadas = new Set();
  for (const j of jobs) {
    if (!PLANES.has(j.net) || j.ep || rip.has(j.net) || rip.has(j.net + ':' + j.pads[0].ref + '.' + j.pads[0].num)) continue;
    const T = B.tracks.filter(t => t.net === j.net), V = B.vias.filter(v => v.net === j.net), T1 = new Set(), V1 = new Set(), p0 = j.pads[0], eq = (a, b, c, d) => Math.hypot(a - c, b - d) < 0.02;
    let fr = []; for (const t of T) for (const [x, y] of [[t.x1, t.y1], [t.x2, t.y2]]) if (p0.layers.includes(t.l) && polyDist(x, y, p0.poly) < 1e-6) fr.push([x, y, t.l]);
    const vis = new Set();
    while (fr.length) {
      const [x, y, l] = fr.pop(), k = x.toFixed(3) + ',' + y.toFixed(3) + ',' + l; if (vis.has(k)) continue; vis.add(k);
      for (const v of V) if (eq(x, y, v.x, v.y)) { V1.add(v); if (!j.plane) fr.push([x, y, 0], [x, y, 1], [x, y, 2]); }
      if (j.plane && V1.size) continue;
      for (const t of T) if (t.l === l) { if (eq(x, y, t.x1, t.y1)) { T1.add(t); fr.push([t.x2, t.y2, l]); } if (eq(x, y, t.x2, t.y2)) { T1.add(t); fr.push([t.x1, t.y1, l]); } }
    }
    if (!V1.size) { out.push(j.net + ':' + p0.ref + '.' + p0.num); continue; }
    let bad = 0;
    for (const t of T1) { const { hard } = fixedMaps(j.net, t.w / 2), n = Math.ceil(Math.hypot(t.x2 - t.x1, t.y2 - t.y1) / 0.1) || 1; for (let i = 0; i <= n; i++) if (hard[t.l][Math.round((t.y1 + (t.y2 - t.y1) * i / n) / G) * NX + Math.round((t.x1 + (t.x2 - t.x1) * i / n) / G)]) bad++; }
    for (const v of V1) if (D.pads.some(p => p.net !== j.net && polyDist(v.x, v.y, p.poly) < VR + CLR - 0.012)) bad += 9;
    if (bad > 1) { out.push(j.net + ':' + p0.ref + '.' + p0.num); continue; }
    j.segs = [...T1].map(t => ({ a: [t.x1, t.y1], b: [t.x2, t.y2], l: t.l, hw: t.w / 2 })); j.vias = [...V1].filter(v => !usadas.has(v)).map(v => { usadas.add(v); return [v.x, v.y]; });
    if (!j.segs.length) j.segs = [{ a: [p0.cx * G, p0.cy * G], b: [p0.cx * G, p0.cy * G], l: p0.layers[0], hw: 0.05 }];
  }
  console.log('REHACE', out.concat([...rip]).join(' '));
}
const queue = jobs.filter(j => !j.segs.length).sort((a, b) => PRI(b) - PRI(a) || (b.plane ? 1 : 0) - (a.plane ? 1 : 0) || a.len - b.len);
const DB = {}; let it = 0; const failed = new Set(), SF = path.join(__dirname, `route_state_${SEED}.json`);
if (process.argv[3] === "resume" && fs.existsSync(SF)) {   // continua una semilla a medias
  const S = JSON.parse(fs.readFileSync(SF)); S.jobs.forEach((s, i) => Object.assign(jobs[i], s)); queue.splice(0, 1e9, ...S.queue.map(i => jobs[i])); it = S.it;
  if (process.env.RIP) for (const j of jobs) if (process.env.RIP.split(',').some(r => r === j.net || j.pads.some(p => p.ref === r)) && !queue.includes(j)) { j.segs = []; j.vias = []; queue.push(j); }   // piezas movidas
  S.hist.forEach((h, l) => h.forEach(([i, v]) => hist[l][i] = v));
}
while (queue.length && Date.now() < DEADLINE) {
  const j = queue.shift(); it++; if (process.env.TRZ && it < 45) console.log('>', it, j.net, j.pads.map(p => p.ref + '.' + p.num).slice(0, 2).join('/'), 'cola', queue.length); if (j.from && queue.includes(j.from)) { queue.push(j); continue; }
  if (!route(j, [6, 4, 9, 14][SEED % 4] * +(process.env.PEN || 1) + j.rips * [1.5, 1, 2, 0.8][SEED % 4])) { failed.add(j); j.segs = []; j.vias = []; console.log('SIN RUTA', j.net, j.pads.map(p => p.ref + '.' + p.num).join(' ')); continue; }
  for (const o of conflicts(j)) { if (process.env.TRZ && it < 45) console.log('     echa', o.net, o.pads.map(p => p.ref + '.' + p.num).slice(0, 2).join('/')); if (process.env.DBG) { const k = [j.net, o.net].sort().join('~'); DB[k] = (DB[k] || 0) + 1; } o.segs = []; o.vias = []; o.rips++; if (!queue.includes(o)) queue.push(o); for (const c of jobs) if (c.from === o) { c.segs = []; c.vias = []; if (!queue.includes(c)) queue.push(c); } }
}
for (const j of queue) console.log('PENDIENTE', j.net);
if (process.env.DBG) console.log(JSON.stringify(Object.entries(DB).sort((a, b) => b[1] - a[1]).slice(0, 14)));
fs.writeFileSync(SF, JSON.stringify({ it, queue: queue.map(j => j.id), jobs: jobs.map(j => ({ segs: j.segs, vias: j.vias, rips: j.rips })), hist: hist.map(h => { const o = []; h.forEach((v, i) => { if (v) o.push([i, v]); }); return o; }) }));
// vias de cosido GND
const st = { net: 'GND', pads: [], segs: [], vias: [], hw: 0.125, plane: true }; jobs.push(st);
if (!queue.length) {
  const { via } = fixedMaps('GND', 0.125);
  for (let y = 0.6; y < 32.6; y += 0.2) for (let x = 0.5; x < 17.6; x += 0.2) {
    const cx = Math.round(x / G), cy = Math.round(y / G), X = cx * G, Y = cy * G; if (via[cy * NX + cx]) continue;
    let ok = !st.vias.some(v => Math.hypot(v[0] - X, v[1] - Y) < 2.2);
    for (const o of jobs) { if (!ok) break; if (o === st) continue;
      for (const v of o.vias) if (Math.hypot(v[0] - X, v[1] - Y) < (o.net === 'GND' ? 1.5 : 2 * VR + CLR)) { ok = false; break; }
      if (ok && o.net !== 'GND') for (const s of o.segs) if (segDist(X, Y, s.a, s.b) < s.hw + VR + CLR) { ok = false; break; } }
    if (ok) st.vias.push([X, Y]);
  }
}
const tracks = [], vias = [];
for (const j of jobs) { for (const s of j.segs) tracks.push({ x1: s.a[0], y1: s.a[1], x2: s.b[0], y2: s.b[1], l: s.l, w: s.hw * 2, net: j.net }); for (const v of j.vias) vias.push({ x: v[0], y: v[1], net: j.net }); }
fs.writeFileSync(path.join(__dirname, `route_out_${SEED}.json`), JSON.stringify({ bad: failed.size + queue.length, tracks, vias }));
console.log(`iteraciones ${it}, trabajos ${jobs.length}, fallidos ${failed.size}, pendientes ${queue.length}, pistas ${tracks.length}, vias ${vias.length} (cosido ${st.vias.length})`);
