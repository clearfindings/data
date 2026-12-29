# Flights from Miami and Fort Lauderdale around Cuba — December 28, 2026

How much longer 18 flights took on the day the FAA barred U.S. airlines from Cuban airspace, compared with the same flight numbers on December 21 or 27, 2026.

- `flights-before-after.csv` — one row per flight: minutes on December 21 and 27 (empty if we have no usable track for that day), minutes on December 28, and the difference from the average of the earlier days.
- `jetblue-1775-track.csv` — JetBlue 1775, Fort Lauderdale to Kingston, on December 27 and 28: received positions, in seconds after takeoff.

**Result.** The median flight took 56 minutes longer; the smallest difference is 24 minutes, the largest 119. JetBlue 1775 took 90 minutes from takeoff to landing on December 27 and 3 hours 26 minutes on December 28. It had the largest difference of the 18, so it is not a typical case.

**Method.** Positions come from the adsb.lol heatmap files, which hold one position per aircraft every 10 seconds. The minutes in `flights-before-after.csv` use every position; `jetblue-1775-track.csv` keeps mostly every second one. In `flights-before-after.csv`, time runs from the last position within 6 nautical miles of the departure airport to the first position within 20 nautical miles of the arrival airport. The takeoff-to-landing times of JetBlue 1775 are longer, because they include the first and last miles.

**Over Cuba or not.** On the earlier days, each of the 18 flights has at least one received position over Cuban land (one flight has only one, on the north coast, before a 45-minute gap). On December 28 none has a position over the island; the closest received positions are about 50 nautical miles from the coast.

**Limits.** ADS-B receivers are run by volunteers and there are few of them around Cuba. Every December 28 track has at least one gap with no signal longer than half an hour. For JetBlue 1775 on December 28 there is a 59-minute gap over the Gulf and two shorter ones. We don't know the exact path inside a gap, so we give no distances and we say "none seen over Cuba", not "none flew over Cuba". The gaps touch the minutes only slightly: for 10 of the 18 flights the 20-mile point falls inside a gap on at least one of the days. Drawing a straight line across that gap changes a single difference by up to about 3 minutes and the median by less than 1.

**What the data do not say.** Why a crew chose its route. The FAA order covers U.S. operators only, and the table includes airlines from other countries. American 956 flew a go-around on December 28; that is outside the 20-mile circle and not in its time.

Sources: ADS-B via [adsb.lol](https://www.adsb.lol/), Open Database License (ODbL) 1.0; coastline: Natural Earth, public domain.
