# Galaxy Airlines flight 203, Lockheed L-188 Electra — speed from the propeller marks (Reno, 21 January 1985)

Numbers behind the video "He Landed on a Highway, Still in His Seat. 70 Others Died" (https://youtu.be/i9_81KN-hbY).

Official report: NTSB AAR-86/01 — [PDF, Embry-Riddle library](https://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR86-01.pdf). The probable cause is the NTSB's and is quoted in the video description.

`speed.py` recomputes every number below. Python 3, no packages.

## Inputs, all from the report
| Input | Value | Where |
| --- | --- | --- |
| Gap between the first two or three marks of each propeller | 31 to 32 inches | appendix E, item 1 |
| All gaps found | 25 to 55 inches | section 1.12 |
| Propeller speed | 1,020 rpm (100 %) | appendix E, item 2 |
| Marks per turn | 4 (one per blade) | appendix E, item 3 |
| Airport elevation | 4,400 ft | section 1.10 |
| Weather after the accident, 01:25 | 27 °F, 30.07 inHg, wind calm | section 1.7 |

## Result
| Gap | Ground speed | Indicated speed (our conversion) |
| --- | --- | --- |
| 31 in | 104.1 kt | 99.4 kt |
| 31.5 in | 105.8 kt | 101.0 kt |
| 32 in | 107.4 kt | 102.6 kt |

- **Ground speed** is the report's own method. It gives 104.0, 105.7 and 107.4 kt (appendix E) and "about 105 to 106 knots" (section 1.12). The 0.1 kt differences are rounding.
- **Indicated speed is ours, not the NTSB's.** We scale by the square root of the air density ratio at Reno that night. The report's ambient pressure, 25.58 inHg, and our 25.59 agree.
- On the cockpit tape the first officer calls "a hundred knots" at 01:04:18 and again at 01:04:21; the impact is at 01:04:30.

## Limits
- Like the report, we use only the first two or three marks of each propeller. Over all the marks the gaps vary widely.
- The rpm is assumed, not recorded: the report argues that all four propellers made the same spacing, so they were at the governed speed.
- Wind: calm in the tower's takeoff clearance and at 01:25, but 290° at 4 kt at 00:50. Four knots along the path would move the indicated speed by about 4 kt either way.
- We do not include the airspeed instrument's own error.

Found a mistake? Open an issue or comment under the video. We correct the record.
