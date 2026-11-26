# FedEx Flight 910, MD-11F, runway 26R overrun, Miami, 25 November 2026 (8:26 p.m. EST)

Numbers behind the Clear Findings video on FedEx 910 — https://youtu.be/0ymhdrTzCZ4 **No cause has been determined.** The FAA is investigating. Nothing here says why the airplane did not stop on the runway.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video: value, whether it is broadcast, calculated or official, and how we got it |
| `adsb_points.csv` | ADS-B points from 01:20 to 01:26:18 UTC, callsign FDX910 (hex a7da54), as received by adsb.lol; fields selected, otherwise unchanged |
| `radar_mrms.csv` | NOAA MRMS composite reflectivity and radar rain-rate estimate at five points along the approach and runway, every ~2 min |
| `check.py` | recomputes the landing numbers from the points: `python3 check.py` (no packages needed) |

## Sources
- ADS-B: adsb.lol trace `trace_full_a7da54.json` saved on 26 Nov 2026 (readsb). Data © adsb.lol contributors, ODbL 1.0.
- Runway: FAA NASR, effective 29 Oct 2026 (runway 8L/26R thresholds, 8,600 ft). Altimeter: METAR KMIA A2979.
- Radar: NOAA MRMS (noaa-mrms-pds), public domain.
- Tower times: LiveATC.net archive, KMIA Tower (North), Nov-26-2026 0100Z (archive clock; matches the ADS-B to about a second at the landing clearance).

## Limits
- Ground speed is not airspeed. ADS-B carries no airspeed, thrust, braking or attitude here; altitude comes in 25 ft steps.
- The trace ends 3,227 ft past the threshold: receivers stop hearing the airplane near the ground. Touchdown point, deceleration and stopping point are **not** in this data.
- Radar rain rate is an estimate, not a rain gauge.

Found an error? Open an issue — we correct it in the next video and here.
