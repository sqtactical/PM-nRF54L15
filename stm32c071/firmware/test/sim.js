// SPDX-License-Identifier: MIT
// Simulador mínimo del STM32C071 para probar el binario real sin placa: Cortex-M0+, GPIO, USART1 con DMA,
// USB (periférico y PC), PWR y un nRF54 virtual por SWD. Falla ante accesos no válidos.
'use strict';
const HZ = 48e6, u32 = x => x >>> 0;
const RAM = 0x20000000, FLASH = 0x08000000, SYS = 0x1FFF0000;
const A = { TIM2: 0x40000000, CRS: 0x40006C00, PWR: 0x40007000, SYSCFG: 0x40010000, USART1: 0x40013800, DMA: 0x40020000,
  DMAMUX: 0x40020800, RCC: 0x40021000, FL: 0x40022000, USB: 0x40005C00, PMA: 0x40009800, GPIOA: 0x50000000, GPIOB: 0x50000400 };

// nRF54 virtual: DP + AHB-AP con memoria
class SwdTarget {
  constructor() { this.mem = new Map(); this.reset(); this.rises = 0; this.errors = []; }
  reset() { this.st = 'lost'; this.ones = 0; this.n = 0; this.drive = null; this.ctrl = 0; this.sel = 0; this.csw = 0; this.tar = 0; this.rdbuff = 0; }
  regRead(ap, a) {
    if (!ap) return a === 0 ? 0x6BA02477 : a === 4 ? u32(this.ctrl | (this.ctrl & 0x50000000) << 1) : a === 12 ? this.rdbuff : 0;
    const old = this.rdbuff;
    if (a === 0) this.rdbuff = this.csw; else if (a === 4) this.rdbuff = this.tar;
    else if (a === 12) { this.rdbuff = this.mem.get(this.tar) ?? 0xFFFFFFFF; this.inc(); }
    return old;
  }
  inc() { if ((this.csw >> 4 & 3) === 1) this.tar = u32(this.tar & ~0x3FF | (this.tar + 4) & 0x3FF); }
  regWrite(ap, a, v) {
    if (!ap) { if (a === 4) this.ctrl = v; else if (a === 8) this.sel = v; return; }
    if (a === 0) this.csw = v; else if (a === 4) this.tar = v; else if (a === 12) { this.mem.set(this.tar, v); this.inc(); }
  }
  // flanco de subida; bit = lo que pone el STM32, o null si no conduce
  clock(bit) {
    this.rises++;
    if (this.drive !== null && bit !== null) this.errors.push('contención en SWDIO');
    const b = bit === null ? 1 : bit;
    if (b && this.drive === null) this.ones++; else this.ones = 0;
    if (this.ones >= 50) { this.st = 'reset'; return; }
    switch (this.st) {
      case 'lost': return;
      case 'reset': if (!b) this.st = 'idle'; return;
      case 'idle': if (b) { this.st = 'req'; this.n = 1; this.rq = 1; } return;
      case 'req':
        this.rq |= b << this.n++;
        if (this.n === 8) {
          const r = this.rq, p = (r >> 1 ^ r >> 2 ^ r >> 3 ^ r >> 4 ^ r >> 5) & 1;
          if (p || (r >> 6 & 1) || !(r >> 7 & 1)) { this.st = 'lost'; return; }
          this.ap = r >> 1 & 1; this.rd = r >> 2 & 1; this.ad = (r >> 3 & 3) << 2; this.st = 'trn1';
        }
        return;
      case 'trn1': {
        const bits = [1, 0, 0];
        if (this.rd) { const v = this.regRead(this.ap, this.ad); let p = 0; for (let i = 0; i < 32; i++) { bits.push(v >>> i & 1); p ^= v >>> i & 1; } bits.push(p); }
        this.out = bits; this.drive = bits.shift(); this.st = 'out'; return;
      }
      case 'out':
        if (this.out.length) { this.drive = this.out.shift(); return; }
        this.drive = null; this.st = 'trn2'; if (!this.rd) this.wr = { v: 0, n: 0, p: 0 }; return;
      case 'trn2': this.st = this.rd ? 'idle' : 'wdata'; return;
      case 'wdata': {
        const w = this.wr;
        if (w.n < 32) { if (b) w.v |= 1 << w.n; w.p ^= b; w.n++; return; }
        if (w.p !== b) this.errors.push('paridad de escritura'); else this.regWrite(this.ap, this.ad, u32(w.v));
        this.st = 'idle'; return;
      }
    }
  }
}

