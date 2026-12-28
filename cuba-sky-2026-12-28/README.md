# Civilian aircraft over Cuba — December 27 and 28, 2026

How many different civilian aircraft we tracked over Cuban land in each half hour, on the Sunday before the U.S. strike in Havana and on the Monday of the strike.

- `aircraft-by-half-hour.csv` — half hours from 2:00 AM to 3:00 PM Eastern (07:00–20:00 UTC): different aircraft in that half hour on each day, and the running total since 7:00 AM Eastern.

**Result.** From 7 AM to 3 PM Eastern: 275 different aircraft on Sunday, 1 on Monday.

**Method.** Positions come from the adsb.lol heatmap files, one position per aircraft every 30 seconds. An aircraft counts if at least one of its positions lies inside the Cuban coastline (Natural Earth, 1:10m, islands included). One aircraft is one transponder address, however many flights it made. An aircraft that stays over Cuba for longer than half an hour appears in more than one row, so the half-hour columns do not add up to the total.

**What is left out.** We count only aircraft with an airline-style callsign (three letters and a number). Military aircraft are not counted. We do not list registrations, callsigns or companies.

**Limits.** ADS-B receivers are run by volunteers and do not catch every aircraft, so 0 or 1 in the table means "that many aircraft were seen by these receivers", not "that many were in the sky". The real numbers can be higher. The data do not say why an aircraft was or was not there. The FAA order of December 28 covered U.S. operators only; we found no official explanation for the absence of the others.

The last position file covers 19:30–20:00 UTC (2:30–3:00 PM Eastern) on December 28.

Sources: ADS-B via [adsb.lol](https://www.adsb.lol/), Open Database License (ODbL) 1.0; coastline: Natural Earth, public domain.
