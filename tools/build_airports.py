"""Bereitet OurAirports-CSVs zu kompakten JSON-Dateien fuer Skyscope auf.
Aufruf: python -I build_airports.py <csv-ordner> <ziel-ordner>"""
import csv, json, sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
TYPES = {"large_airport": 0, "medium_airport": 1, "small_airport": 2}

def num(v, f=float):
    try:
        return f(v)
    except (TypeError, ValueError):
        return None

countries = {r["code"]: r["name"] for r in csv.DictReader(open(src / "countries.csv", encoding="utf-8"))}
airports, keep = [], set()
for r in csv.DictReader(open(src / "airports.csv", encoding="utf-8")):
    t = TYPES.get(r["type"])
    if t is None:
        continue
    ident = r["ident"]
    icao = r["icao_code"] or (r["gps_code"] if len(r["gps_code"]) == 4 and r["gps_code"].isalpha() else "")
    airports.append([ident, icao, r["iata_code"], r["name"], r["municipality"], r["iso_country"], t,
                     round(float(r["latitude_deg"]), 5), round(float(r["longitude_deg"]), 5),
                     num(r["elevation_ft"], int), 1 if r["scheduled_service"] == "yes" else 0, r["keywords"]])
    keep.add(ident)
airports.sort(key=lambda a: (a[6], -a[10]))

details: dict[str, dict] = {}
for r in csv.DictReader(open(src / "runways.csv", encoding="utf-8")):
    if r["airport_ident"] not in keep or r["closed"] == "1":
        continue
    details.setdefault(r["airport_ident"], {"r": [], "f": []})["r"].append([
        r["le_ident"], r["he_ident"], num(r["length_ft"], int), num(r["width_ft"], int), r["surface"],
        num(r["le_heading_degT"]), num(r["le_latitude_deg"]), num(r["le_longitude_deg"]),
        num(r["he_latitude_deg"]), num(r["he_longitude_deg"]), 1 if r["lighted"] == "1" else 0])
for r in csv.DictReader(open(src / "airport-frequencies.csv", encoding="utf-8")):
    if r["airport_ident"] not in keep:
        continue
    details.setdefault(r["airport_ident"], {"r": [], "f": []})["f"].append([r["type"], r["description"], r["frequency_mhz"]])

json.dump(airports, open(dst / "airports.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
json.dump(details, open(dst / "details.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
json.dump(countries, open(dst / "countries.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(airports), "Flughaefen,", len(details), "mit Details")
