#!/usr/bin/env python3
"""Recompute the numbers in numbers.csv from adsb_points.csv. Python 3, no packages:  python3 check.py"""
import csv
import datetime as dt
import os

HERE = os.path.dirname(os.path.abspath(__file__))
T = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
U = lambda h: T(f"2026-11-01T{h}Z")
F = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%H:%M:%S.%f")[:-4]
num = lambda s: float(s) if s not in ("", None) else None
P = []
for r in csv.DictReader(open(os.path.join(HERE, "adsb_points.csv"))):
    P.append({"t": T(r["time_utc"]), "b": num(r["pressure_altitude_ft"]), "g": num(r["gps_altitude_ft"]), "gs": num(r["ground_speed_kt"]),
              "vs": num(r["vertical_rate_baro_fpm"]), "nic": num(r["nic"]), "nicb": num(r["nic_baro"])})
W = lambda a, b: [p for p in P if U(a) <= p["t"] <= U(b)]

lv = W("17:41:15", "17:47:55")
gaps = [y["t"] - x["t"] for x, y in zip(lv, lv[1:])]
b, g = [p["b"] for p in lv], [p["g"] for p in lv]
print(f"1. Level flight {F(lv[0]['t'])}-{F(lv[-1]['t'])} UTC: {len(lv)} points, pressure altitude {min(b):.0f}-{max(b):.0f} ft (spread {max(b) - min(b):.0f}), "
      f"GPS {min(g):.0f}-{max(g):.0f} ft (spread {max(g) - min(g):.0f})")
print(f"   longest gap {max(gaps):.1f} s: hiding 700 ft there needs {1400 / max(gaps) * 60:.0f} ft/min up and down; fastest |vertical rate| in the points {max(abs(p['vs']) for p in lv):.0f} ft/min")
for a, z, label in (("17:41:15", "17:45:59.99", "12:41-12:46"), ("17:46:00", "17:46:59.99", "12:46"), ("17:47:00", "17:47:55", "12:47")):
    w = W(a, z)
    print(f"   mean |vertical rate| {label} ET: {sum(abs(p['vs']) for p in w) / len(w):.0f} ft/min ({len(w)} points, unweighted)")
c = [(x, y) for x, y in zip(P, P[1:]) if U("17:47:45") < x["t"] < U("17:47:58") and x["vs"] < 0 <= y["vs"]]
for x, y in c:
    print(f"2. Climb starts between {F(x['t'])} ({x['vs']:.0f} ft/min) and {F(y['t'])} UTC ({y['vs']:+.0f} ft/min)")
top = [p for p in W("17:48:10", "17:48:20") if p["b"] == max(q["b"] for q in W("17:48:10", "17:48:20"))][0]
before = [p for p in P if p["t"] < top["t"]][-1]
print(f"3. Top: {top['b']:.0f} ft pressure altitude; last climbing point {F(before['t'])} ({before['vs']:+.0f}), first descending {F(top['t'])} UTC ({top['vs']:+.0f} ft/min)")
last = [p for p in P if p["t"] <= U("17:49:40")][-1]
print(f"4. Top to the last point: {last['t'] - top['t']:.1f} s (last point {F(last['t'])} UTC, GPS {last['g']:.0f} ft, pressure {last['b']:.0f} ft)")
gm = max(W("17:48:00", "17:49:33"), key=lambda p: p["gs"])
print(f"   fastest ground speed {gm['gs']:.0f} kt at {F(gm['t'])} UTC (ground speed, not airspeed)")
fz = [p for p in P if p["b"] == 8750 and p["t"] > U("17:49:00")]
print(f"   pressure altitude stuck at 8,750 ft: {len(fz)} points, {F(fz[0]['t'])}-{F(fz[-1]['t'])} UTC; GPS over the same points {fz[0]['g']:.0f} -> {fz[-1]['g']:.0f} ft")
for k, label in (("nic", "position integrity (NIC)"), ("nicb", "pressure-altitude cross-check (NICbaro)")):
    s = [p for p in W("17:49:00", "17:49:40") if p[k] is not None]
    good, bad = [p for p in s if p[k] > 0][-1], [p for p in s if p[k] == 0][0]
    print(f"   {label}: last non-zero {F(good['t'])}, first zero {F(bad['t'])} UTC (recorded about every 2 s)")
