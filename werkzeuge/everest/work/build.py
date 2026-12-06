# Höhen im 10-m-Raster, Wege, Orte, Marken und geschätzte Stücke -> data.json (geht als const D in everest/index.html).
# Muster: werkzeuge/zermatt/work/build.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json, numpy as np
from common import official, gpx_of
L = 42195.0; STEP = 10
c = json.load(open("clean.json"))
k = np.array(c["k"]); hc = np.array(c["h"])
grid = np.arange(0, 42200 + 1, STEP, dtype=float)
hg = np.interp(np.minimum(grid, L), k, hc)
hm = hg.copy()                                   # gleitender Median über 3 Punkte (30 m), wie bei den anderen Strecken
for i in range(1, len(hg) - 1): hm[i] = np.median(hg[i-1:i+2])
# Wege: In OSM hat auf der ganzen Strecke kein Weg einen Namen. Sie heißen nach ihrer Art (OSM-Tags des Wegs unter der Linie):
# „Bergweg“ (path mit sac_scale ab mountain_hiking: Basislager bis Lobuche über Moräne und Gletscherrand), „Wanderweg“ (übrige Pfade, der
# breite Trekkingweg), „Treppe“ (steps), „Fußweg“ (footway in Gorak Shep), „Hängebrücke“ (bridge:structure=simple-suspension),
# „Brücke“. Am Start (auf dem Gletscher, Linie nach der AllTrails-Karte, ohne OSM-Weg): „Khumbu-Gletscher“. Kurze Stücke unter 80 m gehen
# im Vorgänger auf (außer der Hängebrücke bei Phunki Tenga, 83 m); Orte (orte2026.json, alle 100 m) unter 300 m dem Vorgänger zugeschlagen.
G = json.load(open("linie.json")); gd = np.array(G["d"]); info = G["info"]
W = json.load(open("../dl/osm_netz.json"))["ways"]
orte = json.load(open("orte2026.json"))
def art(wid):
    if wid is None: return "Khumbu-Gletscher"
    tg = W[str(wid)][0]; hw = tg.get("highway")
    if tg.get("bridge") not in (None, "no"): return "Hängebrücke" if tg.get("bridge:structure") == "simple-suspension" else "Brücke"
    if hw == "steps": return "Treppe"
    if hw == "footway": return "Fußweg"
    return "Bergweg" if tg.get("sac_scale", "hiking") not in ("hiking",) else "Wanderweg"
def strasse(x):                                   # x in Linienmetern
    i = int(np.searchsorted(gd, x, side="left")); i = min(max(i, 1), len(gd) - 1)
    return art(info[i])
gx = gpx_of(np.minimum(grid, L))
roads = [strasse(x) for x in gx]
qs = [orte[min(len(orte) - 1, int(round(x / 100)))][1] for x in gx]
def glaetten(v, mind, ausser=()):
    for i in range(1, len(v)): v[i] = v[i] or v[i - 1]
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[j + 1] == v[i]: j += 1
        if i > 0 and (j + 1 - i) * STEP < mind and v[i] not in ausser: v[i:j + 1] = [v[i - 1]] * (j + 1 - i)
        i = j + 1
    for i in range(len(v) - 2, -1, -1): v[i] = v[i] or v[i + 1]
    return v
roads = glaetten(roads, 80, ausser=("Hängebrücke",))
qs = glaetten(qs, 300)
wechsel = [i for i in range(1, len(roads)) if roads[i] != roads[i - 1]]
for i in [i for i in range(1, len(qs)) if qs[i] != qs[i - 1]]:
    w = min(wechsel, key=lambda j: abs(j - i), default=None)
    if w is not None and 0 < abs(w - i) <= 10:
        if w > i: qs[i:w] = [qs[i - 1]] * (w - i)
        else: qs[w:i] = [qs[i]] * (i - w)
segs, prev = [], None
for x, road, q in zip(grid, roads, qs):
    if x > L: break
    if (road, q) != prev: segs.append([round(x), road, q]); prev = (road, q)
