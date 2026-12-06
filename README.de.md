# Skyscope for MSFS 2024

![Skyscope – Live-Flugverkehr, Wetter und Flughäfen auf einer Karte](screenshots/banner.webp)

**Echter Live-Flugverkehr, Flughafenwetter (METAR/TAF), Regenradar und Flughafeninfos auf einer Karte – als Begleiter für deine Flüge in MSFS 2024. Weltweit, nur mit kostenlosen Datenquellen.**

[![Latest release](https://img.shields.io/github/v/release/plerzelwupp/msfs2024-skyscope?label=download)](https://github.com/plerzelwupp/msfs2024-skyscope/releases/latest)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)
![MSFS 2024](https://img.shields.io/badge/MSFS-2024-0b5)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

🇬🇧 **English version:** [README.md](README.md)

## Worum es geht

Skyscope ist ein **Hobbyprojekt** aus der Flugsimulations-Community. Angefangen hat es mit der Idee, eines dieser runden ADS-B-Displays für den Schreibtisch nachzubauen. Daraus wurde eine Web-App, die im Browser läuft, neben dem Simulator oder auf einem zweiten Bildschirm.

**Was das mit MSFS 2024 zu tun hat:** MSFS 2024 fliegt mit echtem Live-Wetter und Live-Verkehr. Skyscope zeigt genau diese echte Welt vor und während deines Flugs: aktuelles METAR und TAF an Start- und Zielflughafen, die vermutlich aktive Piste und wie stark der Seitenwind ist, Regenzellen entlang der Strecke und den echten Verkehr rund um den Platz. Unter Windows zeigt Skyscope außerdem **dein eigenes Flugzeug aus MSFS 2024** mitten im echten Verkehr (über SimConnect, optional, siehe [unten](#eigenes-flugzeug-aus-msfs-anzeigen-optional-windows)).

Ja, es gibt Flightradar24, ADS-B Exchange, tar1090, Windy und viele andere, und die können mehr. Skyscope will keine davon ersetzen. Es ist ein Spielplatz, der Flugzeuge, Wetter und Flughafen auf **einer** ruhigen, aufgeräumten Oberfläche zeigt, ohne Werbung, ohne Konto und ohne API-Schlüssel.

**Nicht für die Flugnavigation oder Flugplanung verwenden.** Alle Daten kommen ohne Gewähr von Dritten, können verzögert, lückenhaft oder falsch sein.

## Was es kann

**Karte**
- Kartenansicht über den ganzen Bildschirm, mit Maus und Touch verschiebbar und zoombar
- Sechs Grundkarten: Esri Grau (Standard), OpenStreetMap, OpenStreetMap Deutschland, OpenTopoMap, Esri Topografie und Satellit
- Helles und dunkles Design oder automatisch nach Systemeinstellung; farbige Karten werden im dunklen Design abgedunkelt
- Ebenen einzeln schaltbar: Flugzeuge, Flughäfen & METAR, Regenradar, Nachtseite (wo gerade Nacht ist)
- Einheiten umschaltbar: kt · ft oder km/h · m
- Oberfläche auf Deutsch oder Englisch: startet in der Sprache des Browsers, umschaltbar unter *Sprache* in der Ebenen-Leiste

**Eigenes Flugzeug aus MSFS 2024 (Windows, optional)**
- Dein Flugzeug aus dem Simulator auf der Karte, mit Spur, mitten im echten Verkehr
- Höhe, Höhe über Grund, IAS, Geschwindigkeit über Grund, Kurs, Steigrate und nächster Flughafen; „Folgen“, Taste **M** und ein pinker Flugzeug-Knopf in der Suchleiste

**Flugzeuge (live)**
- Positionen alle 7 Sekunden, dazwischen flüssig weitergerechnet
- Symbole nach Flughöhe eingefärbt, mit Legende
- Klick auf ein Flugzeug zeigt Rufzeichen, Typ, Kennzeichen, Höhe, Geschwindigkeit, Steigrate, Kurs und Squawk
- Strecke (Start → Ziel) mit Fortschrittsbalken und Restdistanz, laut Routendatenbank
- Flugspur und Höhenprofil seit Beobachtungsbeginn
- Foto des Flugzeugs mit Bildnachweis (planespotters.net)
- „Folgen“ hält das Flugzeug in der Bildmitte

**Flughäfen**
- Rund 48.000 Flughäfen weltweit; je nach Zoom werden große, mittlere oder auch kleine Plätze gezeigt
- Punkte in den Farben der Flugwetterkategorie aus dem aktuellen METAR (VFR, MVFR, IFR, LIFR)
- Suche nach Name, Stadt, IATA- oder ICAO-Code, auch mit Umlauten („köln“, „münchen“), und nach Flügen im Kartenausschnitt
- Favoriten (★) und zuletzt benutzte Flughäfen als Schnellwahl
- Knopf ⌖: Liste der 10 nächsten Flugplätze (auch kleine) mit Entfernung und Richtung – bei verbundenem MSFS rund um dein Flugzeug, sonst rund um den Standort des Browsers; aktualisiert sich während des Flugs
- Klick auf den Flughafennamen (oder das Rufzeichen eines Flugzeugs) zentriert die Karte wieder

**Panel zum Flughafen**
- **Übersicht:** METAR übersetzt (Wind, Sicht, Temperatur/Taupunkt, QNH, Wolken, Wetter) plus Rohtext; Pistenliste mit Gegen- und Seitenwindanteil und hervorgehobener bester Piste; Pisten maßstäblich auf der Karte; Funkfrequenzen
- **Wetter:** aktuelles Wetter, Stundenvorschau und 5-Tage-Ausblick (Modellwerte)
- **TAF:** Vorhersage als Tabelle (TEMPO, BECMG, PROB) plus Rohtext
- **Verkehr:** An- und Abflüge sowie Flugzeuge am Boden im Umkreis von 20 NM, dazu die vermutlich aktive Piste, abgeleitet aus den Kursen anfliegender Flugzeuge

**Regenradar**
- Die letzten zwei Stunden in 10-Minuten-Schritten, mit Zeitleiste und Abspielknopf

**Bedienung**
- Tastenkürzel: `/` Suche · `Esc` schließen · `F` Flugzeug folgen · `R` Regenradar an/aus
- Alle Einstellungen bleiben im Browser gespeichert (localStorage), es gibt kein Konto
- Auch auf dem Tablet und Handy bedienbar; das Panel klappt dann nach unten
- Ein Schalter in den Einstellungen macht Skyscope auf Tablet oder Handy im Heimnetz verfügbar, z. B. als zweiten Bildschirm neben dem Simulator

## Screenshots

| | |
|---|---|
| ![Flughafen im hellen Design](screenshots/02-flughafen-hell.jpg) | ![Verkehr am Flughafen](screenshots/03-verkehr.jpg) |
| ![TAF](screenshots/04-taf.jpg) | ![Regenradar](screenshots/05-regenradar.jpg) |
| ![Flugzeug mit Foto und Strecke](screenshots/06-flugzeug.jpg) | ![Suche](screenshots/01-suche.jpg) |

## Installation

Es gibt zwei Wege: das **fertige Programm**, für das nichts installiert werden muss, oder der Start **mit Python**.

### Weg A: Fertiges Programm (ohne Python)

1. Auf der Seite **[Releases](https://github.com/plerzelwupp/msfs2024-skyscope/releases/latest)** die Datei für dein System herunterladen:

   | System | Datei |
   |---|---|
   | Windows 10/11 | `Skyscope-windows.exe` |
   | macOS (Apple Silicon) | `Skyscope-macos.zip` |
   | Linux (x86-64) | `Skyscope-linux.tar.gz` |

2. Starten:
   - **Windows:** Doppelklick auf `Skyscope-windows.exe`. Beim ersten Start warnt Windows eventuell mit „Der Computer wurde durch Windows geschützt“, weil das Programm nicht signiert ist. Dann auf **Weitere Informationen → Trotzdem ausführen** klicken.
   - **macOS:** ZIP entpacken. Beim ersten Mal **Rechtsklick auf `Skyscope` → Öffnen → Öffnen**, weil das Programm nicht von Apple beglaubigt ist. Es öffnet sich ein Terminalfenster.
   - **Linux:** `tar xzf Skyscope-linux.tar.gz` und dann `./Skyscope` starten.
3. Der Browser öffnet sich von selbst mit Skyscope. Falls nicht: <http://localhost:8765> aufrufen.

Das Konsolenfenster muss offen bleiben, solange Skyscope läuft. Schließt du es, ist Skyscope beendet.

Das Programm enthält Python, die Seite und die Flughafendaten. Es ist deshalb je nach System 10–22 MB groß und braucht nach einem Doppelklick ein bis zwei Sekunden zum Start.

### Weg B: Mit Python

Voraussetzung ist **Python 3.9 oder neuer**. Es braucht keine Zusatzpakete und kein `pip install`.

**Windows**

1. Python installieren von <https://www.python.org/downloads/>. Im Installer unbedingt **„Add python.exe to PATH“** anhaken.
2. Skyscope herunterladen: auf GitHub **Code → Download ZIP** und entpacken. Oder mit Git:
   ```powershell
   git clone https://github.com/plerzelwupp/msfs2024-skyscope.git
   ```
3. Im Ordner PowerShell öffnen. Im Explorer geht das so: in die Adresszeile `powershell` tippen und Enter drücken.
4. Starten:
   ```powershell
   python server.py
   ```
   Der Browser öffnet sich mit <http://localhost:8765>. Beenden mit `Strg+C`.

**macOS / Linux**

```bash
git clone https://github.com/plerzelwupp/msfs2024-skyscope.git
cd msfs2024-skyscope
python3 server.py
```

**Aktualisieren** (bei Git): im Ordner `git pull` und Skyscope neu starten.

### Startoptionen

Die Optionen gelten für beide Wege, also auch für das fertige Programm (zum Beispiel `Skyscope-windows.exe --port 9000`):

| Option | Wirkung |
|---|---|
| `--port 9000` | anderer Port statt 8765 (auch über die Umgebungsvariable `SKYSCOPE_PORT`) |
| `--no-browser` | Browser nicht automatisch öffnen |
| `--no-sim` | keine Verbindung zum Microsoft Flight Simulator (SimConnect) |
| `--host 0.0.0.0` | Skyscope im ganzen lokalen Netz erreichbar machen. **Ohne Passwort**, also nur im eigenen Netz verwenden. Für ein Tablet geht es einfacher mit dem Schalter in den Einstellungen (siehe [unten](#auf-tablet-oder-handy-anzeigen-heimnetz)); der funktioniert auch mit dem fertigen Programm. |

### Wichtig

- **Die Datei `public/index.html` nicht direkt per Doppelklick öffnen.** Die Seite braucht den kleinen Server, weil mehrere Datenquellen keine direkten Browser-Abfragen erlauben (CORS). Wer es trotzdem tut, bekommt einen Hinweis angezeigt.
- Läuft Skyscope schon, meldet ein zweiter Start „Port ist belegt“ und öffnet einfach den Browser.

### Eigenes Flugzeug aus MSFS anzeigen (optional, Windows)

Läuft Microsoft Flight Simulator 2024 (oder 2020) auf demselben PC, zeigt Skyscope **dein eigenes Flugzeug** auf der Karte: ein pinkes Flugzeug mit der Beschriftung „MSFS“ und seiner Spur, mitten im echten Verkehr. Ein Klick darauf (oder die Taste **M**) zeigt Höhe, Höhe über Grund, IAS, Geschwindigkeit über Grund, Kurs, Steigrate und den nächsten Flughafen; **Folgen** hält es in der Mitte. Mit Live-Wetter und Live-Verkehr im Simulator siehst du dieselben METAR, denselben Seitenwind, dieselben Regenzellen und echten Flugzeuge, die der Simulator um dich herum nachbildet.

So funktioniert es: Der lokale Server liest einmal pro Sekunde die Position über **SimConnect**, die offizielle Schnittstelle des Simulators. Er liest nur und verändert nichts im Simulator. Den Verbindungsstand zeigt die Seite unter *Mein Flugzeug* in der Ebenen-Leiste.

**SimConnect.dll liegt nicht bei**, weil Microsofts Lizenz die Weitergabe nicht eindeutig erlaubt. Skyscope sucht sie in dieser Reihenfolge:

1. Umgebungsvariable `SKYSCOPE_SIMCONNECT_DLL` (Pfad zur Datei oder zu ihrem Ordner)
2. neben dem Programm (`Skyscope-windows.exe`) bzw. neben `server.py`
3. im **MSFS-SDK**: `%MSFS2024_SDK%` bzw. `%MSFS_SDK%` (setzt der SDK-Installer), außerdem `C:\MSFS 2024 SDK` und `C:\MSFS SDK`, jeweils im Unterordner `SimConnect SDK\lib`

Am einfachsten ist das kostenlose MSFS-2024-SDK (im Simulator unter *Optionen → Allgemein → Entwickler* den Entwicklermodus einschalten, dann *Hilfe → SDK Installer*). Viele Simulator-Tools bringen außerdem eine eigene `SimConnect.dll` mit, die man neben das Programm kopieren kann. Welche Datei Skyscope verwendet, steht im Konsolenfenster („MSFS: using …“).

Läuft der Simulator nicht, ändert sich nichts; *Mein Flugzeug* zeigt dann „MSFS nicht gestartet“. Ganz abschalten lässt sich die Verbindung mit `--no-sim`. Unter macOS und Linux erscheint die Ebene nicht.

### Auf Tablet oder Handy anzeigen (Heimnetz)

Skyscope lässt sich auf einem Tablet oder Handy neben dem Simulator anzeigen, zum Beispiel als zweiter Bildschirm. Skyscope läuft weiter auf dem PC; das Tablet öffnet nur die Seite.

1. Am PC **Einstellungen** öffnen (unten in der Ebenen-Leiste rechts) und **Auf Tablet/Handy im Heimnetz anzeigen** einschalten.
2. Die Einstellungen zeigen jetzt eine Adresse wie `http://192.168.178.49:8765`. Diese im Browser des Tablets eingeben, **genau so, mit `http://` am Anfang**. Sonst wechseln viele Browser still auf `https://`, blenden das in der Adresszeile aus, und die Seite lädt nicht. Tablet und PC müssen im selben WLAN bzw. Heimnetz sein, **nicht im Gäste-WLAN**. Schnelltest: Öffnet das Tablet die Seite deines Routers (bei der FRITZ!Box `http://192.168.178.1`), ist es im richtigen Netz.
3. Beim ersten Mal fragt die Windows-Firewall, ob Skyscope in Netzwerken kommunizieren darf. **Private Netzwerke** erlauben.

Der Schalter wirkt sofort ohne Neustart und bleibt beim nächsten Start eingeschaltet (gespeichert in `%APPDATA%\Skyscope\settings.json`). Es gibt **kein Passwort**: Jeder in deinem Netz kann die Seite öffnen, also nur im eigenen Netz einschalten. Skyscope nimmt nur Geräte mit privaten Heimnetz-Adressen an, und umschalten lässt sich nur am PC selbst. Ausschalten genauso.

### Fotos aktivieren (optional)

planespotters.net liefert Fotos nur, wenn jede Anfrage eine Kontaktadresse enthält. Jede Person trägt ihre eigene ein: rechts oben **Einstellungen**, oder im Flugzeug-Panel **Kontakt hinterlegen**. Dort eine E-Mail-Adresse oder Webadresse speichern.

Die Adresse bleibt im eigenen Browser gespeichert. Sie geht nur an den lokalen Server und von dort im User-Agent an planespotters.net. Sie steht nicht in den Projektdateien.

Wer den Server für mehrere Personen mit einer festen Adresse betreiben will, kann stattdessen die Umgebungsvariable `SKYSCOPE_PHOTO_CONTACT` setzen; die Angabe aus den Einstellungen hat Vorrang:

```powershell
setx SKYSCOPE_PHOTO_CONTACT "mail@example.com"
```

Unter macOS/Linux: `export SKYSCOPE_PHOTO_CONTACT="mail@example.com"`. Nach `setx` muss die Konsole neu geöffnet werden.

### Flughafendaten aktualisieren (optional)

Die Flughafenliste liegt fertig in `data/`. Für einen neuen Stand von OurAirports:

1. Die CSV-Dateien `airports.csv`, `runways.csv`, `airport-frequencies.csv` und `countries.csv` von <https://davidmegginson.github.io/ourairports-data/> in einen Ordner laden, zum Beispiel `oa/`.
2. Umwandeln:
   ```powershell
   python tools/build_airports.py oa data
   ```
3. Skyscope neu starten.

### Wenn etwas nicht geht

| Problem | Ursache und Lösung |
|---|---|
| `python` wird nicht gefunden | Python ist nicht im PATH. Neu installieren mit „Add to PATH“, oder unter Windows `py server.py` versuchen. |
| „Port 8765 ist belegt“ | Skyscope läuft schon (dann einfach <http://localhost:8765> öffnen), oder ein anderes Programm nutzt den Port. Ausweg: `--port 8766`. |
| Windows oder Virenscanner warnt vor dem Programm | Das fertige Programm ist nicht signiert, und mit PyInstaller gebaute Programme werden manchmal fälschlich gemeldet. Wer sichergehen will, nimmt Weg B mit Python; der Quellcode liegt hier offen. |
| Keine Flugzeuge | Die Ebene „Flugzeuge“ ist aus, oder adsb.fi drosselt kurz (HTTP 429). Skyscope wartet dann und versucht es erneut. Weit herausgezoomt werden nur Flugzeuge im Umkreis von 250 NM um die Kartenmitte geladen. |
| Kein Foto | Kontaktadresse fehlt (siehe oben), oder planespotters.net hat kein Foto zu diesem Flugzeug. |
| *Mein Flugzeug* zeigt „SimConnect.dll fehlt“ | Skyscope findet die Datei nicht; siehe „Eigenes Flugzeug aus MSFS anzeigen“. |
| *Mein Flugzeug* bleibt bei „MSFS nicht gestartet“ | Im Simulator einen Flug starten. Skyscope verbindet sich alle paar Sekunden selbst neu; Skyscope und Simulator müssen auf demselben PC laufen. |
| „Keine Streckendaten“ | Die Routendatenbank kennt das Rufzeichen nicht; das ist bei Privat-, Fracht- und Sonderflügen häufig. |
| Das Tablet öffnet die Seite nicht | Adresse mit `http://` am Anfang eintippen; Browser wechseln sonst oft selbst auf `https://` und blenden das aus. Tablet und PC müssen im selben Netz sein; Gäste-WLANs sperren das. Prüfen, ob die Windows-Firewall Skyscope für *Private Netzwerke* erlaubt und ob das Netz in Windows als *Privat* eingestellt ist. |
| Alte Ansicht nach einem Update | Seite mit `Strg+F5` neu laden. |

## Aufbau

```
server.py               kleiner Python-Server (nur Standardbibliothek)
simlink.py              Verbindung zu MSFS über SimConnect (Windows, optional)
public/index.html       die komplette Web-App (HTML, CSS, JavaScript in einer Datei)
data/airports.json      Flughafenliste (aus OurAirports erzeugt)
data/details.json       Pisten und Frequenzen je Flughafen
data/countries.json     Ländernamen
tools/build_airports.py wandelt die OurAirports-CSVs in die JSON-Dateien um
.github/workflows/      baut das fertige Programm für Windows, macOS und Linux
screenshots/            Bilder für diese Seite
```

Die Oberfläche nutzt [Leaflet](https://leafletjs.com) für die Karte. Es gibt kein Build-System und kein Framework. Das fertige Programm baut [GitHub Actions](.github/workflows/release.yml) mit [PyInstaller](https://pyinstaller.org) bei jeder neuen Version.

## Schnittstellen

### Interne Schnittstellen (server.py)

Der Server liefert `public/` aus und beantwortet unter `/api/…` Anfragen der Seite. Flughafendaten kommen aus der lokalen Liste. Alles andere reicht er an die Quellen weiter, mit Zwischenspeicher. Bei einem Fehler der Quelle liefert er lieber leicht veraltete Daten als gar keine.

| Endpunkt | Parameter | Quelle | Zwischenspeicher |
|---|---|---|---|
| `/api/search` | `q` (Text, Code) | lokal | – |
| `/api/apt` | `id` (ICAO, IATA oder OurAirports-Ident) | lokal, mit Pisten und Frequenzen | – |
| `/api/airports` | `bbox=s,w,n,e`, `maxtype` (0 groß, 1 mittel, 2 klein) | lokal | – |
| `/api/nearest` | `lat`, `lon` | lokal (nächster großer oder mittlerer Flughafen) | – |
| `/api/nearby` | `lat`, `lon`, `n` (1–25, Standard 10) | lokal (nächste Flugplätze aller Größen, mit Entfernung `km`) | – |
| `/api/config` | GET; POST `{"lan": true/false}` nur vom PC selbst | Heimnetz-Schalter: Stand und Adressen | – |
| `/api/sim` | – | MSFS über SimConnect (eigenes Flugzeug, Stand `connected`, `offline`, `nodll`, `off` oder `unsupported`) | live |
| `/api/metar` | `ids` (bis 20 ICAO-Codes, kommagetrennt) | aviationweather.gov | 2 min |
| `/api/metarbox` | `bbox=s,w,n,e` | aviationweather.gov | 5 min |
| `/api/taf` | `ids` | aviationweather.gov | 10 min |
| `/api/adsb` | `lat`, `lon`, `dist` (NM, 10–250, gerundet) | adsb.fi, Ausweichquelle adsb.lol | 5 s |
| `/api/route` | `cs` (Rufzeichen) | hexdb.io | 24 h |
| `/api/photo` | `hex` (ICAO-24-Bit-Adresse), Header `X-Photo-Contact` | planespotters.net | 24 h |

Positionen und Radius werden gerundet, damit kleine Kartenbewegungen dieselbe Abfrage nutzen. Abfragen an adsb.fi laufen nacheinander mit mindestens 1,1 s Abstand. Antwortet eine Quelle mit HTTP 429, wird sie 20 s lang nicht mehr gefragt.

### Externe Datenquellen

Alle Quellen sind ohne API-Schlüssel nutzbar. Ihre Bedingungen gelten unabhängig von der Lizenz dieses Projekts, und sie können sich jederzeit ändern. Stand: Dezember 2026.

| Quelle | Wofür | Abruf | Bedingungen und Lizenz (Kurzfassung) |
|---|---|---|---|
| [adsb.fi](https://github.com/adsbfi/opendata) Open Data API | Flugzeugpositionen | über den Server | Nur für **private, nicht-kommerzielle** Nutzung. Quellenangabe mit Link auf adsb.fi Pflicht. Daten dürfen nicht weiterverkauft oder lizenziert werden. Höchstens 1 Abfrage pro Sekunde. Ohne Gewähr. |
| [adsb.lol](https://www.adsb.lol) API | Ausweichquelle für Positionen | über den Server | Daten unter **ODbL 1.0**. Grenzen dynamisch (bei Tests 500 Abfragen/Tag). Ein Schlüssel für Feeder ist angekündigt. |
| [aviationweather.gov](https://aviationweather.gov/data/api/) (NOAA/NWS) | METAR, TAF | über den Server | Öffentliche Daten einer US-Behörde. Höchstens 100 Abfragen pro Minute, eigener User-Agent empfohlen. |
| [Open-Meteo](https://open-meteo.com/en/terms) | Wetter, Stunden- und Tagesvorschau | direkt aus dem Browser | Frei für **nicht-kommerzielle** Nutzung (unter 10.000 Abfragen/Tag). Daten unter **CC BY 4.0**, Quellenangabe Pflicht. |
| [RainViewer](https://www.rainviewer.com/api.html) | Regenradar | direkt aus dem Browser | Frei für private, Bildungs- und kleine Community-Projekte. Quellenangabe mit Link Pflicht. Höchstens Zoomstufe 7 und 100 Abfragen pro Minute und IP. Die Radardaten stammen von nationalen Wetterdiensten. |
| [hexdb.io](https://hexdb.io) | Strecke zum Rufzeichen | über den Server | Für private Nutzung ohne Anmeldung. Bitte zwischenspeichern, Daten ändern sich höchstens täglich. |
| [planespotters.net](https://www.planespotters.net) | Flugzeugfotos | über den Server (Abfrage), Bild direkt | Fotos sind **urheberrechtlich geschützt** (Fotograf). Name des Fotografen und Link zum Foto müssen angezeigt werden; Skyscope tut das unter jedem Bild. Kontaktadresse im User-Agent nötig. Bilder nicht speichern oder weiterverbreiten. |
| [OurAirports](https://ourairports.com/data/) | Flughäfen, Pisten, Frequenzen | lokal in `data/` | **Public Domain**. |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | Grundkarte | direkt aus dem Browser | Daten unter **ODbL**, Quellenangabe Pflicht. Kacheln nach der [Tile Usage Policy](https://operations.osmfoundation.org/policies/tiles/): kein Massenabruf, kein Vorladen. |
| [openstreetmap.de](https://www.openstreetmap.de) | Grundkarte (deutscher Stil) | direkt aus dem Browser | wie OpenStreetMap; Kacheln vom FOSSGIS e.V. |
| [OpenTopoMap](https://opentopomap.org/about) | Topografische Karte | direkt aus dem Browser | Kartenbild **CC-BY-SA 3.0**, Daten OpenStreetMap (ODbL) und SRTM. |
| [Esri](https://www.esri.com/en-us/legal/terms/web-site-service) | Grau, Topografie, Satellit | direkt aus dem Browser | Nutzung nach den Esri-Nutzungsbedingungen mit Quellenangabe (Esri und Datenpartner). Für kommerzielle Nutzung die Esri-Bedingungen prüfen. |

Die Quellenangaben stehen unten rechts auf der Karte, je nach gewählter Karte. Wer Skyscope weiterentwickelt oder öffentlich betreibt, muss sie sichtbar lassen.

### Eingebundene Bibliotheken und Schriften

| Was | Lizenz | Geladen von |
|---|---|---|
| [Leaflet](https://leafletjs.com) 1.9.4 | BSD-2-Clause | cdnjs (Cloudflare) |
| [Inter](https://rsms.me/inter/) | SIL Open Font License 1.1 | Google Fonts |
| [JetBrains Mono](https://www.jetbrains.com/lp/mono/) | SIL Open Font License 1.1 | Google Fonts |
| Python (nur im fertigen Programm enthalten) | PSF License | im Programm |
| [PyInstaller](https://pyinstaller.org) (baut das fertige Programm) | GPL 2.0 mit Ausnahme für den Bootloader; die erzeugten Programme dürfen frei weitergegeben werden | nur beim Bauen |
| [SimConnect](https://docs.flightsimulator.com/msfs2024/html/6_Programming_APIs/SimConnect/SimConnect_SDK.htm) (`SimConnect.dll`, nur für „Mein Flugzeug“) | Microsoft, Teil des MSFS-SDK | **nicht enthalten**; wird zur Laufzeit aus deinem eigenen MSFS-SDK geladen |

## Was ein öffentlicher Betrieb bedeuten würde

Skyscope ist für den Betrieb auf dem eigenen Rechner gedacht. Soll daraus eine öffentlich erreichbare Website werden, ändert sich einiges:

- **adsb.fi** erlaubt nur private, nicht-kommerzielle Nutzung, und alle Besucher teilen sich das Limit von 1 Abfrage pro Sekunde. Für mehr muss man adsb.fi anfragen.
- **Open-Meteo**, **RainViewer** und die **OSM-Kacheln** haben Grenzen für die Menge; bei vielen Nutzern braucht es eigene Zugänge oder Kachelserver.
- Die Schriften kommen von Google Fonts und die Bibliothek von cdnjs. Für eine Website in der EU sollte man beides **selbst ausliefern**: Beim Laden von Google-Servern wird die IP-Adresse der Besucher übertragen (DSGVO).
- Es bräuchte ein Impressum und eine Datenschutzerklärung.

## Lizenz

Der Code dieses Projekts steht unter der [MIT-Lizenz](LICENSE).

Für die Daten, Karten und Fotos gelten die Bedingungen der jeweiligen Quellen (siehe oben), nicht die MIT-Lizenz.

## Danke

An alle, die ADS-B-Empfänger betreiben und ihre Daten mit adsb.fi und adsb.lol teilen, an die Fotografen von planespotters.net, an OurAirports, OpenStreetMap, OpenTopoMap, Open-Meteo, RainViewer, hexdb.io und die NOAA.
