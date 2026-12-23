# Cessna 210L N29002, 24 November 2026, near Horn Island, Mississippi (NTSB CEN27FA053)

Numbers behind our videos: [Mississippi Plane Crash NTSB Report: Banked Past 90°, No Mayday](https://youtu.be/esZGpVLkdhI) and the Short [Why Did This Plane Roll Past 90°?](https://youtu.be/ZiM-HhUOa_8). **No cause has been determined.** The NTSB investigation is ongoing. Nothing here says why the accident happened.

| File | What it is |
| --- | --- |
| `numbers.csv` | the numbers in the video, with the time they appear: six from the ADS-B archive, the rest quoted from the NTSB preliminary report with the page |
| `adsb_points.csv` | 262 ADS-B points, 20:00–20:40 UTC (2:00–2:40 p.m. CST), from the adsb.lol archive; fields selected, times rounded to 0.01 s, otherwise unchanged |
| `check.py` | recomputes our own numbers from the points: `python3 check.py` (no packages needed) |

## How
- ADS-B: adsb.lol `globe_history_2026`, release of 24 Nov 2026, aircraft `a2f7ed` (N29002), readsb 3.16.15 (05df27d). Download it yourself to compare. © adsb.lol contributors, ODbL 1.0.
- Attitude, accelerations, engine and radio: the [NTSB preliminary report](https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/204234/pdf) (portable Appareo Stratus receiver and engine monitor on board; FAA air traffic control data). We did not have the Stratus file, only what the report says about it.
- Times are the archive's receive times. Central Standard Time is UTC−6.

## Limits
- **The archive ends before the NTSB's data does.** Our last point is 2:38:20.76 p.m. at 8,000 ft; the report's last ADS-B and Stratus points are at 2:38:28 p.m. at 6,300 ft. What we call "our last point" is the last one in this archive, not the last one broadcast.
- 31 seconds before our last point have no messages in the archive. The straight line on our map there is not the path.
- Altitudes in the archive are pressure altitudes in 100 ft steps. The report gives GPS altitudes above sea level, which is why it says about 9,200 ft where we say 8,800–8,900 ft.
- ADS-B has no attitude or airspeed here. In the video, attitude between the report's points is drawn as straight lines, and the 3D scenes are illustrations.

## Corrections
- 23 Dec 2026: the aerial photo under some maps in the video is offset north–south from the track. No number is affected. Details: [CORRECTIONS.md](../CORRECTIONS.md).

Found a mistake? Open an issue or comment under the video. We correct the record.
