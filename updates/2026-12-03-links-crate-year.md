# 2026-12-03: Station links, track lookup and crate, Per Annum year card

| Field | Value |
|---|---|
| Version | v0.125 |
| Project | Per Annum Sound |

## Decisions
Robert asked why the sigil kept its colour on themed stations. The cause was v0.119, which took the colour filter off every themed sigil to keep the Christmas wreath red. He asked for the fix plus all four proposed features: station links, track lookup, a track crate and a year-end card.

## Changes
- Sigil: only fixed palettes skip the colour filter (Christmas, Yumi, Pittsburgh). Every other genre and special-station sigil follows the theme and the display controls again; Cashmere's is teal.
- Station links: `#st=<id>` opens the app on that station, stopped (a browser can't start sound before a tap), then tidies the address. SHARE STATION in a station's About uses the share sheet on phones and copies on a Mac.
- Tracks: each recent track is a button opening a small menu with Bandcamp, Discogs and Apple Music searches and ♡ CRATE. A station's About shows the track playing with the same keys, which is how phones reach them. Kept tracks show ♥ in the row.
- Per Annum card: tap PER ANNUM SOUND in the header, or press Y. It shows listening time, stations, cities, days, the five most played (tap to tune), where you listened, the hour you listen most, and the crate with COPY LIST and SAVE AS TEXT. Listening is now logged by year. 2026 is seeded from the all-time totals, so its hour and day figures only count from today.
- Checked: `selfTest.core()` clean. The link opened on Nightride. The menu opened under a Cashmere track with working search links, and the crate toggled. The card checked at 1440 x 900 and phone width.
