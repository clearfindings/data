#!/usr/bin/env python3
"""Recompute the numbers in numbers.csv from adsb_points.csv (American 2118, A319 N9010R, 4 Dec 2026 UTC). MIT license."""
import csv
import statistics

rows = list(csv.DictReader(open("adsb_points.csv")))
sec = lambda r: sum(float(x) * k for x, k in zip(r["utc_2026_12_04"].split(":"), (3600, 60, 1)))
hms = lambda s: f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:04.1f}"
air = [r for r in rows if r["on_ground"] == "0"]
first_air = air[0]
landing = next(r for r in rows if r["on_ground"] == "1" and sec(r) > sec(first_air))
print("first airborne point:", first_air["utc_2026_12_04"], "| first on-ground point after it:", landing["utc_2026_12_04"])
print("in the air (from the 15:39:40 takeoff roll end):", round((sec(landing) - (15 * 3600 + 39 * 60 + 40)) / 60, 1), "min")
loops = [r for r in air if 15 * 3600 + 43 * 60 <= sec(r) <= 15 * 3600 + 56 * 60]
print("loops 15:43-15:56 UTC: pressure altitude median", statistics.median(float(r["alt_baro_ft"]) for r in loops),
      "ft; with QNH 30.34 estimate", statistics.median(float(r["alt_qnh_est_ft"]) for r in loops),
      "ft; GPS (ellipsoid) median", statistics.median(float(r["alt_geom_ft"]) for r in loops if r["alt_geom_ft"]), "ft")
gen = 15 * 3600 + 41 * 60 + 50                     # "we just lost the generator" on the LiveATC recording (± a few s)
emer = 15 * 3600 + 48 * 60 + 46                    # "we're declaring an emergency"
print("generator call -> emergency:", round((emer - gen) / 60, 1), "min; emergency -> on ground:", round((sec(landing) - emer) / 60, 1),
      "min; generator call -> on ground:", round((sec(landing) - gen) / 60, 1), "min")
print("squawks seen in the air:", sorted({r["squawk"] for r in air if r["squawk"]}))
