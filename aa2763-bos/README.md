# American 2763 (Airbus A321 N900UW) — hydraulic failure, broken-off approach, landed Boston runway 33L, 21 Dec 2026

Numbers behind the Clear Findings video "PAN-PAN" at 29,000 Feet | American A321 Hydraulic Failure [Real ATC].

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `adsb_points.csv` | every ADS-B position of N900UW (ICAO ac7103, callsign AAL2763), 17:40-18:53 UTC on 21 Dec 2026: pressure altitude, speed, track, vertical rate, squawk, emergency field, distance to the 33L threshold |

## How
- Positions: adsb.lol globe_history of 21 Dec 2026 (ODbL 1.0), ICAO ac7103 (American 2763) and ab40f8 (Delta 155, N824NW).
- Altitudes in `adsb_points.csv` are pressure altitude as broadcast (standard setting), not height above sea level. On screen, altitudes below 18,000 ft are corrected by -235 ft for the Boston altimeter setting (29.66-29.67 inHg) and rounded to hundreds.
- Times in the video are EST (UTC - 5).
- Radio: LiveATC.net — Boston Center (ZBW Remsen), Boston Approach South and Final Vector, Boston Tower. Times are from the recordings (± a few seconds); the Boston Center tape was checked against the turn seen in ADS-B after "cleared direct". The quotes were checked by ear.
- Wind: the tower's words; the METAR at 18:54 UTC reports a peak gust of 39 kt at 18:35 UTC.
- Runways: OurAirports (public domain).

## Limits
- The first call on our tape is not necessarily the crew's first report of the problem.
- The stop position is the ADS-B antenna position, ± a few hundred feet.
- No official statement found (22 Dec 2026). The failure is described only in the crew's own words ("a single hydraulic system failure").
