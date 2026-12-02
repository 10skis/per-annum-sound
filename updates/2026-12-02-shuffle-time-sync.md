# v0.106: Favorite shuffle, Time sort, sync link, quick heart, The Lot

**Date:** 2026-12-02
**Project:** Per Annum Sound

## What changed
- **Shuffle follows Show.** With the list on Favorites, the random key picks only from hearted stations (never the one playing); otherwise any station, as before.
- **Time sort.** A sixth sort, TIME: one section per local hour at the stations ("19:00 · Evening"), morning first, earliest first within each. It regroups on the minute, only when a station's hour turns. The sort keys are now two rows of three.
- **Favorites on another device.** A row in the filter panel: COPY LINK makes a link holding the hearts and presets (the share sheet on a phone, the clipboard elsewhere); PASTE LINK loads one from the clipboard. Opening the link in a browser does the same. Either way a dialog says how many hearts it adds and presets it sets, and nothing changes until LOAD. Only the link's filled preset slots are set; the rest stay as they were. Paste matters because the installed iPhone app keeps its own storage, apart from Safari's.
- **Backdrop mockup, combined.** `mockups/backdrop.html` has a COMBINED option, reworked after Robert's notes: a dense, faint graticule fading into the screen's edges; the globe centred behind the console and mirrored so both margins match, its meridians drifting outward and the station's latitude glowing across it; on the right, the dial ruler (01 to 79, needle on the station) outside the globe's rim, toward the screen edge; on the left, in the matching place, a 24-hour scale with the station's local time on the needle and daylight hours brighter; faint rings rippling out from the globe's rim, quicker with the music, with a wave on each tune. Levels are simulated in the mockup.

- **Quick heart, filter mark.** A heart key beside the filter key flips the list between all stations and favorites without opening the panel (lit and filled when on). The filter key is now the three-line filter mark, lit while a sort other than Group is set.
- **The Lot Radio fixed.** Its old stream host (livepeercdn.studio) no longer resolves, so it was off air in the app. It now uses the audio-only rendition of the stream its own site plays (live-test.thelotradio.com/live/vaudio), so no video is downloaded at all. `dev/check_streams.py`: all 79 stations answer.
- **Combined backdrop, tune burst.** Five staggered rings that ease out as they cross the margin, the globe's rim flashing, and grid crosshairs lighting as the wave passes; softer overall. Points of light running round the rings in opposite directions were tried and dropped: Robert preferred each ring as one solid bright wave, which now shimmers gently with a faint echo inside it. The rulers now stand outside the globe's rim. Around each ruler the backdrop (grid, globe, ripples and burst) dims and then disappears over about 40 px, so the ticks and numbers read cleanly.

## Why
- Robert asked for all three suggested additions, and for the backdrop options combined and made reactive.

## Verified
- Shuffle with Favorites on picked only the other favorite in 30 tries; without it, 23 different stations in 30.
- Time: all 79 stations once, hourly sections balanced across the columns.
- Sync: link round trip, the dialog's counts, LOAD updating hearts and preset keys, CANCEL changing nothing, unknown stations dropped, a link opened on a fresh load and while the app is open, and the hash cleared after.
- Phone: no text under the hearts, no clipping, dialog fits.
- A separate review found one real bug and two small ones, all fixed and retested: a link from a device with empty preset slots would have cleared those slots (it said "0 presets replacing yours"); the hourly Time regroup reopened sections closed by hand and could lose the scroll; play and preset keys still worked behind the load dialog. Also guarded a station with neither time zone nor position.
