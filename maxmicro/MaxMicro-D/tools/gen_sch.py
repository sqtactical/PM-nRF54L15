"""Genera librerias, proyecto y esquema. Ejecutar con el python de KiCad."""
import os, re, uuid, json
from design import *
NS = uuid.UUID("6f1b1f0e-54aa-4b5e-9d5e-0054150c0071")
def uid(s): return str(uuid.uuid5(NS, s))
os.makedirs(os.path.join(ROOT, LIB + ".pretty"), exist_ok=True)
def w(p, t):
    with open(os.path.join(ROOT, p), "w", encoding="utf8", newline="\n") as f: f.write(t)
def prop(k, v, x, y, hide=False, just="", ind="\t\t"):
    return (f'{ind}(property "{k}" "{v}" (at {x} {y} 0){" (hide yes)" if hide else ""} '
            f'(effects (font (size 1.27 1.27)){f" (justify {just})" if just else ""}))\n')

# ---------- simbolos propios ----------
def box_symbol(name, ref, val, fp, left, right, half):
    n = max(len(left), len(right)); top = (n + 1) / 2 * 2.54; top = round(top / 1.27) * 1.27
    s = f'\t(symbol "{name}" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)\n'
    s += prop("Reference", ref, 0, top + 1.27) + prop("Value", val, 0, -top - 1.27) + prop("Footprint", fp, 0, 0, True)
    s += prop("Datasheet", "", 0, 0, True) + prop("Description", "", 0, 0, True)
    s += f'\t\t(symbol "{name}_0_1" (rectangle (start {-half} {top}) (end {half} {-top}) (stroke (width 0.254) (type default)) (fill (type background))))\n'
    s += f'\t\t(symbol "{name}_1_1"\n'
    for side, pins in ((-1, left), (1, right)):
        for i, (num, nm, typ) in enumerate(pins):
            y = round(top - 2.54 * (i + 1), 2)
            s += (f'\t\t\t(pin {typ} line (at {side * (half + 2.54)} {y} {0 if side < 0 else 180}) (length 2.54) '
                  f'(name "{nm}" (effects (font (size 1.27 1.27)))) (number "{num}" (effects (font (size 1.27 1.27)))))\n')
    return s + "\t\t)\n\t)\n"
def et(n): return "power_in" if n in ("VDD", "GND") else "input" if n in ("nRESET", "SWCLK") else "bidirectional"
pl = [(i, E73[i], et(E73[i])) for i in list(range(1, 19)) + [30, 31]]
pr = [(i, E73[i], et(E73[i])) for i in list(range(19, 30)) + list(range(32, 41))]
ht = lambda i: (i, HDR[i][0], "passive")
own = {"E73_nRF54L15": box_symbol("E73_nRF54L15", "U", "E73_nRF54L15", LIB + ":E73_nRF54L15", pl, pr, 13.97),
       "ProMicro_Header": box_symbol("ProMicro_Header", "J", "ProMicro_Header", LIB + ":ProMicro_Header",
                                     [ht(i) for i in range(1, 13)], [ht(i) for i in range(13, 25)], 11.43),
       "ETA6003": box_symbol("ETA6003", "U", "ETA6003", LIB + ":QFN-16_3x3_ETA6003", [(2, "IN", "power_in"), (13, "USB_DET", "input"), (11, "ISET1", "passive"), (12, "ISET2", "passive"), (9, "STAT", "open_collector"), (6, "ENB", "input"), (7, "NTC", "input"), (8, "ENPPB", "input"), (10, "GND", "power_in")],
                             [(3, "SW", "passive"), (4, "SW", "passive"), (1, "SYS", "passive"), (15, "SYS", "passive"), (14, "BATT", "passive"), (16, "BATT", "passive"), (5, "PGND", "power_in"), (17, "EP", "passive")], 10.16),
       "NMOS_GSD": box_symbol("NMOS_GSD", "Q", "NMOS_GSD", "", [(1, "G", "input"), (2, "S", "passive")], [(3, "D", "passive")], 5.08),
       "TMUX1511_RSV": box_symbol("TMUX1511_RSV", "U", "TMUX1511_RSV", "", [(2, "S1", "passive"), (5, "S2", "passive"), (10, "S3", "passive"), (14, "S4", "passive"), (1, "SEL1", "input"), (4, "SEL2", "input"), (11, "SEL3", "input"), (15, "SEL4", "input")],
                                  [(3, "D1", "passive"), (6, "D2", "passive"), (9, "D3", "passive"), (13, "D4", "passive"), (16, "VDD", "power_in"), (8, "GND", "power_in"), (7, "N.C.", "passive"), (12, "N.C.", "passive")], 7.62)}
