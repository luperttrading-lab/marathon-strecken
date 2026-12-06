# Änderungen am gemeinsamen Kern

Eine Nummer für die ganze App (Startseite und alle Strecken). Neueste oben. Den Kern nur in `hamburg/index.html` bzw.
`hamburg/sw.js` ändern, dann `python3 werkzeuge/kern/kern.py --version 2.N --schreiben` und hier eintragen. Was der Kern ist
und welche Felder jede Strecke hat, steht im Kopf von [`kern.py`](kern.py) und in
[`../hamburg/UEBERGABE.md`](../hamburg/UEBERGABE.md) („Gemeinsamer Kern“). Ältere Stände (bis Hamburg 1.82, Startseite 1.40)
stehen in den Köpfen der `UEBERGABE.md` je Strecke.

## 2.26 (06.12.2026): Everest-Marathon, Zeitunterschied auf die Minute

- **Neue Strecke Everest** (Tenzing Hillary Everest Marathon, `everest/`, Präfix `evm-`): Basislager → Namche Bazar, Linie nach der
  Karte des Veranstalters auf OSM-Pfaden, Höhen FABDEM; Einzelheiten in [`../everest/UEBERGABE.md`](../everest/UEBERGABE.md).
- **Zeitunterschied** (`zeitzoneText`, `UHR_ZUSATZ`): in Minuten statt auf ganze Stunden gerundet. Nepal hat UTC+5:45; aus Deutschland
  stand dort „4 Stunden früher“, richtig sind 3 Stunden 45 Minuten (im Mai). Für alle anderen Strecken ändert sich nichts.

## 2.25 (25.11.2026): Shanghai Kurs 2026 (Kern unverändert)

- Nur Daten und Texte der Strecke Shanghai (Kurs 2026 nach den Plänen des Veranstalters: Ufer am Huangpu neu, Stichstraße bei km 37
  kürzer, Ziel auf der Zhongshan Nan Er Lu), Kartenbilder, `karten.json`, Startseite. Einzelheiten im Kopf von
  [`../shanghai/UEBERGABE.md`](../shanghai/UEBERGABE.md).

## 2.24 (18.11.2026): Letzter Prozentpunkt beim Antippen, flüssigeres Ziehen

- **Grenzwert im Pace-Diagramm** (Nutzer: „was der letzte Prozentpunkt langsamer oder schneller macht … zum Ein- und Ausschalten“):
  Beim Antippen zeigt der Kasten unter Steigung und Pace eine zweite Zeile „letzter Prozentpunkt +x s“ = Pace(g) − Pace(g ∓ 1 %)
  (bergauf gegenüber 1 % weniger, bergab gegenüber 1 % weniger Gefälle; grau = kostet, blau = bringt). Knopf unter dem Diagramm
  „Beim Antippen auch: was der letzte Prozentpunkt kostet“ (`pk-grenz`, gemerkt in `pk-grenz`, Vorgabe an). Bei 4:00 /km bergauf
  +10,2 s (0→1 %) bis +15,5 s (14→15 %), bergab −5,1 s (0→−1 %), um −8 % nahe 0, +8,4 s (−14→−15 %).
- **Ziehen:** Das Diagramm zeichnet beim Ziehen nur noch sich selbst, höchstens einmal je Bildschirmbild (`requestAnimationFrame`),
  statt bei jedem Zeigerereignis die ganze Seite (0,14 ms statt 3,4 ms je Bild); der Finger bleibt am Diagramm, auch wenn er es
  verlässt (`setPointerCapture`).

## 2.23 (18.11.2026): Pace-Diagramm nur −15 bis +15 %

- **Diagramm** (Nutzer: „nur von −15 bis +15, alles andere ist unrealistisch“): Pace-Diagramm der App und Kurve im Steigungsrechner
  (Fassung 8) von −15 bis +15 %; oben kein Zusatzplatz mehr (links liegt die Kurve bei −15 % etwa auf der flachen Pace), „bisher“
  unter der gestrichelten Linie. Gerechnet wird unverändert wie 2.22 (bis −20 %, steiler wie −20 %); der Text unter dem Diagramm
  nennt weiter die Werte bei −12, −15 und −20 %.

