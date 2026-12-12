# MH370 — the seven Inmarsat arcs, recomputed (8 Dec 2026)

Numbers behind the Clear Findings video "The MH370 Search Is Back — Why Exactly Here?" — https://youtu.be/tSYpx12QOKk

| File | What it is |
| --- | --- |
| `arcs.py` | computes the seven arcs from the published Inmarsat values (`python3 arcs.py arcs.json`) |
| `arcs.json` | for each arc: time, BTO, satellite position, sub-satellite point, range to the aircraft, angular radius |
| `numbers.csv` | every number in the video and where it comes from |

## How
- BTO values and times: Ashton et al. (Inmarsat), "The Search for MH370", Journal of Navigation 68 (2015), Table 6 (CC BY 3.0); raw log: MH370 Data Communication Logs, Malaysia DCA, 27 May 2014.
- Range(satellite→aircraft) = c·(BTO − bias)/2 − Range(satellite→Perth GES), bias = −495,679 µs (Ashton eq. 1, Table 3).
- Satellite (Inmarsat-3F1) ECEF positions and velocities: Ashton Table 4 (= ATSB 2014 App. G), interpolated to each message time; Perth GES: Ashton Table 2.
- Aircraft assumed at 10,000 m (as in Ashton). **Spherical Earth** R = 6371 km — the published arcs use an ellipsoid, so ours can differ by a few km.
  - **Correction 12.12.2026:** sphere vs WGS84 differ by 15–21 km in the 20–40°S corridor, not "a few km". The video's "<10 km" to the UGIB point holds: 5.6 km on WGS84.

## Limits
- An arc is a distance, not a position. Where along the 7th arc the aircraft ended, and why it flew there, is not in this data.
- Malaysia has not published the boundary of the 2026–27 search area; the 33–36°S band in the video is an independent estimate.

Found a mistake? Open an issue — we correct it here and in the next video.
