# 2026-12-03: Austin through the seasons

| Field | Value |
|---|---|
| Version | v0.137 |
| Project | Per Annum Sound |

## Decisions
The bats only fly March to October, so Robert asked what Austin could show the rest of the year and approved all three proposals: a moonlight tower, the Zilker Holiday Tree and the winter grackle roost.

## Changes
- Austin's skyline gains a moonlight tower (one of the 1890s arc-lamp towers; new `moontower` shape) and a stand of live oaks. The tower's crown of lamps glows after dark all year.
- December: the tower is the Zilker Holiday Tree. Strands run from the crown to the ground in a cone, faintly visible by day; after dark they light in red, amber and white with a chase spiralling up, and a twinkling star on top.
- November to February: at dusk the grackles wheel over the city as one flock, then settle into the live oaks within about 40 minutes.
- Bats unchanged, March to October.
- Seasons now use the station's own local date (`localDay`), not UTC.
- Checked: Austin rendered for a December night, a January dusk and a July dusk; the flock stays inside its margin across 20 sampled frames; `selfTest.core()` clean with 129 stations.
