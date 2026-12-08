# Lufthansa 490 (Airbus A340-300 D-AIGW) — smoke in the cabin, squawk 7700 over British Columbia, landed Seattle, 7 Dec 2026

Numbers behind the Clear Findings Short "Smoke on a Lufthansa A340 — What Did the Crew Do?" — https://youtube.com/shorts/QSjD2mxzx7A

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `adsb_points.csv` | every ADS-B position of D-AIGW (ICAO 3c64f7, callsign DLH490), 19:20-20:23 UTC on 7 Dec 2026: pressure and GPS altitude, speed, track, squawk, emergency field, distance to Seattle |
| `recompute.py` | recomputes the numbers from `adsb_points.csv` (`python3 recompute.py`) |

## How
- Positions: adsb.lol trace of 7 Dec 2026 (ODbL 1.0), ICAO 3c64f7.
- Altitudes are pressure altitude as broadcast (standard setting); at 25,000-36,000 ft that is how flight levels are flown.
- The gap is the longest stretch with no airborne position from any receiver; it does not mean the aircraft stopped transmitting.
- Times in the video are PST (UTC − 8).
- Radio: LiveATC.net — Vancouver Centre (CZVR, 1930Z file) and Seattle Tower East 119.9 (2000Z file). Radio times are from the recordings (± a few seconds). The quotes were checked by ear.
- Runway and airport coordinates: OurAirports (public domain).

## Limits
- No official statement yet (8 Dec 2026). The cause in the video is only the crew's own words on the radio.
- The descent from 36,000 to 25,000 ft happened inside the data gap, before the crew's smoke report on the recording we have; we do not say why the crew descended.
- The air/ground flag comes from the aircraft and can lag the real touchdown by a few seconds.

Found a mistake? Open an issue — we correct it here and in the next video.
