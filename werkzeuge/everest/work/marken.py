# Nur Abgleich: Kilometer und Höhe der Linie an den Orten der Liste des Veranstalters (Höhenbild „Full Marathon Elevation Chart“ auf
# everestmarathon.com, ../dl/bilder/hoehenbild_42.png; dieselben Zahlen auf en.wikipedia.org „Everest Marathon“) -> Tabelle.
# Ort auf der Linie = nächster Linienpunkt zum OSM-Ort (bei Orten neben dem Weg: Abstand in der Spalte „neben“). Bei der Schleife steht
# „Bibre Loop 21,5 km“ im Bild am Ende des Bogens; hier beide Stellen: Wende und Rückkehr zum Abzweig in Dingboche.
import json
import numpy as np
from geo import utm
from common import official
L = json.load(open("linie.json")); P = np.array(L["pts"]); d = np.array(L["d"])
V = json.load(open("dgm_vergleich.json")); s = np.array(V["s"])
x, y = utm(P[:, 0], P[:, 1]); Q = np.c_[x, y]
wp = {n: m for n, m, *_ in L["wegpunkte"]}
VER = [("Start (Khumbu-Eisfall)", 0, 5356, ("pt", 0.0)), ("Everest Base Camp (OSM-Lager)", None, None, (27.9996646, 86.8487946)),
       ("Gorak Shep", 4.6, 5170, (27.980675, 86.828926)), ("Lobuche", 9.6, 4940, (27.948093, 86.8100975)),
       ("Thukla", 12.3, 4612, (27.9237135, 86.8055133)), ("Dingboche", 17.3, 4359, (27.8935203, 86.8309364, "hin")),
       ("Wende Bibre", None, None, ("wp", "Wende Bibre")), ("Bibre Loop (zurück am Abzweig)", 21.5, 4349, ("wp2", "Abzweig Dingboche Ost")),
       ("Pangboche", 27.5, 4012, (27.855783, 86.790169)), ("Tengboche", 32.6, 3868, (27.8358088, 86.7646093)),
       ("Phunki Tenga (Brücke)", None, None, ("min", 0)), ("Laubisasa (Lawi Schyasa)", 36.1, 3439, (27.8296075, 86.7387637)),
       ("Kyangjuma", 37.6, 3650, (27.8230283, 86.731111)), ("Namche (Ziel)", 42.195, 3440, ("pt", -1))]
def zeile(name, km, h, wo, modell="cop30"):
    neben = 0.0
    if wo[0] == "pt": i = 0 if wo[1] == 0 else len(d) - 1; lm = d[i]
    elif wo[0] == "wp": lm = wp[wo[1]]
    elif wo[0] == "wp2": lm = [m for n, m, *_ in L["wegpunkte"] if n == wo[1]][-1]
    elif wo[0] == "min":
        a = np.array(V[modell]); j = np.nanargmin(a); lm = s[j]
    else:
        p = np.r_[utm(*wo[:2])]; dd = np.hypot(*(Q - p).T)
        if len(wo) > 2: dd = np.where(d < wp["Wende Bibre"], dd, np.inf)     # erster Durchgang (Dingboche liegt zweimal an der Linie)
        i = int(np.argmin(dd)); lm = d[i]; neben = dd[i]
    hm = {m: float(np.interp(lm, s, V[m])) for m in ("cop30", "fabdem", "srtm")}
    C = json.load(open("clean.json")); hm["app"] = float(np.interp(float(official(lm)), C["k"], C["h"]))
    return name, float(official(lm)) / 1000, km, hm, h, neben, lm
if __name__ == "__main__":
    print("| Ort | km hier | km Veranstalter | Höhe App | FABDEM roh | Copernicus | SRTM | Höhe Veranstalter | Ort neben der Linie |")
    print("|---|---|---|---|---|---|---|---|---|")
    for v in VER:
        n, k, kv, hm, hv, neben, lm = zeile(*v)
        print(f"| {n} | {k:.1f} | {'' if kv is None else str(kv).replace('.', ',')} | {hm['app']:.0f} | {hm['fabdem']:.0f} | {hm['cop30']:.0f} | "
              f"{hm['srtm']:.0f} | {'' if hv is None else hv} | {neben:.0f} m |".replace(".", ",", 1))
