# Linie der Strecke aus OSM-Wegen -> linie.json {"pts": [[lat, lon], …], "d": [laufende Länge in m, UTM 45N], "info": [OSM-Weg des Stücks bis zu diesem Punkt, None am Start],
# "wegpunkte": [[Name, Linienmeter], …]}.
#
# Eine GPX-Datei gibt es nur bei AllTrails mit Konto („Everest Marathon - 42KM“, Liste „Everest Marathon's Custom routes“; nicht
# angemeldet, nichts heruntergeladen). Der Veranstalter bindet die AllTrails-Karte aber öffentlich auf seiner Seite ein; ihre
# Bildschirmfotos (../dl/alltrails/, at_georef.py) dienen wie ein Streckenplan: Welche Pfade, wo die Schleife bei Bibre wendet, Start und
# Ziel (die Karte zeigt beim Darüberfahren am Start „28.00546, 86.85812“ und am Ziel „27.80499, 86.71356“). Die Linie selbst besteht aus
# OSM-Wegen: zwischen Wegpunkten der kürzeste Weg im OSM-Netz der Fußwege (path, footway, steps, …), die Wegpunkte so gewählt, dass die
# Linie der AllTrails-Linie folgt (Überlagerung mit at_georef.ueberlagern geprüft).
# Text des Veranstalters: „The trails of the 42.195 km Marathon descend through Gorakshep and head down towards Dingboche where runners will
# make a loop at Bibre. From there, the tracks will descend to Namche via Kyanjuma.“
import json, heapq, sys
import numpy as np
from geo import utm, wgs, laenge, osm
N, W, _ = osm()
ART = {"path", "footway", "steps", "pedestrian", "track", "unclassified", "residential", "service", "bridleway"}
def zulaessig(tg):
    return tg.get("highway") in ART and tg.get("name") != "Southwest Ridge Route" and tg.get("access") not in ("no", "private")
XY, ADJ, EDGE = {}, {}, {}
for wid, (tg, refs) in W.items():
    if not zulaessig(tg): continue
    refs = [r for r in refs if r in N]
    for r in refs:
        if r not in XY: x, y = utm(*N[r]); XY[r] = np.array([float(x), float(y)]); ADJ[r] = []
    for a, b in zip(refs[:-1], refs[1:]):
        if a == b: continue
        L = float(np.hypot(*(XY[a] - XY[b])))
        EDGE[(a, b)] = EDGE[(b, a)] = (L, int(wid))
        ADJ[a].append(b); ADJ[b].append(a)
KN = np.array(list(XY)); KXY = np.array([XY[k] for k in KN])
def dijkstra(a, b, meiden=()):
    dist = {a: 0.0}; vor = {}; h = [(0.0, a)]
    while h:
        c, u = heapq.heappop(h)
        if u == b: break
        if c > dist.get(u, 1e18): continue
        for v in ADJ[u]:
            L, wid = EDGE[(u, v)]
            nc = c + L * (50.0 if wid in meiden else 1.0)
            if nc < dist.get(v, 1e18): dist[v] = nc; vor[v] = u; heapq.heappush(h, (nc, v))
    weg = [b]
    while weg[-1] != a: weg.append(vor[weg[-1]])
    return weg[::-1]
def knoten(la, lo):
    p = np.r_[utm(la, lo)]; i = int(np.argmin(np.hypot(*(KXY - p).T))); return int(KN[i]), float(np.hypot(*(KXY[i] - p)))
# Wegpunkte (lat, lon) in der Reihenfolge der Strecke; Herkunft im Kommentar. „AT“ = auf der AllTrails-Linie abgelesen (at_georef.py).
START = (28.00546, 86.85812)          # Startmarker der AllTrails-Karte (Tooltip), auf dem Gletscher nordöstlich des Lagers
ZIEL = (27.80499, 86.71356)           # Zielmarker der AllTrails-Karte (Tooltip), Namche, beim Hügel des Nationalpark-Hauptquartiers
WEG = [
    ("Gorak Shep", 27.98068, 86.82893),          # OSM place
    ("Lobuche", 27.94809, 86.81010),             # OSM place
    ("Thukla", 27.92317, 86.80748),              # AT (Brücke über den Bach von Thukla)
    ("Hangweg nach Dingboche", 27.90357, 86.81987),   # AT: oberer Weg östlich über Pheriche, nicht durch Pheriche
    ("Dingboche", 27.89320, 86.82688),           # AT: Einmündung in Dingboche (Westrand)
    ("Abzweig Dingboche Ost", 27.89406, 86.83152),    # AT: hier zweigt der Rückweg nach Süden ab
    ("Schleife hin (oberer Weg)", 27.89644, 86.83715),  # AT: Pfeile → auf dem oberen der beiden Wege
    ("Wende Bibre", 27.89867, 86.85038),         # AT: Ende der Schleife am Weg nach Chhukhung (wird auf den Weg gelegt)
    ("Schleife zurück (unterer Weg)", 27.89576, 86.83682),  # AT: Pfeile ← auf dem unteren Weg
    ("Abzweig Dingboche Ost ", 27.89406, 86.83152),
    ("Churo", 27.88063, 86.81497),               # AT
    ("Pangboche", 27.85381, 86.78946),           # AT (unteres Pangboche, Hauptweg)
    ("Pangboche West", 27.85092, 86.78098),      # AT
    ("Imja Khola", 27.84718, 86.77902),          # AT: nach der Brücke
    ("Deboche", 27.84025, 86.77250),             # AT
    ("Tengboche", 27.83622, 86.76533),           # AT
    ("Abstieg Tengboche", 27.83518, 86.75424),   # AT
    ("Phunki Tenga", 27.83218, 86.74510),        # AT (Brücke über den Dudh Koshi)
    ("Lawi Schyasa", 27.82951, 86.73774),        # AT
    ("Abzweig Kyangjuma", 27.82493, 86.72911),   # AT: oberer Wegknoten nördlich von Kyangjuma
    ("Kyangjuma", 27.82319, 86.73133),           # AT
    ("Hangweg nach Namche", 27.81315, 86.72763), # AT
]
WENDE = "Wende Bibre"
def kante(la, lo):
    """Nächste Kante zum Punkt: (u, v, Fußpunkt UTM, Abstand)."""
    p = np.r_[utm(la, lo)]; best = None
    for (u, v), (L, wid) in EDGE.items():
        if u > v: continue
        a, b = XY[u], XY[v]; t = float(np.clip(np.dot(p - a, b - a) / max(L * L, 1e-9), 0, 1)); q = a + (b - a) * t
        d = float(np.hypot(*(p - q)))
        if best is None or d < best[3]: best = (u, v, q, d)
    return best
