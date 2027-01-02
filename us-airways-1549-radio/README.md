# US Airways 1549: the radio calls and the flight recorder, January 15, 2009

Companion data for our video of the whole flight: every radio and telephone call you hear in it, from the takeoff clearance at LaGuardia to "We got survivors", with the height and speed of the airplane at that second.

- `calls.csv` — local time, FAA recording, speaker, words, height, airspeed.

**Words.** From the FAA recordings, checked against the FAA transcripts. The captain says "fifteen thirty-nine" once, and the controller says both "fifteen twenty-nine" and "fifteen forty-nine" for the same flight. We kept them as spoken. The table holds the calls used in the video, not everything on the frequencies.

**Times.** Up to the water, the time is where the call starts in the recording, matched to NTSB time. After that, it is the time in the FAA transcript. The FAA transcripts and the NTSB report differ by up to about 3 seconds for the same call, so do not read these times to the second.

**Height and speed.** From the flight recorder. `height_above_ground_ft` is the radio altimeter: height above whatever is below, rounded to 10 feet. This is the number in the corner of the video. Over the Bronx it moves up and down with the hills, even while the airplane only descends. `altitude_above_sea_ft` is the pressure altitude, corrected by us with the radio height over the river. Airspeed is indicated, in knots; below 40 knots, before 15:25:12, the sensor is not reliable, so the cell is empty. After touchdown all three cells are empty.

**Our earlier Short** ("Sully Was Offered 5 Runways") showed heights from the NTSB report with straight lines between them. Here they come from the recorder, so some numbers differ.

**The climb near the end is real.** The recorder shows about 220 feet at 15:29:57 and about 360 feet at 15:30:17. The NTSB report says the airplane "climbed briefly, reaching about 360 feet before descending again" (page 47).

**The five runways offered**

| FAA transcript time | Runway | Answer |
| --- | --- | --- |
| 15:28:05 | LaGuardia 13 | "We're unable" |
| 15:28:31 | LaGuardia 31 | "Unable" |
| 15:28:46 | LaGuardia 4 | "I am not sure if we can make any runway" |
| 15:29:21 | Teterboro 1 | "We can't do it" |
| 15:30:22 | Newark 29 | no reply |

Touchdown on the Hudson was at 15:30:43 (NTSB). All 155 people survived.

Sources: [FAA recordings and transcripts](https://www.faa.gov/data_research/accident_incident/2009-01-15) · NTSB docket DCA09MA026, Flight Data Recorder Group Chairman's Factual Report, Attachment 1 (tabular data) · [NTSB AAR-10/03](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1003.pdf).
