# Learjet 60 N722BD — the tail pieces, run backward through the wind (NTSB ERA27MA026)

Numbers behind the video [Learjet NTSB Report: Why Were Tail Pieces 4 Miles Away?](https://youtu.be/q3Rk0pIGybE)

**No cause has been determined.** The NTSB investigation is ongoing. This is **our calculation, not the NTSB's**. It tells when the pieces that were found could have left the aircraft — **not when any damage began**.

| File | What it is |
| --- | --- |
| `track_points.csv` | all 144 ADS-B points from 17:47:22 to 17:49:33 UTC in the adsb.lol archive. GPS altitude is reported only on 36 of them; we interpolate between those in time |
| `wind_hrrr.csv` | NOAA HRRR analyses 17Z and 18Z at 26.67 N, 80.14 W: wind by pressure level (u east, v north, m/s), height in feet MSL. We use 49/60 of the way from 17Z to 18Z |
| `wind_radar_kamx_vad.csv` | NOAA NEXRAD KAMX (Miami) VAD wind profile, volumes 17:29–17:51 UTC (we average 17:45 and 17:51) — the second wind source |
| `release_windows.csv` | the result: for each piece and wind, the part of the path where a released piece lands at the find, which piece types (beta) do it, and how long they are in the air |
| `release_windows.py` | the calculation: reads the three files above and prints every run. Python 3, no packages, under a minute |

## How
- Piece positions: the NTSB preliminary report, pp. 6–7 — "about 1.3 statute miles north-northeast" (two pieces of the left elevator), "about 3.8 sm north-northwest" (third piece), "about 4.2 sm northwest" (right delta fin skin), measured from the primary impact point. We take the impact point as the last ADS-B position (26.6327 N, 80.1128 W) and allow ±0.05 sm + 300 m in distance and ±11.25° (one compass point) in direction, plus the angle those meters make at that distance.
- From each of 127 positions from the top of the climb (17:48:13 UTC, 37,291 ft GPS) to the end of the track, we release a point mass with the aircraft's velocity at that moment and drag only (no lift, no tumbling), for 8 ballistic coefficients beta = 2, 4, 8, 15, 30, 60, 120, 250 kg/m² (from a sheet of skin to a heavy chunk): 1,016 falls. Standard atmosphere density, wind interpolated by height.

## Result
Heights are GPS heights above sea level.

| Wind | Elevator ×2 (1.3 sm NNE) | Elevator #3 (3.8 sm NNW) | Delta fin skin (4.2 sm NW) |
| --- | --- | --- | --- |
| HRRR | 20,463 → 14,815 ft, beta 60–250 | 26,926 → 18,002 ft, beta 4–30 | 15,309 → 13,648 ft, beta 2 |
| HRRR, 30 % weaker | 20,463 → 14,401 ft | 26,700 → 18,002 ft | **no fit** |
| HRRR, 30 % stronger | 20,463 → 14,075 ft | 27,298 → 19,470 ft | 17,325 → 10,248 ft |
| Miami radar | 18,700 → 8,519 ft | **no fit** | **no fit** |

What holds with every wind we tried: **no piece fits leaving before about 27,000 ft GPS**, that is, in the first ~43 s after the top of the climb. The video says "a third" weaker or stronger; a full third gives the same picture (27,298 → 9,879 ft overall): `python3 release_windows.py --scale 0.667`, `--scale 1.333`. Add `--radar` for the radar wind: with it, at two thirds and at four thirds of its strength, the elevator pair still fits only below about 19,500 ft and the other two pieces fit nowhere.

## Limits
- Positions of the finds are approximate; the NTSB has the exact ones, the weights and the shapes.
- A real piece can glide, spin or flutter; a point mass with drag cannot. That is why we sweep beta instead of guessing one.
- Neither wind is the wind those pieces fell through: the model is a model; the radar is ~70 miles south and averages over a ring.
- Clock: the NTSB gives the last ADS-B point as 12:49:42 EST at 325 ft; the archive's last point is 12:49:33 at 1,450 ft. We have not resolved this difference of about 8 s. We give windows by height, not to the second.

## Corrections and clarifications (23 Dec 2026)
Found while preparing these files. None changes the result above.
- **13:19, "a third weaker or a third stronger".** The video does not say that with the weaker wind the delta fin skin fits nowhere. The 10,000 ft end of the range comes from the stronger wind only.
- **11:53, "the heavy ones land under a mile from where they left".** True for beta 60 and 120 (about 0.7–0.8 mi). The heaviest, beta 250, lands about 1.3 mi away, to the east.
- **12:46, released above 30,000 ft, "every version of it lands about a mile or more too far north".** Every version does land north of the find, and none closer than about 1.06 mi. For the two heaviest kinds (beta 120 and 250) part of that miss is sideways: the northward part alone can be as small as 0.8 and 0.45 mi.
- **13:36, "about two thirds of the path we can rule out".** That counts the first ~43 s and also the last ~10 s of the 80 s. The first ~43 s alone are a little over half.
- **13:44, time in the air.** The full range is 72–150 s for the two elevator pieces and 296–659 s for the third (the video: "a minute and a half to two minutes", "five to ten minutes").
- **Aerial photo under the maps** is offset north–south from the track. No number is affected. Details: [CORRECTIONS.md](../CORRECTIONS.md).

Found a mistake? Open an issue or comment under the video. We correct the record.