w(LIB + ".kicad_sym", '(kicad_symbol_lib (version 20241209) (generator "gen_sch") (generator_version "9.0")\n' + "".join(own.values()) + ")\n")

# ---------- huellas propias ----------
def fp_head(name, desc, attr):
    return (f'(footprint "{name}" (version 20241229) (generator "gen_sch") (generator_version "9.0") (layer "F.Cu")\n\t(descr "{desc}")\n'
            f'\t(property "Reference" "REF**" (at 0 0 0) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))\n'
            f'\t(property "Value" "{name}" (at 0 1.5 0) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))\n\t(attr {attr})\n')
def line(x1, y1, x2, y2, lay, wd): return f'\t(fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width {wd}) (type solid)) (layer "{lay}"))\n'
def rect(x1, y1, x2, y2, lay, wd): return f'\t(fp_rect (start {x1} {y1}) (end {x2} {y2}) (stroke (width {wd}) (type solid)) (fill no) (layer "{lay}"))\n'
pads = {}
ys = [-5.15] + [round(-3.85 + 1.1 * k, 2) for k in range(8)] + [5.15]
for k in range(10): pads[1 + k] = (-5.15, ys[k])
for k in range(8): pads[11 + k] = (round(-3.85 + 1.1 * k, 2), 5.15)
for k in range(10): pads[19 + k] = (5.15, ys[9 - k])
for k in range(8): pads[29 + k] = (round(3.85 - 1.1 * k, 2), -5.15)
pads.update({37: (-0.675, -0.875), 38: (-0.675, 0.525), 39: (0.725, 0.525), 40: (0.725, -0.875)})
f = fp_head("E73_nRF54L15", "Ebyte E73-2G4M08S1F/S1FX, E73-2G4M54LP/LX. LGA 40 pads. Antena PCB sobresale 5.2mm (versiones S1F/54LP)", "smd")
for n, (x, y) in pads.items():
    corner = n in (1, 10, 19, 28)
    sx, sy = (0.95, 0.95) if n >= 37 else (1, 1) if corner else (1, 0.6) if abs(x) == 5.15 else (0.6, 1)
    f += f'\t(pad "{n}" smd roundrect (at {x} {y}) (size {sx} {sy}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio {0 if n == 1 else 0.2}))\n'
f += rect(-6, -11.2, 6, 6, "F.Fab", 0.1) + line(-6, -6, 6, -6, "F.Fab", 0.1) + rect(-6, -11.2, 6, 6, "F.CrtYd", 0.05)
for a in ((-6, -2.3, -6, 6.1), (6, -2.3, 6, 6.1), (-6, 6.1, 6, 6.1)): f += line(*a, "F.SilkS", 0.12)
f += '\t(fp_circle (center -6.35 -5.15) (end -6.25 -5.15) (stroke (width 0.2) (type solid)) (fill yes) (layer "F.SilkS"))\n'
f += ('\t(zone (net 0) (net_name "") (layers "*.Cu") (name "ANTENA") (hatch edge 0.5) (connect_pads (clearance 0)) (min_thickness 0.25)\n'
      '\t\t(keepout (tracks not_allowed) (vias not_allowed) (pads allowed) (copperpour not_allowed) (footprints allowed))\n'
      '\t\t(fill (thermal_gap 0.5) (thermal_bridge_width 0.5)) (polygon (pts (xy -6 -11.2) (xy 6 -11.2) (xy 6 -6) (xy -6 -6))))\n')
