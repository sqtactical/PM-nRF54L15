"""Quita de route_out.json las pistas que quedan sin destino al retirar componentes.
Uso: gen_pcb.py place, despues podar.py y luego gen_pcb.py finish."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
JO = os.path.join(HERE, "route_out.json")
pads = json.load(open(os.path.join(HERE, "route_in.json")))["pads"]
R = json.load(open(JO))
pads += [dict(ref="fixv", num="", net=n, layers=[0, 1], th=True, x=x, y=y, poly=[[x - .2, y - .2], [x + .2, y - .2], [x + .2, y + .2], [x - .2, y + .2]]) for n, x, y in json.load(open(os.path.join(HERE, "route_in.json")))["fixv"]]   # vias fijas
PLANES = ("GND", "+3V3")
EPS = 0.02


def seg(px, py, t):
    dx, dy = t["x2"] - t["x1"], t["y2"] - t["y1"]; n = dx * dx + dy * dy
    k = max(0, min(1, ((px - t["x1"]) * dx + (py - t["y1"]) * dy) / n)) if n else 0
    return math.hypot(px - t["x1"] - k * dx, py - t["y1"] - k * dy)


def inside(px, py, poly):
    r, j = False, len(poly) - 1
    for i in range(len(poly)):
        (xi, yi), (xj, yj) = poly[i], poly[j]
        if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi: r = not r
        j = i
    return r or any(seg(px, py, dict(x1=a[0], y1=a[1], x2=b[0], y2=b[1])) < EPS for a, b in zip(poly, poly[1:] + poly[:1]))


def split(tracks, vias):
    """Parte cada pista donde le llega otra, una via o el centro de un pad."""
    pts = [(t["net"], t["l"], t[a], t[b]) for t in tracks for a, b in (("x1", "y1"), ("x2", "y2"))]
    pts += [(v["net"], None, v["x"], v["y"]) for v in vias] + [(p["net"], None if p["th"] else p["layers"][0], p["x"], p["y"]) for p in pads if p["layers"]]
    out = []
    for t in tracks:
        L = math.hypot(t["x2"] - t["x1"], t["y2"] - t["y1"]); ks = {0.0, 1.0}
        for n, l, x, y in pts:
            if n != t["net"] or l not in (None, t["l"]) or not L or seg(x, y, t) > EPS: continue
            k = ((x - t["x1"]) * (t["x2"] - t["x1"]) + (y - t["y1"]) * (t["y2"] - t["y1"])) / L / L
            if 0.03 < k * L < L - 0.03: ks.add(k)
        ks = sorted(ks); at = lambda k: (round(t["x1"] + k * (t["x2"] - t["x1"]), 4), round(t["y1"] + k * (t["y2"] - t["y1"]), 4))
        if len(ks) == 2: out.append(t); continue
        for a, b in zip(ks, ks[1:]):
            (x1, y1), (x2, y2) = at(a), at(b); out.append({**t, "x1": x1, "y1": y1, "x2": x2, "y2": y2})
    return out


nets = {p["net"] for p in pads}
n0 = len(R["tracks"]), len(R["vias"])
tr = split([t for t in R["tracks"] if t["net"] in nets], R["vias"])
vi = [v for v in R["vias"] if v["net"] in nets]
while True:
    def held(x, y, l, net, me):
        if any(p["net"] == net and l in (p["layers"] + ([2] if p["th"] else [])) and inside(x, y, p["poly"]) for p in pads): return True
        if any(v["net"] == net and math.hypot(v["x"] - x, v["y"] - y) < 0.25 for v in vi): return True
        return any(o is not me and o["net"] == net and o["l"] == l and seg(x, y, o) < EPS for o in tr)
    k = [t for t in tr if held(t["x1"], t["y1"], t["l"], t["net"], t) and held(t["x2"], t["y2"], t["l"], t["net"], t)]

    def used(v):
        ls = {t["l"] for t in k if t["net"] == v["net"] and seg(v["x"], v["y"], t) < 0.25}
        for p in pads:
            if p["net"] == v["net"] and inside(v["x"], v["y"], p["poly"]): ls |= set(p["layers"])
        return v["net"] in PLANES or len(ls) >= 2   # las de masa y 3V3 cosen los planos: se quedan
    kv = [v for v in vi if used(v)]
    if len(k) == len(tr) and len(kv) == len(vi): break
    tr, vi = k, kv
R["tracks"], R["vias"] = tr, vi
json.dump(R, open(JO, "w"), separators=(",", ":"))
print("pistas %d -> %d, vias %d -> %d" % (n0[0], len(tr), n0[1], len(vi)))
