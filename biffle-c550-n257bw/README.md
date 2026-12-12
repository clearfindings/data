# Cessna Citation 550 N257BW, 18 December 2025, Statesville, North Carolina (NTSB WPR26MA063)

Numbers behind *Run the Numbers · case 01* — link added after release.

**The investigation is ongoing. The NTSB preliminary report gives facts, not a cause.** Nothing here adds a cause.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video that we calculated or took from the broadcast, with how |
| `adsb_points.csv` | 112 ADS-B messages, 15:10:01–15:13:07 UTC (10:10:01–10:13:07 EST, UTC−5), from the adsb.lol archive; fields selected, times rounded to 0.01 s; `alt_msl_ft` = pressure altitude + 259 ft |
| `raob_KGSO_2025-12-18_12Z.csv` | the Greensboro (GSO) weather balloon, 12Z 18 Dec 2025, via Iowa Environmental Mesonet — the wind for our airspeed estimate |
| `check.py` | recomputes the numbers from the points: `python3 check.py` (no packages needed) |

## How
- Source: adsb.lol `globe_history_2025`, 18 Dec 2025, `trace_full_a271ad.json`. Download it yourself to compare.
- ADS-B heights are pressure altitude (standard 29.92 inHg). The airport reported 30.19 inHg that morning, so we add 259 ft ((30.19 − 29.92) × 960 ft/inHg; the exact altimeter formula gives +240…+246 ft — below the 25-ft ADS-B step).
- Airspeed is **our estimate**, not a recorded value: ground-speed vector minus the balloon wind at that height → true airspeed → indicated by air density. The balloon flew 3 hours earlier, about 60 miles (53 nm) away: treat it as ±10 kt. The report has no airspeed for these minutes (the Garmin GTN-750 recorded none from 10:09:37 to 10:14:12).

## Limits
- The archive has no messages below about 2,600 ft near the airport: the broadcast starts at 10:10:01 and runs without gaps to 10:12:24, then one message at 10:13:07 with height only. Nothing from take-off (~10:06) or the last two minutes.
- Ground speed is not airspeed; speed from ADS-B comes from GPS.
- Whether the jet was in cloud at any second — this data can't say.

Found a mistake? Open an issue or comment under the video. We correct the record.
