# Planes with airline callsigns over Cuba — December 27 and 28, 2026

How many different planes with airline callsigns we tracked over Cuban land in each half hour, on the Sunday before the U.S. strike in Havana and on the Monday of the strike.

- `aircraft-by-half-hour.csv` — half hours from 2:00 AM to 3:00 PM Eastern (07:00–20:00 UTC): different planes in that half hour on each day, and the running total since 7:00 AM Eastern.

**Result.** From 7 AM to 3 PM Eastern: 274 different planes on Sunday, 1 on Monday.

**Method.** Positions come from the adsb.lol heatmap files, one position per aircraft every 30 seconds. A plane counts if at least one of its positions lies inside the Cuban coastline (Natural Earth, 1:10m, islands included) from 7:00:00 AM up to, but not including, 3:00:00 PM. One plane is one transponder address, however many flights it made. A plane that stays over Cuba for longer than half an hour appears in more than one row, so the half-hour columns do not add up to the total.

**What is left out.** We count only planes with an airline callsign: three letters and a number. Private aircraft that send their registration instead of a callsign are not in the table. On Monday there was one of them: it crossed the island at 47,000 feet, from 9:03 to 9:14 AM Eastern. Military aircraft are not counted. We do not list registrations, callsigns or companies.

**Limits.** ADS-B receivers are run by volunteers and do not catch every aircraft. So 0 or 1 in the table means "that many planes with airline callsigns were picked up by these receivers", not "that many aircraft were in the sky". The real numbers can be higher. The data do not say why a plane was or was not there. The FAA order of December 28 covered U.S. operators only; we found no official explanation for the absence of the others.

The last position file covers 19:30–20:00 UTC (2:30–3:00 PM Eastern) on December 28.

**Corrected on December 28, 2026, 9:30 PM CET**, about 15 minutes after the first version and before the video came out. The first version said "civilian aircraft", but the count covers only planes with airline callsigns, and it did not mention the private aircraft on Monday. The Sunday total was 275; it is 274, because one plane first appeared at exactly 3:00:00 PM, a second that the Monday files do not have.

Sources: ADS-B via [adsb.lol](https://www.adsb.lol/), Open Database License (ODbL) 1.0; coastline: Natural Earth, public domain.
