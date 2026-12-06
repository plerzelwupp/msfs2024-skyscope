# Skyscope for MSFS 2024

![Skyscope – live air traffic, weather and airports on one map](screenshots/banner.webp)

**Real-world live air traffic, airport weather (METAR/TAF), rain radar and airport details on one map – a companion for your MSFS 2024 flights. Worldwide, free data sources only.**

[![Latest release](https://img.shields.io/github/v/release/plerzelwupp/msfs2024-skyscope?label=download)](https://github.com/plerzelwupp/msfs2024-skyscope/releases/latest)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)
![MSFS 2024](https://img.shields.io/badge/MSFS-2024-0b5)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

🇩🇪 **Deutsche Anleitung:** [README.de.md](README.de.md)

## What this is

Skyscope is a **hobby project** from the flight-sim community. It started as an idea to rebuild one of those round ADS-B desk displays and turned into a web app that runs in the browser, next to the sim or on a second screen.

**What it has to do with MSFS 2024:** MSFS 2024 flies with real-world live weather and live traffic. Skyscope shows that same real world before and during your flight: the current METAR and TAF at your departure and destination, which runway is likely in use and how strong the crosswind is, rain cells along the route, and the real traffic around the airport. On Windows, Skyscope can also show **your own aircraft from MSFS 2024** among the real traffic (via SimConnect, optional, see [below](#show-your-own-aircraft-from-msfs-optional-windows)).

Yes, Flightradar24, ADS-B Exchange, tar1090, Windy and many others exist, and they do more. Skyscope doesn't try to replace any of them. It's a playground that shows aircraft, weather and airports on **one** calm, uncluttered screen, with no ads, no account and no API keys.

The user interface is available in **English and German**. It starts in your browser's language; switch any time under *Language* in the layer panel.

**Not for navigation or flight planning.** All data comes from third parties without any guarantee and may be delayed, incomplete or wrong.

## Features

**Map**
- Full-screen map with mouse and touch pan and zoom
- Six base maps: Esri Gray (default), OpenStreetMap, OpenStreetMap Germany, OpenTopoMap, Esri Topographic and Satellite
- Light and dark theme, or automatic from the system setting; colored maps are dimmed in dark mode
- Layers can be toggled one by one: aircraft, airports & METAR, rain radar, night side (where it is currently night)
- Units: kt · ft or km/h · m
- Interface language: English or German (switch in the layer panel)

**Your own aircraft from MSFS 2024 (Windows, optional)**
- Your aircraft from the sim on the map, with trail, among the real traffic
- Altitude, height above ground, IAS, ground speed, track, vertical rate and the nearest airport; "Follow", key **M** and a pink aircraft button in the search bar

**Aircraft (live)**
- Positions every 7 seconds, smoothly extrapolated in between
- Icons colored by altitude, with legend
- Click an aircraft for callsign, type, registration, altitude, speed, vertical rate, track and squawk
- Route (origin → destination) with progress bar and remaining distance, from a route database
- Flight trail and altitude profile since you started watching
- Aircraft photo with photographer credit (planespotters.net)
- "Follow" keeps the aircraft centered

**Airports**
- About 48,000 airports worldwide; large, medium or small ones are shown depending on zoom
- Dots colored by flight category from the current METAR (VFR, MVFR, IFR, LIFR)
- Search by name, city, IATA or ICAO code, including umlauts, plus flights in the visible map area
- Favorites (★) and recently used airports as quick buttons
- ⌖ button: list of the 10 nearest airfields (including small ones) with distance and direction – around your MSFS aircraft while the sim is connected, otherwise around the browser's location; updates itself during the flight
- Clicking the airport name (or the aircraft's callsign) re-centers the map

**Airport panel**
- **Overview:** decoded METAR (wind, visibility, temperature/dew point, QNH, clouds, weather) plus raw text; runway list with headwind and crosswind components, best runway highlighted; runways drawn to scale on the map; radio frequencies
- **Weather:** current conditions, hourly preview and 5-day outlook (model data)
- **TAF:** forecast as a table (TEMPO, BECMG, PROB) plus raw text
- **Traffic:** arrivals, departures and aircraft on the ground within 20 NM, plus the likely active runway, inferred from the tracks of arriving aircraft

**Rain radar**
- The last two hours in 10-minute steps, with timeline and play button

**Controls**
- Keyboard: `/` search · `Esc` close · `F` follow aircraft · `R` rain radar on/off
- All settings are stored in the browser (localStorage); there is no account
- Works on tablets and phones too; the panel moves to the bottom
- One switch in the settings makes Skyscope available on a tablet or phone in your home network, e.g. as a second screen next to the sim

## Screenshots

| | |
|---|---|
| ![Airport in light theme](screenshots/en-02-airport-light.jpg) | ![Traffic at the airport](screenshots/en-03-traffic.jpg) |
| ![TAF with rain radar](screenshots/en-04-taf.jpg) | ![Weather with rain radar](screenshots/en-05-rain-radar.jpg) |
| ![Aircraft with photo and route](screenshots/en-06-aircraft.jpg) | ![Search](screenshots/en-01-search.jpg) |

## Installation

There are two ways: the **ready-made program**, which needs nothing installed, or running it **with Python**.

### Option A: Ready-made program (no Python needed)

1. Download the file for your system from **[Releases](https://github.com/plerzelwupp/msfs2024-skyscope/releases/latest)**:

   | System | File |
   |---|---|
   | Windows 10/11 | `Skyscope-windows.exe` |
   | macOS (Apple Silicon) | `Skyscope-macos.zip` |
   | Linux (x86-64) | `Skyscope-linux.tar.gz` |

2. Start it:
   - **Windows:** double-click `Skyscope-windows.exe`. On first start, Windows may show "Windows protected your PC" because the program is not signed. Click **More info → Run anyway**.
   - **macOS:** unzip it. The first time, **right-click `Skyscope` → Open → Open**, because the program is not notarized by Apple. A Terminal window opens.
   - **Linux:** run `tar xzf Skyscope-linux.tar.gz`, then `./Skyscope`.
3. Your browser opens Skyscope automatically. If it doesn't, go to <http://localhost:8765>.

Keep the console window open while you use Skyscope; closing it stops Skyscope.

The program bundles Python, the web page and the airport data. That's why it's 10–22 MB, depending on the system, and takes a second or two to start after a double-click.

### Option B: With Python

You need **Python 3.9 or newer**. No extra packages and no `pip install`.

**Windows**

1. Install Python from <https://www.python.org/downloads/>. In the installer, be sure to tick **"Add python.exe to PATH"**.
2. Get Skyscope: on GitHub, click **Code → Download ZIP** and unpack it. Or use Git:
   ```powershell
   git clone https://github.com/plerzelwupp/msfs2024-skyscope.git
   ```
3. Open PowerShell in that folder. In Explorer, type `powershell` into the address bar and press Enter.
4. Start it:
   ```powershell
   python server.py
   ```
   Your browser opens <http://localhost:8765>. Stop it with `Ctrl+C`.

**macOS / Linux**

```bash
git clone https://github.com/plerzelwupp/msfs2024-skyscope.git
cd msfs2024-skyscope
python3 server.py
```

**Updating** (with Git): run `git pull` in the folder and restart Skyscope.

### Start options

These work for both options, including the ready-made program (e.g. `Skyscope-windows.exe --port 9000`):

| Option | Effect |
|---|---|
| `--port 9000` | use another port instead of 8765 (also via the environment variable `SKYSCOPE_PORT`) |
| `--no-browser` | don't open the browser automatically |
| `--no-sim` | don't connect to Microsoft Flight Simulator (SimConnect) |
| `--host 0.0.0.0` | make Skyscope reachable from your whole local network. **No password**, so only use this on your own network. For a tablet, the switch in the settings is easier (see [below](#show-it-on-a-tablet-or-phone-home-network)); it also works with the ready-made program. |

### Good to know

- **Don't open `public/index.html` directly by double-clicking it.** The page needs the small server, because several data sources don't allow direct browser requests (CORS). If you do it anyway, the page shows a hint.
- If Skyscope is already running, a second start says "port is in use" and simply opens the browser.

### Show your own aircraft from MSFS (optional, Windows)

If Microsoft Flight Simulator 2024 (or 2020) runs on the same PC, Skyscope shows **your own aircraft** on the map: a pink aircraft labeled "MSFS" with its trail, among the real traffic. Click it (or press **M**) for altitude, height above ground, IAS, ground speed, track, vertical rate and the nearest airport; **Follow** keeps it centered. With live weather and live traffic in the sim, you see the same METAR, crosswind, rain cells and real aircraft around you that the sim reproduces.

How it works: the local server reads your aircraft's position once per second through **SimConnect**, the sim's official interface. It only reads; it never changes anything in the sim. The page shows the connection state under *My aircraft* in the layer panel.

**SimConnect.dll is not included**, because Microsoft's license doesn't clearly allow passing it on. Skyscope looks for it in this order:

1. the environment variable `SKYSCOPE_SIMCONNECT_DLL` (path to the file or its folder)
2. next to the program (`Skyscope-windows.exe`) or next to `server.py`
3. in the **MSFS SDK**: `%MSFS2024_SDK%` or `%MSFS_SDK%` (set by the SDK installer), as well as `C:\MSFS 2024 SDK` and `C:\MSFS SDK`, each in the subfolder `SimConnect SDK\lib`

The easiest way is to install the free MSFS 2024 SDK (in the sim: *Options → General → Developers* to enable Developer Mode, then *Help → SDK Installer*). Many sim tools also come with their own `SimConnect.dll` that you can copy next to the program. The console shows which file Skyscope uses ("MSFS: using …").

If the sim isn't running, nothing changes; *My aircraft* just says "MSFS not running". Turn the connection off entirely with `--no-sim`. On macOS and Linux this layer doesn't appear.

### Show it on a tablet or phone (home network)

Skyscope can run on a tablet or phone next to your sim, for example as a second screen. Skyscope keeps running on the PC; the tablet only opens the page.

1. On the PC, open **Settings** (at the bottom of the layer panel on the right) and turn on **Show on tablet/phone in my home network**.
2. The settings now show an address such as `http://192.168.178.49:8765`. Type it into the tablet's browser **exactly like this, with `http://` at the start**. Otherwise many browsers silently switch to `https://`, hide that in the address bar, and the page doesn't load. Tablet and PC must be on the same Wi-Fi or home network, **not on a guest Wi-Fi**. Quick check: if the tablet can open your router's page (for a FRITZ!Box `http://192.168.178.1`), it's on the right network.
3. The first time, the Windows firewall asks whether Skyscope may communicate on networks. Allow **Private networks**.

The switch takes effect immediately, without a restart, and stays on for the next start (saved in `%APPDATA%\Skyscope\settings.json`). There is **no password**: anyone on your network can open the page, so only turn it on in your own network. Skyscope only accepts devices from private home-network addresses, and the switch can only be changed on the PC itself. Turn it off the same way.

### Enable photos (optional)

planespotters.net only serves photos if every request includes a contact address. Each user enters their own: top right **Settings**, or **Add contact** in the aircraft panel. Save an email address or website there.

The address stays stored in your own browser. It only goes to the local server, and from there in the User-Agent to planespotters.net. It is never written to the project files.

If you run the server for several people with one fixed address, you can set the environment variable `SKYSCOPE_PHOTO_CONTACT` instead. The address from the settings takes precedence.

```powershell
setx SKYSCOPE_PHOTO_CONTACT "mail@example.com"
```

On macOS/Linux, use `export SKYSCOPE_PHOTO_CONTACT="mail@example.com"`. After `setx`, open a new console.

### Update the airport data (optional)

The airport list ships ready-made in `data/`. To get a newer snapshot from OurAirports:

1. Download `airports.csv`, `runways.csv`, `airport-frequencies.csv` and `countries.csv` from <https://davidmegginson.github.io/ourairports-data/> into a folder, e.g. `oa/`.
2. Convert them:
   ```powershell
   python tools/build_airports.py oa data
   ```
3. Restart Skyscope.

### Troubleshooting

| Problem | Cause and fix |
|---|---|
| `python` is not found | Python isn't on the PATH. Reinstall with "Add to PATH", or on Windows try `py server.py`. |
| "Port 8765 is in use" | Skyscope is already running (just open <http://localhost:8765>), or another program uses the port. Use `--port 8766`. |
| Windows or your antivirus warns about the program | The ready-made program is not signed, and programs built with PyInstaller are sometimes falsely flagged. To be safe, use option B with Python; the source code is all here. |
| No aircraft | The aircraft layer is off, or adsb.fi is briefly throttling (HTTP 429); Skyscope waits and retries. When zoomed far out, only aircraft within 250 NM of the map center are loaded. |
| No photo | The contact address is missing (see above), or planespotters.net has no photo of that aircraft. |
| "No route data" | The route database doesn't know the callsign; common for private, cargo and special flights. |
| *My aircraft* says "SimConnect.dll missing" | Skyscope can't find the file; see "Show your own aircraft from MSFS". |
| *My aircraft* stays at "MSFS not running" | Start a flight in the sim. Skyscope reconnects by itself every few seconds; Skyscope and the sim must run on the same PC. |
| The tablet doesn't open the page | Type the address with `http://` at the start; browsers often switch to `https://` on their own and hide it. Tablet and PC must be on the same network; guest Wi-Fi networks block this. Check that the Windows firewall allows Skyscope for *Private networks* and that your network is set to *Private* in Windows. |
| Old view after an update | Reload the page with `Ctrl+F5`. |

## Project layout

```
server.py               small Python server (standard library only)
simlink.py              connection to MSFS via SimConnect (Windows, optional)
public/index.html       the whole web app (HTML, CSS and JavaScript in one file)
data/airports.json      airport list (generated from OurAirports)
data/details.json       runways and frequencies per airport
data/countries.json     country names
tools/build_airports.py converts the OurAirports CSVs into the JSON files
.github/workflows/      builds the ready-made program for Windows, macOS and Linux
screenshots/            images for this page
```

The UI uses [Leaflet](https://leafletjs.com) for the map. There is no build system and no framework. [GitHub Actions](.github/workflows/release.yml) builds the ready-made program with [PyInstaller](https://pyinstaller.org) for every new version.

## Interfaces

### Internal API (server.py)

The server serves `public/` and answers requests from the page under `/api/…`. Airport data comes from the local list. Everything else is passed on to the sources, with a cache. If a source fails, the server prefers slightly stale data over an error.

| Endpoint | Parameters | Source | Cache |
|---|---|---|---|
| `/api/search` | `q` (text or code) | local | – |
| `/api/apt` | `id` (ICAO, IATA or OurAirports ident) | local, with runways and frequencies | – |
| `/api/airports` | `bbox=s,w,n,e`, `maxtype` (0 large, 1 medium, 2 small) | local | – |
| `/api/nearest` | `lat`, `lon` | local (nearest large or medium airport) | – |
| `/api/nearby` | `lat`, `lon`, `n` (1–25, default 10) | local (nearest airfields of all sizes, with distance `km`) | – |
| `/api/config` | GET; POST `{"lan": true/false}` only from the PC itself | home-network switch: state and addresses | – |
| `/api/sim` | – | MSFS via SimConnect (own aircraft, state `connected`, `offline`, `nodll`, `off` or `unsupported`) | live |
| `/api/metar` | `ids` (up to 20 ICAO codes, comma-separated) | aviationweather.gov | 2 min |
| `/api/metarbox` | `bbox=s,w,n,e` | aviationweather.gov | 5 min |
| `/api/taf` | `ids` | aviationweather.gov | 10 min |
| `/api/adsb` | `lat`, `lon`, `dist` (NM, 10–250, rounded) | adsb.fi, fallback adsb.lol | 5 s |
| `/api/route` | `cs` (callsign) | hexdb.io | 24 h |
| `/api/photo` | `hex` (ICAO 24-bit address), header `X-Photo-Contact` | planespotters.net | 24 h |

Positions and radius are rounded so that small map movements share the same request. Requests to adsb.fi run one at a time, at least 1.1 s apart. If a source answers with HTTP 429, it isn't asked again for 20 s.

### External data sources

All sources work without an API key. Their terms apply independently of this project's license and may change at any time. As of December 2026.

| Source | Used for | Access | Terms and license (summary) |
|---|---|---|---|
| [adsb.fi](https://github.com/adsbfi/opendata) Open Data API | aircraft positions | via the server | **Personal, non-commercial** use only. Credit with a link to adsb.fi is required. Data may not be resold or licensed. At most 1 request per second. No warranty. |
| [adsb.lol](https://www.adsb.lol) API | fallback for positions | via the server | Data under **ODbL 1.0**. Limits are dynamic (500 requests/day in tests). A key for feeders has been announced. |
| [aviationweather.gov](https://aviationweather.gov/data/api/) (NOAA/NWS) | METAR, TAF | via the server | Public US government data. At most 100 requests per minute; a custom User-Agent is recommended. |
| [Open-Meteo](https://open-meteo.com/en/terms) | weather, hourly and daily forecast | directly from the browser | Free for **non-commercial** use (under 10,000 requests/day). Data under **CC BY 4.0**; credit required. |
| [RainViewer](https://www.rainviewer.com/api.html) | rain radar | directly from the browser | Free for personal, educational and small community projects. Credit with a link is required. Max zoom 7 and 100 requests per minute per IP. Radar data comes from national weather services. |
| [hexdb.io](https://hexdb.io) | route for a callsign | via the server | Free for personal use without sign-up. Please cache; data changes at most daily. |
| [planespotters.net](https://www.planespotters.net) | aircraft photos | via the server (lookup), image directly | Photos are **copyrighted** by their photographers. Photographer name and link to the photo must be shown; Skyscope shows both under every image. A contact address in the User-Agent is required. Don't store or redistribute the images. |
| [OurAirports](https://ourairports.com/data/) | airports, runways, frequencies | local in `data/` | **Public domain**. |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | base map | directly from the browser | Data under **ODbL**; credit required. Tiles per the [Tile Usage Policy](https://operations.osmfoundation.org/policies/tiles/): no bulk downloading, no prefetching. |
| [openstreetmap.de](https://www.openstreetmap.de) | base map (German style) | directly from the browser | as OpenStreetMap; tiles hosted by FOSSGIS e.V. |
| [OpenTopoMap](https://opentopomap.org/about) | topographic map | directly from the browser | Map style **CC-BY-SA 3.0**; data from OpenStreetMap (ODbL) and SRTM. |
| [Esri](https://www.esri.com/en-us/legal/terms/web-site-service) | gray, topographic, satellite | directly from the browser | Use under Esri's terms of use, with credit to Esri and its data partners. Check Esri's terms before any commercial use. |

The credits appear at the bottom right of the map, depending on the chosen map. If you develop Skyscope further or run it publicly, they must stay visible.

### Bundled libraries and fonts

| What | License | Loaded from |
|---|---|---|
| [Leaflet](https://leafletjs.com) 1.9.4 | BSD-2-Clause | cdnjs (Cloudflare) |
| [Inter](https://rsms.me/inter/) | SIL Open Font License 1.1 | Google Fonts |
| [JetBrains Mono](https://www.jetbrains.com/lp/mono/) | SIL Open Font License 1.1 | Google Fonts |
| Python (only inside the ready-made program) | PSF License | bundled |
| [PyInstaller](https://pyinstaller.org) (builds the ready-made program) | GPL 2.0 with an exception for the bootloader; the generated programs may be distributed freely | build time only |
| [SimConnect](https://docs.flightsimulator.com/msfs2024/html/6_Programming_APIs/SimConnect/SimConnect_SDK.htm) (`SimConnect.dll`, only for "My aircraft") | Microsoft, part of the MSFS SDK | **not included**; loaded from your own MSFS SDK at runtime |

## Running it publicly

Skyscope is meant to run on your own computer. Turning it into a public website changes things:

- **adsb.fi** only allows personal, non-commercial use, and all visitors share the limit of 1 request per second. For more, ask adsb.fi.
- **Open-Meteo**, **RainViewer** and the **OSM tiles** have volume limits; with many users you'd need your own access or tile server.
- The fonts come from Google Fonts and the library from cdnjs. For a website in the EU you should **serve both yourself**, because loading from Google's servers sends visitors' IP addresses to Google (GDPR).
- In Germany, you'd also need an imprint (Impressum) and a privacy policy.

## License

The code of this project is under the [MIT License](LICENSE).

Data, maps and photos are subject to the terms of their respective sources (see above), not to the MIT License.

## Thanks

To everyone who runs an ADS-B receiver and shares their data with adsb.fi and adsb.lol, to the photographers at planespotters.net, and to OurAirports, OpenStreetMap, OpenTopoMap, Open-Meteo, RainViewer, hexdb.io and NOAA.