## 2.22 (18.11.2026): Steiler als −8 % wieder langsamer

- **Pace-Modell** (Nutzer, Formel aus Jidovtseff & De Cock 2026, Int J Perf Anal Sport, https://doi.org/10.1080/24748668.2026.2651537,
  Felddaten aus 20 Trailrennen, 517 Läufer): Bis −8 % unverändert. Steiler: Pace(g) = Pace(−8 %) × J(−0,08) / J(g) mit
  J(g) = 1 − 2,491 g − 10,235 g² + 49,0 g³ (J(−0,08) = 1,1087), ohne Sprung bei −8 %; steiler als −20 % wie −20 %. Prüfwerte des
  Nutzers bei flach 3:59,21 und Kosten je Höhenmeter 0,8 genau getroffen (−10 % 3:38, −12 % 3:45, −15 % 4:05, −16 % 4:16, −18 % 4:48,
  −20 % 5:44); mit 1,0 liegen alle 6–9 s tiefer (−8 % 3:30,5). Gleich schnell wie flach bei −15,1 % (1,0) bzw. −14,3 % (0,8).
- **Wirkung** (4:00 /km flach, 1,0): Great Wall +166 s (nach Steigung gerechnet; die Mauer-Minuten der App kommen aus echten
  Zwischenzeiten, dort weniger), Liechtenstein +54 s, Zermatt +22 s, Rennsteig +12 s, Brocken +12 s, Jungfrau +3 s; alle anderen
  unter 1 s.
- **Texte und Diagramm:** „Steiler als −8 % wird man wieder langsamer, ab etwa −15 % langsamer als im Flachen (Felddaten
  Trailrennen).“; Beschriftung „steiler als −8 %: wieder langsamer“; Pace-Diagramm von −25 bis +10 %, oben Platz für die
  Beschriftung, die bisherige Kurve gestrichelt („bisher“). Steigungsrechner (Fassung 7, Kurve ab −25 %) und
  `werkzeuge/eichung/berg/modell.py` (Schalter `bisher=True` für den alten Stand) mitgezogen.

## 2.21 (05.11.2026): Maßstab weicht dem Ziel nur in der Übersicht aus

- **Karte** (Nutzer: „beim Zielbereich nur wegspringen, wenn er fest dort steht, nicht wenn er beim Ablaufen durchfährt“): Das Ziel
  zählt nur in der Übersicht (dort steht die Karte); im Zoom zieht es mit der Karte nur kurz durch die Ecke. Der Läufer zählt weiter
  (im Zoom steht er in der Mitte). Gezählt über ganze Strecken: im Zoom kein Wechsel mehr, in der Übersicht höchstens zwei, wenn der
  Läufer durch die Ecke läuft.

## 2.20 (05.11.2026): Maßstab bleibt unten links

- **Karte** (Nutzer: der Maßstab „ist 30-mal je Sekunde von oben nach unten gesprungen“, wenn die Strecke knapp an ihm vorbeiführte):
  Er steht fest unten links und geht nur nach oben, wenn das Ziel oder der Läufer in seinem Feld liegt (die Strecke darf darunter
  durchlaufen); zurück erst, wenn beide 12 px Abstand haben. Gezählt über eine ganze Strecke in Zoom 15, 13 und Übersicht: höchstens
  zwei Wechsel (hin und zurück, wenn das Ziel ins Feld kommt), vorher bei jeder Annäherung der Linie.

## 2.19 (05.11.2026): Original-Kartenbilder für alle Strecken, Knopf ◐ dunkel ↔ Original

