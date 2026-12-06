# Lesen der frei abrufbaren Höhenmodelle (Kacheln unter ../dl/dem/, WGS 84). Die Strecke liegt auf beiden Seiten von 28° N
# (Basislager 28,003° N): Je Modell werden die Kacheln N28E086 (oben) und N27E086 (unten) zu einem Gitter zusammengesetzt.
# rasterio gibt es nicht: tifffile und numpy. Muster: werkzeuge/shanghai/work/hoehen.py.
# - FABDEM V1-2 (fabdem.py): Copernicus GLO-30 ohne Gebäude und Wald, 1″ × 1″, Höhen über dem Geoid EGM2008, NODATA −9999.
# - Copernicus DEM GLO-30 (AWS copernicus-dem-30m): Oberflächenmodell aus TanDEM-X-Aufnahmen 2011–2015, EGM2008, 1″ × 1″.
#   Beide GeoTIFF sagen RasterPixelIsPoint (GeoKey 1025 = 2): Die Mitte des ersten Pixels liegt genau auf der Nordwestecke der Kachel,
#   die Kachel N27E086 reicht also von 28,0° N bis 27° N + 1″, N28E086 von 29,0° N bis 28° N + 1″; aneinandergesetzt ohne Lücke.
# - SRTM 1″ (AWS Terrain Tiles skadi, .hgt.gz): Oberflächenmodell aus dem Radarflug im Februar 2000, EGM96; 3601 × 3601 Werte,
#   Big Endian int16, erste Zeile = Nordrand (die letzte Zeile ist die erste der Kachel darunter und fällt beim Zusammensetzen weg).
# Bilinear zwischen den Rasterpunkten.
import gzip, os
import numpy as np, tifffile
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../dl/dem/")
class Gitter:
    def __init__(self, Z, lat0, lon0, sy, sx):
        self.Z, self.lat0, self.lon0, self.sy, self.sx = Z, lat0, lon0, sy, sx   # Z[0, 0] liegt auf (lat0, lon0)
    def __call__(self, lat, lon):
        fy = (self.lat0 - np.asarray(lat, float)) / self.sy; fx = (np.asarray(lon, float) - self.lon0) / self.sx
        i0 = np.floor(fy).astype(int); j0 = np.floor(fx).astype(int); ay = fy - i0; ax = fx - j0
        Z = self.Z
        return (Z[i0, j0] * (1 - ax) * (1 - ay) + Z[i0, j0 + 1] * ax * (1 - ay) + Z[i0 + 1, j0] * (1 - ax) * ay
                + Z[i0 + 1, j0 + 1] * ax * ay)
def _praediktor3(f, p):
    """Copernicus-Kacheln: Deflate mit Gleitkomma-Prädiktor (TIFF Predictor 3). tifffile bräuchte dafür das Paket imagecodecs (hier
    nicht installiert); deshalb von Hand: je Kachelzeile die Bytes aufsummieren (mod 256), dann liegen 4 Byte-Ebenen hintereinander,
    höchstwertiges Byte zuerst (big endian)."""
    import zlib
    tw, tl = p.tilewidth, p.tilelength; H, W = p.shape; nx = -(-W // tw)
    Z = np.full((-(-H // tl) * tl, nx * tw), np.nan, np.float32)
    with open(D + f, "rb") as fh:
        for k, (off, n) in enumerate(zip(p.dataoffsets, p.databytecounts)):
            fh.seek(off); b = np.frombuffer(zlib.decompress(fh.read(n)), np.uint8).reshape(tl, 4 * tw)
            b = np.cumsum(b, axis=1, dtype=np.uint8)
            v = b.reshape(tl, 4, tw).transpose(0, 2, 1).copy().view(">f4").reshape(tl, tw)
            i, j = divmod(k, nx); Z[i * tl:(i + 1) * tl, j * tw:(j + 1) * tw] = v
    return Z[:H, :W]
def _tif(f):
    p = tifffile.TiffFile(D + f).pages[0]
    gk = p.tags["GeoKeyDirectoryTag"].value; gk = {gk[i]: gk[i + 3] for i in range(4, len(gk), 4)}
    assert gk.get(1025) == 2, "erwartet RasterPixelIsPoint"
    tp = p.tags["ModelTiepointTag"].value; sc = p.tags["ModelPixelScaleTag"].value
    Z = (_praediktor3(f, p) if p.predictor == 3 else p.asarray()).astype(float); Z[Z < -1000] = np.nan
    return Z, tp[4], tp[3], sc[1], sc[0]
def _tif2(f28, f27):
    a, la, lo, sy, sx = _tif(f28); b, lb, _, _, _ = _tif(f27)
    assert abs(la - 29.0) < 1e-9 and abs(lb - 28.0) < 1e-9 and a.shape[0] == 3600
    return Gitter(np.vstack([a, b]), 29.0, lo, sy, sx)
def _hgt(f):
    with gzip.open(D + f, "rb") as fh: Z = np.frombuffer(fh.read(), ">i2").reshape(3601, 3601).astype(float)
    Z[Z < -1000] = np.nan
    return Z
_cache = {}
def modell(name):
    if name not in _cache:
        if name == "fabdem": _cache[name] = _tif2("fabdem_N28E086.tif", "fabdem_N27E086.tif")
        elif name == "cop30": _cache[name] = _tif2("cop30_N28_E086.tif", "cop30_N27_E086.tif")
        elif name == "srtm":
            _cache[name] = Gitter(np.vstack([_hgt("srtm_N28E086.hgt.gz")[:-1], _hgt("srtm_N27E086.hgt.gz")]), 29.0, 86.0, 1 / 3600, 1 / 3600)
        else: raise KeyError(name)
    return _cache[name]
