# Übergabe: Steigungsprofil Tenzing Hillary Everest Marathon

Stand 06.12.2026, App-Version **2.25** (erste Fassung, angelegt mit `werkzeuge/kern/kern.py --neu` auf dem gemeinsamen Kern; die
Hauptsitzung zählt die Nummer beim Veröffentlichen hoch).
Adresse nach dem Hochladen: https://luperttrading-lab.github.io/marathon-strecken/everest/.

Die App hat den gemeinsamen Kern aus `hamburg/` und eigene Felder (Texte, `const D`, Speicherschlüssel `evm-…`, Service-Worker-Cache
`evm-marathon-profil`, löscht nur Caches mit Präfix `evm-`; der Präfix war frei, `kern.py --neu` prüft das), ohne eigenes Manifest und
Symbol. Alle Entscheidungen zur Bedienung und zum Aussehen stehen in [`../hamburg/UEBERGABE.md`](../hamburg/UEBERGABE.md). Startseite,
README, `version.json` und `karten.json` sind noch nicht angepasst (Hauptsitzung).

**Besonderheiten:** Höchster Marathon der Sammlung und erster in Asien außerhalb der Städte. Punkt-zu-Punkt vom Khumbu-Gletscher am
Everest-Basislager (5312 m) nach Namche Bazar (3520 m), ganz auf Trekkingpfaden, **Höhenbereich 2012 m**, fast nur bergab (↑ 731 / ↓ 2522 m).
Es gibt **keine freie GPS-Datei**: Die Linie folgt den OSM-Pfaden in der Reihenfolge, die die öffentliche AllTrails-Karte auf der Seite
des Veranstalters zeigt (gebaut wie Shanghai aus Wegpunkten und kürzesten Wegen). Es gibt **kein freies Laser- oder amtliches
Höhenmodell**: FABDEM (Copernicus GLO-30 ohne Wald, 30 m), für Bergpfade mit LOWESS ±100 m geglättet. Wege haben in OSM keine Namen;
sie heißen nach ihrer Art, davor das Tal. Das Pace-Modell ist hier weit zu optimistisch (Höhe, Gehen, Pfad); der Kern zeigt den Hinweis
„Bergstrecke“ (2,2 km steiler als 10 %).

## Termin und Start

