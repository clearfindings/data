#!/usr/bin/env python3
"""Recompute the numbers in numbers.csv from adsb_points.csv (Lufthansa 490, A340-300 D-AIGW, 7 Dec 2026 UTC). MIT license."""
import csv
import math

rows = list(csv.DictReader(open("adsb_points.csv")))
sec = lambda r: sum(float(x) * k for x, k in zip(r["utc_2026_12_07"].split(":"), (3600, 60, 1)))
KSEA = (47.449, -122.309)                          # Seattle-Tacoma airport reference point (OurAirports)


def miles(a, b):                                   # great circle, statute miles
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    return 3958.8 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))


air = [r for r in rows if r["on_ground"] == "0"]
gaps = [(a, b) for a, b in zip(air, air[1:]) if sec(b) - sec(a) > 120]
a, b = max(gaps, key=lambda g: sec(g[1]) - sec(g[0]))
g = sec(b) - sec(a)
print(f"largest gap in the data: {a['utc_2026_12_07']} at {a['alt_baro_ft']} ft -> {b['utc_2026_12_07']} at {b['alt_baro_ft']} ft "
      f"= {int(g // 60)} min {round(g % 60)} s, {int(b['alt_baro_ft']) - int(a['alt_baro_ft'])} ft")
e = next(r for r in rows if r["squawk"] == "7700")
print("first 7700 in the data:", e["utc_2026_12_07"], "| emergency field:", e["emergency"], "| at", e["lat"], e["lon"], e["alt_baro_ft"], "ft")
print("first 7700 point -> Seattle (great circle):", round(miles((float(e["lat"]), float(e["lon"])), KSEA)), "mi")
td = next(r for r in rows if r["on_ground"] == "1" and sec(r) > sec(e))
print("first on-ground point after it:", td["utc_2026_12_07"], "| minutes after the first 7700:", round((sec(td) - sec(e)) / 60, 1))
print("squawks seen:", sorted({r["squawk"] for r in rows if r["squawk"]}))
