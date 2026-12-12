# Cessna Citation 550 N257BW, 18 December 2025, Statesville, North Carolina (NTSB WPR26MA063)

Numbers behind *Run the Numbers · case 01* — link added after release.

**The investigation is ongoing. The NTSB preliminary report gives facts, not a cause.** Nothing here adds a cause.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video that we calculated or took from the broadcast, with how |
| `adsb_points.csv` | 112 ADS-B messages, 15:10:01–15:13:07 UTC (10:10:01–10:13:07 EST, UTC−5), from the adsb.lol archive; fields selected, times rounded to 0.01 s; `alt_gnss_ft` = height as broadcast (GNSS, above the WGS84 ellipsoid), `alt_msl_ft` = + 105 ft (geoid) |
| `raob_KGSO_2025-12-18_12Z.csv` | the Greensboro (GSO) weather balloon, 12Z 18 Dec 2025, via Iowa Environmental Mesonet — the wind for our airspeed estimate |
| `check.py` | recomputes the numbers from the points: `python3 check.py` (no packages needed) |

## How
- Source: adsb.lol `globe_history_2025`, 18 Dec 2025, `trace_full_a271ad.json`. Download it yourself to compare.
- Heights: every message from this jet in the archive carries a GNSS (GPS) height above the WGS84 ellipsoid (readsb flag 8; no pressure altitude in these messages). Height above sea level = GNSS + 105 ft (NOAA GEOID18 geoid height −32.05 m here). **Correction 12.12.2026, before release:** we first added +259 ft as if these were pressure altitudes; that put every absolute height 154 ft too high. Differences (the 1,850-ft climb, the 1,975-ft descent), vertical rates and ground speeds were not affected. The airport's 30.19 inHg is used only for air density in the airspeed estimate (pressure altitude ≈ MSL − 259 ft).
- 3D in the video: rendered with the earlier +259 ft correction; true heights are 154 ft lower (≈ 9 % above terrain at the lowest point); no frame changes visibly.
- Geoid: we use NOAA GEOID18, the US national model (−32.05 m at SVH → +105 ft). The global EGM96 model gives −33.4 m here (+110 ft), 4 ft more.
- Airspeed is **our estimate**, not a recorded value: ground-speed vector minus the balloon wind at that height → true airspeed → indicated by air density. The balloon was launched that morning (the 12Z sounding, ~4 h before the climb), about 60 miles (53 nm) away: treat it as ±10 kt. The report has no airspeed for these minutes (the Garmin GTN-750 recorded none from 10:09:37 to 10:14:12).

## Limits
- The archive has no messages below about 2,700 ft above sea level (2,600 ft GNSS height) near the airport: the broadcast starts at 10:10:01 and runs without gaps to 10:12:24, then one message at 10:13:07 with height only. Nothing from take-off (~10:06) or the last two minutes.
- Ground speed is not airspeed; speed from ADS-B comes from GPS.
- Whether the jet was in cloud at any second — this data can't say.

Found a mistake? Open an issue or comment under the video. We correct the record.
