# Linienmeter <-> offizielle Meter. Die Linie (linie.py: OSM-Pfade nach der AllTrails-Karte des Veranstalters, am Start die nachgezeichnete
# AllTrails-Linie) ist kürzer als 42 195 m (Pfade in OSM und auf der Karte kürzen Kehren und Treppen ab, die Länge ist eben gemessen).
# Kilometermarken veröffentlicht der Veranstalter nicht; die Kilometer laufen deshalb gleichmäßig über die Linie (wie Zermatt), Start am
# Linienanfang (Startmarker der AllTrails-Karte), Ziel am Linienende (Zielmarker).
import json, os
import numpy as np
_D = os.path.dirname(os.path.abspath(__file__))
GL = json.load(open(os.path.join(_D, "linie.json")))["d"][-1]
def official(s): return np.asarray(s, float) * (42195.0 / GL)
def gpx_of(k): return np.asarray(k, float) * (GL / 42195.0)
