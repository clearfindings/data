#!/usr/bin/env python3
"""Where along the path of N722BD could the tail pieces have come off?  Our calculation, not the NTSB's.

From every ADS-B position after the top of the climb we let eight kinds of piece fall through the wind
(drag only, no lift, no tumbling) and keep the ones that land where the NTSB report says the pieces were found.

    python3 release_windows.py                  # HRRR wind, x0.7, x1.3, radar wind + the summary
    python3 release_windows.py --scale 0.667            # HRRR wind with another strength
    python3 release_windows.py --scale 0.667 --radar    # the same for the radar wind
Python 3, no packages. Reads the three CSV files next to it. Takes a minute or two.
"""
import csv
import datetime as dt
import math
import os
import sys
from bisect import bisect_right

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")))
sec = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
hms = lambda s: dt.datetime.fromtimestamp(s, dt.timezone.utc).strftime("%H:%M:%S")
FT, SM = 0.3048, 1609.34

IMPACT = (26.6327, -80.1128)                      # last ADS-B position; the NTSB distances are from the primary impact point
KX, KY = 111320 * math.cos(math.radians(IMPACT[0])), 110574
TOP = sec("2026-11-01T17:48:13Z")                 # top of the climb (GPS height)
BETAS = [2, 4, 8, 15, 30, 60, 120, 250]           # ballistic coefficient, kg/m2: a sheet of skin ... a heavy chunk
# piece: distance (statute miles) and direction from the impact point, NTSB ERA27MA026 preliminary report, pp. 6-7
PIECES = {"elevator x2 (1.3 sm NNE)": (1.3, 22.5), "elevator #3 (3.8 sm NNW)": (3.8, 337.5), "delta-fin skin (4.2 sm NW)": (4.2, 315.0)}
TOL_M, TOL_DEG = 0.05 * SM + 300, 11.25           # allowed miss: rounding of the distance + 300 m; one compass point either way


def interp(x, xs, ys):
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    k = bisect_right(xs, x) - 1
    return ys[k] + (ys[k + 1] - ys[k]) * (x - xs[k]) / (xs[k + 1] - xs[k])


def slope(a, t):
    """Derivative on uneven steps (second order inside, first order at the ends)."""
    n, out = len(a), []
    for i in range(n):
        if i == 0: out.append((a[1] - a[0]) / (t[1] - t[0]))
        elif i == n - 1: out.append((a[-1] - a[-2]) / (t[-1] - t[-2]))
        else:
            h, g = t[i] - t[i - 1], t[i + 1] - t[i]
            out.append((h * h * a[i + 1] + (g * g - h * h) * a[i] - g * g * a[i - 1]) / (h * g * (h + g)))
    return out


P = rows("track_points.csv")
T = [sec(p["time_utc"]) for p in P]
seen = [(t, float(p["gps_altitude_ft_reported"])) for t, p in zip(T, P) if p["gps_altitude_ft_reported"]]
ALT = [interp(t, [s[0] for s in seen], [s[1] for s in seen]) for t in T]          # ft, between reported GPS heights - by time
X = [(float(p["lon"]) - IMPACT[1]) * KX for p in P]
Y = [(float(p["lat"]) - IMPACT[0]) * KY for p in P]
Z = [a * FT for a in ALT]
VX, VY, VZ = slope(X, T), slope(Y, T), slope(Z, T)
USED = [i for i, t in enumerate(T) if t >= TOP]


def wind_hrrr(scale=1.0):
    r = rows("wind_hrrr.csv"); w = 49 / 60                                        # 12:49 p.m.: 49/60 of the way from 17Z to 18Z
    a, b = ([x for x in r if x["analysis_utc"][11:13] == h] for h in ("17", "18"))
    mix = lambda k: [float(p[k]) * (1 - w) + float(q[k]) * w for p, q in zip(a, b)]
    lv = sorted(zip(mix("height_ft_msl"), mix("u_east_ms"), mix("v_north_ms")))
    return [z[0] * FT for z in lv], [z[1] * scale for z in lv], [z[2] * scale for z in lv]