w(LIB + ".pretty/E73_nRF54L15.kicad_mod", f + ")\n")
# ETA6003, QFN16 3x3 mm, paso 0.5: patron recomendado en su hoja de datos (pads 0.3 x 0.95, pad central 1.7)
f = fp_head("QFN-16_3x3_ETA6003", "ETA6003Q3Q, QFN16 3x3x0.75 mm, paso 0.5, pad central 1.7 mm", "smd")
for n in range(1, 17):
    k = (n - 1) % 4; o = round(-0.75 + 0.5 * k, 2)
    x, y, sx, sy = [(-1.525, o, .95, .3), (o, 1.525, .3, .95), (1.525, -o, .95, .3), (-o, -1.525, .3, .95)][(n - 1) // 4]
    f += f'\t(pad "{n}" smd roundrect (at {x} {y}) (size {sx} {sy}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.2))\n'
f += '\t(pad "17" smd rect (at 0 0) (size 1.7 1.7) (property pad_prop_heatsink) (layers "F.Cu" "F.Mask") (zone_connect 2))\n'
for x in (-0.42, 0.42):
    for y in (-0.42, 0.42): f += f'\t(pad "" smd roundrect (at {x} {y}) (size 0.7 0.7) (layers "F.Paste") (roundrect_rratio 0.2))\n'
f += rect(-1.5, -1.5, 1.5, 1.5, "F.Fab", 0.1) + rect(-2.2, -2.2, 2.2, 2.2, "F.CrtYd", 0.05)
f += '\t(fp_circle (center -2.1 -1.35) (end -2.0 -1.35) (stroke (width 0.15) (type solid)) (fill yes) (layer "F.SilkS"))\n'
w(LIB + ".pretty/QFN-16_3x3_ETA6003.kicad_mod", f + ")\n")
# USB-C empotrado (mid-mount): patron comun de SHOU HAN 16P CB1.6 y GCT USB4510. Origen: centro del patron, como LCSC
f = fp_head("USB_C_MidMount_CB1.6", "USB-C 16P empotrado en muesca, base enrasada con placa de 1.6mm. SHOU HAN TYPE-C 16P CB1.6 / GCT USB4510", "smd")
for nums, x, wd in ((("A1", "B12"), -3.2, .6), (("A4", "B9"), -2.4, .6), (("B8",), -1.75, .3), (("A5",), -1.25, .3), (("B7",), -.75, .3), (("A6",), -.25, .3),
                    (("A7",), .25, .3), (("B6",), .75, .3), (("A8",), 1.25, .3), (("B5",), 1.75, .3), (("B4", "A9"), 2.4, .6), (("B1", "A12"), 3.2, .6)):
    for nm in nums: f += f'\t(pad "{nm}" smd rect (at {x} -2.6) (size {wd} 1.0) (layers "F.Cu" "F.Paste" "F.Mask"))\n'
for x in (-5.62, 5.62):
    for y, hp, hd in ((2.6, 2.2, 1.8), (-1.4, 1.8, 1.4)):
        f += f'\t(pad "SH" thru_hole oval (at {x} {y}) (size 1.0 {hp}) (drill oval 0.6 {hd}) (layers "*.Cu" "*.Mask") (zone_connect 2))\n'
f += rect(-4.47, -1.8, 4.47, 4.7, "F.Fab", 0.1) + rect(-6.25, -3.2, 6.25, 4.7, "F.CrtYd", 0.05)
w(LIB + ".pretty/USB_C_MidMount_CB1.6.kicad_mod", f + ")\n")
# Huellas de KiCad giradas a la orientacion cero de LCSC (para que el CPL de JLCPCB salga bien)
def rotated(src, name, k):
    t = open(os.path.join(KFP, src), encoding="utf8").read()
    def R(x, y):
        x, y = float(x), float(y)
        for _ in range(k): x, y = y, -x
        return f"{round(x, 4) + 0:g} {round(y, 4) + 0:g}"
    t = re.sub(r"\n\t\(model .*?\n\t\)", "", t, flags=re.S)
    t = re.sub(r'(\(pad [^\n]*\n\s*)\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', lambda m: f"{m[1]}(at~ {R(m[2], m[3])} {(float(m[4] or 0) + 90 * k) % 360:g})", t)
    t = re.sub(r"\((at|start|end|mid|center|xy) ([-\d.]+) ([-\d.]+)", lambda m: f"({m[1]} {R(m[2], m[3])}", t).replace("(at~", "(at")
    w(LIB + f".pretty/{name}.kicad_mod", re.sub(r'\(footprint "[^"]+"', f'(footprint "{name}"', t, count=1))
rotated("Package_DFN_QFN.pretty/DFN-8-1EP_3x2mm_P0.5mm_EP1.7x1.4mm.kicad_mod", "DFN-8_3x2_LCSC", 1)
rotated("Package_TO_SOT_SMD.pretty/SOT-666.kicad_mod", "SOT-666_LCSC", 2)
rotated("Package_DFN_QFN.pretty/WQFN-28-1EP_4x4mm_P0.4mm_EP2.7x2.7mm.kicad_mod", "QFN-28_4x4_LCSC", 1)
_q = os.path.join(ROOT, LIB + ".pretty", "QFN-28_4x4_LCSC.kicad_mod"); _t = open(_q, encoding="utf8").read(); w(LIB + ".pretty/QFN-28_4x4_LCSC.kicad_mod", _t.replace(" 2.97)", " 2.84)"))   # marca del pin 1 mas baja: no pisa U6
rotated("Package_DFN_QFN.pretty/UQFN-16_1.8x2.6mm_P0.4mm.kicad_mod", "UQFN-16_LCSC", 1)
rotated("Package_TO_SOT_SMD.pretty/SOT-523.kicad_mod", "SOT-523_LCSC", 2)
f = fp_head("BatHole", "Agujero para cable de bateria, 1.0 mm", "through_hole exclude_from_pos_files exclude_from_bom")
f += '\t(pad "1" thru_hole circle (at 0 0) (size 1.6 1.6) (drill 1.0) (layers "*.Cu" "*.Mask"))\n' + rect(-0.95, -0.95, 0.95, 0.95, "F.CrtYd", 0.05)
w(LIB + ".pretty/BatHole.kicad_mod", f + ")\n")
f = fp_head("ProMicro_Header", "Pro Micro 2x12, paso 2.54mm, filas a 15.24mm. Origen: centro del borde USB", "through_hole exclude_from_pos_files exclude_from_bom")
for n in HDR:
    x = -7.62 if n <= 12 else 7.62; y = round(3.79 + 2.54 * ((n - 1) % 12), 2)
    f += f'\t(pad "{n}" thru_hole {"rect" if n == 1 else "circle"} (at {x} {y}) (size 1.6 1.6) (drill 1.0) (layers "*.Cu" "*.Mask"))\n'
w(LIB + ".pretty/ProMicro_Header.kicad_mod", f + ")\n")
def table(kind, ext, var, std):
    s = f'({kind} (version 7)\n  (lib (name "{LIB}")(type "KiCad")(uri "${{KIPRJMOD}}/{LIB}.{ext[0]}")(options "")(descr ""))\n'
    for n in sorted(std): s += f'  (lib (name "{n}")(type "KiCad")(uri "${{{var}}}/{n}.{ext[1]}")(options "")(descr ""))\n'
    return s + ")\n"
w("sym-lib-table", table("sym_lib_table", ("kicad_sym", "kicad_sym"), "KICAD10_SYMBOL_DIR", {c["sym"].split(":")[0] for c in COMPS} - {LIB} | {"power"}))
w("fp-lib-table", table("fp_lib_table", ("pretty", "pretty"), "KICAD10_FOOTPRINT_DIR", {c["fp"].split(":")[0] for c in COMPS} - {LIB}))
# ---------- simbolos embebidos ----------
cache = {}
def raw(lib, name):
    t = cache.setdefault(lib, open(os.path.join(KSYM, lib + ".kicad_sym"), encoding="utf8").read())
    i = t.index(f'\n\t(symbol "{name}"\n'); return t[i + 1:t.index("\n\t)", i) + 3]
def get(symid):
    lib, name = symid.split(":")
    if lib == LIB: b = own[name]
    else:
        b = raw(lib, name); m = re.search(r'\(extends "([^"]+)"\)', b)
        if m:   # simbolo derivado: cuerpo del padre con las propiedades del hijo
            child = b; b = raw(lib, m.group(1)).replace(f'(symbol "{m.group(1)}', f'(symbol "{name}')
            for k, v in re.findall(r'\(property "([^"]+)" "((?:[^"\\]|\\.)*)"', child):
                b = re.sub(r'(\(property "' + re.escape(k) + r'" )"(?:[^"\\]|\\.)*"', lambda q: q.group(1) + '"' + v + '"', b, count=1)
    return b.replace(f'(symbol "{name}"', f'(symbol "{symid}"', 1)
def pins(b):
    return [(q.group(5), float(q.group(1)), float(q.group(2)), int(q.group(3)), q.group(4)) for q in
            re.finditer(r'\(pin \w+ \w+\s+\(at ([-\d.]+) ([-\d.]+) (\d+)\).*?\(name "([^"]*)".*?\(number "([^"]*)"', b, re.S)]

used, body, npwr = {}, "", 0
def g(v): return round(round(v / 1.27) * 1.27, 2)
root = uid("root")
def inst(symid, ref, val, x, y, fp="", mpn="", hide=False, refpos=None):
    b = used.setdefault(symid, get(symid)); u = uid("sym" + ref)
    P = pins(b); yt = max([p[2] for p in P] + [0]); yb = min([p[2] for p in P] + [0])
    passive = symid.startswith("Device:")
    rx, ry, vx, vy, j = (x + 2.54, y - 1.27, x + 2.54, y + 1.27, "left") if passive else (x + 6.35, y - yt - 3.81, x + 6.35, y - yt - 1.27, "left")
    if not passive and not any(p[3] == 270 for p in P): rx, ry, vy = x - 7.62, y - yt - 6.35, y - yt - 3.81; vx = rx
    if symid.startswith("power:"): rx, ry, vx, vy, j = x, y, x, y + (5.08 if val == "GND" else -3.81), ""
    if symid == "Connector:TestPoint": rx, ry, vx, vy = x + 2.0, y - 4.4, x + 2.0, y - 2.2
    s = (f'\t(symbol (lib_id "{symid}") (at {x} {y} 0) (unit 1) (exclude_from_sim no) (in_bom {"no" if symid.startswith("power:") or symid in ("Connector:TestPoint", "Jumper:SolderJumper_2_Open") or ref == "J2" else "yes"}) (on_board yes) (dnp no) (uuid "{u}")\n')
    s += prop("Reference", ref, round(rx, 2), round(ry, 2), hide, j) + prop("Value", val, round(vx, 2), round(vy, 2), symid == "power:PWR_FLAG", j)
    s += prop("Footprint", fp, x, y, True) + prop("Datasheet", "", x, y, True)
    if mpn: s += prop("MPN", mpn, x, y, True)
    if ref in LCSC: s += prop("Supplier", "LCSC", x, y, True) + prop("Supplier Part", LCSC[ref], x, y, True)
    for p in P: s += f'\t\t(pin "{p[0]}" (uuid "{uid(ref + "p" + p[0])}"))\n'
    s += f'\t\t(instances (project "{NAME}" (path "/{root}" (reference "{ref}") (unit 1))))\n\t)\n'
    return s, P
def wire(x1, y1, x2, y2, k):
    return f'\t(wire (pts (xy {x1} {y1}) (xy {x2} {y2})) (stroke (width 0) (type default)) (uuid "{uid("w" + k)}"))\n'
for c in COMPS:
    X, Y = g(c["sch"][0]), g(c["sch"][1])
    s, P = inst(c["sym"], c["ref"], c["val"], X, Y, c["fp"], c["mpn"]); body += s; seen = {}
    for num, px, py, ang, nm in P:
        x, y = round(X + px, 2), round(Y - py, 2); net = c["nets"].get(num)
        if (x, y) in seen:
            assert seen[(x, y)] == net, (c["ref"], num); continue
        seen[(x, y)] = net; k = c["ref"] + num
        if net is None:
            if nm != "NC" or c["ref"] == "U1":
                body += f'\t(no_connect (at {x} {y}) (uuid "{uid("nc" + k)}"))\n'
            continue
        dx, dy = {0: (-1, 0), 180: (1, 0), 90: (0, 1), 270: (0, -1)}[ang]
        L = 12.7 if net in ("GND", "+3V3") and dx else 2.54; x2, y2 = round(x + dx * L, 2), round(y + dy * L, 2); body += wire(x, y, x2, y2, k)
        if (net == "GND" and dy >= 0 and dx == 0) or (net == "+3V3" and dy < 0):
            npwr += 1; body += inst("power:" + net, f"#PWR{npwr:03d}", net, x2, y2, hide=True)[0]
        else:
            rot = {(-1, 0): 180, (1, 0): 0, (0, 1): 270, (0, -1): 90}[(dx, dy)]
            just = "right" if rot in (180, 270) else "left"
            kind = "global_label"
            shp = " (shape passive)" if kind == "global_label" else ""
            body += (f'\t({kind} "{net}"{shp} (at {x2} {y2} {rot}) (effects (font (size 1.27 1.27)) (justify {just}{" bottom" if kind == "label" else ""})) (uuid "{uid("l" + k)}"))\n')
for i, net in enumerate([] if EASY else ["VBUS", "VSYS", "GND"]):
    x, y = g(300 + 15 * i), g(235); body += inst("power:PWR_FLAG", f"#FLG{i + 1:02d}", "PWR_FLAG", x, y, hide=True)[0]
    body += wire(x, y, x, round(y + 2.54, 2), "flg" + net)
    if net == "GND": npwr += 1; body += inst("power:GND", f"#PWR{npwr:03d}", "GND", x, round(y + 2.54, 2), hide=True)[0]
    else: body += f'\t(global_label "{net}" (shape passive) (at {x} {round(y + 2.54, 2)} 270) (effects (font (size 1.27 1.27)) (justify right bottom)) (uuid "{uid("flgl" + net)}"))\n'
for t, x, y in [("USB-C Y PROTECCION ESD", 15, 22), ("MODULO nRF54L15", 75, 22), ("CONECTOR PRO MICRO", 165, 22), ("ALIMENTACION: LDO 3V3 Y DIODOS", 235, 30),
                ("CH32V203: SONDA SWD (CMSIS-DAP) + PUERTO SERIE", 75, 130), ("CARGADOR CONMUTADO ETA6003: 0.5 / 1 / 2 A", 322, 30), ("LEDS", 160, 128), ("DESACOPLOS", 235, 135), ("PADS DE PRUEBA Y BATERIA", 165, 220),
                ("ARRANQUE DEL CH32", 22, 130)]:
    body += f'\t(text "{t}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size 2 2) (bold yes)) (justify left)) (uuid "{uid("t" + t)}"))\n'
libs = "".join(re.sub(r"^", "\t", b.rstrip("\n"), flags=re.M) + "\n" for b in used.values())
w(NAME + ".kicad_sch", f'(kicad_sch (version 20250114) (generator "eeschema") (generator_version "9.0") (uuid "{root}") (paper "A3")\n'
  f'\t(title_block (title "Pro Micro nRF54L15 + USB") (rev "{REV} v{VER}") (comment 1 "Modulo Ebyte E73 + CH32V203 como sonda SWD y puerto serie"))\n\t(lib_symbols\n{libs}\t)\n{body}'
  f'\t(sheet_instances (path "/" (page "1")))\n)\n')
pro = os.path.join(ROOT, NAME + ".kicad_pro")
rules = {"min_clearance": 0.127, "min_track_width": 0.127, "min_via_diameter": 0.45, "min_via_annular_width": 0.1, "min_through_hole_diameter": 0.2,
         "min_hole_to_hole": 0.25, "min_hole_clearance": 0.2, "min_copper_edge_clearance": 0.2, "min_text_height": 0.7, "min_text_thickness": 0.1, "min_silk_clearance": 0.0, "min_resolved_spokes": 1}
nc = dict(name="Default", clearance=0.13, track_width=0.15, via_diameter=0.5, via_drill=0.3, microvia_diameter=0.3, microvia_drill=0.1,
          diff_pair_width=0.2, diff_pair_gap=0.15, diff_pair_via_gap=0.25, wire_width=6, bus_width=12, line_style=0, pcb_color="rgba(0, 0, 0, 0.000)", schematic_color="rgba(0, 0, 0, 0.000)", priority=2147483647)
w(NAME + ".kicad_pro", json.dumps({"board": {"design_settings": {"rules": rules}}, "meta": {"filename": NAME + ".kicad_pro", "version": 3},
  "net_settings": {"classes": [nc], "meta": {"version": 4}}, "schematic": {"legacy_lib_dir": ""}, "sheets": [[root, "Root"]], "text_variables": {}}, indent=1))
print("ok", len(COMPS), "componentes")
