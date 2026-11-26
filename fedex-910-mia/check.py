#!/usr/bin/env python3
"""Recomputes the FedEx 910 numbers from adsb_points.csv (no packages needed): python3 check.py"""
import csv, math
THR, END = (25.80397788, -80.27543052), (25.80289777, -80.30154188)   # FAA NASR (29 Oct 2026): runway 26R threshold, 08L threshold
KX, KY = 111320 * math.cos(math.radians(THR[0])), 110574
ex, ey = (END[1] - THR[1]) * KX, (END[0] - THR[0]) * KY; L = math.hypot(ex, ey); ux, uy = ex / L, ey / L
QNH = 29.79                                                            # METAR KMIA A2979
def along(la, lo): x, y = (lo - THR[1]) * KX, (la - THR[0]) * KY; return (x * ux + y * uy) * 3.28084   # feet past the threshold
P = [r for r in csv.DictReader(open("adsb_points.csv")) if r["alt_baro_ft"] not in ("", "ground")]
for r in P: r["s"] = along(float(r["lat"]), float(r["lon"])); r["h"] = float(r["alt_baro_ft"]) + (QNH - 29.92) * 1000 - 8.8
for a, b_ in zip(P, P[1:]):
    if a["s"] < 0 <= b_["s"]:
        f = -a["s"] / (b_["s"] - a["s"])
        print("over the threshold: between", a["utc_2026_11_26"], "and", b_["utc_2026_11_26"], f"UTC; ground speed {float(a['ground_speed_kt']) + f * (float(b_['ground_speed_kt']) - float(a['ground_speed_kt'])):.0f} kt;",
              f"height ~{a['h'] + f * (b_['h'] - a['h']):.0f} ft (25 ft steps)")
last = P[-1]
print("last message:", last["utc_2026_11_26"], f"UTC, {last['s']:.0f} ft past the threshold, {8600 - last['s']:.0f} ft of runway left, {last['ground_speed_kt']} kt")
dev = [r["h"] - (60 + (-r["s"]) * math.tan(math.radians(3))) for r in P if -46000 < r["s"] < -1800]
print(f"height vs 3-degree path (60 ft over the threshold), 7.6 to 0.3 mi out: {min(dev):+.0f} to {max(dev):+.0f} ft")
for nm in (4.5, 3.0, 1.2, 0.7):
    r = min(P, key=lambda r: abs(-r["s"] / 6076.1 - nm)); print(f"~{nm} mi out: {r['ground_speed_kt']} kt ground speed ({r['utc_2026_11_26']} UTC)")
