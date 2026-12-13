#!/usr/bin/env python3
"""MH370: seven Inmarsat arcs on the WGS84 ellipsoid (Clear Findings, 12.12.2026, Run the Numbers #2). MIT license.

Same inputs as content/mh370-arc/tools/arcs.py (sphere R = 6371 km, published 08.12), only the Earth model changes:
- BTO and times: "MH370 Data Communication Logs" (Malaysia DCA, 27 May 2014) pp.39-41; values as used by Inmarsat/ATSB:
  Ashton et al., "The Search for MH370", J. Navigation 68 (2015), Table 6 (log-on requests: minus the fixed 4,600 us offset).
- Bias -495,679 us and Range(sat->aircraft) = c*(BTO - bias)/2 - Range(sat->Perth GES): Ashton et al. eq. (1), Table 3.
- Inmarsat-3F1 ECEF positions and velocities: Ashton et al. Table 4 (= ATSB 26 Jun 2014, App. G, Table 3); Perth GES ECEF: Table 2.
Method: satellite position interpolated linearly to each message time with the tabulated velocity. The arc is every point at
geodetic height H_KM (10 km — an ASSUMPTION about the aircraft's altitude, as in Ashton p.5) on the WGS84 ellipsoid whose straight-line
distance to the satellite equals the range: for each direction from the sub-satellite point (azimuth step STEP) the distance along
that direction is found by bisection. On the ellipsoid the arc is not a circle, so it is stored as points ("pts": [[lat, lon], ...],
geodetic, from azimuth 0 clockwise). Ground distances: pyproj Geod (WGS84).

  python3 arcs.py [out.json]   (needs pyproj)
"""
import json
import math
import os
import sys

from pyproj import Geod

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
A_WGS, F_WGS = 6378.137, 1 / 298.257223563
E2 = F_WGS * (2 - F_WGS)
H_KM = 10.0           # aircraft height — assumption
STEP = 0.5            # azimuth step, degrees
R_SPHERE = 6371.0     # the 08.12 sphere, for the comparison only
G = Geod(ellps="WGS84")


def ecef(lat, lon, h=H_KM):
    """Geodetic WGS84 → ECEF, km."""
    la, lo = math.radians(lat), math.radians(lon)
    n = A_WGS / math.sqrt(1 - E2 * math.sin(la) ** 2)
    return ((n + h) * math.cos(la) * math.cos(lo), (n + h) * math.cos(la) * math.sin(lo), (n * (1 - E2) + h) * math.sin(la))


def dist(p, q):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))


def sec(hms):
    h, m, s = hms.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def subsat(s):
    """Geodetic point directly below the satellite (iterated: the ellipsoid normal through it points at the satellite)."""
    lon = math.degrees(math.atan2(s[1], s[0]))
    p = math.hypot(s[0], s[1])
    lat = math.degrees(math.atan2(s[2], p * (1 - E2)))
    for _ in range(10):
        n = A_WGS / math.sqrt(1 - E2 * math.sin(math.radians(lat)) ** 2)
        h = p / math.cos(math.radians(lat)) - n
        lat = math.degrees(math.atan2(s[2], p * (1 - E2 * n / (n + h))))
    return lat, lon


def ring(s, rng, step=STEP):
    """Points at H_KM on WGS84 at straight-line distance rng (km) from satellite s: one per azimuth from the sub-satellite point."""
    la0, lo0 = subsat(s)
    pts = []
    for k in range(int(360 / step)):
        az = k * step
        lo_d, hi_d = 0.0, 9000.0                          # distance along the geodesic from the sub-satellite point, km
        for _ in range(60):
            mid = (lo_d + hi_d) / 2
            lon, lat, _ = G.fwd(lo0, la0, az, mid * 1000)
            if dist(ecef(lat, lon), s) < rng:
                lo_d = mid
            else:
                hi_d = mid
        lon, lat, _ = G.fwd(lo0, la0, az, lo_d * 1000)
        pts.append([round(lat, 4), round(lon, 4)])
    return pts


