#!/usr/bin/env python3
"""Recompute our own numbers in numbers.csv (kind: broadcast, calculated) from adsb_points.csv. Python 3, no packages:  python3 check.py"""
import csv
import datetime as dt
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
T = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
U = lambda h: T(f"2026-11-24T{h}Z")
F = lambda t: (dt.datetime.fromtimestamp(t, dt.timezone.utc) - dt.timedelta(hours=6)).strftime("%H:%M:%S.%f")[:-4] + " CST"
num = lambda s: float(s) if s not in ("", None, "ground") else None
P = [{"t": T(r["time_utc"]), "la": float(r["lat"]), "lo": float(r["lon"]), "b": num(r["pressure_altitude_ft"]), "g": num(r["gps_altitude_ft"]), "gs": num(r["ground_speed_kt"]),
      "trk": num(r["track_deg"]), "vs": num(r["vertical_rate_baro_fpm"])} for r in csv.DictReader(open(os.path.join(HERE, "adsb_points.csv")))]
air = [p for p in P if p["b"] is not None]
last, prev = air[-1], air[-2]
print(f"1. Last message {F(last['t'])}: {last['b']:.0f} ft pressure / {last['g']:.0f} ft GPS, {last['vs']:+.0f} ft/min, track {last['trk']:.1f}°, {last['gs']:.0f} kt")
print(f"2. Previous {F(prev['t'])}: {prev['b']:.0f} ft, {prev['vs']:+.0f} ft/min, track {prev['trk']:.1f}°; gap {last['t'] - prev['t']:.2f} s")
print(f"3. Path change {last['trk'] - prev['trk']:+.1f}° (positive = to the right)")
lv = [p for p in air if U("20:25:08") <= p["t"] <= prev["t"]]
print(f"4. Level {F(lv[0]['t'])}-{F(lv[-1]['t'])}: {len(lv)} points, altitudes {sorted(set(int(p['b']) for p in lv))}, "
      f"ground speed {min(p['gs'] for p in lv):.0f}-{max(p['gs'] for p in lv):.0f} kt")
la, lo = math.radians(last["la"]), math.radians(last["lo"]); pa, po = math.radians(30.4628), math.radians(-88.5292)   # Trent Lott airport (PQL)
a = math.sin((pa - la) / 2) ** 2 + math.cos(la) * math.cos(pa) * math.sin((po - lo) / 2) ** 2
print(f"5. Our last point to PQL: {2 * 3440.065 * math.asin(math.sqrt(a)):.1f} nm")
first = next(p for p in P if p["b"] is not None and p["b"] > 500)
print(f"6. First airborne point {F(first['t'])}")
