# 2026-12-04: The loupe, chosen

| Field | Value |
|---|---|
| Version | v0.159 |
| Project | Per Annum Sound |

## Decisions
Robert picked LOUPE from the map hover try-out.

## Changes
- The map's hover is the loupe, on every map view: under the pointer the dots spread a little as under glass, with a smooth falloff and no edge, and spring back as the pointer moves on. It works the same for a held finger on a phone.
- The try-out is gone: the MAP HOVER row in the display panel, the MAGNET and EASE modes, and their setting.
- Checked: `selfTest.core()` clean; the loupe moves the dots over Europe; the galaxy and the world view still draw.
