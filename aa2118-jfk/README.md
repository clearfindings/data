# American 2118 (Airbus A319 N9010R) — generator failure after takeoff from JFK, two loops, return to runway 4L, 4 Dec 2026 (EST)

Numbers behind the Clear Findings video "American Jet Declares Emergency: \"We Just Lost the Generator\" [ATC]" (first title: "American A319 Loses a Generator Out of JFK | Real ATC + Flight Data") — https://youtu.be/drjtm5s8l00 **No official statement had been published when the video came out (4 Dec 2026).** The cause is given only in the crew's words on the radio ("generator failure"); nothing here goes beyond that.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `adsb_points.csv` | every ADS-B position of N9010R (ICAO ac754b, callsign AAL2118), 15:30-16:20 UTC on 4 Dec 2026: pressure altitude, **altitude corrected to the local altimeter setting (separate column, method below)**, GPS altitude, ground speed, track, vertical rate, on-ground flag, squawk, emergency status, distance to the runway 4L threshold |
| `recompute.py` | recomputes the numbers from `adsb_points.csv` (`python3 recompute.py`) |

## How
- Positions: adsb.lol live trace of 4 Dec 2026 (ODbL 1.0), ICAO ac754b.
- **Altitude:** ADS-B broadcasts pressure altitude on the standard 29.92 inHg setting. With 30.34 inHg at JFK (METAR KJFK 041551Z), an aircraft reads about 400 ft low: `alt_qnh_est_ft = alt_baro_ft + (30.34 − 29.92) × 960`. On the loops: 4,600 → ~5,000 ft. Cross-check: GPS altitude 4,925 ft above the WGS84 ellipsoid; the geoid here is about −105 ft, so ≈ 5,030 ft above sea level. On the radio: "maintain 5,000".
- Times in the video are EST (UTC − 5).
- Radio: LiveATC.net — Kennedy Tower 119.1, New York Departure 135.9, New York Approach 128.125 (1530Z-1630Z). The radio times are from the recordings (± a few seconds). Who is speaking was assigned by content where the recording doesn't make it clear.
- Runway coordinates: OurAirports (public domain).

## Limits
- No 7700 squawk in the ADS-B data (3302 throughout; a single 6634 on the runway at 16:06:53 is a decoding glitch).
- The final approach and the landing clearance are not on the recordings we have.
- The on-ground flag comes from the aircraft and can lag the real touchdown.
