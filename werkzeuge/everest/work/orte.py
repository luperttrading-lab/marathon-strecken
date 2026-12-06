# Orte entlang der Linie alle 100 Linienmeter -> orte2026.json [[Linienmeter, "Tal, Ort"], …]. In OSM gibt es keine Gemeinden auf der
# Strecke (alles liegt in der Landgemeinde Khumbu Pasang Lhamu und im Sagarmatha-Nationalpark); vorne steht deshalb das Tal: Khumbu-Tal
# (Basislager bis über Pheriche), Imja-Tal (ab Dingboche bis Deboche), Dudh-Koshi-Tal (ab Tengboche). Orte aus OSM (place=*, Schreibweise
# wie in den Reiseführern), höchstens so weit neben der Linie wie angegeben; Bibre ist in OSM nicht eingetragen und steht an der Wende der
# Schleife (nach dem Text des Veranstalters „loop at Bibre“). Das Ziel liegt am Hügel über Namche beim Sherpa-Kulturmuseum.
import json
import numpy as np
from geo import utm
L = json.load(open("linie.json")); P = np.array(L["pts"]); d = np.array(L["d"])
wp = {n: m for n, m, *_ in L["wegpunkte"]}
x, y = utm(P[:, 0], P[:, 1]); Q = np.c_[x, y]
ORTE = [  # Name, lat, lon, Umkreis in m (OSM-Knoten; Schreibweise)
    ("Everest Base Camp", 27.9996646, 86.8487946, 350), ("Gorak Shep", 27.980675, 86.828926, 300), ("Lobuche", 27.948093, 86.8100975, 300),
    ("Thukla", 27.9237135, 86.8055133, 250), ("Dingboche", 27.8935203, 86.8309364, 450), ("Churo", 27.8797017, 86.8146046, 250),
    ("Shomare", 27.8677387, 86.8053944, 300), ("Pangboche", 27.855783, 86.790169, 450), ("Millingo", 27.8459167, 86.7780684, 250),
    ("Deboche", 27.8418673, 86.773517, 300), ("Deboche", 27.8397093, 86.7704098, 300), ("Tengboche", 27.8358088, 86.7646093, 350),
    ("Phunki Tenga", 27.8318289, 86.7464264, 300), ("Tashinga", 27.8312685, 86.7407826, 200), ("Lawi Schyasa", 27.8296075, 86.7387637, 250),
    ("Sanasa", 27.8254057, 86.7304167, 200), ("Kyangjuma", 27.8230283, 86.731111, 250), ("Namche Bazar", 27.8041662, 86.7097956, 650)]
def tal(lm):
    if lm < wp["Dingboche"]: return "Khumbu-Tal"
    if lm < wp["Tengboche"]: return "Imja-Tal"
    return "Dudh-Koshi-Tal"
out = []
for lm in np.arange(0, d[-1] + 1, 100.0):
    i = int(np.searchsorted(d, lm)); i = min(i, len(Q) - 1); p = Q[i]
    best = None
    for n, la, lo, r in ORTE:
        dd = float(np.hypot(*(np.r_[utm(la, lo)] - p)))
        if dd <= r and (best is None or dd < best[1]): best = (n, dd)
    if abs(lm - wp["Wende Bibre"]) <= 500: best = ("Bibre", 0)
    out.append([float(lm), tal(lm) + (", " + best[0] if best else "")])
json.dump(out, open("orte2026.json", "w"), ensure_ascii=False)
vor = None
for lm, q in out:
    if q != vor: print(f"{lm:7.0f} {q}"); vor = q
