"""PCB: 'place' coloca y exporta geometria; 'finish' importa pistas y rellena zonas."""
import sys, os, json, uuid
import xml.etree.ElementTree as ET
import pcbnew
from pcbnew import FromMM, ToMM, VECTOR2I
from design import *
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 18.0, 33.0
OX, OY = 100.0, 60.0   # esquina de la placa en la hoja
PCB = os.path.join(ROOT, NAME + ".kicad_pcb")
JS = os.path.join(HERE, "route_in.json"); JO = os.path.join(HERE, "route_5v.json" if V5 else "route_out.json")
def P(x, y): return VECTOR2I(FromMM(OX + x), FromMM(OY + y))

def text(b, s, x, y, layer, size=0.8, rot=0, th=0.13):
    t = pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(P(x, y)); t.SetLayer(layer)
    t.SetTextSize(VECTOR2I(FromMM(size), FromMM(size))); t.SetTextThickness(FromMM(th))
    t.SetTextAngleDegrees(rot); t.SetMirrored(layer == pcbnew.B_SilkS); b.Add(t)

def plate(b, s, x0, y0, x1, y1, size, layer):
    """Recuadro blanco con el texto en hueco. Se hace con poligonos para que tambien lo lea EasyEDA."""
    t = pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(P((x0 + x1) / 2, (y0 + y1) / 2)); t.SetLayer(layer)
    t.SetTextSize(VECTOR2I(FromMM(size), FromMM(size))); t.SetTextThickness(FromMM(0.2)); t.SetMirrored(layer == pcbnew.B_SilkS)
    tx = pcbnew.SHAPE_POLY_SET(); t.TransformTextToPolySet(tx, 0, FromMM(0.005), pcbnew.ERROR_INSIDE); tx.Simplify()
    ps = pcbnew.SHAPE_POLY_SET(); ps.NewOutline()
    for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)): ps.Append(P(*p))
    ps.BooleanSubtract(tx); ps.Fracture()
    for i in range(ps.OutlineCount()):
        one = pcbnew.SHAPE_POLY_SET(); one.AddOutline(ps.Outline(i))
        g = pcbnew.PCB_SHAPE(b); g.SetShape(pcbnew.SHAPE_T_POLY); g.SetPolyShape(one); g.SetLayer(layer); g.SetFilled(True); g.SetWidth(0); b.Add(g)

def poly(pad, layer):
    ps = pcbnew.SHAPE_POLY_SET(); pad.TransformShapeToPolygon(ps, layer, 0, FromMM(0.005), pcbnew.ERROR_OUTSIDE)
    o = ps.Outline(0)
    return [[round(ToMM(o.CPoint(i).x) - OX, 4), round(ToMM(o.CPoint(i).y) - OY, 4)] for i in range(o.PointCount())]

FX = {5: -0.2, 7: -0.15, 11: -0.2, 14: 0.24, 15: 0.24, 18: 0.24, 23: 0.2}; STRAIGHT = (6, 7, 8)   # etiquetas que esquivan componentes
THERMAL = [("U1", dx, dy) for dx in (-1.5, 0, 1.5) for dy in (-1.5, 0, 1.5)]

