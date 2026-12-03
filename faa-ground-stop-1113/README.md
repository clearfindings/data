# FAA nationwide ground stop, 13 November 2026 — what the open flight data shows

Numbers behind the Clear Findings video on the cause of the ground stop — https://youtu.be/NNRNXjSRpGo (FAA's account at the House aviation subcommittee, 1 Dec 2026; the Transportation Secretary's and a senator's timeline at the Senate aviation subcommittee, 2 Dec 2026). Nothing here says who was at fault. The timeline marks in the video (2:40, 3:53) are as stated at the Senate hearing, time zone not given; they are not in these files, which hold only our counts.

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and where it comes from |
| `per_5min.csv` | per 5 minutes, the UTC days of 12 and 13 Nov: climb-outs and lift-offs |
| `above_10000ft_per_minute.csv` | per minute: aircraft above 10,000 ft over the contiguous US |

## How
- **Each column is one UTC day** (12 Nov or 13 Nov 2026, 00:00–24:00 UTC). Eastern time is UTC−5, so rows before 05:00 UTC fall on the previous Eastern date (`eastern_date_for_13nov_utc_day` gives it for the 13 Nov column; for the 12 Nov column subtract one more day). The ground stop is 20:54–01:15 UTC, i.e. it continues past the end of the 13 Nov UTC day; the files stop at 24:00 UTC.
- Positions: adsb.lol `globe_history` daily archives of 12 and 13 Nov 2026 (ODbL 1.0), every aircraft.
- **Climb-out:** a track that starts on, or comes up from below, 3,000 ft inside the contiguous US and passes 10,000 ft within 30 minutes (airline and business flying; leaves out most training and local flights).
- **Lift-off:** a point on the ground followed within 2 minutes by an airborne point below 3,000 ft inside the contiguous US, at any later height.
- **Above 10,000 ft:** aircraft above 10,000 ft (pressure altitude) inside a rough outline of the contiguous US, each minute.
- Contiguous US: a rough polygon with a margin of about 50 km (keeps out Canada, Mexico and the ocean).

## Limits
- ADS-B coverage is not complete; these are counts from the open archive, not official traffic figures.
- 3:54 p.m. ET is the order time given in news reports on 13 Nov; the FAA has not published a minute-by-minute timeline.
- Our rules decide what counts as a climb-out; a different rule would give different numbers, though the same sharp fall.