# Am Start (Gletscher, Zeltlager) hat OSM nur einen Pfad südlich am Lager vorbei, die AllTrails-Linie liegt bis 100 m daneben nördlich
# davon (Lager und Weg verschieben sich jedes Jahr auf dem Eis). Dort gilt die nachgezeichnete AllTrails-Linie (at_linie.py ->
# start_alltrails.json, vom Startmarker bis dorthin, wo sie den OSM-Weg nach Gorak Shep erreicht, 1,6 km).
STARTLINIE = json.load(open("start_alltrails.json"))["pts"]
def bauen():
    pts, info, marken = [], [], []
    for la, lo in STARTLINIE: pts.append(np.r_[utm(la, lo)]); info.append(None)
    marken.append(("Start", 0))
    sk, sd = knoten(*STARTLINIE[-1]); pts.append(XY[sk]); info.append(None)
    akt = sk
    for n, la, lo in WEG:
        if n == WENDE:
            u, v, q, d = kante(la, lo)
            tu, tv = dijkstra(akt, u), dijkstra(akt, v)
            lu, lv = (laenge(np.array([XY[k] for k in t]))[-1] for t in (tu, tv))
            t, nah = (tu, u) if lu <= lv else (tv, v)
            for a, b in zip(t[:-1], t[1:]): pts.append(XY[b]); info.append(EDGE[(a, b)][1])
            wid = EDGE[(u, v)][1]; pts.append(q); info.append(wid); marken.append((n, len(pts) - 1, round(d, 1)))
            pts.append(XY[nah]); info.append(wid); akt = nah; continue
        k, d = knoten(la, lo)
        if k != akt:
            t = dijkstra(akt, k)
            for a, b in zip(t[:-1], t[1:]): pts.append(XY[b]); info.append(EDGE[(a, b)][1])
        marken.append((n.strip(), len(pts) - 1, round(d, 1))); akt = k
    zk, zd = knoten(*ZIEL)
    t = dijkstra(akt, zk)
    for a, b in zip(t[:-1], t[1:]): pts.append(XY[b]); info.append(EDGE[(a, b)][1])
    if zd > 5: pts.append(np.r_[utm(*ZIEL)]); info.append(None)
    marken.append(("Ziel", len(pts) - 1, round(zd, 1)))
    return np.array(pts), info, marken, sd
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "knoten":
        for n, la, lo in WEG: print(n, knoten(la, lo))
        sys.exit()
    pts, info, marken, sd = bauen()
    # Je Punkt: Weg des Stücks davor und Name eines Wegpunkts. Doppelte Punkte und kurze Stiche hin und zurück entfernen (ein Wegpunkt
    # liegt neben dem Hauptweg auf einem Seitenweg: Thukla 58 m, Abzweig Dingboche Ost 8 m, Churo 12 m); nur die Wende bei Bibre bleibt.
    P = [list(p) for p in pts]; I = list(info); M = [[] for _ in P]   # I[i] = Weg des Stücks bis Punkt i
    for m in marken: M[m[1]].append(m)
    def weg(i):
        for m in M[i]: M[i - 1].append(m)
        del P[i], I[i], M[i]
    i = 1
    while i < len(P):
        if np.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]) < 0.01: weg(i); continue
        i += 1
    geaendert = True
    while geaendert:
        geaendert = False
        for i in range(1, len(P) - 1):
            if any(m[0] == WENDE for m in M[i]): continue
            if np.hypot(P[i + 1][0] - P[i - 1][0], P[i + 1][1] - P[i - 1][1]) < 0.01:
                print(f"  Stich entfernt: {np.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]):.0f} m bei", [m[0] for m in M[i] + M[i - 1]])
                weg(i + 1); weg(i); geaendert = True; break
    pts = np.array(P); info = I
    d = laenge(pts); lat, lon = wgs(pts[:, 0], pts[:, 1])
    wp = [[m[0].strip(), round(float(d[i]), 1)] + list(m[2:]) for i in range(len(M)) for m in M[i]]
    json.dump({"pts": np.c_[lat, lon].round(7).tolist(), "d": d.round(2).tolist(), "info": info, "wegpunkte": wp},
              open("linie.json", "w"), ensure_ascii=False)
    print(f"Startstück AllTrails endet {sd:.0f} m vom nächsten Wegknoten; Linie {d[-1]:.1f} m, {len(pts)} Punkte")
    vor = 0.0
    for m in wp:
        print(f"  {m[0]:32s} {m[1]:8.0f} m  (+{m[1] - vor:6.0f})  Wegpunkt {m[2] if len(m) > 2 else 0:5.1f} m neben dem Netz"); vor = m[1]