Offizieller Name **Tenzing Hillary Everest Marathon** (Seite des Veranstalters [everestmarathon.com](https://everestmarathon.com), Sanepa,
Lalitpur; Präsident Bikram Pandey; die Wikipedia nennt als Organisator Himalayan Expeditions). **Jedes Jahr am 29. Mai**, dem Jahrestag der
Erstbesteigung 1953 (Seiten „About“ und „Unique Features“). **2026 am Freitag, 29. Mai gelaufen** (Seite „Results“: „Race Results 2026“;
Bericht der Gurkha-Pioniere „On 29 May 2026 … completed the Everest Marathon 2026“). 2027: „our 2027 Marathon will run as the 22nd
Anniversary“ (Seite „About“), also **Samstag, 29. Mai 2027**. `D.termine` `["2026-05-29", "2027-05-29"]`, `D.tz` Asia/Kathmandu,
`D.ort` „Nepal“ und `D.ortKurz` „ Nepal“ (sonst hieße es „Ortszeit Kathmandu“), `D.start` = 420 (7:00), `D.lage` = 4310. Kein `D.mauer`,
`D.tor`, `D.zielschluss`. Seiten des Veranstalters als HTML und Text in `dl/seiten/` (lokal).

**Start 7:00 Uhr** (`D.wellen` ohne Knöpfe, nur Text wie Jungfrau): Die Uhrzeit steht **nicht** auf den Seiten des Veranstalters (gesucht:
„Full Marathon“, „Marathon Essentials“, Pakete, „About“, „Unique Features“). Belegt aus der Wikipedia („the full marathon starts at 7:00AM“,
Ultra 5:00, Halbmarathon 8:00) und dem AFP-Bericht 2016 (dawn.com: „Runners kicked off the race at 7am local time“); trailrunner.com
listet 29.05.2026 7:00. Unsicher, aber stimmig mit dem Kontrollschluss. **Kontrollschluss** laut Seite „Full Marathon“: „Cut-Off time for
42K Runners is at Thayngboche at 04:00pm, those who cannot reach Thayngboche on Cut-Off Time will be DNF“ (Tengboche, hier km 32,8). Ein
Zielschluss für den Marathon ist nicht veröffentlicht (der Ultra muss bis 23:59 im Ziel sein). Halbmarathon (Start Dingboche, „exactly on
the half point of the Full Marathon“) und UTME 70 km (Start Basislager, über Chhukhung, Phortse und Nha La) sind eigene Rennen.
**Halbmarathon-Marke** bei 21 098 m (am Ende der Schleife bei Dingboche).

**Verpflegung:** veröffentlicht der Veranstalter nicht (keine Liste, kein Plan); Berichte nennen nur allgemein „check points and water
stations at regular intervals“ bzw. für den Ultra 2019 zwölf Stellen. Deshalb **keine Verpflegungsmarken** (nichts erfunden).

**Ergebnisse 2026** (Seite „Results“, Tabelle „Full Marathon - 42 KM“; nur gezählt, keine Namen gespeichert): **218 im Ziel**, Sieger
3:35:59, Median 8:37:05, Letzter 14:52:16; 78 aus Nepal. Ultra 70 km: 20 im Ziel (7:37:08 bis 16:54:33), Halbmarathon: 15.

## Daten (`work/`, aus `work/` heraus starten; `../dl` und `../assets` bleiben lokal)

Reihenfolge: `osm.py`, `fabdem.py`, (`at_linie.py`, nur mit den Bildschirmfotos in `../dl/alltrails/`), `linie.py`, `dgm.py` (mit
`hoehen.py`), `bruecken.py`, `clean.py`, `orte.py`, `build.py`, `route.py`, `tiles.py`, dann aus `werkzeuge/`: `tiles_z11.py everest`,
`everest/work/app.py` (beim ersten Mal über `kern.py --neu everest work/felder.json`, danach ersetzt es nur die Felder und lässt Kartenbilder
und `D.tiles` stehen), `tiles_rand.py everest 2`, `karten_osm.py everest`. Nur Abgleich: `marken.py` (Orte des Veranstalters),
`vergleich.py` (Höhenmodelle und Glättungen), `at_georef.py` (AllTrails-Bildschirmfotos einpassen, OSM und Linie darüberzeichnen),
`karte_pruefen.py <lat> <lon> <Breite m> <Bild>` (OSM-Wege und Linie als Bild), `profilbild.py <Bild> [km von] [bis]`. Prüfen:
`pruefen.js`, `pruefen2.js`, `pruefen3.js` (Server auf Port 8797 im Repo-Wurzelordner, `NODE_PATH=/opt/node-tools/node_modules node
pruefen.js`). **pyproj war in dieser Umgebung nicht installiert**: `geo.py` rechnet UTM 45N selbst (Krüger-Reihen, auf unter 1 mm wie
pyproj). **imagecodecs fehlte**: `hoehen.py` entpackt die Copernicus-Kacheln (Deflate mit Gleitkomma-Prädiktor) selbst.

1. **Quellen des Veranstalters** (`../dl/seiten/`, `../dl/bilder/`): Seite „Full Marathon – 42KM“: Start „Everest Base Camp (EBC), 5,356m,
   at the Khumbu Icefall“; „The trails of the 42.195 km Marathon descend through Gorakshep and head down towards Dingboche where runners will
   make a loop at Bibre. From there, the tracks will descend to Namche via Kyanjuma.“ Darunter die eingebettete **AllTrails-Karte**
   (`alltrails.com/widget/map/42km-717729c`, Liste „Everest Marathon's Custom routes“, Strecke „Everest Marathon - 42KM“) und das
   **Höhenbild** „Full Marathon Elevation Chart“ (`storage/events/December2024/bjnyC7ibBNnIE2iLO3vz.png`, `../dl/bilder/hoehenbild_42.png`)
   mit den Orten der Tabelle unten (dieselben Zahlen in der Wikipedia, dort Dingboche 4395 statt 4359 m und Namche 3550 statt 3440 m). Der
   Prospekt kommt nur gegen E-Mail-Adresse (nicht abgerufen). GPX oder KML veröffentlicht der Veranstalter nicht; AllTrails gibt die GPX-Datei
   nur mit Konto heraus: **nicht angemeldet, nichts aus der Seite herausgezogen**. Das KI-Höhenbild des Nutzers ist nicht verwendet.
2. **AllTrails-Karte als Streckenplan** (`../dl/alltrails/`, Bildschirmfotos mit Playwright, 1400 × 1000, ohne Anmeldung): Übersicht und
   gezoomte Bilder an Basislager, Thukla, Dingboche/Bibre, Imja Khola, Tengboche, Phunki Tenga, Kyangjuma, Namche. Die Karte zeigt beim
   Darüberfahren am **Start „28.00546, 86.85812“** und am **Ziel „27.80499, 86.71356“**. `at_georef.py` passt jedes Bild in Web-Mercator ein
   (Maßstab und Lage, ohne Drehung) an Gipfelsymbolen der Karte (= OSM-Gipfel: Pumori, Pokalde, Nangkartshang, Ama Dablam, Taboche, Khumbila,
   Kala Patthar, Luri Peak …), Ortsnamen (Schriftmitte = OSM-Ort) und den beiden Markern: Restfehler 0,2–1,4 Bildpunkte (2,8–26 m je
   Bildpunkt). Die Pfeile auf der Linie zeigen die Laufrichtung (Ausschnitt `crop_teilung.png`). Die AllTrails-Linie misst laut ihrer
   km-Achse rund 40,6 km; ihre Höhenangaben (5536 / 3092 m) stammen aus einem eigenen Modell von AllTrails und sind nicht verwendet.
3. `osm.py`: OSM über die API (`api.openstreetmap.org/api/0.6/map`) in 222 Rechtecken zu 0,01°, eine Abfrage je Sekunde (`../dl/osmapi/`)
   → `../dl/osm_netz.json` (852 Wege; Overpass war nicht erreichbar). Der EBC-Trek ist gut kartiert (502 path, sac_scale, Brücken), aber
   **kein Pfad hat einen Namen**.
4. **Linie** (`linie.py`, `at_linie.py`): Wegpunkte in der Reihenfolge der AllTrails-Linie, dazwischen der kürzeste Weg im OSM-Netz der
   Fußwege; kurze Stiche hin und zurück (Wegpunkt neben dem Hauptweg: Thukla 58 m, Dingboche 8–13 m, Churo 9–12 m) entfernt. **Start:** Auf
   dem Gletscher hat OSM nur einen Pfad südlich am Lager vorbei, bis 100 m neben der AllTrails-Linie; dort gilt die **nachgezeichnete
   AllTrails-Linie** (`at_linie.py`: grüne Pixel, Mittellinie als kürzester Weg durch die Maske, 2,78 m je Bildpunkt → `start_alltrails.json`,
   2,0 km vom Startmarker durch das Zeltlager mit einem Haken am Basislager-Symbol bis auf den OSM-Weg nach Gorak Shep). **Thukla → Dingboche**
   auf dem oberen Hangweg östlich über Pheriche (nicht durch Pheriche). **Bibre-Schleife:** in Dingboche am Ostrand (Abzweig 27,8941° N,
   86,8315° O) nach Osten Richtung Chhukhung, auf dem oberen der beiden parallelen Wege hin (Pfeile →), auf dem Weg im Talboden zurück
   (Pfeile ←), sonst derselbe Weg hin und zurück; **Wende** am Weg nach Chhukhung bei 27,8987° N, 86,8504° O (aus zwei Bildern auf 6 m gleich
   abgelesen, auf den OSM-Weg gelegt; 49 m neben dem abgelesenen Punkt), 2,3 km vom Abzweig, 4471 m. Zurück am Abzweig geht es nicht durch
   Dingboche, sondern direkt nach Süden Richtung Churo. „Bibre“ ist in OSM nicht eingetragen; der Name steht an der Wende, wie der Veranstalter
   die Schleife nennt. **Unten:** über Churo, Shomare und das untere Pangboche zur Brücke über die Imja Khola (Haken an der Brücke wie
   AllTrails), Millingo, Deboche, Tengboche, **Abstieg zur Hängebrücke über den Dudh Koshi bei Phunki Tenga** (OSM-Weg 37711631,
   simple-suspension, 83 m), Aufstieg über Tashinga und **Lawi Schyasa** (= „Laubisasa“ des Veranstalters, OSM alt_name Leushyasa) zum
   oberen Knoten bei **Sanasa**, durch **Kyangjuma** und auf dem Hangweg (nicht über Khumjung) nach Namche. **Ziel** am Zielmarker, beim
   Sherpa-Kulturmuseum am Hügel des Nationalpark-Hauptquartiers über Namche (27,8050° N, 86,7136° O). Überlagerung OSM/Linie/AllTrails geprüft
   (`at_georef.ueberlagern`): auf allen Bildern deckungsgleich, Abweichungen bis etwa 30 m (Kyangjuma, Thukla).
   **Länge der Rohlinie 40 249 m** (in der Ebene, UTM 45N; 3D wären es rund 0,2 % mehr).
5. `common.py`: **Kilometer gleichmäßig gedehnt** auf 42 195 m (Faktor 1,0483, +4,8 %), wie Zermatt. Begründung: Kilometermarken gibt es
   nicht; Pfade auf Karten kürzen Kehren, Treppen und Umwege ab (auch die AllTrails-Linie misst nur rund 40,6 km). Abgleich mit den Orten
   des Veranstalters (`marken.py`, Ort = nächster Linienpunkt zum OSM-Ort; Höhe = App, roh = Modell ungeglättet):

   | Ort | km hier | km Veranstalter | Höhe App | FABDEM roh | Copernicus | SRTM | Höhe Veranstalter | Ort neben der Linie |
   |---|---|---|---|---|---|---|---|---|
   | Start (Khumbu-Eisfall) | 0,0 | 0 | 5312 | 5312 | 5312 | 5329 | 5356 | 0 m |
   | Everest Base Camp (OSM-Lager) | 1,2 |  | 5258 | 5259 | 5260 | 5272 | (5364 in OSM) | 72 m |
   | Gorak Shep | 4,7 | 4,6 | 5154 | 5153 | 5153 | 5163 | 5170 | 4 m |
   | Lobuche | 9,4 | 9,6 | 4917 | 4918 | 4919 | 4924 | 4940 | 5 m |
   | Thukla | 12,5 | 12,3 | 4602 | 4602 | 4602 | 4603 | 4612 | 10 m |
   | Dingboche (hin) | 17,4 | 17,3 | 4346 | 4345 | 4345 | 4349 | 4359 | 50 m |
   | Wende Bibre | 19,6 |  | 4471 | 4472 | 4471 | 4478 |  | 0 m |
   | Bibre Loop (zurück am Abzweig) | 21,7 | 21,5 | 4340 | 4341 | 4342 | 4343 | 4349 | 0 m |
   | Pangboche | 28,7 | 27,5 | 3924 | 3923 | 3923 | 3927 | 4012 | 117 m |
   | Tengboche | 32,8 | 32,6 | 3855 | 3855 | 3855 | 3856 | 3868 | 10 m |
   | Phunki Tenga (Brücke, tiefster Punkt) | 35,4 |  | 3303 | 3295 | 3296 | 3297 |  | 0 m |
   | Laubisasa (Lawi Schyasa) | 36,5 | 36,1 | 3440 | 3453 | 3454 | 3451 | 3439 | 16 m |
   | Kyangjuma | 38,3 | 37,6 | 3603 | 3603 | 3606 | 3603 | 3650 | 15 m |
   | Namche (Ziel) | 42,2 | 42,195 | 3519 | 3521 | 3522 | 3524 | 3440 | 0 m |

   Kilometer auf 0,1–0,7 km gleich, bis Tengboche auf 0,2 km (außer Pangboche: Der OSM-Ort liegt 117 m neben dem Weg im unteren Dorf).
   Höhen 10–25 m unter den Zahlen des Veranstalters, die aus alten Karten stammen dürften; Pangboche 4012 m meint vermutlich das obere Dorf.
   **Tiefster Punkt ist die Hängebrücke bei Phunki Tenga** (3300 m), nicht Laubisasa: Das Höhenbild des Veranstalters zeichnet den tiefsten
   Punkt richtig unter 3439 m (abgelesen etwa 3350 m bei km 35,5), beschriftet aber nur den Ort danach. Das Ziel liegt auf dem Hügel beim
   Museum (3520 m); 3440 m ist die Höhe des Ortes unten (OSM `ele` Namche 3440, Museum 3517).
6. `fabdem.py`, `hoehen.py`, `dgm.py`, `vergleich.py`: **Höhe.** Frei und ohne Anmeldung abrufbar und verglichen: **FABDEM V1-2**
   (data.bris.ac.uk, Zip `N20E080-N30E090_FABDEM_V1-2.zip` per Teilabruf, Kacheln N27E086 und N28E086; Copernicus ohne Wald und Gebäude,
   CC BY-NC-SA 4.0), **Copernicus GLO-30** (AWS `copernicus-dem-30m`, TanDEM-X 2011–2015, mit Wald) und **SRTM 1″** (AWS skadi, Februar
   2000). Das Basislager liegt nördlich von 28° N: Je Modell werden beide Kacheln zu einem Gitter zusammengesetzt. **Nicht benutzt:** HMA
   8-m-DEM (NSIDC, nur mit Earthdata-Login), ALOS AW3D30, NASADEM, ASTER (Anmeldung), TanDEM-X 12 m (DLR-Antrag); die Lidar-Befliegung
   des Khumbu-Gletschers vom 27./28.05.2019 (National Geographic, Dryad doi:10.5061/dryad.73n5tb2vx, 23 GB Punktwolken) antwortet auf den
   Download mit 403 und ist „for scientific use“ freigegeben, nicht umgangen. Vergleich im Verfahren der App (offizielle Meter, Median 30 m):

   | Quelle | Start | Ziel | min (km) | ↑/↓ 200 m | ↑ 100 m | ↑ 50 m | ↑ 1 km | ↑ Punkt für Punkt | km > 10 % (200 m) | steilste ↑/↓ (200 m) | gegen App (Median, 90 %) |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | FABDEM V1-2 (30 m), roh | 5312 | 3521 | 3296 (35,4) | 818/2607 | 1054 | 1278 | 473 | 1525 | 2,8 | +34 %/-36 % | -0,0 / 4,3 m |
   | Copernicus GLO-30, roh | 5312 | 3521 | 3296 (35,4) | 824/2613 | 1057 | 1270 | 469 | 1506 | 2,9 | +35 %/-33 % | +0,3 / 6,6 m |
   | SRTM 1″ (2000), roh | 5329 | 3524 | 3298 (35,4) | 834/2638 | 1129 | 1431 | 464 | 1711 | 2,6 | +36 %/-33 % | +4,0 / 13,4 m |
   | FABDEM, LOWESS ±60 m | 5312 | 3521 | 3298 (35,4) | 775/2565 | 894 | 948 | 470 | 978 | 2,4 | +33 %/-33 % | -0,0 / 1,7 m |
   | FABDEM, LOWESS ±150 m | 5312 | 3520 | 3301 (35,4) | 690/2480 | 723 | 734 | 466 | 740 | 2,1 | +29 %/-31 % | +0,0 / 1,7 m |
   | Copernicus, LOWESS ±100 m | 5312 | 3520 | 3300 (35,4) | 737/2527 | 801 | 826 | 464 | 839 | 2,2 | +32 %/-30 % | +0,1 / 4,8 m |
   | SRTM, LOWESS ±100 m | 5329 | 3524 | 3300 (35,4) | 738/2542 | 814 | 842 | 459 | 856 | 2,0 | +33 %/-30 % | +3,8 / 11,6 m |
   | **App** (FABDEM, Brücken, LOWESS ±100 m) | 5312 | 3520 | 3300 (35,4) | 731/2521 | 791 | 816 | 468 | 831 | 2,1 | +31 %/-32 % | +0,0 / 0,0 m |

   **Gewählt: FABDEM.** Oberhalb der Baumgrenze sind FABDEM und Copernicus gleich (Median 0,1 m); im Wald zwischen Tengboche und Kyangjuma
   (km 30–39) rechnet FABDEM die Bäume heraus (im Mittel 4–6 m, höchstens 14,5 m tiefer). SRTM ist 13 Jahre älter, am Gletscher 16 m höher
   (Eis 2000) und unruhiger. Roh unterscheiden sich die Modelle in den kurzen Wellen stark (↑ 50 m: 1278 / 1270 / 1431), nach derselben
   Glättung kaum noch (↑ 200 m: 731 / 737 / 738): Die Wellen unter 150 m sind Rauschen der Modelle, nicht Gelände.
7. `bruecken.py`, `clean.py`: **Brücken** (OSM bridge=yes auf der Linie, nach Knoten erkannt: auf manchen Brücken liegen zwei Wege
   übereinander). Fünf: Steg vor Churo (km 24,10, 13 m), zwei Stege bei Pangboche (km 28,28 und 29,12, 8 und 6 m), **Brücke über die Imja
   Khola** (km 30,18–30,23, 45 m) und **Hängebrücke über den Dudh Koshi bei Phunki Tenga** (km 35,38–35,47, 83 m). Das 30-m-Modell zeigt
   darunter nur eine flache Senke (4–6 m; die Schlucht ist schmaler als ein Rasterfeld). Deck = Gerade zwischen den Modellhöhen 5 m vor und
   hinter der Brücke (Imja Khola 3783 → 3775 m, Dudh Koshi 3298 → 3309 m; das Durchhängen der Hängebrücken bleibt unberücksichtigt). Nur die
   beiden großen sind als geschätzt markiert (`D.bridges`, schraffiert). **Unsicher:** Reiseführer nennen für Phunki Tenga oft 3250 m, OSM
   3305 m (Ort am Ostufer); das Modell kann in der engen Schlucht 20–40 m zu hoch liegen. Eine Gegenprobe gibt es nicht.
   Bachquerungen ohne Brücke in OSM (Thukla km 12,7, weitere) zeigen im Modell höchstens 2 m Senke. **Thukla:** Die Linie quert den Bach
   (OSM „Lobuche“) auf einem OSM-Pfad, der die lange Hängebrücke dort (OSM-Weg 1382273438, rund 200 m, ohne Verbindung zu diesem Pfad) 36 m
   neben ihrer Mitte kreuzt; ob der Lauf über die Brücke oder unten über den Bach geht, zeigt die AllTrails-Karte nicht sicher; für die
   Höhe ohne Belang (Senke im Modell 2 m).
   **Glättung** (`clean.py`): lokal gewichtete Ausgleichsgerade über ±100 m (LOWESS, Tricube, zwei Runden Bisquare), danach in `build.py` der
   übliche Median über 30 m. Gleichmäßige Steigungen bleiben, Buckel unter ~150 m Länge werden gedämpft. Abweichung vom Modell im Median
   1,0 m, 90 % bis 4,5 m, höchstens 21 m (km 39,41: eine Rinne am Hangweg vor Namche, die das Modell als V zeigt; ob der Pfad so tief
   hineingeht, ist unklar). Die Linie liegt als OSM-Pfad am steilen Hang ein paar Meter neben dem echten Weg; mit 30 m Raster und 30–40°
   Querneigung gibt das ±5–15 m Höhenfehler auf kurzer Strecke. Darum das breitere Fenster als bei den Laser-Strecken.
   **Gletscher am Start:** Die ersten ~2 km liegen auf dem Khumbu-Gletscher (Eis mit Schutt, Zeltlager). Alle Modelle zeigen das Eis zur Zeit
   der Aufnahme (Copernicus/FABDEM 2011–2015, SRTM 2000: dort 16 m höher). Das Eis ist seitdem dünner geworden; in der Fachliteratur werden für
   den Khumbu-Gletscher grob 0,5–1 m im Jahr genannt (nicht im Einzelnen geprüft). Die Starthöhe 5312 m ist also eher einige Meter zu hoch,
   und das Lager wandert auf dem Eis von Jahr zu Jahr. Der Veranstalter nennt 5356 m (Khumbu-Eisfall), OSM für das Basislager 5364 m (der
   Wert der alten Karten, am Felsen mit der Aufschrift).
8. `orte.py`, `build.py`: **Wege** nach ihrer Art (OSM-Tags unter der Linie): „Bergweg“ (sac_scale ab mountain_hiking, Basislager bis
   Lobuche), „Wanderweg“ (der Trekkingweg ab Lobuche), „Hängebrücke“ (83 m, bleibt trotz der 80-m-Regel), „Fußweg“, „Treppe“, „Brücke“
   (kürzer als 80 m, gehen im Vorgänger auf); am Start „Khumbu-Gletscher“. **Orte**: vorne das Tal (Khumbu-Tal bis Dingboche, Imja-Tal bis
   Tengboche, dann Dudh-Koshi-Tal; Gemeinden gibt es in OSM nicht, alles liegt in der Landgemeinde Khumbu Pasang Lhamu und im
   Sagarmatha-Nationalpark), dahinter der OSM-Ort im Umkreis von 200–650 m in der Schreibweise der Reiseführer: Everest Base Camp, Gorak Shep,
   Lobuche, Thukla, Dingboche, Bibre (von Hand an der Wende, ±500 m), Churo, Shomare, Pangboche, Millingo, Deboche, Tengboche, Phunki Tenga (OSM
   „Phunki Thanga“), Tashinga, Lawi Schyasa, Sanasa, Kyangjuma, Namche Bazar (in den letzten 300 m). **Marken:** nur Halbmarathon (siehe oben).
   Höhen in cm im 10-m-Raster. `route.py` (lat0/lon0 27,9/86,8), `tiles.py` (z12–z15), `tiles_z11.py everest`, `app.py`,
   `tiles_rand.py everest 2`, `karten_osm.py everest`: 35 Kartenstücke, 1,4 MB (Original-OSM-Bilder; die Kacheln sind teils auf Nepali
   beschriftet).

## Ergebnis

↑ 731 m / ↓ 2522 m mit 200-m-Fenster, ↑ 816 / ↓ 2608 m mit 50 m, ↑ 791 / ↓ 2583 m mit 100 m, ↑ 468 / ↓ 2257 m mit 1 km; wie GPS-Uhren
821 (ab 0,5 m), 804 (ab 1 m), 754 (ab 3 m); bereinigt Punkt für Punkt ↑ 839 m, Modell ungeglättet ↑ 1807 m. Start 5312 m auf dem Gletscher,
Ziel 3520 m in Namche, tiefster Punkt 3300 m an der Hängebrücke bei Phunki Tenga (km 35,4); **Höhenbereich 2012 m**, **mittlere Höhe
4314 m** (`D.lage` 4310). Steigung über 200 m: **2,15 km steiler als +10 %**, 1,29 km als +15 %, 0,64 km als +20 %; bergab 7,8 km steiler
als −10 %, 4,5 km als −15 %, 2,6 km als −20 %, 1,3 km als −25 %. Steilste Stellen bergauf **+31 % bei km 35,9** (Phunki Tenga → Lawi
Schyasa), +24 % bei km 36,9 (vor Sanasa), +21 % bei km 32,3 (hinauf nach Tengboche), +12 % bei km 19,2 (Bibre); bergab **−32 % bei km 34,8**
(Abstieg nach Phunki Tenga), −29 % bei km 23,9 (vor Churo), −28 % bei km 11,8 (Abstieg nach Thukla), −25 % bei km 6,6 und 33,1.
Verlauf: über den Gletscher und am Rand der Moräne nach Gorak Shep (5156 m, km 4,7), wellig über die Moräne nach Lobuche (4917 m, km 9,4),
steil hinab nach Thukla (4609 m, km 12,5), Hangweg nach Dingboche (4347 m, km 17,4), Schleife 124 m hinauf nach Bibre (4471 m, km 19,6) und
zurück (4344 m, km 21,7), gleichmäßig hinunter über Pangboche (3923 m, km 28,7) zur Imja Khola (3780 m, km 30,2) und durch Deboche (3722 m,
km 31,7), 135 m hinauf nach Tengboche (3857 m, km 32,8), 560 m hinunter zum Dudh Koshi (3300 m, km 35,4), 310 m hinauf nach Kyangjuma
(3603 m, km 38,3; höchster Punkt danach 3615 m bei km 38,7), wellig nach Namche (3520 m).

**Modellzeit** (gemessen mit `pruefen.js` in der App 2.25): Mit 4:00/km im Flachen ergibt das Modell **3:02:20** (das Profil kostet 13:33 min);
**bei 2:50:00 kostet es 12:38 min, bei 4:00:00 17:51 min**. Das Modell ist hier **weit zu optimistisch**: 2026 lief der Sieger 3:35:59, der
Median der 218 Finisher 8:37:05, der Letzte 14:52:16. Gründe: Höhe 3300–5300 m, Pfad mit Steinen, Treppen und Moräne, Gehen an den
Anstiegen, Gegenverkehr mit Trekkern und Yaks. Der Kern zeigt den Hinweis „Bergstrecke: 2,2 km mit mehr als 10 % Steigung“.

**Höhenlage (`D.lage` 4310):** Die Tabelle „Ohne Höhenmeter“ zeigt „in 4.310 m Höhe“ und rechnet „auf Meereshöhe“ mit 11,9 % um (lineare
Formel des Kerns: 6,2 % je 2240 m nach Mexiko-Stadt 1968). **Für 3300–5400 m ist das nur eine grobe Hochrechnung**: Die Formel ist an einer
Höhe (2240 m) geeicht, der Leistungsverlust wächst in dieser Höhe deutlich stärker als linear, und die Strecke geht über 2000 m Höhenunterschied.
Die echten Zeiten (Median 8:37 h) zeigen, dass Höhe und Gelände hier zusammen ein Vielfaches ausmachen.

Geprüft mit Playwright (Chromium, 393 × 852, Faktor 2, Server auf Port 8797, `pruefen.js`, `pruefen2.js`, `pruefen3.js`): keine
Konsolenfehler, `APP_VERSION` 2.25 und Knopf v2.25, Service Worker installiert (41 Einträge im Cache `evm-marathon-profil`), Tipp auf die Version
meldet „Version 2.25 ist aktuell“; Tabellen bei 320/375/393/430 px ohne Überbreite, Seite nicht breiter als das Fenster. Laufansicht am Start,
km 1,2 (Basislager), 4,7 (Gorak Shep), 11,8 (Abstieg Thukla, −28 %), 17,4 (Dingboche), 19,6 (Wende Bibre), 21,7, 30,2 (Imja Khola, Brücke
schraffiert), 32,8 (Tengboche), 34,8, 35,4 (Hängebrücke), 35,9 (steilste Stelle), 38,3 (Kyangjuma), 42,1 (Ziel) und die Kartenübersicht;
Zuschauer-Text mit „7:00 Uhr Nepal“ und 29. Mai 2027; „Ohne Höhenmeter“ mit Höhenlage; „Woher die Zahlen kommen“. Bilder in `work/shots/`.
`kern.py` meldet alle Apps „gleich“, dazu „karten.json veraltet“ (neue Strecke; Hauptsitzung mit `--schreiben`).

**Hinweis zum Kern (nicht geändert):** Nepal hat UTC+5:45. Der Kern rundet den Zeitunterschied auf ganze Stunden („bei dir 4 Stunden
früher“ von Deutschland im Mai, richtig wären 3:45; aus UTC „6 Stunden“ statt 5:45). Die Uhrzeiten selbst stimmen.

## Offen

- Prüfung am iPhone.
- **Linie ohne GPS-Datei:** nach der AllTrails-Karte auf OSM-Pfaden; die Karte ist öffentlich, die Datei dahinter nicht. Ein freier
  GPS-Track eines Läufers (ohne Anmeldung) würde Bibre-Wende, Start im Lager und Thukla-Übergang bestätigen. Kilometer gleichmäßig gedehnt
  (+4,8 %), auf etwa ±0,5 km.
- **Bibre-Schleife:** Wende auf 6 m genau abgelesen, aber nur aus der Karte; ob vor Ort an einem Teehaus oder einer Markierung gewendet wird,
  ist nicht belegt. Hin oben, zurück unten nach den Pfeilen der Karte (die beiden Wege liegen 50–100 m auseinander, gleiche Höhe).
- **Start:** auf dem Gletscher, Lage und Höhe ändern sich mit dem Lager; Höhe aus dem Eis von 2011–2015 (heute tiefer).
- **Brücken:** Deck geschätzt; Phunki Tenga eventuell 20–40 m tiefer als hier (Schlucht im 30-m-Raster).
- **Start 7:00 Uhr** nur aus Wikipedia und Agenturbericht 2016, nicht vom Veranstalter; vor dem 29.05.2027 nachsehen.
- **Verpflegung und Kontrollpunkte:** nicht veröffentlicht; bei einer Liste des Veranstalters als Marken nachtragen (`build.py`).
- **Startseite:** Karte fehlt. Eyebrow „Tenzing Hillary Everest Marathon“, Stadt „Everest“, „Kurs 2026“, `data-land="Nepal"`,
  `data-termine="2026-05-29 2027-05-29"`, `data-monat="5"`, Termintext „Sa., 29. Mai 2027“, ↑ 731 m / ↓ 2522 m, Höhe 3300–5310 m,
  `data-such` z. B. „Everest Nepal Khumbu Himalaya Sagarmatha Namche Bazar Basislager Base Camp EBC Gorak Shep Lobuche Dingboche Tengboche
  Tenzing Hillary Höhenmarathon Bergmarathon Trail“; Mini-Profil mit 2012 m Höhenbereich im Bergmaßstab (7 px je 40 m): etwa 356 px hoch
  (`.spark.everest`, wie Jungfrau 314 px für 1768 m). README-Tabelle und Liste der Präfixe (`evm-`). Teilnehmer 2026: 218 im Ziel.
- Gegenprobe mit dem privaten Eichdatensatz (`course_segments`) nicht gemacht: Die Datei lag in dieser Sitzung nicht vor.
