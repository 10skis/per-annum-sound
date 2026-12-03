# 2026-12-03: Last street maps, outlined warnings

| Field | Value |
|---|---|
| Version | v0.138 |
| Project | Per Annum Sound |

## Decisions
Robert: move Lima to the end of the bake so it stops holding up the rest; warnings stay blue but get a thin yellow outline, so blue can be used elsewhere (holiday scenes).

## Changes
- LOCAL maps for Sitka, Spindale, Belgrade and Lima (Lima on the tighter `--span .06` area). Every city on the board now has a street map.
- Warnings are blue with a thin yellow outline: the offline and no-signal note has a solid yellow border (it was dashed blue), and the sleep timer's last minute outlines its key. The yellow is the map's `#e8c43a`, a darker Solarized `#b58900` in Solar. New token `--warn-edge`.
- Checked: the note and the sleep key in the browser; map files match the existing format.
