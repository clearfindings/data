#!/usr/bin/env python3
"""Recompute the numbers in numbers.csv from adsb_points.csv (Aeronaves TSM 288, MD-83 XA-UZV, 4 Dec 2026 UTC). MIT license."""
import csv
import math

rows = list(csv.DictReader(open("adsb_points.csv")))
sec = lambda r: sum(float(x) * k for x, k in zip(r["utc_2026_12_04"].split(":"), (3600, 60, 1)))
air = [r for r in rows if r["on_ground"] == "0" and r["alt_baro_ft"]]
nm = lambda a, b: 3440.065 * math.acos(min(1, math.sin(math.radians(a[0])) * math.sin(math.radians(b[0])) + math.cos(math.radians(a[0])) * math.cos(math.radians(b[0])) * math.cos(math.radians(a[1] - b[1]))))
hms = lambda s: f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:04.1f}"

# descent start: last point at or above 33,950 ft before the altitude drops for good
cruise = [r for r in air if float(r["alt_baro_ft"]) >= 33950 and sec(r) < 1 * 3600 + 35 * 60]
print("last cruise point (>= 33,950 ft):", cruise[-1]["utc_2026_12_04"], cruise[-1]["alt_baro_ft"], "ft")
e = next(r for r in rows if r["squawk"] == "7700")
print("first 7700:", e["utc_2026_12_04"], e["alt_baro_ft"], "ft, emergency flag:", e["emergency"])
lvl = next(r for r in air if sec(r) > sec(e) and float(r["alt_baro_ft"]) <= 22050)
print("reaches ~FL220:", lvl["utc_2026_12_04"])
m = min(air, key=lambda r: float(r["nm_to_mem"]))
print("closest to Memphis (MEM):", m["utc_2026_12_04"], m["nm_to_mem"], "nm")
g = next(r for r in rows if r["on_ground"] == "1" and sec(r) > sec(e))
pts = [(float(r["lat"]), float(r["lon"])) for r in rows if sec(e) <= sec(r) <= sec(g)]
print("first on-ground point:", g["utc_2026_12_04"], "| 7700 -> ground:", round((sec(g) - sec(e)) / 60, 1), "min,",
      round(sum(nm(a, b) for a, b in zip(pts, pts[1:]))), "nm flown")
