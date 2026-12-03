# 2026-12-03: Sigil emblems fixed, the band gives way to text

| Field | Value |
|---|---|
| Version | v0.120 |
| Project | Per Annum Sound |

## Decisions
Robert spotted a rectangle in the middle of Lyon's sigil, then Pittsburgh's and others: the emblem took each city's tallest named landmark, which for several cities was a plain slab tower. On NTS the band crowded the schedule; Robert agreed it should clean up.

## Changes
- Sigil emblem: only distinctive shapes count (towers and slabs don't); Lyon now shows Fourvière, Pittsburgh PPG Place, London the Shard; Melbourne and Santiago show none.
- Band fit: the band takes only the space under the panel's lettering (never behind text). Where that's slim (NTS's schedule), it keeps the far row, the shore and the reflection, and the wings carry the city.
- Checked: `selfTest.core()` clean; at 1470 x 830 the band is 35 px under NTS 1's schedule and 168 px on WZUM.