- **Karte** (Nutzer: „Y nehmen, dunkel und Original“): Auf der Webseite liegen nur noch die unveränderten OpenStreetMap-Bilder
  `karte-osm-*.jpg` (JPEG 70, `werkzeuge/karten_osm.py`, aus den Kacheln in `werkzeuge/<strecke>/dl/tiles`; fehlende nur dort
  nachgeladen, wo das alte dunkle Bild Inhalt zeigte). Die dunkle Ansicht rechnet die App wie bisher `tiles.py` (Differenz zu Weiß,
  Farbton über „hue“ zurück, Farbe 55 %, × 0,62, + 10, dann die leichte Aufhellung); ◐ schaltet dunkel ↔ Original (Linie dort mit
  dunklem Rand). Gemerkt für alle Strecken unter `marathon-karte`; aus 2.17/2.18 wird eine gemerkte 4 oder 5 zum Original.
  `D.karte` „dunkel“ bliebe für eine Strecke mit alten dunklen Bildern (◐ dann: hell zurückgerechnet).
- **Service Worker:** Beim Auftrag „karten“ löscht er Kartenbilder, die nicht mehr in `KARTE` stehen (die alten dunklen), aus dem
  eigenen Speicher. Handys laden die Karten jeder geöffneten Strecke einmal neu (Original etwa +15 %).
- Hinweis unter „Woher die Zahlen kommen“: Bilder unverändert, die dunkle Ansicht rechnet die App.

## 2.18 (05.11.2026): Original-Karte als fünfte Variante (Versuch auf der Hausrunde)

- **Karte** (Nutzer: Original-Färbung, „alle 5 für die Heimstrecke“, um zu sehen, ob es sich lohnt): Hat eine Strecke `D.karte`
  „osm“, lädt die App die unveränderten OpenStreetMap-Bilder `karte-osm-*.jpg` (JPEG 70) und rechnet alle fünf Varianten daraus:
  1–3 wie bisher über ein dunkles Bild, das die App wie `tiles.py` baut (Differenz zu Weiß, Farbton über „hue“ zurück, Farbe auf
  55 % über „saturation“ mit 45 % Deckung, × 0,62 über „multiply“, + 10 über „screen“), 4 hell wie `light()` (Farbe 45 %, aufgehellt),
  5 Original unverändert; Linie bei 4 und 5 mit dunklem Rand. Strecken ohne Original behalten ihre vier Varianten; eine gemerkte 5
  zeigt dort die 4. Erst die Hausrunde hat Original-Bilder (1,14 statt 1,02 MB, +12 %); die dunklen Bilder dort sind entfernt.

## 2.17 (05.11.2026): Vier Kartenvarianten, Knopf ◐ in der Karte

- **Karte** (Nutzer: „alle vier Möglichkeiten zum Auswählen, nicht in den Einstellungen, sondern direkt in der Karte“): Knopf ◐ unter
  Plus und Minus schaltet reihum 1 dunkel, gedämpft (wie bisher) · 2 dunkel, heller (Weiß 24 % „screen“) · 3 dunkel, kräftig (mit
  Grau 90 abgewedelt, „color-dodge“) · 4 hell (Differenz zu Weiß kehrt die Helligkeit um, dann „hue“ mit denselben Bildern: deren
  Farbton stimmt; leicht gedämpft mit „multiply“, Linie mit dunklem Rand). Alles aus denselben dunklen Kartenbildern, keine neuen
  Daten. Der Name erscheint 1,6 s links oben. Gemerkt für alle Strecken unter `marathon-kartenstil` (ohne Präfix der Strecke);
  Voreinstellung 1. Knopfspalte bei 320 × 568 im Laufmodus in drei Spalten zu zwei Knöpfen.

## 2.16 (02.11.2026): Länge der Strecke im Kopf (nur außerhalb des Marathons)

- **Anzeige** (Nutzer: „bei eigenen Strecken sollte man sehen, wie lang die Strecke ist; beim Marathon steht sie fest“): Über der
  Kilometeranzeige steht bei `!MARA` „km von 9,79“ (bzw. „km von 21,1“) statt „Kilometer“, auf Karte und Zahlen. „Kilometer von 9,79“
  wäre bei 320 px 27 px zu breit. Dazu Daten der Hausrunde: 2.14 Start und Kurven nach dem Nutzer, 2.15 straff gezogen (9 792 m).

