# Learjet 35A N81VN, 10 February 2025, Scottsdale, Arizona (NTSB WPR25FA088)

Numbers behind the video on the NTSB final report (published 8 Dec 2026) — link added after release.

**The probable cause is the NTSB's, in its words:** "The mechanic's improper installation of the left main landing gear's aft trunnion pin, resulting in the failure of the gear and the pilots' inability to control the airplane after touchdown." Nothing here adds a cause.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video that we calculated or took from the broadcast, with how |
| `adsb_points.csv` | 116 ADS-B points, 21:30–21:38:35 UTC (14:30–14:38:35 local, MST = UTC−7), from the adsb.lol archive, fields selected, times rounded to 0.01 s; otherwise unchanged |
| `check.py` | recomputes the numbers from the points: `python3 check.py` (no packages needed) |

## How
- Source: adsb.lol `globe_history_2025`, release of 10 Feb 2025, `trace_full_ab08eb.json`. Download it yourself to compare.
- Heights "above the airport" are pressure altitude minus the field elevation in the report (1,510 ft), not corrected for the altimeter setting (29.97 inHg, about +50 ft). Treat them as "about".
- Distances are great-circle distances to the accident-site coordinates in the report (33.622478, −111.90907).

## Limits
- ADS-B gives ground speed, not airspeed; the wind was 3 kt, so they are close but not the same.
- The archive keeps some of the broadcast, not all; points are about 1–5 s apart on final.
- The "on the ground" flag switches between 14:38:20.6 and 14:38:28 and back; we don't read anything into it, and neither does the report.
- ADS-B ends at 14:38:34.8, about 71 m and about 1 s before the impact time in the report (14:38:36).

Found a mistake? Open an issue or comment under the video. We correct the record.