segs[0][0] = 0
# Geschätzte Stücke (schraffiert, clean.py): die beiden großen Brücken; das Modell misst darunter Fluss und Schlucht.
bridges = [{"a": round(r["a"]), "b": round(r["b"]), "name": r["name"], "kind": "Brücke"} for r in c["regions"] if r["art"] == "Brücke geschätzt"]
bridges.sort(key=lambda b: b["a"])
# Marken: Verpflegung und Kontrollpunkte veröffentlicht der Veranstalter nicht (gesucht: Seiten „Full Marathon“, „Marathon Essentials“,
# Pakete, Ergebnisse; nur „Cut-Off“ in Tengboche um 16 Uhr). Deshalb nur die Halbmarathon-Marke; der Halbmarathon selbst startet in
# Dingboche („exactly on the half point of the Full Marathon“), hier am Ende der Schleife.
marks = [{"k": 21098, "s": "Halbmarathon", "c": "half", "n": "Halbmarathon (hier startet der Halbmarathon des Veranstalters, Dingboche)"}]
data = {"len": L, "step": STEP, "h": [int(round(v * 100)) for v in hm], "streets": segs, "marks": marks, "bridges": bridges}
json.dump(data, open("data.json", "w"), ensure_ascii=False, separators=(",", ":"))
# Kontrollen
def at(x): return float(np.interp(x, grid, hm))
def asc(w):
    xs = grid[grid <= L]; gr = np.array([(at(min(x + w/2, L)) - at(max(x - w/2, 0))) / (min(x + w/2, L) - max(x - w/2, 0)) for x in xs])
    dh = (gr[1:] + gr[:-1]) / 2 * STEP
    return dh[dh > 0].sum(), -dh[dh < 0].sum(), np.abs(gr).max() * 100, xs[np.argmax(gr)], gr.min()*100, xs[np.argmin(gr)], gr.max()*100, gr, xs
for w in (50, 100, 200, 1000):
    u, d_, gabs, xmax, gmin, xmin, gmax, gr, xs = asc(w)
    print(f"Fenster {w:5d} m: ↑ {u:6.1f} m  ↓ {d_:6.1f} m  steilste bergauf {gmax:4.1f} % bei km {xmax/1000:.2f}, bergab {gmin:5.1f} % bei km {xmin/1000:.2f}")
    if w == 200:
        for thr in (0.10, 0.15, 0.20, 0.25):
            print(f"   über {thr * 100:.0f} %: {(gr > thr).sum() * STEP / 1000:.2f} km bergauf, {(gr < -thr).sum() * STEP / 1000:.2f} km bergab")
        # steilste Stellen (lokale Extrema über 200 m, mindestens 1 km auseinander)
        for vz, name in ((1, "bergauf"), (-1, "bergab")):
            g2 = gr * vz; best = []
            for i in np.argsort(-g2):
                if g2[i] <= 0.08 or len(best) >= 5: break
                if all(abs(xs[i] - xs[j]) > 1000 for j in best): best.append(i)
            print(f"   steilste {name}:", ", ".join(f"{gr[i] * 100:+.1f} % bei km {xs[i] / 1000:.2f}" for i in best))
raw = np.array(c["raw"]); kr = np.array(c["k"]); sel = kr <= L
roh = round(np.clip(np.diff(hc[sel]), 0, None).sum())
open("rohdaten.txt", "w").write(str(roh))
print("Rohdaten Punkt für Punkt (bereinigt, ohne Messfenster) ↑", roh, "m ↓", round(-np.clip(np.diff(hc[sel]), None, 0).sum()), "m; Modell ohne Bereinigung ↑",
      round(np.clip(np.diff(raw[sel]), 0, None).sum(), 1), "m")
print("Höhe min/max", round(hm.min(), 1), round(hm.max(), 1), "bei km", grid[np.argmin(hm)]/1000, grid[np.argmax(hm)]/1000, "Start", round(at(0), 1), "Ziel", round(at(L), 1))
xs = grid[grid <= L]; print("mittlere Höhe (über die Strecke)", round(float(np.mean([at(x) for x in xs])), 1), "m")
print("Straßenabschnitte", len(segs), "Marken", len(marks), "geschätzte Stücke", len(bridges))
for sg in segs: print("  ", sg)
for b in bridges: print("  ", b)