class Sim {
  constructor(bin) {
    this.flash = new Uint8Array(65536).fill(0xFF); this.flash.set(bin); this.ram = new Uint8Array(24576);
    for (let i = 0; i < this.ram.length; i++) this.ram[i] = (i * 73 + 41) & 0xFF;    // RAM con basura al dar tensión
    this.r = new Uint32Array(16); this.vbus = 0; this.cycles = 0; this.swd = new SwdTarget();
    this.nrst = []; this.uartOut = []; this.uartIn = []; this.events = []; this.resetCore();
  }
  v32(m, o) { return u32(m[o] | m[o + 1] << 8 | m[o + 2] << 16 | m[o + 3] << 24); }
  resetCore() {
    this.regs = new Map([[A.FL, 0x40600], [A.RCC, 0x1540], [A.CRS + 4, 0x2022BB7F], [A.PWR + 8, 0x8000], [A.GPIOA, 0xEBFFFFFF], [A.GPIOB, 0xFFFFFFFF]]);
    this.ep = new Uint32Array(8); this.usb = { CNTR: 3, ISTR: 0, DADDR: 0, BCDR: 0 }; this.pma = new Uint32Array(512);
    this.odr = [0, 0]; this.nvic = 0; this.primask = 0; this.ipsr = 0; this.sysPend = 0; this.nextTick = Infinity; this.state = 'run';
    this.tx = { busyUntil: 0, dma: null }; this.rx = { n: 0, next: 0 }; this.N = this.Z = this.C = this.V = 0;
    this.swd.drive = null; this.lastClk = 1; this.edgeNrst(); this.r.fill(0);
    this.r[13] = this.v32(this.flash, 0); this.pc = this.v32(this.flash, 4) & ~1;
  }
  reg(a) { return this.regs.get(a) ?? 0; }

