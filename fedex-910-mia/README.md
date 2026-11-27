# FedEx Flight 910, MD-11F, runway 26R overrun, Miami, 25 November 2026 (8:26 p.m. EST)

Numbers behind the Clear Findings video on FedEx 910 — https://youtu.be/0ymhdrTzCZ4 — and the Short on wind vs. speed (`wind_profile_kamx_vad.csv`, `headwind_along_track.csv`) — https://youtube.com/shorts/c8S8Z4cehgc **No cause has been determined.** The FAA is investigating. Nothing here says why the airplane did not stop on the runway.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video: value, whether it is broadcast, calculated or official, and how we got it |
| `adsb_points.csv` | ADS-B points from 01:20 to 01:26:18 UTC, callsign FDX910 (hex a7da54), as received by adsb.lol; fields selected, otherwise unchanged |
| `radar_mrms.csv` | NOAA MRMS composite reflectivity and radar rain-rate estimate at five points along the approach and runway, every ~2 min |
| `check.py` | recomputes the landing numbers from the points: `python3 check.py` (no packages needed) |
| `wind_profile_kamx_vad.csv` | NOAA NEXRAD KAMX VAD Wind Profile (product NVW), volumes 01:21:04 and 01:26:30 UTC (plus 01:10, 01:15): wind direction (true) and speed by altitude (ft MSL), RMS, slant range — as published, two tilts at one altitude averaged as vectors |
| `headwind_along_track.csv` | the wind at the airplane's altitude every 5 s on final: nearest-in-time profile, linear in altitude, no extrapolation below the lowest level; headwind/crosswind on runway 26R's true course (267°); ground speed + headwind as a rough airspeed estimate. Rows inside the 47 s ADS-B gap (01:24:51–01:25:38) use interpolated positions and are flagged |

## Sources
- ADS-B: adsb.lol trace `trace_full_a7da54.json` saved on 26 Nov 2026 (readsb). Data © adsb.lol contributors, ODbL 1.0.
- Runway: FAA NASR, effective 29 Oct 2026 (runway 8L/26R thresholds, 8,600 ft). Altimeter: METAR KMIA A2979.
- Radar: NOAA MRMS (noaa-mrms-pds), public domain.
- Wind profile: NOAA NEXRAD Level III VAD Wind Profile, radar KAMX (unidata-nexrad-level3 on AWS), public domain.
- Tower times: LiveATC.net archive, KMIA Tower (North), Nov-26-2026 0100Z (archive clock; matches the ADS-B to about a second at the landing clearance).

## Limits
- Ground speed is not airspeed. ADS-B carries no airspeed, thrust, braking or attitude here; altitude comes in 25 ft steps.
- The trace ends 3,227 ft past the threshold: receivers stop hearing the airplane near the ground. Touchdown point, deceleration and stopping point are **not** in this data.
- Radar rain rate is an estimate, not a rain gauge.
- The wind profile is an average over rings around the radar (slant range 5.7–16.2 NM), and the radar is about 14 NM from the threshold: it is not the wind on the runway. Headwind on final (about 21 kt above ~1,100 ft, about 5 kt near the ground) is an estimate; "ground speed + headwind" ignores crosswind, vertical wind and gusts (profile RMS 2–5 kt).

Found an error? Open an issue — we correct it in the next video and here.
