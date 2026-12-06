# Bildschirmfotos der öffentlichen AllTrails-Karte (Widget auf der Seite des Veranstalters, ohne Anmeldung, ../dl/alltrails/) als
# Streckenplan lesen: Je Bild aus Passpunkten (Gipfel-Symbole der Karte = OSM-Gipfel, Start- und Ziel-Marker mit den Koordinaten, die
# die Karte beim Darüberfahren anzeigt) Maßstab und Lage in Web-Mercator einpassen (ohne Drehung), dann Bildpunkte in lat/lon umrechnen.
# Aufruf: python3 at_georef.py  (gibt Restfehler und die abgelesenen Punkte aus)
import math
import numpy as np
def merc(lat): return np.degrees(np.log(np.tan(np.pi / 4 + np.radians(np.asarray(lat, float)) / 2)))
def imerc(m): return np.degrees(2 * np.arctan(np.exp(np.radians(m))) - np.pi / 2)
def einpassen(pp):
    pp = np.array(pp, float); px, py, la, lo = pp.T; mx, my = lo, merc(la)
    # px = a*mx + b ; py = -a*my + c
    A = np.zeros((2 * len(pp), 3)); r = np.zeros(2 * len(pp))
    A[0::2, 0] = mx; A[0::2, 1] = 1; r[0::2] = px
    A[1::2, 0] = -my; A[1::2, 2] = 1; r[1::2] = py
    (a, b, c), *_ = np.linalg.lstsq(A, r, rcond=None)
    def ll(x, y): return float(imerc((c - y) / a)), float((x - b) / a)
    rest = [math.hypot(a * l + b - x, -a * merc(t) + c - y) for x, y, t, l in pp]
    m_px = 111320 * math.cos(math.radians(pp[:, 2].mean())) / a     # Meter je Bildpunkt
    return ll, rest, m_px
# Passpunkte je Bild: (x, y, lat, lon)
BILDER = {
    # Übersicht ohne Zoom: Start- und Zielmarker (Koordinaten aus der Karte), Gipfel Pumori, Pokalde, Ama Dablam, Taboche, Khumbila
    "w1": [(975, 89, 28.00546, 86.85812), (425, 951, 27.80499, 86.71356), (857, 44, 28.0158523, 86.8273505),
           (880, 437, 27.9247682, 86.8331902), (983, 706, 27.8621001, 86.8604289), (675, 553, 27.8973138, 86.7793702),
           (398, 762, 27.8487905, 86.7067087)],
    # Dingboche gezoomt: Pokalde, Nangkartshang, Amphu Gyabjen
    "z_dingboche": [(820, 62, 27.9247682, 86.8331902), (854, 397, 27.9054758, 86.8354796), (1365, 818, 27.8812212, 86.8687897)],
    # Basislager gezoomt: Symbole Kala Patthar, Everest Base Camp, Camp 1S, Nuptse Nup II
    "z_ebc": [(549, 238, 27.9958, 86.8284407), (862, 170, 27.9996646, 86.8487946), (1287, 402, 27.9864173, 86.8765224),
              (1274, 637, 27.972798, 86.8756938)],
    # Start gezoomt: Startmarker, Symbol Everest Base Camp
    "y_ebc_start": [(560, 557, 28.00546, 86.85812), (231, 789, 27.9996646, 86.8487946)],
    # Pangboche–Kyangjuma: Symbol Luri Peak, Ortsnamen (Mitte der Schrift = OSM-Ort) Phortse, Tengboche, Pangboche, Phortse Tenga, Selawa
    "z_tengboche": [(815, 298, 27.8622721, 86.7656469), (565, 575, 27.8463454, 86.7493322), (800, 757, 27.8358088, 86.7646093),
                    (1190, 410, 27.855783, 86.790169), (493, 478, 27.8518995, 86.7446834), (430, 785, 27.8342286, 86.7405268)],
    # Phunki Tenga–Namche: Ortsnamen Phortse Tenga, Phortse, Khumjung, Khunde, Selawa, Tengboche
    "z_namche": [(860, 102, 27.8518995, 86.7446834), (955, 230, 27.8463454, 86.7493322), (305, 750, 27.8236229, 86.7172973),
                 (73, 757, 27.8233052, 86.705812), (777, 507, 27.8342286, 86.7405268), (1265, 470, 27.8358088, 86.7646093)],
}
if __name__ == "__main__":
    for n, pp in BILDER.items():
        ll, rest, m = einpassen(pp)
        print(n, "Restfehler px", [round(x, 1) for x in rest], f"{m:.1f} m/px")
    ll, _, _ = einpassen(BILDER["w1"]); print("w1 Ende Schleife (945,548):", ll(945, 548))
    ll, _, _ = einpassen(BILDER["z_dingboche"])
    for nm, x, y in [("Schleifenende", 1083, 515), ("Dingboche-Ecke", 722, 607), ("Teilung oben/unten", 868, 563), ("Zusammen", 962, 541),
                     ("Thukla", 425, 90), ("Linie Mitte Hang", 615, 430), ("Churo", 540, 828)]:
        print(f"  {nm}: {ll(x, y)}")
def ueberlagern(name, ziel, linie=None):
    """OSM-Wege (rot, Brücken blau) und wahlweise die eigene Linie (violett) auf das Bildschirmfoto zeichnen."""
    from PIL import Image, ImageDraw
    from geo import osm
    pp = np.array(BILDER[name], float); px, py, la, lo = pp.T
    A = np.zeros((2 * len(pp), 3)); r = np.zeros(2 * len(pp))
    A[0::2, 0] = lo; A[0::2, 1] = 1; r[0::2] = px; A[1::2, 0] = -merc(la); A[1::2, 2] = 1; r[1::2] = py
    (a, b, c), *_ = np.linalg.lstsq(A, r, rcond=None)
    im = Image.open(f"../dl/alltrails/{name}.png").convert("RGB"); dr = ImageDraw.Draw(im)
    N, W, _ = osm()
    for wid, (tg, refs) in W.items():
        if "highway" not in tg: continue
        q = np.array([N[k] for k in refs if k in N])
        if len(q) < 2: continue
        dr.line(list(zip(a * q[:, 1] + b, -a * merc(q[:, 0]) + c)), fill=(0, 90, 255) if tg.get("bridge") else (230, 0, 0), width=1)
    if linie is not None:
        q = np.asarray(linie); dr.line(list(zip(a * q[:, 1] + b, -a * merc(q[:, 0]) + c)), fill=(160, 0, 200), width=2)
    im.save(ziel)