  // ---- memoria
  read(a, sz) {
    a = u32(a);
    if (a & (sz - 1)) throw Error(`lectura no alineada ${a.toString(16)} pc ${this.pc.toString(16)}`);
    let m, o;
    if (a >= RAM && a < RAM + 24576) { m = this.ram; o = a - RAM; } else if (a >= FLASH && a < FLASH + 65536) { m = this.flash; o = a - FLASH; }
    else if (a >= 0x1FFF7550 && a < 0x1FFF755C) return sz === 4 ? 0x44332211 : (a * 37 + 5) & 0xFF;
    else if (a === SYS) return 0x20001000; else if (a === SYS + 4) return SYS + 0x101;
    else return this.io(a, sz);
    return sz === 4 ? this.v32(m, o) : sz === 2 ? m[o] | m[o + 1] << 8 : m[o];
  }
  write(a, v, sz) {
    a = u32(a); v = u32(v);
    if (a & (sz - 1)) throw Error(`escritura no alineada ${a.toString(16)} pc ${this.pc.toString(16)}`);
    if (a >= RAM && a < RAM + 24576) { const o = a - RAM; for (let i = 0; i < sz; i++) this.ram[o + i] = v >>> 8 * i; return; }
    this.iow(a, v, sz);
  }
  known(a) { return Object.values(A).some(b => a >= b && a < b + 0x400) || (a >= 0xE000E000 && a < 0xE000F000); }
  io(a, sz) {
    if (!this.known(a)) throw Error(`lectura fuera del mapa ${a.toString(16)} pc ${this.pc.toString(16)}`);
    if (sz !== 4) throw Error(`periférico leído con ${sz} bytes: ${a.toString(16)}`);
    if (a >= A.PMA && a < A.PMA + 2048) return this.pma[a - A.PMA >> 2];
    if (a >= A.USB && a < A.USB + 0x60) {
      const o = a - A.USB;
      if (o < 0x20) return this.ep[o >> 2];
      return o === 0x40 ? this.usb.CNTR : o === 0x44 ? this.istr() : o === 0x4C ? this.usb.DADDR : o === 0x58 ? this.usb.BCDR : 0;
    }
    switch (a) {
      case A.RCC: { const c = this.reg(a); return u32(c | (c >> 22 & 1) << 23 | (c >> 8 & 1) << 10); }
      case A.GPIOA + 0x10: return this.idr(0);
      case A.GPIOB + 0x10: return this.idr(1);
      case A.TIM2 + 0x24: return u32(this.cycles / 48);
      case A.USART1 + 0x1C: return this.cycles >= this.tx.busyUntil && !this.tx.dma ? 0xC0 : 0;
      case A.DMA + 0x0C: return this.reg(a) - this.rx.n % (this.reg(a) || 1);
      case A.DMA + 0x20: return this.tx.dma ? this.tx.dma.left : 0;
      case 0xE000E010: return this.reg(a);
    }
    return this.reg(a);
  }
  iow(a, v, sz) {
    if (!this.known(a)) throw Error(`escritura fuera del mapa ${a.toString(16)} pc ${this.pc.toString(16)}`);
    if (sz !== 4) throw Error(`periférico escrito con ${sz} bytes: ${a.toString(16)}`);
    if (a >= A.PMA && a < A.PMA + 2048) { this.pma[a - A.PMA >> 2] = v; return; }
    if (a >= A.USB && a < A.USB + 0x60) {
      const o = a - A.USB;
      if (!(this.reg(A.RCC + 0x3C) >> 13 & 1)) throw Error('USB sin reloj');
      if (o < 0x20) { this.epWrite(o >> 2, v); return; }
      if (o === 0x40) { this.usb.CNTR = v; if (v & 1) { this.ep.fill(0); this.usb.ISTR = 0; } }
      else if (o === 0x44) this.usb.ISTR &= v; else if (o === 0x4C) this.usb.DADDR = v; else if (o === 0x58) this.usb.BCDR = v;
      return;
    }
    for (const [p, base] of [[0, A.GPIOA], [1, A.GPIOB]]) {
      if (a === base + 0x18) { this.setOdr(p, this.odr[p] & ~(v >>> 16) | v & 0xFFFF); return; }
      if (a === base + 0x28) { this.setOdr(p, this.odr[p] & ~v); return; }
      if (a === base + 0x14) { this.setOdr(p, v & 0xFFFF); return; }
      if (a === base) { this.regs.set(a, v); this.edgeNrst(); return; }
    }
    if (a === 0xE000E100) { this.nvic = u32(this.nvic | v); return; }
    if (a === 0xE000E180) { this.nvic = u32(this.nvic & ~v); return; }
    if (a === 0xE000E280) return;
    if (a === 0xE000ED04) { if (v >> 25 & 1) this.sysPend = 0; return; }
    if (a === 0xE000ED0C) { if (v >>> 16 === 0x5FA && v & 4) { this.events.push(['reset', this.cycles]); this.state = 'reset'; } return; }
    if (a === 0xE000E010) { this.regs.set(a, v); this.nextTick = v & 1 ? this.cycles + this.reg(0xE000E014) + 1 : Infinity; return; }
    this.regs.set(a, v);
    if (a === A.DMA + 0x1C) this.tx.dma = v & 1 ? { addr: this.reg(A.DMA + 0x28), left: this.reg(A.DMA + 0x20), at: this.cycles } : null;
    if (a === A.DMA + 0x20 && this.tx.dma) throw Error('CNDTR escrito con el canal activo');
    if (a === A.DMA + 0x08) this.rx.n = 0;
  }

  // ---- GPIO
  mode(p, n) { return this.reg(p ? A.GPIOB : A.GPIOA) >>> 2 * n & 3; }
  pin(p, n) { return this.mode(p, n) === 1 ? this.odr[p] >> n & 1 : null; }
  idr(p) {
    if (p) return (this.pin(1, 8) === 0 ? 0 : 0x100) | 0xC0;
    const io = this.pin(0, 2);
    return this.vbus | (io !== null ? io : this.swd.drive ?? 1) << 2 | (this.pin(0, 3) ?? 0) << 3;
  }
  edgeNrst() {
    const low = this.pin(1, 8) === 0, last = this.nrst.length ? this.nrst[this.nrst.length - 1][0] : false;
    if (low !== last) this.nrst.push([low, this.cycles]);
  }
  setOdr(p, v) {
    this.odr[p] = v;
    if (p) { this.edgeNrst(); return; }
    const c = this.pin(0, 3);
    if (c === null) return;
    if (c && !this.lastClk) { if (this.clkT) this.minPeriod = Math.min(this.minPeriod ?? 1e9, this.cycles - this.clkT); this.clkT = this.cycles; this.swd.clock(this.pin(0, 2)); }
    this.lastClk = c;
  }

