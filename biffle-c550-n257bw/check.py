#!/usr/bin/env python3
"""Recompute the numbers in numbers.csv from adsb_points.csv and the KGSO sounding. No packages needed:  python3 check.py"""
import csv, math

P = list(csv.DictReader(open("adsb_points.csv")))
num = lambda r, k: float(r[k]) if r[k] != "" else None
pts = [{k: (num(r, k) if k not in ("utc", "local_est") else r[k]) for k in r} for r in P]
full = [p for p in pts if p["ground_speed_kt"] is not None and p["track_deg"] is not None]
GEOID = 105                           # GNSS height (WGS84 ellipsoid) -> above sea level: NOAA GEOID18 geoid height -32.05 m here
QNH = round((30.19 - 29.92) * 960)    # only for air density: pressure altitude ~ MSL - 259 ft (30.19 inHg that morning)
out = {}
top = max(pts, key=lambda p: p["alt_gnss_ft"]); out["top_of_climb"] = (top["alt_gnss_ft"] + GEOID, top["local_est"])
out["gs_top"] = (round(top["ground_speed_kt"]), top["local_est"])
c = max(full, key=lambda p: p["vert_rate_fpm"] or -1e9); out["climb_rate_max"] = (c["vert_rate_fpm"], c["local_est"])
d = min(full, key=lambda p: p["vert_rate_fpm"] or 1e9); out["descent_rate_max"] = (d["vert_rate_fpm"], d["local_est"])
g = max(full, key=lambda p: p["ground_speed_kt"]); out["gs_max"] = (round(g["ground_speed_kt"]), g["local_est"])
at = min(full, key=lambda p: abs((lambda h, m, s: h * 3600 + m * 60 + s)(*map(float, p["local_est"].split(":"))) - (10 * 3600 + 11 * 60)))
out["alt_1011"] = (at["alt_gnss_ft"] + GEOID, at["local_est"])
turn = 0.0
for a, b in zip(full, full[1:]):
    turn += (b["track_deg"] - a["track_deg"] + 180) % 360 - 180
out["turn_total"] = (round(turn), f'{full[0]["local_est"]}–{full[-1]["local_est"]}')
out["last_point"] = (pts[-1]["alt_gnss_ft"] + GEOID, pts[-1]["local_est"])

# airspeed estimate at the highest ground speed: ground-speed vector minus the balloon wind at that height, true → indicated by density
prof = []
for r in csv.DictReader(open("raob_KGSO_2025-12-18_12Z.csv")):
    try:
        prof.append((float(r["height_m"]) * 3.28084, float(r["drct"]), float(r["speed_kts"]), float(r["tmpc"])))
    except ValueError:
        pass
prof.sort()
h = g["alt_gnss_ft"] + GEOID
lo = max((p for p in prof if p[0] <= h), key=lambda p: p[0]); hi = min((p for p in prof if p[0] >= h), key=lambda p: p[0])
f = 0 if hi[0] == lo[0] else (h - lo[0]) / (hi[0] - lo[0])
uv = lambda p: (p[2] * math.sin(math.radians(p[1])), p[2] * math.cos(math.radians(p[1])))
(u0, v0), (u1, v1) = uv(lo), uv(hi)
uu, vv = u0 + (u1 - u0) * f, v0 + (v1 - v0) * f
wd, ws, tc = math.degrees(math.atan2(uu, vv)) % 360, math.hypot(uu, vv), lo[3] + (hi[3] - lo[3]) * f
gx, gy = g["ground_speed_kt"] * math.sin(math.radians(g["track_deg"])), g["ground_speed_kt"] * math.cos(math.radians(g["track_deg"]))
wx, wy = ws * math.sin(math.radians(wd + 180)), ws * math.cos(math.radians(wd + 180))
tas = math.hypot(gx - wx, gy - wy)
rho = (1 - 6.8756e-6 * (h - QNH)) ** 5.2559 * 288.15 / (tc + 273.15)
out["ias_est_at_gs_max"] = (round(tas * math.sqrt(rho)), f"{g['local_est']} · wind {wd:.0f}°/{ws:.0f} kt")

want = {r["id"]: r for r in csv.DictReader(open("numbers.csv"))}
bad = 0
for k, (v, when) in out.items():
    ok = abs(float(want[k]["value"]) - v) < 1.5
    bad += not ok
    print(f"{'ok ' if ok else 'BAD'} {k:20} {v:>8} (numbers.csv {want[k]['value']}) · {when}")
print("all match" if not bad else f"{bad} mismatch(es)")
