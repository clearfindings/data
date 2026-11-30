# Learjet 60 N722BD, 1 November 2026 — what the weather radar saw at the jet's height (NTSB ERA27MA026)

Numbers behind the video "Everyone Says the Learjet Flew Into a Storm. Here's What the Radar Saw." — https://youtu.be/ACrVKcjqVZM

**No cause has been determined.** The NTSB investigation is ongoing. Nothing here says why the accident happened, or why any aircraft flew where it did.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `n722bd_echo_series.csv` | N722BD every 5 s, 17:36-17:49:30 UTC: GPS and pressure altitude, radar echo at its height, strongest echo anywhere in the radar column at its position (composite), echo top (18 dBZ), cloud-top estimate |
| `traffic_columns.csv` | every aircraft in the box 25.6-27.6 N, 82.6-79.4 W, 17:25-17:55 UTC: closest approach to a >=45 dBZ radar column (any height, and above 25,000 ft GPS) |
| `traffic_own_height.csv` | aircraft above 25,000 ft GPS: strongest radar echo at their own height |

`in_video` is the start of the chapter where the number is said.

N722BD is listed under its ICAO address (a9ab17) and registration, as named by the NTSB. Every other aircraft gets a neutral id (`ac001`, `ac002`, ... — the same id in both traffic files) and its type: an ICAO address identifies the airplane, and these are other people's flights. To check us, run the method below on the same archive: the counts and distances should come out the same.

## How
- Positions: adsb.lol `globe_history_2026`, release of 1 Nov 2026 (ODbL 1.0).
- Radar: NOAA MRMS on AWS (`noaa-mrms-pds`): MergedReflectivityQCComposite, MergedReflectivityQC at 1-16 km, EchoTop_18; a picture about every 2 min on a 0.01-degree grid. Public domain.
- For each aircraft, every 5 s: the MRMS level nearest to its GPS height (within 0.6 km) and the picture nearest in time (within 2.5 min). Radar heights are above sea level, so we compare them with GPS altitude, not pressure altitude.
- Words for intensity: FAA terms for weather radar echoes (AC 00-45, table WSR-88D Weather Radar Precipitation Intensity Terminology): light < 30 dBZ, moderate 30-40, heavy 40-50, extreme > 50.

## Limits
- Two minutes is a long time for a storm; one kilometer is a big pixel; MRMS is a mosaic of several radars.
- Radar reflectivity is not turbulence, and not icing. Small ice crystals near cloud tops return a weak echo.
- The archive only has aircraft that ground receivers heard.
