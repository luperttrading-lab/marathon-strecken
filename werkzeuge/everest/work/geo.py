# Gemeinsame Helfer: UTM 45N (EPSG:32645) für metrische Rechnungen, Linien verdichten, OSM laden. Muster: werkzeuge/shanghai/work/geo.py.
# pyproj war in dieser Umgebung nicht installiert (06.12.2026); UTM deshalb selbst nach den Krüger-Reihen (Karney 2011, Glieder bis n⁴,
# auf weniger als 1 mm genau wie pyproj), WGS 84, Zone 45 (Mittelmeridian 87° O), Maßstab 0,9996, False Easting 500 km.
import json, math
import numpy as np
_A, _F = 6378137.0, 1 / 298.257223563
_n = _F / (2 - _F); _AA = _A / (1 + _n) * (1 + _n ** 2 / 4 + _n ** 4 / 64); _K0, _L0, _E0 = 0.9996, math.radians(87.0), 500000.0
_al = [_n / 2 - 2 * _n ** 2 / 3 + 5 * _n ** 3 / 16 + 41 * _n ** 4 / 180, 13 * _n ** 2 / 48 - 3 * _n ** 3 / 5 + 557 * _n ** 4 / 1440,
       61 * _n ** 3 / 240 - 103 * _n ** 4 / 140, 49561 * _n ** 4 / 161280]
_be = [_n / 2 - 2 * _n ** 2 / 3 + 37 * _n ** 3 / 96 - _n ** 4 / 360, _n ** 2 / 48 + _n ** 3 / 15 - 437 * _n ** 4 / 1440,
       17 * _n ** 3 / 480 - 37 * _n ** 4 / 840, 4397 * _n ** 4 / 161280]
_de = [2 * _n - 2 * _n ** 2 / 3 - 2 * _n ** 3 + 116 * _n ** 4 / 45, 7 * _n ** 2 / 3 - 8 * _n ** 3 / 5 - 227 * _n ** 4 / 45,
       56 * _n ** 3 / 15 - 136 * _n ** 4 / 35, 4279 * _n ** 4 / 630]
_e = math.sqrt(_F * (2 - _F))
def utm(lat, lon):
    p = np.radians(np.asarray(lat, float)); l = np.radians(np.asarray(lon, float)) - _L0
    t = np.sinh(np.arctanh(np.sin(p)) - _e * np.arctanh(_e * np.sin(p)))
    xi = np.arctan2(t, np.cos(l)); eta = np.arctanh(np.sin(l) / np.sqrt(1 + t * t))
    x = eta + sum(a * np.cos(2 * j * xi) * np.sinh(2 * j * eta) for j, a in enumerate(_al, 1))
    y = xi + sum(a * np.sin(2 * j * xi) * np.cosh(2 * j * eta) for j, a in enumerate(_al, 1))
    return np.asarray(_E0 + _K0 * _AA * x), np.asarray(_K0 * _AA * y)
def wgs(x, y):
    xi = np.asarray(y, float) / (_K0 * _AA); eta = (np.asarray(x, float) - _E0) / (_K0 * _AA)
    xs = xi - sum(b * np.sin(2 * j * xi) * np.cosh(2 * j * eta) for j, b in enumerate(_be, 1))
    es = eta - sum(b * np.cos(2 * j * xi) * np.sinh(2 * j * eta) for j, b in enumerate(_be, 1))
    chi = np.arcsin(np.sin(xs) / np.cosh(es))
    p = chi + sum(dd * np.sin(2 * j * chi) for j, dd in enumerate(_de, 1))
    return np.asarray(np.degrees(p)), np.asarray(np.degrees(_L0 + np.arctan2(np.sinh(es), np.cos(xs))))
def dicht(P, d=5.0):
    """Polylinie (n×2) auf Abstände ≤ d verdichten."""
    P = np.asarray(P, float); out = [P[0]]
    for a, b in zip(P[:-1], P[1:]):
        n = max(1, int(math.ceil(np.hypot(*(b - a)) / d)))
        for k in range(1, n + 1): out.append(a + (b - a) * k / n)
    return np.array(out)
def laenge(P):
    P = np.asarray(P, float); return np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
def gleich(P, step):
    """Polylinie in gleichen Abständen neu abtasten."""
    P = np.asarray(P, float); s = laenge(P); t = np.arange(0, s[-1], step)
    if s[-1] - t[-1] > 1e-6: t = np.r_[t, s[-1]]
    return np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])], t
_O = None
def osm():
    global _O
    if _O is None:
        d = json.load(open("../dl/osm_netz.json"))
        N = {int(k): v for k, v in d["nodes"].items()}
        W = {int(k): (tg, refs) for k, (tg, refs) in d["ways"].items()}
        _O = (N, W, {int(k): v for k, v in d["punkte"].items()})
    return _O
