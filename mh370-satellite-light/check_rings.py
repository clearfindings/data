#!/usr/bin/env python3
"""MH370 «satellite light» check (Clear Findings, 15.12.2026). MIT license.
Does a constant 186° true track from the light (Iannello/Ulich/Bodin, 13.12.2026; parallax-corrected 5.35385N 94.21238E,
18:55:37 UTC) cross our Inmarsat rings at the right times at a plausible airliner speed?
Rings: arcs.json (Ashton et al. 2015 BTO, sat ECEF Table 4, WGS84). Crossing = sign change of
(slant range from the aircraft at 11.6 km to the satellite at that message) − (ring range). Lesson 15.12: a min-distance
search finds tangent points, not crossings — always test the sign change.
  python3 check_rings.py
"""
import json, math, os
from pyproj import Geod, Transformer
R = os.path.dirname(os.path.abspath(__file__))
g = Geod(ellps="WGS84"); tr = Transformer.from_crs("EPSG:4979", "EPSG:4978", always_xy=True)
A = {x["arc"]: x for x in json.load(open(os.path.join(R, "arcs.json")))["arcs"]}
CSL, H, TC, T0 = (5.35385, 94.21238), 11.6, 186.0, 18 * 3600 + 55 * 60 + 37
def q(lat): return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
def lox(lat2): return lat2, CSL[1] + math.degrees(math.tan(math.radians(TC)) * (q(lat2) - q(CSL[0])))
def rng(lat, lon, sat):
    x, y, z = tr.transform(lon, lat, H * 1000); return math.dist((x / 1000, y / 1000, z / 1000), sat)
def sec(u):
    h, m, s = u.split(":"); t = int(h) * 3600 + int(m) * 60 + float(s); return t + 86400 if int(h) < 12 else t
pts = [lox(CSL[0] - i * 0.005) for i in range(9000)]
cum = [0.0]
for a, b in zip(pts, pts[1:]): cum.append(cum[-1] + g.inv(a[1], a[0], b[1], b[0])[2] / 1000)
prev = None
for k in range(2, 8):
    r = [rng(la, lo, A[k]["sat_ecef_km"]) - A[k]["range_km"] for la, lo in pts]
    xs = [i for i in range(1, len(r)) if (r[i - 1] > 0) != (r[i] > 0)]
    dt = (sec(A[k]["utc"]) - T0) / 3600
    if k == 2:   # the track grazes ring 2: report how far from the ring the aircraft would be at a cruise speed
        for kt in (450, 475, 500):
            j = min(range(len(cum)), key=lambda n: abs(cum[n] - kt * 1.852 * dt))
            print(f"ring 2 {A[k]['utc'][:8]}: at {kt} kt the aircraft is {r[j]:+.1f} km in range from the ring "
                  f"(BTO σ 29 µs ≈ 4.3 km) · track within ring 2 between {[(round(pts[n][0], 2), round(cum[n])) for n in xs]} (lat, km)")
        continue
    i = xs[-1]
    line = f"ring {k} {A[k]['utc'][:8]}: crossing {round(pts[i][0], 2)}° at {round(cum[i])} km · avg {cum[i] / dt / 1.852:.0f} kt from the light"
    if prev: line += f" · segment {(cum[i] - prev[1]) / ((sec(A[k]['utc']) - prev[0]) / 3600) / 1.852:.0f} kt"
    print(line); prev = (sec(A[k]["utc"]), cum[i])
