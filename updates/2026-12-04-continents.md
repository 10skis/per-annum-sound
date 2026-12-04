# 2026-12-04: Continents on the map

| Field | Value |
|---|---|
| Version | v0.146 |
| Project | Per Annum Sound |

## Decisions
Robert asked for a view of the stations by continent; approved as map ranges for every continent with stations.

## Changes
- New map ranges: ASIA, AFRICA, LATIN AMERICA and OCEANIA, beside USA and EUROPE. Each keeps the map's 2.4:1 shape, so Africa's range takes in the oceans either side.
- One region key replaces the USA and EUROPE keys: it shows the continent you last looked at, and tapped again steps to the next. The map header now has four keys: LOCAL, the region, TERRA, GALAXY. M steps through every range.
- Tapping a cluster on TERRA zooms to the tightest continent that holds it (Europe and the USA first).
- Borders, rivers and lakes for the new ranges (`make_geo.py` boxes; `geo.js` is now 112 KB).
- Checked: `selfTest.core()` clean; the region key cycles USA, EUROPE, ASIA, AFRICA, LATIN AMERICA, OCEANIA and back, with 20, 22, 12, 15, 12 and 3 city markers; Asia on screen with its geography.
