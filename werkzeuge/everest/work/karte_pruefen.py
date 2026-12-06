# Nur Kontrolle: OSM-Wege (highway, Wasser, Gletscher), Orte und – falls vorhanden – die Linie (linie.json) in einem Ausschnitt als Bild,
# mit Gitter alle 0,005°. Aufruf: python3 karte_pruefen.py <lat> <lon> <Breite in m> <Bild.png> [Linienmeter von] [bis]
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from geo import utm, osm
la, lo, B, ziel = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
N, W, PK = osm()
cx, cy = utm(la, lo); cx, cy = float(cx), float(cy); S = 1400; f = S / B
def px(lat, lon):
    x, y = utm(lat, lon); return (np.asarray(x) - cx) * f + S / 2, S / 2 - (np.asarray(y) - cy) * f
im = Image.new("RGB", (S, S), "white"); dr = ImageDraw.Draw(im)
for g in np.arange(np.floor((la - 0.1) / 0.005) * 0.005, la + 0.1, 0.005):
    a = px(np.full(50, g), np.linspace(lo - 0.15, lo + 0.15, 50)); dr.line(list(zip(*a)), fill=(225, 225, 225))
    dr.text((5, float(px(g, lo)[1])), f"{g:.3f}", fill=(150, 150, 150))
for g in np.arange(np.floor((lo - 0.15) / 0.005) * 0.005, lo + 0.15, 0.005):
    a = px(np.linspace(la - 0.1, la + 0.1, 50), np.full(50, g)); dr.line(list(zip(*a)), fill=(225, 225, 225))
    dr.text((float(px(la, g)[0]), 5), f"{g:.3f}", fill=(150, 150, 150))
for wid, (tg, refs) in W.items():
    q = [N[r] for r in refs if r in N]
    if len(q) < 2: continue
    q = np.array(q); x, y = px(q[:, 0], q[:, 1])
    if x.max() < 0 or x.min() > S or y.max() < 0 or y.min() > S: continue
    if tg.get("natural") == "glacier": dr.line(list(zip(x, y)), fill=(170, 210, 240), width=1); continue
    if "waterway" in tg or tg.get("natural") == "water": dr.line(list(zip(x, y)), fill=(80, 140, 230), width=1); continue
    if "highway" in tg:
        col = (200, 0, 0) if tg.get("bridge") else (90, 90, 90) if tg["highway"] == "path" else (160, 80, 0)
        dr.line(list(zip(x, y)), fill=col, width=3 if tg.get("bridge") else 1)
        m = len(x) // 2; dr.text((float(x[m]) + 2, float(y[m])), str(wid)[-5:], fill=(170, 170, 170))
for k, (tg, ll) in PK.items():
    if "place" in tg or tg.get("tourism") or tg.get("amenity") or "ele" in tg:
        x, y = px(*ll)
        if 0 <= x <= S and 0 <= y <= S:
            dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(0, 120, 0)); dr.text((x + 4, y - 6), (tg.get("name:en") or tg.get("name") or tg.get("tourism") or tg.get("amenity") or "") + (" " + tg["ele"] if "ele" in tg else ""), fill=(0, 100, 0))
if os.path.exists("linie.json"):
    L = json.load(open("linie.json")); P = np.array(L["pts"]); d = np.array(L["d"])
    a, b = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0, d[-1] + 1)
    m = (d >= a) & (d <= b); x, y = px(P[m, 0], P[m, 1]); dr.line(list(zip(x, y)), fill=(0, 200, 0), width=2)
    for s in np.arange(0, d[-1], 500):
        if a <= s <= b:
            i = int(np.searchsorted(d, s)); x, y = px(*P[min(i, len(P) - 1)]); dr.text((x + 3, y + 3), f"{s / 1000:.1f}", fill=(0, 150, 0))
dr.text((10, S - 20), f"{B:.0f} m breit, Mitte {la:.4f}, {lo:.4f}", fill=(0, 0, 0))
im.save(ziel); print(ziel)
