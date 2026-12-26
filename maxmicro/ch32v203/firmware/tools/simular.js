// Emulador minimo RV32IMC + RCC/USBD/SysTick del CH32V203 para probar el arranque y el USB.
// node simular.js fw.bin hse|nohse|tarde
const fs=require('fs'); const [,,bin,modo]=process.argv;
const flash=Buffer.alloc(32768,0xff); fs.readFileSync(bin).copy(flash);
const ram=Buffer.alloc(10240,0xAA); const mm=new Map(); const log=[]; const x=new Int32Array(32);
let pc=0,csr={},n=0,cyc=0,inIrq=false,irqs={12:0,36:0,58:0},enIrq=new Set(),stuck=0,maxStack=0x20002800;
const R='0x40021000'*1, U=0x40005C00, P=0x40006000, ST=0xE000F000, PF=0xE000E000;
const hx=v=>'0x'+(v>>>0).toString(16); const pma=new Uint16Array(512); const ep=new Uint16Array(8);
let istr0=0; Object.defineProperty(globalThis,'istr',{get(){let v=istr0&~0x801f;for(let e=0;e<8;e++)if(ep[e]&0x8080){v|=0x8000|e|((ep[e]&0x8000)?16:0);break;}return v;},set(v){istr0=v&~0x801f;}});
let ctlr=0x83,cfgr=0,cntr=3,daddr=0,btable=0,hseT=-1,st={ctlr:0,sr:0,cnt:0,cmp:0},gie=false,mem1=[];
const hseOK=()=>modo==='hse'?cyc-hseT>200:modo==='tarde'?cyc-hseT>24000:false; // 'tarde' = 3 ms a 8 MHz
let hz=8e6;
function rccR(o){ if(o===0){ let v=ctlr|2; if((ctlr&0x10000)&&hseOK())v|=0x20000; if(ctlr&0x1000000)v|=0x2000000; return v; }
  if(o===4) return (cfgr&~0xc)|((cfgr&3)<<2); return mm.get(R+o)||0; }
function rccW(o,v){ if(o===0){ if((v^ctlr)&0x40000&&(ctlr&0x10000)) log.push('ERROR: HSEBYP cambia con HSEON activo'); if((v&0x10000)&&!(ctlr&0x10000)){hseT=cyc;log.push('HSEON con HSEBYP='+((v>>18)&1));} if((v&0x1000000)&&!(ctlr&0x1000000)){ log.push('PLLON cfgr='+hx(cfgr)); } ctlr=v&~0x2020002; return; }
  if(o===4){ if((v&3)===2&&(cfgr&3)!==2){ const src=v&0x10000; if(src&&!hseOK())log.push('ERROR: PLL con HSE parado'); const m=((v>>18)&15); const mul=m===15?18:m+2; const pre=(mm.get(R+0x2800)||0)&16; hz=(src?8e6:(pre?8e6:4e6))*mul; log.push(`SYSCLK=PLL desde ${src?'HSE (Y1)':'HSI interno'} x${mul} = ${hz/1e6} MHz, APB1 div ${(v>>8)&7}`);} cfgr=v; return; } mm.set(R+o,v); }
const tog=(e,v)=>{ let c=ep[e]; let r=(v&0x070f); r|=(c&0x8080)&v; r|=(c&0x0800); r|=((c^v)&0x7070); ep[e]=r; };
function rd(a,s){ a>>>=0; if(a<0x8000||(a>=0x08000000&&a<0x08008000)){a&=0x7fff;return s===1?flash[a]:s===2?flash.readUInt16LE(a):flash.readInt32LE(a);}
  if(a>=0x20000000&&a<0x20002800){a-=0x20000000;return s===1?ram[a]:s===2?ram.readUInt16LE(a):ram.readInt32LE(a);}
  if(a>=R&&a<R+0x400) return rccR(a-R); if(a>=U&&a<U+0x20) return ep[(a-U)>>2]; if(a===U+0x40)return cntr; if(a===U+0x44)return istr; if(a===U+0x48)return 0; if(a===U+0x4c)return daddr; if(a===U+0x50)return btable;
  if(a>=P&&a<P+0x800){ const w=(a&2)?0:pma[(a-P)>>2]; return s===1?(w>>((a&1)*8))&255:w; } if(a===ST)return st.ctlr; if(a===ST+4)return st.sr;
  if(a>=0x1FFFF7E8&&a<=0x1FFFF7F0) return 0x12345678; if(a>=0x40000000&&a<0x40030000||a>=PF&&a<PF+0x2000){ if(a===0x40020000+0x08+20*5+4) return mm.has(a)?mm.get(a):0; const b=mm.get(a&~3)||0; return s===4?b:s===2?(b>>>((a&2)*8))&0xffff:(b>>>((a&3)*8))&255; }
  throw Error('lectura invalida '+hx(a)); }
