# MH370 — the satellite light, checked against the rings (Dec 2026)

Numbers behind the Clear Findings video "A NASA Satellite Saw One Light. Was It MH370?" — https://youtu.be/1LWB2TMI6Uw On 13 Dec 2026 Victor Iannello posted a summary of an analysis by Bobby Ulich and Fredrik Bodin: a point of light in the VIIRS Day/Night Band over the Andaman Sea at 18:55:37 UTC on 7 March 2014, which they think may have been MH370's tail logo lights ("a hypothesis supported by several lines of circumstantial evidence rather than a confirmed identification"; a fishing vessel "remains unresolved"). Their papers were not public as of 15 Dec 2026.

## What we checked
1. **Radar gap.** From the last military radar position (10 nm past MEKAR on N571, 18:22:12) to the light is 271 km in a straight line, 33 min 25 s — 263 kt on average. A 777 at ~470 kt covers ~485 km in that time. So either the aircraft did not fly straight there, or the light was not the aircraft. (Their route makes a final turn south before the light.)
2. **Rings.** A constant 186° true track (their route after the final turn) drawn from the light crosses our Inmarsat rings 3–7 at the right times at 475–484 kt average from the light, 460–494 kt between rings 3 and 6; it grazes ring 2 (19:41): at 450–500 kt the aircraft would be 5.6–6.6 km inside it, about 1.4σ of the timing noise. It meets the 7th arc at 37.40°S — the same as their 37.4°S. Important: the researchers chose this track to fit these same pings and screened for lights along tracks like it (Bodin, comment 14 Dec: the route "was identified prior to the pixel find"), so this re-checks their arithmetic with our own ring code — it is not an independent test of the idea, and it does not show that the light was the aircraft.
3. **Where it leads.** Along the 7th arc, 37.40°S is 542 km from 34.2°S (the latitude Iannello says the current search is built around) and 315 km from 35.6°S (ATSB 2017's most likely point, conditional on the March 2014 satellite objects).

## Try it
```
pip install pyproj
python3 check_rings.py      # needs arcs.json (same rings as ../mh370-rtn2)
```
Lesson we learned doing this: find ring crossings by the sign change of (range − ring range), not by the nearest point — a track can graze a ring (ring 2 here) without crossing it.

| File | What it is |
| --- | --- |
| `check_rings.py` | the 186° track from the light and its crossings with each ring, with average speeds |
| `arcs.json` | the seven rings on WGS84 (from `../mh370-rtn2`, Ashton et al. 2015 values) |
| `numbers.csv`, `numbers.json` | every number in the video and where it comes from |
