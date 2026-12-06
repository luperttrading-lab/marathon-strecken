# Nur Kontrolle: Höhenprofil als Bild (Modell roh grau, Copernicus/SRTM dünn, bereinigt schwarz, Brücken rot, Orte des Veranstalters als
# Punkte). Aufruf: python3 profilbild.py <Bild.png> [km von] [km bis]
import json, sys
import numpy as np
from PIL import Image, ImageDraw
from common import official
ziel = sys.argv[1]; k0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; k1 = float(sys.argv[3]) if len(sys.argv) > 3 else 42.2
V = json.load(open("dgm_vergleich.json")); C = json.load(open("clean.json"))
k = np.array(C["k"]) / 1000; m = (k >= k0) & (k <= k1)
serien = [("srtm", np.array(V["srtm"]), (230, 160, 160)), ("cop30", np.array(V["cop30"]), (160, 160, 230)),
          ("raw", np.array(C["raw"]), (150, 150, 150)), ("clean", np.array(C["h"]), (0, 0, 0))]
lo = min(s[1][m].min() for s in serien) - 10; hi = max(s[1][m].max() for s in serien) + 10
Wd, Ht, pl, pb = 1800, 700, 60, 30
im = Image.new("RGB", (Wd, Ht), "white"); dr = ImageDraw.Draw(im)
X = lambda x: pl + (x - k0) / (k1 - k0) * (Wd - pl - 10); Y = lambda y: Ht - pb - (y - lo) / (hi - lo) * (Ht - pb - 10)
st = 50 if hi - lo < 600 else 100 if hi - lo < 1500 else 250
for g in np.arange(np.ceil(lo / st) * st, hi, st): dr.line([(pl, Y(g)), (Wd, Y(g))], fill=(230, 230, 230)); dr.text((2, Y(g) - 6), f"{g:.0f}", fill=(100, 100, 100))
for g in np.arange(np.ceil(k0), k1, 1 if k1 - k0 > 5 else 0.5): dr.line([(X(g), 10), (X(g), Ht - pb)], fill=(235, 235, 235)); dr.text((X(g) - 6, Ht - pb + 4), f"{g:g}", fill=(100, 100, 100))
for n, y, col in serien: dr.line(list(zip(X(k[m]), Y(y[m]))), fill=col, width=2 if n == "clean" else 1)
for r in C["regions"]:
    a, b = r["a"] / 1000, r["b"] / 1000
    if b >= k0 and a <= k1: mm = (k >= a) & (k <= b); dr.line(list(zip(X(k[mm]), Y(np.array(C["h"])[mm]))), fill=(220, 0, 0), width=4)
for n, km, h in [("Gorak Shep", 4.6, 5170), ("Lobuche", 9.6, 4940), ("Thukla", 12.3, 4612), ("Dingboche", 17.3, 4359), ("Bibre Loop", 21.5, 4349),
                 ("Pangboche", 27.5, 4012), ("Tengboche", 32.6, 3868), ("Laubisasa", 36.1, 3439), ("Kyangjuma", 37.6, 3650), ("Namche", 42.195, 3440), ("Start", 0, 5356)]:
    if k0 <= km <= k1: dr.ellipse([X(km) - 4, Y(h) - 4, X(km) + 4, Y(h) + 4], outline=(0, 150, 0), width=2); dr.text((X(km) + 5, Y(h) - 14), n, fill=(0, 120, 0))
im.save(ziel); print(ziel)
