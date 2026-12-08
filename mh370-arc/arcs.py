#!/usr/bin/env python3
"""MH370: seven Inmarsat arcs from the published BTO values (Clear Findings, 08.12.2026). MIT license.

Sources (all published):
- BTO and times: "MH370 Data Communication Logs" (Malaysia DCA, 27 May 2014) pp.39-41; values as used by Inmarsat/ATSB:
  Ashton et al., "The Search for MH370", J. Navigation 68 (2015), Table 6 (log-on requests: minus the fixed 4,600 us offset).
- Bias -495,679 us and Range(sat->aircraft) = c*(BTO - bias)/2 - Range(sat->Perth GES): Ashton et al. eq. (1), Table 3.
- Inmarsat-3F1 ECEF positions and velocities: Ashton et al. Table 4 (= ATSB 26 Jun 2014, App. G, Table 3).
- Perth GES ECEF: Ashton et al. Table 2.
Method: satellite position interpolated linearly to each message time with the tabulated velocity; aircraft at 10,000 m
(as in Ashton p.5) on a SPHERICAL Earth R = 6371 km (Ashton use an ellipsoid; the difference is a few km). Each arc is the
small circle around the sub-satellite point at the computed angular radius.
"""
import json, math, sys

C = 299792.458  # km/s
BIAS = -495679.0  # us
GES = (-2368.8, 4881.1, -3342.0)
SAT = {  # UTC "HH:MM" (7-8 Mar 2014): x, y, z km; vx, vy, vz km/s  (Ashton Table 4)
    "18:25": (18136.7, 38071.8, 1148.5, 0.00188, -0.00117, 0.02690),
    "19:40": (18145.1, 38067.0, 1206.3, 0.00189, -0.00092, -0.00148),
    "20:40": (18152.1, 38064.0, 1159.7, 0.00200, -0.00077, -0.02422),
    "21:40": (18159.5, 38061.3, 1033.8, 0.00212, -0.00076, -0.04531),
    "22:40": (18167.2, 38058.3, 837.2, 0.00211, -0.00096, -0.06331),
    "00:10": (18177.5, 38051.7, 440.0, 0.00160, -0.00151, -0.08188),
    "00:20": (18178.4, 38050.8, 390.5, 0.00150, -0.00158, -0.08321),
}
ARCS = [  # arc, message time UTC (log, ms), table time, BTO used (us)
    (1, "18:25:27.421", "18:25", 12520),
    (2, "19:41:02.906", "19:40", 11500),
    (3, "20:41:04.904", "20:40", 11740),
    (4, "21:41:26.905", "21:40", 12780),
    (5, "22:41:21.906", "22:40", 14540),
    (6, "00:10:59.928", "00:10", 18040),
    (7, "00:19:29.416", "00:20", 18400),
]
R = 6371.0 + 10.0


def sec(hms):
    h, m, s = hms.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def norm(v):
    return math.sqrt(sum(x * x for x in v))


out = []
for n, t, tab, bto in ARCS:
    x, y, z, vx, vy, vz = SAT[tab]
    dt = sec(t) - sec(tab + ":00")
    if dt < -43200: dt += 86400
    if dt > 43200: dt -= 86400
    s = (x + vx * dt, y + vy * dt, z + vz * dt)
    r_ges = norm([a - b for a, b in zip(s, GES)])
    rng = C * (bto - BIAS) * 1e-6 / 2 - r_ges
    rs = norm(s)
    cos_t = (rs * rs + R * R - rng * rng) / (2 * rs * R)
    theta = math.degrees(math.acos(cos_t))
    lat0 = math.degrees(math.asin(s[2] / rs)); lon0 = math.degrees(math.atan2(s[1], s[0]))
    out.append({"arc": n, "utc": t, "bto_us": bto, "sat_ecef_km": [round(v, 1) for v in s], "subsat": [round(lat0, 3), round(lon0, 3)],
                "range_km": round(rng, 1), "radius_deg": round(theta, 3), "radius_km_surface": round(math.radians(theta) * 6371.0)})


def point_on_arc(a, lat):
    """Longitude(s) on arc a at geocentric latitude lat (east branch, Indian Ocean side)."""
    la0, lo0 = map(math.radians, a["subsat"]); th = math.radians(a["radius_deg"]); la = math.radians(lat)
    c = (math.cos(th) - math.sin(la) * math.sin(la0)) / (math.cos(la) * math.cos(la0))
    if abs(c) > 1: return None
    d = math.degrees(math.acos(c))
    return round(math.degrees(lo0) + d, 3)


if __name__ == "__main__":
    for a in out:
        print(f"arc {a['arc']} {a['utc']} BTO {a['bto_us']} us -> range {a['range_km']} km, radius {a['radius_deg']} deg (~{a['radius_km_surface']} km), sub-sat {a['subsat']}")
    a7 = out[-1]
    for lat in (-20, -25, -30, -33, -34.23, -35, -36, -38, -39.5):
        print(f"7th arc at {lat} deg: lon {point_on_arc(a7, lat)} E")
    if len(sys.argv) > 1:
        json.dump({"arcs": out}, open(sys.argv[1], "w"), indent=1)
