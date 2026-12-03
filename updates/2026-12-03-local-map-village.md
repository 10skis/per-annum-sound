# 2026-12-03: LOCAL city map, North Pole village

| Field | Value |
|---|---|
| Version | v0.121 |
| Project | Per Annum Sound |

## Decisions
Robert asked for a local city map of the current station and agreed with the recommendation: a LOCAL range baked from OpenStreetMap and drawn in the map's dots. He also wanted the empty middle of the Christmas band filled.

## Changes
- LOCAL map range (first of five: LOCAL, USA, EUROPE, TERRA, GALAXY): about 13 km around the station's city, from `static/local/<city>.json`, loaded the first time it's opened. Water and rivers etched out of the ground, parks in a middle tone, the coast, and major roads in three weights, on a 3 px dot grid in the map's fixed colours. Zoom, pan and the station marker work as on the other ranges. Credited "© OpenStreetMap contributors" on the map. Online and made-up places say so; a city not baked yet says "no local map yet".
- `dev/make_local.py`: bakes the cities (Overpass API, only each city's bounding box sent, backs off and falls back to mirrors, simplifies to a 1000-wide grid). About 60 KB a city. The public servers were at capacity during this session, so cities arrive gradually; rerun to fill the rest (it skips cities already baked).
- `build_static.py` copies `static/local/`.
- Christmas band: the middle now has a workshop with a snowy roof, lit windows and chimney smoke, the striped North Pole post, the sleigh with two reindeer, and the northern lights across the top.
- `dev/selftest.js`: the map key check counts `MAP_ORDER` instead of assuming four ranges.
- Checked: `selfTest.core()` clean; LOCAL rendered for London and Paris; the Christmas band rendered at 1470 x 830.

## Follow-up
All 36 cities baked and pushed (2 MB total, 19 to 96 KB each, loaded only when LOCAL is opened). The Overpass servers were overloaded, so `make_local.py` now skips a city that fails on every mirror and carries on; rerun it to pick up any skipped city. Accra needed one rerun.
