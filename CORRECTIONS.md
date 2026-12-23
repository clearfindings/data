# Corrections

Mistakes found in published [Clear Findings](https://www.youtube.com/@clearfindings) videos: what was wrong, by how much, and what is not affected. Found one we missed? Open an issue or comment under the video.

## Dec 23, 2026 — aerial photos under some maps are offset north–south

**What is wrong.** In the 19 videos below, the aerial photo under the map does not line up with what is drawn on top of it. When we requested the photos from the USGS image service, the area we asked for and the image size had different proportions. The service widened the area to fit, and we placed the photo as if it had not. The photo is squeezed north–south; east–west is correct. In the FedEx 910 and LAX videos the photo was built from tiles, so a strip of it also appears twice.

**What is not affected.** Flight tracks, runway lines, markers, distances, speeds, altitudes and times. They come from coordinates (ADS-B, flight data recorders, NTSB reports, FAA and other runway data), and none of them were measured on the photo.

**What we changed.** The download step now rejects a photo whose area differs from the one we asked for, and our pre-release checks compare map photos with OpenStreetMap roads and runways along the flight track.

Offsets were measured by matching our photos against correctly placed USGS imagery, or calculated from the same geometry where a match was not possible. Times are from the start of the video.

The list covers videos where the photo is used to show a place. A few more (UPS 2976, two Learjet radar videos and some Shorts) use the same kind of photo only as a background, without pointing to a place on it.

| Video | Published | Where in the video | Offset of the photo |
| --- | --- | --- | --- |
| [The Last 78 Seconds of the Florida Learjet, From Its Own Flight Data](https://youtu.be/6ZGezsA1ZDU) | Nov 15, 2026 | 1:22–1:41 wide map; 4:24–4:29 and 5:27–5:44 crash area | up to 4.6 km (2.9 mi) on the wide map; 0.7 km (0.4 mi) at the crash site |
| [Its altitude froze at 8,750 ft. The GPS kept going.](https://youtu.be/MKqm9AssHcI) | Nov 16, 2026 | 0:41–0:46 | 0.7 km (0.4 mi) at the last position |
| [A piece of the tail, miles from the crash site](https://youtu.be/r6tp1_FPyX8) | Nov 18, 2026 | 0:16–0:33 | up to 0.7 km (0.4 mi) |
| [American Airlines 5342 — The Potomac Midair — Radar Breakdown (2025)](https://youtu.be/-EZjoKUhH6A) | Nov 19, 2026 | 1:07–1:13, 1:22–1:26, 2:10–2:27, 7:04–7:11 | up to 2.6 km (1.6 mi) on the wide maps; less than 0.1 km at the collision point |
| [Colgan Air 3407 — The Buffalo Crash — Flight Data Breakdown (2009)](https://youtu.be/e0pivnb5uzU) | Nov 21, 2026 | 2:32–2:56 | up to 4.5 km (2.8 mi) at the edge of the map; 2.8 km (1.7 mi) at Buffalo airport; less than 0.1 km at the crash site |
| [The 75-foot margin over the Potomac](https://youtu.be/No5ncmzc6Eo) | Nov 21, 2026 | 0:09–0:13 | 0.2–1.3 km (0.1–0.8 mi), depending on the place |
| [Learjet Crash Evidence: What Did the Crew's 700 Really Mean?](https://youtu.be/_Ny4QhMspkM) | Nov 25, 2026 | 9:37–9:41 | up to 0.7 km (0.4 mi) |
| [FedEx MD-11 Miami Overrun: +30 Knots Over the Ground in the Last 3 Miles](https://youtu.be/0ymhdrTzCZ4) | Nov 26, 2026 | 0:12–0:34, 1:00–1:13, 3:59–4:25, 5:05–6:02, 7:13–7:26 | 0.5–0.6 km (0.3–0.4 mi); a strip repeats |
| [FedEx MD-11 Miami Overrun: The 4 Minutes on the Tower Tape (Real ATC Audio)](https://youtu.be/aONc8PclsYw) | Nov 26, 2026 | 0:10–0:28, 0:32–0:36 | 0.5–0.6 km (0.3–0.4 mi); a strip repeats |
| [FedEx MD-11 Miami: +30 Knots in 3 Miles — Radar Says About Half Was Wind](https://youtu.be/c8S8Z4cehgc) | Nov 27, 2026 | 0:00–0:07, 0:12–0:17 | 0.5–0.6 km (0.3–0.4 mi); a strip repeats |
| [A 777 Took Off as the LAX Earthquake Hit. Three Other Jets Went Around.](https://youtu.be/tZDQeQB_CPI) | Nov 29, 2026 | whole video | 0.8–1.0 km (0.5–0.6 mi) at the airport; a strip repeats |
| [“Go Around, We're Having a Big Earthquake” — LAX Tower Tape](https://youtu.be/PfeVW49WUCc) | Nov 29, 2026 | whole video | 0.8–1.0 km (0.5–0.6 mi) at the airport; a strip repeats |
| [Learjet 60 Crash: What the Crew Told ATC Before the Mayday (NTSB)](https://youtu.be/PGXWmkRhBMU) | Dec 16, 2026 | 6:24–6:28 | up to 0.7 km (0.4 mi) |
| [Learjet 60 NTSB Report: Radar Showed the Storm Below. Then It Wasn't](https://youtu.be/m8g6-SOuPdc) | Dec 17, 2026 | 1:57–2:07 wide map; 10:27–10:41 and 11:46–12:02 crash area | up to 1.8 km (1.1 mi) on the wide map; 0.7 km (0.4 mi) at the crash site |
| [Why Couldn't This FedEx MD-11 Stop?](https://youtu.be/p0UFwuaNEw8) | Dec 17, 2026 | 0:12–0:17 | 0.5–0.6 km (0.3–0.4 mi); a strip repeats |
| [Learjet 60 Crash: What Did the Crew Tell ATC?](https://youtu.be/wXRr5eS-CAQ) | Dec 18, 2026 | 0:42–0:47 | about 0.15 km (0.1 mi) at the last position |
| [FedEx 910 NTSB Report: Miami's Freshly Paved Runway Had No Grooves](https://youtu.be/UDqh0TZqr6E) | Dec 18, 2026 | 0:02–0:14, 1:30–1:33, 1:54–2:18, 2:34–2:43, 7:27–7:37 | 0.5–0.6 km (0.3–0.4 mi); a strip repeats |
| [Mississippi Plane Crash NTSB Report: Banked Past 90°, No Mayday](https://youtu.be/esZGpVLkdhI) | Dec 19, 2026 | 1:15–1:27 wide map; 1:11–1:15, 3:13–3:20, 4:37–4:46, 6:52–6:57 Horn Island | up to 3.6 km (2.2 mi) on the wide map; 0.7 km (0.4 mi) at the island |
| [Learjet NTSB Report: Why Were Tail Pieces 4 Miles Away?](https://youtu.be/q3Rk0pIGybE) | Dec 22, 2026 | maps from 5:37 to 19:25 | 0.7 km (0.4 mi) at the crash site; 0–0.5 km (0–0.3 mi) where the tail pieces were found |

Numbers in the table are approximate.

## Dec 23, 2026 — three clarifications to the Learjet tail video

Video: [Learjet NTSB Report: Why Were Tail Pieces 4 Miles Away?](https://youtu.be/q3Rk0pIGybE), published Dec 22, 2026. We found these while preparing the open data for it.

| Where | What the video says | What it should say |
| --- | --- | --- |
| 13:19 | with the wind a third weaker or a third stronger, the range "stretches down to about ten thousand" feet | That comes from the stronger wind only. With a wind one third weaker, the skin from the delta fin fits nowhere on the path. |
| 11:53 | released at the top of the climb, "the heavy ones land under a mile from where they left" | True for two of the three heavy kinds we tried (about 0.7–0.8 miles). The heaviest lands about 1.3 miles away. |
| 13:36 | "about two thirds of the path we can rule out" | That also counts about the last 10 seconds before the ground. The first 43 seconds alone are a little over half of the path in time. |

**What does not change.** The conclusion: no piece fits leaving before about 27,000 feet, with either wind, at full strength, a third weaker or a third stronger. The calculation, so you can run it, and smaller notes: [learjet-n722bd-tail](learjet-n722bd-tail).
