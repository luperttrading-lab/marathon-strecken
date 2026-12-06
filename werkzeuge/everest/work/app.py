# Erstausgabe der App für den Tenzing Hillary Everest Marathon: Felder (Texte, const D, Speicher- und Cache-Präfix evm-, Kartenliste) für den
# gemeinsamen Kern -> felder.json, dann python3 werkzeuge/kern/kern.py --neu everest werkzeuge/everest/work/felder.json (nur beim ersten
# Mal; gibt es everest/index.html schon, setzt dieses Skript die Felder dort selbst ein, über die Funktionen von kern.py).
# Muster: werkzeuge/zermatt/work/app.py.
# Reihenfolge: osm.py, at_linie.py (nur mit den Bildschirmfotos in ../dl/alltrails), linie.py, dgm.py (mit hoehen.py; vorher fabdem.py),
# bruecken.py, clean.py, orte.py, build.py, route.py, tiles.py, dann aus werkzeuge/: tiles_z11.py everest (Ordner ../everest/ muss es
# geben), everest/work/app.py, tiles_rand.py everest 2, karten_osm.py everest. Nur Abgleich: marken.py, vergleich.py, at_georef.py,
# karte_pruefen.py, profilbild.py.
# Später allein laufen lassen geht: Gibt es everest/index.html schon, bleiben Kartenbilder und D.tiles (von tiles_rand.py) stehen.
import json, os, shutil, subprocess, sys
R = "../../../"; OUT = R + "everest/"
sys.path.insert(0, R + "werkzeuge/kern"); import kern
# Termin: jedes Jahr am 29. Mai (Jahrestag der Erstbesteigung 1953; Seiten „About“ und „Unique Features“ des Veranstalters). 2026 am Freitag,
# 29. Mai gelaufen (Seite „Results“: „Race Results 2026“, 218 Finisher im Marathon). 2027: „our 2027 Marathon will run as the 22nd
# Anniversary“ (Seite „About“), also Samstag, 29. Mai 2027.
# Start: 7:00 Uhr am Basislager (en.wikipedia.org „Everest Marathon“: „the full marathon starts at 7:00AM“; AFP-Bericht 2016 bei dawn.com:
# „Runners kicked off the race at 7am local time“). Der Veranstalter nennt die Uhrzeit auf seinen Seiten nicht (06.12.2026).
# Cut-off laut Seite „Full Marathon“: „Cut-Off time for 42K Runners is at Thayngboche at 04:00pm“ (Tengboche, hier km 32,8).
WELLEN = {"q": "Ein Start für alle um 7:00 Uhr am Basislager (Khumbu-Eisfall); die Uhrzeit steht nicht auf der Seite des Veranstalters, "
               "sondern in der Wikipedia und in Agenturberichten (AFP 2016). Kontrollschluss in Tengboche (hier km 32,8) um 16:00 Uhr: Wer "
               "später ankommt, wird als „DNF“ gewertet. Der Halbmarathon startet in Dingboche, der Ultra (70 km) ebenfalls am Basislager. "
               "Die Strecke ist ein Trekkingpfad (Steine, Treppen, Moräne, Hängebrücken); vorher zwei Nächte im Basislager. "
               "2026 kamen 218 Läufer ins Ziel, der Sieger nach 3:35:59, die Hälfte nach 8:37 Stunden, der Letzte nach 14:52 (Ergebnisliste "
               "des Veranstalters).",
          "w": []}
D = {"wellen": WELLEN, "tz": "Asia/Kathmandu", "ort": "Nepal", "ortKurz": " Nepal", "termine": ["2026-05-29", "2027-05-29"], "start": 420}
D.update(json.load(open("data.json"))); D["route"] = json.load(open("route50.json"))
# Höhenlage (Kern seit Hamburg 1.65, bisher Mexiko-Stadt): mittlere Höhe der Strecke, auf 10 m gerundet (build.py: 4313,9 m). Die lineare
# Formel des Kerns (6,2 % je 2240 m) ist für 3300–5300 m nur eine grobe Hochrechnung (siehe UEBERGABE.md).
D["lage"] = 4310
tm = json.load(open("tilemeta.json")); tm["11"] = json.load(open("tilemeta_z11.json")); D["tiles"] = {z: tm[z] for z in sorted(tm, key=int)}
D["imgNote"] = open("imgnote.html", encoding="utf-8").read().strip()
NEU = not os.path.exists(OUT + "index.html")
if NEU:
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir("../assets"):
        if f.startswith("karte-"): shutil.copy("../assets/" + f, OUT + f)
else:   # Kartenbilder und D.tiles so lassen, wie tiles_rand.py sie gesetzt hat
    D["tiles"] = json.loads(kern.lies_app("everest")["teile"]["D"])["tiles"]
karte = ["./" + f for f in sorted(os.listdir(OUT)) if f.startswith("karte-")]
quellen = [z.strip()[4:-5] for z in open("quellen.html", encoding="utf-8").read().strip().split("\n")]
quellen.append("<b>Wege und Orte:</b> " + open("strassennamen.html", encoding="utf-8").read().strip())
F = {"praefix": "evm", "cachepraefix": "evm-", "cachezeile": 'const CACHE = "evm-marathon-profil";',
     "beschreibung": "Steigungsprofil des Tenzing Hillary Everest Marathons vom Basislager nach Namche Bazar: Höhe, Steigung, Pace-Modell und Karte.",
     "titel": "Steigungsprofil Tenzing Hillary Everest Marathon", "eyebrow": "Tenzing Hillary Everest Marathon · Kurs 2026", "h1": "Everest",
     "sub": open("sub.html", encoding="utf-8").read().strip(), "kartenquelle": "© OpenStreetMap-Mitwirkende",
     "quellen": quellen, "rohdaten": int(open("rohdaten.txt").read().strip()), "SHORT": {}, "karte": karte, "D": D}
json.dump(F, open("felder.json", "w"), ensure_ascii=False, indent=1)
if NEU:
    sys.exit(subprocess.call([sys.executable, R + "werkzeuge/kern/kern.py", "--neu", "everest", os.path.abspath("felder.json")]))
# Seite gibt es schon: Felder ersetzen (Version und Kern bleiben)
d = kern.lies_app("everest")
teile = dict(d["teile"], beschreibung=F["beschreibung"], titel=F["titel"], eyebrow=F["eyebrow"], h1=F["h1"], sub=F["sub"],
             kartenquelle=F["kartenquelle"], quellen="".join(f"      <li>{q}</li>\n" for q in quellen), rohdaten=str(F["rohdaten"]),
             D=json.dumps(D, ensure_ascii=False, separators=(",", ":")), SHORT="{}")
kern.schreibe("everest/index.html", kern.setze(d["kern"], teile))
kern.schreibe("everest/sw.js", kern.setze(d["swkern"], dict(d["swteile"], karte=json.dumps(karte, ensure_ascii=False))))
print("everest/ Felder ersetzt:", len(karte), "Kartenstücke")
