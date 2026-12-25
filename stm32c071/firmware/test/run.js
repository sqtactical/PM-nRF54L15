// SPDX-License-Identifier: MIT
// node test/run.js [firmware.bin]   Prueba el binario en el simulador (Node 18 o posterior, sin dependencias).
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert');
const { Sim, Host, A } = require('./sim');
const file = process.argv[2] || path.join(__dirname, '../release/pm-nrf54l15-usb-stm32c071.bin');
const bin = fs.readFileSync(file);
const le32 = v => [v & 255, v >>> 8 & 255, v >>> 16 & 255, v >>> 24], rd32 = (b, i) => (b[i] | b[i + 1] << 8 | b[i + 2] << 16 | b[i + 3] << 24) >>> 0;
const start = () => { const s = new Sim(bin); s.vbus = 1; assert.equal(s.run(15), 'run'); const h = new Host(s); return { s, h, info: h.enumerate() }; };
const hiZ = s => assert(s.mode(0, 2) !== 1 && s.mode(0, 3) !== 1, 'SWD sigue conducido');
const swdOn = h => {
  assert.deepEqual(h.dap(0x02, 1), [0x02, 1]);
  assert.deepEqual(h.dap(0x11, ...le32(4000000)), [0x11, 0]);
  h.dap(0x04, 0, 80, 0, 0, 0); h.dap(0x13, 0);
  h.dap(0x12, 51, 255, 255, 255, 255, 255, 255, 255); h.dap(0x12, 16, 0x9E, 0xE7);
  h.dap(0x12, 51, 255, 255, 255, 255, 255, 255, 255); h.dap(0x12, 8, 0);
  const r = h.dap(0x05, 0, 1, 0x02); assert.deepEqual(r.slice(0, 3), [0x05, 1, 1]); return rd32(r, 3);
};
const memOn = h => {
  assert.deepEqual(h.dap(0x05, 0, 1, 0x04, ...le32(0x50000000)).slice(0, 3), [5, 1, 1]);
  assert.deepEqual(h.dap(0x05, 0, 1, 0x01, ...le32(0x23000012)).slice(0, 3), [5, 1, 1]);
};
const block = (h, addr, words) => {
  for (let i = 0; i < words.length; i += 14) {
    const w = words.slice(i, i + 14); h.dap(0x05, 0, 1, 0x05, ...le32(addr + 4 * i));
    assert.deepEqual(h.dap(0x06, 0, w.length, 0, 0x0D, ...w.flatMap(le32)), [6, w.length, 0, 1]);
  }
  const back = [];
  for (let i = 0; i < words.length; i += 15) {
    const n = Math.min(15, words.length - i); h.dap(0x05, 0, 1, 0x05, ...le32(addr + 4 * i));
    const r = h.dap(0x06, 0, n, 0, 0x0F); assert.deepEqual(r.slice(0, 4), [6, n, 0, 1]); for (let k = 0; k < n; k++) back.push(rd32(r, 4 + 4 * k));
  }
  return back;
};