## 2.13 (01.11.2026): Zentrier-Knopf ◎ als unterster, nur wenn verschoben

- **Karte** (Nutzer: „den Zentrierpunkt als unterstes und wenn es zentriert ist weg“): ◎ steht unter Plus, Minus und ↕ und
  erscheint nur bei verschobener Karte; als unterster verschiebt er beim Erscheinen keinen anderen Knopf. Zwei Spalten bei niedriger
  Karte jetzt von oben nach unten (links + und −, rechts ↕ und ◎); ◎ zählt dabei immer mit, damit die Anordnung nicht springt.

## 2.12 (01.11.2026): Zentrier-Knopf ◎ zuerst und immer da

- **Karte** (Nutzer: „den Zentrierbutton als ersten von den vier Knöpfen“): ◎ steht über Plus und Minus und ist immer zu sehen,
  grau, solange die Karte mittig ist, blau, sobald sie verschoben ist. Erschiene er nur beim Verschieben, rutschten Plus und
  Minus jedes Mal eine Knopfhöhe nach unten. Ist die Karte zu niedrig für alle Knöpfe untereinander (320 × 568 im Laufmodus:
  144 px für 152 px Knöpfe), stehen sie in zwei Spalten (`.mapctl.eng`).

## 2.11 (01.11.2026): Zielflagge steht beim Abspielen ruhig

- **Karte** (Nutzer: „beim Abspielen wackelt die Zielflagge ein paar Pixel hin und her“): Die Flagge war als einziges Kartenelement
  auf ganze Bildpunkte gerundet und sprang gegenüber der stufenlos mitlaufenden Karte bis zu 1 Bildpunkt (3 Gerätepunkte bei
  Faktor 3). Jetzt auf Gerätepunkte gerundet: gemessen beim Abspielen 0,33 statt 0,99 Bildpunkte Spanne, Karos bleiben scharf.

## 2.10 (01.11.2026): Verschobene Karte behält den Versatz

- **Karte** (Nutzer: „beim Abspielen springt der Bildschirm immer wieder auf die alte Einstellung zurück“, gewählt: Versatz behalten):
  Verschieben speichert jetzt einen Versatz gegenüber der Mitte, die die Karte sonst hätte (`mapVersatz`, Zoomstufe 0; Läufer im
  Zoom, Streckenmitte in der Übersicht) statt einer festen Mitte. Beim Abspielen, live und beim Wischen im Profil folgt die Karte
  dem Läufer mit diesem Versatz, er bleibt an seiner Stelle im Bild. Plus und Minus lassen ihn dort ebenfalls stehen (Versatz in
  Bildpunkten gleich); aus der Übersicht heraus bleibt die Mitte stehen. Zurück nur mit ◎ oder in der Übersicht.

## 2.9 (01.11.2026): Karte verschieben und mit zwei Fingern zoomen

- **Karte** (Nutzer: „hin und her schieben, wenn man einen anderen Bereich sehen will“): Ziehen verschiebt die Karte in jedem
  Zoom und in der Übersicht, zwei Finger zoomen stufenlos (Punkt unter den Fingern bleibt stehen, Stufe 16 höchstens). Ein kurzer
  schneller Wisch nach links blättert wie bisher zu „Zahlen“ (Nutzer: Wischen und Ziehen am Tempo unterscheiden): unter 320 ms,
  über 40 px nach links, waagerecht, zuletzt schneller als 0,6 px/ms (letzte 100 ms); die Verschiebung dabei wird zurückgenommen.
  Dafür nimmt die Karte alle Gesten selbst (`touch-action: none` statt `pan-x`).