def place():
    if os.path.exists(PCB): os.remove(PCB)   # lo regenera este mismo script
    b = pcbnew.CreateEmptyBoard(); b.SetCopperLayerCount(4)
    ds = b.GetDesignSettings(); ds.SetBoardThickness(FromMM(1.6))
    b.SetLayerName(pcbnew.In1_Cu, "GND.Cu"); b.SetLayerName(pcbnew.In2_Cu, "3V3.Cu")
    root = ET.parse(os.path.join(HERE, "netlist.xml")).getroot()
    nets = {}; pinnet = {}
    for n in root.find("nets"):
        name = n.get("name")
        if name.startswith("unconnected-("): name = name.replace("/", "{slash}")
        ni = pcbnew.NETINFO_ITEM(b, name); b.Add(ni); nets[name] = ni
        for nd in n.findall("node"): pinnet[(nd.get("ref"), nd.get("pin"))] = name
    comps = {c.get("ref"): c for c in root.find("components")}
    for c in COMPS:
        lib, fpn = c["fp"].split(":")
        path = os.path.join(ROOT, LIB + ".pretty") if lib == LIB else os.path.join(KFP, lib + ".pretty")
        fp = pcbnew.FootprintLoad(path, fpn); fp.SetFPID(pcbnew.LIB_ID(lib, fpn))
        x, y, rot, side = c["pcb"]; b.Add(fp)
        fp.SetReference(c["ref"]); fp.SetValue(c["val"]); fp.SetPosition(P(x, y))
        if side == "B": fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
        fp.SetOrientationDegrees(rot)
        ts = comps[c["ref"]].find("tstamps").text.split()[0]
        fp.SetPath(pcbnew.KIID_PATH("/" + ts)); fp.SetSheetname("/"); fp.SetSheetfile(NAME + ".kicad_sch")
        for fld in ((("MPN", c["mpn"]),) if c["mpn"] else ()) + ((("Supplier", "LCSC"), ("Supplier Part", LCSC[c["ref"]])) if c["ref"] in LCSC else ()):
            fp.SetField(*fld); f = fp.GetField(fld[0]); f.SetVisible(False); f.SetLayer(pcbnew.B_Fab if side == "B" else pcbnew.F_Fab)
        r = fp.Reference(); r.SetLayer(pcbnew.B_Fab if side == "B" else pcbnew.F_Fab)
        r.SetTextSize(VECTOR2I(FromMM(0.7), FromMM(0.7))); r.SetTextThickness(FromMM(0.1))
        fp.Value().SetVisible(False)
        if c["val"] == "NC": fp.SetDNP(True)
        for p in fp.Pads():
            nn = pinnet.get((c["ref"], p.GetNumber()))
            if nn and not (EASY and nn.startswith("unconnected-")): p.SetNet(nets[nn])
    z = pcbnew.ZONE(b); z.SetIsRuleArea(True); z.SetZoneName("ANTENA"); ls = pcbnew.LSET.AllCuMask(4); z.SetLayerSet(ls); z.Outline().NewOutline()
    for x, y in ((KEEP[0], KEEP[1]), (KEEP[2], KEEP[1]), (KEEP[2], KEEP[3]), (KEEP[0], KEEP[3])): z.Outline().Append(P(x, y))
    z.SetDoNotAllowTracks(False); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
    getattr(z, "SetDoNotAllowZoneFills", getattr(z, "SetDoNotAllowCopperPour", None))(True); b.Add(z)
    # contorno con muesca para el USB y alivios de fresa en las esquinas
    xl, xr, yb, r = 9 - 4.65, 9 + 4.65, 1.6 + 4.5, 0.45
    for a_, b_ in (((xl, 0), (0, 0)), ((0, 0), (0, H)), ((0, H), (W, H)), ((W, H), (W, 0)), ((W, 0), (xr, 0)), ((xr, 0), (xr, yb)), ((xr - 2 * r, yb), (xl + 2 * r, yb)), ((xl, yb), (xl, 0))):
        e = pcbnew.PCB_SHAPE(b); e.SetShape(pcbnew.SHAPE_T_SEGMENT); e.SetStart(P(*a_)); e.SetEnd(P(*b_)); e.SetLayer(pcbnew.Edge_Cuts); e.SetWidth(FromMM(0.1)); b.Add(e)
    for x0 in (xl, xr - 2 * r):
        e = pcbnew.PCB_SHAPE(b); e.SetShape(pcbnew.SHAPE_T_ARC); e.SetArcGeometry(P(x0, yb), P(x0 + r, yb + r), P(x0 + 2 * r, yb)); e.SetLayer(pcbnew.Edge_Cuts); e.SetWidth(FromMM(0.1)); b.Add(e)
    import math
    ear = lambda cx: [[cx - r * math.cos(t * math.pi / 8), yb + r * math.sin(t * math.pi / 8)] for t in range(9)]
    notch = [[xl, -1]] + ear(xl + r) + ear(xr - r) + [[xr, -1]]
    # serigrafia al estilo del Pro Micro nRF52840: arriba, nombre bajo cada pin; abajo, a 45 grados
    FS, BS = pcbnew.F_SilkS, pcbnew.B_SilkS
    for n, (nm, _) in HDR.items():
        s = nm.split("/")[0]; i = (n - 1) % 12; y = 3.79 + 2.54 * i; left = n <= 12; m = 1 if left else -1; xc = 1.38 if left else 16.62
        if i < 11: text(b, s, xc + FX.get(n, 0), y + 1.27, FS, 0.7, 0, 0.12)
        # abajo, igual que arriba: el centro lo ocupa la alimentacion
        if i < 11: text(b, s, xc + FX.get(n, 0), y + 1.27, BS, 0.7, 0, 0.12)
        else: text(b, s, 9 - m * 5.6, y, BS, 0.7, 0, 0.12)
    plate(b, "MaxMicro", 4.6, 28.9, 13.4, 31.0, 1.02, BS)
    text(b, f"nRF54LM20 {REV[9:]} v{VER}", 9, 27.7, BS, 0.7, 0, 0.12); text(b, "LiPo >500mAh", 7.2, 24.4, BS, 0.7, 0, 0.11)
    for s, x, y in (("1A", 11.2, 22.9), ("2A", 11.2, 25.9)): text(b, s, x, y, BS, 0.8, 0, 0.13)
    for s, x, y in (): text(b, s, x, y, BS, 0.7, 0, 0.11)
    for ly in (FS, BS): text(b, "B+", 16.62, 2.52, ly, 0.7, 0, 0.12); text(b, "B-", 1.38, 2.52, ly, 0.7, 0, 0.12)
    for s, x, y in (("DIO", 5.4, 22.25), ("CLK", 10.7, 20.75)): text(b, s, x, y, BS, 0.7, 0, 0.11)
    q = pcbnew.ZONE(b); q.SetIsRuleArea(True); q.SetZoneName("PGND"); q.SetLayer(pcbnew.B_Cu); q.Outline().NewOutline()   # PGND no se une al pad central en B.Cu
    for x, y in NOPOUR: q.Outline().Append(P(x, y))
    q.SetDoNotAllowTracks(False); q.SetDoNotAllowVias(False); q.SetDoNotAllowPads(False); q.SetDoNotAllowFootprints(False)
    getattr(q, "SetDoNotAllowZoneFills", getattr(q, "SetDoNotAllowCopperPour", None))(True); b.Add(q)
    pcbnew.SaveBoard(PCB, b, True)
    pads = []; fps = []
    for fp in b.GetFootprints():
        for p in fp.Pads():
            th = p.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH)
            pos = p.GetPosition(); lays = [i for i, l in ((0, pcbnew.F_Cu), (1, pcbnew.B_Cu)) if p.IsOnLayer(l)]
            pads.append(dict(ref=fp.GetReference(), num=p.GetNumber(), net=p.GetNetname(), layers=[0, 1] if th else lays, th=th,
                             npth=p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH, x=ToMM(pos.x) - OX, y=ToMM(pos.y) - OY, poly=poly(p, pcbnew.B_Cu if lays == [1] else pcbnew.F_Cu)))
    for ref, dx, dy in THERMAL:   # vias termicas en los pads expuestos (cara inferior)
        c = next(c for c in COMPS if c["ref"] == ref); x, y = c["pcb"][0] + dx, c["pcb"][1] + dy
        pads.append(dict(ref=ref + "tv", num="", net="GND", layers=[0, 1], th=True, npth=False, x=x, y=y, poly=[[x + 0.25 * math.cos(t * math.pi / 8), y + 0.25 * math.sin(t * math.pi / 8)] for t in range(16)]))
    json.dump(dict(W=W, H=H, pads=pads, keepout=KEEP, fixv=FIXV, notch=notch, fixed=FIXED, fixb=FIXB, pours=POURS, chgv=CHGV), open(JS, "w"))
    print("pads", len(pads), "nets", len(nets))

