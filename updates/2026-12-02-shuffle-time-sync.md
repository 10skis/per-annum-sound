# v0.106: Favorite shuffle, Time sort, sync link

**Date:** 2026-12-02
**Project:** Per Annum Sound

## What changed
- **Shuffle follows Show.** With the list on Favorites, the random key picks only from hearted stations (never the one playing); otherwise any station, as before.
- **Time sort.** A sixth sort, TIME: one section per local hour at the stations ("19:00 · Evening"), morning first, earliest first within each. It regroups on the minute, only when a station's hour turns. The sort keys are now two rows of three.
- **Favorites on another device.** A row in the filter panel: COPY LINK makes a link holding the hearts and presets (the share sheet on a phone, the clipboard elsewhere); PASTE LINK loads one from the clipboard. Opening the link in a browser does the same. Either way a dialog says how many hearts it adds and presets it sets, and nothing changes until LOAD. Only the link's filled preset slots are set; the rest stay as they were. Paste matters because the installed iPhone app keeps its own storage, apart from Safari's.
- **Backdrop mockup, combined.** `mockups/backdrop.html` has a COMBINED option: the graticule underneath with crosshairs pulsing on the bass, the globe swinging to bring the tuned station onto its right edge, signal rings from that point (faster when louder, with a burst on each tune), and a ruler down the left following the dial. Levels are simulated in the mockup.

## Why
- Robert asked for all three suggested additions, and for the backdrop options combined and made reactive.

## Verified
- Shuffle with Favorites on picked only the other favorite in 30 tries; without it, 23 different stations in 30.
- Time: all 79 stations once, hourly sections balanced across the columns.
- Sync: link round trip, the dialog's counts, LOAD updating hearts and preset keys, CANCEL changing nothing, unknown stations dropped, a link opened on a fresh load and while the app is open, and the hash cleared after.
- Phone: no text under the hearts, no clipping, dialog fits.
- A separate review found one real bug and two small ones, all fixed and retested: a link from a device with empty preset slots would have cleared those slots (it said "0 presets replacing yours"); the hourly Time regroup reopened sections closed by hand and could lose the scroll; play and preset keys still worked behind the load dialog. Also guarded a station with neither time zone nor position.
