# 2026-12-03: Themes on any display mode, one colour source

| Field | Value |
|---|---|
| Version | v0.129 |
| Project | Per Annum Sound |

## Decisions
From the system review, Robert chose colour next. While a station theme showed, it forced Lunar and its CSS `!important` colours overrode the Display panel, so mode, tint, brightness and colour did nothing on most stations.

## Changes
- Station themes are palettes in `DISPLAY` (`STATION_PAL`), laid over the chosen mode: Lunar as designed (the tint lifts the chassis), Eclipse a mid-tone chassis in the theme's own hue, Solar pale glass with the theme's lights as ink. Brightness applies on every mode. The colour setting turns amber-like themes toward green and leaves themes with their own lights alone. The theme no longer forces Lunar.
- City colours (Pittsburgh) are `CITY_PAL` in the same place, laid over any theme. The CSS `!important` palettes are gone.
- One colour source: canvases read the applied colours from `DISPLAY.ink`, which carries a version so they can cache. There are no per-frame style lookups left (`cssVar` removed). HANDOFF records the two-path rule: display canvases are filtered like phosphor, scene canvases draw in `DISPLAY.ink`.
- Checked: `selfTest.core()` clean. Cashmere in Lunar, Eclipse and Solar; Pittsburgh's black and gold over Classical; Christmas keeps its fixed sigil.
