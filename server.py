"""Skyscope - kleiner lokaler Server.

- liefert die Seite aus (Ordner ./public)
- beantwortet Flughafen-Suche und -Details aus der lokalen OurAirports-Liste (./data)
- reicht Abrufe an adsb.fi (Ausweich: adsb.lol), aviationweather.gov, hexdb.io und planespotters.net weiter,
  weil diese Dienste keine direkten Browser-Abrufe (CORS) erlauben

- zeigt auf Wunsch das eigene Flugzeug aus MSFS 2020/2024 (SimConnect, nur Windows, siehe simlink.py)
- auf Wunsch (Einstellungen der Seite) auch fuer Tablet/Handy im Heimnetz erreichbar

Start:  python server.py      ->  http://localhost:8765  (oeffnet den Browser selbst)
        python server.py --port 9000 --no-browser --no-sim
"""
import argparse
import heapq
import ipaddress
import json
import re
import socket
import os
import sys
import threading
import webbrowser
import math
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from simlink import SimLink

PORT = 8765
# Als fertiges Programm (PyInstaller) liegen Seite und Daten im entpackten Programmordner
BASE = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
ROOT = BASE / "public"
UA = "Skyscope-Dashboard/2.0"
# planespotters.net liefert Fotos nur mit Kontaktadresse (E-Mail oder URL).
# Sie wird aus der Umgebungsvariablen SKYSCOPE_PHOTO_CONTACT gelesen, z. B. in PowerShell:
#   setx SKYSCOPE_PHOTO_CONTACT "mail@example.com"
PHOTO_CONTACT = os.environ.get("SKYSCOPE_PHOTO_CONTACT", "").strip()
CACHE: dict[str, tuple[float, int, bytes]] = {}
SIM: SimLink | None = None  # Verbindung zum Flugsimulator, wird in main() gestartet

# ---------- Flughafenliste ----------
# [ident, icao, iata, name, stadt, land, typ(0 gross,1 mittel,2 klein), lat, lon, elev_ft, linienverkehr, stichwoerter]
AIRPORTS = json.load(open(BASE / "data/airports.json", encoding="utf-8"))
DETAILS = json.load(open(BASE / "data/details.json", encoding="utf-8"))
COUNTRIES = json.load(open(BASE / "data/countries.json", encoding="utf-8"))


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return s.replace("ae", "a").replace("oe", "o").replace("ue", "u")


INDEX = [(norm(a[3]), norm(a[4] + ", " + a[11])) for a in AIRPORTS]
BY_CODE: dict[str, list] = {}
for a in AIRPORTS:
    for code in (a[0], a[1], a[2]):
        if code:
            BY_CODE.setdefault(code.upper(), a)


def apt_obj(a: list, full: bool = False) -> dict:
    o = {"id": a[0], "icao": a[1], "iata": a[2], "name": a[3], "city": a[4], "cc": a[5],
         "country": COUNTRIES.get(a[5], a[5]), "type": a[6], "lat": a[7], "lon": a[8],
         "elev": a[9], "sched": a[10]}
    if full:
        d = DETAILS.get(a[0], {"r": [], "f": []})
        o["runways"] = [dict(zip(["le", "he", "len", "wid", "surf", "hdg", "lelat", "lelon", "helat", "helon", "lit"], r))
                        for r in d["r"]]
        o["freqs"] = [dict(zip(["type", "desc", "mhz"], f)) for f in d["f"]]
    return o


def search(q: str) -> list:
    q = q.strip()
    if not q:
        return []
    up, nq = q.upper(), norm(q)
    hits = []
    for i, a in enumerate(AIRPORTS):
        name, city = INDEX[i]
        if up in (a[1], a[2], a[0]):
            score = 0
        elif a[1].startswith(up) or a[0].startswith(up):
            score = 1
        elif city.startswith(nq) or name.startswith(nq) or (", " + nq) in city:
            score = 2
        elif nq in name or nq in city:
            score = 3
        else:
            continue
        hits.append((min(score, 2), a[6], -a[10], score, i))
        if len(hits) > 4000:
            break
    hits.sort()
    return [apt_obj(AIRPORTS[h[4]]) for h in hits[:12]]


