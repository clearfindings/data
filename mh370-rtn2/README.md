# MH370 — Run the Numbers case 02: a 25 km line, 4,000 km long (Dec 2026)

Numbers behind the Clear Findings video "MH370 Search: Why Does It Keep Coming Back to One Line?" — https://youtu.be/_jHtVLxZPDo (the data and method below stand on their own; the video just walks through them on a globe).

## Try it
```
pip install pyproj
python3 arcs.py arcs.json      # recomputes the seven rings from the published values
```

## The idea in one paragraph
After radar contact was lost, MH370's satellite terminal kept answering hourly "handshakes" from Inmarsat's ground station in Perth. Each reply carries a timing value (BTO, burst timing offset): how long the signal took ground station → satellite → aircraft → satellite → ground station. Subtract the known fixed delays and you get the distance from the satellite to the aircraft. One distance at one moment is a ring on the Earth's surface. Seven handshakes give seven rings; the 7th (00:19 UTC) is the last, and every search since 2014 has been near it.

## How wide is the 7th ring?
- The BTO measurements are noisy. For the 00:19 log-on request DSTG (Davey et al. 2016, Table 10.1) gives σ ≈ 63 µs; the hourly handshakes are σ ≈ 29 µs.
- 63 µs of round-trip timing ≈ ±9.4 km in range to the satellite (c·σ/2).
- Projected on the surface at that geometry (dr/ds ≈ 0.78) that is about ±12 km: the line is roughly 25 km wide at ±1σ, and more than 4,000 km long.
- BTO alone says nothing about where along the ring; the direction comes from BFO (frequency), which is the investigators' analysis, not ours.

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
