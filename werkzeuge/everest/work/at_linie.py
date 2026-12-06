# Die grüne AllTrails-Linie aus einem Bildschirmfoto nachzeichnen (nur für Stücke, auf denen OSM keinen passenden Weg hat: am Start auf
# dem Gletscher). Maske der grünen Linie (Füllung ≈ RGB 147/243/118, Rand dunkelgrün), Pfeilsymbole durch Schließen der Maske
# überbrückt; Mittellinie als kürzester Weg durch die Maske, Kosten nach dem Abstand zum Rand (Mitte billig). Bildpunkte -> lat/lon
# über at_georef.einpassen.
import heapq
import numpy as np
from PIL import Image
from scipy import ndimage
import at_georef as g
def nachzeichnen(name, a, b, schritt=8):
    im = np.array(Image.open(f"../dl/alltrails/{name}.png").convert("RGB")).astype(int)
    r, gr, bl = im[..., 0], im[..., 1], im[..., 2]
    hell = (gr > 190) & (gr - r > 60) & (gr - bl > 80)                 # Füllung
    rand = (gr > 90) & (gr < 190) & (gr - r > 25) & (gr - bl > 15)    # dunkelgrüner Rand
    m = ndimage.binary_closing(hell | rand, iterations=4)
    m[:45, :] = False; m[60:205, 20:330] = False                         # Kopfzeile und Höhenbild oben links
    dt = ndimage.distance_transform_edt(m)
    H, W = m.shape; kosten = np.where(m, 1.0 / (0.5 + dt), np.inf)
    dist = np.full(m.shape, np.inf); vor = {}; dist[a[1], a[0]] = 0; h = [(0.0, a[1], a[0])]
    while h:
        c, y, x = heapq.heappop(h)
        if (x, y) == tuple(b): break
        if c > dist[y, x]: continue
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                yy, xx = y + dy, x + dx
                if (dx or dy) and 0 <= yy < H and 0 <= xx < W and np.isfinite(kosten[yy, xx]):
                    nc = c + kosten[yy, xx] * (1.4142 if dx and dy else 1.0)
                    if nc < dist[yy, xx]: dist[yy, xx] = nc; vor[(xx, yy)] = (x, y); heapq.heappush(h, (nc, yy, xx))
    weg = [tuple(b)]
    while weg[-1] != tuple(a): weg.append(vor[weg[-1]])
    weg = np.array(weg[::-1], float)
    # glätten (gleitendes Mittel über 7 Bildpunkte) und ausdünnen
    k = 7; wg = np.vstack([np.convolve(np.r_[[weg[0, j]] * k, weg[:, j], [weg[-1, j]] * k], np.ones(k) / k, "same")[k:-k] for j in (0, 1)]).T
    wg[0], wg[-1] = weg[0], weg[-1]
    wg = np.vstack([wg[::schritt], wg[-1:]])
    ll, rest, mpx = g.einpassen(g.BILDER[name])
    return [ll(x, y) for x, y in wg], mpx
if __name__ == "__main__":
    import sys, json
    # Start: vom Startmarker über das Lager bis dorthin, wo die AllTrails-Linie den OSM-Weg nach Gorak Shep erreicht -> start_alltrails.json
    pts, mpx = nachzeichnen("y_ebc_start", (560, 557), (40, 950))
    json.dump({"quelle": "AllTrails-Karte (Widget auf everestmarathon.com), Bildschirmfoto y_ebc_start.png, 2,78 m je Bildpunkt",
               "pts": [[round(a, 6), round(b, 6)] for a, b in pts]}, open("start_alltrails.json", "w"))
    print(len(pts), "Punkte,", f"{mpx:.2f} m/px -> start_alltrails.json")
