// Lanza varias semillas en paralelo y se queda con la mejor ruta completa.
const { spawn } = require('child_process'), fs = require('fs'), path = require('path');
const base = +(process.argv[2] || 0), n = Math.max(2, Math.min(7, require("os").cpus().length / 2 - 1)), f = s => path.join(__dirname, `route_out_${s}.json`);
const seeds = [...Array(n).keys()].map(i => base + i);
Promise.all(seeds.map(s => new Promise(r => {
  const p = spawn(process.execPath, [path.join(__dirname, 'route.js'), s, process.argv[3] || '']); let o = '';
  p.stdout.on('data', d => o += d); p.stderr.on('data', d => o += d); p.on('close', () => { console.log(`[${s}] ` + o.trim().replace(/\n/g, ' | ')); r(); });
}))).then(() => {
  const res = seeds.filter(s => fs.existsSync(f(s))).map(s => { const d = JSON.parse(fs.readFileSync(f(s))); return { s, d, k: d.bad * 1e6 + 1e5 * d.vias.filter((v, i) => d.vias.some((w, j) => j < i && Math.hypot(v.x - w.x, v.y - w.y) < 0.555)).length + d.vias.filter(v => v.net !== 'GND').length * 10 + d.tracks.length }; }).sort((a, b) => a.k - b.k);
  fs.writeFileSync(path.join(__dirname, 'route_out.json'), JSON.stringify(res[0].d)); seeds.forEach(s => fs.rmSync(f(s), { force: true }));
  console.log('elegida semilla', res[0].s, 'sin rutar', res[0].d.bad);
});
