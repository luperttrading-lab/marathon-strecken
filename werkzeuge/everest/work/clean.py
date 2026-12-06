# Höhen bereinigen -> clean.json {"k": offizielle Meter, "h": Höhe, "raw": Modell, "regions": [{a, b, art, name}]}.
# Grundlage: FABDEM V1-2 entlang der Linie (dgm.py, alle 10 Linienmeter; Wahl siehe vergleich.py und UEBERGABE.md).
# 1. Brücken (bruecken.py: OSM bridge=yes auf der Linie): Das 30-m-Modell zeigt dort Fluss und Schlucht, nicht das Deck. Deck = Gerade
#    zwischen den Modellhöhen 5 m vor und hinter der Brücke (Hängebrücken hängen in der Mitte etwas durch; das bleibt unberücksichtigt).
#    Nur die beiden großen Brücken (ab 20 m) gelten als geschätzt und sind schraffiert: über die Imja Khola bei Deboche und die
#    Hängebrücke über den Dudh Koshi bei Phunki Tenga; die drei Stege (6–13 m) ändern die Höhe um weniger als 1 m.
# 2. Glättung für Bergpfade: Das 30-m-Raster mittelt am Hang über Höhenunterschiede von 10–20 m quer zum Weg; liegt die Linie (OSM-Pfad)
#    ein paar Meter neben dem echten Weg, springt die Höhe. Das gibt kurze Wellen, die es nicht gibt (Summe der Anstiege Punkt für Punkt
#    1800 m statt rund 800 m mit 200-m-Fenster; Copernicus und SRTM widersprechen sich in diesen kurzen Wellen). Deshalb lokal
#    gewichtete Ausgleichsgerade über ±100 m (LOWESS, Tricube, zwei Runden Bisquare gegen Ausreißer): Gleichmäßige Steigungen bleiben
#    erhalten, Buckel unter etwa 150 m Länge werden gedämpft. Vergleich der Glättungen in UEBERGABE.md.
import json, sys
import numpy as np
from common import official
WAHL = "fabdem"; HALB = int(sys.argv[1]) if len(sys.argv) > 1 else 10      # ±100 m
V = json.load(open("dgm_vergleich.json")); s = np.array(V["s"]); raw = np.array(V[WAHL])
h = raw.copy(); regions = []
NAMEN = {36859189: "Brücke über die Imja Khola", 37711631: "Hängebrücke über den Dudh Koshi"}
fest = np.zeros(len(s), bool)
for a, b, w, tg in json.load(open("bruecken.json")):
    a0, b0 = a - 5, b + 5; m = (s > a0) & (s < b0)
    ha, hb = np.interp(a0, s, raw), np.interp(b0, s, raw)
    h[m] = ha + (hb - ha) * (s[m] - a0) / (b0 - a0)
    print(f"Brücke {w} ({tg.get('bridge:structure', 'Brücke')}): Linienmeter {a:.0f}–{b:.0f}, {b - a:.0f} m, Deck {ha:.1f} → {hb:.1f} m, Modell darunter min {raw[m].min():.1f} m")
    if b - a >= 20:
        regions.append({"a": float(official(a0)), "b": float(official(b0)), "art": "Brücke geschätzt", "name": NAMEN.get(w, "Brücke")}); fest[m] = True
def lowess(y, half, runden=2):
    n = len(y); idx = np.arange(n); out = np.empty(n); rw = np.ones(n)
    for it in range(runden + 1):
        for i in range(n):
            a, b = max(0, i - half), min(n, i + half + 1); xx = idx[a:b] - i
            w = (1 - (np.abs(xx) / (half + 1)) ** 3) ** 3 * rw[a:b]
            sw = w.sum(); mx = (w * xx).sum() / sw; my = (w * y[a:b]).sum() / sw
            vx = (w * (xx - mx) ** 2).sum()
            beta = (w * (xx - mx) * (y[a:b] - my)).sum() / vx if vx > 0 else 0.0
            out[i] = my - beta * mx
        if it < runden:
            r = y - out; mad = np.median(np.abs(r)) or 1e-6; u = np.clip(r / (6 * mad), -1, 1); rw = (1 - u ** 2) ** 2
    return out
hg = lowess(h, HALB)
hg[fest] = h[fest]          # Brückendeck als Gerade behalten
print(f"Glättung ±{HALB * 10} m: Abweichung vom Modell Median {np.median(np.abs(hg - raw)):.2f} m, 90 % bis {np.percentile(np.abs(hg - raw), 90):.2f} m,"
      f" höchstens {np.abs(hg - raw).max():.1f} m bei km {official(s[np.argmax(np.abs(hg - raw))]) / 1000:.2f}")
json.dump({"k": official(s).round(2).tolist(), "h": hg.round(2).tolist(), "raw": raw.round(2).tolist(), "regions": regions},
          open("clean.json", "w"))