- Verschoben folgt die Karte nicht mehr dem Punkt; neuer Knopf ◎ unter Plus und Minus holt sie zurück, ebenso Wischen im Profil,
  der Zeitraffer und die Übersicht (−). Live bleibt sie, wo man sie hingeschoben hat. Verschieben nur so weit, wie Kartenbilder
  sicher reichen (Mitte höchstens 5 km / 2,5 km / 1,1 km / 0,7 km von der Strecke in Stufe ≤12 / 13 / 14 / 15–16; gemessen
  reichen die Bilder mindestens 6,2 / 3,3 / 1,4 / 0,9 km über die Strecke hinaus). Plus und Minus springen auch nach
  stufenlosem Zoom zur nächsten Stufe in der gewünschten Richtung.

## 2.8 (01.11.2026): Kern rechnet mit jeder Streckenlänge; versteckte Hausrunde

- **Kern:** Alle Stellen mit fester Marathonlänge rechnen jetzt mit `L` (Nutzer: eigene Runde mit 9,85 km; dasselbe braucht ein
  späterer Halbmarathon). `LTXT` („42,2“ beim Marathon wie entschieden, „21,1“, sonst die Länge), `MARA` (Halbmarathon-Zeile und
  -Marke im Pace-Band nur beim Marathon), `KMSCHRITT` (km-Marken in Karte, Übersicht, Zuschauer-Tabelle: 5 km, ab unter 25 km 2 km,
  unter 12 km 1 km). Zwischenzeiten je km/5/10 km bis zur Länge, letzter Abschnitt bis `LTXT`. Bahnzeiten: flacher Marathon aus der
  flachen Zeit auf dieser Länge mit Riegel 1,07 (beim Marathon unverändert). Zielzeit-Rad bei unter 25 km ab 0 Stunden (bis 3),
  Startzeit bei unter 30 km bis 22 Uhr, Schieberegler bis `L`, Teilen-Text „Mein Plan“ statt „Marathon-Plan“ außerhalb des Marathons.
- **Kurze Strecken, nach der Prüfung mit der Hausrunde** (nur außerhalb des Marathons, `!MARA`): Zeile „Flach, 9,85 km“ in
  „Ohne Höhenmeter entspricht das“ und Infotext ohne Marathon-Grundlage; letzter km-Abschnitt „9–9,85“; „je 10 km“ ab unter 12 km
  ausgeblendet; „Für Zuschauer“: „Uhrzeit an jeder km-Marke“; Verpflegungs-Schalter nur mit Verpflegung in `D.marks`; Zielzeit
  mindestens 2:30 /km; Ausschnitt 2 km und Tempo ×50 als Voreinstellung, Ausschnitt-Rad nicht über die Länge; Pace-Band-Datei
  „pace-band-runde-…“ (verrät keinen Ordnernamen); „anderen Strecken“ statt „anderen Marathons“. Offen: Zeiten unter einer
  Stunde mit „0:“; Markenbeschriftung im Läuferblick weicht unter dem Uhrzeit-Feld nach links aus (alle Strecken).
- **Geprüft:** alle 40 Marathons zeigen Zwischenzeiten (4 Arten), Zuschauer-Tabelle, Bahnzeiten, Zielzeit, Übersichtsbild und km im
  Ziel zeichengleich wie 2.7 (automatischer Vergleich gegen den alten Stand).
- **Versteckte Strecke** `clhuypnhhjcf/` (Hausrunde des Nutzers am Schiffenberg, 9,85 km): keine Karte auf der Startseite, nicht im
  README. Zugang (Nutzer: „geheime Möglichkeit … lange hindrücken“): auf der Startseite eine Sekunde auf „Welcher Marathon?“
  drücken (`VERSTECKT` in `index.html`); die Startseite richtet sie offline mit ein. **Vor dem öffentlichen Start entfernen**
  (Nutzer 01.11.2026): Ordner, Werkzeuge, `VERSTECKT`, dann `kern.py --schreiben` für `karten.json`.