  // ---- USART y DMA
  baud() { return HZ / (this.reg(A.USART1 + 0x0C) || 1); }
  uart() {
    const d = this.tx.dma, on = this.reg(A.USART1) & 1;
    if (d && d.left && on && this.cycles >= this.tx.busyUntil) {
      this.uartOut.push(this.read(d.addr++, 1)); d.left--; this.txBaud = this.baud(); this.tx.busyUntil = this.cycles + 10 * HZ / this.baud();
    }
    if (d && !d.left && this.cycles >= this.tx.busyUntil) this.tx.dma = null;
    if (this.uartIn.length && this.cycles >= this.rx.next) {
      const b = this.uartIn.shift(), size = this.reg(A.DMA + 0x0C);
      this.rx.next = Math.max(this.rx.next, this.cycles - 100) + 10 * HZ / this.rxBaud;
      if (on && this.reg(A.DMA + 0x08) & 1 && Math.abs(this.baud() / this.rxBaud - 1) < 0.03) { this.write(this.reg(A.DMA + 0x14) + this.rx.n % size, b, 1); this.rx.n++; }
    }
  }

  // ---- USB, lado del periférico
  epWrite(i, v) {
    const o = this.ep[i], T = 0x7070, W = 0x070F;
    this.ep[i] = u32((o & T ^ v & T) | v & W | o & 0x800 | o & v & 0x8080);
  }
  istr() {
    let s = this.usb.ISTR;
    for (let i = 0; i < 8; i++) if (this.ep[i] & 0x8080) { s |= 0x8000 | i | (this.ep[i] & 0x8000 ? 0x10 : 0); break; }
    return s;
  }
  bd(i, rx) { return i * 2 + (rx ? 1 : 0); }
  find(n) { for (let i = 0; i < 8; i++) if ((this.ep[i] & 15) === n && (this.ep[i] & 0x3030)) return i; return -1; }
  busReset() { this.ep.fill(0); this.usb.DADDR = 0; this.usb.ISTR |= 0x400; }
  stRx(i, s) { this.ep[i] = u32(this.ep[i] & ~0x3000 | s << 12); }
  stTx(i, s) { this.ep[i] = u32(this.ep[i] & ~0x30 | s << 4); }
  putRx(i, data) {
    const k = this.bd(i, 1), d = this.pma[k], a = d & 0xFFFC, cap = d >>> 31 ? ((d >>> 26 & 31) + 1) * 32 : (d >>> 26 & 31) * 2;
    if (data.length > cap) throw Error(`PMAOVR: ${data.length} bytes en un búfer de ${cap}`);
    if (a < 64) throw Error('búfer USB encima de la tabla');
    for (let j = 0; j < data.length; j++) { const w = a + j >> 2, s = 8 * (a + j & 3); this.pma[w] = this.pma[w] & ~(255 << s) | data[j] << s; }
    this.pma[k] = d & ~0x03FF0000 | data.length << 16;
  }
  tSetup(data) {
    if (!(this.usb.DADDR & 0x80) || !(this.ep[0] & 0x3000)) return 'none';
    this.putRx(0, data); this.stRx(0, 2); this.stTx(0, 2); this.ep[0] |= 0x4040 | 0x8800; return 'ack';
  }
  tOut(n, data, tog) {
    const i = this.find(n); if (i < 0) return 'none';
    const s = this.ep[i] >> 12 & 3; if (s === 1) return 'stall'; if (s !== 3 || this.ep[i] & 0x8000) return 'nak';
    if ((this.ep[i] >> 14 & 1) !== tog) throw Error(`toggle OUT ep${n}`);
    this.putRx(i, data); this.ep[i] ^= 0x4000; this.stRx(i, 2); this.ep[i] = u32(this.ep[i] & ~0x800 | 0x8000); return 'ack';
  }
  tIn(n, tog) {
    const i = this.find(n); if (i < 0) return 'none';
    const s = this.ep[i] >> 4 & 3; if (s === 1) return 'stall'; if (s !== 3 || this.ep[i] & 0x80) return 'nak';
    if ((this.ep[i] >> 6 & 1) !== tog) throw Error(`toggle IN ep${n}`);
    const d = this.pma[this.bd(i, 0)], a = d & 0xFFFC, len = d >>> 16 & 0x3FF, out = [];
    for (let j = 0; j < len; j++) out.push(this.pma[a + j >> 2] >>> 8 * (a + j & 3) & 255);
    this.ep[i] ^= 0x40; this.stTx(i, 2); this.ep[i] |= 0x80; return out;
  }