def dist_km(lat1, lon1, lat2, lon2):
    p = math.pi / 180
    h = math.sin((lat2 - lat1) * p / 2) ** 2 + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lon2 - lon1) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def in_bbox(s, w, n, e, maxtype, limit=800):
    out = []
    for a in AIRPORTS:  # nach Typ sortiert: grosse zuerst
        if a[6] > maxtype:
            break
        if s <= a[7] <= n and (w <= a[8] <= e if w <= e else (a[8] >= w or a[8] <= e)):
            out.append([a[0], a[1] or a[0], a[2], a[3], a[6], a[7], a[8]])
            if len(out) >= limit:
                break
    return out


# ---------- weitergereichte Abrufe ----------
PROXY = {
    "metar": ("https://aviationweather.gov/api/data/metar?ids={ids}&format=json&hours=3", 120),
    "metarbox": ("https://aviationweather.gov/api/data/metar?bbox={bbox}&format=json", 300),
    "taf": ("https://aviationweather.gov/api/data/taf?ids={ids}&format=json", 600),
    "adsb": ("https://opendata.adsb.fi/api/v2/lat/{lat}/lon/{lon}/dist/{dist}", 5),
    "route": ("https://hexdb.io/api/v2/routes/{cs}", 86400),  # hexdb bittet ums Zwischenspeichern, Strecken aendern sich hoechstens taeglich
    "photo": ("https://api.planespotters.net/pub/photos/hex/{hex}", 86400),
}


BLOCKED: dict[str, float] = {}  # Host -> gesperrt bis (nach 429)
# adsb.fi erlaubt hoechstens 1 Abfrage pro Sekunde; adsb.lol nur 500 pro Tag (deshalb nur Ausweichquelle)
FI_LOCK = threading.Lock()
FI_LAST = [0.0]
ADSB_LOL = "https://api.adsb.lol/v2/point/{lat}/{lon}/{dist}"


def fetch_adsb(lat, lon, dist):
    target = PROXY["adsb"][0].format(lat=lat, lon=lon, dist=dist)
    ttl = PROXY["adsb"][1]
    hit = CACHE.get(target)
    if hit and time.time() - hit[0] < ttl:
        return hit[1], hit[2]
    with FI_LOCK:  # Abfragen nacheinander, mit Abstand
        hit = CACHE.get(target)
        if hit and time.time() - hit[0] < ttl:
            return hit[1], hit[2]
        wait = FI_LAST[0] + 1.1 - time.time()
        if wait > 0:
            time.sleep(wait)
        status, body = fetch(target, 0)
        FI_LAST[0] = time.time()
    if status == 200:
        try:  # adsb.fi nennt die Liste "aircraft", die Seite erwartet "ac"
            d = json.loads(body)
            if "aircraft" in d:
                d["ac"] = d.pop("aircraft")
                body = json.dumps(d, separators=(",", ":")).encode()
                CACHE[target] = (time.time(), 200, body)
            if "ac" in d:
                return status, body
        except ValueError:
            pass
    return fetch(ADSB_LOL.format(lat=lat, lon=lon, dist=dist), 10)


def fetch(target: str, ttl: int, contact: str = ""):
    hit = CACHE.get(target)
    if hit and time.time() - hit[0] < ttl:
        return hit[1], hit[2]
    host = urllib.parse.urlparse(target).netloc
    if BLOCKED.get(host, 0) > time.time():
        if hit:
            return hit[1], hit[2]
        return 429, json.dumps({"error": "Service is rate limiting, try again shortly"}).encode()
    try:
        ua = f"{UA} (+{contact})" if contact else UA
        req = urllib.request.Request(target, headers={"User-Agent": ua})
        with urllib.request.urlopen(req, timeout=12) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, json.dumps({"error": f"Source answered {e.code}"}).encode()
        if e.code == 429:
            BLOCKED[host] = time.time() + 20
    except Exception as e:
        status, body = 502, json.dumps({"error": f"Source not reachable: {e}"}).encode()
    if status != 200 and hit:  # lieber etwas aeltere Daten als ein Fehler
        return hit[1], hit[2]
    if status == 204 or not body:
        status, body = 200, b"[]"
    if status == 200:
        CACHE[target] = (time.time(), status, body)
        if len(CACHE) > 3000:
            CACHE.clear()
    return status, body


