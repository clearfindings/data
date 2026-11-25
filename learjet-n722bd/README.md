# Learjet 60 N722BD, 1 November 2026, Palm Beach County, Florida (NTSB ERA27MA026)

Numbers behind the video "Learjet Crash Evidence: What Did the Crew's 700 Really Mean?" — https://youtu.be/_Ny4QhMspkM

**No cause has been determined.** The NTSB investigation is ongoing. Nothing here says why the accident happened.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video: value, whether it is broadcast, calculated or estimated, and how we got it |
| `adsb_points.csv` | 242 ADS-B points, 17:36-17:50 UTC (12:36-12:50 ET), from the adsb.lol archive, fields selected, times rounded to 0.01 s, points without a numeric altitude dropped; otherwise unchanged |
| `cloud_tops_estimate.csv` | our estimate of cloud-top height along the track (NOAA GOES-19) |
| `check.py` | recomputes the numbers from the points: `python3 check.py` (no packages needed) |

## How
- Source: adsb.lol `globe_history_2026`, release of 1 Nov 2026, `traces/17/trace_full_a9ab17.json` (readsb 3.16.15, 05df27d). Download it yourself to compare.
- Times are the archive's receive times. Eastern time on that day is UTC−5.
- Empty `nic` / `nic_baro` cells: the archive stores those codes about every two seconds, not with every point.

## Limits
- ADS-B has no airspeed, attitude or selected altitude here. Altitude comes in 25 ft steps.
- The archive keeps some of the broadcast, not all of it; a small, quick bump could fall between points.
- After 12:49:25 ET the position integrity code is 0 ("unknown" in FAA AC 20-165B, Table A-3), and the rules allow the change to be sent with up to 12 s of delay (14 CFR 91.227). Treat the last seconds accordingly, including the 325 ft.
- Cloud tops are an estimate: infrared sees slightly below the real top, scans are 5 minutes apart, one balloon sounding.
- "700 feet per minute" is a possibility we raise, not a finding.

## Corrections
- 25 Nov 2026 (in the video): earlier we repeated "700 feet" without checking; gave the top as 12:48:14 (it is between :14 and :15); gave 325 ft as the last altitude without saying that the position integrity code was already zero.

Found a mistake? Open an issue or comment under the video. We correct the record.