  // ---- CPU
  irq() {
    if (this.cycles >= this.nextTick) { this.nextTick += this.reg(0xE000E014) + 1; this.sysPend = 1; }
    if (this.primask || this.ipsr) return;
    const s = this.istr();
    if (this.nvic >> 8 & 1 && s & this.usb.CNTR & 0xFF80) this.exc(24);
    else if (this.sysPend && this.reg(0xE000E010) & 2) { this.sysPend = 0; this.exc(15); }
  }
  exc(n) {
    const r = this.r, al = r[13] & 4; let sp = u32(r[13] - 32 - al);
    const x = u32(this.N << 31 | this.Z << 30 | this.C << 29 | this.V << 28 | 1 << 24 | (al ? 512 : 0) | this.ipsr);
    [r[0], r[1], r[2], r[3], r[12], r[14], this.pc, x].forEach((v, i) => this.write(sp + 4 * i, v, 4));
    r[13] = sp; r[14] = 0xFFFFFFF9; this.ipsr = n; this.pc = this.v32(this.flash, 4 * n) & ~1; this.cycles += 15;
  }
  ret() {
    const r = this.r, sp = r[13], g = i => this.read(sp + 4 * i, 4);
    r[0] = g(0); r[1] = g(1); r[2] = g(2); r[3] = g(3); r[12] = g(4); r[14] = g(5); this.pc = g(6); const x = g(7);
    this.N = x >>> 31; this.Z = x >> 30 & 1; this.C = x >> 29 & 1; this.V = x >> 28 & 1; this.ipsr = x & 63; r[13] = sp + 32 + (x >> 9 & 1) * 4; this.cycles += 13;
  }
  bx(v) { if (v >= 0xFFFFFFF0) return this.ret(); if (!(v & 1)) throw Error('salto sin Thumb a ' + v.toString(16)); this.pc = u32(v & ~1); this.cycles++; }
  nz(v) { this.N = v >>> 31; this.Z = v === 0 ? 1 : 0; return v; }
  add(a, b, c) { const s = a + b + c, v = u32(s); this.C = s > 0xFFFFFFFF ? 1 : 0; this.V = (~(a ^ b) & (a ^ v)) >>> 31; return this.nz(v); }
  sub(a, b) { return this.add(a, u32(~b), 1); }
  cond(c) {
    const { N, Z, C, V } = this;
    const t = [Z, C, N, V, C && !Z, N === V, !Z && N === V, 1][c >> 1]; return c & 1 ? !t : !!t;
  }
  step() {
    const r = this.r, pc = this.pc;
    if (pc >= SYS && pc < SYS + 0x7000) { this.state = 'dfu'; return; }
    if (pc < FLASH || pc >= FLASH + 65536) throw Error('PC fuera de la flash: ' + pc.toString(16));
    const f = this.flash, o = pc - FLASH, op = f[o] | f[o + 1] << 8; this.pc = pc + 2; this.cycles++;
    const d = op & 7, n = op >> 3 & 7, m = op >> 6 & 7, i5 = op >> 6 & 31, d8 = op >> 8 & 7, i8 = op & 255;
    switch (op >> 11) {
      case 0: r[d] = this.nz(i5 ? (this.C = r[n] >>> 32 - i5 & 1, u32(r[n] << i5)) : r[n]); return;
      case 1: r[d] = this.nz(i5 ? (this.C = r[n] >>> i5 - 1 & 1, r[n] >>> i5) : (this.C = r[n] >>> 31, 0)); return;
      case 2: r[d] = this.nz(i5 ? (this.C = r[n] >>> i5 - 1 & 1, u32((r[n] | 0) >> i5)) : (this.C = r[n] >>> 31, u32((r[n] | 0) >> 31))); return;
      case 3: { const b = op >> 10 & 1 ? m : r[m]; r[d] = op >> 9 & 1 ? this.sub(r[n], b) : this.add(r[n], b, 0); return; }
      case 4: r[d8] = this.nz(i8); return;
      case 5: this.sub(r[d8], i8); return;
      case 6: r[d8] = this.add(r[d8], i8, 0); return;
      case 7: r[d8] = this.sub(r[d8], i8); return;
      case 8: if (!(op >> 10 & 1)) return this.alu(op >> 6 & 15, d, n); return this.hi(op);
      case 9: r[d8] = this.read((pc + 4 & ~3) + i8 * 4, 4); this.cycles++; return;
      case 10: case 11: {
        const a = r[n] + r[m]; this.cycles++;
        switch (op >> 9 & 7) {
          case 0: this.write(a, r[d], 4); return; case 1: this.write(a, r[d] & 0xFFFF, 2); return; case 2: this.write(a, r[d] & 255, 1); return;
          case 3: r[d] = this.read(a, 1) << 24 >> 24; return; case 4: r[d] = this.read(a, 4); return; case 5: r[d] = this.read(a, 2); return;
          case 6: r[d] = this.read(a, 1); return; case 7: r[d] = this.read(a, 2) << 16 >> 16; return;
        } return;
      }
      case 12: { const a = r[n] + i5 * 4; if (u32(a) < 0x50000000 || u32(a) >= 0x60000000) this.cycles++; this.write(a, r[d], 4); return; }
      case 13: { const a = r[n] + i5 * 4; if (u32(a) < 0x50000000 || u32(a) >= 0x60000000) this.cycles++; r[d] = this.read(a, 4); return; }
      case 14: this.cycles++; this.write(r[n] + i5, r[d] & 255, 1); return;
      case 15: this.cycles++; r[d] = this.read(r[n] + i5, 1); return;
      case 16: this.cycles++; this.write(r[n] + i5 * 2, r[d] & 0xFFFF, 2); return;
      case 17: this.cycles++; r[d] = this.read(r[n] + i5 * 2, 2); return;
      case 18: this.cycles++; this.write(r[13] + i8 * 4, r[d8], 4); return;
      case 19: this.cycles++; r[d8] = this.read(r[13] + i8 * 4, 4); return;
      case 20: r[d8] = (pc + 4 & ~3) + i8 * 4; return;
      case 21: r[d8] = r[13] + i8 * 4; return;
      case 22: case 23: return this.misc(op);
      case 24: { let a = r[d8]; for (let i = 0; i < 8; i++) if (op >> i & 1) { this.write(a, r[i], 4); a += 4; this.cycles++; } r[d8] = a; return; }
      case 25: { let a = r[d8]; for (let i = 0; i < 8; i++) if (op >> i & 1) { r[i] = this.read(a, 4); a += 4; this.cycles++; } if (!(op >> d8 & 1)) r[d8] = a; return; }
      case 26: case 27: {
        const c = op >> 8 & 15; if (c >= 14) throw Error('instrucción no válida ' + op.toString(16) + ' en ' + pc.toString(16));
        if (this.cond(c)) { this.pc = pc + 4 + (i8 << 24 >> 23); this.cycles++; } return;
      }
      case 28: this.pc = pc + 4 + ((op & 0x7FF) << 21 >> 20); this.cycles++; return;
      case 30: {
        const o2 = f[o + 2] | f[o + 3] << 8; this.pc = pc + 4; this.cycles += 2;
        if ((o2 & 0xD000) === 0xD000) {
          const s = op >> 10 & 1, i1 = 1 ^ (o2 >> 13 & 1) ^ s, i2 = 1 ^ (o2 >> 11 & 1) ^ s;
          const off = (s ? -(1 << 24) : 0) + (i1 << 23 | i2 << 22 | (op & 0x3FF) << 12 | (o2 & 0x7FF) << 1);
          r[14] = pc + 4 | 1; this.pc = pc + 4 + off; return;
        }
        if ((op & 0xFFF0) === 0xF3B0) return;                                   // DSB, DMB, ISB
        const sy = o2 & 255;
        if ((op & 0xFFF0) === 0xF380) { if (sy === 16) this.primask = r[op & 15] & 1; else if (sy === 8) r[13] = r[op & 15]; else throw Error('MSR ' + sy); return; }
        if (op === 0xF3EF) { r[o2 >> 8 & 15] = sy === 16 ? this.primask : sy === 5 ? this.ipsr : sy === 8 ? r[13] : (() => { throw Error('MRS ' + sy); })(); return; }
      }
    }
    throw Error('instrucción no válida ' + op.toString(16) + ' en ' + pc.toString(16));
  }
  alu(k, d, m) {
    const r = this.r, a = r[d], b = r[m], s = b & 255;
    switch (k) {
      case 0: r[d] = this.nz(u32(a & b)); return; case 1: r[d] = this.nz(u32(a ^ b)); return;
      case 2: if (s) { this.C = s <= 32 ? a >>> 32 - s & 1 : 0; if (s === 32) this.C = a & 1; } r[d] = this.nz(s < 32 ? u32(a << s) : 0); return;
      case 3: if (s) this.C = s < 32 ? a >>> s - 1 & 1 : s === 32 ? a >>> 31 : 0; r[d] = this.nz(s < 32 ? a >>> s : 0); return;
      case 4: { const q = Math.min(s, 32); if (q) this.C = q < 32 ? a >>> q - 1 & 1 : a >>> 31; r[d] = this.nz(u32((a | 0) >> Math.min(q, 31))); return; }
      case 5: r[d] = this.add(a, b, this.C); return; case 6: r[d] = this.add(a, u32(~b), this.C); return;
      case 7: { const q = s & 31; if (s) { const v = q ? u32(a >>> q | a << 32 - q) : a; this.C = v >>> 31; r[d] = v; } this.nz(r[d]); return; }
      case 8: this.nz(u32(a & b)); return; case 9: r[d] = this.sub(0, b); return; case 10: this.sub(a, b); return; case 11: this.add(a, b, 0); return;
      case 12: r[d] = this.nz(u32(a | b)); return; case 13: r[d] = this.nz(u32(Math.imul(a, b))); return;
      case 14: r[d] = this.nz(u32(a & ~b)); return; case 15: r[d] = this.nz(u32(~b)); return;
    }
  }
  hi(op) {
    const r = this.r, m = op >> 3 & 15, d = op & 7 | op >> 4 & 8, k = op >> 8 & 3, b = m === 15 ? this.pc + 2 : r[m];
    if (k === 3) { const link = op >> 7 & 1; if (link) r[14] = this.pc | 1; return this.bx(b); }
    if (k === 1) { this.sub(d === 15 ? this.pc + 2 : r[d], b); return; }
    const v = k === 0 ? u32((d === 15 ? this.pc + 2 : r[d]) + b) : b;
    if (d === 15) { this.pc = u32(v & ~1); this.cycles++; } else r[d] = d === 13 ? v & ~3 : v;
  }
  misc(op) {
    const r = this.r, d = op & 7, m = op >> 3 & 7;
    if ((op & 0xFF00) === 0xB000) { const i = (op & 127) * 4; r[13] = op >> 7 & 1 ? r[13] - i : r[13] + i; return; }
    if ((op & 0xFF00) === 0xB200) { const v = r[m]; r[d] = [v << 16 >> 16, v << 24 >> 24, v & 0xFFFF, v & 255][op >> 6 & 3]; return; }
    if ((op & 0xFE00) === 0xB400) {
      const l = []; for (let i = 0; i < 8; i++) if (op >> i & 1) l.push(i); if (op >> 8 & 1) l.push(14);
      let a = r[13] - 4 * l.length; r[13] = a; for (const i of l) { this.write(a, r[i], 4); a += 4; this.cycles++; }
      this.minSp = Math.min(this.minSp ?? 1e12, r[13]); return;
    }
    if ((op & 0xFE00) === 0xBC00) {
      let a = r[13]; for (let i = 0; i < 8; i++) if (op >> i & 1) { r[i] = this.read(a, 4); a += 4; this.cycles++; }
      if (op >> 8 & 1) { const v = this.read(a, 4); r[13] = a + 4; return this.bx(v); } r[13] = a; return;
    }
    if ((op & 0xFF00) === 0xBA00) {
      const v = r[m]; const k = op >> 6 & 3;
      r[d] = k === 0 ? v << 24 | (v & 0xFF00) << 8 | v >>> 8 & 0xFF00 | v >>> 24 : k === 1 ? (v & 0xFF00FF) << 8 | v >>> 8 & 0xFF00FF : (v << 8 | v >>> 8 & 255) << 16 >> 16; return;
    }
    if ((op & 0xFFEF) === 0xB662) { this.primask = op >> 4 & 1; return; }
    if (op === 0xBF00) return;
    if (op === 0xBF30) { this.state = 'wfi'; return; }
    if ((op & 0xFF00) === 0xBE00) throw Error('BKPT en ' + this.pc.toString(16));
    throw Error('instrucción no válida ' + op.toString(16));
  }

