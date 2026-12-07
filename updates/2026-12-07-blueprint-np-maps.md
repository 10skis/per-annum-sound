# v0.190: Visualisers on the approved blueprint; North Pole maps to try

| Field | Value |
|---|---|
| Date | 2026-12-07 |
| Version | v0.190 |

## Visualisers
Robert: the map-grid pass (v0.189) was a decent step, but scale the map elements back and only update the displays a little, using the ones he approved (Spectrogram, Waterfall, VU, Ridges) as the blueprint. The map-grid pass is removed. The blueprint's rules: crisp 2-3 px square cells, only the five amber steps, no glow, blur or see-through fades, dim unlit cells. Applied lightly to the eight reworked displays:

| Display | Change |
|---|---|
| Spectrum | Peak cap and unlit cells in the five steps |
| Scope | Square dots on a 4 px pitch, steep steps joined by dimmer dots; no phosphor or glow (the calm wave stays) |
| Polar | Steps only, dots on whole pixels, the core a flat dim fill |
| Mirror | Reflection in lower steps instead of see-through, ripple on whole pixels, waterline a dim dotted line |
| Glyph Rain | Trails in the steps instead of fading alpha |
| Lissajous | Dots in the steps |
| Starfield | Streaks as square dots, brightest at the head, instead of lines |
| Tunnel | Fades by step, square dots on whole pixels |

## North Pole style maps
Robert wants to see them in practice first, so the style is in the app behind a switch: `?maps=np` turns it on (remembered on that device), `?maps=` turns it off. EUROPE and the other ranges and TERRA: land filled in two tones on LOCAL's 3 px grid with a mid-tone coast, a graticule across a nearly bare sea. LOCAL: ground filled, parks brightest, water nearly bare, major roads etched dark.

Self-test clean (129 stations, 20 displays).
