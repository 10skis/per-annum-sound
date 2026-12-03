# 2026-12-03: Phone track line

| Field | Value |
|---|---|
| Version | v0.127 |
| Project | Per Annum Sound |

## Decisions
Robert asked whether the About pop-up was the best way to reach track lookup on a phone. It wasn't: two taps, and nothing shows it's there. He approved a track line with a heart.

## Changes
- Phones: on stations that publish what's playing, the track has its own line under the station (♪ TITLE). Tapping it opens the same lookup menu as desktop (Bandcamp, Discogs, Apple Music, crate); the ♡ beside it keeps the track in one tap. The title line then shows just the station, so the track isn't shown twice. About still has the same keys.
- Checked: `selfTest.core()` clean; at phone width the line showed Cashmere's live track, the heart toggled, and the menu opened inside the screen.
