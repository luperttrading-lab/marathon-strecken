# OSM-Wege im Gebiet der Strecke -> ../dl/osm_netz.json ({"ways": {id: [tags, [knoten…]]}, "nodes": {id: [lat, lon]}, "punkte": …}:
# alle Wege mit highway sowie Bahn- und Wasserwege, Gletscher, Moränen und Brücken, dazu Knoten mit Tags (Orte, Lodges, Gipfel, ele).
# Overpass war am 06.12.2026 aus dieser Umgebung nicht erreichbar (overpass-api.de: keine Verbindung); deshalb wie in Shanghai über die
# OSM-API (api.openstreetmap.org/api/0.6/map) in Rechtecken von 0,01° (gut 1,1 × 1,0 km; im Khumbu wenige Knoten je Rechteck), eine
# Abfrage je Sekunde, Rohantworten in ../dl/osmapi/.
# Eine GPX-Datei gibt es nur bei AllTrails mit Konto (nicht benutzt, siehe UEBERGABE.md); das Gebiet folgt deshalb beim ersten Lauf einer
# groben Linie durch bekannte Orte der Strecke (KORRIDOR, 2 km nach jeder Seite), danach – sobald linie.py die Linie gebaut hat – der
# Linie selbst (500 m nach jeder Seite).
import json, os, time, urllib.request, xml.etree.ElementTree as ET
import numpy as np
CACHE = "../dl/osmapi"; os.makedirs(CACHE, exist_ok=True)
S = 0.01
# grob (lat, lon): Khumbu-Eisfall, Basislager, Gorak Shep, Lobuche, Thukla, Dingboche, Bibre (Richtung Chhukhung), Dingboche, Orsho,
# Shomare, Pangboche, Deboche, Tengboche, Phunki Tenga, Sanasa, Kyangjuma, Namche Bazar
KORRIDOR = [(28.006, 86.862), (28.0026, 86.8528), (27.9806, 86.8290), (27.9486, 86.8106), (27.9166, 86.8200), (27.8925, 86.8310),
            (27.900, 86.862), (27.8925, 86.8310), (27.875, 86.818), (27.866, 86.805), (27.8573, 86.7940), (27.840, 86.770),
            (27.8363, 86.7641), (27.831, 86.749), (27.826, 86.735), (27.8235, 86.7305), (27.8050, 86.7135)]
if os.path.exists("linie.json"):
    L = json.load(open("linie.json")); pts = np.array([[p[0], p[1]] for p in L["pts"]]); puf = 500.0
else:
    k = np.array(KORRIDOR); pts = np.vstack([k[i] + (k[i + 1] - k[i]) * f for i in range(len(k) - 1) for f in np.linspace(0, 1, 60)]); puf = 2000.0
dla = puf / 111320; dlo = puf / (111320 * np.cos(np.radians(27.9)))
KS = set()
for a, b in pts:
    for da in np.linspace(-dla, dla, 5):
        for db in np.linspace(-dlo, dlo, 5): KS.add((int(np.floor((a + da) / S)), int(np.floor((b + db) / S))))
KS = sorted(KS)
print(len(KS), "Rechtecke", flush=True)
knoten, wege, punkte = {}, {}, {}
for n, (i, j) in enumerate(KS):
    f = f"{CACHE}/t_{i}_{j}.xml"
    if not os.path.exists(f) or os.path.getsize(f) < 100:
        bb = (j * S, i * S, (j + 1) * S, (i + 1) * S)
        url = "https://api.openstreetmap.org/api/0.6/map?bbox=" + ",".join(f"{v:.4f}" for v in bb)
        for att in range(5):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "MarathonProfil/1.0 (private, non-commercial, one-time download)"})
                data = urllib.request.urlopen(req, timeout=180).read(); open(f, "wb").write(data); break
            except Exception as e: print("  Fehler", n, e, flush=True); time.sleep(5 + 10 * att)
        time.sleep(1)
    r = ET.parse(f).getroot()
    for nd in r.iter("node"):
        k = int(nd.get("id")); knoten[k] = (float(nd.get("lat")), float(nd.get("lon")))
        tg = {t.get("k"): t.get("v") for t in nd.iter("tag")}
        if tg and any(x in tg for x in ("highway", "ele", "name", "tourism", "natural", "bridge", "amenity", "place")):
            punkte[k] = [tg, knoten[k]]
    for w in r.iter("way"):
        tg = {t.get("k"): t.get("v") for t in w.iter("tag")}
        refs = [int(x.get("ref")) for x in w.iter("nd")]
        if any(x in tg for x in ("highway", "railway", "waterway", "bridge")) or tg.get("natural") in ("water", "glacier") \
                or tg.get("man_made") == "bridge" or tg.get("place") or tg.get("tourism") or tg.get("building") and tg.get("name"):
            wege[int(w.get("id"))] = (tg, refs)
    if n % 25 == 0: print(f"{n}/{len(KS)}: {len(wege)} Wege", flush=True)
benutzt = {k for _, refs in wege.values() for k in refs}
json.dump({"ways": {str(k): v for k, v in wege.items()}, "nodes": {str(k): knoten[k] for k in benutzt if k in knoten},
           "punkte": {str(k): v for k, v in punkte.items()}}, open("../dl/osm_netz.json", "w"), ensure_ascii=False)
print(len(wege), "Wege,", len(benutzt), "Knoten,", len(punkte), "Punkte mit Tags")
