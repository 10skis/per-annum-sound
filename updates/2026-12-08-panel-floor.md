# v0.193: Recent tracks and a sky strip on the panel's floor

| Field | Value |
|---|---|
| Date | 2026-12-08 |
| Version | v0.193 |

Robert: on a wide screen the city scene moves to the margins and the band under the station panel goes, leaving the panel half empty. He picked two of four options: recent tracks and a local sky strip.

## When it applies
`floorFree()`: desktop layout with the city band hidden. `drawSkyStrip` rebuilds the panel when that flips (resizing across the margin width). Phones and narrower desktops keep the sideways track ticker and no strip.

## Recent tracks
The tracks heard on the station, newest first, as a list: time, title, a heart if it's in the crate. Clicking one opens the same look-up and keep menu as before. `fitNext` now trims list rows (down to three) before it drops whole sections; on a 1003 px tall window the stats line still drops with five tracks logged. Shows only once a station has sent track names.

## Sky strip
A 48 px dot-matrix strip right above the 24-hour bar, on the maps' blueprint (3 px cells, the five TIERS steps, no glow):
- The sun's real height (`sunElev`, a short solar formula) at each hour of the local day, dotted, so the sun stands over its own hour on the bar; under the horizon it shows dim.
- Day sky lit, night sky dark, a low glow at dawn and dusk.
- At night: stars that twinkle in steps, the moon in its real phase (`moonAge`; its position is fixed, not computed), and above 55 degrees an aurora hanging in streaks with a bright hem.
- Live weather from the existing Open-Meteo reading: clouds drifting with the wind, rain in streaks, snow swaying, fog in moving bands, storm clouds flashing.
- The weather word and temperature join the day/night line ("DAYTIME IN SEATTLE · SUNSET IN 5H · CLOUDY 51°F").

Tested at 1864 x 1003 on KEXP (cloudy day) and Christmas Vinyl (polar night, aurora), and with faked weather for Tromsø at night, rain and snow. Self-test clean (129 stations, 20 displays).
