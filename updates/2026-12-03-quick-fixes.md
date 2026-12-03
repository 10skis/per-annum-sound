# 2026-12-03: Quick fixes from the system review

| Field | Value |
|---|---|
| Version | v0.128 |
| Project | Per Annum Sound |

## Decisions
A whole-system review ranked ten issues in how the features fit together. Robert picked the small ones first, then colour.

## Changes
- Spectrum: in server mode the frame no longer waits on the network. The fetch runs alongside and the frame uses the latest levels, so a slow link only holds the spectrum.
- Listening: the dated year log is the one record of time listened, and station totals are summed from it. Sessions and last visit stay in the old store. The crate on the year card is always filtered to the year shown.
- Hip-hop: draws the same city system as every other station (landmarks, city life, names on hover, city colours), from a 60 px margin, with its streetlamps and speaker stack in front. The second skyline system (`SKYLINES`, `skylineCells`) is gone.
- Checked: `selfTest.core()` clean; Reprezent at 1680 x 1000 shows London with the Eye.