HEXDB_V1 = "https://hexdb.io/api/v1/route/icao/{cs}"


def fetch_route(cs):
    """Strecke zum Rufzeichen. Die Seite erwartet {"route": "EDDF-KJFK"} (Format der alten v1-Schnittstelle)."""
    status, body = fetch(PROXY["route"][0].format(cs=cs), PROXY["route"][1])
    if status == 200:
        try:
            d = json.loads(body)
            o, z = (d.get("origin") or {}).get("icao"), (d.get("destination") or {}).get("icao")
            if o and z:
                return 200, json.dumps({"flight": cs, "route": f"{o}-{z}"}).encode()
        except (ValueError, AttributeError):
            pass
    if status == 404:
        return 404, json.dumps({"error": "No route"}).encode()
    return fetch(HEXDB_V1.format(cs=cs), PROXY["route"][1])  # Ausweichweg: alte Schnittstelle


def clean_contact(v: str) -> str:
    v = (v or "").strip()[:120]
    ok = re.fullmatch(r"[^\s@<>\"'()]+@[^\s@<>\"'()]+\.[A-Za-z]{2,}", v) or re.fullmatch(r"https?://[^\s<>\"'()]+\.[^\s<>\"'()]+", v)
    return v if ok else ""


def code(v: str, n=8) -> str:
    v = "".join(c for c in (v or "").upper() if c.isalnum())[:n]
    if not v:
        raise ValueError("Code fehlt")
    return v


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(ROOT), **kw)

    def end_headers(self):
        if "/api/" not in self.path:
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        if not url.path.startswith("/api/"):
            return super().do_GET()
        name = url.path[5:]
        q = {k: v[0] for k, v in urllib.parse.parse_qs(url.query).items()}
        try:
            if name == "search":
                return self.json(search(q.get("q", "")[:60]))
            if name == "apt":
                a = BY_CODE.get(code(q.get("id")))
                return self.json(apt_obj(a, True)) if a else self.json({"error": "Airport not found"}, 404)
            if name == "airports":
                s, w, n, e = (float(x) for x in q["bbox"].split(","))
                return self.json(in_bbox(s, w, n, e, int(q.get("maxtype", 1))))
            if name == "config":
                return self.json(LAN.state(self.is_local()) if LAN else {"lan": False, "urls": [], "forced": False, "local": self.is_local()})
            if name == "sim":
                return self.json(SIM.state() if SIM else {"status": "off"})
            if name == "nearby":  # die n naechsten Flugplaetze aller Groessen, mit Entfernung
                lat, lon = float(q["lat"]), float(q["lon"])
                n = max(1, min(25, int(q.get("n", 10))))
                near = heapq.nsmallest(n, AIRPORTS, key=lambda a: dist_km(lat, lon, a[7], a[8]))
                return self.json([dict(apt_obj(a), km=round(dist_km(lat, lon, a[7], a[8]), 2)) for a in near])
            if name == "nearest":
                lat, lon = float(q["lat"]), float(q["lon"])
                best = min((a for a in AIRPORTS if a[6] <= 1), key=lambda a: dist_km(lat, lon, a[7], a[8]))
                return self.json(apt_obj(best))
            contact = ""
            if name == "photo":
                # Kontakt aus den Einstellungen der Seite, sonst aus der Umgebungsvariablen
                contact = clean_contact(self.headers.get("X-Photo-Contact", "")) or PHOTO_CONTACT
                if not contact:
                    return self.json({"photos": [], "setup": True})
            if name not in PROXY:
                return self.json({"error": "Unknown"}, 404)
            tpl, ttl = PROXY[name]
            if name in ("metar", "taf"):
                target = tpl.format(ids=",".join(code(x, 4) for x in q["ids"].split(",")[:20]))
            elif name == "metarbox":
                s, w, n, e = (round(float(x), 1) for x in q["bbox"].split(","))
                target = tpl.format(bbox=f"{s},{w},{n},{e}")
            elif name == "adsb":
                # gerundet, damit kleine Kartenbewegungen denselben Abruf teilen
                d = max(10, min(250, math.ceil(float(q["dist"]) / 10) * 10))
                step = 0.05 if d <= 30 else 0.2 if d <= 100 else 0.5
                return self.raw(*fetch_adsb(round(round(float(q["lat"]) / step) * step, 2),
                                            round(round(float(q["lon"]) / step) * step, 2), d))
            elif name == "route":
                return self.raw(*fetch_route(code(q.get("cs"), 10)))
            else:
                target = tpl.format(hex=code(q.get("hex"), 6).lower())
        except (KeyError, ValueError, TypeError) as e:
            return self.json({"error": f"Invalid request: {e}"}, 400)
        status, body = fetch(target, ttl, contact)
        self.raw(status, body)

    def is_local(self) -> bool:
        """Anfrage vom PC selbst (nicht vom Tablet) und an localhost gerichtet."""
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0].strip("[]").lower()
        return self.client_address[0] in ("127.0.0.1", "::1") and host in ("localhost", "127.0.0.1", "::1")

    def do_POST(self):
        if urllib.parse.urlparse(self.path).path != "/api/config":
            return self.json({"error": "Unknown"}, 404)
        # Nur vom PC aus; der eigene Kopfeintrag verhindert, dass fremde Webseiten den Schalter umlegen (CORS)
        if not self.is_local() or self.headers.get("X-Skyscope") != "1" or not LAN:
            return self.json({"error": "Only on the PC running Skyscope"}, 403)
        try:
            n = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(min(n, 1000)) or b"{}")
            on = bool(body["lan"])
        except (ValueError, KeyError, TypeError):
            return self.json({"error": "Invalid request"}, 400)
        if not LAN.set(on):
            return self.json({"error": "No home network address found"}, 500)
        c = load_conf()
        c["lan"] = on
        try:
            save_conf(c)
        except OSError:
            pass
        if not LAN.forced:
            print(f"Home network: on - {', '.join(LAN.urls())}" if on else "Home network: off")
        return self.json(LAN.state(True))

    def json(self, obj, status=200):
        self.raw(status, json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode())

    def raw(self, status: int, body: bytes):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


