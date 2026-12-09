#!/usr/bin/env python3
"""Recompute the numbers in numbers.csv from adsb_points.csv (no packages needed): python3 check.py"""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
P = list(csv.DictReader(open(os.path.join(H, "adsb_points.csv"))))
FIELD_FT = 1510          # Scottsdale Airport elevation, NTSB final report p. 12
REST = (33.622478, -111.90907)   # accident site, NTSB final report p. 13
def utc_of(local):       # local MST = UTC-7
    h, m, s = local.split(":"); return f"2025-02-10T{int(h) + 7:02d}:{m}:{s}"
def near(local):
    t = utc_of(local); return min(P, key=lambda p: abs(sec(p["time_utc"]) - sec(t + ".00Z")))
def sec(t):
    hh, mm, ss = t[11:13], t[14:16], t[17:-1]; return int(hh) * 3600 + int(mm) * 60 + float(ss)
def dist(a, b):
    R = 6371000; la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    x = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(x))
def at(local):            # linear interpolation between the two points around the time (as in the video, 1-s grid)
    t = sec(utc_of(local) + ".00Z")
    for a, b in zip(P, P[1:]):
        ta, tb = sec(a["time_utc"]), sec(b["time_utc"])
        if ta <= t <= tb and a["pressure_altitude_ft"] != "ground" and b["pressure_altitude_ft"] != "ground":
            f = (t - ta) / (tb - ta) if tb > ta else 0
            g = lambda k: float(a[k]) + (float(b[k]) - float(a[k])) * f
            return g("lat"), g("lon"), g("pressure_altitude_ft"), g("ground_speed_kt")
for local in ("14:33:24", "14:35:58", "14:37:52", "14:38:15"):
    lat, lon, alt, gs = at(local)
    nm = dist((lat, lon), REST) / 1852
    print(f"{local} MST: {alt:.0f} ft ({alt - FIELD_FT:.0f} ft above the field)  {gs:.0f} kt  {nm:.1f} nm from where it stopped")
last = P[-1]; td = near("14:38:15")
print(f"last point {last['time_utc']}: {last['ground_speed_kt']} kt, track {last['track_deg']}°; "
      f"{dist((float(td['lat']), float(td['lon'])), (float(last['lat']), float(last['lon']))):.0f} m from the 14:38:15 point; "
      f"{dist((float(last['lat']), float(last['lon'])), REST):.0f} m short of the accident site")
