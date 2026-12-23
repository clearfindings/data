# American 1733 (Airbus A320 N663AW) — crew reports losing navigation on approach to DFW runway 17C, 21 Dec 2026

Numbers behind the Clear Findings video [American A320 LOSES NAVIGATION, Drifts 2,750 ft Off Course [Real ATC]](https://youtu.be/TRJNnePCX2k).

| File | What it is |
| --- | --- |
| `numbers.csv` | the numbers in the video and how we got them |
| `adsb_points.csv` | every ADS-B position of N663AW (ICAO a8bf73, callsign AAL1733), 04:00-04:48 UTC on 22 Dec 2026: pressure altitude, speed, track, distance to the 17C threshold, sideways distance from the 17C and 17L centerlines (negative = left) |
| `aal2809_points.csv` | positions of American 2809 (N665AW, ICAO a8c6e1) on approach to 18R, 04:27-04:33 UTC, on a one-second grid (interpolated between received points) |

## How
- Positions: adsb.lol (ODbL 1.0). The lines are the runway centerlines of 17C and 17L extended to the north; runway ends from OurAirports (public domain).
- Altitudes in `adsb_points.csv` are pressure altitude as broadcast. On screen they are corrected by -121 ft for the DFW altimeter setting (29.79 inHg) and rounded to hundreds.
- Distances are in nautical miles. Times in the video are CST (UTC - 6), so 04:28 UTC on 22 Dec is 10:28 PM on 21 Dec.
- Radio: LiveATC.net — DFW Approach (Feeder East) and DFW Tower (126.55). Times are from the recordings, ± a few seconds.

## Limits
- No ADS-B was received for 37 s of the landing roll (04:32:52 to 04:33:29 UTC). On screen that part of the path is estimated and labeled "NO ADS-B - PATH ESTIMATED"; it is not in `adsb_points.csv`.
- What failed, and why, is not known. "Losing our navigation systems" are the crew's words. We found no official statement (23 Dec 2026).
- The feeds we have may not carry every transmission; "no answer heard" means on the tower recording only.