## 2.7 (31.10.2026): Läuferblick mindestens 10-fach überhöht; Graz, Salzburg, Liechtenstein

- **Kern:** Nutzer zu Zermatt: „im Höhenprofil sieht man nicht, wie steil es eigentlich ist“ (1 200 m Höhe auf der Achse, der
  Ausschnitt nur 2-fach überhöht, während Hamburg 71-fach überhöht ist). Der Läuferblick ist jetzt mindestens 10-fach überhöht
  (10 % Steigung stehen unter 45°). Reicht die Höhe des Bildes dafür nicht, zeigt er ein Höhenband, das dem Ausschnitt folgt;
  die eigene Stelle bleibt immer im Bild (stetig, kein Springen beim Laufen). Fläche, Linie und Brücken sind auf das Profilfeld
  beschnitten. Betrifft nur Strecken mit mehr als etwa 450 m Höhenbereich (Jungfrau, Zermatt, Brocken, LGT); alle anderen zeigen
  wie bisher die ganze Höhe. Die Angabe „Höhe N-fach überhöht“ unter dem Profil nennt den Faktor.
- **Drei neue Strecken** über `kern.py --neu` (vierte Runde): `graz/` (Präfix `grz-`, BEV ALS DTM/DSM, Staffel; `werkzeuge/graz/work/bev.py`
  liest BEV-Kacheln per HTTP-Range), `salzburg/` (`szg-`, BEV, Staffel; Veranstalter „9 m Höhendifferenz“, gemessen 21 m),
  `liechtenstein/` (`lgt-`, LGT Alpin Marathon, swissALTI3D, 1 900 Höhenmeter, Linie ohne GPX nachgezeichnet, Staffel 25 + 17).

## 2.6 (31.10.2026): Bergstrecken, Hinweis auf Bergstrecken, Liste auf der Startseite

- **Kern:** Nutzer 31.10.2026: Bergmarathons „erst mal mit dem Hinweis über die realistische Prognose“, später verbessern. Der Kern
  misst die Länge mit mehr als 10 % Steigung über 200 m (ohne die Mauer der Great Wall, deren Zeit man selbst wählt). Ab 0,3 km
  steht ein oranger Hinweis bei „Zwischenzeiten“, „Für Zuschauer“ und unter der Zielzeit: „Bergstrecke: X km mit mehr als 10 %
  Steigung. Das Zeitmodell ist an Straßenmarathons geeicht. Wo die meisten gehen, sind seine Zeiten zu optimistisch: Rechne dort
  mit deutlich mehr Zeit.“ Stand: Great Wall 1,1 km, Rennsteig 0,4 km, alle anderen Strecken 0 (kein Hinweis).
- Später (VORGEMERKT): Eichung mit Zwischenzeiten eines Bergmarathons, auf sehr steilen Stücken Höhenmeter je Stunde statt Pace.
- **Kern, Höhenachse:** Schritte 200, 250, 500, 1000 m dazu (bisher höchstens 100 m; Jungfrau hätte 17 Linien). Ändert nur Strecken,
  bei denen 100 m zu eng war.
- **Drei Bergstrecken** über `kern.py --neu` (dritte Runde): `jungfrau/` (Präfix `jfm-`, swissALTI3D, 1 929 Höhenmeter bergauf,
  3 604 Finisher 2026), `zermatt/` (`zgm-`, swissALTI3D, 1 816 m, 355), `brocken/` (`brk-`, DGM1 Sachsen-Anhalt, 1 146 m, 616).
  Hinweis erscheint dort (7,3 / 6,8 / 3,5 km über 10 %). Startseite: eigener Bergmaßstab für die Mini-Profile (7 px je 40 m).
- **Startseite:** doppelter Sicherheitsabstand oben entfernt (`:root` und `.wrap` hatten beide `safe-area-inset-top`, etwa 47 pt
  verschenkt; Nutzer: „da oben Platz verschenkt“). Knopf „Alle N Strecken als Liste“ unter dem Drehrad: Vollbild-Liste nach Land
  (Länder und darin Städte alphabetisch), A–Z oder nach dem nächsten Termin; Land aus `data-land` je Karte (neue Karten brauchen es).

