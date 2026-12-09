# American 1049 (Boeing 737-800 N902NN) — engine failure, Mayday, landed Dallas-Fort Worth runway 17C, 9 Dec 2026

Numbers behind two Clear Findings videos: the Short "American 1049 Engine Failure: What Did ATC Say?" (https://youtube.com/shorts/9mtNSda2KPs) and the long video "American 1049 Engine Failure: 737 Mayday Into DFW at 21,000 Feet [ATC]" (https://youtu.be/k1EYWgkSQEs). Rows marked «Long» in numbers.csv are used only in the long video.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `adsb_points.csv` | every ADS-B position of N902NN (ICAO ac77d3, callsign AAL1049), 12:20-12:51 UTC on 9 Dec 2026: pressure altitude, speed, track, vertical rate, squawk, emergency field, distance to the 17C threshold |

## How
- Positions: adsb.lol trace of 9 Dec 2026 (ODbL 1.0), ICAO ac77d3.
- Altitudes are pressure altitude as broadcast (standard setting). Near the airport, the local altimeter was 30.16, so true altitude is about 240 ft higher than the broadcast value.
- The data ends at 12:51:26 UTC, 0.7 nm before the threshold — receiver coverage near the ground, not the aircraft stopping.
- Times in the video are CST (UTC - 6).
- Radio: LiveATC.net — DFW Regional Approach Feeder East 125.025 and Final 17C 127.075, DFW Tower 135.7 (1230Z files). Radio times are from the recordings (± a few seconds). The quotes were checked by ear.
- Runway coordinates: OurAirports (public domain).

## Limits
- No official statement yet (9 Dec 2026). The cause in the video is only the crew's own words on the radio ("engine failure", "number two engine").
