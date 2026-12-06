"""Verbindung zu Microsoft Flight Simulator (2020/2024) ueber SimConnect - nur Windows.

Liest einmal pro Sekunde Position und Flugdaten des eigenen Flugzeugs. Eigene, kleine
ctypes-Anbindung an die C-Schnittstelle von SimConnect (keine Fremdbibliothek).

SimConnect.dll wird NICHT mitgeliefert. Gesucht wird sie hier, in dieser Reihenfolge:
  1. Umgebungsvariable SKYSCOPE_SIMCONNECT_DLL (Datei oder Ordner)
  2. neben dem Programm bzw. neben server.py
  3. im MSFS-SDK: %MSFS2024_SDK% bzw. %MSFS_SDK% (setzt der SDK-Installer), dazu C:\\MSFS 2024 SDK und C:\\MSFS SDK
     jeweils im Unterordner "SimConnect SDK\\lib"

Zum Testen ohne Simulator: Umgebungsvariable SKYSCOPE_SIM_DEMO=1 erzeugt einen Kreisflug bei Frankfurt.
"""
import ctypes
import math
import os
import sys
import threading
import time
from pathlib import Path

# Simulationsvariablen: (Name, Einheit, Schluessel in der Antwort). Alle als FLOAT64, danach der Titel als Text.
VARS = [
    ("PLANE LATITUDE", "degrees", "lat"),
    ("PLANE LONGITUDE", "degrees", "lon"),
    ("PLANE ALTITUDE", "feet", "alt"),
    ("PLANE ALT ABOVE GROUND", "feet", "agl"),
    ("PLANE HEADING DEGREES TRUE", "degrees", "hdg"),
    ("GPS GROUND TRUE TRACK", "degrees", "trk"),
    ("GROUND VELOCITY", "knots", "gs"),
    ("AIRSPEED INDICATED", "knots", "ias"),
    ("VERTICAL SPEED", "feet per minute", "vs"),
    ("SIM ON GROUND", "bool", "gnd"),
]
TITLE_LEN = 256

# Werte aus SimConnect.h
FLOAT64, STRING256 = 4, 9
PERIOD_SECOND = 4
RECV_EXCEPTION, RECV_OPEN, RECV_QUIT, RECV_SIMOBJECT_DATA = 1, 2, 3, 8
UNUSED = 0xFFFFFFFF
USER_OBJECT = 0
DEF_ID, REQ_ID = 1, 1
DATA_OFFSET = 40  # SIMCONNECT_RECV_SIMOBJECT_DATA: 10 DWORDs vor dwData (gepackt)


class _Data(ctypes.Structure):
    _pack_ = 1
    _fields_ = [(k, ctypes.c_double) for _, _, k in VARS] + [("title", ctypes.c_char * TITLE_LEN)]


def find_dll():
    cands = []
    env = os.environ.get("SKYSCOPE_SIMCONNECT_DLL", "").strip().strip('"')
    if env:
        p = Path(env)
        cands.append(p if p.suffix.lower() == ".dll" else p / "SimConnect.dll")
    if getattr(sys, "frozen", False):
        cands.append(Path(sys.executable).parent / "SimConnect.dll")
    cands.append(Path(__file__).parent / "SimConnect.dll")
    sdks = [os.environ.get("MSFS2024_SDK", ""), r"C:\MSFS 2024 SDK", os.environ.get("MSFS_SDK", ""), r"C:\MSFS SDK"]
    cands += [Path(s) / "SimConnect SDK" / "lib" / "SimConnect.dll" for s in sdks if s]
    return next((p for p in cands if p.is_file()), None)