const tests = {
  'sin USB se apaga y despierta al conectarlo'() {
    const s = new Sim(bin); assert.equal(s.run(30), 'wfi'); assert(s.ms < 15);
    assert.equal(s.reg(A.PWR) & 7, 4); assert(s.reg(0xE000ED10) & 4); assert(s.reg(A.PWR + 8) & 1, 'EWUP1');
    assert.equal(s.reg(A.PWR + 0x0C) & 1, 0); assert(s.reg(A.PWR + 0x28) >> 6 & 1, 'pull-up en PB6'); assert.equal(s.nvic, 0); hiZ(s);
    assert(!s.nrst.some(x => x[0]), 'no toca el reset del nRF');
    s.vbus = 1; s.resetCore(); assert.equal(s.run(15), 'run'); assert(s.usb.BCDR & 0x8000, 'D+ activo');
    return `apagado a los ${s.events.length ? '?' : '<15'} ms`;
  },
  'un parpadeo del USB no lo apaga; quitarlo sí'() {
    const { s, h } = start(); s.vbus = 0; assert.equal(s.run(30), 'run'); s.vbus = 1; assert.equal(s.run(80), 'run');
    swdOn(h); const t = s.ms; s.vbus = 0; assert.equal(s.run(200), 'wfi'); assert.equal(s.usb.BCDR, 0); return `tarda ${(s.ms - t).toFixed(0)} ms`;
  },
  'el PC reconoce los dos dispositivos'() {
    const { h, info } = start(), { dev, cfg } = info;
    assert.equal(dev.length, 18); assert.equal(dev[2] | dev[3] << 8, 0x210); assert.equal(cfg.length, cfg[2] | cfg[3] << 8); assert.equal(cfg[4], 3);
    let n = 0, itf = [], eps = []; while (n < cfg.length) { assert(cfg[n] > 1); if (cfg[n + 1] === 4) itf.push([...cfg.slice(n, n + 9)]); if (cfg[n + 1] === 5) eps.push(cfg[n + 2]); n += cfg[n]; }
    assert.equal(n, cfg.length); assert.deepEqual(eps, [0x81, 0x02, 0x82, 0x03, 0x83]);
    assert.equal(itf[2][5], 0xFF); assert(info.product.includes('CMSIS-DAP')); assert(info.str(itf[2][8]).includes('CMSIS-DAP v2')); assert.match(info.serial, /^[0-9A-F]{24}$/);
    const bos = h.control(0x80, 6, 0xF00, 0, null, 255); assert.equal(bos.length, bos[2] | bos[3] << 8);
    const cap = bos.slice(5), len = cap[24] | cap[25] << 8, ms = h.control(0xC0, cap[26], 0, 7, null, len);
    assert.equal(ms.length, len); assert.equal(ms[8] | ms[9] << 8, len);
    const txt = Buffer.from(ms).toString('latin1').replace(/\0/g, ''); assert(txt.includes('WINUSB') && txt.includes('DeviceInterfaceGUIDs') && txt.includes('{CDB3B5AD-293B-4663-AA36-1AAE46463776}'));
    assert.equal(h.control(0x80, 6, 0x600, 0, null, 10), 'stall'); assert.equal(h.control(0x80, 6, 0x100, 0, null, 18).length, 18);
    return `${info.product}, serie ${info.serial}`;
  },
  'consola a 115200 en los dos sentidos'() {
    const { s, h } = start(); h.line(115200, 1); s.run(1); assert(Math.abs(s.baud() / 115200 - 1) < 0.002);
    const msg = Array.from({ length: 700 }, (_, i) => i * 7 & 255); for (let i = 0; i < msg.length; i += 64) h.out(2, msg.slice(i, i + 64));
    s.run(70); assert.deepEqual(s.uartOut, msg);
    const src = Array.from({ length: 3000 }, (_, i) => i * 13 & 255), got = []; s.rxBaud = 115200; s.rx.next = s.cycles; s.uartIn = src.slice();
    const end = s.ms + 290; while (s.ms < end && got.length < src.length) { const p = h.tryIn(2); if (Array.isArray(p)) got.push(...p); else s.run(0.2); }
    assert.deepEqual(got, src); return '700 bytes de ida y 3000 de vuelta';
  },
  'consola a 921600 mientras programa por SWD'() {
    const { s, h } = start(); h.line(921600, 1); assert.equal(swdOn(h), 0x6BA02477); memOn(h);
    const src = Array.from({ length: 6000 }, (_, i) => i * 31 & 255), got = [], words = Array.from({ length: 256 }, (_, i) => Math.imul(i + 1, 0x9E3779B1) >>> 0);
    s.rxBaud = 921600; s.rx.next = s.cycles; s.uartIn = src.slice();
    const run = s.run.bind(s); s.run = (...a) => { const p = h.tryIn(2); if (Array.isArray(p)) got.push(...p); return run(...a); };
    let rounds = 0; while (s.uartIn.length) { assert.deepEqual(block(h, 0x20000000, words), words); rounds++; } s.run(2); for (let i = 0; i < 40; i++) s.run(0.2);
    assert.deepEqual(got, src); assert.deepEqual(s.swd.errors, []); return `6000 bytes sin pérdidas y ${rounds} KB escritos y leídos`;
  },
  'cambia de velocidad y formato sin cortar datos'() {
    const { s, h } = start(); h.line(9600, 1); s.run(1); h.out(2, [1, 2, 3, 4, 5]); s.run(1); h.line(230400, 1);
    s.run(8); assert.deepEqual(s.uartOut, [1, 2, 3, 4, 5]); assert(Math.abs(s.txBaud / 9600 - 1) < 0.01); assert(Math.abs(s.baud() / 230400 - 1) < 0.01);
    h.control(0x21, 0x20, 0, 0, [0, 0xC2, 1, 0, 2, 2, 8]); s.run(1); const c = s.reg(A.USART1); assert(c >> 10 & 1 && !(c >> 9 & 1) && c >> 12 & 1, '8E'); assert.equal(s.reg(A.USART1 + 4) >> 12 & 3, 2);
    h.line(0, 1); s.run(1); h.line(12000000, 1); s.run(1); assert.equal(s.reg(A.USART1 + 0x0C), 16);
  },
  'abrir y cerrar la consola no reinicia el nRF'() {
    const { s, h } = start(); h.line(115200, 0); h.dtr(1); s.run(20); h.dtr(0); s.run(200); assert(!s.nrst.some(x => x[0]));
  },
  'cerrar a 1200 baudios: doble reset del nRF'() {
    const { s, h } = start(); h.line(1200, 1); s.run(5); assert(!s.nrst.some(x => x[0])); h.dtr(0); s.run(400);
    const e = s.nrst.filter((x, i) => i || x[0]).map(x => x[1] / 48000); assert.equal(e.length, 4);
    const [a, b, c, d] = e; assert(b - a >= 19 && d - c >= 19); assert(c - b > 100 && c - b < 400); h.line(115200, 1); s.run(1); assert(Math.abs(s.baud() / 115200 - 1) < 0.01);
    return `pulsos de ${(b - a).toFixed(0)} ms separados ${(c - b).toFixed(0)} ms`;
  },
  'cerrar a 1234 baudios: el STM32 pasa a su DFU'() {
    const { s, h } = start(); h.line(1234, 1); s.run(5); assert.equal(s.tSetup([0x21, 0x22, 0, 0, 0, 0, 0, 0]), 'ack');
    let st, ok; for (let i = 0; i < 100 && (st = s.run(1)) === 'run'; i++) if (!ok) ok = Array.isArray(s.tIn(0, 1));
    assert(ok, 'el PC no recibe la confirmación'); assert.equal(st, 'reset'); assert.equal(s.usb.BCDR & 0x8000, 0, 'debía soltar el USB');
    s.resetCore(); assert.equal(s.run(5), 'dfu'); assert.equal(s.r[13], 0x20001000); assert.equal(s.reg(A.SYSCFG) & 3, 1);
    s.resetCore(); assert.equal(s.run(15), 'run'); return 'y el siguiente reset arranca normal';
  },
  'programador: identifica el nRF y escribe memoria'() {
    const { s, h } = start(); hiZ(s);
    assert.deepEqual(h.dap(0x00, 0xF0), [0, 1, 0x31]); assert.deepEqual(h.dap(0x00, 0xFF), [0, 2, 64, 0]); assert.deepEqual(h.dap(0x00, 0xFE), [0, 1, 4]);
    assert.equal(swdOn(h), 0x6BA02477); memOn(h); s.minPeriod = undefined; s.clkT = 0;
    const words = Array.from({ length: 512 }, (_, i) => Math.imul(i + 3, 0x01000193) >>> 0), t = s.ms; for (const k of [0, 256]) assert.deepEqual(block(h, 0x20000400 + 4 * k, words.slice(k, k + 256)), words.slice(k, k + 256));   // el AP no pasa solo de 1 KB
    const kb = 4 / ((s.ms - t) / 1000), mhz = 48 / s.minPeriod; assert.deepEqual(s.swd.errors, []); assert.equal(s.swd.mem.get(0x20000404), words[1]);
    h.dap(0x03); hiZ(s); return `SWCLK de hasta ${mhz.toFixed(1)} MHz, unos ${kb.toFixed(0)} KB/s simulados`;
  },
  'respuesta de 64 bytes sin paquete vacío detrás'() {
    const { s, h } = start(); swdOn(h); memOn(h); h.dap(0x05, 0, 1, 0x05, ...le32(0x20000000));
    const r = h.dap(0x06, 0, 15, 0, 0x0F); assert.equal(r.length, 64); s.run(5); assert.equal(h.tryIn(3), 'nak');
  },
  'cola de órdenes, abortos y órdenes mal formadas'() {
    const { s, h } = start(); swdOn(h);
    for (let i = 0; i < 4; i++) h.out(3, [0x00, [0xF0, 0xFE, 0xFF, 0xF0][i]]); const q = [0, 1, 2, 3].map(() => h.in(3)); assert.deepEqual(q.map(x => x[2]), [0x31, 4, 64, 0x31]);
    assert.deepEqual(h.dap(0x7F, 2, 0x00, 0xF0, 0x00, 0xFE), [0x7F, 2, 0, 1, 0x31, 0, 1, 4]); assert.equal(h.dap(0x7E, 1, 0x00, 0xFE)[0], 0x7F);
    h.out(3, [0x07]); s.run(2); assert.equal(h.tryIn(3), 'nak');
    assert.deepEqual(h.dap(0x06, 0, 255, 255, 0x02), [0xFF]); assert.deepEqual(h.dap(0x7F, 1, 0x06, 0, 255, 255, 0x02).slice(-1), [0xFF]);
    for (const b of [[0x1D, 255, ...Array(62).fill(0x80)], [0x05, 0, 255, ...Array(61).fill(0x02)], [0x12, 0, ...Array(62).fill(255)], [0x7F, 255, ...Array(62).fill(0)]]) assert(h.dap(...b).length <= 64);
    assert.deepEqual(h.dap(0x99), [0xFF]); assert.equal(swdOn(h), 0x6BA02477);
  },
  'órdenes al azar: no se cuelga ni se sale de memoria'() {
    const { s, h } = start(); let x = 12345; const rnd = n => (x = Math.imul(x, 1103515245) + 12345 >>> 0, (x >>> 8) % n), cmds = [0, 1, 2, 3, 5, 6, 8, 0x10, 0x11, 0x12, 0x13, 0x14, 0x15, 0x16, 0x17, 0x1D, 0x7F, 0x7E, 0x80, 0xFF];
    let n = 0; while (s.ms < 2500 && n < 250) {
      const b = Array.from({ length: 1 + rnd(64) }, () => rnd(256)); b[0] = cmds[rnd(cmds.length)];
      if (b[0] === 0x10) b[5] = b[6] = 0; if (b[0] === 0x11) { b[1] = 0; b[2] = 0; b[3] = 16; } if (b[0] === 0x7F || b[0] === 0x7E) b[2] = 0; h.out(3, b); h.in(3, 5000); n++;
    }
    h.dap(0x03); assert.equal(swdOn(h), 0x6BA02477); assert(s.nrst.length < 1000); return `${n} órdenes`;
  },
  'el nRF en reset por orden del programador'() {
    const { s, h } = start(); swdOn(h); const r = h.dap(0x10, 0, 0x80, ...le32(0)); assert.equal(r[1] & 0x80, 0); s.run(1); assert.equal(s.pin(1, 8), 0);
    const r2 = h.dap(0x10, 0x80, 0x80, ...le32(1000)); assert(r2[1] & 0x80); assert.equal(s.pin(1, 8), 1);
    h.dap(0x10, 0, 0x80, ...le32(0)); s.busReset(); s.run(5); assert.equal(s.pin(1, 8), 1, 'reset retenido al irse el PC'); hiZ(s); h.enumerate(); assert.equal(swdOn(h), 0x6BA02477);
  },
};

let bad = 0;
const only = process.argv[3];
for (const [name, f] of Object.entries(tests)) {
  if (only && !name.includes(only)) continue;
  try { const r = f(); console.log('  bien   ' + name + (r ? ': ' + r : '')); } catch (e) { bad++; console.log('  FALLO  ' + name + ': ' + (process.env.DEBUG ? e.stack : e.message.split('\n').slice(0, 12).join('\n'))); }
}
console.log(bad ? `${bad} fallos` : 'todo bien'); process.exit(bad ? 1 : 0);
