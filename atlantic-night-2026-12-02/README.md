# The North Atlantic on 2 December 2026 — two waves, counted from open ADS-B

Numbers behind the Clear Findings video "Why Planes Cross the Atlantic at Night — We Tracked 1,011 Flights" — https://youtu.be/MYitQuHsl18 (6 Dec 2026).

| File | What it is |
| --- | --- |
| `numbers.csv` | every number in the video and how we got it |
| `crossings.csv` | every crossing on 2 Dec 2026 (UTC) seen on both coasts: direction, 30°W time and latitude, airline code, type, ground speed, take-off and landing time/airport |
| `hours.csv` | crossings of 30°W per UTC hour, by direction |
| `over_ocean_per_minute.csv` | aircraft between the two coasts, per minute (estimated, see Limits) |

## How
- adsb.lol globe_history 2026.12.01 and 2026.12.02 (prod, ODbL 1.0), aircraft above 25,000 ft over 40–63°N, 55–10°W; 1 Dec is used only to find evening take-offs before midnight UTC.
- A crossing: a point west of 50°W followed within 1.5–7 h by a point east of 15°W (or the reverse); the 30°W time is linear in longitude between them (ICAO NAT Doc 007 gives the flows' peaks at 30°W).
- Take-off / landing: last / first point below 3,000 ft; airport = nearest large or medium airport within 25 km (OurAirports, public domain).
- Wind: `wd/ws` computed by readsb from Mode S EHS airspeed and heading, where aircraft broadcast them.
- UK time = UTC in December; New York = UTC−5.

## Limits
- Open receivers are on land: **the middle of the ocean is not covered**; "over the ocean" counts are estimates between the coasts.
- Only flights seen on both coasts: routes far north (over Iceland) or south (near the Azores), and aircraft not heard, are missing. This is the main stream, not every flight.
- No registrations, ICAO addresses or full callsigns (business-jet callsigns are often registrations) — airline ICAO code only.
