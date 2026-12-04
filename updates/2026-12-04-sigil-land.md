# 2026-12-04: The land behind the sigil

| Field | Value |
|---|---|
| Version | v0.155 |
| Project | Per Annum Sound |

## Decisions
Robert chose option A for the regional background that replaces the landmark: the land round the station.

## Changes
- The sigil's dot matrix is now a map: the land round the station lit (and its dots a little larger), the sea nearly dark, about 28° of longitude across, true to shape at the station's latitude, from the same land mask as the map. The city sits just under its name, marked with a small lit dot and a ring.
- Worked out once per sigil and size (`sigilLand`).
- Stations with no place keep the plain matrix.
- Checked: sigils for Pittsburgh, Lisbon, Tokyo, Cape Town, Honolulu and Bishkek side by side: inland cities sit in lit land, coastal ones show their coast, Honolulu sits in dark ocean with its marker; `selfTest.core()` clean.
