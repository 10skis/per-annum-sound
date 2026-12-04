# 2026-12-04: Map hover try-out, km and miles

| Field | Value |
|---|---|
| Version | v0.153 |
| Project | Per Annum Sound |

## Decisions
Robert still wasn't content with the map's cursor zoom after four attempts, and chose to try the options on the real map rather than another guess. He also asked for metric and imperial switches on every unit, like the temperature.

## Changes
- **Map hover** has a setting in the display panel, MAP HOVER, while Robert tries them (desktop only; a finger on a phone gets the loupe):
  - EASE (the default): the whole map eases in about 15% toward the pointer like a camera, following the hand with a little weight, and settles back out when the pointer leaves. Every layer moves together, so city hover and clicks stay exact.
  - FOCUS: under the pointer each dot gives way to four finer ones, blended by distance, like a lens bringing paper into focus.
  - LOUPE: v0.151's dots spreading under glass.
  - NONE: the map stays still.
  The beat's occasional ripple runs in all of them. Once Robert picks, the others go.
- **Kilometres and miles**: click the distance in the header's "From NYC" or in About to switch; Nearby & similar follows the same setting. Remembered on the device, like °C and °F.
- Checked: `selfTest.core()` clean; the four hover modes rendered side by side over Europe; 507 KM switches to 315 MI in the header and About.
