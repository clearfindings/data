# Beechcraft 55 Baron, near Scurry, Kaufman County, Texas, 2 December 2026 — the last 23 seconds of ADS-B data

Numbers behind the Clear Findings video "Plane Crash Into a Texas Home: What the Flight Data Shows" — https://youtu.be/Rx-sXcXnFv8. **The NTSB is investigating and has not stated a cause**; nothing here says why the airplane slowed or why it came down.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `adsb_points.csv` | every archived ADS-B position of the airplane, 22:30:55–22:43:33 UTC: pressure and GPS altitude, ground speed, track, vertical rate as sent, a flag on altitude readings that repeat older values, squawk |

## How
- Positions: adsb.lol trace of 2 Dec 2026 (ODbL 1.0); the live trace and the next-day archive (staging and prod) are identical, 223 points.
- We found the airplane by area and time (aircraft in a box around Scurry, 22:15–22:55 UTC) and matched the end of the track to the location officials gave. **We don't publish its registration or ICAO address: officials haven't named it.**
- Times in the video are Central Standard Time (UTC−6).
- Wind: NOAA NEXRAD KFWS VAD Wind Profile (an average on a ring around the radar, about 47 nm from the site) and the NOAA HRRR model. They disagree (36 vs 20 kt), so airspeed is given as a range and labelled an estimate.
- Ground elevation: USGS 3DEP point query. Road: OpenStreetMap (ODbL).

## Limits
- ADS-B from this airplane carries no airspeed, pitch, bank, engine or cockpit data. Ground speed is not airspeed.
- After the nine-second gap, three altitude readings (22:43:19, 22:43:20, 22:43:29 UTC) repeat older values; they are flagged and not used.
- The data end at 2,475 ft GPS, about 2,000 ft above the ground. What happened below that is not in the data.
- GPS altitude is above the WGS84 ellipsoid, not above sea level.
