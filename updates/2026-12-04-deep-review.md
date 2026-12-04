# 2026-12-04: Deep review, front and back

| Field | Value |
|---|---|
| Version | v0.160 |
| Project | Per Annum Sound |

## Decisions
Robert asked for a deep review to finish the night: glitches, bugs, conflicts and interactions, front and back end. Five reviewers read the whole repo; each finding was checked against the code before fixing. Product calls and bigger refactors are listed below, not changed.

## Fixed
**Playing and controls**
- Right- or middle-clicking a preset no longer saves over it after 600 ms; a hold released off the key no longer swallows the next click.
- When the system pauses the audio (a phone call, Bluetooth dropping), the console shows stopped, so play works first time.
- hls.js streams recover from network and media errors after they start, instead of showing ON AIR in silence; a failed hls.js load can be retried; a station tuned while hls.js loads isn't overridden by the older one.
- Tapping the station that's already playing no longer restarts it.
- Volume is remembered.
- The lock screen's details update only when they change (they were rebuilt every 3 s).
- With Help, About, Your year or the sync dialog open, only Esc acts: Space no longer toggles playback behind a dialog.
- Esc no longer moves focus to the ? key unless help was open.
- A station link opens on that station, stopped, instead of trying to play without a tap.
- The board no longer waits on NTS: the mixtape subtitles wait at most 3 s, once.
- Times never read 24:00.

**Map**
- West African stations went to LATIN AMERICA (its box reaches 8°E): a station's continent is now the range it sits nearest the middle of.
- Tapping a marker that merges several close cities zooms in so each can be picked (it listed only the first city).
- On touch, the next tap after a pan is no longer swallowed, and a held finger gets the loupe.
- Non-retina screens no longer lose the fine dots when the loupe engages; zoomed in, the dots stay crisp so nothing pops.
- M or a range change closes the continent list.

**Listening record**
- Days and crate years use your local date, not UTC (evenings were split in two; a crate item on 31 December filed under next year).
- A laptop asleep no longer counts as hours of listening (each flush is capped at two minutes).
- Running rows refit once the console has its final size.

**City, holidays, scenes**
- Switching cities no longer keeps the last city's sun for up to a minute (windows, stars, bats and holiday hours were wrong).
- An evening holiday runs past midnight into the next day, and not in the small hours before it (July 4th showed at 00:10 on the 4th, not the 5th).
- Holidays read the date and hour from one clock, so the New Year show can't drop out at midnight.
- New York, Nashville and Memphis had two New Year shows at once; now one.
- Tokyo's temple bells no longer cut short the effects after them; a landmark's name no longer sticks when the pointer leaves the window; the wings never draw with a negative fade.
- The Fan's margin scene no longer doubles with the band under 110 px.
- Rain wraps sideways in the wind instead of emptying one margin.
- The Electronic scene no longer builds a date formatter every frame.
- The backdrop's 24 hours follow the listener's clock for mixtapes.
- The displays start straight away instead of after the first station's data.

**Back end and build**
- Server mode sent no genre family, so its Genre sort and genre themes broke: it now sends every catalog field.
- The offline cache always checks with the server for our own files (no 10-minute stale page after a deploy), each build gets its own cache name so old files are dropped, and cache writes are kept alive until done.
- The catalog stops the build on a duplicate id or a station that lands in no group; a logo that fails to bake is retried once and reported.
- New York's street map was centred on Brooklyn; re-baked on New York's own point.
- Deploys aren't cancelled midway.
- The self-test now covers the sort views, genre families, units, the hold mark and continents.

## Not changed: Robert's call or a bigger job
- Following the station's continent overrides a continent picked by hand (as asked; could follow only when the station's continent differs from the last pick).
- Weather is cached per station, not per place (another station in the same city refetches and its weather fades out and back).
- Per-frame cost: several scenes loop over every city cell or every margin dot each frame; worth a pass if anything feels heavy (the Ambient fix took care of the worst).
- The city layer rebuilds when the page scrolls (its key includes the console's position).
- The slim band and the wings use a palette that misses Pittsburgh's colours and display changes.
- A second Ramadan starts late in 2030; `HOL_MOVING` holds one date a year.
- Bogotá's place and map are unused until a Bogotá station is added.
- Checked: `selfTest.core()` clean with the new checks; July 4th and New Year windows tested at set times; Python files compile; the build stamps its cache name.
