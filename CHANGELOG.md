# Changelog

Alle nennenswerten Änderungen an diesem Repository – jeweils auf Deutsch und Englisch.
Versionen folgen [SemVer](https://semver.org/lang/de/).

---

## [2.1.1] – 2026-12-31

### Deutsch

**Behoben**

* **Karte: `zone: zone.home` und andere Zonen-Entitäten werden akzeptiert.** Bisher kannte
  `zone` nur die Schlüsselwörter `auto`, `home`, `oberort`, `unterort`, `seepark` –
  `zone: zone.home` ergab „Unknown zone“. Jetzt nimmt die Karte auch eine Zonen-Entität
  (`zone.home`, `zone.schule`, …) und verwendet deren Koordinaten für die Gebietserkennung.
* **Karte: `zone: home` hat Vorrang vor `street`.** Waren beide gesetzt, bestimmte die Straße
  das Gebiet – bei geteilten Straßen wie der Ortsstraße kam so das falsche Gebiet (Oberort
  statt Unterort) heraus. Bei `zone: home` (oder einer Zonen-Entität) entscheidet jetzt die
  Adresse; `street` gilt nur noch bei `zone: auto`.
* **Karte: Straßennamen werden unabhängig von der Schreibweise erkannt** (`ortsstraße` →
  `Ortsstraße`); auch den Hinweis „geteilte Straße“ gibt es jetzt bei jeder Schreibweise.

### English

**Fixed**

* **Card: `zone: zone.home` and other zone entities are accepted.** Previously `zone` only knew
  the keywords `auto`, `home`, `oberort`, `unterort`, `seepark`, so `zone: zone.home` raised
  "Unknown zone". The card now also accepts a zone entity (`zone.home`, `zone.schule`, …) and
  uses its coordinates for the area detection.
* **Card: `zone: home` takes precedence over `street`.** When both were set, the street
  decided the area – for shared streets such as the Ortsstraße that produced the wrong area
  (Oberort instead of Unterort). With `zone: home` (or a zone entity) the address now decides;
  `street` only applies with `zone: auto`.
* **Card: street names are matched regardless of case** (`ortsstraße` → `Ortsstraße`); the
  "shared street" notice now appears for any spelling as well.

[2.1.1]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v2.1.1

---

## [2.1.0] – 2026-12-31

### Deutsch

**Neu**

* **Termine 2027** aus dem amtlichen Müllabfuhrplan (`Muellkalender-2027_web.pdf`): neuer
  Datensatz `data/voesendorf_waste_2027.json`, neue ICS-Kalender
  `Abfallkalender_Voesendorf_<Gebiet>_2027.ics` und eine mit den 2027-Terminen gebaute
  Lovelace-Karte. Die 2026-Dateien bleiben im Repository.
* **Lovelace-Karte: Abfuhrgebiet aus der Home-Adresse.** Mit `zone: home` ermittelt die Karte
  das Gebiet aus den Koordinaten von `zone.home` (ersatzweise
  `hass.config.latitude/longitude`) anhand der eingebetteten Straßengeometrien
  (`data/streets.geojson`: Siedlungsflächen und nächstgelegene Straße, bis 300 m Entfernung).
  Andere Gebiete, Straßen oder „Alle Bereiche“ lassen sich weiter in den Auswahlfeldern
  wählen; die Auswahl wird gespeichert und hat Vorrang vor der Home-Adresse. Der neue
  Eintrag „Heimatadresse (Home)“ in der Gebietsauswahl schaltet zurück auf die Home-Adresse.
* **Jahresplatzhalter in der ICS-Quelle:** Die Beispiele in README und `tools/build_ics.py`
  verwenden jetzt `..._{%Y}.ics` (unterstützt von `waste_collection_schedule` ab 3.0.0),
  damit der Jahreswechsel ohne Änderung der Konfiguration funktioniert.

**Geändert**

* `tools/parse_calendar_pdf.py`: 2027-PDF-URL, `--year 2027` und `NO_COLLECTION_DAYS`
  (die Prüfung akzeptiert Verschiebungen auch an Tagen ohne Abholung wie Allerseelen).
* `tools/build_data.py`: Feiertage und Tage ohne Abholung 2027, ASZ-Schließtage,
  Blumenerde-Aktion 2027 (17. April und 22. Mai, Ersatztermine 24. April und 29. Mai) sowie
  „Neuer Standort folgt 2027“.
* `tools/build_card.py`: bettet zusätzlich die Straßengeometrie für die Home-Adresserkennung ein.
* `tools/fetch_street_geometry.py`: auf 2027 aktualisiert, `data/streets.geojson` neu geladen.
* Tests: `tests/test_ics.py`, `tests/test_places.py` (2027-Datensatz) und
  `tests/test_upstream_source.py` (prüft alle Datenjahre); `TEST_CASES` in `voesendorf_at.py`
  um 2027 ergänzt.

### English

**New**

* **2027 dates** from the official waste calendar PDF (`Muellkalender-2027_web.pdf`): new
  data set `data/voesendorf_waste_2027.json`, new ICS calendars
  `Abfallkalender_Voesendorf_<area>_2027.ics` and a Lovelace card built with the 2027 dates.
  The 2026 files stay in the repository.
* **Lovelace card: collection area from the home address.** With `zone: home` the card derives
  the area from the `zone.home` coordinates (falling back to
  `hass.config.latitude/longitude`) using the bundled street geometry (`data/streets.geojson`:
  settlement areas and nearest street, up to 300 m). Other areas, streets or "All areas" can
  still be chosen in the pickers; that choice is stored and takes precedence over the home
  address. The new "Home address" entry in the area picker switches back to the home address.
* **Year placeholder in the ICS source:** the examples in README and `tools/build_ics.py` now
  use `..._{%Y}.ics` (supported by `waste_collection_schedule` 3.0.0+), so the year changes
  without editing the configuration.

**Changed**

* `tools/parse_calendar_pdf.py`: 2027 PDF URL, `--year 2027` and `NO_COLLECTION_DAYS`
  (the validation accepts shifts next to non-collection days such as Allerseelen as well).
* `tools/build_data.py`: 2027 holidays and non-collection days, recycling centre closures,
  2027 compost campaign (17 April and 22 May, replacement dates 24 April and 29 May) and
  "Neuer Standort folgt 2027".
* `tools/build_card.py`: also inlines the street geometry for the home address detection.
* `tools/fetch_street_geometry.py`: updated to 2027, `data/streets.geojson` re-fetched.
* Tests: `tests/test_ics.py`, `tests/test_places.py` (2027 data set) and
  `tests/test_upstream_source.py` (checks all data years); `TEST_CASES` in `voesendorf_at.py`
  extended with 2027.

[2.1.0]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v2.1.0

---

## [2.0.1] – 2026-10-09

### Deutsch

**Behoben**

* **Die Quelle `voesendorf_at` für `waste_collection_schedule` ließ sich nicht abrufen**
  (`AttributeError: 'LegacyCollection' object has no attribute 't'`). Beim Sortieren der Termine
  wurde auf `entry.t` zugegriffen. `t` ist aber nur der Name des Übergabeparameters – das Objekt
  stellt die Abfallart als `entry.type` bereit. Ab `waste_collection_schedule` 3.x liefert der
  Altaufruf `Collection(date=…, t=…)` sogar einen `LegacyCollection`, der gar kein `t` kennt.
  Die Sortierung verwendet jetzt `entry.type` und funktioniert damit auf 2.x und 3.x.
* **Der Offline-Test `tests/test_upstream_source.py`** bildet die echte Klasse nach
  (Übergabeparameter `t`, Attribut `type`) und hätte den Fehler damit erkannt.

### English

**Fixed**

* **The `voesendorf_at` source for `waste_collection_schedule` failed to fetch**
  (`AttributeError: 'LegacyCollection' object has no attribute 't'`). Sorting the collections read
  `entry.t`, but `t` is only the constructor keyword – the object exposes the waste type as
  `entry.type`. On `waste_collection_schedule` 3.x the legacy `Collection(date=…, t=…)` call even
  returns a `LegacyCollection`, which has no `t` attribute at all. Sorting now uses `entry.type`,
  which works on both 2.x and 3.x.
* **The offline test `tests/test_upstream_source.py`** now mirrors the real class (keyword `t`,
  attribute `type`), so it catches this regression.

[2.0.1]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v2.0.1

---

## [2.0.0] – 2026-09-24

### Deutsch

**Entfernt (BREAKING)**

* **Die Karte ist aus der Lovelace-Karte entfernt.** Weder Kartenkacheln noch Leaflet noch
  die aus den Straßengeometrien gezeichnete Ersatzkarte: die Karte braucht keine
  Internetverbindung, keinen Kartenproxy und kein CDN mehr. Sie lädt damit nichts nach außen
  und kann nicht mehr leer bleiben – genau das war zuletzt passiert: Leaflet maß den
  Kartenbereich mit 0 px Breite und am Ende war nur noch sein eigener Hinweis mit dem kleinen
  blau-gelben Flaggen-Symbol zu sehen.
* **Entfernte Optionen:** `show_map`, `map_height`, `tile_source`, `tile_url`,
  `tile_attribution`, `tile_fallback`. Solche Angaben in einer bestehenden
  Dashboard-Konfiguration werden ignoriert (Home Assistant meldet unbekannte Optionen nicht
  als Fehler) und können gelöscht werden.
* **Unverändert** bleiben die nächsten Abholungen, die Monatsansicht, die Straßenauswahl
  (sie sagt weiter, welches Abfuhrgebiet zu deiner Straße gehört) und die Details im Popup.
* `dist/voesendorf-waste-card.js` ist dadurch von 139 kB auf 41 kB geschrumpft (die
  Straßengeometrien und der Leaflet-Code werden nicht mehr gebraucht); `tools/build_card.py`
  bettet keine Geometrie mehr ein.
* **Karte gewünscht?** Die mitgelieferten Sammelstellen (ASZ, Müllinseln,
  Grünschnittcontainer) lassen sich mit der **eingebauten Kartenkarte** anzeigen – Paket und
  Anleitung: `packages/voesendorf_places.yaml` und `docs/PLACES.md`.

### English

**Removed (BREAKING)**

* **The map has been removed from the Lovelace card.** Neither map tiles nor Leaflet nor the
  fallback drawing of the bundled street geometry: the card no longer needs a network
  connection, a map proxy or a CDN. It therefore loads nothing from outside and can no longer
  stay empty – which is exactly what happened last: Leaflet measured the map area as 0 px wide
  and all that was left was its own attribution with the little blue/yellow flag logo.
* **Removed options:** `show_map`, `map_height`, `tile_source`, `tile_url`,
  `tile_attribution`, `tile_fallback`. Such entries in an existing dashboard configuration are
  ignored (Home Assistant does not report unknown options as errors) and can be deleted.
* **Unchanged:** the next collections, the month view, the street picker (it still tells you
  which collection area your street belongs to) and the details popup.
* `dist/voesendorf-waste-card.js` shrank from 139 kB to 41 kB (the street geometry and the
  Leaflet code are gone); `tools/build_card.py` no longer inlines any geometry.
* **Need a map?** The bundled collection points (recycling centre, waste islands, green-waste
  containers) can be shown with the **built-in map card** – package and instructions:
  `packages/voesendorf_places.yaml` and `docs/PLACES.md`.

[2.0.0]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v2.0.0

---

## [1.4.1] – 2026-09-24

### Deutsch

**Behoben**

* **Leere Karte (nur der Leaflet-Hinweis mit seinem Flaggen-Symbol war zu sehen).** Wird die
  Karte gerendert, bevor das Dashboard den Kartenbereich gelayoutet hat, misst Leaflet ihn mit
  0 px Breite. Dann fordert Leaflet überhaupt keine Kachel an – es kann also auch keine
  fehlschlagen – und weil die Ansicht nie gesetzt wurde, war auch `invalidateSize()` wirkungslos
  (es tut bis zum ersten `setView` nichts). Ergebnis: ein leerer Kasten, in dem nur der
  Leaflet-Hinweis unten rechts mit seinem kleinen blau-gelben Flaggen-Symbol stand; der
  automatische Rückfall auf die Offline-Karte griff nicht.
* **Jetzt wartet die Karte auf eine nutzbare Größe**, bevor Leaflet sie erstellt, holt das
  Anpassen der Ansicht bei einer späteren Größenänderung nach und schaltet nach 5 Sekunden
  ohne eine einzige geladene Kachel auf die Offline-Karte zurück – samt Hinweis, warum.
* Wird die Karte währenddessen neu aufgebaut (Gebietswechsel, Neuzeichnen), kann der ältere
  Aufbau den neueren nicht mehr überschreiben.

### English

**Fixed**

* **Empty map (only Leaflet's attribution, including its flag logo, was visible).** When the
  card renders before the dashboard has laid out the map area, Leaflet measures it as 0 px
  wide. It then requests no tile at all – so none can fail – and because no view was ever set,
  `invalidateSize()` did nothing either (it is a no-op until the first `setView`). The result
  was an empty box showing only Leaflet's attribution with its small blue/yellow flag, and the
  automatic fallback to the offline map never ran.
* **The map now waits for a usable size** before Leaflet is created, re-fits the view when the
  size appears later, and switches to the offline map (with a notice explaining why) after
  5 seconds without a single loaded tile.
* A re-render during that time (area change, redraw) can no longer be overwritten by the
  older run.

[1.4.1]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v1.4.1

---

## [1.4.0] – 2026-09-24

### Deutsch

**Geändert**

* **Kartenkacheln sind jetzt der Standard.** Die Lovelace-Karte zeichnet die Karte nicht
  mehr von sich aus, sondern lädt echte OpenStreetMap-Kacheln – über den Kartenproxy der
  eigenen Home-Assistant-Instanz (`map_tiles`, wie die eingebaute Kartenkarte): Token von
  `map_tiles/access_token` (rotiert alle 30 Minuten), Kacheln von
  `/api/map_tiles/raster/{z}/{x}/{y}.png?token=…`. Core ruft sie serverseitig mit
  identifizierendem `User-Agent` ab und cacht sie, deshalb greift die Sperre für
  eingebettete Karten nicht mehr. Konfiguration ist dafür nicht nötig – es genügt
  Home Assistant 2026.9 oder neuer.

**Neu**

* **`tile_source: offline`** schaltet die Kacheln ab: die Straßen der drei Gebiete werden
  dann aus den mitgelieferten Geometrien als SVG gezeichnet – ohne Netzzugriff und ohne
  Leaflet-Download. `tile_source: custom` (zusammen mit `tile_url`) bleibt für einen
  eigenen Kachelserver.
* **Karte aus- und einblenden.** Neben der Kartenüberschrift sitzt jetzt ein Knopf
  *Karte ausblenden* / *Karte einblenden*. Er zuklappt die Karte samt Legende und
  Hinweisen – ohne die Dashboard-Konfiguration zu ändern – und merkt sich die Wahl im
  Browser (wie schon Straße und Gebiet). `show_map: false` lässt die Karte weiterhin
  ganz weg.
* Scheitert der Kartenproxy oder die Kachelauslieferung, zeigt die Karte automatisch die
  Offline-Darstellung und **erklärt im Hinweis unter der Karte, warum** (Kartenproxy nicht
  erreichbar bzw. Kachelserver blockiert). Vorher passierte das ohne Hinweis.

**Hinweise**

* Bestehende Karten ohne `tile_source` zeigen ab dieser Version Kacheln. Wer die reine
  Offline-Karte will, setzt `tile_source: offline`.
* Die Karte setzt **Home Assistant 2026.9 oder neuer** voraus (`hacs.json`).

### English

**Changed**

* **Map tiles are now the default.** The Lovelace card no longer draws the map on its own
  by default – it loads real OpenStreetMap tiles through your own Home Assistant
  instance's map tile proxy (`map_tiles`, the same one the built-in map card uses): token
  from `map_tiles/access_token` (rotates every 30 minutes), tiles from
  `/api/map_tiles/raster/{z}/{x}/{y}.png?token=…`. Core fetches them server-side with an
  identifying `User-Agent` and caches them, so the embedded-map block never applies. No
  configuration needed – Home Assistant 2026.9 or newer is enough.

**New**

* **`tile_source: offline`** turns the tiles off: the streets of the three collection
  areas are then drawn from the bundled geometry as SVG – no network access, no Leaflet
  download. `tile_source: custom` (together with `tile_url`) still points at your own tile
  server.
* **Hide/show the map.** A button next to the map heading (*Hide map* / *Show map*)
  collapses the map together with its legend and notices – without touching the dashboard
  configuration – and remembers the choice in the browser (like street and area already).
  `show_map: false` still removes the map entirely.
* If the tile proxy or the tile delivery fails, the card automatically shows the offline
  rendering and **explains why in the notice below the map** (tile proxy not reachable or
  tile server blocked). Previously this happened silently.

**Notes**

* Existing cards without `tile_source` show tiles from this version on. Set
  `tile_source: offline` for the tile-less rendering.
* The card still requires **Home Assistant 2026.9 or newer** (`hacs.json`).

[1.4.0]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v1.4.0

---

## [1.3.0] – 2026-09-20

### Deutsch

**Geändert**

* **Kompakte Karte:** Die Jahresübersicht über alle 12 Monate ist weg. Die Karte zeigt
  jetzt **nur den aktuellen Monat** als Kalender. Kleine Pfeile neben dem Monatsnamen
  blättern durch das Kalenderjahr (innerhalb 2026), ein Punkt-Button springt zum aktuellen
  Monat zurück.
* **Details im Popup:** Container im Gebiet, Hinweise und Zusatztermine (ASZ, Sperrmüll,
  Blumenerde) liegen hinter einem Info-Symbol in der Kopfzeile und öffnen sich als Dialog.
  Schließen mit ✕, Esc oder Klick daneben. Dadurch belegt die Karte auf dem Dashboard
  deutlich weniger Platz.
* Der Info-Button erscheint nur, wenn es etwas anzuzeigen gibt; mit `show_extras: false`
  fehlen die Zusatztermine weiterhin. Nach Mitternacht springt die Ansicht automatisch
  wieder auf den aktuellen Monat.

### English

**Changed**

* **Compact card:** the twelve-month year overview is gone. The card now shows a **single
  month** calendar. Small arrows next to the month name page through the calendar year
  (within 2026), a dot button jumps back to the current month.
* **Details in a popup:** containers, notes and extra dates (recycling centre, bulky waste,
  compost campaign) moved behind an info icon in the header and open as a dialog. Close it
  with ✕, Esc or a click outside. The card now uses far less dashboard space.
* The info button only appears when there is something to show; `show_extras: false` still
  hides the extra dates. After midnight the view snaps back to the current month.

[1.3.0]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v1.3.0

---

## [1.2.0] – 2026-09-20

Erste veröffentlichte Version – vorher lag nur das amtliche PDF im Repository.
First published release.

### Deutsch

**Neu**

* **Amtliche Daten 2026 ausgelesen.** Der Müllabfuhrplan der Marktgemeinde Vösendorf wurde
  automatisch ausgewertet: alle drei Abfuhrgebiete (Oberort, Unterort, Seepark) mit je
  **76 Abholterminen** (26 × Restmüll 14-tägig, 13 × Restmüll 4-wöchig, 37 × Biomüll),
  inklusive Feiertagsverschiebungen (z. B. Unterort 06.01. → 07.01., 08.12. → 07.12.).
* **Kalenderdateien.** Je Abfuhrgebiet eine `.ics`-Datei mit 80 Terminen (inkl.
  Blumenerde-Aktion), RFC 5545, Zeitzone Europe/Vienna, gefaltet auf 75 Oktette – geeignet
  für Home Assistant, Google Kalender, Outlook …
* **JSON-Datensatz** `data/voesendorf_waste_2026.json` mit Terminen, Straßenlisten je
  Gebiet, Feiertagen, Containern und Zusatzinfos (ASZ, Sperrmüll, Blumenerde).
* **Lovelace-Karte** `dist/voesendorf-waste-card.js` (v1.2.0), eigenständig und ohne
  Integration nutzbar: nächste Abholungen, Jahresübersicht im Farbdesign des amtlichen
  PDFs, Karte der drei Gebiete, Straßenauswahl mit Speicherung im Browser, Zusatztermine.
  Umschaltbar zwischen Deutsch und Englisch.
* **Karte ohne Kartenkacheln (Standard).** Die Straßen der drei Gebiete werden aus den
  mitgelieferten Geometrien (`data/streets.geojson`) als SVG gezeichnet – die Karte kommt
  komplett ohne externe Anfragen aus.
* **Optional echte Kacheln.** `tile_source: ha` lädt die Kacheln über den Kartenproxy der
  eigenen Home-Assistant-Instanz (die OSM-Kacheln kommen serverseitig mit
  identifizierendem User-Agent und Cache), `tile_url` erlaubt einen eigenen Kachelserver.
  Schlägt das fehl, schaltet die Karte automatisch auf die Offline-Darstellung zurück.
* **`packages/voesendorf_places.yaml`** für die eingebaute Kartenkarte: 14 Sensoren mit
  Koordinaten für ASZ (Johannisweg 1), Blumenerde-Aktion, Müllinsel Benyasiedlung und alle
  Grünschnittcontainer.
* **Quelle für `waste_collection_schedule`** (`zone: oberort | unterort | seepark`), damit
  die Termine in Home Assistant automatisch aktualisiert werden.
* **Werkzeuge** in `tools/`: PDF-Parser mit Selbstprüfung, Daten- und ICS-Generator,
  Overpass-Import der Straßengeometrien, Standort-Resolver, Karten-Build.
* **Tests** in `tests/`: ICS-Validierung, Abgleich der Upstream-Quelle mit dem Datensatz,
  Prüfung des Standort-Pakets.

**Behoben**

* Fehlende und verschobene Biomüll-Termine: im PDF sind benachbarte Zellen gleicher Farbe
  zu einem breiten Rechteck zusammengefasst; der Parser ordnet sie jetzt allen überdeckten
  Monatsspalten zu.
* Falsche Gebietszuordnungen und Beschreibungen in den Kalenderdateien.
* Direkte Kachelabrufe bei `tile.openstreetmap.org`, die von den freiwillig betriebenen
  OSM-Servern blockiert werden ([osm.wiki/Blocked](https://osm.wiki/Blocked)).
* Robustheit der Karte: erneutes Einbinden der Ressource führt nicht mehr zu einem Fehler,
  und die Straßensuche ist auch auf Geräten ohne vorherige Auswahl gefüllt.

**Hinweise**

* Die Karte setzt **Home Assistant 2026.9 oder neuer** voraus (`hacs.json`).
* `tile_source: ha` nutzt eine interne Schnittstelle (`map_tiles/access_token`) und fällt
  bei Fehlern auf die Offline-Karte zurück – die Termine funktionieren immer.
* Der Blumenerde-Standort **Karglhaus** ist nicht enthalten: weder OpenStreetMap noch die
  Adressliste der Gemeinde kennen ihn. Details in [`docs/PLACES.md`](docs/PLACES.md).

### English

**Added**

* **Official 2026 data extracted.** Vösendorf's official waste calendar PDF is parsed
  automatically: all three collection areas (Oberort, Unterort, Seepark) with **76
  collection dates** each (26 × residual waste fortnightly, 13 × residual waste every four
  weeks, 37 × biowaste), including public-holiday shifts.
* **Calendar files.** One `.ics` per area with 80 events (incl. the compost campaign),
  RFC 5545, Europe/Vienna timezone, folded to 75 octets – ready for Home Assistant, Google
  Calendar or Outlook.
* **JSON data set** `data/voesendorf_waste_2026.json` with dates, street lists per area,
  public holidays, container sites and extra services (recycling centre, bulky waste,
  compost campaign).
* **Lovelace card** `dist/voesendorf-waste-card.js` (v1.2.0) – self-contained, no
  integration required: next collections, a year overview in the official PDF's colours, a
  map of the three areas, street picker persisted in the browser, and the extra services.
  German and English.
* **Map without map tiles (default).** Street geometry ships with the card
  (`data/streets.geojson`) and is drawn as SVG, so the map performs no external request at
  all.
* **Real tiles optional.** `tile_source: ha` loads tiles through your own Home Assistant
  instance (core proxies the OSM tiles server-side with an identifying User-Agent and a
  cache), `tile_url` points to your own tile server. If that fails the card falls back to
  the offline map automatically.
* **`packages/voesendorf_places.yaml`** for the built-in map card: 14 sensors with
  coordinates for the recycling centre (Johannisweg 1), the compost campaign sites, the
  Benyasiedlung waste island and every green-waste container.
* **Source for `waste_collection_schedule`** (`zone: oberort | unterort | seepark`) so the
  dates update automatically in Home Assistant.
* **Tools** in `tools/`: self-validating PDF parser, data and ICS generators, Overpass
  importer for the street geometry, place resolver and the card build.
* **Tests** in `tests/`: ICS validation, upstream source compared against the data set,
  consistency check for the places package.

**Fixed**

* Missing and shifted biowaste dates: adjacent cells of the same colour are merged into one
  wide rectangle in the PDF; the parser now assigns them to every month column they cover.
* Wrong area assignments and descriptions in the calendar files.
* Direct tile requests to `tile.openstreetmap.org`, which the volunteer-run OSM servers
  block ([osm.wiki/Blocked](https://osm.wiki/Blocked)).
* Card robustness: registering the resource twice no longer throws, and the street list is
  populated even without a previous selection.

**Notes**

* The card requires **Home Assistant 2026.9 or newer** (`hacs.json`).
* `tile_source: ha` uses an internal interface (`map_tiles/access_token`) and falls back to
  the offline map on failure – the collection dates always work.
* The **Karglhaus** compost site is not included: neither OpenStreetMap nor the
  municipality's address list knows it. See [`docs/PLACES.md`](docs/PLACES.md).

[1.2.0]: https://github.com/acdcnow/voesendorf-wastecalendar/releases/tag/v1.2.0