def sphere_ring_point(s, rng, az):
    """The 08.12 model at the same azimuth: sphere R = 6371 + 10 km, small circle around the geocentric sub-satellite point."""
    r = R_SPHERE + H_KM
    rs = math.sqrt(sum(v * v for v in s))
    th = math.acos((rs * rs + r * r - rng * rng) / (2 * rs * r))
    la0 = math.asin(s[2] / rs); lo0 = math.atan2(s[1], s[0]); a = math.radians(az)
    la = math.asin(math.sin(la0) * math.cos(th) + math.cos(la0) * math.sin(th) * math.cos(a))
    lo = lo0 + math.atan2(math.sin(a) * math.sin(th) * math.cos(la0), math.cos(th) - math.sin(la0) * math.sin(la))
    return math.degrees(la), math.degrees(lo)


def nearest(pts, lat, lon):
    """Shortest ground distance (km, WGS84 geodesic) from (lat, lon) to the polyline pts, refined between the two nearest vertices."""
    best = min(range(len(pts)), key=lambda i: G.inv(lon, lat, pts[i][1], pts[i][0])[2])
    a, b = pts[best - 1], pts[(best + 1) % len(pts)]
    seg = [[a[0] + (b[0] - a[0]) * t / 200, a[1] + (b[1] - a[1]) * t / 200] for t in range(201)]
    d, p = min((G.inv(lon, lat, q[1], q[0])[2] / 1000, q) for q in seg)
    return d, p


def main():
    out = []
    for n, t, tab, bto in ARCS:
        x, y, z, vx, vy, vz = SAT[tab]
        dt_ = sec(t) - sec(tab + ":00")
        if dt_ < -43200: dt_ += 86400
        if dt_ > 43200: dt_ -= 86400
        s = (x + vx * dt_, y + vy * dt_, z + vz * dt_)
        rng = C * (bto - BIAS) * 1e-6 / 2 - dist(s, GES)
        pts = ring(s, rng)
        # сравнение со сферой 08.12 по тем же азимутам: южный коридор (20–40° ю. ш.)
        diffs = []
        la0, lo0 = subsat(s)
        for k, (la, lo) in enumerate(pts):
            if -40 <= la <= -20 and lo > lo0:
                sl, so = sphere_ring_point(s, rng, k * STEP)
                diffs.append(G.inv(lo, la, so, sl)[2] / 1000)
        out.append({"arc": n, "utc": t, "bto_us": bto, "model": "WGS84", "height_km": H_KM, "sat_ecef_km": [round(v, 1) for v in s],
                    "subsat": [round(la0, 3), round(lo0, 3)], "range_km": round(rng, 1), "az_step_deg": STEP,
                    "vs_sphere_km_20_40S": [round(min(diffs), 1), round(max(diffs), 1)] if diffs else None, "pts": pts})
    return out


if __name__ == "__main__":
    arcs = main()
    for a in arcs:
        print(f"arc {a['arc']} {a['utc']} range {a['range_km']} km, sub-sat {a['subsat']}, vs sphere 20–40°S: {a['vs_sphere_km_20_40S']} km")
    here = os.path.dirname(os.path.abspath(__file__))
    rp = os.path.join(here, "route.json")
    if not os.path.exists(rp):                               # в репозитории канала: tools/ → ../data/route.json
        rp = os.path.join(os.path.dirname(here), "data", "route.json")
    route = json.load(open(rp))
    rl, ro = route["pts"][-1]
    d, p = nearest(arcs[0]["pts"], rl, ro)
    s1 = arcs[0]["sat_ecef_km"]
    dr = dist(ecef(rl, ro), s1) - arcs[0]["range_km"]
    print(f"last military radar point {rl}, {ro} (route.json, schematic) → arc 1 (18:25:27): {d:.1f} km along the ground "
          f"(nearest arc point {p[0]:.3f}, {p[1]:.3f}); range to the satellite {dr:+.1f} km vs the arc range")
    if len(sys.argv) > 1:
        json.dump({"_": "tools/arcs.py — WGS84, height 10 km (assumption); pts — geodetic lat, lon by azimuth from the sub-satellite point",
                   "arcs": arcs}, open(sys.argv[1], "w"), indent=1)
