# MH370 — Run the Numbers case 02: a 25 km line, 4,000 km long (Dec 2026)

Numbers behind the Clear Findings video "MH370: A 25 km Line, 4,000 km Long — Why 232,000 km² Found Nothing" (link after release).

| File | What it is |
| --- | --- |
| `arcs.py` | computes the seven Inmarsat rings on the WGS84 ellipsoid from the published values (`python3 arcs.py arcs.json`, needs pyproj) |
| `arcs.json` | for each ring: time, BTO, satellite position, sub-satellite point, range to the aircraft, points of the ring |
| `route.json` | the schematic route used on the globe, with the last military radar return at 10 nm past MEKAR |
| `numbers.csv` | every number we calculated or measured, and where the published ones come from |

## How
- BTO values and times: Ashton et al. (Inmarsat), "The Search for MH370", Journal of Navigation 68 (2015), Table 6 (CC BY 3.0); log-on requests minus the fixed 4,600 µs offset (§3.3).
- Range(satellite→aircraft) = c·(BTO − bias)/2 − Range(satellite→Perth GES), bias = −495,679 µs (Ashton eq. 1, Table 3); satellite positions: Ashton Table 4, interpolated.
- Earth: WGS84 ellipsoid; aircraft assumed at 10 km.
- Ring vs radar: MEKAR from the Malaysian eAIP (ENR 4.4); the last radar return placed 10 nm past MEKAR along N571 (296°), as the Malaysian Safety Investigation Report describes it.
- 2018 search band: our measurement from the Malaysian government's 2018 search-update maps — not a published number.

## Limits
- A ring is a distance, not a position. Where along the 7th ring the aircraft ended is not in this data.
- The coordinates of the 2025–27 search area have not been published; the 33–36°S figure is from unofficial maps.
- The aircraft's height at each handshake is not known (see numbers.csv).

Found a mistake? Open an issue — we correct it here and in the next video.
