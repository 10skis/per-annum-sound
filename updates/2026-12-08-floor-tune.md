# v0.194: Dimmer sky strip and a fact teleprinter

| Field | Value |
|---|---|
| Date | 2026-12-08 |
| Version | v0.194 |

Robert checked v0.193 on his Mac (Yumi Co. Radio) and agreed to both fixes.

## Sky strip
The day sky was lit at one level across the strip, so it read as a solid slab. Now the sky stays unlit like the maps' empty cells, day and night. Only the sun, its dotted path, the horizon, clouds and weather are lit, plus a low glow when the sun is between -6 and 8 degrees.

## Fact teleprinter
On wide screens, stations without a track list (Yumi, the online stations, most mixtapes) now type out their checked facts at the bottom of the panel. It uses the station's own deck in `SCENE_FACTS`, or its city's landmark facts from `CITY_FACTS` ("LANDMARK: fact"). It types at 32 characters a second, holds about 12 s, then moves to the next fact. Click for the next one. With reduced motion, each fact shows in full.
- It's the last section, so `fitNext` drops it first on a short panel. Its height is fixed at three lines (19 px dot type) so the panel doesn't jump as it types.
- NTS stations with a schedule and stations with tracks keep what they had.

Tested on Yumi at 1600 x 1400: the panel fits with 2 px to spare at 495 px. Self-test clean (129 stations, 20 displays).