class SimLink:
    """Haelt die Verbindung im Hintergrund aufrecht. state() liefert den aktuellen Stand fuer /api/sim."""

    def __init__(self):
        self.lock = threading.Lock()
        self.status = "unsupported" if sys.platform != "win32" else "starting"
        self.data = None
        self.t_data = 0.0
        self.dll_path = None
        self.demo = os.environ.get("SKYSCOPE_SIM_DEMO") == "1"
        if self.demo:
            self.status = "connected"
        if self.demo or sys.platform == "win32":
            threading.Thread(target=self._run, daemon=True, name="simlink").start()

    def state(self):
        with self.lock:
            st, d, age = self.status, self.data, time.time() - self.t_data
        out = {"status": st}
        if st == "connected" and d and age < 5 and not (abs(d["lat"]) < 0.01 and abs(d["lon"]) < 0.01):
            out["ac"] = d  # im Hauptmenue meldet der Simulator 0/0 - dann kein Flugzeug zeigen
        if st == "nodll":
            out["hint"] = "SimConnect.dll not found"
        return out

    def _set(self, status, data=None):
        with self.lock:
            self.status = status
            if data is not None:
                self.data, self.t_data = data, time.time()

    # ---------- Demo ohne Simulator ----------
    def _run_demo(self):
        t0 = time.time()
        while True:
            t = (time.time() - t0) / 240 * 2 * math.pi  # eine Runde in 4 Minuten
            lat, lon = 50.033 + 0.12 * math.sin(t), 8.57 + 0.19 * math.cos(t)
            trk = (math.degrees(math.atan2(-math.sin(t) * 0.19 * math.cos(math.radians(50)), math.cos(t) * 0.12)) + 360) % 360  # atan2(Ost, Nord)
            alt = 3000 + 1500 * math.sin(t / 2)
            self._set("connected", {"lat": lat, "lon": lon, "alt": alt, "agl": alt - 360, "hdg": trk, "trk": trk,
                                    "gs": 160.0, "ias": 150.0, "vs": 1500 * math.cos(t / 2) * (math.pi / 240) * 60 / 2,
                                    "gnd": 0.0, "title": "Demo – Cessna 172 Skyhawk"})
            time.sleep(1)

    # ---------- echte Verbindung ----------
    def _run(self):
        if self.demo:
            return self._run_demo()
        dll = None
        while True:
            if dll is None:
                path = find_dll()
                if not path:
                    self._set("nodll")
                    time.sleep(15)
                    continue
                try:
                    dll = ctypes.WinDLL(str(path))
                    self._prepare(dll)
                    self.dll_path = str(path)
                except OSError:
                    dll = None
                    self._set("nodll")
                    time.sleep(15)
                    continue
            h = ctypes.c_void_p()
            if dll.SimConnect_Open(ctypes.byref(h), b"Skyscope", None, 0, None, 0) != 0 or not h.value:
                self._set("offline")
                time.sleep(5)  # Simulator laeuft nicht - spaeter erneut versuchen
                continue
            try:
                self._session(dll, h)
            finally:
                dll.SimConnect_Close(h)
                self._set("offline")
            time.sleep(3)

    @staticmethod
    def _prepare(dll):
        H, D = ctypes.c_void_p, ctypes.c_uint32
        dll.SimConnect_Open.argtypes = [ctypes.POINTER(H), ctypes.c_char_p, ctypes.c_void_p, D, ctypes.c_void_p, D]
        dll.SimConnect_Close.argtypes = [H]
        dll.SimConnect_AddToDataDefinition.argtypes = [H, D, ctypes.c_char_p, ctypes.c_char_p, D, ctypes.c_float, D]
        dll.SimConnect_RequestDataOnSimObject.argtypes = [H, D, D, D, D, D, D, D, D]
        dll.SimConnect_GetNextDispatch.argtypes = [H, ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(D)]
        for f in ("SimConnect_Open", "SimConnect_Close", "SimConnect_AddToDataDefinition",
                  "SimConnect_RequestDataOnSimObject", "SimConnect_GetNextDispatch"):
            getattr(dll, f).restype = ctypes.c_long

    def _session(self, dll, h):
        for name, unit, _ in VARS:
            dll.SimConnect_AddToDataDefinition(h, DEF_ID, name.encode(), unit.encode(), FLOAT64, 0.0, UNUSED)
        dll.SimConnect_AddToDataDefinition(h, DEF_ID, b"TITLE", None, STRING256, 0.0, UNUSED)
        dll.SimConnect_RequestDataOnSimObject(h, REQ_ID, DEF_ID, USER_OBJECT, PERIOD_SECOND, 0, 0, 0, 0)
        self._set("connected")
        p, n = ctypes.c_void_p(), ctypes.c_uint32()
        last = time.time()
        while True:
            hr = dll.SimConnect_GetNextDispatch(h, ctypes.byref(p), ctypes.byref(n))
            if hr == 0 and p.value:
                rid = ctypes.cast(p, ctypes.POINTER(ctypes.c_uint32))[2]
                if rid == RECV_QUIT:
                    return
                if rid == RECV_SIMOBJECT_DATA and n.value >= DATA_OFFSET + ctypes.sizeof(_Data):
                    d = _Data.from_address(p.value + DATA_OFFSET)
                    out = {k: float(getattr(d, k)) for _, _, k in VARS}
                    out["title"] = d.title.split(b"\0", 1)[0].decode("utf-8", "replace")
                    self._set("connected", out)
                    last = time.time()
                continue
            if hr != 0 and time.time() - last > 120:
                return  # lange keine Daten (Simulator haengt oder wurde beendet) - neu verbinden
            time.sleep(0.1)
