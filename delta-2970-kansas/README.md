# Delta 2970 and a private jet near Wichita, Kansas — December 27, 2026

What the two aircraft broadcast (ADS-B), second by second, from 18:20:00 to 18:25:00 UTC (12:20–12:25 PM CST).

- `separation-1s.csv` — latitude, longitude and barometric altitude of both aircraft, lateral distance in nautical miles, height difference in feet.

**Method.** Positions come from the adsb.lol daily trace files. Near the encounter (18:21:49–18:22:55 UTC) points arrive about every half second; before and after that the gaps reach 20 seconds. We interpolate linearly to 1 second. Altitudes are barometric (standard pressure), rounded by the transponder to 25 feet.

**Results.**

| Moment (UTC) | Lateral | Vertical |
| --- | --- | --- |
| 18:21:18 — the private jet leaves 39,000 ft | ≈ 8.7 NM | 1,000 ft |
| 18:22:01 — both near 38,075 ft | ≈ 3.2 NM | ≈ 0 ft |
| 18:22:25 — closest point | ≈ 1.45 NM | ≈ 700 ft |

**The second climb.** The private jet's lowest altitude is 37,975 ft (18:22:07–18:22:13). Its vertical rate passes zero at 18:22:12 and reaches about +1,800 ft/min at 18:22:22. The GPS altitude shows the same turn. The data do not say why it climbed.

A clock offset of 2 seconds between the two aircraft would move the closest lateral distance to between 1.24 and 1.65 NM. The FAA has not published a distance. View from the Wing published the same figures first.

The FAA's statement of December 27, 2026 is preliminary, and the investigation is open. We do not name the private aircraft or its owner.

Source: ADS-B via [adsb.lol](https://www.adsb.lol/), Open Database License (ODbL) 1.0.
