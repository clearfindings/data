# Why Planes Land Sideways — every landing at Heathrow and Bristol, 30 November 2026

Numbers behind the Clear Findings video "Why Planes Land Sideways — We Measured Every Landing in a Storm" — https://youtu.be/I3a-RWjs46M. Check us.

| File | What it is |
| --- | --- |
| `landings.csv` | every measured landing: 598 at Heathrow (of 659), 73 at Bristol (of 73) — crab angle, airspeed, METAR crosswind, what the ground wind alone would need, the runway check |
| `wind_by_height_gfs.csv` | NOAA GFS 0.25° wind at 10 m, 975 hPa and 950 hPa over both airports (06, 12, 18 UTC analyses; 21 UTC = 18z +3 h) |
| `g-uzhi_heading.csv` | the A320neo in the 3D: true heading and bank used, from its own reports; after the last airborne report the alignment is our estimate |

## How
- ADS-B positions, ground track and the airplanes' replies to radar (Enhanced Mode S: true heading, roll, IAS, TAS) from adsb.lol (ODbL 1.0).
- Crab angle = true heading − ground track, for every pair on the stretch 3 → 1 NM before the threshold, within the last 4 minutes before touchdown; median of the pairs. Pairs more than 5° from the median, and airspeed jumps over 30 kt, are dropped; TAS outside 80–220 kt is treated as bad data. At least 3 pairs, or the landing is not measurable.
- Runway check: on the runway, rolling straight, heading − track should be 0. Median 0.00° at Heathrow, −0.02° at Bristol. Runway bearings are taken from the rollout tracks, not from the runway database (which is off by up to 2°).
- Crosswind from the METAR at touchdown time (NOAA Aviation Weather Center); crab_expected = asin(crosswind ÷ TAS).
- Negative = nose left (wind from the left). Landings are not named, except the two easyJet A320neos shown in the video.

## Limits
- Heading comes in replies every few seconds; short changes don't show.
- The METAR is wind 10 m above the ground at the airport, not the wind at each airplane.
- The ADS-B on-ground flag can come seconds after the real touchdown (G-UZHI: about 9 s, a gap in reception).
- The data shows what the airplanes did, not how the pilots flew it (crab, wing-low, or both).

Sources: adsb.lol (ODbL 1.0) — derived data here is under ODbL; NOAA AWC METAR and NOAA GFS (public domain); OurAirports (public domain).
