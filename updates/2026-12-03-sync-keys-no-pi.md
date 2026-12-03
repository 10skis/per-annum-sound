# 2026-12-03: Device sync and one key table, without the Pi

| Field | Value |
|---|---|
| Version | v0.130 |
| Project | Per Annum Sound |

## Decisions
Robert: "the pi has been axed, that's why we've put so much time and resources into the UI. Lets resolve 8 and 10 without it." Review item 8 was data split across devices; item 10 was hover-only features and missing keys. The project docs now treat the web app as the product.

## Changes
- Sync (no server): COPY LINK now carries hearts, presets, the crate and listening, packed with the browser's deflate into `#sync2=`. Opening or pasting it asks first and lists what will be added. Each device logs listening under its own id, and a link brings the other devices' logs along, so the year card and totals add up across devices without double-counting. Old `#sync=` links still open.
- One link router: `#st=` and `#sync2=`/`#sync=` work on open and when a link is followed with the app already running, and the address is tidied afterwards.
- Keys: one table runs the keyboard and writes the help panel. New keys: F heart, A About, X station themes on/off, V next visualizer display, and Esc closes everything (it was two listeners).
- Touch: holding a finger on a map raises it under the finger, and tapping a city in a tablet's margins names the landmark.
- Pi retired in the docs: SCOPE and app/README carry a cancelled note, HANDOFF's hardware rows updated, the four hardware to-dos closed as cancelled, the goal rewritten, the workspace tracker row updated.
- Checked: `selfTest.core()` clean. A link built as another device added a preset, a crate track and an hour of listening, and the total included it. `#st=kexp` tuned with the app open. A, F and Esc worked, and help lists 17 keys.
