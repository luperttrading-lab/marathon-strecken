# Nur Abgleich: Höhenmodelle entlang der Linie im Verfahren der App (Steigung über das Messfenster, 10-m-Raster, offizielle Meter)
# -> Tabelle für UEBERGABE.md. Quellen: FABDEM, Copernicus GLO-30, SRTM 1″ (dgm.py), die App (clean.py: FABDEM, Brücken, LOWESS ±100 m)
# und FABDEM mit anderen Glättungen (clean.lowess) zum Vergleich.
import json
import numpy as np
from common import official
import importlib.util
V = json.load(open("dgm_vergleich.json")); s = np.array(V["s"]); k = official(s)
C = json.load(open("clean.json")); app = np.array(C["h"])
spec = importlib.util.spec_from_file_location("cl", "clean.py")
def lowess(y, half, runden=2):
    n = len(y); idx = np.arange(n); out = np.empty(n); rw = np.ones(n)
    for it in range(runden + 1):
        for i in range(n):
            a, b = max(0, i - half), min(n, i + half + 1); xx = idx[a:b] - i
            w = (1 - (np.abs(xx) / (half + 1)) ** 3) ** 3 * rw[a:b]
            sw = w.sum(); mx = (w * xx).sum() / sw; my = (w * y[a:b]).sum() / sw; vx = (w * (xx - mx) ** 2).sum()
            beta = (w * (xx - mx) * (y[a:b] - my)).sum() / vx if vx > 0 else 0.0
            out[i] = my - beta * mx
        if it < runden:
            r = y - out; mad = np.median(np.abs(r)) or 1e-6; u = np.clip(r / (6 * mad), -1, 1); rw = (1 - u ** 2) ** 2
    return out
grid = np.arange(0, 42195 + 1, 10.0)
def kennz(h):
    hg = np.interp(grid, k, h); hm = hg.copy()
    for i in range(1, len(hg) - 1): hm[i] = np.median(hg[i - 1:i + 2])
    def asc(w):
        a = np.interp(np.clip(grid + w / 2, 0, 42195), grid, hm); b = np.interp(np.clip(grid - w / 2, 0, 42195), grid, hm)
        gr = (a - b) / (np.clip(grid + w / 2, 0, 42195) - np.clip(grid - w / 2, 0, 42195)); dh = (gr[1:] + gr[:-1]) / 2 * 10
        return dh[dh > 0].sum(), -dh[dh < 0].sum(), gr
    r = {w: asc(w) for w in (50, 100, 200, 1000)}
    pp = np.diff(hm); g200 = r[200][2]
    return (hm[0], hm[-1], hm.min(), grid[np.argmin(hm)] / 1000, r[200][0], r[200][1], r[100][0], r[50][0], r[1000][0], pp[pp > 0].sum(),
            (g200 > 0.10).sum() / 100, g200.max() * 100, g200.min() * 100, hm)
Q = [("FABDEM V1-2 (30 m), roh", np.array(V["fabdem"])), ("Copernicus GLO-30, roh", np.array(V["cop30"])), ("SRTM 1″ (2000), roh", np.array(V["srtm"])),
     ("FABDEM, LOWESS ±60 m", lowess(np.array(V["fabdem"]), 6)), ("FABDEM, LOWESS ±150 m", lowess(np.array(V["fabdem"]), 15)),
     ("Copernicus, LOWESS ±100 m", lowess(np.array(V["cop30"]), 10)), ("SRTM, LOWESS ±100 m", lowess(np.array(V["srtm"]), 10)),
     ("**App** (FABDEM, Brücken, LOWESS ±100 m)", app)]
ref = kennz(app)[-1]
print("| Quelle | Start | Ziel | min (km) | ↑/↓ 200 m | ↑ 100 m | ↑ 50 m | ↑ 1 km | ↑ Punkt für Punkt | km > 10 % (200 m) | steilste ↑/↓ (200 m) | gegen App (Median, 90 %) |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, h in Q:
    a = kennz(h); dd = a[-1] - ref
    print(f"| {n} | {a[0]:.0f} | {a[1]:.0f} | {a[2]:.0f} ({a[3]:.1f}) | {a[4]:.0f}/{a[5]:.0f} | {a[6]:.0f} | {a[7]:.0f} | {a[8]:.0f} | {a[9]:.0f} | {a[10]:.1f} | "
          f"{a[11]:+.0f} %/{a[12]:+.0f} % | {np.median(dd):+.1f} / {np.percentile(np.abs(dd), 90):.1f} m |".replace(".", ","))
