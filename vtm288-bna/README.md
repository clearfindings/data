# Aeronaves TSM 288 (McDonnell Douglas MD-83, XA-UZV) — 7700 over Arkansas, landing at Nashville, 3 Dec 2026 (CST)

Numbers behind the Clear Findings video "MD-83 Declares Emergency, Flies Past Memphis | Real ATC + Flight Data" — https://youtu.be/oUOFqf9NHz4 **No official statement had been published when the video came out (4 Dec 2026).** Nothing here says what the emergency was or why Nashville was chosen.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `adsb_points.csv` | every ADS-B position of XA-UZV (ICAO 0d0af2, callsign VTM288), 01:20-02:31 UTC on 4 Dec 2026: pressure and GPS altitude, ground speed, track, vertical rate, on-ground flag, squawk, emergency status, distance to Nashville (BNA) and Memphis (MEM) |
| `recompute.py` | recomputes the numbers from `adsb_points.csv` (`python3 recompute.py`) |

## How
- Positions: adsb.lol live trace of 4 Dec 2026 (ODbL 1.0), ICAO 0d0af2.
- Times in the video are CST (UTC − 6): the flight was on the evening of Thursday 3 Dec local time.
- Airline: callsign prefix VTM = Aeronaves TSM (FAA JO 7340.2, chapter 3).
- Airport and runway coordinates: OurAirports (public domain).
- Radio in the video: LiveATC.net, Nashville Tower, 4 Dec 2026 0200Z-0230Z. Only lines checked by ear are subtitled; the airline name before "288" was not clear on the recording.

## Limits
- Pressure altitude is on the standard setting, not corrected to local pressure.
- The on-ground flag comes from the aircraft and can lag the real touchdown.
- ADS-B does not show where the flight was planned to go, and the recording we have does not cover the emergency call itself (Memphis Center).
