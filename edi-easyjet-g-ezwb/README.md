# easyJet 51 (Airbus A320 G-EZWB), Edinburgh, 30 November 2026 — two approaches to runway 24

Numbers behind the Clear Findings video "The easyJet That Shut Edinburgh Airport: What Its Flight Data Shows" — https://youtu.be/6MUtQJjq7qQ **No cause has been determined**, and nothing here says why the crew went around or whether a wheel was lost.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `adsb_points.csv` | every ADS-B position of G-EZWB (callsign EZY102J), 10:45-12:05 UTC: pressure and GPS altitude, ground speed, distance past the runway 24 end and from the centreline, on-ground flag, squawk |

## How
- Positions: adsb.lol live trace of 30 Nov 2026 (ODbL 1.0), ICAO 406753.
- Runway 24/06 end coordinates and elevation: OurAirports (public domain); not yet checked against the UK AIP.
- Pressure altitude is on the standard 1013 hPa setting. With QNH 1002 hPa at Edinburgh (METAR), an airplane on runway 24 reads about 430 ft.
- GPS altitude is above the WGS84 ellipsoid, not above sea level; we compare it only with itself (approach 1 vs on the ground).

## Limits
- ADS-B cannot show a brief touch: over the runway on approach 1 there are only four positions in eight seconds.
- The on-ground flag comes from the aircraft and can lag the real touchdown.
- Distances are from positions with an accuracy of about 10 m.