class Server(ThreadingHTTPServer):
    daemon_threads = True
    # Unter Windows erlaubt SO_REUSEADDR zwei Server auf demselben Port - dort stattdessen exklusiv binden
    allow_reuse_address = sys.platform != "win32"

    def server_bind(self):
        if sys.platform == "win32":
            import socket
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()

    def handle_error(self, request, client_address):
        # Browser bricht Abrufe beim Zoomen oder Schliessen ab - kein Grund fuer eine Fehlermeldung
        if isinstance(sys.exc_info()[1], (ConnectionAbortedError, ConnectionResetError, BrokenPipeError)):
            return
        super().handle_error(request, client_address)


class LanServer(Server):
    """Zugang fuers Heimnetz: nimmt nur Geraete aus privaten Adressbereichen an."""

    def verify_request(self, request, client_address):
        try:
            a = ipaddress.ip_address(client_address[0])
        except ValueError:
            return False
        return a.is_private or a.is_loopback or a.is_link_local


# ---------- Heimnetz (Tablet/Handy) ----------
# Gespeicherte Einstellungen des Servers, z. B. {"lan": true}. Unter Windows in %APPDATA%\Skyscope.
CONF_FILE = Path(os.environ.get("SKYSCOPE_SETTINGS") or (
    Path(os.environ["APPDATA"]) / "Skyscope" / "settings.json" if os.environ.get("APPDATA")
    else Path.home() / ".config" / "skyscope" / "settings.json"))


def load_conf() -> dict:
    try:
        c = json.loads(CONF_FILE.read_text(encoding="utf-8"))
        return c if isinstance(c, dict) else {}
    except (OSError, ValueError):
        return {}


def save_conf(c: dict):
    CONF_FILE.parent.mkdir(parents=True, exist_ok=True)
    CONF_FILE.write_text(json.dumps(c, indent=2), encoding="utf-8")


