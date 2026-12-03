# 2026-12-03: Yumi city pop, Christmas in motion, quieter Spectrum and Mirror

| Field | Value |
|---|---|
| Version | v0.117 |
| Project | Per Annum Sound |

## Decisions
Robert asked for Yumi's scene to become 80s Japanese city pop Tokyo with an elevated highway and a drift car, keeping the core of what was there. The Christmas dog and snowman still read as static after v0.116, so they get real behaviour. Spectrum and Mirror ran bright: dim them about 10%.

## Changes
- Yumi: kept the halftone sun, stars, palette and live-window skyline. Added a far skyline drifting slowly for depth, with a lattice tower lit at the tip; windows that fade on through the Tokyo evening and a few that switch with the music (the approved live-windows idea); neon signs that stutter on at dusk; an elevated expressway with a neon rail, pillars and sodium lamps casting cones; a white 80s coupe crossing every 18 s, drifting through the middle of each margin with its body yawing, tyre smoke curling off, tail lights trailing and headlights after dark. Fixed a bug that stopped most windows ever lighting (the pattern ran on fractional grid positions).
- Christmas: the terrier trots out along the snow and back, then turns to watch the canary, legs mid-stride and tail wagging throughout; the snowman sways from the waist, waves a stick arm every few seconds and blinks.
- Spectrum and Mirror: 10% dimmer.
- Checked: `selfTest.core()` clean; Yumi rendered at 2400 px; the terrier's movement measured in the page over a full loop.