def wind_radar(scale=1.0):
    by = {}
    for r in rows("wind_radar_kamx_vad.csv"):
        if r["vol_utc"][:5] not in ("17:45", "17:51"): continue
        d, s = math.radians(float(r["dir_true"])), float(r["kt"]) * 0.5144 * scale
        by.setdefault(float(r["alt_ft_msl"]) * FT, []).append((-s * math.sin(d), -s * math.cos(d)))
    hs = sorted(by); avg = lambda h, k: sum(v[k] for v in by[h]) / len(by[h])
    return hs, [avg(h, 0) for h in hs], [avg(h, 1) for h in hs]


def density(z):
    return 1.225 * (1 - 2.25577e-5 * min(z, 11000)) ** 4.2559 * (math.exp(-(z - 11000) / 6341.6) if z > 11000 else 1)


STEP = 10.0
RHO = [density(k * STEP) for k in range(1400)]


def run(wind):
    """All falls with one wind -> {piece: [(point, [betas])]}, {(point, beta): (x, y, seconds)}."""
    U = [interp(k * STEP, wind[0], wind[1]) for k in range(1400)]
    V = [interp(k * STEP, wind[0], wind[2]) for k in range(1400)]
    land = {}
    for i in USED:
        for beta in BETAS:
            x, y, z, vx, vy, vz, s = X[i], Y[i], Z[i], VX[i], VY[i], VZ[i], 0.0
            while z > 5:
                k = min(max(int(z / STEP), 0), 1399); ax, ay = vx - U[k], vy - V[k]
                d = RHO[k] * math.sqrt(ax * ax + ay * ay + vz * vz) / (2 * beta)
                h = min(0.5, max(0.002, 0.1 / max(d, 1e-6)))
                vx -= d * ax * h; vy -= d * ay * h; vz += (-9.81 - d * vz) * h
                x += vx * h; y += vy * h; z += vz * h; s += h
            land[i, beta] = (x, y, s)
    fits = {}
    for name, (dist, brg) in PIECES.items():
        fits[name] = []
        for i in USED:
            ok = []
            for b in BETAS:
                x, y, _ = land[i, b]; r = math.hypot(x, y); off = abs((math.degrees(math.atan2(x, y)) - brg + 180) % 360 - 180)
                if abs(r - dist * SM) <= TOL_M and off <= TOL_DEG + math.degrees(TOL_M / max(r, 1)): ok.append(b)
            if ok: fits[name].append((i, ok))
    return fits, land


def report(title, fits):
    print(title)
    for name, ok in fits.items():
        if not ok: print(f"  {name}: no point on the path lands it at the find"); continue
        a, b = ok[0][0], ok[-1][0]
        print(f"  {name}: {hms(T[a])} {ALT[a]:.0f} ft ... {hms(T[b])} {ALT[b]:.0f} ft GPS; {len(ok)} of {len(USED)} points; beta {sorted({q for _, o in ok for q in o})}")


if __name__ == "__main__":
    print(f"path: {hms(T[USED[0]])} {ALT[USED[0]]:.0f} ft ... {hms(T[USED[-1]])} {ALT[USED[-1]]:.0f} ft GPS, {len(USED)} positions x {len(BETAS)} pieces = {len(USED) * len(BETAS)} falls")
    if "--scale" in sys.argv:
        s = float(sys.argv[sys.argv.index("--scale") + 1]); radar = "--radar" in sys.argv
        report(f"{'radar' if radar else 'HRRR'} wind x{s:g}", run((wind_radar if radar else wind_hrrr)(s))[0]); sys.exit()
    base, land = run(wind_hrrr()); report("HRRR wind", base)
    every = [base]
    for s in (0.7, 1.3): every.append(run(wind_hrrr(s))[0]); report(f"HRRR wind x{s}", every[-1])
    every.append(run(wind_radar())[0]); report("radar wind (KAMX)", every[-1])
    first = min(ok[0][0] for f in every for ok in f.values() if ok)
    print(f"earliest fit with any wind: {T[first] - TOP:.0f} s after the top, {ALT[first]:.0f} ft GPS")
    for name, ok in base.items():
        t = [land[i, b][2] for i, o in ok for b in o]; print(f"time in the air, HRRR wind, {name}: {min(t):.0f}-{max(t):.0f} s")
    for b in (BETAS[0], BETAS[-1]): print(f"steady fall speed near the ground, beta {b}: {math.sqrt(2 * 9.81 * b / 1.225) * 2.23694:.0f} mph")
