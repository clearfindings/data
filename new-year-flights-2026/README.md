# Took off in 2026, landed in 2025

Numbers behind the Clear Findings Short "These Planes Took Off in 2026 and Landed in 2025".

`flights.csv` lists 42 flights that took off on 1 January 2026 and landed on 31 December 2025, local time at each airport: 25 cargo, 15 passenger, 2 private (callsigns of private flights are left out). All of them crossed the International Date Line eastbound.

## Method
1. All aircraft tracks in the adsb.lol daily archives for 31 December 2025 and 1 January 2026, split into flights and joined across midnight UTC.
2. First and last position matched to the nearest airport; both must be low and close to it.
3. Local time from the IANA time zone of each airport. Kept: departure year 2026, arrival year 2025.

## Where it can be wrong
- Three cargo flights (UPS74, GTI8364, KAL249) made a stop in Asia: the table joins both legs, and the stop and the second takeoff fall in a data gap. Each was back in the air on 1 January local time before crossing the Pacific, so it still counts. They are marked in the `note` column. (Corrected 23 Dec 2026: the first version did not say this.)
- "At least 42": four more cargo flights were already airborne in the data, with no takeoff visible. They are not counted. Flights with no receiver near an airport are missing.
- Takeoff time is the first airborne position, landing time is the last position near or on the ground; each can be off by about a minute or more.
- There are no receivers over the ocean: gaps of 4 to 8 hours. The route there is schematic in the video.
- Cargo or passenger is judged by aircraft type and airline.

Flight data: adsb.lol, Open Database License (ODbL) 1.0. This table is a derived database under the same license.