def lan_ips() -> list:
    """Adresse dieses PCs im Heimnetz: die Netzwerkkarte der Standardroute.
    Nur wenn es die nicht gibt, alle privaten Adressen (sonst kaemen virtuelle Karten wie Hyper-V/WSL dazu)."""
    def ok(ip):
        a = ipaddress.ip_address(ip)
        return a.is_private and not a.is_loopback and not a.is_link_local
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))  # UDP-connect sendet nichts, waehlt nur die Netzwerkkarte
        if ok(s.getsockname()[0]):
            return [s.getsockname()[0]]
    except OSError:
        pass
    finally:
        s.close()
    try:
        ips = [i[4][0] for i in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)]
    except OSError:
        return []
    return list(dict.fromkeys(ip for ip in ips if ok(ip)))


class Lan:
    """Zweiter Zugang fuer Geraete im Heimnetz, zur Laufzeit ein- und ausschaltbar."""

    def __init__(self, port: int, host: str):
        self.port = port
        self.forced = host not in ("127.0.0.1", "localhost", "::1")  # --host gesetzt: Netz ist ohnehin offen
        self.servers = []
        self.lock = threading.Lock()

    @property
    def on(self) -> bool:
        return self.forced or bool(self.servers)

    def urls(self) -> list:
        ips = lan_ips() if self.forced else [s.server_address[0] for s in self.servers]
        return [f"http://{ip}:{self.port}" for ip in ips]

    def set(self, on: bool) -> bool:
        if self.forced:
            return True
        with self.lock:
            if on and not self.servers:
                for ip in lan_ips():
                    try:
                        srv = LanServer((ip, self.port), Handler)
                    except OSError:
                        continue
                    threading.Thread(target=srv.serve_forever, daemon=True, name=f"lan-{ip}").start()
                    self.servers.append(srv)
                return bool(self.servers)
            if not on:
                for srv in self.servers:
                    srv.shutdown()
                    srv.server_close()
                self.servers = []
            return True

    def state(self, local: bool) -> dict:
        return {"lan": self.on, "urls": self.urls() if self.on else [], "forced": self.forced, "local": local}


LAN: "Lan | None" = None


def main():
    ap = argparse.ArgumentParser(description="Skyscope - Live-Luftlagekarte")
    ap.add_argument("--port", type=int, default=int(os.environ.get("SKYSCOPE_PORT", PORT)), help="Port (Standard 8765)")
    ap.add_argument("--host", default="127.0.0.1", help="0.0.0.0 macht Skyscope im ganzen lokalen Netz erreichbar (ohne Passwort); einfacher: Schalter in den Einstellungen der Seite")
    ap.add_argument("--no-browser", action="store_true", help="Browser nicht automatisch oeffnen")
    ap.add_argument("--no-sim", action="store_true", help="keine Verbindung zum Flugsimulator (SimConnect) aufbauen")
    args = ap.parse_args()
    global SIM, LAN
    url = f"http://localhost:{args.port}"
    try:
        httpd = Server((args.host, args.port), Handler)
    except OSError:
        print(f"Port {args.port} is in use - is Skyscope already running? Then just open {url}.")
        print("Otherwise choose another port, e.g.:  --port 8766")
        print(f"(Port {args.port} ist belegt - laeuft Skyscope schon? Sonst z. B. --port 8766)")
        if not args.no_browser:
            webbrowser.open(url)
        if getattr(sys, "frozen", False):
            input("Press Enter to close / Enter zum Schliessen ...")
        return
    print(f"Skyscope is running at {url}  ({len(AIRPORTS)} airports loaded)")
    print("Keep this window open. Quit: Ctrl+C or close the window.")
    print("(Dieses Fenster offen lassen. Beenden: Strg+C oder Fenster schliessen.)")
    LAN = Lan(args.port, args.host)
    if LAN.forced or load_conf().get("lan"):
        if LAN.set(True):
            print(f"Home network / Heimnetz: {', '.join(LAN.urls())}  (tablet/phone; switch off in Settings)")
        else:
            print("Home network: no network address found / keine Netzwerkadresse gefunden")
    if not args.no_sim:
        SIM = SimLink()
        if SIM.status != "unsupported" and not SIM.demo:
            from simlink import find_dll
            dll = find_dll()
            print(f"MSFS: using {dll}" if dll else "MSFS: SimConnect.dll not found - own aircraft not available (see README)")
    if not args.no_browser:
        threading.Timer(0.8, webbrowser.open, (url,)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("Skyscope stopped.")


if __name__ == "__main__":
    main()