def zone(b, layer, net, prio=0):
    z = pcbnew.ZONE(b); z.SetLayer(layer); z.SetNet(b.FindNet(net)); z.SetAssignedPriority(prio)
    o = z.Outline(); o.NewOutline()
    for x, y in ((0.25, 0.25), (W - 0.25, 0.25), (W - 0.25, H - 0.25), (0.25, H - 0.25)): o.Append(P(x, y))
    z.SetLocalClearance(FromMM(0.15)); z.SetMinThickness(FromMM(0.15)); z.SetThermalReliefGap(FromMM(0.2)); z.SetThermalReliefSpokeWidth(FromMM(0.25))
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); b.Add(z)

def pour(b, net, l, pts, prio):
    z = pcbnew.ZONE(b); z.SetLayer([pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In2_Cu][l]); z.SetNet(b.FindNet(net)); z.SetAssignedPriority(prio); o = z.Outline(); o.NewOutline()
    for x, y in pts: o.Append(P(x, y))
    z.SetLocalClearance(FromMM(0.13)); z.SetMinThickness(FromMM(0.15)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL); b.Add(z)

def finish():
    b = pcbnew.LoadBoard(PCB); r = json.load(open(JO)); lay = [pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In2_Cu]
    for t in r["tracks"] + [dict(net=n, x1=x1, y1=y1, x2=x2, y2=y2, w=wd, l=0) for n, x1, y1, x2, y2, wd in FIXED] + [dict(net=n, x1=x1, y1=y1, x2=x2, y2=y2, w=wd, l=1) for n, x1, y1, x2, y2, wd in FIXB]:
        k = pcbnew.PCB_TRACK(b); k.SetStart(P(t["x1"], t["y1"])); k.SetEnd(P(t["x2"], t["y2"])); k.SetWidth(FromMM(t["w"])); k.SetLayer(lay[t["l"]]); k.SetNet(b.FindNet(t["net"])); b.Add(k)
    used = lambda n, x, y: n in ("GND", "+3V3") or any(q["net"] == n and q["l"] and min(abs(q[a] - x) + abs(q[c] - y) for a, c in (("x1", "y1"), ("x2", "y2"))) < 0.3 for q in r["tracks"])   # una via fija sin pista en otra capa sobra
    tv = [dict(x=c["pcb"][0] + dx, y=c["pcb"][1] + dy, net="GND") for ref, dx, dy in THERMAL for c in COMPS if c["ref"] == ref]
    for v in r["vias"] + tv + [dict(net=n, x=x, y=y) for n, x, y in FIXV if used(n, x, y)] + [dict(net=n, x=x, y=y) for n, x, y in CHGV if n != "CHG_1A" or any(q["net"] == n and q["l"] != 1 and min(abs(q[a] - x) + abs(q[c] - y) for a, c in (("x1", "y1"), ("x2", "y2"))) < 0.2 for q in r["tracks"])]:   # CHG_1A puede salir ya por B.Cu
        k = pcbnew.PCB_VIA(b); k.SetPosition(P(v["x"], v["y"])); k.SetWidth(FromMM(0.5)); k.SetDrill(FromMM(0.3)); k.SetNet(b.FindNet(v["net"])); b.Add(k)
    for k, (n, l, pts) in enumerate(POURS): pour(b, n, l, pts, 10 + k)
    zone(b, pcbnew.F_Cu, "GND"); zone(b, pcbnew.In1_Cu, "GND"); zone(b, pcbnew.In2_Cu, "+3V3"); zone(b, pcbnew.B_Cu, "GND")
    pcbnew.ZONE_FILLER(b).Fill(b.Zones()); pcbnew.SaveBoard(PCB, b, True); print("pistas", len(r["tracks"]), "vias", len(r["vias"]))
{"place": place, "finish": finish}[sys.argv[1]]()
