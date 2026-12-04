# 2026-12-04: Lag and fixes

| Field | Value |
|---|---|
| Version | v0.143 |
| Project | Per Annum Sound |

## Decisions
Robert reported genre lag (Mutant Radio, The Fan), a rough map hover blob and too-frequent ripples, a scrolling glitch in Nearby & similar, the Local map with no place, the map footer, and his Nothing Headphone (a) controls. After an assessment he approved every pick, with the temperature switching between °C and °F on click.

## Changes
- **Ambient lag.** The water reflection copied the full-screen canvas onto itself about 80 times a frame, which stalled the GPU and halved the frame rate on Ambient stations (Mutant, Cashmere). It now copies the sky once into a strip and ripples from that: Mutant went from about 16 fps to the test window's cap at 1512 px. No other genre or special scene measured slow in steady play.
- **Theme transitions.** Stepping through stations no longer runs a whole-page cross-fade each time (only after 1.5 s settled), and on desktop the scene canvas keeps its memory when it rests, so weather coming and going doesn't reallocate a full-screen layer.
- **Map.** The scan line is retired. The hover blob's springs are critically damped (no ringing tail), its update area is padded, and the pull fades before the panel's edge, so it no longer shows as a square. The beat ripple fires only on strong hits, at most every 3 s.
- **Local with no place.** Only the message shows: no corner coordinates, markers or labels to click. The footer's city name is a plain label, not a key.
- **Nearby & similar.** The signal panel replaces only the sections whose content changed, so a running row keeps running instead of jumping back every 15 s.
- **Headphones and lock screen.** Stopping pauses and keeps the stream loaded for ten minutes, so the page keeps its media session and the next press restarts the station (play reloads, so it's live). Next and previous use the same path as the on-screen keys, and seek forward and back step stations too. The unused `act.step` is gone.
- **Temperature.** A TEMP readout in the header beside Local, from the station's weather reading; click to switch °C and °F (remembered). The wide-margin weather line follows the same unit.
- Checked at 1512 x 945: `selfTest.core()` clean; Mutant at the frame cap; the temperature switch; the stream kept on stop; Nightride on LOCAL shows only the message and a click selects nothing.