function wr(a,v,s){ a>>>=0; if(a>=0x20000000&&a<0x20002800){a-=0x20000000; if(s===1)ram[a]=v&255; else if(s===2)ram.writeUInt16LE(v&0xffff,a); else ram.writeInt32LE(v|0,a); return;}
  if(a>=R&&a<R+0x400) return rccW(a-R,v>>>0); if(a>=U&&a<U+0x20) return tog((a-U)>>2,v&0xffff); if(a===U+0x40){cntr=v&0xffff;return;} if(a===U+0x44){istr&=v;return;} if(a===U+0x4c){daddr=v&255;return;} if(a===U+0x50){btable=v&0xfff8;return;}
  if(a>=P&&a<P+0x800){pma[(a-P)>>2]=v&0xffff;return;} if(a===ST){st.ctlr=v;return;} if(a===ST+4){st.sr=v;return;} if(a===ST+8||a===ST+12){st.cnt=0;return;} if(a===ST+16){st.cmp=v>>>0;return;} if(a===ST+20)return;
  if(a>=PF+0x100&&a<PF+0x120){for(let i=0;i<32;i++)if(v>>>i&1)enIrq.add((a-PF-0x100)*8+i);return;}
  if(a>=0x40000000&&a<0x40030000||a>=PF&&a<PF+0x2000){ if(s===4)mm.set(a,v>>>0); else { const w=a&~3,sh=(a&3)*8,m=(s===2?0xffff:255)<<sh; mm.set(w,(((mm.get(w)||0)&~m)|((v<<sh)&m))>>>0);} return; }
  throw Error('escritura invalida '+hx(a)); }
const sx=(v,b)=>(v<<(32-b))>>(32-b);
function step(){ const i0=rd(pc,2); let nx; if((i0&3)!==3){ nx=pc+2; comp(i0,nx); } else { const i=(rd(pc+2,2)<<16)|i0; nx=pc+4; full(i,nx); } x[0]=0; n++; cyc+=1; if(x[2]>>>0<maxStack&&x[2]>>>0>=0x20000000)maxStack=x[2]>>>0; }
function alu(f,a,b){ switch(f){case 0:return a+b|0;case 1:return a<<(b&31);case 2:return a<b?1:0;case 3:return (a>>>0)<(b>>>0)?1:0;case 4:return a^b;case 5:return a>>>(b&31)|0;case 6:return a|b;case 7:return a&b;} }
function br(f,a,b){ return [a===b,a!==b,0,0,a<b,a>=b,(a>>>0)<(b>>>0),(a>>>0)>=(b>>>0)][f]; }
function full(i,nx){ const op=i&127,rdn=i>>>7&31,f=i>>>12&7,r1=x[i>>>15&31],r2=x[i>>>20&31],im=i>>20; let v;
 switch(op){ case 0x37:v=i&0xfffff000;break; case 0x17:v=pc+(i&0xfffff000)|0;break;
 case 0x6f:{v=nx;const o=sx(((i>>>31)<<20)|((i>>>12&255)<<12)|((i>>>20&1)<<11)|((i>>>21&1023)<<1),21);x[rdn]=v;pc=pc+o>>>0;return;}
 case 0x67:v=nx;nx=(r1+im&~1)>>>0;break;
 case 0x63:{const o=sx(((i>>>31)<<12)|((i>>>7&1)<<11)|((i>>>25&63)<<5)|((i>>>8&15)<<1),13);pc=br(f,r1,r2)?pc+o>>>0:nx;return;}
 case 0x03:{const a=r1+im|0;v=f===0?sx(rd(a,1),8):f===1?sx(rd(a,2),16):f===2?rd(a,4):f===4?rd(a,1)&255:rd(a,2)&0xffff;break;}
 case 0x23:{const o=sx(((i>>>25)<<5)|(i>>>7&31),12);wr(r1+o|0,r2,1<<f);pc=nx;return;}
 case 0x13:v=f===5&&(i>>>30&1)?r1>>(im&31):alu(f,r1,im);break;
 case 0x33: if((i>>>25)===1){ const A=BigInt(r1),B=BigInt(r2),AU=BigInt(r1>>>0),BU=BigInt(r2>>>0); v=f===0?Math.imul(r1,r2):f===1?Number(BigInt.asIntN(32,A*B>>32n)):f===2?Number(BigInt.asIntN(32,A*BU>>32n)):f===3?Number(BigInt.asIntN(32,AU*BU>>32n)):f===4?(r2?r1/r2|0:-1):f===5?(r2?Math.floor((r1>>>0)/(r2>>>0))|0:-1):f===6?(r2?r1%r2:r1):(r2?((r1>>>0)%(r2>>>0))|0:r1); }
   else v=(i>>>30&1)?(f===0?r1-r2|0:r1>>(r2&31)):alu(f,r1,r2); break;
 case 0x0f:pc=nx;return;
 case 0x73:{ if(i===0x30200073){ pc=csr[0x341]>>>0; if(inIrq){inIrq=false;} return; } if(i===0x10500073){pc=nx;return;} if(f===0)throw Error('ecall/ebreak '+hx(pc)); const c=i>>>20,old=csr[c]|0,s=f&4?i>>>15&31:r1; csr[c]=(f&3)===1?s:(f&3)===2?old|s:old&~s; if(c===0x800)gie=!!(s&8); if(c===0x804)log.push('INTSYSCR='+s); v=old;break;}
 default:throw Error('instruccion '+hx(i)+' en '+hx(pc)); } x[rdn]=v; pc=nx>>>0; }