  // ---- ejecución
  run(ms, until) {
    const end = this.cycles + ms * HZ / 1000; let k = 0;
    while (this.cycles < end) {
      if (this.state !== 'run') return this.state;
      this.irq(); this.step();
      if ((++k & 15) === 0) { this.uart(); if (until && until()) return true; }
    }
    return until ? false : 'run';
  }
  get ms() { return this.cycles / HZ * 1000; }
}

// El PC: transferencias USB con reintentos ante NAK
class Host {
  constructor(sim) { this.s = sim; this.tog = {}; }
  wait(f, what, ms = 200) {
    const end = this.s.ms + ms;
    for (;;) {
      const x = f(); if (x !== 'nak') return x;
      if (this.s.ms > end) throw Error('sin respuesta: ' + what);
      const st = this.s.run(0.02); if (st !== 'run') throw Error(`el micro ha pasado a ${st} en ${what}`);
    }
  }
  control(type, req, value, index, data, len = 0) {
    const L = data ? data.length : len, w = x => [x & 255, x >> 8], s = this.s, at = `control ${type.toString(16)}/${req}/${value.toString(16)}`;
    if (s.tSetup([type, req, ...w(value), ...w(index), ...w(L)]) !== 'ack') throw Error('SETUP sin respuesta');
    s.run(0.05); let t = 1, out = [];
    if (type & 0x80) {
      while (out.length < L) { const p = this.wait(() => s.tIn(0, t), at); if (p === 'stall') return 'stall'; t ^= 1; out.push(...p); if (p.length < 64) break; }
      const r = this.wait(() => s.tOut(0, [], 1), at + ' estado'); if (r === 'stall') return 'stall'; s.run(0.05); return out;
    }
    for (let i = 0; i < L; i += 64) { const r = this.wait(() => s.tOut(0, data.slice(i, i + 64), t), at); if (r === 'stall') return 'stall'; t ^= 1; }
    const r = this.wait(() => s.tIn(0, 1), at + ' estado'); s.run(0.05); return r === 'stall' ? r : out;
  }
  out(ep, data) { const k = 'o' + ep; const r = this.wait(() => this.s.tOut(ep, data, this.tog[k] ?? 0), 'OUT ' + ep, 1000); this.tog[k] = (this.tog[k] ?? 0) ^ 1; return r; }
  tryIn(ep) { const k = 'i' + ep, r = this.s.tIn(ep, this.tog[k] ?? 0); if (Array.isArray(r)) this.tog[k] = (this.tog[k] ?? 0) ^ 1; return r; }
  in(ep, ms = 1000) { return this.wait(() => this.tryIn(ep), 'IN ' + ep, ms); }
  enumerate() {
    const s = this.s; this.tog = {}; s.busReset(); s.run(1);
    const d8 = this.control(0x80, 6, 0x100, 0, null, 64); s.busReset(); s.run(1);
    this.control(0, 5, 7, 0); s.run(1); if (s.usb.DADDR !== 0x87) throw Error('dirección no asignada');
    const dev = this.control(0x80, 6, 0x100, 0, null, 18), cfg = this.control(0x80, 6, 0x200, 0, null, 255);
    const str = i => String.fromCharCode(...this.control(0x80, 6, 0x300 | i, 0x409, null, 255).slice(2).filter((_, k) => !(k & 1)));
    const info = { d8, dev, cfg, vendor: str(dev[14]), product: str(dev[15]), serial: str(dev[16]), str };
    this.control(0, 9, 1, 0); s.run(1); return info;
  }
  line(baud, dtr) { this.control(0x21, 0x20, 0, 0, [baud & 255, baud >> 8 & 255, baud >> 16 & 255, baud >>> 24, 0, 0, 8]); this.dtr(dtr); }
  dtr(on) { this.control(0x21, 0x22, on ? 3 : 0, 0); }
  dap(...b) { this.out(3, b); return this.in(3); }
}
module.exports = { Sim, Host, A, HZ };