## 2.5 (31.10.2026): Münster, Luzern, Freiburg

- Kern unverändert. Drei neue Strecken über `kern.py --neu` (zweite Runde Deutschland/Schweiz): `muenster/` (Präfix `mst-`,
  DGM1/DOM1 NRW, Staffel), `luzern/` (`lzn-`, swissALTI3D/swissSURFACE3D, offizielle GPX aus der TrackMaxx-Karte; klärt „175 oder
  220 Höhenmeter“: beides je nach Messfenster), `freiburg/` (`fbg-`, DGM1/DOM1 Baden-Württemberg, zwei Runden; die Wechselstellen
  des Schülermarathons hat die Hauptsitzung aus `D.marks` genommen, sonst erschiene ein Staffel-Schalter ohne Marathonstaffel).
  Startseite: Luzern nach Teilnehmerzahl, Münster und Freiburg alphabetisch; Freiburg mit eigener Profilhöhe (`.spark.freiburg`,
  90 px, 61 m Höhenbereich).

## 2.4 (31.10.2026): Hannover, Düsseldorf, Zürich

- Kern unverändert. Drei neue Strecken über `kern.py --neu` (erste Runde der Marathons in Deutschland, Österreich und der
  Schweiz, Nutzer 31.10.2026: „Reichweite genauso wichtig wie das Profil“, erst die flachen): `hannover/` (Präfix `han-`,
  DGM1 Niedersachsen, Brücken aus DOM1), `duesseldorf/` (`dus-`, DGM1/DOM1 NRW), `zuerich/` (`zrh-`, swissALTI3D,
  Brücken aus swissSURFACE3D; `werkzeuge/zuerich/work/swissalti.py` für weitere Schweizer Strecken). Karten auf der
  Startseite: Zürich nach Teilnehmerzahl, Düsseldorf und Hannover alphabetisch bei den deutschen Strecken.

## 2.3 (31.10.2026): alle Strecken offline, Karten auf Wunsch

Nutzer 31.10.2026: alle Strecken offline, aber ohne Karten (mit Karten wären es bald über 80 MB); im Kartenfeld ein Hinweis,
wenn das Handy offline ist; Karten aller Strecken per Knopf, „mit Datenmenge und ob der User sich sicher ist“.

- **Service Worker:** lädt bei der Installation nur noch Seite, `version.json`, Manifest und Symbole, keine Kartenbilder. Neu
  der Auftrag `karten` (von der eigenen Seite beim Öffnen mit Netz): fehlende Kartenbilder dieser Strecke ablegen. Wer eine
  Strecke öffnet, hat ihre Karte also weiter offline; Cache-Namen unverändert, gespeicherte Karten bleiben.
- **Kartenfeld:** Fehlt ein sichtbares Kartenbild, steht links ein Hinweis, offline „Offline: Karte nicht gespeichert /
  Strecke, Profil und Zahlen gehen“, mit Netz „Kartenbilder laden gerade nicht“; oben oder unten, gegenüber dem Maßstab, der
  OSM-Vermerk entfällt dann. Fehlgeschlagene Bilder werden mit Netz bis zu dreimal nach 2 s und nach „online“ (0,8 s später)
  neu versucht.
- **`kern.py`** schreibt `karten.json` im Wurzelordner (je App Speichername und Kartenbilder mit Bytes); Prüfen meldet eine
  veraltete Liste.
- **Startseite:** richtet beim Öffnen mit Netz die Service Worker aller Strecken ein (≈ 1,8 MB gepackt für alle, wie 1.37,
  aber ohne Karten). Knopf „Alle Karten offline speichern (≈ N MB)“ mit der Menge, die im Speicher noch fehlt (aus
  `karten.json`); Antippen öffnet die Rückfrage „Das lädt etwa N MB … wirklich?“ mit „Ja, speichern“ / „Abbrechen“. Die Seite
  holt die Bilder selbst (vier gleichzeitig, Fortschritt in MB) und legt sie in den Speicher der jeweiligen Strecke. Danach
  verschwindet der Knopf.
