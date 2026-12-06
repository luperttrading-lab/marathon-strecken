# Brücken auf der Linie: Stücke der Linie, deren beide Enden Knoten eines OSM-Wegs mit bridge=* sind (nach Knoten, nicht nach dem Weg je
# Stück: Auf manchen Brücken liegen zwei Wege übereinander) -> bruecken.json [[Linienmeter von, bis, OSM-Weg, Tags], …]
import json
import numpy as np
from geo import osm, utm
N, W, _ = osm()
L = json.load(open("linie.json")); P = np.array(L["pts"]); d = np.array(L["d"])
knoten_lage = {}
for k, ll in N.items(): knoten_lage[(round(ll[0], 7), round(ll[1], 7))] = k
idx = [knoten_lage.get((round(p[0], 7), round(p[1], 7))) for p in P]
bw = {}
for wid, (tg, refs) in W.items():
    if tg.get("bridge") not in (None, "no") and "highway" in tg:
        for a, b in zip(refs[:-1], refs[1:]): bw[frozenset((a, b))] = wid
out = []
for i in range(len(P) - 1):
    w = bw.get(frozenset((idx[i], idx[i + 1]))) if idx[i] and idx[i + 1] else None
    if w is None: continue
    if out and out[-1][2] == w and abs(out[-1][1] - d[i]) < 1: out[-1][1] = float(d[i + 1])
    else: out.append([float(d[i]), float(d[i + 1]), int(w), W[w][0]])
if __name__ == "__main__":
    from common import official
    V = json.load(open("dgm_vergleich.json")); s = np.array(V["s"]); c = np.array(V["cop30"])
    for a, b, w, tg in out:
        m = (s >= a - 60) & (s <= b + 60); inn = (s > a) & (s < b)
        print(f"Weg {w}: km {official(a)/1000:6.3f}–{official(b)/1000:6.3f}, {b - a:4.0f} m, Modell an den Enden {np.interp(a, s, c):7.1f}/{np.interp(b, s, c):7.1f},"
              f" innen min {c[inn].min() if inn.any() else float('nan'):7.1f}, ±60 m min {c[m].min():7.1f}  {tg.get('bridge:structure', '')}")
    json.dump(out, open("bruecken.json", "w"), ensure_ascii=False)