function comp(i,nx){ const q=i&3,f=i>>>13,b=(h,l,s)=>((i>>>l)&((1<<(h-l+1))-1))<<s,r=i>>>7&31,r2=i>>>2&31,a=8+(i>>>7&7),c=8+(i>>>2&7),im=sx(b(12,12,5)|b(6,2,0),6);
 if(q===0){ if(f===0){const u=b(12,11,4)|b(10,7,6)|b(6,6,2)|b(5,5,3); if(!u)throw Error('ilegal '+hx(pc)); x[c]=x[2]+u;} else {const o=b(12,10,3)|b(6,6,2)|b(5,5,6); if(f===2)x[c]=rd(x[a]+o,4); else if(f===6)wr(x[a]+o,x[c],4); else throw Error('compr. no estandar '+hx(i)+' en '+hx(pc));} }
 else if(q===1){ if(f===0)x[r]+=im; else if(f===1||f===5){const o=sx(b(12,12,11)|b(11,11,4)|b(10,9,8)|b(8,8,10)|b(7,7,6)|b(6,6,7)|b(5,3,1)|b(2,2,5),12); if(f===1)x[1]=nx; pc=pc+o>>>0; return;} else if(f===2)x[r]=im;
  else if(f===3){ if(r===2)x[2]+=sx(b(12,12,9)|b(6,6,4)|b(5,5,6)|b(4,3,7)|b(2,2,5),10); else x[r]=im<<12; }
  else if(f===4){ const k=i>>>10&3; if(k===0)x[a]=x[a]>>>(im&31); else if(k===1)x[a]>>=im&31; else if(k===2)x[a]&=im; else {const z=i>>>5&3; x[a]=z===0?x[a]-x[c]:z===1?x[a]^x[c]:z===2?x[a]|x[c]:x[a]&x[c];} }
  else {const o=sx(b(12,12,8)|b(11,10,3)|b(6,5,6)|b(4,3,1)|b(2,2,5),9); if((x[a]===0)===(f===6)){pc=pc+o>>>0;return;}} }
 else { if(f===0)x[r]<<=im&31; else if(f===2)x[r]=rd(x[2]+(b(12,12,5)|b(6,4,2)|b(3,2,6)),4); else if(f===6)wr(x[2]+(b(12,9,2)|b(8,7,6)),x[r2],4);
  else if(f===4){ if(!(i>>>12&1)){ if(r2)x[r]=x[r2]; else {pc=x[r]>>>0;return;} } else if(r2)x[r]+=x[r2]; else { if(!r)throw Error('ebreak '+hx(pc)); const t=x[r]>>>0; x[1]=nx; pc=t; return; } } else throw Error('compr. no estandar '+hx(i)+' en '+hx(pc)); }
 pc=nx>>>0; }
let snap=null,regErr=0;
function run(max,until){ const lim=n+max; while(n<lim){ step(); if(st.ctlr&1){st.cnt+=1; if(st.cnt>=st.cmp&&st.cmp){st.cnt=0;st.sr=1;}}
  if(!inIrq&&snap&&pc===snap.pc){ for(let k=1;k<32;k++) if(x[k]!==snap.x[k]) regErr++; snap=null; }
  if(!inIrq&&(csr[0x300]&0x80)){ let q=0; if(st.sr&&(st.ctlr&2)&&enIrq.has(12))q=12; else if((istr&cntr&0xff00)&&enIrq.has(36))q=36;
    if(q){ irqs[q]++; csr[0x341]=pc; snap={pc,x:Int32Array.from(x)}; inIrq=true; pc=rd((csr[0x305]&~3)+q*4,4)>>>0; } }
  if(until&&until()) return true; } return false; }
