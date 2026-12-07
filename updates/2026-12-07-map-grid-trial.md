# v0.189: Displays on the map's grid (trial), North Pole tidy

| Field | Value |
|---|---|
| Date | 2026-12-07 |
| Version | v0.189 |

## Displays on the map's grid
Robert: the visualisers (both the spectrum screens and the Level screen) aren't aesthetically congruent with the map; go with the map. One shared pass, `onMatrix`, re-renders every display onto the map's grid: each display still draws as before into an offscreen canvas, then each cell of a fixed pitch takes the brightest thing under it and is painted in the map's steps (a faint dot when unlit, then deep amber, the land's tone, bright amber, highlight). Pitch 5 is the world map's, 3 is LOCAL's.

It ships switched off, for Robert to compare live: `?pitch=5` or `?pitch=3` on the address. Small text in some displays (Spectrogram's axis, Level labels) coarsens at pitch 5.

## Maps in the North Pole style (mockup only)
Robert likes the North Pole LOCAL chart's look and asked what the other maps would look like in it. A mockup (not in the app) of EUROPE, TERRA and New York's LOCAL beside their current look: land filled in two textured tones with its coast in the mid tone, a graticule across the sea, the sea nearly bare; in LOCAL, the ground filled, parks brightest, major roads etched dark into it.

## North Pole
The ragged open water round the pole and workshop is removed (Robert).

Self-test clean (129 stations, 20 displays).