- **Zwei neue Strecken** über `kern.py --neu`: `honolulu/` (Präfix `hnl-`, USGS-Lasermodell 1 m) und `shanghai/` (Präfix
  `sha-`, FABDEM geglättet, Brücken geschätzt, Kurs 2025, weil der Plan 2026 noch fehlt). Karten auf der Startseite nach Boston.

## 2.2 (31.10.2026): Suche auf der Startseite

- Kern unverändert. Startseite: neue erste Suchstufe „Stadtname beginnt mit der Eingabe“. Bisher traf „St“ auch das Wort
  „Stadt“ in „Mexiko-Stadt“, und das alphabetische Rad stellte Mexiko-Stadt vor Stockholm.

## 2.1 (30.10.2026): Stockholm und Médoc

- Kern unverändert. Zwei neue Strecken über `kern.py --neu`: `stockholm/` (Präfix `sth-`) und `medoc/` (Präfix `med-`),
  Karten auf der Startseite. Nummer für alle hochgezählt, damit die Startseite das Update bringt.

## 2.0 (30.10.2026): gemeinsamer Kern, eine Versionsnummer

- **Erzeuger** `werkzeuge/kern/kern.py`: Vorlage ist Hamburg. Prüfen (Standard, schreibt nichts, Diff und Ausgang 1 bei
  Abweichung), `--schreiben`, `--version 2.N`, `--erzwingen`, `--neu <ordner> <felder.json>`, `--felder <ordner>`. Setzt auch
  `sw.js` aus `hamburg/sw.js` zusammen (alle 24 waren schon byte-gleich bis auf die Felder).
- **Eine Nummer für alles:** 2.0 in allen 24 `X/version.json`, allen `APP_VERSION`, beiden Versionsknöpfen je Strecke und auf
  der Startseite (`index.html`, `version.json`). Vorher je Strecke eigene Nummern 1.10 bis 1.82, Startseite 1.40.
- **„Version X ist geladen“ einmal für die ganze App:** gemeinsamer Schlüssel `marathon.gesehen` statt `hhm.gesehen` …
  `start.gesehen`, nur bei höherer Nummer (Zahlvergleich, 2.10 > 2.9). Rückfall beim ersten Lauf: der alte Schlüssel der Seite,
  sonst der einer anderen Strecke.
- **Kein Neuladen von selbst bei „Live nach Plan“** (`S.live`, bisher nur beim Abspielen `S.playing` gesperrt): Ein Zuschauer
  verlor sonst den Live-Modus. Dann bleibt das grüne Banner mit „Jetzt laden“.
- **Schutz vor Neuladen-Schleifen:** von selbst höchstens einmal je Zielnummer und Seite in einer Sitzung (`sessionStorage`).
- **Staffel-Schalter aus den Daten:** sichtbar, wenn `D.marks` Staffelwechsel hat (Hamburg, Frankfurt, Rom, Wien). Bisher ein
  `hidden` im Markup je Strecke; Rom und Wien hatten die Staffelwechsel in den Daten, der Schalter war aber verborgen.
- **Abdrift angeglichen:** Berlin, Frankfurt, Hamburg, Köln, München, Oberelbe und Rennsteig nennen in den Quellen jetzt auch
  „Rampen“ bei Brücken und Tunneln (wie die 17 anderen). Ohne Wirkung, keine dieser Strecken hat `"kind":"Rampe"` in `D.bridges`.
- **Werkzeuge:** `app.py` von Great Wall, Athen und Wien lesen die Nummer aus `version.json` im Wurzelordner.
- Speicherschlüssel der Einstellungen (`hhm-…` usw.) und Cache-Namen der Service Worker unverändert.