// --- anfitrion USB ---
const bt=(e,k)=>pma[(btable+e*8+k)>>1];
const irqIdle=()=>!inIrq&&!(istr&cntr&0xff00);
function setup(bytes){ const a=bt(0,4)>>1; for(let k=0;k<4;k++)pma[a+k]=bytes[2*k]|bytes[2*k+1]<<8; pma[(btable+6)>>1]=(pma[(btable+6)>>1]&0xfc00)|8; ep[0]=(ep[0]&~0x3000)|0x2000|0x8800; ep[0]=(ep[0]&~0x30)|0x20; istr=0x8010; if(!run(4e6,()=>!(istr&0x8000)&&!inIrq))throw Error('el SETUP no se atiende'); }
function inn(){ if(!run(4e6,()=>(ep[0]&0x30)===0x30&&!inIrq))throw Error('EP0 no responde, reg '+hx(ep[0])); const l=bt(0,2)&1023,a=bt(0,0)>>1,o=[]; for(let k=0;k<l;k++)o.push(pma[a+(k>>1)]>>(k&1?8:0)&255); ep[0]=((ep[0]&~0x30)|0x20|0x80); ep[0]&=~0x800; istr=0x8000; run(4e6,()=>!(istr&0x8000)&&!inIrq); return o; }
function ctrlIn(b,want){ setup(b); let o=[]; for(;;){const p=inn(); o=o.concat(p); if(p.length<64||o.length>=want)break;} // status OUT
  pma[(btable+6)>>1]&=0xfc00; ep[0]=(ep[0]&~0x3000)|0x2000|0x8000; ep[0]&=~0x800; istr=0x8010; run(4e6,()=>!(istr&0x8000)&&!inIrq); return o; }
const H=a=>a.map(v=>v.toString(16).padStart(2,'0')).join(' ');
try{
 if(!run(60e6,()=>st.ctlr&1)) throw Error('no llega a main tras '+n+' instr, pc '+hx(pc));
 log.push('main en marcha, USB conectado, SysTick cada '+(st.cmp/hz*1e3)+' ms, div. USB '+((cfgr>>22)&3)+' => '+(hz/(((cfgr>>22)&3)+1)/1e6)+' MHz');
 run(2e6); istr=0x400; if(!run(1e6,()=>!(istr&0x400)&&!inIrq))throw Error('reset USB no atendido');
 const d=ctrlIn([0x80,6,0,1,0,0,18,0],18); log.push('descriptor de dispositivo: '+H(d));
 setup([0,5,7,0,0,0,0,0]); const z=inn(); run(1e5); log.push('SET_ADDRESS 7 -> DADDR='+hx(daddr)+' resp '+z.length+' bytes');
 const c=ctrlIn([0x80,6,0,2,0,0,9,0],9); const t=c[2]|c[3]<<8; const cc=ctrlIn([0x80,6,0,2,0,0,t&255,t>>8],t); log.push(`configuracion: ${cc.length} de ${t} bytes, ${c[4]} interfaces`);
 const s=ctrlIn([0x80,6,2,3,9,4,255,0],255); log.push('producto: '+Buffer.from(s.slice(2)).toString('utf16le'));
 setup([0,9,1,0,0,0,0,0]); inn();
 // orden CMSIS-DAP: DAP_Info(version de firmware CMSIS-DAP)
 const a=bt(1,4)>>1; pma[a]=0x0400; for(let k=1;k<32;k++)pma[a+k]=0; pma[(btable+14)>>1]=(pma[(btable+14)>>1]&0xfc00)|64; ep[1]=(ep[1]&~0x3000)|0x2000|0x8000; istr=0x8011;
 if(!run(6e6,()=>(ep[1]&0x30)===0x30))throw Error('CMSIS-DAP no responde'); const l=bt(1,2)&1023,b=bt(1,0)>>1,o=[];for(let k=0;k<l;k++)o.push(pma[b+(k>>1)]>>(k&1?8:0)&255); log.push('DAP_Info -> '+H(o)+'  "'+Buffer.from(o.slice(2)).toString('latin1').replace(/\0.*/,'')+'"');
 run(20e6); log.push(`RESULTADO OK: ${n} instr, irq SysTick ${irqs[12]}, USB ${irqs[36]}, registros alterados ${regErr}, pila libre ${maxStack-0x20001800} de 4096`);
}catch(e){ log.push('FALLO: '+e.message+' (n='+n+', irqs '+JSON.stringify(irqs)+', regErr '+regErr+')'); process.exitCode=1; }
console.log(`== ${modo}\n`+log.join('\n'));
